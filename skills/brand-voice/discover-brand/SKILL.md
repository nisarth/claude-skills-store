---
name: discover-brand
description: >
  Search connected platforms for brand materials and produce a discovery report.
  Use when onboarding a new brand, auditing existing brand assets, gathering
  source materials for guideline creation, or understanding a brand's current
  voice across channels. Trigger with "discover brand materials", "find brand
  assets", "brand discovery", or "audit brand content".
tags:
  - brand-voice
  - discovery
  - brand-audit
  - content-analysis
arguments:
  - name: brand
    description: "Brand name, domain, or company to discover materials for"
    required: true
  - name: sources
    description: "Specific sources to search: docs, website, social, transcripts, design, or all"
    required: false
---

# Brand Discovery

Search connected platforms and available sources for brand materials -- documents, transcripts, design assets, website content, and social media. Produce a structured discovery report cataloging what was found and initial voice observations.

## Workflow

### Step 1: Define Discovery Scope

Determine what to search for and where:

- **Brand identity**: Name, tagline, mission statement, value propositions.
- **Content sources**: Website copy, blog posts, email campaigns, social media, press releases.
- **Internal documents**: Brand guidelines (existing), pitch decks, investor materials, onboarding docs.
- **Multimedia**: Call transcripts (sales, support, webinars), video scripts, podcast notes.
- **Design assets**: Logos, color palettes, typography specs, visual style guides.
- **Platforms to search**: Google Drive, Notion, Confluence, Slack, Figma, Gong, public website.

### Step 2: Search and Collect

Execute searches across available platforms:

- **Document search**: Search connected file storage for brand guidelines, style guides, messaging frameworks, and brand books.
- **Website crawl**: Pull key pages (homepage, about, product, blog) to capture current public voice.
- **Social media scan**: Review recent posts across platforms for tone and messaging patterns.
- **Transcript search**: Search call recordings and meeting notes for how the brand is described verbally.
- **Design asset search**: Look for brand kits, logo files, and visual identity documentation in design tools.
- **Slack/chat search**: Search internal communications for brand-related discussions and decisions.

### Step 3: Catalog Findings

Organize discovered materials by type and utility:

- **Formal brand assets**: Official guidelines, logo files, approved messaging.
- **Informal brand signals**: Patterns observed in content, calls, and internal communication.
- **Gaps identified**: Missing or outdated materials that should exist.
- **Contradictions**: Conflicting voice, messaging, or visual elements across sources.
- **Freshness**: Note when each asset was last updated.

### Step 4: Initial Voice Observations

Analyze the collected materials for voice patterns:

- **Tone attributes**: What adjectives describe how the brand sounds? (e.g., confident, friendly, technical, casual).
- **Vocabulary patterns**: Recurring words, phrases, or terminology.
- **Audience assumptions**: Who the content appears to be written for.
- **Formality level**: Where the brand falls on the casual-to-formal spectrum.
- **Consistency assessment**: How consistent is the voice across channels and content types?

### Step 5: Produce Discovery Report

Compile findings into an actionable report.

## Output Format

```
## Brand Discovery Report: <brand name>

**Discovery Date**: <date>
**Sources Searched**: <list of platforms and content types>
**Materials Found**: <total count>

### Executive Summary
<3-4 sentences summarizing the state of brand materials and key observations>

### Discovered Assets

#### Formal Brand Materials
| Asset | Location | Last Updated | Status |
|-------|----------|-------------|--------|
| <asset name> | <platform/path> | <date> | Current / Outdated / Incomplete |

#### Content Samples
| Type | Source | URL/Path | Voice Notes |
|------|--------|----------|-------------|
| Website copy | Homepage | <URL> | <brief tone observation> |
| Blog post | Blog | <URL> | <brief tone observation> |
| Social post | <platform> | <URL> | <brief tone observation> |
| Email | <campaign> | <path> | <brief tone observation> |

#### Transcripts and Recordings
| Type | Source | Date | Voice Notes |
|------|--------|------|-------------|
| Sales call | <source> | <date> | <how the brand is described verbally> |
| Webinar | <source> | <date> | <tone and messaging patterns> |

#### Design Assets
| Asset | Location | Format | Notes |
|-------|----------|--------|-------|
| Logo | <path> | <format> | <variants available> |
| Color palette | <path> | <format> | <primary and secondary colors> |

### Initial Voice Observations

**Tone Attributes**: <3-5 adjectives describing the brand voice>
**Formality**: <spectrum placement: very casual / casual / balanced / formal / very formal>
**Vocabulary**: <notable recurring terms and phrases>
**Audience**: <who the content appears to target>

### Consistency Assessment
| Dimension | Consistency | Notes |
|-----------|------------|-------|
| Tone | High / Medium / Low | <observation> |
| Terminology | High / Medium / Low | <observation> |
| Messaging | High / Medium / Low | <observation> |
| Visual identity | High / Medium / Low | <observation> |

### Gaps and Recommendations
1. **<gap>**: <what is missing and why it matters>
2. **<gap>**: <what is missing and why it matters>
3. **<recommendation>**: <suggested next step>

### Recommended Next Steps
- [ ] <action item for brand team>
- [ ] <action item for brand team>
```

## Examples

**User**: "Run brand discovery for Acme Corp -- search everything"
**Action**: Search all connected platforms for Acme Corp brand materials, catalog findings, note voice patterns, identify gaps, produce the discovery report.

**User**: "Find our existing brand guidelines and any style docs"
**Action**: Search document storage and design tools for brand guidelines, style guides, and brand books. Report what was found and assess completeness.

**User**: "Discover brand materials before we create new guidelines"
**Action**: Comprehensive search across all sources to establish the current brand state as input for guideline generation. Flag inconsistencies that guidelines should resolve.

## Best Practices

- Search broadly first, then narrow. Brand materials often live in unexpected places.
- Catalog everything found, even if it appears outdated. It provides context for how the brand has evolved.
- Note contradictions without judgment. The discovery report is diagnostic, not prescriptive.
- Include informal sources like Slack messages and call transcripts. They often reveal the actual brand voice better than formal documents.
- Record the last-updated date for every asset. A brand guide from three years ago may no longer reflect current practice.
- Distinguish between aspirational brand (what the guidelines say) and actual brand (what the content shows).
- Flag gaps explicitly. Missing a messaging framework is as important a finding as finding one.
- This report is the foundation for guideline generation. Thoroughness here saves rework later.
- Respect access permissions. Only search platforms and documents the user has authorized.
