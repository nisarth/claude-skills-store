---
name: meeting-briefing
description: >
  Prepare structured briefings for meetings with legal relevance. Use when
  preparing for contract negotiations, board meetings, compliance reviews,
  or any meeting where legal context and action tracking are needed. Trigger
  with "meeting briefing", "prep me for the meeting", "board meeting prep",
  "negotiation prep", or "compliance review prep".
tags:
  - legal
  - meeting
  - briefing
arguments:
  - name: meeting_type
    description: "Type: negotiation, board, compliance-review, litigation-update, deal-review, general"
    required: false
  - name: topic
    description: "Primary topic or matter for the meeting"
    required: true
---

# Legal Meeting Briefing

Prepare comprehensive meeting briefings with background research, key issues, talking points, authority limits, and post-meeting action tracking.

## Workflow

### Step 1: Classify Meeting Type

- **Negotiation**: Counterparty positions, fallback terms, walk-away points, BATNA.
- **Board meeting**: Governance matters, fiduciary considerations, required resolutions.
- **Compliance review**: Audit findings, remediation progress, regulatory updates.
- **Litigation update**: Case status, discovery timeline, settlement analysis, budget.
- **Deal review**: Transaction structure, diligence findings, closing conditions.

### Step 2: Gather Background

Prior meeting notes and action items, relevant contracts or filings, recent correspondence, internal authority limits, and external developments.

### Step 3: Prepare Key Issues and Talking Points

For each agenda item: issue summary, our position, counterparty position (if applicable), risk areas, 2-3 talking points, and whether a decision is needed.

### Step 4: Define Desired Outcomes

Specific agreements to reach, information to obtain, red lines, and fallback positions.

## Output Format

```
## Meeting Briefing
**Meeting**: [Title] | **Date**: [YYYY-MM-DD HH:MM]
**Type**: [Negotiation / Board / Compliance / etc.]

### Attendees
| Name | Organization | Role | Notes |
|------|-------------|------|-------|

### Agenda and Briefing Notes
**Item 1: [Topic]**
- Our position: [What we want]
- Their position: [What they want]
- Risk: [If unresolved]
- Talking points: 1) [Point] 2) [Point]
- Decision needed: [Yes/No]

### Red Lines and Authority
- Do not agree to: [List]
- Authority to agree to: [List]
- Escalation: If [condition], consult [Name]

### Desired Outcomes
1. [Outcome]
```

## Examples

**User**: "Prep me for tomorrow's contract negotiation with Acme Corp"
**Action**: Pull the current MSA draft, identify open terms, map each party's position, prepare fallback positions for key commercial terms, and set red lines from the playbook.

**User**: "Board meeting briefing for the quarterly compliance update"
**Action**: Compile compliance metrics, open audit findings with remediation status, regulatory developments, and items requiring board approval.

**User**: "Prepare a litigation update meeting brief for the patent case"
**Action**: Summarize case status, recent filings, budget versus actual spend, settlement analysis, and strategic recommendations.

## Best Practices

- Distribute the briefing at least 24 hours before the meeting.
- Always include authority limits so participants know what they can agree to.
- For negotiations, prepare both ideal and acceptable fallback positions.
- For board meetings, flag items requiring formal board action.
- After the meeting, update with captured action items, owners, and deadlines.
- Store completed briefings in the matter file for institutional memory.
