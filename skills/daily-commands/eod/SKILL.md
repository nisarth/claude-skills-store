---
name: eod
description: >-
  Daily command /eod: close the day in three minutes. Logs what got done, updates every
  touched client's STATUS and TASKS, notes billable time, lists open loops and sets up
  tomorrow. Use when the user types /eod or says "end of day", "wrap up my day", or
  "log today".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [daily-commands, review, status, time-tracking]
---

# /eod

1. Read today's section of `ops/TODAY.md` and ask: "What did you finish, and anything that did not go to plan?" (skip if the session already shows it).
2. Update today's section: done (checked), not done (with a reason in a few words), time spent per client (for `time-tracking` and invoicing).
3. For each client touched: rewrite `clients/<client>/STATUS.md` (5 lines), tick tasks in `TASKS.md`, add any approvals to `DECISIONS.md`.
4. List **open loops**: replies owed, waiting-on items, promises made today with dates.
5. Draft **tomorrow's first task** so the next `/today` starts fast.

Output: a 5-line day summary plus open loops.
