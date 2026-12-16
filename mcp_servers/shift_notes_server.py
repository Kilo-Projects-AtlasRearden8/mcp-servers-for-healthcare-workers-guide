"""File-based MCP server: shift notes for healthcare workers.

Reads shift notes from a plain text file in the data folder. Example data is
entirely fictional; replace data/shift_notes_sample.txt with your own notes.
Never paste real patient data into a public AI. Education and organization
only -- never medical advice.
"""

from __future__ import annotations

from pathlib import Path

from mcp_base import MCPStdioServer

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
NOTES_FILE = DATA_DIR / "shift_notes_sample.txt"


def _read_all_notes() -> str:
    if not NOTES_FILE.exists():
        return "(no shift notes file found)"
    return NOTES_FILE.read_text(encoding="utf-8")


def read_shift_notes() -> str:
    """Return the full contents of the shift notes file."""
    return _read_all_notes()


def search_shift_notes(keyword: str = "") -> str:
    """Return shift-note lines containing keyword (case-insensitive)."""
    text = _read_all_notes()
    keyword = (keyword or "").strip()
    if not keyword:
        return "Provide a keyword to search for."
    matches = [line for line in text.splitlines() if keyword.lower() in line.lower()]
    if not matches:
        return f"No notes matched '{keyword}'."
    return "\n".join(matches)


def build_server() -> MCPStdioServer:
    server = MCPStdioServer("shift-notes-server", "1.0.0")
    server.add_tool(
        name="read_shift_notes",
        description="Read the full shift notes file.",
        input_schema={"type": "object", "properties": {}, "additionalProperties": False},
        handler=read_shift_notes,
    )
    server.add_tool(
        name="search_shift_notes",
        description="Search shift notes for a keyword.",
        input_schema={
            "type": "object",
            "properties": {"keyword": {"type": "string"}},
            "required": ["keyword"],
            "additionalProperties": False,
        },
        handler=search_shift_notes,
    )
    return server


def main() -> None:
    build_server().run()


if __name__ == "__main__":
    main()
