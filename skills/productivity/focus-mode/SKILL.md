---
name: Focus Mode
description: |
  Enter a structured focused work session. Break a task into sub-tasks, set
  a timebox, minimize distractions, track progress through the session, and
  conduct a brief debrief when the session ends.
  Trigger phrases: "focus mode", "deep work session", "start a focus session",
  "pomodoro", "timeboxed work", "help me focus", "sprint on this task"
version: 1.0.0
author: promptstore
tags: [productivity, focus, deep-work, timeboxing, sprints]
---

# Focus Mode

Run structured, timeboxed work sessions that maximize deep work output by breaking tasks into sub-steps and maintaining momentum.

## Prerequisites

- A specific task or goal to focus on
- An estimated time commitment (25 minutes to 3 hours)
- Willingness to defer all non-essential interruptions
- Clear definition of "done" for the session

## Workflow

### Step 1: Define the Focus Target

Establish what the session will accomplish:

1. **Task** - one specific piece of work (not a vague area)
2. **Done condition** - concrete, verifiable outcome
3. **Time limit** - how long the session will last
4. **Scope boundary** - what is explicitly out of scope

Good focus targets:
- "Write the authentication middleware and its unit tests"
- "Draft the Q2 project proposal sections 1-3"
- "Fix the three reported bugs in the payment flow"

Bad focus targets:
- "Work on the project" (too vague)
- "Refactor everything" (no clear endpoint)
- "Catch up on stuff" (not a task)

### Step 2: Break Into Sub-Tasks

Decompose the focus target into 3-7 concrete steps:

1. List each sub-task in execution order
2. Estimate time for each (should fit within the session)
3. Identify the first sub-task to start with
4. Note any sub-tasks that depend on others
5. Mark which sub-tasks are "must complete" vs. "stretch goals"

Format:

```
## Focus Session: <Task Name>
**Duration**: X minutes
**Goal**: <done condition>

### Sub-Tasks
1. [ ] Sub-task 1 (~Xm) [must]
2. [ ] Sub-task 2 (~Xm) [must]
3. [ ] Sub-task 3 (~Xm) [must]
4. [ ] Sub-task 4 (~Xm) [stretch]
5. [ ] Sub-task 5 (~Xm) [stretch]
```

### Step 3: Set Up the Environment

Prepare for uninterrupted work:

1. Close unrelated browser tabs and applications
2. Silence notifications (suggest Do Not Disturb mode)
3. Have all necessary files, documentation, and tools open
4. Set a visible timer for the session duration
5. Prepare a "parking lot" for ideas that come up mid-session

### Step 4: Execute the Session

Work through sub-tasks with these checkpoints:

**At each sub-task completion**:
- Mark the sub-task as done
- Note any discoveries or decisions made
- Check remaining time against remaining sub-tasks
- Adjust scope if falling behind

**At the midpoint**:
- Assess progress (on track, ahead, or behind)
- If behind, move stretch goals to a follow-up session
- If ahead, consider pulling in additional sub-tasks
- Take a 2-minute break if session is longer than 60 minutes

**Distraction handling**:
- If an unrelated thought arises, write it in the parking lot
- Return to the current sub-task immediately
- Do not context-switch to the new thought
- Review the parking lot after the session ends

### Step 5: Session Debrief

When the timer ends or all sub-tasks are complete:

1. Mark all completed sub-tasks
2. Note any incomplete sub-tasks and why
3. Record what was accomplished
4. Capture items from the parking lot
5. Rate the session quality (1-5 scale)
6. Identify what helped or hurt focus

### Step 6: Transition Out

Close the session cleanly:

1. Save all work in progress
2. Write a brief "where I left off" note for future sessions
3. Move parking lot items to the task list or calendar
4. Take a proper break before the next session
5. Update TASKS.md if applicable

## Output Format

### Session Start

```
## Focus Session Started

**Task**: <task name>
**Duration**: X minutes (ends at HH:MM)
**Goal**: <done condition>

### Sub-Tasks
1. [ ] Sub-task 1 (~Xm) [must]
2. [ ] Sub-task 2 (~Xm) [must]
3. [ ] Sub-task 3 (~Xm) [stretch]

Ready to begin. Starting with sub-task 1.
```

### Session End

```
## Focus Session Complete

**Duration**: X minutes
**Completed**: Y/Z sub-tasks

### Results
1. [x] Sub-task 1 - done
2. [x] Sub-task 2 - done
3. [ ] Sub-task 3 - not reached (carry forward)

### Session Notes
- Key decisions or discoveries
- Where to pick up next time

### Parking Lot
- Unrelated idea to follow up on
- Question to ask in standup

**Quality**: 4/5 - good focus, one interruption
```

## Examples

### Example 1: Coding Sprint

**User**: "Focus mode: implement the search API endpoint"

**Action**: Break into sub-tasks (define route, write handler, add validation, write tests, update docs), set a 90-minute timebox, track progress through each step.

### Example 2: Writing Sprint

**User**: "Help me focus on writing the project proposal"

**Action**: Break into sub-tasks (outline sections, draft introduction, write methodology, add budget table), set a 60-minute timebox, check in at the midpoint.

### Example 3: Bug Fix Sprint

**User**: "I need to focus and fix these three bugs"

**Action**: List the three bugs as sub-tasks, estimate 20 minutes each for a 60-minute session, work through them sequentially with brief notes on each fix.

## Best Practices

1. **One task per session** - do not split focus across multiple goals
2. **Start with the hardest part** - willpower is highest at the start
3. **Keep sessions under 90 minutes** - focus degrades beyond that point
4. **Use the parking lot** - capture distractions without acting on them
5. **Define done before starting** - ambiguous goals kill focus
6. **Take real breaks** - walk, stretch, or rest between sessions
7. **Track session quality** - notice what conditions produce the best focus
8. **Protect the session** - decline interruptions during focus time
9. **Do not extend indefinitely** - when time is up, debrief and stop
10. **Build the habit** - consistency matters more than duration

## Error Handling

| Error | Cause | Recovery |
|-------|-------|----------|
| Task too large | Cannot be completed in one session | Break into smaller sessions, focus on one piece |
| Scope creep | Sub-tasks keep expanding | Enforce the scope boundary, add new items to parking lot |
| Frequent interruptions | Environment not protected | Move to a quieter space, enable Do Not Disturb |
| Low energy | Fatigue from prior work | Shorten the session or take a break first |
| Lost momentum | Stuck on a sub-task for too long | Skip to the next sub-task, return to the stuck one later |
| Perfectionism | Spending too long polishing one item | Set a time limit per sub-task, move on when it is reached |
