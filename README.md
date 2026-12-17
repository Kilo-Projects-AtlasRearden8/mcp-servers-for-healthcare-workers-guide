# MCP Servers for Healthcare Workers

A beginner-friendly manual and three file-based MCP (Model Context Protocol) servers for nurses and clinic staff who want a local AI assistant that can read their shift notes, supply lists, and CE credits — without copy-pasting between AI chat and spreadsheets every morning.

Written by Dylan Asdale and published by **Asdale Dynamics, LLC** (Indiana, formed October 2026). Education and organization only — never medical advice.

---

## The problem this solves

Today, if you want a local AI to help with your shift notes, supply list, or CE credits, you're probably doing what most healthcare workers do: copy-pasting text between an AI chat window and spreadsheets or printouts. It's slow, repetitive, and easy to make mistakes.

This project gives you three small programs called **MCP servers**. Each one reads a plain file on your own computer and hands the information to a local AI. Instead of copy-pasting, you can just ask:

> "Which of my patients are due for discharge medications tomorrow morning?"
> "Do we have enough nitrile gloves in stock?"
> "Which of my CE credits are expiring soon?"

The AI reads your files through the server and answers in plain English. Nothing leaves your computer unless you choose to share it.

---

## What is included

| Folder | Contents |
|--------|----------|
| `docs/` | Five-part beginner manual in Markdown (3,700+ words): introduction, your first server, supply and CE servers, printable checklist, safety and troubleshooting |
| `site/` | Static HTML version of the manual with working local links and a printable stylesheet |
| `mcp_servers/` | Three Python MCP servers using only the standard library: shift notes, supply list, CE credits — plus an example Claude Desktop client config |
| `data/` | Fictional example data files (shift notes, supply list, CE credits) — safe for practice |
| `tests/` | Pytest test suite — 15 tests, runs offline, no network access |

---

## What it looks like in practice

Here's a sample conversation once your local AI is connected to the shift-notes server:

**You:** "Which patients are due for discharge medications tomorrow?"

**AI:** (calls `search_shift_notes` with keyword "discharge")

**Server:** returns the matching lines from your shift notes file.

**AI:** "Based on your shift notes, the following patients have discharge medications due tomorrow: A. Bennett (Room 312) — acetaminophen 500 mg PO; R. Okafor (Room 314) — discharge meds review with pharmacy; M. Dubois (Room 316) — discharge medications being reconciled."

No copy-pasting. No spreadsheets. Just a question and an answer, all running on your own computer.

---

## Usage

You need Python 3 and nothing else — no `pip install`, no external packages. The servers use only the Python standard library.

### 1. Open a terminal in this folder

```bash
cd mcp-servers-for-healthcare-workers-guide
```

### 2. Check Python

```bash
python3 --version
```

If you see something like `Python 3.11.x` or `Python 3.13.x`, you're ready.

### 3. Run the shift-notes server

```bash
python3 mcp_servers/shift_notes_server.py
```

In another terminal, try it out:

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

You should see the full shift-notes text come back — read locally from your file.

### 4. Run the supply list server

```bash
python3 mcp_servers/supply_list_server.py
```

Then call `list_supplies` to see every item, or `check_stock` with an item name (for example `"Sharps container"`) to see if it's OK or LOW — reorder.

### 5. Run the CE credits server

```bash
python3 mcp_servers/ce_credits_server.py
```

Then call `list_ce_credits` to see all your courses, or `credits_due` to see what's expiring.

### 6. Connect to a local AI client

MCP servers are designed to work with an MCP-compatible AI client. Below is an example configuration for **Claude Desktop**. Save it as `claude_desktop_config.json` in your Claude app support folder (the exact location depends on your operating system), replacing `/absolute/path/to/...` with the real path to this project on your computer:

```json
{
  "mcpServers": {
    "shift-notes": {
      "command": "python3",
      "args": ["/absolute/path/to/mcp-servers-for-healthcare-workers-guide/mcp_servers/shift_notes_server.py"]
    },
    "supply-list": {
      "command": "python3",
      "args": ["/absolute/path/to/mcp-servers-for-healthcare-workers-guide/mcp_servers/supply_list_server.py"]
    },
    "ce-credits": {
      "command": "python3",
      "args": ["/absolute/path/to/mcp-servers-for-healthcare-workers-guide/mcp_servers/ce_credits_server.py"]
    }
  }
}
```

A ready-to-edit copy lives at `mcp_servers/claude_desktop_config.example.json`.

Once connected, restart Claude Desktop and you'll be able to ask questions about your shift notes, supplies, and CE credits directly in the chat.

### 7. Run the automated tests

```bash
python3 -m pytest
```

All 15 tests pass offline with no network access.

### 8. Read the manual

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
