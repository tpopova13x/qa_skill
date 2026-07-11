"""Collect results from confluence and xray clients and append to references/context.md."""

import sys
from pathlib import Path

import confluence_client
import xray_client

BASE_DIR = Path(__file__).resolve().parent.parent
CONTEXT_FILE = BASE_DIR / "references" / "context.md"


def format_item(item: dict) -> str:
    return f"Title: {item.get('title', 'N/A')}\nURL: {item.get('url', 'N/A')}\nSummary: {item.get('summary', 'N/A')}"


def format_test(item: dict) -> str:
    lines = [
        f"Test ID: {item.get('test_id', 'N/A')}",
        f"Title: {item.get('title', 'N/A')}",
        f"Requirement: {item.get('requirement', 'N/A')}",
        f"Preconditions: {item.get('preconditions', 'N/A')}",
        "Steps:",
        *(item.get("steps") or ["1. N/A"]),
        "Expected Results:",
        *(item.get("expected_results") or ["1. N/A"]),
        f"Priority: {item.get('priority', 'N/A')}",
        f"Risk: {item.get('risk', 'N/A')}",
    ]
    return "\n".join(lines)


def collect_and_append(query: str | None = None) -> str:
    blocks = (
        [format_item(i) for i in confluence_client.search(query)]
        + [format_test(i) for i in xray_client.search(query)]
    )
    if not blocks:
        return ""

    new_content = "\n\n".join(blocks)
    existing = CONTEXT_FILE.read_text(encoding="utf-8") if CONTEXT_FILE.exists() else ""
    separator = "\n\n" if existing.strip() else ""
    CONTEXT_FILE.write_text(existing + separator + new_content, encoding="utf-8")
    return new_content


if __name__ == "__main__":
    query = " ".join(sys.argv[1:]) or None
    print(collect_and_append(query) or "No results found.")

