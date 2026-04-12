---
name: metrics-review
description: |
  Review and analyze product metrics with trend analysis and actionable insights. Use when running a weekly, monthly, or quarterly metrics review, investigating a sudden spike or drop, comparing performance against targets, or turning raw numbers into a narrative.
  Trigger phrases: "metrics review", "review our numbers", "what happened to our metrics",
  "weekly review", "monthly metrics", "KPI review", "why did X drop",
  "analyze these metrics", "dashboard review", "performance review numbers"
---

# Product Metrics Review

Review product metrics systematically: identify trends, investigate anomalies, compare against targets, and produce actionable insights for stakeholders.

## Workflow

### Step 1: Establish Context

Before looking at numbers, clarify:

1. **Time period**: What window are we reviewing? (week, month, quarter)
2. **Comparison baseline**: Prior period, same period last year, or target/plan?
3. **Metric set**: Which KPIs matter most? (If unknown, start with the standard set below)
4. **Known events**: Any launches, incidents, holidays, or changes during the period?

Standard product metric set if none specified:

| Category | Metrics |
|----------|---------|
| **Acquisition** | New signups, activation rate, traffic by channel |
| **Engagement** | DAU/WAU/MAU, session frequency, feature adoption |
| **Retention** | D1/D7/D30 retention, churn rate, cohort curves |
| **Revenue** | MRR/ARR, ARPU, expansion/contraction, conversion rate |
| **Quality** | Error rate, load time, support ticket volume, NPS/CSAT |

### Step 2: Scan for Signals

Review each metric against its baseline:

```
| Metric | Current | Prior | Delta | vs Target | Signal |
|--------|---------|-------|-------|-----------|--------|
| DAU    | 12,400  | 11,800| +5.1% | Above     | Normal |
| Churn  | 4.2%    | 3.1%  | +1.1pp| Above     | Alert  |
```

Flag metrics as:
- **Alert**: Moved more than 2x normal variance or crossed a threshold
- **Watch**: Moved more than expected but not yet critical
- **Normal**: Within expected range
- **Positive**: Improved beyond target

### Step 3: Investigate Anomalies

For each Alert or Watch signal, diagnose:

1. **When did it start?** Narrow the timeframe. Daily or hourly granularity.
2. **Is it real?** Check for data pipeline issues, tracking changes, or definition drift.
3. **Is it broad or narrow?** Segment by platform, geography, cohort, plan tier.
4. **What else changed?** Correlate with deployments, campaigns, external events.
5. **Is it persistent or one-time?** Check if the trend is continuing or already reverting.

Use the "five whys" to find root cause. Do not stop at the first explanation.

### Step 4: Compare Against Targets

For each metric with a target:

```
### [Metric Name]
- **Target**: [Value]
- **Actual**: [Value]
- **Gap**: [+/- Value and %]
- **Trajectory**: [On track / At risk / Off track]
- **Forecast**: [If current trend continues, where do we land?]
```

If targets do not exist, recommend them based on historical performance and growth rate.

### Step 5: Produce the Review

```
## Metrics Review: [Period]
Prepared: [Date]

### TL;DR
[2-3 sentences: overall health, biggest win, biggest concern]

### Scorecard
[Table with all metrics, status indicators]

### Highlights
1. [Positive trend with quantification and likely cause]
2. [Positive trend with quantification and likely cause]

### Concerns
1. [Negative trend with quantification, investigation results, recommended action]
2. [Negative trend with quantification, investigation results, recommended action]

### Deep Dive: [Most Important Anomaly]
[Root cause analysis with supporting data]

### Actions
| Action | Owner | Priority | Due |
|--------|-------|----------|-----|
| [Action 1] | [Name] | P1 | [Date] |
| [Action 2] | [Name] | P2 | [Date] |

### What to Watch Next Period
- [Metric or trend to monitor]
- [Metric or trend to monitor]
```

## Cadence-Specific Guidance

**Weekly reviews**: Focus on short-term signals and operational health. Keep it brief. Emphasize what changed and what to do about it this week.

**Monthly reviews**: Include trend lines and cohort analysis. Compare to plan. Identify strategic themes, not just tactical issues.

**Quarterly reviews**: Step back to strategic health. Are we moving the right metrics? Should targets be revised? Include competitive and market context.

## Examples

### Example 1: Investigating a Drop
**User**: "Signups dropped 20% this week."
**Response**: Segment by channel to isolate the source. Check paid vs. organic. Look for tracking changes or site issues. Compare day-by-day to find the exact inflection. Check if the funnel is broken (traffic down vs. conversion down). Cross-reference with any deploys or campaign changes.

### Example 2: Routine Weekly Review
**User**: "Here are our weekly numbers: [data]. How are we doing?"
**Response**: Build the scorecard, flag alerts and watches, provide 2-3 highlights and 1-2 concerns with recommended actions. Keep the narrative concise for a team meeting format.

### Example 3: Target Setting
**User**: "We need to set Q3 targets for our key metrics."
**Response**: Analyze trailing 6-month trend lines. Calculate growth rates. Propose targets at current trajectory and stretch targets at 1.5x growth rate. Note which metrics have the most variance and should have wider ranges.

## Best Practices

1. **Lead with the story, not the spreadsheet.** Executives want "retention improved because X" not a wall of numbers.
2. **Always compare.** A number without context is meaningless. Compare to prior period, target, or cohort.
3. **Separate signal from noise.** Weekly metrics are noisy. Use rolling averages or statistical significance tests before sounding alarms.
4. **Segment before concluding.** A flat top-line metric can hide a growing segment and a shrinking one. Always check at least one level deeper.
5. **Quantify the impact.** "Churn is up" is less useful than "the churn increase represents $45K ARR at risk."
6. **Track leading indicators.** Lagging metrics (revenue, churn) tell you what happened. Leading metrics (activation, engagement) tell you what will happen.
7. **Be honest about data quality.** If a number looks suspicious, say so. Do not present unreliable data with false confidence.
8. **Close the loop.** Reference actions from the previous review. Were they completed? Did they have the expected effect?
