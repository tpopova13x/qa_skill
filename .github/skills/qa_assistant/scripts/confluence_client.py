#!/usr/bin/env python3
"""Search Confluence space for documentation pages."""

import os
import re
import sys
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env", override=True)

CONFLUENCE_URL = os.environ.get("CONFLUENCE_URL", "")
EMAIL = os.environ.get("email", "")
API_TOKEN = os.environ.get("API_TOKEN", "")
SPACE_KEY = os.environ.get("SPACE_KEY", "")


def html_to_text(html: str) -> str:
    text = re.sub(r"<[^>]+>", " ", html)
    return re.sub(r"\s+", " ", text).strip()


def search(query: str | None = None, limit: int = 10) -> list[dict]:
    if not all([query, CONFLUENCE_URL, EMAIL, API_TOKEN]):
        return []

    cql = f'type=page AND space={SPACE_KEY} AND text ~ "{query}"'
    resp = requests.get(
        f"{CONFLUENCE_URL}/rest/api/content/search",
        auth=(EMAIL, API_TOKEN),
        params={"cql": cql, "limit": limit, "expand": "body.storage"},
        timeout=60,
    )
    resp.raise_for_status()

    results = []
    for page in resp.json().get("results", []):
        html = page.get("body", {}).get("storage", {}).get("value", "")
        results.append({
            "title": page.get("title", "N/A"),
            "url": f"{CONFLUENCE_URL}{page.get('_links', {}).get('webui', '')}",
            "summary": html_to_text(html)[:300] or "N/A",
        })

    return results


if __name__ == "__main__":
    query = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else None
    for item in search(query):
        print(f"Title: {item['title']}\nURL: {item['url']}\nSummary: {item['summary']}\n")
