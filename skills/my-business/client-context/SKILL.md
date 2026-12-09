---
name: client-context
description: >-
  Create and keep a short, always-current context folder per client (brief, status, tasks,
  contacts, decisions, links to project folders) so any session can pick up a client's work
  instantly. Use when the user says "new client", "add client", "catch me up on <client>",
  "where are we with <client>", "update <client> status", or at the start of client work.
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [my-business, clients, context, status, tasks]
---

# Client Context

## Files (in the ops folder, `clients/<client-slug>/`)
```
BRIEF.md      who they are, goals, audience, services we provide, brand notes, key dates
STATUS.md     current state in 5 lines: phase, health (green/amber/red), last done, next, blockers
TASKS.md      checklist: open tasks with owner and due date; done items move to a dated Done section
CONTACTS.md   names and roles only (no passwords, no private personal data beyond work contact)
DECISIONS.md  dated decisions and approvals ("2026-12-09: client approved homepage v2")
LINKS.md      local project folders (for example D:\projects\<client-folder>), site URLs, report folder
data/  REPORTS/  proposals/
```

## New client
Ask for: name, what they do, goals, services bought, contacts and roles, start date, project folder if it exists. Create the files above from that; leave unknowns as `TBD`.

## Catch up ("where are we with X")
Read STATUS, TASKS (open), the last 5 DECISIONS, and recent notes; answer in: status line, what happened recently, what is next, what is blocked and on whom.

## Update
After any client work or meeting, append to TASKS and DECISIONS, rewrite STATUS (keep 5 lines). Use `meeting-to-tasks` for meeting notes.

## Rules
Never store passwords, API keys, or payment details here; point to where the user keeps them instead. Keep each file short.

## Related Skills
`business-profile-setup`, `my-client-report`, `my-proposal`, `daily-work-os`, `client-health-dashboard`
