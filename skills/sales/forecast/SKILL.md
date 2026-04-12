---
name: Sales Forecast
description: >
  Generate sales forecasts with weighted pipeline, best/likely/worst
  scenarios, commit vs. upside breakdown, and gap-to-quota analysis.
  Trigger phrases: "sales forecast", "forecast call prep",
  "gap to quota", "weighted pipeline", "commit vs upside",
  "quarterly forecast", "revenue forecast"
category: sales
version: 1.0.0
tags:
  - forecast
  - pipeline
  - quota
  - revenue
  - scenarios
---

# Sales Forecast

Generate a weighted sales forecast with best/likely/worst scenarios, commit vs. upside breakdown, and gap-to-quota analysis.

## When to Use

- Preparing for a weekly or quarterly forecast call
- Assessing gap-to-quota and determining what's needed to close
- Building a commit number from pipeline data
- Presenting forecast scenarios to leadership
- Deciding which deals to push hard on this quarter

## Workflow

### Step 1: Gather Forecast Inputs

Collect from the user:

1. **Quota** -- Individual or team quota for the forecast period
2. **Closed-won to date** -- Revenue already booked this period
3. **Pipeline data** -- Deals with stage, amount, close date, probability
4. **Historical win rates** -- Actual win rates by stage (not CRM defaults)
5. **Forecast period** -- Month, quarter, or year
6. **Days remaining** -- Business days left in the period
7. **Average sales cycle** -- Typical days from create to close-won

### Step 2: Categorize Deals

Sort every pipeline deal into a forecast category:

| Category | Definition | Criteria |
|---|---|---|
| **Closed** | Already booked | Stage = Closed-Won |
| **Commit** | Will close this period (90%+) | Verbal/written agreement, contract in review |
| **Best Case** | Should close if things go well (50-89%) | Champion engaged, late-stage, timeline aligned |
| **Upside** | Could close but not counted on (20-49%) | Early-stage or uncertain timing |
| **Pipeline** | Active but unlikely this period (<20%) | New or mid-stage, close date may slip |
| **Omit** | Removed from forecast | Stale, disqualified, or wrong timing |

### Step 3: Calculate Weighted Forecast

Apply probability weights to each category:

```
Weighted Forecast = Closed
                  + (Commit x 0.90)
                  + (Best Case x 0.60)
                  + (Upside x 0.30)
```

### Step 4: Build Scenarios

Create three forecast scenarios:

| Scenario | Includes | Probability Applied |
|---|---|---|
| **Worst case** | Closed + Commit only | Commit at 80% |
| **Likely case** | Closed + Commit + 50% of Best Case | Commit at 90%, Best Case at 50% |
| **Best case** | Closed + Commit + Best Case + 30% of Upside | Full rates |

### Step 5: Gap Analysis

Calculate the gap between forecast and quota:

```
Remaining quota = Quota - Closed-Won
Gap (Likely) = Remaining quota - Likely forecast
Gap (Worst) = Remaining quota - Worst case forecast
```

Identify what's needed to close the gap:
- Which specific deals would close the gap?
- How many new deals at average size are needed?
- What win-rate improvement would bridge it?

### Step 6: Generate Risk and Confidence Assessment

Assess forecast confidence:

- **Pipeline coverage ratio** -- Is there enough pipe to hit the number?
- **Deal concentration** -- Is the forecast dependent on 1-2 large deals?
- **Historical accuracy** -- How accurate have past forecasts been?
- **Stage velocity** -- Are deals moving through stages on time?
- **External risks** -- Market, competitive, or timing risks

## Output Format

```markdown
# Sales Forecast: [Period]
**Prepared:** [date]
**Rep/Team:** [name]

## Forecast Summary
| Category | Deals | Amount |
|---|---|---|
| Closed-Won | [N] | $[X] |
| Commit | [N] | $[X] |
| Best Case | [N] | $[X] |
| Upside | [N] | $[X] |
| **Total Pipeline** | **[N]** | **$[X]** |

## Scenarios
| Scenario | Forecast | vs. Quota | Assessment |
|---|---|---|---|
| Worst case | $[X] | [+/-$X] | [over/under by %] |
| Likely case | $[X] | [+/-$X] | [over/under by %] |
| Best case | $[X] | [+/-$X] | [over/under by %] |

## Gap Analysis
- **Quota:** $[X]
- **Closed to date:** $[X] ([X]% of quota)
- **Remaining:** $[X]
- **Likely forecast (remaining):** $[X]
- **Gap:** $[X]
- **Coverage ratio:** [X]x

### To Close the Gap
- Close [deal A] ($X) + [deal B] ($X) = gap covered
- OR generate [N] new deals at $[avg size] with [X]% win rate
- OR increase win rate from [X]% to [X]% on Best Case deals

## Commit Deals (90%+ confidence)
| Deal | Amount | Close Date | Evidence | Risk |
|---|---|---|---|---|
| [deal] | $[X] | [date] | [why committed] | [any risk] |

## Best Case Deals (50-89%)
| Deal | Amount | Close Date | What's Needed | Risk |
|---|---|---|---|---|
| [deal] | $[X] | [date] | [next step to commit] | [risk factor] |

## Upside Deals (20-49%)
| Deal | Amount | Close Date | What Could Pull It In |
|---|---|---|---|
| [deal] | $[X] | [date] | [catalyst] |

## Risk Assessment
- **Pipeline concentration:** [top 3 deals represent X% of forecast]
- **Stage velocity:** [deals moving at/above/below average pace]
- **New pipe needed:** [Y/N, how much]
- **Confidence level:** [High / Medium / Low] -- [rationale]

## Recommendations
1. [Action to protect the commit number]
2. [Action to convert best-case deals]
3. [Action to generate new pipeline if needed]
```

## Examples

### Example 1: Individual Rep Quarterly Forecast

**Input:** "$200K quota, $85K closed, 15 deals in pipeline totaling $340K."

**Output:** Weighted forecast of $178K (likely case), gap of $22K, 3 deals that could close the gap, recommendation to push 2 best-case deals and generate 3 more qualified opps.

### Example 2: Team Forecast Roll-Up

**Input:** "4 reps, $2M team quota. Give me the team forecast with per-rep breakdown."

**Output:** Team-level scenarios, per-rep commit vs. best case, identification of 1 rep who is significantly under coverage, recommendation for pipeline generation blitz.

## Best Practices

1. **Be conservative with commits.** Only commit deals where you would bet your paycheck. Everything else is best case or upside.
2. **Use historical win rates, not gut feel.** If your stage-3 win rate is 35%, don't forecast a stage-3 deal at 70%.
3. **Update the forecast weekly.** Stale forecasts erode leadership trust. Review and adjust every week.
4. **Watch for single-deal dependency.** If one deal represents >30% of your commit, you're exposed. Always have a backup plan.
5. **Separate timing from probability.** A deal might be highly probable but close next quarter, not this one. Don't force timing.
6. **Include new pipeline potential.** For long forecast periods, account for deals that don't exist yet but will enter the pipeline.
7. **Flag what changed.** In every forecast update, note what moved since the last review -- new commits, deals that slipped, new risks.
8. **Track forecast accuracy over time.** Measure your commit accuracy quarterly. The goal is to be within 10% consistently.
