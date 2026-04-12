---
name: people-report
description: >
  Generate headcount, attrition, diversity, or org health reports.
  Use when pulling a headcount snapshot for leadership, analyzing
  turnover trends by team, preparing diversity representation metrics,
  or assessing span of control and flight risk across the org.
tags:
  - human-resources
  - analytics
  - reporting
  - diversity
arguments:
  - name: report_type
    description: "Type of report: headcount, attrition, diversity, org-health, flight-risk, or comprehensive"
    required: true
  - name: scope
    description: "Scope: company, division, department, or specific team"
    required: false
  - name: period
    description: "Reporting period: current, quarterly, YTD, trailing-12-months"
    required: false
  - name: data
    description: "Path to HR data file (CSV/XLSX) for analysis"
    required: false
---

# People Report Generator

Generate leadership-ready people analytics reports covering headcount, attrition, diversity metrics, organizational health, and flight risk assessment.

## Workflow

### Step 1: Determine Report Scope

Identify the report type and gather required data:

- **Headcount report**: Current FTEs, contractors, open reqs, by department and level
- **Attrition report**: Voluntary/involuntary turnover, tenure at exit, regrettable vs. non-regrettable
- **Diversity report**: Representation by gender, ethnicity, level, and department
- **Org health report**: Span of control, engagement scores, promotion velocity, internal mobility
- **Flight risk report**: Compensation outliers, tenure milestones, manager quality signals
- **Comprehensive**: All of the above combined

Ask for any missing inputs:
- Reporting period and comparison period
- Data source (HRIS export, manual data, or user-provided file)
- Audience (board, exec team, HR leadership, managers)
- Specific dimensions to slice by (department, location, level, tenure)

### Step 2: Analyze the Data

For each report type, calculate key metrics:

**Headcount:**
- Total headcount by department, level, and location
- Contractor-to-FTE ratio
- Open requisition count and time-to-fill
- Net headcount change (hires minus departures)
- Headcount vs. plan variance

**Attrition:**
- Overall turnover rate (annualized)
- Voluntary vs. involuntary split
- Regrettable attrition rate (high performers leaving)
- Turnover by tenure band (0-1yr, 1-2yr, 2-5yr, 5yr+)
- Top exit reasons from exit survey data
- Department and manager-level turnover hotspots

**Diversity:**
- Representation percentages by gender and ethnicity at each level
- Hiring pipeline diversity vs. population diversity
- Promotion rate parity across demographic groups
- Pay equity indicators (same role, same level, different demographics)
- Year-over-year trend in representation

**Org Health:**
- Average span of control by management level
- Promotion velocity (median time between promotions)
- Internal mobility rate (transfers between teams)
- Manager effectiveness scores (if survey data available)
- Employee engagement trends

### Step 3: Generate Insights

For each metric, provide:
- Current value with trend direction (improving, stable, declining)
- Comparison to benchmark (industry, company target, prior period)
- Root cause analysis for significant deviations
- Specific recommendations tied to the data

### Step 4: Format the Report

Structure the report for the target audience:
- Executive summary with 3-5 key takeaways (always first)
- Data tables with period-over-period comparison
- Trend indicators (arrows or directional language)
- Action items with owners and timelines
- Appendix with methodology and data definitions

## Output Format

```
## People Report: [Type] — [Period]

**Scope**: [Company / Division / Team]
**Period**: [dates]
**Prepared for**: [audience]

### Executive Summary
1. [Key finding 1 with impact]
2. [Key finding 2 with impact]
3. [Key finding 3 with impact]
**Top action**: [single most important recommendation]

### Headcount Overview
| Metric              | Current | Prior Period | Change  | Target |
|--------------------|---------|-------------|---------|--------|
| Total FTEs          | XXX     | XXX         | +/- XX  | XXX    |
| Contractors         | XX      | XX          | +/- X   | XX     |
| Open Requisitions   | XX      | XX          | +/- X   | --     |
| Turnover Rate (ann.)| XX%     | XX%         | +/- X%  | <XX%   |

### [Section-specific tables and analysis]

### Trends
[Key metrics plotted over 4-6 periods with narrative]

### Recommendations
| Priority | Recommendation              | Owner   | Timeline |
|----------|----------------------------|---------|----------|
| 1        | [action]                    | [who]   | [when]   |
| 2        | [action]                    | [who]   | [when]   |
| 3        | [action]                    | [who]   | [when]   |

### Appendix
- Data sources and methodology
- Metric definitions
- Known data quality issues
```

## Examples

**User**: "Pull a headcount report for the engineering org, Q4 vs Q3."
**Action**: Generate headcount breakdown by team, level, and location with Q3-to-Q4 comparison, highlight net change drivers, and flag teams over or under plan.

**User**: "We need diversity metrics for the board deck."
**Action**: Generate board-ready diversity report with representation by level, hiring pipeline metrics, and year-over-year trends. Use clean formatting suitable for a presentation.

**User**: "Which teams have the worst attrition?"
**Action**: Calculate annualized turnover by team, flag teams above 20%, identify whether turnover is regrettable, and surface common exit reasons.

## Best Practices

- Always lead with the executive summary. Leadership reads the top 5 lines; detail is for follow-up.
- Show trends over at least 4 periods. A single data point is a number; a trend is a story.
- Separate voluntary from involuntary attrition. Blending them hides the real retention problem.
- For diversity metrics, show representation at each level independently. Company-wide numbers can mask underrepresentation in leadership.
- Include confidence notes when sample sizes are small. "3 of 8 departures" is 37.5% turnover but statistically meaningless.
- Benchmark against industry when possible, but note that benchmarks vary by sector, geography, and company stage.
- Pair every metric with an action. A report that only describes problems without recommendations is incomplete.
- Protect individual privacy. Never include data that could identify a specific person, especially in diversity or attrition reports with small cohorts. Apply a minimum cohort size of 5.
- Deliver the report on a consistent cadence. Ad-hoc reporting suggests reactive management.
- Note data quality issues transparently. "Ethnicity data is self-reported and 15% incomplete" is better than silent gaps.
