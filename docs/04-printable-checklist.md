# Printable Checklist: Running Your MCP Servers

**By Dylan Asdale and Asdale Dynamics, LLC** — Education and organization only. Never medical advice.

---

Print this page and keep it at your desk or nurses' station. Check each box as you complete it.

---

## Before you begin

- [ ] I have Python installed (`python3 --version` shows a version number).
- [ ] I have the project folder open in a terminal.
- [ ] I know this is education and organization only — never medical advice.
- [ ] I will not put real patient names or identifying data into the example files.

---

## Day one: get the first server running

- [ ] Open a terminal in the project folder.
- [ ] Run `python3 --version` to confirm Python is available.
- [ ] Look at `data/shift_notes_sample.txt` (fictional example data).
- [ ] Start the server: `python3 mcp_servers/shift_notes_server.py`
- [ ] In another terminal, run `initialize` and confirm the server answers.
- [ ] Run `tools/list` and confirm `read_shift_notes` and `search_shift_notes` appear.
- [ ] Run `read_shift_notes` and confirm the full notes come back.
- [ ] Run `search_shift_notes` with keyword "discharge" and confirm matching lines return.
- [ ] Stop the server with `Ctrl+C`.

---

## Day two: add supplies and CE credits

- [ ] Start the supply server: `python3 mcp_servers/supply_list_server.py`
- [ ] Run `list_supplies` and confirm your items appear.
- [ ] Run `check_stock` for one item and confirm it says OK or LOW — reorder.
- [ ] Stop the supply server.
- [ ] Start the CE server: `python3 mcp_servers/ce_credits_server.py`
- [ ] Run `list_ce_credits` and confirm your courses appear.
- [ ] Run `credits_due` and confirm due/expiring courses appear.
- [ ] Stop the CE server.

---

## Weekly habit

- [ ] Open each data file and check that it still matches your current notes, supplies, and CE credits.
- [ ] Add new shift notes, supplies, or completed courses to the right file.
- [ ] Re-run `credits_due` before your CE renewal deadline.
- [ ] Back up the `data/` folder (copy it to a USB drive or your organization's approved storage).

---

## Safety reminders (never skip)

- [ ] Example data is fictional. Do not treat it as real patient information.
- [ ] Never paste real patient names, birth dates, medical record numbers, or other identifying health data into an AI chat unless your compliance or IT department has approved it.
- [ ] These servers run locally on your computer. They do not send data to the internet by themselves — but the AI client you connect them to might. Check your AI client's privacy settings.
- [ ] This guide never gives medical advice. Clinical decisions belong to you and your care team.

---

## When something does not work

See [Safety and Troubleshooting](./05-safety-and-troubleshooting.md) for common problems and fixes.

---

**Project:** MCP Servers for Healthcare Workers  
**Credit:** Dylan Asdale, Asdale Dynamics, LLC (Indiana, formed October 2026)  
**Version:** 1.0 — Education and organization only
