"""Pytest helpers for launching the stdio MCP servers under test."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict

import pytest

SERVERS_DIR = Path(__file__).resolve().parent.parent / "mcp_servers"


class MCPClient:
    """Tiny JSON-RPC-over-stdio client for testing one server process."""

    def __init__(self, server_path: Path) -> None:
        self._proc = subprocess.Popen(
            [sys.executable, str(server_path)],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            text=True,
            bufsize=1,
        )

    def send(self, method: str, params: Dict[str, Any] | None = None, req_id: int = 1) -> Dict[str, Any]:
        """Send one request and return the parsed response."""
        assert self._proc.stdin is not None
        assert self._proc.stdout is not None
        request = {"jsonrpc": "2.0", "id": req_id, "method": method, "params": params or {}}
        self._proc.stdin.write(json.dumps(request) + "\n")
        self._proc.stdin.flush()
        line = self._proc.stdout.readline()
        assert line, f"Server closed stdout for method {method}"
        return json.loads(line)

    def close(self) -> None:
        if self._proc.poll() is None:
            self._proc.terminate()
            try:
                self._proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                self._proc.kill()


@pytest.fixture
def shift_notes_client():
    client = MCPClient(SERVERS_DIR / "shift_notes_server.py")
    yield client
    client.close()


@pytest.fixture
def supply_client():
    client = MCPClient(SERVERS_DIR / "supply_list_server.py")
    yield client
    client.close()


@pytest.fixture
def ce_client():
    client = MCPClient(SERVERS_DIR / "ce_credits_server.py")
    yield client
    client.close()
