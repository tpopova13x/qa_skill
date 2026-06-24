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
SPACE_KEY = os.environ.get("SPACE_KEY", "GPT")


def html_to_text(html: str) -> str:
    """Convert HTML to plain text, preserving code blocks."""
    code_blocks = re.findall(r"<!\[CDATA\[(.+?)\]\]>", html, flags=re.DOTALL)
    text = re.sub(r"<ac:parameter[^>]*>.*?</ac:parameter>", "", html, flags=re.DOTALL)
    text = re.sub(r"<ac:plain-text-body>.*?</ac:plain-text-body>", "\n[CODE]\n", text, flags=re.DOTALL)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text).strip()

    for block in code_blocks:
        text = text.replace("[CODE]", f"\n```\n{block}\n```\n", 1)

    return text


def search(query: str | None = None, limit: int = 10) -> list[dict]:
    """Search Confluence pages by query terms."""
    if not query or not CONFLUENCE_URL or not EMAIL or not API_TOKEN:
        return []

    terms = query.strip().split()
    text_filter = " AND ".join(f'text="{t}"' for t in terms)
    cql = f'type=page AND space={SPACE_KEY} AND ({text_filter})'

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
        content = html_to_text(html)
        summary = re.sub(r"\s+", " ", content).strip()[:300]
        results.append(
            {
                "title": page.get("title", "N/A"),
                "url": f"{CONFLUENCE_URL}{page.get('_links', {}).get('webui', '')}",
                "summary": summary or "N/A",
            }
        )

    return results


if __name__ == "__main__":
    query = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else None
    for item in search(query):
        print(f"Title: {item['title']}\nURL: {item['url']}\nSummary: {item['summary']}\n")
