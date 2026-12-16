# STATUS

## What was built

A beginner manual and three file-based MCP (Model Context Protocol) servers for nurses and clinic staff who want to connect a local AI to shift notes, supply lists, and CE credits without copy-pasting between AI chat and spreadsheets.

- **idea.md** — project idea with VERDICT: BUILD
- **mcp_servers/mcp_base.py** — stdlib-only JSON-RPC-over-stdio MCP server base
- **mcp_servers/shift_notes_server.py** — reads `data/shift_notes_sample.txt`; tools `read_shift_notes`, `search_shift_notes`
- **mcp_servers/supply_list_server.py** — reads `data/supply_list_sample.csv`; tools `list_supplies`, `check_stock`
- **mcp_servers/ce_credits_server.py** — reads `data/ce_credits_sample.csv`; tools `list_ce_credits`, `credits_due`
- **data/** — fictional example data (shift notes, supply list, CE credits)
- **tests/** — pytest suite, 15 tests, runs offline, no network access
- **docs/** — five-part Markdown manual (3,776 words total): introduction, first server, supply & CE servers, printable checklist, safety & troubleshooting
- **site/** — static HTML mirror of the manual with working local links and printable stylesheet (index, introduction, first-server, servers, checklist, safety, style.css)
- **README.md** — Usage section with copy-paste commands; credits Asdale Dynamics, LLC
- **LICENSE** — MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- **STATUS.md** — this file

## How to run it

Prerequisite: Python 3 (standard library only, no `pip install` needed).

```bash
cd mcp-servers-for-healthcare-workers-guide
python3 --version
python3 mcp_servers/shift_notes_server.py     # then Ctrl+C to stop
python3 mcp_servers/supply_list_server.py
python3 mcp_servers/ce_credits_server.py
```

Each server speaks JSON-RPC on stdin/stdout. Example test drive (save as `try.py` and run `python3 try.py`):

```python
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
```

Read the manual: `docs/01-introduction.md` or open `site/index.html` in a browser. Print `docs/04-printable-checklist.md` for a desk checklist.

Run the tests:

```bash
python3 -m pytest
```

## Verification results

- `python3 -m pytest`: **15 passed** (shift notes: 5, supply list: 6, CE credits: 4), runs offline, no network access
- All local links verified working in `site/*.html` and `docs/*.md`
- No stubs, TODOs, or placeholder content anywhere in the repository
- No secrets, API keys, or personal data in any file
- No `.github/workflows` files present
- LICENSE copyright line is exactly: `Copyright (c) 2026 Asdale Dynamics, LLC`
- Asdale Dynamics, LLC credited in README.md and across docs/site
- Git initialized; two commits on `main`; nothing pushed, no remote created
- Example data is fictional and marked `FICTIONAL EXAMPLE DATA ONLY (NOT REAL PATIENTS)`
- Safety stance: education and organization only, never medical advice

## Known gaps

- No AI client integration: the manual shows how to run and test the servers by hand; connecting them to a specific local LLM runner is left to the user's choice of MCP-compatible client
- Servers are single-file examples for one user at a time; no multi-user authentication or encryption (data stays on the local machine)
- Data files must be edited by hand in a text editor; no built-in editor UI
- Windows PowerShell heredoc syntax in the manual may need the snippet saved to a file first
- Test data uses fictional patients; replace `data/` files with real (non-identifying) workplace data only after compliance approval
