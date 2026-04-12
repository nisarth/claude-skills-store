---
name: Email Drafting
description: |
  Draft professional emails for various scenarios: responses, cold outreach,
  follow-ups, announcements, and escalations. Adjust tone, formality level,
  and length to match the audience and purpose.
  Trigger phrases: "draft an email", "write an email", "email template",
  "compose an email", "reply to this email", "follow-up email", "cold email"
version: 1.0.0
author: promptstore
tags: [productivity, email, communication, writing]
---

# Email Drafting

Draft clear, professional emails tailored to the recipient, purpose, and organizational context.

## Prerequisites

- Purpose of the email (what outcome you want)
- Recipient information (name, role, relationship)
- Context or background information
- Desired tone and formality level

## Workflow

### Step 1: Gather Context

Collect the information needed to draft the email:

1. **Recipient** - name, title, relationship to sender
2. **Purpose** - what action or response you want
3. **Context** - background the recipient needs
4. **Tone** - formal, professional, casual, urgent
5. **Constraints** - length limits, required inclusions, things to avoid
6. **Thread context** - if replying, what was the previous message about

### Step 2: Select Email Type

Determine the email category to apply the right structure:

- **Response** - replying to a received email
- **Cold outreach** - first contact with someone you do not know
- **Follow-up** - checking in after a previous conversation
- **Announcement** - sharing news with a group
- **Request** - asking for something specific
- **Escalation** - raising an issue to a higher level
- **Thank you** - expressing gratitude after an event or favor
- **Apology** - addressing a mistake or delay
- **Introduction** - connecting two people

### Step 3: Structure the Email

Apply the appropriate structure for the email type:

**Standard structure**:
1. Greeting - appropriate for the relationship
2. Opening line - context or reference to previous contact
3. Body - main message with key points
4. Call to action - clear next step for the recipient
5. Closing - professional sign-off

**Cold outreach structure**:
1. Personalized hook - something specific about the recipient
2. Value proposition - why they should care
3. Social proof - brief credibility marker
4. Soft call to action - low-commitment next step
5. Brief sign-off

**Escalation structure**:
1. Issue statement - what went wrong, one sentence
2. Impact - why this matters, with specifics
3. Timeline - what has happened so far
4. Ask - what you need from the recipient
5. Urgency indicator - when you need a response

### Step 4: Draft the Email

Write the email following these principles:

1. Lead with the most important information
2. Use short paragraphs (2-3 sentences maximum)
3. Bold or bullet key points for scanning
4. Include specific dates, numbers, and names
5. End with a clear, single call to action
6. Keep total length appropriate (50-200 words for most emails)

### Step 5: Review and Refine

Check the draft against these criteria:

- [ ] Purpose is clear within the first two sentences
- [ ] Tone matches the relationship and context
- [ ] Call to action is specific and actionable
- [ ] No unnecessary filler words or pleasantries
- [ ] All facts and names are correct
- [ ] Subject line is informative and concise
- [ ] Length is appropriate for the content

### Step 6: Provide the Draft

Present the email with:

1. Suggested subject line
2. Full email body
3. Notes on tone adjustments if needed
4. Alternative versions if the user wants options

## Output Format

```
**Subject**: <subject line>

---

<email body>

---

**Notes**: <any context about tone, alternatives, or customization options>
```

## Examples

### Example 1: Follow-Up After Meeting

**User**: "Write a follow-up email to Sarah after our product demo yesterday"

**Action**: Draft a concise follow-up thanking her for her time, recapping key points from the demo, attaching any promised materials, and suggesting a next step.

### Example 2: Cold Outreach

**User**: "Draft a cold email to a VP of Engineering about our developer tool"

**Action**: Write a short, personalized email with a relevant hook, one clear value proposition, and a low-pressure call to action like a 15-minute call.

### Example 3: Escalation

**User**: "I need to escalate this delayed project to my director"

**Action**: Draft a structured escalation email stating the issue, quantifying the impact, listing what has been tried, and making a specific ask for the director's intervention.

## Best Practices

1. **One email, one purpose** - do not combine multiple requests
2. **Write the subject line last** - it should summarize the final email
3. **Front-load the ask** - put the request in the first paragraph
4. **Be specific about deadlines** - "by Friday at 3pm" not "soon"
5. **Match the recipient's style** - mirror their formality level
6. **Shorter is better** - most emails should be under 150 words
7. **Avoid passive voice** - "Please review by Friday" not "It should be reviewed"
8. **Use bullet points for lists** - easier to scan than inline lists
9. **Proofread names and titles** - getting these wrong damages credibility
10. **Include context for forwarded threads** - do not assume the reader knows the history

## Error Handling

| Error | Cause | Recovery |
|-------|-------|----------|
| Missing recipient info | No name or context provided | Ask for recipient details before drafting |
| Wrong tone | Email too casual or too formal | Adjust formality level and redraft |
| Too long | Email exceeds appropriate length | Cut to essential points, move details to attachment |
| Unclear purpose | Email lacks a clear call to action | Add specific next step in the closing |
| Sensitive content | Email discusses confidential information | Flag sensitivity, suggest encryption or alternate channel |
