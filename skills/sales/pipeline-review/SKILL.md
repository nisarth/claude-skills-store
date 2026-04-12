---
name: Pipeline Review
description: >
  Analyze pipeline health -- prioritize deals, flag risks, identify stale
  opportunities, and generate a weekly action plan.
  Trigger phrases: "pipeline review", "review my pipeline",
  "deal prioritization", "pipeline health check",
  "stale opportunities", "which deals should I focus on",
  "weekly pipeline review"
category: sales
version: 1.0.0
tags:
  - pipeline
  - deals
  - prioritization
  - risk
  - forecasting
---

# Pipeline Review

Analyze pipeline health by prioritizing deals, flagging risks, identifying stale opportunities, and generating a focused action plan.

## When to Use

- Running a weekly pipeline review with your manager or team
- Deciding which deals to focus on this week
- Identifying at-risk or stuck opportunities before they slip
- Auditing pipeline hygiene (bad close dates, missing fields, zombie deals)
- Preparing for a forecast call with leadership

## Workflow

### Step 1: Ingest Pipeline Data

Accept pipeline data from:

- CRM export (CSV, spreadsheet)
- User-provided deal list with key fields
- Connected CRM tool

**Required fields per deal:**
- Deal name / account
- Stage
- Amount
- Close date
- Days in current stage
- Last activity date
- Owner
- Next step (if available)

**Helpful additional fields:**
- Deal age (total days open)
- Probability / confidence
- Decision maker identified (Y/N)
- Competition (known competitors)
- Notes

### Step 2: Analyze Pipeline Health

Calculate overall pipeline metrics:

| Metric | Formula | Healthy Range |
|---|---|---|
| Total pipeline value | Sum of all deal amounts | 3-4x quota |
| Weighted pipeline | Sum of (amount x probability) | 1.2-1.5x quota |
| Coverage ratio | Total pipeline / remaining quota | 3x+ |
| Average deal size | Total value / deal count | Stable or growing |
| Average sales cycle | Mean days from create to close | Stable or shrinking |
| Stage distribution | % of deals by stage | Balanced, not top-heavy |
| Win rate (historical) | Closed-won / total closed | Improving trend |

### Step 3: Flag Deal-Level Risks

Evaluate each deal against risk criteria:

| Risk Factor | Signal | Action |
|---|---|---|
| Stale deal | No activity in 14+ days | Re-engage or disqualify |
| Overdue close date | Close date is in the past | Update or push |
| Stage regression | Deal moved backward | Diagnose and recover |
| Single-threaded | Only one contact engaged | Multi-thread |
| No next step | Missing defined next action | Set a next step |
| Extended cycle | Open 2x+ average cycle | Evaluate viability |
| Missing decision maker | No economic buyer identified | Find the buyer |
| Competitor threat | Competitor in late-stage eval | Differentiate or preempt |

### Step 4: Prioritize Deals

Rank deals into action tiers:

**Tier 1: Close This Week/Month**
- High probability, close date within the period
- Clear next steps, decision maker engaged
- Action: Daily attention, remove final obstacles

**Tier 2: Advance This Week**
- Mid-stage deals that need momentum
- Next step is defined but needs execution
- Action: Scheduled follow-up, send requested materials

**Tier 3: Unblock or Disqualify**
- Stalled deals with unclear path forward
- Overdue close dates, no recent activity
- Action: Send a break-up email, request a status meeting, or close out

**Tier 4: Nurture**
- Early-stage or long-term opportunities
- Not yet qualified or timeline is distant
- Action: Periodic check-in, add to nurture sequence

### Step 5: Generate the Action Plan

Produce a concrete set of actions for the next 5 business days.

## Output Format

```markdown
# Pipeline Review: [Rep Name] -- [Date]

## Pipeline Summary
| Metric | Value | Assessment |
|---|---|---|
| Total pipeline | $[X] | [healthy / light / heavy] |
| Weighted pipeline | $[X] | [on track / gap] |
| Coverage ratio | [X]x | [sufficient / need more] |
| Deal count | [N] | [appropriate / too many / too few] |
| Quota remaining | $[X] | [amount left to close] |
| Gap to quota | $[X] | [positive = ahead / negative = behind] |

## Pipeline by Stage
| Stage | Deals | Value | Avg Days in Stage |
|---|---|---|---|
| [stage 1] | [N] | $[X] | [days] |
| [stage 2] | [N] | $[X] | [days] |

## Risk Alerts
| Deal | Risk | Signal | Recommended Action |
|---|---|---|---|
| [deal name] | Stale | No activity 21 days | Send re-engagement email |
| [deal name] | Overdue | Close date 2 weeks past | Update close date or disqualify |

## Deal Priorities

### Tier 1: Close This Period
| Deal | Amount | Stage | Close Date | Next Step |
|---|---|---|---|---|
| [deal] | $[X] | [stage] | [date] | [action] |

### Tier 2: Advance This Week
| Deal | Amount | Stage | Action Needed |
|---|---|---|---|
| [deal] | $[X] | [stage] | [action] |

### Tier 3: Unblock or Disqualify
| Deal | Amount | Days Stalled | Recommendation |
|---|---|---|---|
| [deal] | $[X] | [days] | [unblock / disqualify] |

## This Week's Action Plan
### Monday
- [ ] [Action on deal X]
- [ ] [Action on deal Y]

### Tuesday
- [ ] [Action on deal Z]

[Continue for the week]

## Pipeline Hygiene Issues
- [N] deals with past close dates
- [N] deals missing next steps
- [N] deals with no activity in 30+ days
- [Recommendation for cleanup]
```

## Examples

### Example 1: Mid-Quarter Review

**Input:** User pastes a 25-deal pipeline with stages, amounts, and dates.

**Output:** 3 deals flagged as closable this month, 5 deals needing immediate re-engagement, 4 zombie deals recommended for disqualification, coverage ratio at 2.8x (needs more pipe), daily action plan for the week.

### Example 2: Manager's Team Pipeline Review

**Input:** "Review the team pipeline across 4 reps. Quota is $500K each this quarter."

**Output:** Per-rep pipeline summaries with coverage ratios, team-level risk assessment, deals requiring manager intervention, and coaching recommendations per rep.

## Best Practices

1. **Review weekly, not monthly.** Pipeline health degrades fast. Catch issues early with weekly reviews.
2. **Focus on actions, not just analysis.** Every flagged deal should have a specific next action assigned.
3. **Be honest about zombie deals.** A stale deal at $100K inflates the pipeline but won't close. Remove it to get an accurate picture.
4. **Check coverage ratio first.** If coverage is below 3x, generating new pipeline is more important than managing existing deals.
5. **Separate "commit" from "best case."** Not every deal in the pipeline is forecastable. Be rigorous about what you'd commit to.
6. **Look at stage velocity.** How long deals spend in each stage reveals where the process breaks down.
7. **Multi-thread every deal over $50K.** Single-threaded deals are the biggest risk factor in enterprise sales.
8. **Update close dates honestly.** Pushing close dates forward without new information is forecasting fiction.
