"""File-based MCP server: continuing education (CE) credits.

Reads CE credits from data/ce_credits_sample.csv. Example data is entirely
fictional. Education and organization only -- never medical advice.
"""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Dict, List

from mcp_base import MCPStdioServer

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
CE_FILE = DATA_DIR / "ce_credits_sample.csv"


def _load_credits() -> List[Dict[str, str]]:
    if not CE_FILE.exists():
        return []
    with CE_FILE.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def list_ce_credits() -> str:
    """Return every CE credit entry."""
    credits = _load_credits()
    if not credits:
        return "(no CE credits file found)"
    lines = ["CE credits:"]
    for credit in credits:
        lines.append(
            f"- {credit.get('course', '')} ({credit.get('provider', '')}): "
            f"{credit.get('credits', '')} credits, completed "
            f"{credit.get('date_completed', '')}, expires "
            f"{credit.get('expires', '')} -- {credit.get('status', '')}"
        )
    return "\n".join(lines)


def credits_due() -> str:
    """Return CE credits that are due or expiring."""
    credits = _load_credits()
    due = [
        c for c in credits
        if c.get("status", "").strip().lower() in {"due", "expiring", "expired"}
    ]
    if not due:
        return "No CE credits due or expiring."
    lines = ["CE credits due or expiring:"]
    for credit in due:
        lines.append(
            f"- {credit.get('course', '')} ({credit.get('provider', '')}): "
            f"{credit.get('credits', '')} credits, expires "
            f"{credit.get('expires', '')} -- {credit.get('status', '')}"
        )
    return "\n".join(lines)


def build_server() -> MCPStdioServer:
    server = MCPStdioServer("ce-credits-server", "1.0.0")
    server.add_tool(
        name="list_ce_credits",
        description="List all continuing education credits.",
        input_schema={"type": "object", "properties": {}, "additionalProperties": False},
        handler=list_ce_credits,
    )
    server.add_tool(
        name="credits_due",
        description="List CE credits due or expiring.",
        input_schema={"type": "object", "properties": {}, "additionalProperties": False},
        handler=credits_due,
    )
    return server


def main() -> None:
    build_server().run()


if __name__ == "__main__":
    main()
