---
name: Daily Planner
description: |
  Plan your day with structured morning routines. Review calendar, prioritize
  tasks, allocate time blocks, set daily goals, and identify your top priorities.
  Trigger phrases: "plan my day", "daily planner", "morning routine",
  "what should I focus on today", "time block my day", "daily kickoff"
version: 1.0.0
author: promptstore
tags: [productivity, planning, time-management, daily]
---

# Daily Planner

Run a structured daily planning session that turns a chaotic morning into focused, prioritized work blocks.

## Prerequisites

- Access to current task list (TASKS.md or verbal list)
- Knowledge of today's meetings and commitments
- Understanding of current priorities and deadlines
- Optional: calendar integration for automatic schedule reading

## Workflow

### Step 1: Review Commitments

Gather all fixed time commitments for the day:

1. Check calendar for meetings, calls, and appointments
2. Note start time, duration, and preparation needs for each
3. Identify gaps between meetings (available work blocks)
4. Flag any meetings that can be declined or shortened
5. Calculate total available work time

### Step 2: Identify Top Priorities

Determine the most important work for today:

1. Review the task list for overdue and high-priority items
2. Check for deadlines within the next 48 hours
3. Ask: "What one thing, if completed today, would make the biggest impact?"
4. Identify 1-3 "must do" items (non-negotiable)
5. Identify 2-4 "should do" items (important but flexible)
6. List "could do" items if time permits

### Step 3: Estimate Time Requirements

For each priority task:

1. Estimate the time needed (be realistic, add 20% buffer)
2. Note any dependencies or prerequisites
3. Identify the best time of day for each task (deep work vs. shallow work)
4. Flag tasks that require external input or collaboration

### Step 4: Build Time Blocks

Assign tasks to available time slots:

1. Place deep work in the longest uninterrupted blocks
2. Schedule shallow tasks (email, reviews) around meetings
3. Add buffer time between blocks (10-15 minutes)
4. Reserve the last 30 minutes for end-of-day review
5. Leave at least one block unscheduled for unexpected work

### Step 5: Set Daily Goals

Define what "a good day" looks like:

1. Write 1-3 concrete, measurable goals for the day
2. Each goal should be completable within available time
3. Goals should align with weekly or sprint objectives
4. Include at least one goal that moves a larger project forward

### Step 6: Generate the Daily Plan

Produce the formatted plan for the user to reference throughout the day.

## Output Format

```
## Daily Plan - YYYY-MM-DD (Day of Week)

### Top Priorities
1. [Must Do] Task description (estimated: Xh)
2. [Must Do] Task description (estimated: Xh)
3. [Should Do] Task description (estimated: Xh)

### Schedule
| Time | Block | Activity |
|------|-------|----------|
| 09:00-10:30 | Deep Work | Priority task 1 |
| 10:30-10:45 | Buffer | Break / context switch |
| 10:45-11:30 | Meeting | Team standup |
| 11:30-12:30 | Deep Work | Priority task 2 |
| 12:30-13:30 | Lunch | -- |
| 13:30-14:30 | Shallow Work | Email, code reviews |
| 14:30-16:00 | Deep Work | Priority task 3 |
| 16:00-16:30 | Open | Unscheduled buffer |
| 16:30-17:00 | Review | End-of-day wrap-up |

### Daily Goals
- [ ] Goal 1: specific, measurable outcome
- [ ] Goal 2: specific, measurable outcome

### Notes
- Reminder or context for the day
```

## Examples

### Example 1: Developer Day

**User**: "Plan my day, I have standup at 10 and a sprint review at 3"

**Action**: Build a plan with deep coding blocks in the morning (before standup) and early afternoon, shallow work after sprint review, and lunch between.

### Example 2: Meeting-Heavy Day

**User**: "I have 4 meetings today, help me be productive anyway"

**Action**: Identify gaps between meetings, assign small focused tasks to 30-60 minute windows, batch shallow work together, and protect at least one 90-minute deep work block.

### Example 3: Deadline Day

**User**: "I have a deadline at 5pm, plan my day around finishing the report"

**Action**: Build a plan that prioritizes the report with multiple focused blocks, moves all non-essential tasks to tomorrow, and schedules a final review 1 hour before the deadline.

## Best Practices

1. **Plan before reacting** - do not open email or chat until the plan is set
2. **Protect deep work blocks** - treat them like meetings you cannot miss
3. **Be honest about time** - overestimating available time leads to frustration
4. **One priority at a time** - single-tasking outperforms multitasking consistently
5. **Include breaks** - schedule short breaks between blocks for sustained focus
6. **Review at day's end** - check off completed goals and carry forward unfinished work
7. **Adapt the plan** - it is a guide, not a contract; adjust when priorities shift
8. **Start with the hardest task** - tackle the most challenging work when energy is highest
9. **Batch similar tasks** - group code reviews, emails, and admin together
10. **Say no to low-priority requests** - protect your plan from scope creep

## Error Handling

| Error | Cause | Recovery |
|-------|-------|----------|
| No calendar access | Calendar integration not available | Ask user to list meetings manually |
| Overbooked day | More tasks than available time | Ruthlessly prioritize, defer non-essential items |
| No task list | TASKS.md not found | Ask user to verbally list their priorities |
| Conflicting meetings | Double-booked time slots | Flag the conflict, ask user to resolve |
| Unrealistic estimates | Tasks estimated too optimistically | Apply 1.5x multiplier, reduce scope |
