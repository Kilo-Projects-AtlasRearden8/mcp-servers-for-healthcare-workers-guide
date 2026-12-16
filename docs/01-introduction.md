# MCP Servers for Healthcare Workers: A Beginner Manual

**By Dylan Asdale and Asdale Dynamics, LLC** — Education and organization only. Never medical advice.

---

## What this guide is for

You are a nurse, a clinic staff member, or another healthcare worker. You are not a software developer, and you do not want to be one. You just want a local AI assistant that can read your shift notes, your supply list, and your continuing education (CE) credits — without you copy-pasting between a chat window and a spreadsheet every morning.

That is what this guide helps you build.

You will build three tiny programs called **MCP servers**. Each one reads a plain file on your own computer and answers questions from a local AI:

- **Shift notes server** — reads a shift-notes text file.
- **Supply list server** — reads a supply list CSV file.
- **CE credits server** — reads a CE-credit tracking CSV file.

None of these programs send your data anywhere. They run on your machine, they read files on your machine, and they talk to a local AI running on your machine. Nothing leaves your computer unless you choose to share it.

---

## What MCP means, in plain English

**MCP** stands for Model Context Protocol. Think of it as a universal plug for AI assistants. Instead of every AI needing its own custom connection to every file and app, MCP defines one standard way for an AI to ask, "what tools do you have?" and then use them.

An MCP server is a small program that offers tools. A local AI client (the "host") connects to the server and can call those tools. In this guide, the tools read local files. For example:

- AI: "Which patients are due for discharge medications tomorrow?"
- AI calls the shift notes tool: `search_shift_notes(keyword="discharge")`
- Server: returns the matching lines from your notes file.
- AI: writes the answer back to you in plain English.

The AI never sees your files directly. It only sees what the server chooses to send back. That keeps you in control.

---

## Who this guide is for

This guide is written for:

- Nurses (LPN, RN, NP) who want to try local AI at work
- Clinic staff and medical assistants who manage supplies and scheduling
- Anyone in healthcare who tracks CE credits by hand
- Complete beginners who have never run a Python program

You do not need to know how to code. You do need to be comfortable copying a few commands into a terminal and saving text files. Every step is written out so you can follow along like a recipe.

---

## Education only — never medical advice

This guide and the example servers are for **education and organization only**. They do not diagnose, treat, or recommend care for any patient. The example data files contain fictional patients only — no real patient information is used anywhere in this project.

Never put real patient names, birth dates, medical record numbers, or other identifying health information into an AI chat unless your organization has explicitly reviewed and approved it. When in doubt, ask your compliance or IT department first.

---

## What you will build

| Part | What it does | File |
|------|--------------|------|
| Introduction | This page | `01-introduction.md` |
| Your first MCP server | Install Python, run the shift-notes server, test it | `02-first-mcp-server.md` |
| Supply and CE servers | Add the supply list and CE credits servers | `03-supply-and-ce-servers.md` |
| Printable checklist | One-page checklist to keep at your desk | `04-printable-checklist.md` |
| Safety and troubleshooting | Privacy rules, common problems, where to get help | `05-safety-and-troubleshooting.md` |

The complete code lives in the `mcp_servers/` folder, the example data in `data/`, and the tests in `tests/`. A static HTML version of this manual lives in the `site/` folder.

---

## How to use this guide

1. Read the introduction (this page).
2. Follow `02-first-mcp-server.md` to get your first server running.
3. Add the supply and CE servers in `03-supply-and-ce-servers.md`.
4. Print the checklist in `04-printable-checklist.md` and keep it at your desk.
5. Keep `05-safety-and-troubleshooting.md` handy for privacy rules and common problems.

Each page links to the next, so you can read straight through from start to finish.

---

**Ready to start?** Continue to [Your first MCP server](./02-first-mcp-server.md).

Credit: This manual was written by Dylan Asdale and is published by Asdale Dynamics, LLC (Indiana, formed October 2026).
