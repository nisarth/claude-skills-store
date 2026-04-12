---
name: close-management
description: >
  Manage the month-end close process with task sequencing, dependencies, and status tracking.
  Use when planning the close calendar, tracking close progress, identifying blockers,
  or sequencing close activities by day. Trigger with "close checklist", "close status",
  "what's blocking close", "close timeline", or "day X close tasks".
tags:
  - finance
  - accounting
  - month-end
  - close
arguments:
  - name: period
    description: "Close period in YYYY-MM format (e.g., 2026-03)"
    required: false
  - name: action
    description: "Action to perform: plan, status, update, blockers, or timeline"
    required: false
  - name: day
    description: "Business day of close (e.g., 1, 2, 3) to filter tasks"
    required: false
---

# Month-End Close Management

Manage the full month-end close process: build the close calendar, sequence tasks with dependencies, track status, surface blockers, and report progress to stakeholders.

## Workflow

### Step 1: Determine Close Parameters

Gather the close context:

- **Period**: Which month is closing (default: most recent completed month).
- **Business days**: How many business days is the close window (typical: 5-7).
- **Hard deadline**: When must the close be finalized (e.g., WD+5 for SEC filers).
- **Team structure**: Who owns which close tasks (controller, staff accountants, FP&A, tax).

### Step 2: Build or Load the Close Checklist

Organize tasks into a standard close sequence by business day:

**Day 1 (WD+1): Preliminary**
- Cut off AP/AR subledgers
- Run preliminary trial balance
- Post recurring journal entries (depreciation, amortization, prepaids)
- Complete bank reconciliations

**Day 2 (WD+2): Accruals & Adjustments**
- Post accrual journal entries (payroll, utilities, professional fees)
- Complete intercompany reconciliations and eliminations
- Post FX revaluation entries
- Reconcile payroll clearing accounts

**Day 3 (WD+3): Review & Reconciliation**
- Complete all balance sheet reconciliations
- Perform flux analysis on P&L accounts
- Review and approve all manual journal entries
- Reconcile revenue to billing system

**Day 4 (WD+4): Financial Statements**
- Generate draft financial statements (P&L, BS, CF)
- Prepare variance analysis vs. budget and prior period
- Review consolidation entries
- Tax provision estimate

**Day 5 (WD+5): Finalize**
- Management review of financial statements
- Record any final adjusting entries
- Lock the period in the ERP
- Distribute close package to stakeholders

### Step 3: Track Dependencies

Map task dependencies to identify the critical path:

- Bank reconciliation MUST complete before cash flux analysis.
- All subledger close MUST complete before trial balance is final.
- All JEs MUST be posted before financial statement generation.
- Intercompany MUST reconcile before consolidation.

Flag tasks where a dependency is incomplete and the dependent task is due.

### Step 4: Identify and Escalate Blockers

For each incomplete task past its target day:

- **Owner**: Who is responsible.
- **Blocker reason**: Missing data, system issue, dependency, or capacity.
- **Impact**: What downstream tasks are affected.
- **Resolution path**: Specific next action to unblock.
- **Escalation**: Whether controller or CFO attention is needed.

### Step 5: Generate Status Report

Produce a close status summary for the current state.

## Output Format

```
## Month-End Close Status: [YYYY-MM]

**Close window**: WD+1 through WD+[N] | **Current day**: WD+[X]
**Overall status**: ON TRACK / AT RISK / DELAYED

### Progress Summary
| Day   | Total Tasks | Complete | In Progress | Blocked | Not Started |
|-------|-------------|----------|-------------|---------|-------------|
| WD+1  | 8           | 8        | 0           | 0       | 0           |
| WD+2  | 6           | 4        | 1           | 1       | 0           |
| WD+3  | 5           | 0        | 2           | 0       | 3           |

### Blockers
| # | Task                     | Owner       | Blocker         | Impact              | ETA    |
|---|--------------------------|-------------|-----------------|---------------------|--------|
| 1 | IC reconciliation        | J. Smith    | Waiting on sub  | Delays consolidation| WD+3 PM|

### Completed Today
- [x] Bank reconciliation (all accounts) - J. Doe
- [x] Depreciation JE posted - M. Lee

### Due Next
- [ ] Payroll accrual JE - K. Park (WD+2)
- [ ] Revenue rec review - S. Chen (WD+2)

### Key Metrics
- **Journal entries posted**: 24 / 32
- **Reconciliations complete**: 18 / 25
- **Open review items**: 3
```

## Examples

**User**: "Build a close checklist for March 2026 with a 5-day window"
**Action**: Generate the full sequenced checklist with all tasks organized by business day, dependencies noted, and owner placeholders.

**User**: "What's blocking the close?"
**Action**: Review all in-progress and blocked tasks, identify root causes, map downstream impacts, and recommend resolution actions.

**User**: "Close status for WD+3"
**Action**: Produce the status report showing progress through day 3, highlighting anything behind schedule.

## Best Practices

- Always sequence tasks by dependency, not just by day. A task with unmet dependencies should not be marked "ready."
- Surface blockers early. A task that slips on WD+2 can cascade through the entire close.
- Distinguish between hard dependencies (must complete first) and soft dependencies (should complete first but can work in parallel with risk).
- Track cycle time: compare actual completion day vs. target day to identify process improvement opportunities.
- Include a "lessons learned" note at the end of each close for tasks that consistently slip.
- When reporting status, use RED/YELLOW/GREEN at the task level so leadership can scan quickly.
- Keep the close checklist as a living document; update it each month based on what changed.
