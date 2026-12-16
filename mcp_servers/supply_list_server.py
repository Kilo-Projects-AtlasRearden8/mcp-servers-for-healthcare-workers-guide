"""File-based MCP server: clinic supply list.

Reads supplies from data/supply_list_sample.csv. Example data is entirely
fictional. Education and organization only -- never medical advice.
"""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Dict, List

from mcp_base import MCPStdioServer

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
SUPPLIES_FILE = DATA_DIR / "supply_list_sample.csv"


def _load_supplies() -> List[Dict[str, str]]:
    if not SUPPLIES_FILE.exists():
        return []
    with SUPPLIES_FILE.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def list_supplies() -> str:
    """Return every supply item with quantity and location."""
    supplies = _load_supplies()
    if not supplies:
        return "(no supply list found)"
    lines = ["Supply list:"]
    for item in supplies:
        lines.append(
            f"- {item.get('item', '')}: {item.get('quantity', '')} {item.get('unit', '')} "
            f"(reorder at {item.get('reorder_level', '')}) - {item.get('location', '')}"
        )
    return "\n".join(lines)


def check_stock(item_name: str = "") -> str:
    """Return stock information for one supply item."""
    item_name = (item_name or "").strip().lower()
    if not item_name:
        return "Provide a supply item name."
    for item in _load_supplies():
        if item.get("item", "").strip().lower() == item_name:
            quantity = item.get("quantity", "")
            reorder = item.get("reorder_level", "")
            status = "LOW - reorder" if int(quantity or 0) <= int(reorder or 0) else "OK"
            return (
                f"{item.get('item', '')}: {quantity} {item.get('unit', '')} "
                f"at {item.get('location', '')} -- {status}"
            )
    return f"No supply item named '{item_name}' found."


def build_server() -> MCPStdioServer:
    server = MCPStdioServer("supply-list-server", "1.0.0")
    server.add_tool(
        name="list_supplies",
        description="List all clinic supplies with quantities and locations.",
        input_schema={"type": "object", "properties": {}, "additionalProperties": False},
        handler=list_supplies,
    )
    server.add_tool(
        name="check_stock",
        description="Check the stock level of one supply item.",
        input_schema={
            "type": "object",
            "properties": {"item_name": {"type": "string"}},
            "required": ["item_name"],
            "additionalProperties": False,
        },
        handler=check_stock,
    )
    return server


def main() -> None:
    build_server().run()


if __name__ == "__main__":
    main()
