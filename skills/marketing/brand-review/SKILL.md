---
name: Brand Review
description: >
  Review content against brand voice, style guide, and messaging pillars.
  Flag deviations by severity with specific before/after fixes.
  Trigger phrases: "review this for brand voice", "check brand consistency",
  "audit copy for voice", "does this match our style guide",
  "brand compliance check", "review content against guidelines"
category: marketing
version: 1.0.0
tags:
  - brand
  - voice
  - style-guide
  - copy-review
  - compliance
---

# Brand Review

Review marketing content against your brand voice, style guide, and messaging pillars. Produces a severity-graded audit with specific before/after fixes for every deviation found.

## When to Use

- Checking a draft before it ships to ensure voice consistency
- Auditing existing content for terminology and tone alignment
- Onboarding new writers by showing what good looks like vs. current output
- Reviewing content from agencies or freelancers against internal standards
- Preparing for a brand refresh by cataloging current inconsistencies

## Workflow

### Step 1: Gather Brand Context

Collect the brand assets needed for review:

1. **Brand voice attributes** -- Ask for 3-5 adjectives that define the voice (e.g., "confident, approachable, precise")
2. **Style guide rules** -- Specific rules on terminology, capitalization, punctuation, formatting
3. **Messaging pillars** -- Core themes the brand communicates (e.g., "security-first", "developer-friendly")
4. **Banned words or phrases** -- Language the brand explicitly avoids
5. **Tone spectrum** -- Where the brand sits on formal/casual, technical/simple, bold/reserved

If the user has a brand guide document, parse it for these elements. If not, ask targeted questions.

### Step 2: Ingest Content for Review

Accept the content to be reviewed. Supported formats:

- Raw text pasted into the conversation
- Document files (PDF, DOCX, Google Doc links)
- URLs to published pages
- Email drafts or sequences
- Social media post batches

Record the content type and intended channel, as voice expectations shift by medium.

### Step 3: Run the Audit

Evaluate every sentence against the brand framework. Check for:

| Check Category | What to Look For |
|---|---|
| Voice alignment | Does tone match brand adjectives? |
| Terminology | Are approved terms used consistently? |
| Messaging pillars | Does content reinforce core themes? |
| Banned language | Any prohibited words or phrases? |
| Audience fit | Is complexity appropriate for the reader? |
| Formatting rules | Headlines, capitalization, punctuation |
| CTA consistency | Do calls-to-action follow brand patterns? |
| Jargon / cliches | Overused phrases that dilute the brand |

### Step 4: Classify Findings by Severity

Assign each deviation a severity level:

- **Critical** -- Directly contradicts brand positioning or uses banned language. Must fix before publish.
- **Major** -- Noticeable voice mismatch or terminology error. Should fix before publish.
- **Minor** -- Subtle inconsistency that a careful reader might notice. Fix if time allows.
- **Suggestion** -- Not a deviation, but an opportunity to strengthen brand alignment.

### Step 5: Generate Before/After Fixes

For every finding, provide:

1. The exact passage with the issue highlighted
2. What rule or guideline it violates
3. A rewritten version that fixes the issue
4. A brief explanation of why the fix works

### Step 6: Produce the Summary Report

Compile the full audit into a structured report.

## Output Format

```markdown
# Brand Review Report

## Overview
- **Content reviewed:** [title or description]
- **Channel:** [blog / email / social / landing page / etc.]
- **Date:** [review date]
- **Overall score:** [X/10]
- **Total findings:** [N] (Critical: X, Major: X, Minor: X, Suggestions: X)

## Brand Voice Alignment
[1-2 sentence assessment of overall voice match]

## Findings

### Critical Issues
#### 1. [Brief title]
- **Location:** [paragraph/section reference]
- **Before:** "[exact text with issue]"
- **Guideline violated:** [specific rule]
- **After:** "[corrected text]"
- **Why:** [explanation]

### Major Issues
[Same format as above]

### Minor Issues
[Same format as above]

### Suggestions
[Same format as above]

## Summary & Recommendations
- [Top 3 patterns observed across findings]
- [Recommended next steps]
```

## Examples

### Example 1: SaaS Product Blog Post

**User:** "Review this blog post for our brand. We're confident but not arrogant, technical but accessible. We never say 'simple' or 'easy' because our product solves hard problems."

**Output includes findings like:**
- **Critical:** Headline uses "The Easy Way to..." -- directly uses banned word "easy." Fix: "A Smarter Approach to..."
- **Major:** Paragraph 3 uses passive voice throughout, undermining the "confident" voice attribute. Fix: rewrite in active voice.
- **Minor:** Inconsistent capitalization of product feature names.

### Example 2: Email Sequence Review

**User:** "Check this 4-email onboarding sequence against our brand guide [attached]."

**Output includes:** Per-email findings with cross-sequence consistency checks -- ensuring voice doesn't drift between emails.

## Best Practices

1. **Always ask for brand context first.** Never assume voice attributes -- every brand is different.
2. **Review channel expectations.** A social post and a whitepaper have different acceptable tone ranges even for the same brand.
3. **Prioritize patterns over one-offs.** If the same issue appears 5 times, call it out as a pattern with a single fix recommendation rather than listing it 5 times.
4. **Be specific in rewrites.** Vague advice like "make it more engaging" is not actionable. Show the exact revised text.
5. **Score conservatively.** An 8/10 should mean genuinely strong alignment, not "no critical issues found."
6. **Distinguish voice from quality.** A grammatically perfect sentence can still be off-brand. Separate quality edits from voice edits.
7. **Note what works well.** Include 2-3 callouts of passages that nail the brand voice -- this reinforces good habits.
8. **Consider audience context.** Technical content for developers has different voice expectations than executive-facing material, even within the same brand.
