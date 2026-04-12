---
name: status-report
description: >
  Generate status reports with KPIs, green/yellow/red health indicators, risks,
  and action items. Use when writing a weekly or monthly update for leadership,
  summarizing project health, or surfacing risks needing stakeholder attention.
  Trigger with "status report", "weekly update", "project status", "executive
  summary", or "monthly report".
tags:
  - operations
  - status
  - report
  - kpi
arguments:
  - name: scope
    description: "Scope: project, team, department, company"
    required: false
  - name: period
    description: "Period: this-week, this-month, this-quarter"
    required: false
  - name: audience
    description: "Audience: executive, manager, team, board"
    required: false
---

# Status Report Generator

Generate structured status reports with KPI tracking, health indicators, risk summaries, and action items tailored to audience.

## Workflow

### Step 1: Define Scope and Audience

Scope (project, team, department), period (weekly, monthly, quarterly), audience (adjust detail level), and reference the prior report for continuity.

### Step 2: Gather Data

Project tracking (tasks, milestones, sprints), KPIs against targets, team updates (accomplishments, blockers), risk/issue logs, decisions needed, and external dependencies.

### Step 3: Apply Health Indicators

- **GREEN**: On track, meets/exceeds targets, no significant risks.
- **YELLOW**: At risk, trending below target, management attention needed.
- **RED**: Off track, below target, immediate intervention required.

Apply to: overall, schedule, budget, quality, scope, and team health.

### Step 4: Structure the Report

Lead with health indicator and one-line summary. Highlight changes since last report. Present accomplishments, risks/issues, action items, and decisions needed.

## Output Format

```
## Status Report: [Scope]
**Period**: [Date to Date] | **Overall**: [GREEN / YELLOW / RED]

### Executive Summary
[2-3 sentence overview]

### Health Dashboard
| Dimension | Status | Trend | Notes |
|-----------|--------|-------|-------|
| Schedule | GREEN | --> | On track for milestone |
| Budget | YELLOW | v | Trending 8% over |

### Key Metrics
| KPI | Target | Actual | Status | Trend |
|-----|--------|--------|--------|-------|

### Accomplishments
- [Completed item]

### Risks and Issues
| # | Description | Impact | Status | Mitigation |
|---|-------------|--------|--------|------------|

### Action Items
| # | Action | Owner | Due | Status |
|---|--------|-------|-----|--------|

### Decisions Needed
- [Decision] -- Needed by: [Date]
```

## Examples

**User**: "Write a weekly status report for the platform migration project"
**Action**: Gather sprint data, milestone progress, blockers, and capacity. Score health, highlight completed milestones, flag delays as YELLOW, list decisions for the steering committee.

**User**: "Monthly executive summary for the ops team"
**Action**: Compile KPIs (uptime, incident count, MTTR, ticket volume), compare against targets and prior month, summarize major incidents, present headcount and budget status.

## Best Practices

- Lead with the health indicator -- executives need GREEN/YELLOW/RED first.
- Be honest with indicators. A YELLOW that should be RED erodes trust faster than a RED with a plan.
- Show trends, not just snapshots. GREEN trending toward YELLOW deserves mention.
- Every risk needs a mitigation. Every action item needs an owner and deadline.
- Be consistent in format across periods so readers can quickly find what they care about.
- Send on a predictable schedule.
