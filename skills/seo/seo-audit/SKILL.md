---
name: seo-audit
description: >
  Run a comprehensive SEO audit covering crawl issues, on-page optimization,
  PageSpeed performance, technical SEO health, and content gaps. Use when
  assessing a site's SEO health, onboarding a new client, preparing a quarterly
  review, or diagnosing a traffic drop. Trigger with "SEO audit", "audit this
  site", "check SEO health", or "site audit".
tags:
  - seo
  - audit
  - technical-seo
  - content
arguments:
  - name: url
    description: "Root URL of the site to audit"
    required: true
  - name: focus
    description: "Focus area: technical, content, on-page, speed, or full"
    required: false
---

# SEO Audit

Perform a comprehensive SEO audit covering crawl health, on-page optimization, page speed, technical infrastructure, and content gaps. Produce a prioritized findings report with actionable fixes.

## Workflow

### Step 1: Crawl Analysis

Assess how search engines can access and understand the site:

- **Robots.txt**: Check for overly restrictive directives blocking important pages.
- **XML sitemap**: Verify existence, accuracy, and submission status.
- **Crawl errors**: Identify 404s, 5xx errors, redirect chains, and redirect loops.
- **Index coverage**: Pages indexed vs. submitted, excluded pages and reasons.
- **Canonical tags**: Check for missing, self-referencing, or conflicting canonicals.
- **Hreflang**: Validate international targeting markup if applicable.

### Step 2: On-Page Optimization

Evaluate page-level SEO elements across key pages:

- **Title tags**: Length (50-60 chars), keyword placement, uniqueness, click-worthiness.
- **Meta descriptions**: Length (150-160 chars), call to action, uniqueness.
- **Heading hierarchy**: Proper H1 usage (one per page), logical H2-H6 nesting.
- **Content quality**: Thin pages, duplicate content, keyword stuffing indicators.
- **Image optimization**: Alt text presence, file size, modern formats (WebP, AVIF).
- **Internal linking**: Orphan pages, link depth, anchor text distribution.

### Step 3: Page Speed and Core Web Vitals

Measure performance metrics that impact rankings:

- **Largest Contentful Paint (LCP)**: Target under 2.5 seconds.
- **Interaction to Next Paint (INP)**: Target under 200 milliseconds.
- **Cumulative Layout Shift (CLS)**: Target under 0.1.
- **Time to First Byte (TTFB)**: Server response time.
- **Resource optimization**: Unused JavaScript, render-blocking CSS, image compression.
- **Mobile vs. desktop**: Performance gap analysis.

### Step 4: Technical SEO Infrastructure

Review the technical foundation:

- **HTTPS**: Certificate validity, mixed content issues, HTTP-to-HTTPS redirects.
- **Mobile-friendliness**: Responsive design, viewport configuration, tap targets.
- **Structured data**: Schema markup presence, validation errors, rich result eligibility.
- **URL structure**: Clean URLs, parameter handling, pagination.
- **JavaScript rendering**: Client-side rendering issues, dynamic content accessibility.
- **Log file analysis**: Crawl budget utilization if server logs are available.

### Step 5: Content Gap Analysis

Identify opportunities the site is missing:

- **Competitor comparison**: Topics competitors rank for that this site does not cover.
- **Search intent alignment**: Pages targeting informational queries with commercial content or vice versa.
- **Content freshness**: Pages with outdated information that need updates.
- **Topical authority**: Missing subtopics within the site's core themes.

## Output Format

```
## SEO Audit Report: <domain>

**Audit Date**: <date>
**Pages Analyzed**: <count>
**Overall Health Score**: <score>/100

### Executive Summary
<3-4 sentences covering the most impactful findings>

### Critical Issues (fix immediately)
| # | Issue | Pages Affected | Impact | Fix |
|---|-------|---------------|--------|-----|
| 1 | <issue> | <count> | High | <action> |

### Warnings (fix within 30 days)
| # | Issue | Pages Affected | Impact | Fix |
|---|-------|---------------|--------|-----|
| 1 | <issue> | <count> | Medium | <action> |

### Opportunities (prioritize by ROI)
| # | Opportunity | Estimated Impact | Effort |
|---|-------------|-----------------|--------|
| 1 | <opportunity> | <traffic/ranking gain> | <level> |

### Core Web Vitals
| Metric | Mobile | Desktop | Status |
|--------|--------|---------|--------|
| LCP | <time> | <time> | Pass/Fail |
| INP | <time> | <time> | Pass/Fail |
| CLS | <score> | <score> | Pass/Fail |

### Content Gaps
| Topic | Competitor Coverage | Search Volume | Priority |
|-------|-------------------|---------------|----------|
| <topic> | <count> competitors | <volume> | High/Med/Low |

### Prioritized Action Plan
1. <highest impact action with timeline>
2. <second priority>
3. <third priority>
```

## Examples

**User**: "Run a full SEO audit on example.com"
**Action**: Crawl the site, check on-page elements, run PageSpeed analysis, review technical setup, identify content gaps, produce a prioritized report.

**User**: "Our organic traffic dropped 20% -- audit the site to find out why"
**Action**: Focus on recent changes (new robots.txt rules, lost pages, Core Web Vitals regressions), compare pre/post traffic data, identify likely causes.

**User**: "Technical SEO audit only for our staging site before launch"
**Action**: Focus on crawlability, indexation controls, redirects, structured data, and mobile readiness. Skip content gap analysis.

## Best Practices

- Prioritize findings by impact, not by quantity. Ten missing alt tags matter less than one blocked section in robots.txt.
- Always check mobile and desktop separately. Google uses mobile-first indexing.
- Correlate technical issues with traffic data when possible to demonstrate business impact.
- Run PageSpeed tests on representative pages, not just the homepage.
- Check both Google Search Console and third-party tools for a complete picture.
- Note which issues are quick wins (high impact, low effort) to build momentum.
- Schedule regular audits (monthly or quarterly) rather than treating them as one-off events.
- Document the site's current state as a baseline for measuring future improvements.
