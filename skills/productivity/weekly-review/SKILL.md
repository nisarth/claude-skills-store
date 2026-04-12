---
name: Weekly Review
description: |
  Run a structured weekly review session. Assess completed work, evaluate goal
  progress, carry forward incomplete items, set priorities for next week, and
  conduct a brief retrospective on what went well and what to improve.
  Trigger phrases: "weekly review", "end of week review", "review my week",
  "week in review", "set next week priorities", "retrospective", "weekly retro"
version: 1.0.0
author: promptstore
tags: [productivity, review, planning, retrospective]
---

# Weekly Review

Conduct a thorough end-of-week review that closes out the current week and sets up the next one for success.

## Prerequisites

- Access to task list (TASKS.md) and time log (TIMELOG.md) if available
- Knowledge of the week's goals and commitments
- Awareness of upcoming deadlines and milestones
- 20-30 minutes of uninterrupted time

## Workflow

### Step 1: Collect Accomplishments

Review what was completed this week:

1. Read TASKS.md for items marked as done this week
2. Check TIMELOG.md for tracked work sessions
3. Review any git commits or PRs merged (if in a code project)
4. Ask the user for accomplishments not captured in files
5. List all completed items with their impact

### Step 2: Assess Goal Progress

Evaluate progress against the week's stated goals:

1. Retrieve the goals set during last week's review or daily planning
2. For each goal, determine: completed, partially done, not started, or abandoned
3. Note why incomplete goals were not finished
4. Calculate a completion percentage for the week
5. Identify patterns in goal completion or non-completion

### Step 3: Review Incomplete Work

Handle tasks that did not get finished:

1. List all tasks still in "In Progress" or "To Do"
2. For each incomplete task, decide:
   - **Carry forward** - still relevant, move to next week
   - **Reschedule** - needs a new deadline
   - **Delegate** - someone else should handle it
   - **Drop** - no longer relevant or important
3. Update TASKS.md with the decisions
4. Note any tasks that have been carried forward multiple weeks (a warning sign)

### Step 4: Identify Blockers and Risks

Review what got in the way:

1. List blockers encountered during the week
2. Note which blockers were resolved and which persist
3. Identify risks for next week (upcoming dependencies, tight deadlines)
4. Plan mitigation for each identified risk
5. Note any recurring blockers that need systemic fixes

### Step 5: Run the Retrospective

Reflect on the work process:

1. **What went well** - processes, habits, or decisions that worked
2. **What did not go well** - friction points, wasted time, mistakes
3. **What to change** - one concrete improvement for next week
4. **Highlight of the week** - the single best moment or achievement
5. **Energy check** - how the user is feeling heading into next week

### Step 6: Set Next Week Priorities

Plan the upcoming week at a high level:

1. List the top 3-5 priorities for next week
2. Assign rough time estimates to each
3. Identify must-hit deadlines
4. Note any meetings or events that affect availability
5. Set 2-3 measurable goals for the week
6. Identify one area for personal or professional growth

### Step 7: Generate the Review Document

Produce the formatted weekly review.

## Output Format

```markdown
# Weekly Review: YYYY-MM-DD to YYYY-MM-DD

## Accomplishments
- Completed item 1 — impact or outcome
- Completed item 2 — impact or outcome
- Completed item 3 — impact or outcome

## Goal Progress
| Goal | Status | Notes |
|------|--------|-------|
| Goal from last week | Done / Partial / Not started | Context |

**Completion rate**: X/Y goals (Z%)

## Carried Forward
- Task 1 — reason it was not completed
- Task 2 — new deadline: YYYY-MM-DD

## Dropped
- Task 3 — reason for dropping

## Blockers
- Active: Blocker description — mitigation plan
- Resolved: Blocker description — how it was fixed

## Retrospective
- **Went well**: Description
- **Did not go well**: Description
- **Change for next week**: One specific action

## Next Week Priorities
1. Priority 1 (estimated: Xh) !deadline
2. Priority 2 (estimated: Xh)
3. Priority 3 (estimated: Xh)

## Next Week Goals
- [ ] Measurable goal 1
- [ ] Measurable goal 2
- [ ] Measurable goal 3
```

## Examples

### Example 1: Developer Weekly Review

**User**: "Let's do my weekly review"

**Action**: Read TASKS.md and recent git log, list completed features and bugs fixed, check sprint goals, identify carryover stories, and set next sprint targets.

### Example 2: Manager Weekly Review

**User**: "Run my end-of-week review"

**Action**: Review the week's meetings and decisions, assess team deliverables, flag any personnel or process issues for next week, and plan one-on-ones.

### Example 3: Freelancer Weekly Review

**User**: "Review my week and plan next week"

**Action**: Check time logs for billable hours, review client deliverables, assess invoice-readiness, carry forward incomplete client work, and prioritize next week by deadline urgency.

## Best Practices

1. **Schedule it** - block 30 minutes every Friday afternoon
2. **Be honest** - acknowledge what did not go well without blame
3. **Keep it brief** - the review document should be scannable in 2 minutes
4. **Limit next week priorities** - 3-5 items maximum, not 15
5. **Track trends** - compare completion rates across weeks
6. **Celebrate wins** - explicitly note accomplishments, not just gaps
7. **One improvement at a time** - pick a single process change per week
8. **Review the review** - does this format actually help? Adjust it
9. **Share with stakeholders** - use the summary for status updates
10. **Do not skip it** - the review compounds; skipping breaks the habit

## Error Handling

| Error | Cause | Recovery |
|-------|-------|----------|
| No task history | TASKS.md missing or empty | Ask user to recall accomplishments verbally |
| No previous goals | Last week's review not available | Skip goal assessment, set fresh goals |
| Too many carryovers | More than half of tasks carried forward | Flag overcommitment, reduce next week's scope |
| Stale task list | TASKS.md not updated during the week | Do a quick triage before starting the review |
| Review fatigue | User finds the process tedious | Shorten to essentials: done, next, one improvement |
