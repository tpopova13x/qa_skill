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


def search(query: str | None = None, limit: int = 50) -> list[dict]:
    if not query or not XRAY_CLIENT_ID or not XRAY_CLIENT_SECRET:
        return []

    token = requests.post(
        AUTH_URL,
        json={"client_id": XRAY_CLIENT_ID, "client_secret": XRAY_CLIENT_SECRET},
        timeout=30,
    ).json()

    if re.match(r"^[A-Z]{2,}\-\d+$", query.upper()):
        jql = f'key = "{query.upper()}"'
    else:
        jql = f'type = "Test" AND status = "Done" AND summary ~ "{query}"'
        m = re.search(r'project\s*=\s*[\'\"]([^\'\"]+)', XRAY_JQL, re.I)
        if m:
            jql = f'project = "{m.group(1)}" AND {jql}'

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
        test_type = t.get("testType", {}).get("name", "")
        if test_type in {"Python Test", "Cucumber Test", "Generic Test", "Automated"}:
            continue
        # Skip tests with no steps (automated tests without manual steps)
        if not t.get("steps"):
            continue

        j = json.loads(t["jira"]) if isinstance(t.get("jira"), str) else t.get("jira", {})
        pcs = t.get("preconditions", {}).get("results", [])
        pc = (
            json.loads(pcs[0].get("jira"))
            if pcs and isinstance(pcs[0].get("jira"), str)
            else (pcs[0] if pcs else {})
        )
        steps = t.get("steps", [])

        results.append(
            {
                "test_id": j.get("key", "N/A"),
                "title": j.get("summary", "N/A"),
                "requirement": j.get("description", "N/A"),
                "preconditions": pc.get("summary", "N/A") if pc else "N/A",
                "steps": [f"{i + 1}. {s.get('action', 'N/A')}" for i, s in enumerate(steps)],
                "expected_results": [f"{i + 1}. {s.get('result', 'N/A')}" for i, s in enumerate(steps)],
                "priority": "N/A",
                "risk": "N/A",
            }
        )

    return results


if __name__ == "__main__":
    query = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else None
    for item in search(query):
        print(f"Test ID: {item['test_id']}\nTitle: {item['title']}\n")
