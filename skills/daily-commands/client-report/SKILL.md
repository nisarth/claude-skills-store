---
name: client-report
description: >-
  Command /client-report <client> [month]: produce that client's report as a Word or
  PowerPoint file in one go, using my-client-report with the user's format, voice and the data
  exports in the client's folder. Use when the user types /client-report or says
  "report for <client>".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [daily-commands, reporting, clients]
---

# /client-report <client> [month]

1. Resolve the client: match the name to `ops/clients/<slug>/` (ask if ambiguous). Month defaults to last month.
2. Check inputs: `profile/report-format.md`, client `BRIEF.md`, `STATUS.md`, done tasks, and `data/<yyyy-mm>/`. If data is missing, say exactly which exports to drop in (for example Search Console performance CSV, GA4 traffic export, ads export) and continue with what exists, marking missing KPIs.
3. Run `my-client-report` end to end.
4. Output: file paths (.md plus .docx or .pptx), the 3-bullet summary, missing data list. Do not send.
