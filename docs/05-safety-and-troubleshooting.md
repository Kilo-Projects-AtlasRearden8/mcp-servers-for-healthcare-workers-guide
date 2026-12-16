# Safety and Troubleshooting

**By Dylan Asdale and Asdale Dynamics, LLC** — Education and organization only. Never medical advice.

---

## The most important rule: never medical advice

This guide, the example servers, and the sample data files are for **education and organization only**. They do not diagnose conditions, recommend treatments, or tell you how to care for any patient. Clinical decisions always belong to you and your care team, using your organization's approved protocols.

The sample data files contain fictional patients only. They are not real medical records.

---

## Privacy rules for healthcare workers

Healthcare data is sensitive. Follow these rules whenever you use local AI with work files:

1. **Never put real patient data into a public AI.** Do not paste patient names, birth dates, medical record numbers, phone numbers, addresses, or any identifying health information into an AI chat unless your compliance or IT department has explicitly approved it.
2. **These servers run locally.** The MCP servers in this guide read files on your own computer and do not transmit data by themselves. However, the AI client you connect them to might send data elsewhere. Check your AI client's privacy settings before connecting it to work files.
3. **Use fictional data for practice.** The `data/` folder contains example files with made-up patients. Practice with those until you are certain about your workplace's rules.
4. **Back up your files.** Copy your `data/` folder to approved storage regularly so you do not lose shift notes, supply lists, or CE records.
5. **When in doubt, ask.** Your organization's compliance officer, IT department, or nurse informaticist can tell you what is allowed.

---

## Common problems and fixes

### "python3: command not found"

Python is not installed or not on your PATH.

- **Fix:** Install Python from python.org. On Windows, check the box "Add Python to PATH" during installation. Then open a new terminal and try `python3 --version` again. If only `python` works, use `python` instead of `python3` throughout this guide.

### "No such file or directory: mcp_servers/shift_notes_server.py"

You are not in the project folder.

- **Fix:** Run `cd mcp-servers-for-healthcare-workers-guide` (or wherever you saved the project), then `ls` (Mac/Linux) or `dir` (Windows) to confirm you see the `mcp_servers` folder.

### The server starts but nothing happens

That is normal. MCP servers wait for messages and do not print a welcome banner. Send it an `initialize` request (see Lesson 2) to confirm it is alive.

### The server returns an error for a tool I called

- Check the tool name spelling: `read_shift_notes`, `search_shift_notes`, `list_supplies`, `check_stock`, `list_ce_credits`, `credits_due`.
- Check that you provided required arguments (for example, `keyword` for search, `item_name` for check_stock).
- Confirm the data file exists in the `data/` folder.

### Search returns no matches

- The search is case-insensitive, but the keyword must appear somewhere in the line.
- Try a broader keyword (try "med" instead of "discharge medications").
- Confirm your notes file actually contains the word you are searching for.

### check_stock says OK when I expect LOW

- The server compares `quantity` to `reorder_level` in your CSV. An item is LOW only when quantity is less than or equal to the reorder level.
- Open `data/supply_list_sample.csv` and check the numbers for that item.

### credits_due returns nothing

- The server lists credits whose `status` is `due`, `expiring`, or `expired`. If all your credits say `current`, the list will be empty.
- Update the `status` column in `data/ce_credits_sample.csv` when a credit comes due.

### I edited a data file but the server still shows old data

- Some editors save files with different encoding. Save as UTF-8 plain text.
- Restart the server after editing any data file or server file so changes take effect.

### I accidentally put real patient data in a file

- Delete the file or remove the patient data immediately.
- Notify your compliance or IT department per your organization's breach policy.
- Do not connect an AI client to the file until it has been cleaned.

---

## Where to get help

- Read this guide again from the beginning — most problems are solved by following the steps in order.
- Check the printable checklist ([04-printable-checklist.md](./04-printable-checklist.md)) to make sure nothing was skipped.
- The project's automated tests confirm the servers work: run `python3 -m pytest` in the project folder. If the tests fail, something in the code changed — copy the files again from a fresh download.
- Your organization's IT or compliance department is the right place for workplace-specific questions about AI and patient data.

---

**This manual was written by Dylan Asdale and is published by Asdale Dynamics, LLC (Indiana, formed October 2026). Education and organization only — never medical advice.**
