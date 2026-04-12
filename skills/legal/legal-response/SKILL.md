---
name: legal-response
description: >
  Draft responses to common legal inquiries using templates with built-in
  escalation checks for situations requiring senior counsel. Use when responding
  to data subject requests, litigation holds, vendor questions, or regulatory
  inquiries. Trigger with "draft legal response", "respond to this legal inquiry",
  "DSR response", or "reply to legal notice".
tags:
  - legal
  - response
  - templates
arguments:
  - name: inquiry_type
    description: "Type: dsr, litigation-hold, vendor-question, regulatory, cease-desist, subpoena, general"
    required: false
  - name: inquiry
    description: "The incoming inquiry or request to respond to"
    required: true
---

# Legal Response Drafting

Draft responses to common legal inquiries using organizational templates. Includes escalation checks to ensure matters requiring senior or outside counsel are not handled with a standard template.

## Workflow

### Step 1: Classify the Inquiry

Determine type: DSR (access, deletion, correction), litigation hold, vendor legal question, regulatory inquiry, cease and desist, subpoena, or general correspondence.

### Step 2: Run Escalation Checks

Before drafting, check whether the matter should be escalated:

- **Senior counsel**: Litigation risk above $100K, regulatory enforcement, executive involvement, M&A, novel questions.
- **Outside counsel**: Active litigation, government investigation, criminal exposure, specialized regulatory domains.
- **Executive**: PR risk, board-level disclosure, material financial exposure.
- **Do not template**: Ambiguous facts, references to ongoing litigation, or sender is an enforcement agency.

If escalation triggers, output the escalation recommendation instead of a draft.

### Step 3: Select and Populate Template

Match to the appropriate response template. Populate with case-specific facts. Adjust tone based on relationship. Include required disclaimers and privilege markings.

### Step 4: Validate

Verify factual assertions, confirm deadlines, ensure no unintended admissions, check privilege preservation, and confirm every point in the inquiry is addressed.

## Output Format

```
## Legal Response Draft
**Inquiry Type**: [Classification] | **Received**: [Date] | **Due**: [Date]
**Escalation Check**: [PASSED / ESCALATED to (whom)]

### Draft Response
[Full text of the drafted response]

### Internal Notes
- Template used: [Template ID]
- Follow-up actions: [List with owners and dates]
- Deadline: Response must be sent by [date]
```

## Examples

**User**: "We received a GDPR data access request from a customer in France"
**Action**: Classify as DSR-access, run escalation checks (standard -- no escalation), select GDPR Article 15 template, populate with 30-day deadline, and draft acknowledgment.

**User**: "A competitor sent us a cease and desist about our product name"
**Action**: Classify as cease-and-desist, escalation triggered (IP dispute with litigation risk), output escalation recommendation to IP counsel.

**User**: "Our vendor is asking about our indemnification obligations under the MSA"
**Action**: Classify as vendor-question, no escalation, review the MSA clause, draft response explaining contractual obligations.

## Best Practices

- Always run escalation checks before drafting. A templated response to a matter needing senior judgment creates significant risk.
- Never waive privilege in a templated response.
- Calculate response deadlines from date of receipt, not date of drafting.
- For DSRs, verify requester identity before providing personal data.
- For regulatory responses, err on the side of escalation.
- Never include more information than what was requested.
