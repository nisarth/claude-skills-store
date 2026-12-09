---
name: week
description: >-
  Weekly command /week: review the week and plan the next. Wins, misses, client health,
  pipeline and cash, hours by client, and next week's goals written to ops/WEEK.md. Use when
  the user types /week or says "weekly review", "plan next week", or "how did this week go".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [daily-commands, weekly-review, planning, clients]
---

# /week

1. Read this week's `TODAY.md` sections, `WEEK.md`, every `clients/*/STATUS.md` and `TASKS.md`, and proposals in `clients/*/proposals/` from this week.
2. Review:
   - **Wins and misses** against last week's goals
   - **Client health** table (green / amber / red, why, action) using `client-health-dashboard` method
   - **Pipeline**: proposals sent, waiting, won, lost
   - **Time**: hours by client vs plan; flag over-servicing (`job-profitability-analyzer`)
   - **Money**: invoices due or overdue if the user keeps a list (`cowork-invoice-chaser` method, drafts only)
3. Plan: 3 goals for next week, top 1 to 2 per client, anything to say no to.
4. Write next week's section in `WEEK.md`; tidy: move stale files to `_archive/` only with the user's OK.

Output: one screen. Offer `my-client-report` for any client whose month ends this week.
