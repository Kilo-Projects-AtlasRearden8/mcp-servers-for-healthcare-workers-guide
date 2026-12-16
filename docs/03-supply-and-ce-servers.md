# Supply List and CE Credits Servers

**By Dylan Asdale and Asdale Dynamics, LLC** — Education and organization only. Never medical advice.

---

## What you will do in this lesson

You already have a shift-notes server running. In this lesson you will add two more:

- **Supply list server** — answers "what supplies do we have?" and "is item X low on stock?"
- **CE credits server** — answers "what CE credits do I have?" and "which credits are due or expiring?"

Each server reads its own plain file in the `data/` folder. Estimated time: 15 minutes.

---

## Step 1: Look at the example data files

Open these two files in a text editor:

- `data/supply_list_sample.csv`
- `data/ce_credits_sample.csv`

Both are CSV files — plain text tables where each line is one record and columns are separated by commas.

**Supply list** columns: item, quantity, unit, reorder_level, location. Example:

```
Nitrile gloves (size M),12,boxes,4,Supply closet A
Sharps container,1,each,1,Med room
```

If `quantity` is less than or equal to `reorder_level`, the server will report the item as **LOW — reorder**.

**CE credits** columns: course, provider, credits, date_completed, expires, status. Example:

```
Domestic Violence Recognition,NurseEd,2,2025-11-05,2026-11-05,due
Fall Prevention in Acute Care,HealthCE,1,2025-09-12,2026-09-12,expiring
```

If `status` is `due`, `expiring`, or `expired`, the CE server will list it under "credits due or expiring".

These files are fictional examples. Replace them with your own supply list and CE tracker when you use this for real. Never include real patient data.

---

## Step 2: Run the supply list server

Start it in your terminal:

```bash
python3 mcp_servers/supply_list_server.py
```

Then, in a second terminal or with a small Python script like the one in the previous lesson, send:

```bash
{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "list_supplies", "arguments": {}}}
```

You should get back every supply item, its quantity, unit, reorder level, and location.

Now check one item:

```bash
{"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "check_stock", "arguments": {"item_name": "Sharps container"}}}
```

Because the example quantity is 1 and the reorder level is 1, the answer will say `LOW — reorder`. Try `Alcohol prep pads` — quantity 200, reorder 50 — and you will see `OK`.

Stop the server with `Ctrl+C` when you are done testing it.

---

## Step 3: Run the CE credits server

Start it:

```bash
python3 mcp_servers/ce_credits_server.py
```

List all credits:

```bash
{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "list_ce_credits", "arguments": {}}}
```

You will see every course, provider, credit count, completion date, expiration date, and status.

Now see what is due:

```bash
{"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "credits_due", "arguments": {}}}
```

In the example data, "Domestic Violence Recognition" (status: due) and "Fall Prevention in Acute Care" (status: expiring) will appear. Everything marked `current` stays out of the list.

Stop the server with `Ctrl+C`.

---

## Step 4: Putting it together with a local AI

So far you have tested each server by hand with JSON-RPC messages. The real payoff comes when a local AI client connects to all three servers at once. Then you can ask one question and let the AI decide which tools to use:

> "Which patients need discharge medications tomorrow, and do we have enough nitrile gloves in stock?"

The AI would call `search_shift_notes` on the shift-notes server and `check_stock` on the supply server, then combine the answers into one plain-English reply.

Connecting an AI client to MCP servers is covered by the client you choose (for example, a local LLM runner with MCP support). This manual focuses on building and understanding the servers themselves, because once the servers work, any MCP-compatible client can use them.

---

## Step 5: Customizing the servers

You can adapt these servers without being a programmer:

- **Change the data files.** Replace `data/shift_notes_sample.txt`, `data/supply_list_sample.csv`, or `data/ce_credits_sample.csv` with your own files. The servers read them every time they start, so edits take effect immediately.
- **Change file locations.** If you want the servers to read files from a different folder, edit the `DATA_DIR` line at the top of each server file (`mcp_servers/*_server.py`). You only need to change one line per server.
- **Add more tools.** Each server file has a `build_server()` function where tools are registered. Copy an existing tool block and change the name, description, and handler function to add new capabilities.

If you edit a server file, save it and restart the server to test your changes.

---

## Next step

You now have three working servers. Before you use them daily, print the checklist and review the safety rules.

Continue to [Printable Checklist](./04-printable-checklist.md).

---

Credit: This manual was written by Dylan Asdale and is published by Asdale Dynamics, LLC (Indiana, formed October 2026).
