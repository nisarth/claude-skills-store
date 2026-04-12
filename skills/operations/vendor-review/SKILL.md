---
name: vendor-review
description: >
  Evaluate a vendor with cost analysis, risk assessment, TCO breakdown, negotiation
  points, and recommendation. Use when reviewing a new vendor proposal, deciding
  to renew or replace, comparing vendors side-by-side, or building a negotiation
  strategy. Trigger with "vendor review", "evaluate this vendor", "vendor comparison",
  "should we renew with", or "TCO analysis".
tags:
  - operations
  - vendor
  - procurement
  - evaluation
arguments:
  - name: vendor
    description: "Vendor name(s) to evaluate"
    required: true
  - name: category
    description: "Category: saas, infrastructure, consulting, staffing, hardware"
    required: false
---

# Vendor Evaluation

Evaluate vendors through structured analysis: cost, capability, risk, TCO, and negotiation strategy.

## Workflow

### Step 1: Define Criteria

Functional fit, cost/TCO, risk (financial, security, compliance), support (SLA, responsiveness), scalability, integration, and track record. Weight by organizational priorities.

### Step 2: Analyze TCO

Direct costs (licenses, implementation), indirect costs (internal labor, integration), hidden costs (overage charges, egress fees, premium support, training), switching costs (migration, termination fees), and opportunity cost. Calculate over 1, 3, and 5-year horizons.

### Step 3: Assess Risk

Financial (health, funding), security (SOC 2, ISO, breach history), concentration (single-function dependency), lock-in (portability, API openness), compliance (GDPR, HIPAA), and continuity (DR, redundancy).

### Step 4: Negotiation Strategy

Market alternatives, switching feasibility, volume leverage, contract terms (multi-year for pricing, cap on increases), negotiable items (SLA, support tier, training), and walk-away point.

### Step 5: Recommend

APPROVE, APPROVE WITH CONDITIONS, REJECT, or COMPARE FURTHER -- with justification.

## Output Format

```
## Vendor Evaluation
**Vendor**: [Name(s)] | **Category**: [Type] | **Date**: [YYYY-MM-DD]
**Recommendation**: [APPROVE / APPROVE WITH CONDITIONS / REJECT]

### Scoring
| Criterion | Weight | Vendor A | Vendor B | Notes |
|-----------|--------|----------|----------|-------|
| Functional fit | 30% | 4/5 | 3/5 | A has feature X |
| Cost/TCO | 25% | 3/5 | 4/5 | B is 20% lower |
| **Weighted Total** | | **3.65** | **3.55** | |

### TCO (3-Year)
| Component | Year 1 | Year 2 | Year 3 | Total |
|-----------|--------|--------|--------|-------|
| License | $[X] | $[X] | $[X] | $[X] |
| Implementation | $[X] | -- | -- | $[X] |
| **Total** | **$[X]** | **$[X]** | **$[X]** | **$[X]** |

### Risk Assessment
| Category | Rating | Details |
|----------|--------|---------|
| Security | MEDIUM | SOC 2 pending |

### Negotiation Strategy
- Target price: [$X] (proposal: [$Y])
- Key asks: [List]
- Walk-away: [Conditions]
```

## Examples

**User**: "Should we renew with our current CRM or switch to Competitor?"
**Action**: Score both on fit, cost, risk, support, scalability. Build TCO comparison. Assess switching costs and migration risk. Recommend with negotiation points.

**User**: "What's the TCO for CloudCo versus on-premise?"
**Action**: Build side-by-side TCO including infrastructure, licensing, labor, support, scaling. Account for CapEx vs OpEx and present break-even analysis.

## Best Practices

- Always calculate TCO, not just sticker price.
- Include internal labor costs -- implementation, integration, training, and management.
- Assess risk independently from cost.
- Start renewal evaluations 120-180 days before expiration for negotiation leverage.
- Document assumptions in the TCO model (growth rates, usage volumes, discounts).
- Weight criteria before scoring to avoid one dimension dominating.
