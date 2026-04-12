---
name: blog-post
description: >
  Write blog posts from ideation to publish-ready draft.
  Trigger with "write a blog post about", "draft a post on",
  "create an article about", "blog about", or when the user
  needs a how-to, listicle, opinion piece, or tutorial post
  with SEO optimization and calls to action.
tags:
  - writing
  - content
  - seo
  - marketing
arguments:
  - name: topic
    description: "The subject or working title for the blog post"
    required: true
  - name: format
    description: "Post format: how-to, listicle, opinion, tutorial, or narrative (default: how-to)"
    required: false
  - name: audience
    description: "Target reader persona or demographic"
    required: false
  - name: word_count
    description: "Target word count (default: 1200-1500)"
    required: false
---

# Blog Post Writing

Write a complete blog post from topic research through publish-ready draft, including SEO optimization, internal structure, and calls to action.

## Workflow

### Step 1: Research and Angle

Clarify the topic and develop a strong angle:

- Confirm the target audience, tone, and desired format with the user.
- Identify the core value proposition: what will the reader learn, feel, or do after reading?
- Note 3-5 key points or subtopics that must be covered.
- Identify a unique angle or hook that differentiates the post from existing content.

### Step 2: Outline

Build a structured outline before drafting:

- **Title options**: Propose 3 headline variants (curiosity-driven, benefit-driven, direct).
- **Introduction**: Hook, context, and thesis statement.
- **Body sections**: 3-7 sections with subheadings, each covering one key point.
- **Conclusion**: Summary, key takeaway, and call to action.
- Present the outline to the user for approval before drafting.

### Step 3: Draft

Write the full post following the approved outline:

- **Introduction**: Open with a hook (question, stat, story, or bold claim). State the problem and preview the solution. Keep it under 150 words.
- **Body**: Use subheadings (H2/H3) for scanability. Include examples, data, or anecdotes in each section. Vary paragraph length (2-4 sentences). Use transition phrases between sections.
- **Conclusion**: Restate the key takeaway. Include a clear call to action (subscribe, comment, try, download).

**Format-specific guidance:**
- **How-to**: Numbered steps, prerequisites, expected outcomes per step.
- **Listicle**: Consistent item structure, most compelling items first and last.
- **Opinion**: Strong thesis, counterarguments addressed, evidence-backed claims.
- **Tutorial**: Code blocks or screenshots, prerequisites section, troubleshooting tips.

### Step 4: SEO Optimization

Apply on-page SEO best practices:

- Include the primary keyword in the title, first paragraph, one H2, and conclusion.
- Suggest a meta description (150-160 characters) with the keyword and a benefit statement.
- Recommend 2-3 internal link placements and 1-2 external authority links.
- Suggest alt text for any proposed images.
- Ensure the URL slug is concise and keyword-rich.

### Step 5: Polish

Final quality pass:

- Check readability: aim for Flesch-Kincaid grade 7-9 for general audiences.
- Remove filler words and passive voice where possible.
- Verify all claims have supporting evidence or examples.
- Ensure the CTA is specific and actionable, not generic.

## Output Format

```
## [Blog Post Title]

**Meta description**: <150-160 chars>
**Target keyword**: <primary keyword>
**Suggested URL slug**: /blog/<slug>
**Estimated reading time**: <X> min

---

[Full blog post in Markdown with H2/H3 subheadings]

---

## SEO Notes
- **Internal links**: [suggested placements]
- **External links**: [authority sources]
- **Image suggestions**: [descriptions with alt text]
```

## Examples

**User**: "Write a blog post about remote team productivity"
**Action**: Clarify audience (managers vs. ICs), propose a how-to format, outline 5 strategies with examples, draft with SEO targeting "remote team productivity tips."

**User**: "Listicle on 10 JavaScript testing tools"
**Action**: Research current tools, outline with consistent item format (name, what it does, pros/cons, when to use), draft with comparison angle, optimize for "JavaScript testing tools 2024."

**User**: "Opinion post arguing that monorepos are better for startups"
**Action**: Build thesis with 3 supporting arguments, address polyrepo counterarguments, include real-world examples, draft with authoritative but accessible tone.

## Best Practices

- Always present the outline for approval before writing the full draft.
- Front-load value: readers decide to stay or leave in the first 100 words.
- Use concrete examples over abstract advice — "We reduced deploy time by 40%" beats "It improves efficiency."
- Break up long sections with bullet points, pull quotes, or callout boxes.
- End every post with a single, clear CTA — multiple CTAs dilute effectiveness.
- Match tone to audience: conversational for developer blogs, authoritative for B2B, warm for consumer.
- If the user provides a brand voice guide or style reference, follow it strictly.
