---
name: seo-content-brief
description: >
  Build an SEO content brief for a target keyword by analyzing the top 10 SERP
  results, headings, entities, People Also Ask questions, and competitor word
  counts. Outputs a structured brief for writers. Trigger with "content brief",
  "SEO brief for", "brief this keyword", or "write a content brief".
tags:
  - seo
  - content
  - content-strategy
  - writing
arguments:
  - name: keyword
    description: "Target keyword or topic to build the brief for"
    required: true
  - name: url
    description: "Optional target URL if updating an existing page"
    required: false
---

# SEO Content Brief

Build a data-driven SEO content brief by analyzing the top 10 SERP results for a target keyword. Extract headings, entities, People Also Ask questions, and competitor benchmarks to guide content creation.

## Workflow

### Step 1: SERP Analysis

Analyze the current search results for the target keyword:

- **Top 10 results**: Title, URL, meta description, content type (blog, product, guide, tool).
- **SERP features**: Featured snippets, People Also Ask, knowledge panels, video carousels, image packs.
- **Search intent**: Informational, navigational, commercial, or transactional.
- **Content format**: Listicle, how-to, comparison, definition, tutorial, case study.
- **Dominant content type**: Determine what Google is rewarding for this query.

### Step 2: Competitor Content Analysis

Deep-dive into the top-ranking pages:

- **Heading structure**: Extract H1, H2, and H3 headings from each top result.
- **Word count**: Calculate the range and median word count across the top 10.
- **Key subtopics**: Identify sections that appear across multiple competitors.
- **Unique angles**: Note differentiated content that only one or two competitors cover.
- **Content freshness**: Publication and last-updated dates.
- **Media usage**: Images, videos, infographics, interactive elements.

### Step 3: Entity and Topic Extraction

Identify the semantic landscape:

- **Primary entities**: People, products, concepts, and brands consistently mentioned.
- **Related terms**: Semantically related keywords and phrases (LSI concepts).
- **Topic clusters**: Subtopics that support topical authority around the main keyword.
- **Missing entities**: Concepts the top results cover that any existing page does not.

### Step 4: People Also Ask and Related Searches

Capture question-based opportunities:

- **PAA questions**: All visible People Also Ask questions from the SERP.
- **Related searches**: Bottom-of-SERP suggestions.
- **Autocomplete suggestions**: Variations Google suggests while typing the query.
- **Question clustering**: Group similar questions to avoid redundancy.

### Step 5: Build the Brief

Compile all research into an actionable content brief.

## Output Format

```
## SEO Content Brief: <target keyword>

**Target URL**: <new page or existing URL>
**Search Intent**: Informational / Commercial / Transactional
**Content Format**: <recommended format>
**Target Word Count**: <range based on competitors>
**Difficulty Assessment**: Easy / Medium / Hard

### Search Landscape
- **Monthly search volume**: <volume>
- **SERP features present**: <list>
- **Top competitor domains**: <list>

### Recommended Title
- Option A: <title, 50-60 characters>
- Option B: <title, 50-60 characters>

### Meta Description
<150-160 character meta description with call to action>

### Required Heading Structure

```
H1: <main heading>
  H2: <section>
    H3: <subsection>
  H2: <section>
    H3: <subsection>
  H2: <section>
  H2: FAQ
```

### Must-Cover Subtopics
| Subtopic | Competitor Coverage | Priority |
|----------|-------------------|----------|
| <topic> | <X of 10 competitors> | Required |
| <topic> | <X of 10 competitors> | Required |
| <topic> | <X of 10 competitors> | Recommended |

### Key Entities to Include
- <entity 1>
- <entity 2>
- <entity 3>

### People Also Ask (answer in content)
1. <question>
2. <question>
3. <question>
4. <question>

### Internal Linking Targets
- <related page on site> -- anchor: <suggested anchor text>

### Differentiation Angle
<how to make this piece stand out from existing top results>

### Notes for Writer
- <specific guidance on tone, depth, or audience>
```

## Examples

**User**: "Build a content brief for 'how to migrate from Heroku to AWS'"
**Action**: Analyze top 10 SERP results, extract heading patterns, identify required subtopics (cost comparison, step-by-step, common pitfalls), compile the brief.

**User**: "Content brief for our existing pricing page targeting 'project management tool pricing'"
**Action**: Analyze competitors, identify missing sections on the current page, recommend additions, and note the commercial intent requiring comparison content.

**User**: "Quick brief for 'best CRM for small business' -- focus on headings and word count"
**Action**: Pull heading structures from top results, calculate word count benchmarks, provide a streamlined brief.

## Best Practices

- Match the search intent precisely. A transactional keyword needs product-focused content, not a blog post.
- Use competitor heading structures as a baseline but encourage original organization.
- Set a word count range, not a fixed target. Quality matters more than length.
- Include differentiation guidance. Writers need to know why their piece should rank above what already exists.
- Note which subtopics are required (covered by 7+ of 10 competitors) vs. recommended (covered by 3-6).
- Provide internal linking targets to strengthen the site's topical authority.
- Update briefs when SERP results shift significantly. A brief from 6 months ago may be stale.
- Include PAA questions as FAQ candidates to capture featured snippet opportunities.
- Specify the target audience and their knowledge level to set the right depth and tone.
