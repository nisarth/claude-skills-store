---
name: today
description: >-
  Daily command /today: plan the day in two minutes. Rolls over unfinished tasks, reads this
  week's goals and every client's status, proposes the 3 outcomes that matter most and a
  time-blocked schedule, and writes ops/TODAY.md. Use when the user types /today or says
  "plan my day", "what should I do today", or "start my day".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [daily-commands, planning, productivity]
---

# /today

1. Find the ops folder (`OPS_HOME`, else nearest `ops/` in this folder or a parent; if none, offer `business-profile-setup`). If the runner exists, the user may already have run `scripts/daily/start-day.ps1`, which rolls tasks over; otherwise roll over yourself: move unchecked items from yesterday's section of `TODAY.md` into today's.
2. Read `WEEK.md`, `TASKS.md`, and `clients/*/STATUS.md` (health and next steps) and `clients/*/TASKS.md` items due today or overdue.
3. Ask one question only if needed: "Any fixed meetings or hard deadlines today?"
4. Propose:
   - **Top 3 outcomes** (finished results, not activities), ranked by deadline, money and client health
   - **Schedule**: focus blocks of 60 to 90 minutes, admin block for inbox, buffer before calls
   - **For each block**: the skill or playbook to use (route like `daily-work-os`)
   - **Not today**: what you are consciously deferring
5. Write it under a `## <yyyy-mm-dd>` heading at the top of `TODAY.md` after the user confirms or edits.

Output stays short: fits on one screen.
