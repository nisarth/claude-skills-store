---
name: legal-risk-assessment
description: >
  Assess and classify legal risks using a severity-by-likelihood framework with
  escalation criteria. Use when evaluating contract risk, assessing deal exposure,
  or determining whether a matter needs senior counsel. Trigger with "legal risk
  assessment", "assess this risk", "what's the legal exposure", "risk matrix",
  or "classify this legal risk".
tags:
  - legal
  - risk
  - assessment
arguments:
  - name: matter
    description: "The matter, contract, deal, or issue to assess"
    required: true
  - name: category
    description: "Category: contract, litigation, regulatory, ip, employment, data-privacy"
    required: false
---

# Legal Risk Assessment

Assess legal risks using a severity-by-likelihood matrix. Classify risks, determine escalation paths, and produce mitigation recommendations.

## Workflow

### Step 1: Define Scope

Identify the matter, risk category, stakeholders, jurisdiction, and time horizon (immediate, near-term, long-term).

### Step 2: Identify Specific Risks

Enumerate risks: contract (unfavorable terms, unlimited liability), litigation (breach, infringement), regulatory (non-compliance, enforcement), IP (infringement, open source), employment (wrongful termination, wage), data privacy (breach, consent failures).

### Step 3: Score Each Risk

- **Likelihood**: 1 (Rare <10%) to 5 (Almost certain >75%)
- **Severity**: 1 (Minimal <$50K) to 5 (Critical >$10M)
- **Risk score** = Likelihood x Severity (1-25)

### Step 4: Classify and Escalate

- **LOW (1-4)**: Monitor with standard processes.
- **MEDIUM (5-9)**: Assign owner and mitigation plan.
- **HIGH (10-15)**: Escalate to senior counsel with regular reporting.
- **CRITICAL (16-25)**: Escalate to GC and executive team immediately.

### Step 5: Develop Mitigations

For each MEDIUM+ risk, define actions, owners, deadlines, expected risk reduction, and residual risk.

## Output Format

```
## Legal Risk Assessment
**Matter**: [Description] | **Date**: [YYYY-MM-DD]
**Overall Rating**: [LOW / MEDIUM / HIGH / CRITICAL]

### Risk Matrix
| # | Risk | Likelihood | Severity | Score | Rating |
|---|------|-----------|----------|-------|--------|
| 1 | [Risk] | 4 | 3 | 12 | HIGH |

### Detailed Analysis
**Risk 1: [Name]** -- Rating: HIGH
- Financial exposure: [$X - $Y range]
- Trigger events: [What causes materialization]

### Mitigation Plan
| # | Action | Owner | Deadline | Status |
|---|--------|-------|----------|--------|
| 1 | [Action] | [Name] | [Date] | OPEN |
```

## Examples

**User**: "Assess the risk of this contract with unlimited liability"
**Action**: Score unlimited liability exposure, indemnification breadth, data processing terms, and IP ambiguity. Flag unlimited liability as HIGH, recommend capping at 12 months of fees.

**User**: "What's our exposure if we proceed without the DPIA?"
**Action**: Assess GDPR enforcement risk (fine up to 4% of global revenue), reputational risk, and individual claims. Classify as HIGH and recommend completing the DPIA first.

## Best Practices

- Score risks independently -- do not let one high-severity risk bias others.
- Use ranges for financial exposure rather than single-point estimates.
- Distinguish inherent risk (before controls) from residual risk (after controls).
- For contracts, assess the worst-case reading of ambiguous terms.
- Include trigger events that would cause each risk to materialize.
- The overall rating should reflect the highest individual risk, not the average.
