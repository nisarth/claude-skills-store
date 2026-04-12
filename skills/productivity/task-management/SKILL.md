---
name: Task Management
description: |
  Track tasks using a shared TASKS.md file. Add, complete, prioritize, and
  organize tasks with deadlines, tags, and status tracking. Generate progress
  summaries and identify blocked or overdue items.
  Trigger phrases: "add a task", "show my tasks", "complete task", "task list",
  "what's on my plate", "prioritize tasks", "update tasks"
version: 1.0.0
author: promptstore
tags: [productivity, tasks, tracking, organization]
---

# Task Management

Manage a lightweight task system using a TASKS.md file. Track work items, priorities, deadlines, and progress without external tools.

## Prerequisites

- A project directory where TASKS.md will live
- Understanding of current work items and priorities
- Optional: team conventions for task categorization

## Workflow

### Step 1: Initialize TASKS.md

If no TASKS.md exists, create one with this structure:

```markdown
# Tasks

## In Progress
- [ ] Task description @tag #priority !deadline

## To Do
- [ ] Task description @tag #priority !deadline

## Blocked
- [ ] Task description @tag #priority !deadline -- reason

## Done
- [x] Task description @tag #priority (completed: YYYY-MM-DD)
```

Field conventions:

- `@tag` - category or project label (e.g., @backend, @docs)
- `#P0` through `#P3` - priority level (P0 = critical, P3 = nice-to-have)
- `!YYYY-MM-DD` - deadline date
- `-- reason` - blocker description for blocked items

### Step 2: Add Tasks

When the user wants to add a task:

1. Capture the task description
2. Ask for priority if not specified (default to #P2)
3. Ask for deadline if relevant
4. Add appropriate tags based on context
5. Place the task in the correct section (usually "To Do")
6. Write the updated TASKS.md

### Step 3: Update Task Status

When a task status changes:

1. Find the task in TASKS.md by description or keyword
2. Move it to the appropriate section:
   - "In Progress" when work begins
   - "Blocked" when waiting on something (add blocker reason)
   - "Done" when completed (add completion date, check the box)
3. Write the updated file

### Step 4: Prioritize Tasks

When the user wants to reprioritize:

1. List all active tasks (In Progress + To Do) with current priorities
2. Ask the user for new priority assignments or let them reorder
3. Sort tasks within each section by priority (P0 first)
4. Update deadlines if priorities shifted
5. Write the updated file

### Step 5: Generate Summary

Produce a progress report:

```
## Task Summary (YYYY-MM-DD)

**In Progress**: N tasks
**To Do**: N tasks (N overdue)
**Blocked**: N tasks
**Completed this week**: N tasks

### Overdue
- Task 1 (due: YYYY-MM-DD, N days overdue)

### Blocked Items
- Task 2 -- waiting on API access

### Coming Up (next 7 days)
- Task 3 (due: YYYY-MM-DD)
```

### Step 6: Clean Up

Periodically maintain the task list:

1. Archive completed tasks older than 30 days to a "## Archive" section
2. Review blocked items and check if blockers are resolved
3. Flag overdue tasks
4. Remove duplicates
5. Verify tags and priorities are consistent

## Output Format

When displaying tasks, use this compact format:

```
[Status] Task description (@tag #priority !deadline)
```

Status indicators:
- `[ ]` - not started
- `[>]` - in progress
- `[!]` - blocked
- `[x]` - completed

## Examples

### Example 1: Add a Task

**User**: "Add a task to fix the login bug, it's urgent"

**Action**: Add to TASKS.md under "To Do":
```
- [ ] Fix login authentication bug @backend #P0 !2026-04-14
```

### Example 2: Complete a Task

**User**: "I finished the database migration"

**Action**: Find the task, move to "Done" section:
```
- [x] Run database migration to PostgreSQL @backend #P1 (completed: 2026-04-12)
```

### Example 3: Show Progress

**User**: "What's my task status?"

**Action**: Read TASKS.md and generate a summary showing counts by status, overdue items, and upcoming deadlines.

### Example 4: Bulk Prioritize

**User**: "Let's reprioritize my tasks for this sprint"

**Action**: List all active tasks, walk through each with the user, update priorities and deadlines, reorder the file.

## Best Practices

1. **Keep descriptions actionable** - start with a verb ("Fix", "Add", "Review")
2. **Use consistent tags** - maintain a small set of tags, not one per task
3. **Set realistic deadlines** - only add dates you intend to track
4. **Review daily** - spend 2 minutes scanning the list each morning
5. **Limit In Progress** - keep 1-3 tasks in progress, not 10
6. **Write completion notes** - add context when completing complex tasks
7. **Archive regularly** - move old completed tasks out of the active view
8. **One file per project** - keep TASKS.md at the project root

## Error Handling

| Error | Cause | Recovery |
|-------|-------|----------|
| Task not found | Search term does not match any task | List all tasks, ask user to clarify |
| Duplicate task | Same task added twice | Show existing task, ask whether to keep both |
| Invalid priority | Priority outside P0-P3 range | Default to P2, inform user of valid range |
| TASKS.md missing | File was deleted or moved | Offer to create a new one |
| Merge conflict | Multiple editors changed the file | Read the current file state, resolve manually |
