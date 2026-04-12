---
name: seo-report
description: >
  Generate SEO performance reports covering rankings, organic traffic,
  conversions, and actionable recommendations. Use when preparing weekly or
  monthly SEO updates, presenting results to stakeholders, tracking progress
  against goals, or diagnosing performance changes. Trigger with "SEO report",
  "SEO performance", "organic traffic report", or "ranking report".
tags:
  - seo
  - reporting
  - analytics
  - performance
arguments:
  - name: period
    description: "Reporting period: last week, last month, Q1 2025, custom date range"
    required: false
  - name: client
    description: "Client name or domain for the report"
    required: false
---

# SEO Performance Report

Generate a structured SEO performance report covering ranking movements, organic traffic, conversion metrics, and prioritized recommendations for the next period.

## Workflow

### Step 1: Gather Performance Data

Collect metrics from available data sources:

- **Google Search Console**: Impressions, clicks, CTR, average position by query and page.
- **Analytics (GA4)**: Organic sessions, engagement rate, conversions, revenue.
- **Rank tracking**: Position changes for target keywords.
- **Backlink data**: New and lost referring domains, domain authority changes.
- **Page-level metrics**: Top landing pages, new pages indexed, pages gaining or losing traffic.

### Step 2: Calculate Key Metrics

Compute the core performance indicators:

- **Organic traffic**: Sessions, users, and pageviews with period-over-period change.
- **Ranking summary**: Keywords in top 3, top 10, top 20, and total tracked positions.
- **Ranking movement**: Keywords that improved, declined, entered, or exited rankings.
- **Click-through rate**: Overall and by position bracket.
- **Conversions**: Goal completions, conversion rate, and revenue from organic traffic.
- **Visibility score**: Estimated search visibility based on ranking positions and search volumes.

### Step 3: Identify Wins and Losses

Highlight what changed and why:

- **Top gainers**: Keywords and pages with the biggest ranking or traffic improvements.
- **Top losers**: Keywords and pages with significant declines.
- **New rankings**: Keywords that entered the top 100 for the first time.
- **Lost rankings**: Keywords that dropped out of the tracked range.
- **Correlation analysis**: Connect ranking changes to known actions (content published, links built, technical fixes).

### Step 4: Content Performance

Evaluate how content is performing:

- **Top pages by traffic**: Highest-traffic organic landing pages.
- **Content published this period**: Performance of newly published content.
- **Content decay**: Pages losing traffic that may need updates.
- **Cannibalization**: Multiple pages competing for the same keywords.

### Step 5: Recommendations

Produce actionable next steps based on the data.

## Output Format

```
## SEO Performance Report: <client/domain>

**Period**: <date range>
**Compared to**: <prior period>

### Executive Summary
<3-4 sentences covering the most important performance trends and actions>

### Traffic Overview
| Metric | This Period | Prior Period | Change |
|--------|------------|-------------|--------|
| Organic Sessions | <n> | <n> | <+/- pct> |
| Organic Users | <n> | <n> | <+/- pct> |
| Impressions (GSC) | <n> | <n> | <+/- pct> |
| Clicks (GSC) | <n> | <n> | <+/- pct> |
| Avg. CTR | <pct> | <pct> | <+/- pct> |

### Ranking Summary
| Position Bracket | Current | Prior | Change |
|-----------------|---------|-------|--------|
| Top 3 | <n> | <n> | <+/- n> |
| Top 10 | <n> | <n> | <+/- n> |
| Top 20 | <n> | <n> | <+/- n> |

### Top Movers
**Gainers**
| Keyword | Previous Rank | Current Rank | Change |
|---------|-------------|-------------|--------|
| <keyword> | <rank> | <rank> | <+n> |

**Losers**
| Keyword | Previous Rank | Current Rank | Change |
|---------|-------------|-------------|--------|
| <keyword> | <rank> | <rank> | <-n> |

### Conversions
| Metric | This Period | Prior Period | Change |
|--------|------------|-------------|--------|
| Conversions | <n> | <n> | <+/- pct> |
| Conversion Rate | <pct> | <pct> | <+/- pct> |
| Revenue | $<n> | $<n> | <+/- pct> |

### Top Landing Pages
| Page | Sessions | Change | Conversions |
|------|----------|--------|-------------|
| <URL> | <n> | <+/- pct> | <n> |

### Recommendations for Next Period
1. **<action>**: <rationale and expected impact>
2. **<action>**: <rationale and expected impact>
3. **<action>**: <rationale and expected impact>
```

## Examples

**User**: "Monthly SEO report for March"
**Action**: Pull GSC, GA4, and rank tracking data for March, compare to February, identify top movers, produce the report with recommendations.

**User**: "Our rankings dropped -- generate a diagnostic report"
**Action**: Focus on ranking declines, identify affected keywords and pages, check for algorithm updates, technical issues, or lost backlinks, recommend corrective actions.

**User**: "Quick weekly SEO update for the team standup"
**Action**: Pull key metrics for the past week, highlight notable ranking changes and new content performance, keep it concise.

## Best Practices

- Lead with the business impact (traffic, conversions, revenue), not just ranking positions.
- Compare like periods. Monthly reports compare month-over-month; weekly reports compare week-over-week.
- Account for seasonality when interpreting trends. A December traffic dip may be normal for B2B.
- Connect actions to outcomes. If you published three articles last month, show how they performed.
- Include both wins and losses. Reports that only show good news lose credibility.
- Keep the executive summary to four sentences maximum. Details go in the sections below.
- Provide specific, actionable recommendations, not generic advice like "create more content."
- Track recommendations from prior reports to show progress and accountability.
- Note any algorithm updates that occurred during the period to contextualize ranking volatility.
