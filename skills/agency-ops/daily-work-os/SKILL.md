---
name: daily-work-os
description: >-
  A daily, weekly and monthly operating system for running client work (websites, WordPress,
  SEO, marketing, branding, design, video) with AI: plan the day, clear the inbox, do focused
  client work with the right skills, report, invoice and review. Maps each routine to the
  best skills in this store and keeps everything in local files. Use when the user says
  "plan my day", "what should I work on", "daily routine", "weekly review", "client report",
  "end of day", "make my work more efficient", or "organize my week".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [productivity, agency, daily, weekly, clients, reporting]
---

# Daily Work OS

Turn the store's 1200+ skills into a routine. Everything lives in a local `ops/` folder so nothing depends on cloud tools or connectors.

## Folder setup (once)
```
ops/
  TODAY.md        today's plan and log
  WEEK.md         this week's goals and client commitments
  clients/<client>/BRIEF.md, STATUS.md, REPORTS/
  inbox/          exported or pasted emails and messages to triage
  templates/      proposal, SOW, report, invoice templates
```

## Daily (about 20 minutes of overhead)

### Morning: plan (5 min)
- Load `daily-planner` (or `focus-mode`): read `WEEK.md`, each client's `STATUS.md` and `TASKS.md`; pick the 3 outcomes for today and time-block them
- Stress-test anything big with `grill-me` before starting

### Inbox: triage (10 min)
Paste or export messages into `ops/inbox/` (no email connectors in this workspace). Use `cowork-inbox-triage` as the method: classify, draft replies with `internal-email-composer` or `email-drafting`, run `humanizer` on drafts, list decisions for the user. Nothing is sent without the user's explicit yes.

### Focus blocks: client work (route by task)
| Task | Start with |
|---|---|
| Website or WordPress build/fix | `website-build-playbook`, `wordpress-router` |
| SEO work | `seo-audit`, `seo-plan`, `keyword-clustering`, `seo-content-brief` |
| Content, posts, emails | `copywriting`, `content-repurposer`, `social-repurposer`, then `human-touch` |
| Branding, logos | `brand-identity-kit`, `logo-design` |
| Design, landing pages | `frontend-design`, `taste-skill`, `landing-page-copywriter` |
| Images, video | `image-asset-pipeline`, `video-production-pipeline` |
| Store work | `ecommerce-growth-playbook` |
| Automations | `using-n8n-skills-official`, `workflow-automator` |
| Research | `deep-web-research` |
| Word, Excel, PowerPoint deliverables | `office-files-playbook` |
| Anything else | `skills-router` |
Finish every deliverable with `quality-gate`.

### Meetings
Paste notes or transcripts; `meeting-intelligence` or `meeting-notes` for summary and decisions, `meeting-to-tasks` to add action items to the client's `TASKS.md`.

### End of day (5 min)
Update `TODAY.md` log and each touched client's `STATUS.md`: done, blocked, next. Note billable time (`time-tracking`).

## Weekly (Friday, 30 min)
- `weekly-review`: wins, misses, next week's 3 goals per client in `WEEK.md`
- `client-health-dashboard`: flag at-risk clients (late approvals, scope creep, low engagement)
- `weekly-business-report` for yourself: pipeline, revenue, capacity
- Tidy files with `cowork-folder-organizer` (move, never delete; unwanted files go to `_archive/`)

## Monthly
- Client reports: `weekly-business-report` or `activity-report-composer` per client, with SEO and marketing numbers (`campaign-analytics`, `performance-report`); deliver as Word or PowerPoint via `office-files-playbook`
- Invoices and follow-ups: `cowork-invoice-chaser` method on your exported invoice list; drafts only
- Profitability: `job-profitability-analyzer` per client or project; `roi-calculator` for upsell cases
- Expenses: `cowork-expense-audit` on exported statements

## New work
- Lead to proposal: `grill-the-brief`, then `client-proposal-generator`, `sow-generator`, `trade-quote-builder`; check terms with `contract-analyzer` and `contract-redliner` (not legal advice)
- Onboarding: `onboarding-checklist` and `multi-agent-client-onboarding`; create `ops/clients/<client>/`
- Repeatable process: write it once with `cowork-sop-writer` into `ops/templates/`

## Rules
- Skills that mention Cowork, Gmail, Microsoft 365 or scheduled tasks: use their method with local or pasted data; connectors and schedules are not used in this workspace
- No sending, posting, publishing, paying or deleting without the user's explicit yes
- Client data stays in the project folder; no keys or passwords in files

## Related Skills
`skills-router`, `quality-gate`, `human-touch`, `office-files-playbook`, `daily-planner`, `weekly-review`, `task-management`
