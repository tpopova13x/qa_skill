#!/usr/bin/env python3
"""Search Xray tests and return test cases with steps and expected results."""

import json
import os
import re
import sys
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env", override=True)

XRAY_CLIENT_ID = os.environ.get("XRAY_CLIENT_ID", "")
XRAY_CLIENT_SECRET = os.environ.get("XRAY_CLIENT_SECRET", "")
XRAY_JQL = os.environ.get("XRAY_JQL", "")
AUTH_URL = "https://xray.cloud.getxray.app/api/v2/authenticate"
GQL_URL = "https://xray.cloud.getxray.app/api/v2/graphql"
GQL = """query($jql:String,$limit:Int){getTests(jql:$jql,limit:$limit){results{
testType{name}jira(fields:["key","summary","description"])
preconditions(limit:10){results{jira(fields:["summary"])}}steps{action result}}}}"""

SKIP_TYPES = {"Python Test", "Cucumber Test", "Generic Test", "Automated"}


def _parse_jira(raw) -> dict:
    return json.loads(raw) if isinstance(raw, str) else (raw or {})


def search(query: str | None = None, limit: int = 50) -> list[dict]:
    if not all([query, XRAY_CLIENT_ID, XRAY_CLIENT_SECRET]):
        return []

    token = requests.post(
        AUTH_URL,
        json={"client_id": XRAY_CLIENT_ID, "client_secret": XRAY_CLIENT_SECRET},
        timeout=30,
    ).json()

    if re.match(r"^[A-Z]{2,}-\d+$", query.upper()):
        jql = f'key = "{query.upper()}"'
    else:
        jql = f'type = "Test" AND status = "Done" AND summary ~ "{query}"'
        if XRAY_JQL:
            jql = f'{XRAY_JQL} AND {jql}'

    resp = requests.post(
        GQL_URL,
        json={"query": GQL, "variables": {"jql": jql, "limit": limit}},
        headers={"Authorization": f"Bearer {token}"},
        timeout=60,
    )
    resp.raise_for_status()
    data = resp.json()

    if "errors" in data:
        return []

    results = []
    for t in data.get("data", {}).get("getTests", {}).get("results", []):
        if t.get("testType", {}).get("name") in SKIP_TYPES or not t.get("steps"):
            continue

        j = _parse_jira(t.get("jira"))
        pcs = t.get("preconditions", {}).get("results", [])
        pc = _parse_jira(pcs[0].get("jira")) if pcs else {}
        steps = t.get("steps", [])

        results.append({
            "test_id": j.get("key", "N/A"),
            "title": j.get("summary", "N/A"),
            "requirement": j.get("description", "N/A"),
            "preconditions": pc.get("summary", "N/A"),
            "steps": [f"{i + 1}. {s.get('action', 'N/A')}" for i, s in enumerate(steps)],
            "expected_results": [f"{i + 1}. {s.get('result', 'N/A')}" for i, s in enumerate(steps)],
            "priority": "N/A",
            "risk": "N/A",
        })

    return results


if __name__ == "__main__":
    query = " ".join(sys.argv[1:]) or None
    for item in search(query):
        print(f"Test ID: {item['test_id']}\nTitle: {item['title']}\n")

