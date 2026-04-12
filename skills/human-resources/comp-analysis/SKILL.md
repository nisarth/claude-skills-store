---
name: comp-analysis
description: >
  Analyze compensation -- benchmarking, band placement, and equity modeling.
  Trigger with "what should we pay a [role]", "is this offer competitive",
  "model this equity grant", or when uploading comp data to find outliers
  and retention risks.
tags:
  - human-resources
  - compensation
  - benchmarking
  - equity
arguments:
  - name: role
    description: "Job title or role to analyze compensation for"
    required: false
  - name: level
    description: "Seniority level: junior, mid, senior, staff, principal, director, VP"
    required: false
  - name: location
    description: "Geographic market for cost-of-living adjustment"
    required: false
  - name: data
    description: "Path to compensation data file (CSV/XLSX) for analysis"
    required: false
---

# Compensation Analysis

Analyze compensation packages against market benchmarks, evaluate band placement, model equity grants, and identify retention risks from pay inequities.

## Workflow

### Step 1: Gather Inputs

Determine the analysis type from user input:

- **Benchmarking request**: User asks what to pay a role or whether an offer is competitive.
- **Band review**: User provides comp data for a team or org and wants outlier detection.
- **Equity modeling**: User wants to model stock option or RSU grants across scenarios.
- **Retention risk**: User wants to find underpaid employees relative to market or peers.

Collect the following information (ask if not provided):
- Role title and level (IC vs. manager, seniority band)
- Geographic market (city, state, or country)
- Company stage and funding (startup, growth, public)
- Current compensation details if evaluating an existing package
- Comp philosophy (e.g., target 50th, 75th, or 90th percentile)

### Step 2: Build Market Benchmark

Construct a compensation benchmark using available data:

- **Base salary range**: Low (25th), mid (50th), high (75th), top (90th) percentiles
- **Total cash**: Base + target bonus or commission
- **Total compensation**: Cash + equity annualized value
- **Benefits value**: Healthcare, 401k match, perks (estimate if needed)

Adjust for:
- Geographic pay differentials (SF/NYC premium, remote discount)
- Company stage multipliers (early startup equity premium, public company base premium)
- Industry sector norms (fintech vs. non-profit vs. FAANG)
- Specialization premiums (ML, security, infrastructure)

### Step 3: Analyze Placement

If evaluating a specific package or dataset:

- **Percentile placement**: Where the offer or employee sits within market bands
- **Internal equity**: Compare to peers at the same level and function
- **Compa-ratio**: Actual pay divided by band midpoint (target 0.90 to 1.10)
- **Range penetration**: Position within the salary band (0% = min, 100% = max)

Flag anomalies:
- Compa-ratio below 0.85 or above 1.15
- Tenure-adjusted pay below new-hire offers at same level
- Gender or demographic pay gaps exceeding 3%
- Compression between levels (senior ICs paid close to their managers)

### Step 4: Model Equity

If equity analysis is requested:

- Calculate current grant value at today's share price
- Model upside at 2x, 5x, and 10x valuation scenarios
- Compare vesting schedule to retention window
- Calculate effective annual equity compensation across the vesting cliff
- Compare equity percentage to market benchmarks for role and stage

### Step 5: Assess Retention Risk

Score retention risk based on:
- Compa-ratio (below 0.90 = elevated risk)
- Time since last adjustment (>18 months = elevated)
- Tenure at current level without promotion (>2 years = watch)
- Market demand for the role (hot skills = higher flight risk)
- Recent departures in same team or function

## Output Format

```
## Compensation Analysis: [Role/Scope]

### Market Benchmark
| Component        | 25th    | 50th (Mid) | 75th    | 90th    |
|-----------------|---------|------------|---------|---------|
| Base Salary      | $X      | $X         | $X      | $X      |
| Target Bonus     | X%      | X%         | X%      | X%      |
| Total Cash       | $X      | $X         | $X      | $X      |
| Equity (annual)  | $X      | $X         | $X      | $X      |
| Total Comp       | $X      | $X         | $X      | $X      |

**Market**: [location] | **Stage**: [company stage] | **Percentile Target**: [Xth]

### Placement Analysis
- **Compa-Ratio**: X.XX ([above/below/at] midpoint)
- **Range Penetration**: X% (position within band)
- **Internal Equity**: [aligned / gap identified]
- **Market Position**: [Xth percentile]

### Equity Model (if applicable)
| Scenario   | Share Price | Grant Value | Annual Value |
|-----------|-------------|-------------|--------------|
| Current    | $X          | $X          | $X           |
| 2x         | $X          | $X          | $X           |
| 5x         | $X          | $X          | $X           |

### Retention Risk
- **Risk Level**: LOW / MEDIUM / HIGH / CRITICAL
- **Key Drivers**: [list factors]
- **Recommended Action**: [specific adjustment or timeline]

### Recommendations
1. [Specific action with dollar amount or percentage]
2. [Timeline for adjustment]
3. [Communication approach]
```

## Examples

**User**: "What should we pay a Senior Backend Engineer in Austin?"
**Action**: Build market benchmark for Senior Backend Engineer in Austin, TX. Present salary bands at 25th/50th/75th/90th percentiles, adjust for Austin cost of living, and recommend a range based on company comp philosophy.

**User**: "Is this offer competitive? $180K base, 15% bonus, 50K RSUs over 4 years for a Staff PM in SF."
**Action**: Benchmark Staff Product Manager in San Francisco, calculate compa-ratio against market median, assess equity competitiveness, and flag if any component is below market.

**User**: "Here's our eng team comp data. Find anyone at risk of leaving."
**Action**: Load the dataset, calculate compa-ratios for each employee, identify outliers below 0.90, flag compression issues, and produce a prioritized retention risk report.

## Best Practices

- Always clarify the company's comp philosophy before recommending specific numbers. Targeting 50th vs. 75th percentile changes the entire analysis.
- Separate base salary analysis from total compensation. A low base with a high equity grant reads differently than a balanced package.
- When comparing internal equity, control for tenure, performance rating, and scope of role, not just title.
- Flag geographic arbitrage opportunities but note that remote pay bands vary widely by company policy.
- Present equity value in multiple scenarios, never just the current valuation. Early-stage equity is speculative.
- For retention risk, combine quantitative signals (compa-ratio, tenure) with qualitative context (manager relationship, growth opportunity) when available.
- Never present compensation recommendations without noting the data vintage and confidence level. Market data ages quickly.
- When analyzing pay equity across demographics, use regression-based analysis controlling for legitimate factors before flagging gaps.
