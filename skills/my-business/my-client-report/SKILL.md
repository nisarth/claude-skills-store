---
name: my-client-report
description: >-
  Build a client's monthly (or weekly) report in the user's own format: work done, results
  and KPIs (traffic, rankings, leads, sales, social), insights, next month's plan, saved as
  Word or PowerPoint in the client's folder. Use when the user says "client report",
  "monthly report for <client>", "report for <client>", or "what did we do for <client>".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [my-business, reporting, clients, kpi, docx, pptx]
---

# My Client Report

## Step 1: Gather inputs
- Format: `profile/report-format.md` (default sections below if missing)
- Client: `clients/<client>/BRIEF.md`, `STATUS.md`, `TASKS.md` (done items), and the log in `TODAY.md` history if kept
- Numbers: ask the user to drop exports into `clients/<client>/data/<yyyy-mm>/` (for example Search Console, GA4, ads, social CSVs). Use only numbers from these files; never estimate KPIs.

## Step 2: Analyse
Compare with last period if last month's report exists. For each KPI: value, change, and one sentence on why. Use `campaign-analytics`, `performance-report` or `seo-drift` methods where they fit.

## Step 3: Write
Default sections: 1) summary in 3 bullets, 2) work completed, 3) results and KPIs table, 4) what it means, 5) issues and risks, 6) next month's plan, 7) what we need from you. Voice: `my-brand-voice`. Plain language; no jargon without a one-line explanation.

## Step 4: Produce
Save `clients/<client>/REPORTS/<yyyy-mm>-report.md`, then .docx or .pptx via `office-files-playbook` (use `templates/report.docx` or `report.pptx` if present). Charts only from real data. Run `quality-gate`.

## Output
File paths, the 3-bullet summary, and any KPI that had no data (listed, not guessed). Do not send it.

## Related Skills
`client-context`, `weekly-business-report`, `client-health-dashboard`, `office-files-playbook`, `my-brand-voice`
