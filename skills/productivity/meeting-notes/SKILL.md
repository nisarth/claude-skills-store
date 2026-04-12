---
name: Meeting Notes Processor
description: |
  Process raw meeting notes into structured summaries. Extract action items,
  key decisions, follow-ups, and open questions. Format into shareable documents
  with clear ownership and deadlines.
  Trigger phrases: "process meeting notes", "summarize meeting", "extract action items",
  "meeting summary", "format meeting notes", "what were the action items"
version: 1.0.0
author: promptstore
tags: [productivity, meetings, notes, action-items]
---

# Meeting Notes Processor

Transform raw, unstructured meeting notes into organized summaries with extracted action items, decisions, and follow-ups.

## Prerequisites

- Raw meeting notes (pasted text, file, or transcript)
- Meeting context: title, date, attendees (if not in the notes)
- Knowledge of project context for accurate categorization

## Workflow

### Step 1: Ingest Raw Notes

Accept meeting notes in any format:

1. Pasted text directly in the conversation
2. File path to a notes document
3. Transcript from a recording tool
4. Bullet points from a collaborative doc

If the notes lack metadata, ask for:

- Meeting title or topic
- Date and time
- List of attendees with roles

### Step 2: Extract Key Information

Parse the notes to identify:

1. **Decisions made** - conclusions the group reached
   - Look for phrases: "we decided", "agreed to", "going with", "approved"
2. **Action items** - tasks assigned to specific people
   - Look for phrases: "will do", "action:", "TODO", "follow up on", names + verbs
3. **Open questions** - unresolved issues needing further discussion
   - Look for phrases: "need to figure out", "TBD", "?", "open question"
4. **Key discussion points** - important topics covered
5. **Blockers raised** - issues preventing progress
6. **Deadlines mentioned** - any dates or timeframes referenced

### Step 3: Assign Ownership

For each action item:

1. Identify the responsible person (by name or role)
2. If no owner is clear, flag as "Owner: TBD"
3. Extract or assign a deadline based on context
4. Note any dependencies between action items

### Step 4: Categorize and Prioritize

Organize extracted items:

1. Group action items by owner or by topic
2. Flag urgent items (mentioned deadlines within 7 days)
3. Identify cross-team dependencies
4. Note items that require decisions before work can begin

### Step 5: Generate the Summary

Produce a structured meeting summary document.

### Step 6: Create Follow-Up Tasks

Optionally integrate with the task management system:

1. Add action items to TASKS.md with appropriate owners and deadlines
2. Create calendar reminders for follow-up meetings
3. Draft follow-up messages for stakeholders not in the meeting

## Output Format

```markdown
# Meeting Summary: <Title>

**Date**: YYYY-MM-DD
**Attendees**: Name 1, Name 2, Name 3
**Duration**: X minutes

## Key Decisions
1. Decision description — rationale or context
2. Decision description — rationale or context

## Action Items
| # | Action | Owner | Deadline | Status |
|---|--------|-------|----------|--------|
| 1 | Action description | Name | YYYY-MM-DD | Pending |
| 2 | Action description | Name | YYYY-MM-DD | Pending |
| 3 | Action description | TBD | TBD | Needs owner |

## Discussion Summary
- **Topic 1**: Brief summary of the discussion and outcome
- **Topic 2**: Brief summary of the discussion and outcome

## Open Questions
1. Question that needs resolution — suggested next step
2. Question that needs resolution — suggested next step

## Blockers
- Blocker description — impact and proposed resolution

## Next Steps
- Follow-up meeting: topic, suggested date
- Information needed from: person, topic
```

## Examples

### Example 1: Sprint Planning Notes

**User**: Pastes rough notes from a sprint planning session

**Action**: Extract user stories discussed, story point estimates, sprint commitments, and who is working on what. Format as a sprint plan summary.

### Example 2: Client Meeting

**User**: "Process these notes from our client call"

**Action**: Extract client requests, commitments made, timeline promises, and internal follow-ups. Separate client-facing action items from internal tasks.

### Example 3: Architecture Review

**User**: Provides transcript from a technical design discussion

**Action**: Extract design decisions with rationale, open technical questions, proof-of-concept assignments, and the next review date.

## Best Practices

1. **Preserve original meaning** - do not interpret or add information not in the notes
2. **Flag ambiguity** - if ownership or deadlines are unclear, mark as TBD
3. **Be concise** - summaries should be shorter than the original notes
4. **Use names consistently** - match the names used in the original notes
5. **Separate facts from opinions** - note when something is a suggestion versus a decision
6. **Include context for decisions** - capture why, not just what was decided
7. **Highlight deadlines** - make dates impossible to miss
8. **Ask clarifying questions** - if critical details are missing, ask before finalizing
9. **Format for scanning** - use tables and bullet points for quick reading
10. **Keep one summary per meeting** - do not merge multiple meetings

## Error Handling

| Error | Cause | Recovery |
|-------|-------|----------|
| No attendees listed | Notes lack participant info | Ask user to provide attendee list |
| Ambiguous action items | Unclear who owns a task | List the item with "Owner: TBD" and flag it |
| Missing context | Notes reference unknown projects | Ask user for project context |
| Transcript noise | Auto-transcription errors | Focus on extractable meaning, flag unclear sections |
| Duplicate items | Same action mentioned multiple times | Deduplicate and merge into one entry |
