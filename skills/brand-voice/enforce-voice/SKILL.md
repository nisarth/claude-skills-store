---
name: enforce-voice
description: >
  Apply brand guidelines to content creation by checking tone, terminology,
  messaging pillars, and flagging deviations. Use when reviewing a draft for
  brand consistency, writing content that must match brand voice, editing copy
  to align with guidelines, or auditing existing content. Trigger with "check
  brand voice", "apply brand guidelines", "is this on-brand", "review for
  brand consistency", or "enforce voice".
tags:
  - brand-voice
  - content-review
  - quality-assurance
  - consistency
arguments:
  - name: content
    description: "Content to review: text, URL, file path, or pasted draft"
    required: true
  - name: guidelines
    description: "Brand guidelines source: file path, URL, or 'default' for stored guidelines"
    required: false
---

# Brand Voice Enforcement

Apply brand guidelines to content by checking tone, terminology, messaging pillars, and formatting conventions. Flag deviations by severity and provide specific corrections.

## Workflow

### Step 1: Load Brand Guidelines

Retrieve and parse the applicable brand guidelines:

- **Stored guidelines**: Load from the configured brand guide file or memory.
- **Tone attributes**: Extract the defined tone descriptors (e.g., confident but not arrogant, helpful but not patronizing).
- **Terminology rules**: Approved terms, banned terms, and required substitutions.
- **Messaging pillars**: Core value propositions and key messages.
- **Formatting conventions**: Capitalization rules, punctuation preferences, number formatting.
- **Channel-specific rules**: Adjustments for email vs. social vs. website vs. formal documents.

### Step 2: Analyze the Content

Read the content to be reviewed and classify it:

- **Content type**: Blog post, email, social post, landing page, internal doc, presentation.
- **Target audience**: Who the content is written for.
- **Purpose**: Inform, persuade, support, announce, sell.
- **Channel**: Where the content will be published.
- **Length**: Word count and structure overview.

### Step 3: Check Tone Alignment

Evaluate the content's tone against brand guidelines:

- **Tone consistency**: Does the content match the defined tone attributes throughout?
- **Tone shifts**: Are there sections where the tone changes inappropriately?
- **Emotional register**: Is the emotional intensity appropriate for the content type?
- **Formality level**: Does the formality match the guidelines for this channel?
- **Brand personality**: Does the content sound like the brand would sound?

### Step 4: Check Terminology and Messaging

Verify language choices against the guidelines:

- **Banned terms**: Flag any words or phrases on the do-not-use list.
- **Required terms**: Check whether approved terminology is used consistently.
- **Product names**: Verify correct capitalization and formatting of product and feature names.
- **Messaging pillars**: Confirm alignment with core value propositions.
- **Competitor mentions**: Check the policy on naming competitors.
- **Inclusive language**: Flag language that conflicts with inclusivity guidelines.

### Step 5: Check Formatting and Style

Review mechanical elements:

- **Capitalization**: Title case vs. sentence case per guidelines.
- **Punctuation**: Oxford comma, exclamation point limits, dash usage.
- **Number formatting**: Numerals vs. words, currency, percentages.
- **Abbreviations**: First-use expansion, approved acronyms.
- **Link text**: Descriptive link text vs. "click here."

### Step 6: Produce the Review

Compile findings with severity ratings and specific fixes.

## Output Format

```
## Brand Voice Review

**Content**: <title or description>
**Type**: <content type>
**Channel**: <where it will be published>
**Overall Alignment**: On-brand / Mostly on-brand / Needs work / Off-brand

### Summary
<2-3 sentence assessment of overall brand alignment>

### Deviations Found

#### Critical (must fix before publishing)
| # | Location | Issue | Guideline | Suggested Fix |
|---|----------|-------|-----------|---------------|
| 1 | <paragraph/line> | <what is wrong> | <relevant rule> | <specific correction> |

#### Moderate (should fix)
| # | Location | Issue | Guideline | Suggested Fix |
|---|----------|-------|-----------|---------------|
| 1 | <paragraph/line> | <what is wrong> | <relevant rule> | <specific correction> |

#### Minor (consider fixing)
| # | Location | Issue | Guideline | Suggested Fix |
|---|----------|-------|-----------|---------------|
| 1 | <paragraph/line> | <what is wrong> | <relevant rule> | <specific correction> |

### Tone Assessment
- **Target tone**: <from guidelines>
- **Actual tone**: <what was detected>
- **Alignment**: Strong / Moderate / Weak
- **Notes**: <specific observations>

### Terminology Check
- **Banned terms found**: <list or "none">
- **Missing required terms**: <list or "none">
- **Product name errors**: <list or "none">

### Positive Highlights
- <elements that are well-aligned with brand voice>

### Revised Version (optional)
<If requested, provide the full content with corrections applied>
```

## Examples

**User**: "Check if this blog post matches our brand voice"
**Action**: Load stored brand guidelines, analyze the post for tone, terminology, and messaging alignment, flag deviations with corrections.

**User**: "Review this email campaign draft for brand consistency"
**Action**: Apply email-specific brand rules, check tone for the audience, verify terminology and formatting, produce the review.

**User**: "Is this landing page on-brand? Fix anything that isn't."
**Action**: Review the landing page against guidelines, flag issues, and produce a revised version with all corrections applied.

**User**: "Audit our top 5 blog posts for brand voice consistency"
**Action**: Review each post against guidelines, identify common deviation patterns across posts, recommend systemic fixes.

## Best Practices

- Load the most current version of brand guidelines. Outdated rules create false flags.
- Severity matters. A banned term in a headline is critical; a minor tone wobble in a long blog post is minor.
- Provide the specific correction, not just the problem. "Too casual" is less useful than replacing the exact sentence.
- Respect the writer's voice within the brand guidelines. Enforcement should align, not flatten.
- For channel-specific content, apply channel-specific rules. Social media voice may be deliberately more casual than website copy.
- Highlight what the content does well. Positive reinforcement encourages continued alignment.
- When guidelines are ambiguous, note the ambiguity rather than making a judgment call.
- Track recurring deviations across content to identify training opportunities or guideline gaps.
- If no brand guidelines are available, offer to run brand discovery and guideline generation first.
