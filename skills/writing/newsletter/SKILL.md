---
name: newsletter
description: >
  Write email newsletters with curated content, summaries, formatted sections,
  compelling subject lines, and preview text. Trigger with "write a newsletter",
  "draft this week's email", "newsletter about", "email digest for",
  or when the user needs to produce a recurring or one-off newsletter
  for subscribers.
tags:
  - writing
  - email
  - newsletter
  - content-curation
arguments:
  - name: topic
    description: "Newsletter topic, theme, or edition (e.g., 'weekly product update', 'March AI roundup')"
    required: true
  - name: format
    description: "Format: digest, narrative, announcement, roundup, or hybrid (default: digest)"
    required: false
  - name: audience
    description: "Subscriber persona: developers, executives, customers, general public"
    required: false
---

# Newsletter Writing

Write email newsletters that subscribers open, read, and act on. Covers content curation, section writing, subject line optimization, and formatting for email clients.

## Workflow

### Step 1: Plan the Edition

Define the newsletter structure and content:

- Confirm the edition theme, cadence (weekly, monthly, ad hoc), and audience.
- Identify 3-7 content items to include: articles, updates, tips, announcements, or curated links.
- Determine the newsletter format:
  - **Digest**: Brief summaries of multiple items with links.
  - **Narrative**: Single-topic deep dive with a personal voice.
  - **Announcement**: Product launch, event, or major update.
  - **Roundup**: Curated links and resources around a theme.
  - **Hybrid**: Lead story plus curated items.
- Establish the primary CTA for this edition.

### Step 2: Write Subject Line and Preview Text

Craft the first impression — subject line and preview text determine open rates:

- Generate 3-5 subject line options using these proven patterns:
  - Curiosity gap: hints at value without revealing everything.
  - Benefit-driven: states what the reader will gain.
  - Numbered list: "5 tools that..." or "3 lessons from..."
  - Timely hook: ties to a current event or deadline.
- Keep subject lines under 50 characters for mobile display.
- Write preview text (40-90 characters) that complements — not repeats — the subject line.
- Avoid spam triggers: all caps, excessive punctuation, "free", "act now."

### Step 3: Write the Content

Draft each section following email-specific writing rules:

- **Header/banner**: Newsletter name, edition number or date, one-line tagline.
- **Lead section**: The most valuable or compelling item. 2-3 paragraphs max. Hook the reader immediately.
- **Body sections**: Each item gets a bold headline, 2-4 sentence summary, and a clear link or CTA. Use consistent formatting across items.
- **Personal note** (optional): A brief, authentic aside from the sender. Builds connection.
- **CTA section**: One primary action per newsletter. Make the button text specific ("Read the guide" not "Click here").
- **Footer**: Unsubscribe link, social links, contact info, and the reason they received this email.

### Step 4: Optimize for Email

Apply email-specific formatting and deliverability practices:

- Keep total word count between 200-500 words for digests, 500-1000 for narratives.
- Use short paragraphs (2-3 sentences max) — email is scanned, not read.
- Ensure the key message is visible without scrolling (above the fold).
- Use bullet points and bold text for scanability.
- Limit to 2-3 links per section to avoid spam filters.
- Include alt text for any images in case they are blocked.
- Test that the content makes sense in plain text (many clients strip HTML).

### Step 5: Review

Final quality check:

- Read the subject line + preview text together — do they create a compelling reason to open?
- Does the newsletter deliver on the subject line's promise within the first section?
- Is there exactly one clear CTA, and is it easy to find?
- Check all links are correct and descriptive.
- Verify personalization tokens (if any) have fallback values.

## Output Format

```
**Subject line options**:
1. [Option A]
2. [Option B]
3. [Option C]

**Preview text**: [40-90 characters]

---

# [Newsletter Name] — [Edition/Date]

[Lead section]

---

## [Section 1 Headline]
[Summary — 2-4 sentences]
[Link/CTA]

## [Section 2 Headline]
[Summary — 2-4 sentences]
[Link/CTA]

## [Section 3 Headline]
[Summary — 2-4 sentences]
[Link/CTA]

---

[Personal note or sign-off]

[Footer: unsubscribe, social links, legal]
```

## Examples

**User**: "Write this week's developer newsletter featuring our new API release"
**Action**: Lead with the API release announcement, add 2-3 curated developer resources, include a tutorial link as the CTA, write subject lines emphasizing the new capability.

**User**: "Monthly roundup of AI news for our subscribers"
**Action**: Curate 5-7 items, write concise summaries with commentary, organize by theme (research, tools, industry), open with the most significant development.

**User**: "Announcement newsletter for our product launch"
**Action**: Single-topic format, lead with the value proposition, include key features as scannable bullets, CTA to sign up or try the product, add a brief founder note.

## Best Practices

- Front-load value: the best item goes first, not last.
- Write subject lines last — you need to know the content to summarize it compellingly.
- One CTA per newsletter. Secondary actions can exist but should be visually subordinate.
- Maintain a consistent voice across editions — subscribers develop a relationship with the writer.
- Keep curated summaries original; do not copy-paste from source articles.
- Test subject lines by reading them as the reader would: in a crowded inbox between 20 other emails.
- If the user has past open-rate data, use it to inform subject line style and content priorities.
- Include a "reply to this email" prompt occasionally — replies boost deliverability and build engagement.
