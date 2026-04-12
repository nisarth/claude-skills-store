---
name: Call Summary
description: >
  Process call notes or transcripts -- extract action items, draft
  follow-up email, and generate an internal summary.
  Trigger phrases: "summarize this call", "call notes",
  "process this transcript", "write a follow-up email",
  "call recap", "meeting summary",
  "what were the action items from the call"
category: sales
version: 1.0.0
tags:
  - call-summary
  - transcript
  - follow-up
  - action-items
  - crm
---

# Call Summary

Process call notes or transcripts to extract action items, draft a customer-facing follow-up email, and generate an internal summary with deal intelligence.

## When to Use

- After any sales call (discovery, demo, negotiation, check-in)
- Processing a transcript from a recorded call
- Converting rough notes into structured CRM updates
- Drafting a follow-up email while the call is fresh
- Extracting commitments and next steps from a conversation

## Workflow

### Step 1: Ingest Call Content

Accept input in any format:

1. **Transcript** -- Full or partial transcript from a recording tool
2. **Raw notes** -- Bullet points or rough notes taken during the call
3. **Memory dump** -- Unstructured recap of what was discussed
4. **Audio summary** -- AI-generated summary from a meeting tool

Also collect context:
- **Call type** -- Discovery, demo, proposal review, negotiation, check-in
- **Attendees** -- Who was on the call (names and roles)
- **Account** -- Company and deal stage
- **Prior context** -- What was the call supposed to accomplish?

### Step 2: Extract Key Information

Parse the call content for:

| Category | What to Extract |
|---|---|
| Pain points | Problems the prospect described |
| Requirements | Specific needs or must-haves mentioned |
| Decision process | Timeline, stakeholders, approval process |
| Budget signals | Budget range, fiscal year timing, procurement |
| Competition | Competitors mentioned, current tools in use |
| Objections raised | Concerns, pushback, hesitations |
| Champions identified | Internal advocates for your solution |
| Blockers identified | People or processes that could slow the deal |
| Commitments (theirs) | What they agreed to do |
| Commitments (ours) | What we agreed to do |
| Quotes | Notable statements worth recording |
| Next steps | Agreed-upon actions and timeline |

### Step 3: Generate Internal Summary

Create a structured summary for the CRM and internal team:

**Format by call type:**

- **Discovery:** Focus on pain, process, timeline, budget, competition
- **Demo:** Focus on reactions, feature interest, objections, next steps
- **Proposal/Negotiation:** Focus on terms discussed, pricing feedback, deal risks
- **Check-in:** Focus on satisfaction, expansion signals, renewal risk

### Step 4: Draft Follow-Up Email

Write a professional follow-up email to send to the prospect:

**Structure:**
1. Thank them for their time
2. Recap key discussion points (3-5 bullets)
3. Confirm agreed-upon next steps with owners and dates
4. Attach or link to any promised resources
5. Clear CTA for the next interaction

**Rules:**
- Keep under 200 words
- Use their language, not yours
- Reference specific things they said
- Make action items crystal clear with owners and deadlines
- Don't introduce new selling points -- just confirm what was discussed

### Step 5: Identify Deal Intelligence

Flag insights that affect deal strategy:

- **Deal stage update** -- Should the deal move forward or backward?
- **Forecast impact** -- Does this change the probability or timeline?
- **Risk factors** -- New risks surfaced during the call
- **Coaching opportunities** -- Things the rep could have done differently
- **Expansion signals** -- Potential for larger deal or additional products

## Output Format

```markdown
# Call Summary: [Account Name]
**Date:** [date]
**Type:** [discovery / demo / negotiation / check-in]
**Duration:** [length]
**Attendees:**
- Our side: [names and roles]
- Their side: [names and roles]

## TL;DR
[2-3 sentence summary of the call outcome and next step]

## Key Findings

### Pain Points
- [pain point 1 with context]
- [pain point 2 with context]

### Requirements
- [requirement 1]
- [requirement 2]

### Decision Process
- **Timeline:** [when they need to decide]
- **Stakeholders:** [who else is involved]
- **Process:** [how decisions get made]
- **Budget:** [what was discussed about budget]

### Competition
- **Current tool:** [what they use today]
- **Other vendors evaluated:** [competitors in the mix]
- **Our position:** [where we stand]

### Objections / Concerns
- [objection 1 + how it was addressed]
- [objection 2 + how it was addressed]

## Action Items
### Ours
- [ ] [Action] -- Owner: [name] -- Due: [date]
- [ ] [Action] -- Owner: [name] -- Due: [date]

### Theirs
- [ ] [Action] -- Owner: [name] -- Due: [date]

## Notable Quotes
- "[Quote]" -- [who said it, context]

## Deal Intelligence
- **Stage recommendation:** [current -> recommended]
- **Forecast impact:** [probability / timeline change]
- **Risk factors:** [new risks]
- **Opportunity:** [expansion or acceleration signals]

---

## Follow-Up Email (Draft)

**To:** [recipients]
**Subject:** [subject line]

[Full email draft]

---

## CRM Update (Copy/Paste Ready)
[Condensed 3-5 line summary formatted for CRM notes field]
```

## Examples

### Example 1: Discovery Call Transcript

**Input:** User pastes a 30-minute discovery call transcript.

**Output:** Structured summary with 3 pain points extracted, decision process mapped (CFO approval needed, Q3 budget), competitor identified (currently using HubSpot), 4 action items with owners, follow-up email draft, CRM update.

### Example 2: Rough Call Notes

**Input:** "Had a demo with Acme Corp. Sarah liked the dashboard. Tom had concerns about data migration. They want to loop in their CTO next week. Need to send pricing by Friday."

**Output:** Structured summary identifying Sarah as champion and Tom as potential blocker, action items (send pricing by Friday, schedule CTO meeting), follow-up email addressing migration concerns with a case study, CRM note.

## Best Practices

1. **Process notes within 1 hour of the call.** Context fades fast. Capture everything while it's fresh.
2. **Use their words, not yours.** When summarizing pain points, use the exact language the prospect used. It resonates in follow-ups.
3. **Assign every action item an owner and date.** "We'll send that over" is not an action item. "Sarah sends pricing deck to Tom by Friday 3/14" is.
4. **Flag what wasn't discussed.** If key discovery questions weren't answered, note them as gaps to address in the next call.
5. **Keep the follow-up email concise.** The prospect doesn't want a novel. Confirm key points, state next steps, done.
6. **Separate internal notes from external communication.** The internal summary can include deal strategy and coaching notes. The follow-up email should not.
7. **Update the CRM immediately.** A call that isn't logged didn't happen. Make the CRM update a 30-second copy-paste.
8. **Note the emotional tone.** Was the prospect enthusiastic, skeptical, rushed, or engaged? Tone signals deal health.
