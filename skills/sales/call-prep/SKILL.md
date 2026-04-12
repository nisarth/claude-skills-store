---
name: Call Prep
description: >
  Prepare for sales calls with account context, attendee research,
  suggested agenda, discovery questions, and talking points.
  Trigger phrases: "prep me for my call with", "call prep",
  "prepare for meeting with", "what should I know before my call",
  "meeting prep for", "get ready for my demo with",
  "prep for discovery call"
category: sales
version: 1.0.0
tags:
  - call-prep
  - meetings
  - discovery
  - agenda
  - questions
---

# Call Prep

Prepare for sales calls with account context, attendee research, a suggested agenda, discovery questions, objection handling, and post-call action plan.

## When to Use

- Preparing for a discovery call with a new prospect
- Getting ready for a demo or product presentation
- Prepping for a negotiation or pricing discussion
- Preparing for a QBR or executive-level meeting
- Any meeting where preparation directly impacts outcomes

## Workflow

### Step 1: Gather Meeting Context

Collect from the user:

1. **Meeting type** -- Discovery, demo, proposal review, negotiation, QBR, check-in
2. **Company** -- Account name and what they do
3. **Attendees** -- Names and titles of everyone on the call
4. **Deal context** -- Current stage, deal size, timeline
5. **Prior interactions** -- Previous calls, emails, proposals sent
6. **Meeting objective** -- What you want to accomplish
7. **Concerns** -- Any known issues, objections, or risks

### Step 2: Research Attendees

For each attendee, gather:

| Field | What to Find |
|---|---|
| Background | Current role, tenure, previous companies |
| Priorities | What they care about based on their role |
| Content signals | Recent posts, articles, talks |
| Communication style | Formal/informal, detail-oriented/big-picture |
| Relationship | Have you interacted before? Mutual connections? |
| Role in decision | Economic buyer, technical evaluator, champion, blocker |

### Step 3: Build Account Context

Summarize the account situation:

- **Company overview** -- Size, industry, growth stage, recent news
- **Pain points identified** -- From prior conversations or research
- **Current tools** -- What they use today (especially competitors)
- **Deal history** -- Timeline of interactions, key milestones
- **Stakeholder map** -- Who's involved, who decides, who influences
- **Risks** -- What could derail this deal

### Step 4: Create the Agenda

Build a suggested agenda based on meeting type:

**Discovery Call (30 min):**
1. Introductions and rapport (3 min)
2. Set agenda and confirm time (2 min)
3. Understand current state (8 min)
4. Explore pain points and impact (8 min)
5. Discuss decision process and timeline (5 min)
6. Next steps and close (4 min)

**Demo (45 min):**
1. Recap prior conversation and confirm priorities (5 min)
2. Tailored demo of top 3 relevant capabilities (20 min)
3. Q&A and objection handling (10 min)
4. Discuss next steps, introduce other stakeholders (5 min)
5. Confirm follow-up actions (5 min)

**Negotiation (30 min):**
1. Confirm mutual interest in moving forward (3 min)
2. Review proposal terms and address questions (10 min)
3. Discuss pricing and timeline (10 min)
4. Identify remaining blockers (5 min)
5. Agree on path to close (2 min)

### Step 5: Prepare Discovery Questions

Tailor questions to the meeting type and attendee roles:

**For Discovery:**
- Situation: "Walk me through how your team currently handles [process]?"
- Problem: "What happens when [pain point scenario]?"
- Impact: "What does that cost you in terms of [time/money/risk]?"
- Timeline: "When does this need to be solved by?"
- Decision: "Who else would need to weigh in on a decision like this?"

**For Demo:**
- "What would make this demo successful from your perspective?"
- "Is there a specific workflow you'd like to see?"
- "How does this compare to what you've seen from others?"

**For Negotiation:**
- "What would need to be true for you to sign this week?"
- "Are there any terms that are non-negotiable for your team?"
- "What's the internal approval process from here?"

### Step 6: Anticipate Objections

List likely objections with prepared responses:

| Objection | Response Approach |
|---|---|
| [Expected objection 1] | [Acknowledge, reframe, provide evidence] |
| [Expected objection 2] | [Acknowledge, ask a question, address] |
| [Expected objection 3] | [Acknowledge, share a story, redirect] |

### Step 7: Define Success Criteria

What does a successful meeting look like?

- **Minimum success:** [what we must achieve at minimum]
- **Target success:** [ideal outcome]
- **Stretch success:** [best possible outcome]

## Output Format

```markdown
# Call Prep: [Company Name]
**Date/Time:** [when]
**Type:** [discovery / demo / negotiation / QBR / check-in]
**Duration:** [length]

## Objective
**Target outcome:** [what you want to accomplish]

## Attendees
### Their Side
| Name | Title | Role in Decision | Key Notes |
|---|---|---|---|
| [name] | [title] | [buyer/evaluator/champion] | [background, priorities] |

### Our Side
| Name | Role in Meeting |
|---|---|
| [name] | [presenter / AE / SE / exec sponsor] |

## Account Context
- **Company:** [overview in 2-3 lines]
- **Deal stage:** [current stage]
- **Deal size:** $[X]
- **Timeline:** [their decision timeline]
- **Current tools:** [what they use today]
- **Key pain points:** [from prior conversations]
- **Recent news:** [anything relevant]

## Suggested Agenda
1. [Agenda item] -- [duration] -- [who leads]
2. [Agenda item] -- [duration] -- [who leads]
3. [Agenda item] -- [duration] -- [who leads]
4. [Agenda item] -- [duration] -- [who leads]

## Discovery Questions
1. [Question targeting identified gap]
2. [Question about their priorities]
3. [Question about decision process]
4. [Question about timeline/urgency]
5. [Question about competition]

## Objection Handling
### If they say: "[objection]"
**Response:** [prepared response with evidence]

### If they say: "[objection]"
**Response:** [prepared response]

## Talking Points
- [Key point 1 to make during the call]
- [Key point 2 with supporting data]
- [Key point 3 with customer reference]

## Landmines to Avoid
- [Topic or phrasing to avoid and why]

## Success Criteria
- **Minimum:** [acceptable outcome]
- **Target:** [ideal outcome]
- **Stretch:** [best case]

## Post-Call Plan
- [ ] [Immediate follow-up action]
- [ ] [Material to send]
- [ ] [CRM update]
- [ ] [Internal debrief if needed]
```

## Examples

### Example 1: Discovery Call

**Input:** "Prep me for a discovery call with Acme Corp tomorrow. Meeting Sarah Chen (VP Ops) and Mike Torres (Director IT). They submitted a demo request on our website."

**Output:** Attendee profiles, Acme Corp overview with recent expansion news, discovery agenda, 8 tailored questions progressing from situation to decision process, 3 likely objections with responses, success criteria.

### Example 2: Executive Demo

**Input:** "I have a demo Thursday with the CTO and CEO of a 500-person fintech. They're currently using our competitor. $120K deal."

**Output:** Executive-level prep with company financials, CTO and CEO backgrounds, demo agenda focused on 3 capabilities the competitor lacks, competitive positioning talk track, pricing discussion strategy.

## Best Practices

1. **Spend 15-30 minutes prepping for every external call.** Preparation is the highest-ROI activity in sales.
2. **Know every attendee.** Walk in knowing names, roles, and something personal or professional about each person.
3. **Set the agenda at the start of the call.** Confirm time, state the plan, ask if they have anything to add. This shows respect and control.
4. **Prepare more questions than you'll use.** Have 10 questions ready even if you only ask 5. Conversations go in unexpected directions.
5. **Anticipate objections before they arise.** Don't be caught off-guard. Prepare responses for the 3 most likely objections.
6. **Define success before the call.** If you don't know what a good outcome looks like, you can't steer toward it.
7. **Review prior call notes.** Nothing kills credibility faster than re-asking questions that were already answered.
8. **Plan the post-call actions before the call starts.** Know what you'll send, who you'll update, and what you'll log so it happens immediately after.
