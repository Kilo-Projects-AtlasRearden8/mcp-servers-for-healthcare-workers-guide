"""Base stdio MCP server for beginner file-based examples.

Handles the JSON-RPC-over-stdio loop so each healthcare-worker server only
needs to declare its tools and handlers. No external dependencies: pure
Python standard library, runs offline.
"""

from __future__ import annotations

import json
import sys
from typing import Any, Callable, Dict, List


class MCPStdioServer:
    """Minimal MCP server speaking JSON-RPC on stdin/stdout."""

    def __init__(self, name: str, version: str) -> None:
        self.name = name
        self.version = version
        self._tools: List[Dict[str, Any]] = []
        self._handlers: Dict[str, Callable[..., str]] = {}

    def add_tool(
        self,
        name: str,
        description: str,
        input_schema: Dict[str, Any],
        handler: Callable[..., str],
    ) -> None:
        """Register one tool with its JSON Schema input and handler."""
        self._tools.append(
            {
                "name": name,
                "description": description,
                "inputSchema": input_schema,
            }
        )
        self._handlers[name] = handler

    # -- protocol -----------------------------------------------------

    def _initialize(self, params: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "protocolVersion": "2025-06-12",
            "capabilities": {"tools": {}},
            "serverInfo": {"name": self.name, "version": self.version},
        }

    def _tools_list(self, params: Dict[str, Any]) -> Dict[str, Any]:
        return {"tools": self._tools}

    def _tools_call(self, params: Dict[str, Any]) -> Dict[str, Any]:
        tool_name = params.get("name")
        arguments = params.get("arguments") or {}
        handler = self._handlers.get(tool_name)
        if handler is None:
            raise ValueError(f"Unknown tool: {tool_name}")
        text = handler(**arguments)
        return {"content": [{"type": "text", "text": text}]}

    def _ping(self, params: Dict[str, Any]) -> Dict[str, Any]:
        return {}

    def _shutdown(self, params: Dict[str, Any]) -> None:
        return None

    def _dispatch(self, method: str, params: Dict[str, Any]) -> Any:
        if method == "initialize":
            return self._initialize(params)
        if method == "tools/list":
            return self._tools_list(params)
        if method == "tools/call":
            return self._tools_call(params)
        if method == "ping":
            return self._ping(params)
        if method == "shutdown":
            return self._shutdown(params)
        raise ValueError(f"Unknown method: {method}")

    def _respond(self, req_id: Any, result: Any) -> None:
        response = {"jsonrpc": "2.0", "id": req_id, "result": result}
        sys.stdout.write(json.dumps(response) + "\n")
        sys.stdout.flush()

    def _error(self, req_id: Any, message: str) -> None:
        response = {
            "jsonrpc": "2.0",
            "id": req_id,
            "error": {"code": -32600, "message": message},
        }
        sys.stdout.write(json.dumps(response) + "\n")
        sys.stdout.flush()

    # -- main loop ----------------------------------------------------

    def run(self) -> None:
        """Read JSON-RPC lines from stdin and write responses to stdout."""
        while True:
            line = sys.stdin.readline()
            if not line:
                break
            line = line.strip()
            if not line:
                continue
            try:
                request = json.loads(line)
            except json.JSONDecodeError:
                continue
            if not isinstance(request, dict):
                continue
            method = request.get("method")
            req_id = request.get("id")
            params = request.get("params") or {}
            try:
                result = self._dispatch(method, params)
            except Exception as exc:  # keep the server alive on tool errors
                if req_id is not None:
                    self._error(req_id, str(exc))
                continue
            if req_id is not None:
                self._respond(req_id, result)
