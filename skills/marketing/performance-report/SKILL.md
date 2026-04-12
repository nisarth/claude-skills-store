---
name: Performance Report
description: >
  Build marketing performance reports with key metrics, trend analysis,
  wins and misses, and prioritized optimization recommendations.
  Trigger phrases: "marketing report", "campaign performance",
  "marketing metrics", "channel performance review",
  "monthly marketing report", "marketing dashboard",
  "how did our campaign perform"
category: marketing
version: 1.0.0
tags:
  - reporting
  - analytics
  - metrics
  - performance
  - optimization
---

# Performance Report

Build structured marketing performance reports with metric summaries, trend analysis, wins/misses, and prioritized optimization recommendations.

## When to Use

- Preparing weekly, monthly, or quarterly marketing reports
- Analyzing campaign results after completion
- Building executive summaries of channel performance
- Identifying what's working and what needs optimization
- Preparing data for budget allocation decisions

## Workflow

### Step 1: Gather Performance Data

Collect data from the user or connected tools:

1. **Reporting period** -- Dates for current period and comparison period
2. **Channels covered** -- Which channels to report on
3. **Raw metrics** -- Traffic, conversions, revenue, engagement by channel
4. **Goals/targets** -- What was the plan? Budget vs. actual
5. **Campaign details** -- Any specific campaigns that ran during the period
6. **Context** -- Seasonality, market events, product changes that affect numbers

### Step 2: Calculate Key Metrics

Compute derived metrics for each channel:

| Metric | Formula | Why It Matters |
|---|---|---|
| CAC | Total spend / New customers | Acquisition efficiency |
| ROAS | Revenue / Ad spend | Ad profitability |
| CTR | Clicks / Impressions | Creative effectiveness |
| Conversion rate | Conversions / Visitors | Funnel efficiency |
| CPL | Spend / Leads | Lead gen efficiency |
| LTV:CAC ratio | Lifetime value / CAC | Unit economics |
| Email engagement | Opens, clicks, unsubs | List health |
| MQL to SQL rate | SQLs / MQLs | Lead quality |

### Step 3: Analyze Trends

Compare current period to:

- **Previous period** (week-over-week, month-over-month)
- **Same period last year** (year-over-year, if data available)
- **Targets/plan** (actual vs. goal)

Flag metrics that moved significantly (>10% change) with direction indicators.

### Step 4: Identify Wins and Misses

Categorize findings:

**Wins** -- Metrics that exceeded targets or improved significantly. Explain why.
**Misses** -- Metrics that fell short. Diagnose the root cause.
**Watch items** -- Metrics trending in a concerning direction but not yet critical.

### Step 5: Generate Recommendations

Provide prioritized, actionable recommendations:

- **High impact, low effort** -- Quick wins to implement this week
- **High impact, high effort** -- Strategic investments for next quarter
- **Low impact** -- Deprioritize or stop doing

### Step 6: Compile the Report

Assemble into the final format.

## Output Format

```markdown
# Marketing Performance Report
**Period:** [start date] - [end date]
**Prepared:** [date]

## Executive Summary
[3-5 bullet points: top-line results, biggest win, biggest miss, key recommendation]

## Scorecard

| Metric | Target | Actual | vs. Target | vs. Prior Period |
|---|---|---|---|---|
| Traffic | [X] | [X] | [+/-X%] | [+/-X%] |
| Leads (MQL) | [X] | [X] | [+/-X%] | [+/-X%] |
| Pipeline | $[X] | $[X] | [+/-X%] | [+/-X%] |
| Revenue | $[X] | $[X] | [+/-X%] | [+/-X%] |
| CAC | $[X] | $[X] | [+/-X%] | [+/-X%] |
| ROAS | [X] | [X] | [+/-X%] | [+/-X%] |

## Channel Performance

### Paid Media
[Metrics, trends, and analysis for paid channels]

### Organic / SEO
[Metrics, trends, and analysis for organic]

### Email
[Metrics, trends, and analysis for email]

### Social Media
[Metrics, trends, and analysis for social]

## Campaign Highlights
### [Campaign Name]
- **Objective:** [goal]
- **Results:** [key metrics]
- **Assessment:** [on track / exceeded / below target]
- **Learning:** [what we learned]

## Wins
1. [Win with data and explanation]
2. [Win with data and explanation]

## Misses
1. [Miss with root cause and severity]
2. [Miss with root cause and severity]

## Recommendations
### This Week (Quick Wins)
1. [Action] -- Expected impact: [X]

### This Month (Strategic)
1. [Action] -- Expected impact: [X]

### Next Quarter (Investment)
1. [Action] -- Expected impact: [X]

## Appendix
- Raw data tables
- Methodology notes
- Glossary of metrics
```

## Examples

### Example 1: Monthly Channel Report

**Input:** "Here are our March numbers: 45K website visits (target 50K), 320 MQLs (target 300), $15K ad spend, 12 demos booked."

**Output:** Full report showing traffic missed target by 10% but MQLs exceeded by 7%, suggesting higher-quality traffic. CPL of $47 vs. benchmark. Recommendation to shift budget from underperforming display to overperforming LinkedIn.

### Example 2: Campaign Wrap Report

**Input:** "Our product launch campaign ran for 4 weeks. Total spend $25K. Results: 2.1M impressions, 890 leads, 45 demos, 12 closed deals at $180K total revenue."

**Output:** Campaign ROI of 7.2x, CPL of $28, demo-to-close rate of 27%. Breakdown by channel. Recommendations for the next launch.

## Best Practices

1. **Lead with the story, not the numbers.** Executives want to know what happened and what to do about it, not a data dump.
2. **Always compare to something.** Raw numbers are meaningless without context -- show vs. target, vs. prior period, or vs. benchmark.
3. **Diagnose misses, don't just report them.** "Traffic was down 10%" is a fact. "Traffic was down 10% because we paused paid search during the site migration" is useful.
4. **Quantify recommendations.** "Increase LinkedIn budget" is vague. "Shift $2K from display to LinkedIn to capture an estimated 40 additional MQLs" is actionable.
5. **Keep the executive summary to 5 bullets.** If leadership reads nothing else, these 5 points should convey the full picture.
6. **Separate leading from lagging indicators.** Traffic and engagement are leading. Revenue is lagging. Report both.
7. **Flag data quality issues.** If tracking was broken or attribution is uncertain, say so. Don't present unreliable data as fact.
8. **Include a "stop doing" recommendation.** The most valuable insight is often what to cut, not what to add.
