# Your First MCP Server: Shift Notes

**By Dylan Asdale and Asdale Dynamics, LLC** — Education and organization only. Never medical advice.

---

## What you will do in this lesson

You will run your first MCP server on your own computer. It will read the example shift-notes file in this project and answer questions from you. By the end, you will have:

1. Checked that Python is installed.
2. Started the shift-notes MCP server.
3. Asked it to read your notes and search for a keyword.
4. Seen the answer come back from a local program, not from a website.

Estimated time: 20 minutes. No coding required.

---

## Step 0: Open a terminal

All of the commands in this guide run in a **terminal** (also called a command prompt or console).

- On Windows: press the Windows key, type "PowerShell", and open Windows PowerShell.
- On Mac: press Command+Space, type "Terminal", and open Terminal.
- On Linux: open your terminal application.

Leave this terminal open. You will come back to it.

---

## Step 1: Get the project files

If you already have this folder on your computer, skip to Step 2. Otherwise, download or clone the repository from GitHub and open it in your terminal:

```bash
cd mcp-servers-for-healthcare-workers-guide
```

You should see folders named `data`, `docs`, `mcp_servers`, `site`, and `tests`. If you do not, you are in the wrong folder — look around with `ls` (Mac/Linux) or `dir` (Windows) until you find them.

---

## Step 2: Check that Python is installed

The servers in this guide are written in Python and use only the Python standard library, so you do not need to install anything else.

In your terminal, run:

```bash
python3 --version
```

If you see something like `Python 3.11.x` or `Python 3.13.x`, you are ready. If `python3` is not found, try `python --version`. If neither works, install Python from python.org and try again.

---

## Step 3: Look at the example shift-notes file

Open `data/shift_notes_sample.txt` in any text editor (Notepad, TextEdit, VS Code, whatever you use). You will see fictional shift notes for a make-believe med-surg unit. The first line says:

```
SHIFT NOTES SAMPLE -- FICTIONAL EXAMPLE DATA ONLY (NOT REAL PATIENTS)
```

That warning matters. This file is an example. When you use this for real, you will replace it with your own notes file — and you will never put real patient names or identifying data into it unless your workplace has approved it.

Save and close the file. We will not change it.

---

## Step 4: Start the shift-notes server

The server program lives at `mcp_servers/shift_notes_server.py`. Start it with:

```bash
python3 mcp_servers/shift_notes_server.py
```

When the server starts, it will look like nothing happened. That is normal — MCP servers wait for messages on standard input and do not print anything until they receive a request. Keep it running and open a **second terminal window**.

In the second terminal, go to the same project folder. We will send the server a few requests by hand so you can see exactly how it works.

---

## Step 5: Test the server with initialize

MCP starts with an `initialize` message. Type this into your second terminal (one line):

```bash
printf '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-12","capabilities":{}}}\n' | python3 mcp_servers/shift_notes_server.py
```

Wait — that starts a *new* server and sends one message. Since we already started one in the first terminal, let us test differently. Open the second terminal and run:

```bash
python3 - <<'PY'
import json, subprocess, sys

proc = subprocess.Popen(
    [sys.executable, "mcp_servers/shift_notes_server.py"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    text=True,
)

def send(msg):
    proc.stdin.write(json.dumps(msg) + "\n")
    proc.stdin.flush()
    return proc.stdout.readline()

print(send({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}))
print(send({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}))
print(send({"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "read_shift_notes", "arguments": {}}}))

proc.stdin.close()
proc.wait()
PY
```

You should see three JSON responses. The last one contains the full shift-notes text. That means the server read your file and sent it back — locally, on your machine.

If you are on Windows PowerShell and the heredoc syntax above does not work, save the snippet as `test_server.py` in the project folder and run `python3 test_server.py` instead.

---

## Step 6: Search the notes

Now search for a keyword. Replace `read_shift_notes` in the snippet above with `search_shift_notes` and add arguments:

```python
{"name": "search_shift_notes", "arguments": {"keyword": "discharge"}}
```

Run it again. You should get back only the lines that mention discharge medications — not the whole file. Try other keywords like "knee" or "pneumonia" to see what matches.

---

## Step 7: What just happened

You ran a real MCP server. Here is the anatomy:

- `mcp_servers/shift_notes_server.py` — the server program.
- `data/shift_notes_sample.txt` — the file it reads.
- `mcp_base.py` — the shared helper that handles the MCP protocol (you do not need to edit this).
- JSON-RPC — the message format the AI and server use to talk to each other.

The server does three things:

1. `initialize` — introduces itself as "shift-notes-server".
2. `tools/list` — advertises two tools: `read_shift_notes` and `search_shift_notes`.
3. `tools/call` — runs a tool and returns the result as text.

A local AI client would do exactly what your test script did: start the server, ask for its tools, and call them when you ask a question.

---

## Step 8: Stop the server

If you started the server in a terminal in Step 4, press `Ctrl+C` in that terminal to stop it.

---

## Next step

You have one server running. Next, add the supply list and CE credits servers so your AI can check stock and training credits too.

Continue to [Supply List and CE Credits Servers](./03-supply-and-ce-servers.md).

---

Credit: This manual was written by Dylan Asdale and is published by Asdale Dynamics, LLC (Indiana, formed October 2026).
