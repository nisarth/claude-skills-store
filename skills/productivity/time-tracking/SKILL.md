---
name: Time Tracking
description: |
  Track time spent on tasks and projects. Log work sessions, generate timesheet
  summaries, analyze productivity patterns, and identify time sinks.
  Trigger phrases: "track my time", "start timer", "log time", "timesheet",
  "how long did I spend", "time tracking", "time report", "productivity analysis"
version: 1.0.0
author: promptstore
tags: [productivity, time-tracking, timesheets, analytics]
---

# Time Tracking

Track work time across tasks and projects using a lightweight file-based system. Generate reports and analyze where time goes.

## Prerequisites

- A project directory for storing the time log
- Understanding of project and task categories
- Optional: billing rates for invoicing calculations

## Workflow

### Step 1: Initialize the Time Log

Create a `TIMELOG.md` file if one does not exist:

```markdown
# Time Log

## Active Session
(none)

## Log

| Date | Start | End | Duration | Project | Task | Notes |
|------|-------|-----|----------|---------|------|-------|
```

### Step 2: Start a Work Session

When the user begins working:

1. Record the current date and time
2. Ask for or infer the project and task name
3. Update the "Active Session" section:

```markdown
## Active Session
- **Started**: YYYY-MM-DD HH:MM
- **Project**: Project Name
- **Task**: Task description
```

### Step 3: Stop a Work Session

When the user finishes a work block:

1. Record the end time
2. Calculate the duration
3. Move the session to the log table
4. Clear the "Active Session" section
5. Optionally ask for notes about what was accomplished

### Step 4: Log Time Retroactively

When the user wants to add past time entries:

1. Ask for date, start time, end time (or duration)
2. Ask for project and task
3. Add the entry to the log table in chronological order
4. Validate that entries do not overlap

### Step 5: Generate Reports

Produce time summaries at different granularities:

**Daily summary**: Total hours, breakdown by project and task

**Weekly summary**: Day-by-day breakdown, project totals, comparison to targets

**Project summary**: Total time per project, top tasks by time spent

**Billing report**: Billable hours multiplied by rates, per project

### Step 6: Analyze Patterns

Identify productivity insights:

1. Which days have the most productive hours
2. Which tasks consume the most time
3. Average session length and frequency
4. Time distribution across projects
5. Trend over weeks (increasing or decreasing productivity)
6. Context switching frequency (many short sessions vs. few long ones)

## Output Format

### Time Entry

```
Logged: 2h 15m on "Project X / Feature implementation"
(14:00 - 16:15, 2026-04-12)
```

### Daily Report

```
## Time Report: YYYY-MM-DD

**Total tracked**: Xh Ym

### By Project
| Project | Time | % of Day |
|---------|------|----------|
| Project A | 3h 30m | 47% |
| Project B | 2h 00m | 27% |
| Admin | 1h 15m | 17% |
| Meetings | 0h 45m | 10% |

### Session Details
1. 09:00-10:30 (1h 30m) - Project A / API endpoint development
2. 10:45-12:00 (1h 15m) - Project B / Bug fix for login flow
3. 13:00-15:00 (2h 00m) - Project A / Code review and testing
4. 15:15-16:00 (0h 45m) - Meetings / Sprint planning
5. 16:00-17:15 (1h 15m) - Admin / Documentation updates
```

### Weekly Report

```
## Weekly Summary: YYYY-MM-DD to YYYY-MM-DD

**Total**: XXh YYm across N sessions
**Daily average**: Xh Ym
**Most productive day**: Wednesday (Xh)

### Project Breakdown
| Project | Mon | Tue | Wed | Thu | Fri | Total |
|---------|-----|-----|-----|-----|-----|-------|
| Project A | 2h | 3h | 4h | 2h | 1h | 12h |
| Project B | 1h | 0h | 2h | 3h | 2h | 8h |
```

## Examples

### Example 1: Start Tracking

**User**: "Start tracking time on the API refactor"

**Action**: Record the start time, set project to current project and task to "API refactor", update the active session in TIMELOG.md.

### Example 2: Stop and Log

**User**: "Stop the timer"

**Action**: Record end time, calculate duration, add the completed entry to the log table, clear the active session, and display the logged entry.

### Example 3: Weekly Report

**User**: "Show me my time report for this week"

**Action**: Read TIMELOG.md, filter entries for the current week, calculate totals by project and day, and generate the weekly summary format.

### Example 4: Productivity Analysis

**User**: "Where is my time going?"

**Action**: Analyze the last 30 days of entries, identify the top time consumers, calculate averages, and highlight patterns like frequent context switching.

## Best Practices

1. **Track in real time** - logging after the fact is inaccurate
2. **Use consistent project names** - "Project X" not "Proj X" or "project-x"
3. **Include brief notes** - a few words about what was done helps retrospectives
4. **Round to 15-minute increments** - for billing and simplicity
5. **Review weekly** - catch missing entries and correct errors
6. **Separate billable from non-billable** - track admin, meetings, and breaks separately
7. **Set daily targets** - compare actual tracked time to goals
8. **Do not track every minute** - focus on work blocks, not bathroom breaks
9. **Use tags for cross-cutting concerns** - meetings, code review, learning
10. **Archive monthly** - move old entries to an archive to keep the file manageable

## Error Handling

| Error | Cause | Recovery |
|-------|-------|----------|
| Overlapping entries | Two sessions at the same time | Flag the conflict, ask user to resolve |
| Missing end time | User forgot to stop the timer | Ask when they stopped, estimate from context |
| No active session | User tries to stop a timer that is not running | Show last logged entry, ask if they meant to log retroactively |
| TIMELOG.md missing | File was deleted or not created | Create a new one, note that history was lost |
| Negative duration | End time before start time | Validate times, ask for correction |
