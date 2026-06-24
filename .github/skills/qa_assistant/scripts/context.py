"""Collect results from confluence and xray clients and append to references/context.md."""

import sys
from pathlib import Path

from scripts import confluence_client, xray_client

BASE_DIR = Path(__file__).resolve().parent.parent
CONTEXT_FILE = BASE_DIR / "references" / "context.md"


def format_item(item: dict) -> str:
    """Format a single item as Title/URL/Summary block."""
    title = item.get("title", "N/A")
    url = item.get("url", "N/A")
    summary = item.get("summary", "N/A")
    return f"Title: {title}\nURL: {url}\nSummary: {summary}"


def format_test(item: dict) -> str:
    """Format a single Xray test in create_tests.md output format."""
    lines = [
        f"Test ID: {item.get('test_id', 'N/A')}",
        f"Title: {item.get('title', 'N/A')}",
        f"Requirement: {item.get('requirement', 'N/A')}",
        f"Preconditions: {item.get('preconditions', 'N/A')}",
        "Steps:",
    ]
    lines.extend(item.get("steps") or ["1. N/A"])
    lines.append("Expected Results:")
    lines.extend(item.get("expected_results") or ["1. N/A"])
    lines.append(f"Priority: {item.get('priority', 'N/A')}")
    lines.append(f"Risk: {item.get('risk', 'N/A')}")
    return "\n".join(lines)


def collect_and_append(query: str | None = None) -> str:
    """Collect results from clients and append to context.md."""
    # Collect from confluence_client
    confluence_results = confluence_client.search(query) if query else confluence_client.search()

    # Collect from xray_client
    xray_results = xray_client.search(query) if query else xray_client.search()

    if not confluence_results and not xray_results:
        return ""

    # Format all results
    confluence_blocks = [format_item(item) for item in confluence_results] if confluence_results else []
    xray_blocks = [format_test(item) for item in xray_results] if xray_results else []
    formatted_blocks = confluence_blocks + xray_blocks
    new_content = "\n\n".join(formatted_blocks)

    # Append to context.md
    existing = CONTEXT_FILE.read_text(encoding="utf-8") if CONTEXT_FILE.exists() else ""
    separator = "\n\n" if existing.strip() else ""
    CONTEXT_FILE.write_text(existing + separator + new_content, encoding="utf-8")

    return new_content


if __name__ == "__main__":
    query = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else None
    result = collect_and_append(query)
    if result:
        print(result)
    else:
        print("No results found.")
