---
name: Daily Briefing
description: >
  Generate a morning sales briefing with today's meetings, priority deals,
  tasks due, pipeline alerts, and key account updates.
  Trigger phrases: "morning briefing", "daily brief", "start my day",
  "what's on my plate today", "daily sales update",
  "what do I need to focus on today",
  "prepare my day"
category: sales
version: 1.0.0
tags:
  - briefing
  - daily
  - meetings
  - priorities
  - pipeline
---

# Daily Briefing

Generate a prioritized morning sales briefing covering today's meetings with prep notes, priority deals requiring attention, tasks due, pipeline alerts, and key account updates.

## When to Use

- Starting the sales day and need to know what matters most
- Preparing for a day with multiple meetings or calls
- Checking pipeline health quickly before a standup
- Getting a structured view of tasks and follow-ups due today
- Catching up after time away from the desk

## Workflow

### Step 1: Gather Today's Context

Collect or ask for:

1. **Calendar** -- Today's meetings and calls (connected calendar or user-provided)
2. **Pipeline** -- Current deals with stages, amounts, and close dates
3. **Tasks due** -- Follow-ups, proposals to send, internal deliverables
4. **CRM alerts** -- Deals with past-due close dates, stale opportunities
5. **Recent activity** -- Emails received, calls to return, LinkedIn messages
6. **Quota context** -- Where the rep stands vs. quota this month/quarter

### Step 2: Prioritize the Day

Rank everything by urgency and impact:

**Priority framework:**

| Priority | Criteria | Examples |
|---|---|---|
| P0: Do First | Revenue at risk, customer-facing deadline | Expiring proposal, contract to sign, escalation |
| P1: Do Today | Advances a deal, committed follow-up | Send pricing, prep for demo, return call |
| P2: Schedule | Important but not urgent today | Pipeline generation, CRM cleanup, planning |
| P3: If Time | Low urgency, low immediate impact | Research, admin, internal meetings |

### Step 3: Prepare Meeting Briefs

For each meeting/call today, provide a quick prep:

- **Who:** Attendees and their roles
- **Context:** Account status, deal stage, last interaction
- **Objective:** What we want to accomplish in this meeting
- **Key talking points:** 2-3 things to cover
- **Risks/landmines:** Anything to be careful about
- **Prep needed:** Materials to review or bring

### Step 4: Surface Pipeline Alerts

Flag deals that need attention:

- Deals with close dates this week
- Deals with no activity in 7+ days
- Deals where a follow-up is overdue
- Deals with recent competitor activity
- Deals where a champion went dark

### Step 5: Generate the Briefing

Compile into a scannable morning brief.

## Output Format

```markdown
# Sales Briefing: [Date]
**[Rep Name]** | Quota: $[X] | Closed: $[X] ([X]%) | Gap: $[X]

## Top 3 Priorities Today
1. **[Priority action]** -- [why it matters] -- [by when]
2. **[Priority action]** -- [why it matters] -- [by when]
3. **[Priority action]** -- [why it matters] -- [by when]

## Today's Calendar

### [Time] - [Meeting Name] with [Company]
- **Attendees:** [names and roles]
- **Context:** [deal stage, last interaction]
- **Objective:** [what to accomplish]
- **Prep:** [what to review or bring]
- **Talking points:**
  - [point 1]
  - [point 2]

### [Time] - [Meeting Name]
[Same structure]

## Pipeline Alerts
| Alert | Deal | Amount | Action Needed |
|---|---|---|---|
| Close date this week | [deal] | $[X] | [action] |
| No activity 10 days | [deal] | $[X] | [action] |
| Follow-up overdue | [deal] | $[X] | [action] |

## Tasks Due Today
- [ ] [Task 1] -- [related deal or context]
- [ ] [Task 2] -- [related deal or context]
- [ ] [Task 3] -- [related deal or context]

## Quick Wins
- [Small action that moves a deal forward]
- [Follow-up that takes 5 minutes]

## Numbers Check
- **This month/quarter closed:** $[X]
- **Commit deals this period:** $[X] across [N] deals
- **Pipeline coverage:** [X]x
- **Meetings this week:** [N] ([N] external, [N] internal)
```

## Examples

### Example 1: Busy Day with Multiple Meetings

**Input:** "I have 4 calls today. $150K quota this quarter, $60K closed. Here's my calendar and pipeline..." [provides data]

**Output:** Prioritized briefing showing the 10am demo is the highest-priority meeting (biggest deal, decision stage), prep notes for each call, 2 pipeline alerts on stale deals, 3 follow-up tasks due, gap-to-quota analysis.

### Example 2: Quiet Day -- Focus on Pipeline

**Input:** "No external meetings today. $200K quota, $45K closed, 8 weeks left in the quarter."

**Output:** Briefing focused on pipeline generation activities, 3 stale deals to re-engage, 5 prospects to outreach, recommendation to spend 2 hours on cold prospecting, pipeline coverage calculation showing the need for more pipe.

## Best Practices

1. **Limit to top 3 priorities.** A day with 10 priorities has no priorities. Force-rank to 3 actions that matter most.
2. **Prep meetings the night before when possible.** Morning briefings should confirm prep, not start it from scratch.
3. **Surface revenue-impacting items first.** Deals that close this week take priority over everything except customer escalations.
4. **Include time blocks, not just task lists.** Suggest when to do prospecting, admin, and deep work alongside meetings.
5. **Track yesterday's follow-through.** Note any tasks from yesterday that weren't completed and carry them forward.
6. **Keep it to one screen.** The briefing should be scannable in 2 minutes. Details live in the meeting prep sections.
7. **Flag pipeline gaps early.** If coverage is below 3x with 4+ weeks in the quarter, pipeline generation should be Priority 1.
8. **End with the most important 30-minute block.** What's the single most impactful thing to do if the day goes sideways and only 30 minutes are available?
