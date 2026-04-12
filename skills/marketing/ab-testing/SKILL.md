---
name: A/B Testing
description: >
  Design A/B tests with hypothesis, variants, sample size, duration,
  success metrics, and statistical significance guidance.
  Trigger phrases: "design an A/B test", "split test plan",
  "test this headline", "experiment design", "what should we A/B test",
  "testing plan for", "how long should this test run",
  "sample size for A/B test"
category: marketing
version: 1.0.0
tags:
  - ab-testing
  - experimentation
  - optimization
  - statistics
  - conversion
---

# A/B Testing

Design rigorous A/B tests with clear hypotheses, well-defined variants, sample size calculations, duration estimates, success metrics, and statistical significance guidance.

## When to Use

- Planning A/B tests for landing pages, emails, ads, or CTAs
- Need to calculate required sample size and test duration
- Designing experiments with proper controls and success criteria
- Reviewing a test plan for statistical validity
- Deciding what to test first based on potential impact

## Workflow

### Step 1: Identify the Testing Opportunity

Ask the user:

1. **What are you testing?** -- Page, email, ad, CTA, pricing, feature
2. **Current performance** -- Baseline metric (e.g., 3% conversion rate)
3. **What do you think will improve it?** -- Their hypothesis or instinct
4. **Traffic/volume** -- How many visitors, emails sent, or impressions per week?
5. **Business impact** -- How much is a 1% improvement worth?
6. **Constraints** -- Timeline, technical limitations, approval requirements

### Step 2: Formulate the Hypothesis

Structure every test with a clear hypothesis:

**Template:** "If we [change], then [metric] will [improve/decrease] by [amount] because [reason]."

**Examples:**
- "If we change the CTA from 'Sign Up' to 'Start Free Trial', then conversion rate will increase by 15% because it reduces perceived commitment."
- "If we add customer logos above the fold, then demo requests will increase by 10% because social proof builds trust."

Requirements for a good hypothesis:
- Specific and measurable
- Based on evidence or reasoning (not random guessing)
- Testable within available traffic and time
- Connected to a business outcome

### Step 3: Design the Variants

Define control and treatment:

| Element | Control (A) | Treatment (B) | What Changed |
|---|---|---|---|
| [element] | [current version] | [new version] | [specific change] |

**Rules for good variants:**
- Change only one variable per test (unless running multivariate)
- Make the change meaningful enough to detect (don't test "blue" vs. "slightly different blue")
- Ensure both variants have equal technical performance (load time, mobile rendering)
- Document exactly what differs between A and B

### Step 4: Calculate Sample Size

Determine how many observations are needed:

**Inputs required:**
- **Baseline conversion rate** -- Current metric
- **Minimum detectable effect (MDE)** -- Smallest improvement worth detecting
- **Statistical significance level** -- Usually 95% (alpha = 0.05)
- **Statistical power** -- Usually 80% (beta = 0.20)

**Quick reference table:**

| Baseline Rate | MDE (Relative) | Sample Size Per Variant |
|---|---|---|
| 1% | 20% (to 1.2%) | ~65,000 |
| 2% | 15% (to 2.3%) | ~29,000 |
| 5% | 10% (to 5.5%) | ~14,500 |
| 10% | 10% (to 11%) | ~6,500 |
| 20% | 5% (to 21%) | ~12,500 |

### Step 5: Estimate Test Duration

Calculate how long the test needs to run:

**Formula:** Duration = (Sample size per variant x 2) / Daily traffic

**Constraints:**
- Minimum: 1 full business cycle (usually 7 days) to capture day-of-week effects
- Maximum: 4-6 weeks (longer tests risk external factors confounding results)
- Avoid running through major holidays, product launches, or seasonal shifts

### Step 6: Define Success Criteria

Set decision rules before the test starts:

1. **Primary metric** -- The one metric that determines the winner
2. **Secondary metrics** -- Metrics to monitor for unintended effects
3. **Guardrail metrics** -- Metrics that must not degrade (e.g., revenue per visitor)
4. **Decision threshold** -- p < 0.05 for significance; what if results are inconclusive?
5. **Minimum runtime** -- Commit to running the full duration regardless of early results

### Step 7: Document the Test Plan

Compile everything into a test plan document.

## Output Format

```markdown
# A/B Test Plan: [Test Name]

## Hypothesis
If we [change], then [metric] will [direction] by [amount] because [reason].

## Test Overview
- **Page/element:** [what is being tested]
- **Primary metric:** [metric name and current baseline]
- **Secondary metrics:** [list]
- **Guardrail metrics:** [list]
- **Traffic allocation:** [50/50 unless specified otherwise]

## Variants
### Control (A): [Name]
[Description of current experience]

### Treatment (B): [Name]
[Description of changed experience]

### Isolated Variable
[Exact description of what differs between A and B]

## Sample Size & Duration
- **Baseline rate:** [X%]
- **Minimum detectable effect:** [X% relative]
- **Required sample per variant:** [N]
- **Total sample needed:** [2N]
- **Daily traffic/volume:** [X]
- **Estimated duration:** [X days/weeks]
- **Planned start date:** [date]
- **Planned end date:** [date]
- **Minimum runtime:** [X days]

## Decision Framework
| Outcome | Action |
|---|---|
| B wins at p < 0.05 | Implement B as new default |
| A wins at p < 0.05 | Keep A, document learning |
| No significant result | Extend test or declare inconclusive |
| Guardrail metric degrades | Stop test, revert to A |

## Pre-Launch Checklist
- [ ] QA both variants on desktop and mobile
- [ ] Verify tracking fires correctly for both variants
- [ ] Confirm traffic split is working
- [ ] Align stakeholders on decision criteria
- [ ] Set calendar reminder for minimum runtime

## Post-Test Analysis Plan
- Statistical significance check
- Segment analysis (device, source, new vs. returning)
- Revenue impact projection
- Document learnings for the test repository
```

## Examples

### Example 1: Landing Page CTA Test

**Input:** "We want to test our CTA button. Currently says 'Get Started' with 4.2% click rate. We get 3,000 visitors/day."

**Output:** Test plan with hypothesis, "Get Started" vs. "Try Free for 14 Days" variants, sample size of 14,600 per variant, estimated 10-day runtime, primary metric = CTA click rate, guardrail = sign-up completion rate.

### Example 2: Email Subject Line Test

**Input:** "Test subject lines for our weekly newsletter. 50K list, 22% open rate."

**Output:** 3-variant test (current, benefit-driven, curiosity-driven), 15K per variant, single-send test with 1-hour open window before selecting winner for remaining list.

## Best Practices

1. **One variable at a time.** Testing headline AND CTA simultaneously means you can't attribute the result. Isolate variables.
2. **Never peek early.** Checking results before reaching sample size inflates false positive rates. Commit to the timeline.
3. **Set the MDE based on business impact.** Don't try to detect a 1% lift if it doesn't matter financially. Focus on changes that move the needle.
4. **Run for full weeks.** Day-of-week effects are real. A test that runs Monday through Thursday misses weekend behavior.
5. **Document everything.** Build a test repository. The biggest value of testing is accumulated learning, not individual wins.
6. **Test big ideas first.** A new headline is a bigger lever than button color. Prioritize tests by expected impact.
7. **Watch guardrail metrics.** A higher click rate means nothing if conversion rate drops. Always monitor downstream metrics.
8. **Accept inconclusive results.** Not every test produces a winner. An inconclusive result is still a valid data point -- it means the change doesn't matter much.
