# MCP Servers for Healthcare Workers

A beginner manual and three file-based MCP (Model Context Protocol) servers for nurses and clinic staff who want to connect a local AI to shift notes, supply lists, and CE credits — without copy-pasting between AI chat and spreadsheets.

Written by Dylan Asdale and published by **Asdale Dynamics, LLC** (Indiana, formed October 2026). Education and organization only — never medical advice.

---

## What is included

| Folder | Contents |
|--------|----------|
| `docs/` | Five-part beginner manual in Markdown (3,700+ words): introduction, first server, supply and CE servers, printable checklist, safety and troubleshooting |
| `site/` | Static HTML version of the manual with working local links and a printable stylesheet |
| `mcp_servers/` | Three Python MCP servers using only the standard library: shift notes, supply list, CE credits |
| `data/` | Fictional example data files (shift notes, supply list, CE credits) |
| `tests/` | Pytest test suite — 15 tests, runs offline, no network access |

---

## Usage

Prerequisites: Python 3 (any recent version). No other installation is required — the servers use only the Python standard library.

### 1. Open a terminal in this folder

```bash
cd mcp-servers-for-healthcare-workers-guide
```

### 2. Check Python

```bash
python3 --version
```

### 3. Run the shift-notes server

```bash
python3 mcp_servers/shift_notes_server.py
```

In another terminal, test it:

```bash
python3 - <<'PY'
import json, subprocess, sys
proc = subprocess.Popen([sys.executable, "mcp_servers/shift_notes_server.py"],
                        stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
def send(m):
    proc.stdin.write(json.dumps(m) + "\n"); proc.stdin.flush()
    return proc.stdout.readline()
print(send({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}))
print(send({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}))
print(send({"jsonrpc": "2.0", "id": 3, "method": "tools/call",
            "params": {"name": "read_shift_notes", "arguments": {}}}))
proc.stdin.close(); proc.wait()
PY
```

### 4. Run the supply list server

```bash
python3 mcp_servers/supply_list_server.py
```

Then call `list_supplies` or `check_stock` with `item_name` set to an item from `data/supply_list_sample.csv` (for example `"Sharps container"`).

### 5. Run the CE credits server

```bash
python3 mcp_servers/ce_credits_server.py
```

Then call `list_ce_credits` or `credits_due`.

### 6. Run the automated tests

```bash
python3 -m pytest
```

All 15 tests pass offline with no network access.

### 7. Read the manual

Start with `docs/01-introduction.md`, or open `site/index.html` in your browser for the static HTML version. Print `docs/04-printable-checklist.md` or `site/checklist.html` to keep at your desk.

---

## Safety

This project is for **education and organization only — never medical advice**. The example data files contain fictional patients only. Never put real patient names or identifying health information into an AI chat unless your compliance or IT department has approved it. See `docs/05-safety-and-troubleshooting.md`.

---

## Credit

Written by Dylan Asdale and published by **Asdale Dynamics, LLC** (Indiana, formed October 2026).

---

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See `LICENSE`.
