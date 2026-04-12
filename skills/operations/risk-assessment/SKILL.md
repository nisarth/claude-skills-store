---
name: risk-assessment
description: >
  Identify, assess, and plan mitigations for operational risks using a risk
  register with likelihood and impact scoring. Use when evaluating risks for
  a project, vendor, process, or decision. Trigger with "risk assessment",
  "what are the risks", "risk register", "what could go wrong", or "evaluate risks".
tags:
  - operations
  - risk
  - assessment
  - mitigation
arguments:
  - name: subject
    description: "The project, process, vendor, or decision to assess"
    required: true
  - name: category
    description: "Category: operational, financial, technical, strategic, compliance, reputational"
    required: false
---

# Operational Risk Assessment

Identify, score, and mitigate operational risks. Maintain a risk register with likelihood/impact scoring.

## Workflow

### Step 1: Identify Risks

Enumerate across categories: operational (process failures, supplier disruptions), financial (budget, revenue), technical (system failures, scalability), people (key person, attrition, skill gaps), compliance (regulatory, audit), reputational (customer/media impact), external (market, competitor, economic). Use brainstorming, historical incidents, assumption analysis, and industry benchmarks.

### Step 2: Score

- **Likelihood**: 1 (Rare <10%) to 5 (Almost certain >75%)
- **Impact**: 1 (Negligible) to 5 (Catastrophic)
- **Risk score** = Likelihood x Impact (1-25)

### Step 3: Classify

- **Critical (16-25)**: Immediate executive attention.
- **High (10-15)**: Mitigation plan with assigned owner.
- **Medium (5-9)**: Monitor and mitigate where cost-effective.
- **Low (1-4)**: Accept and review periodically.

### Step 4: Plan Mitigations

For each Medium+: avoid (eliminate), mitigate (reduce likelihood/impact), transfer (insurance, contract), or accept (monitor). Document action, owner, deadline, expected reduction, and residual risk.

### Step 5: Build Risk Register

## Output Format

```
## Risk Assessment
**Subject**: [Project/process/vendor] | **Date**: [YYYY-MM-DD]
**Overall Posture**: [LOW / MEDIUM / HIGH / CRITICAL]

### Risk Heat Map
|              | Impact 1 | Impact 2 | Impact 3 | Impact 4 | Impact 5 |
|Likelihood 5  |          |          |          | R-003    |          |
|Likelihood 3  |          |          | R-002    |          |          |
|Likelihood 1  | R-006    |          |          |          |          |

### Risk Register
| ID | Risk | Category | L | I | Score | Rating | Response | Owner |
|----|------|----------|---|---|-------|--------|----------|-------|
| R-001 | [Risk] | Operational | 4 | 4 | 16 | CRITICAL | Mitigate | [Name] |

### Mitigation Plans
**R-001**: [Risk name] -- CRITICAL
- Mitigation: [Action] | Owner: [Name] | Deadline: [Date]
- Residual risk: L=[X] I=[X] Score=[X]

### Monitoring
| Risk ID | Indicator | Trigger Level | Review Frequency |
|---------|-----------|---------------|------------------|
```

## Examples

**User**: "What are the risks of migrating to the new CRM?"
**Action**: Identify risks across technical, operational, financial, and schedule categories. Score each, build mitigation plan.

**User**: "Assess our single-vendor dependency on CloudCo"
**Action**: Evaluate outage impact, price exposure, data portability, financial stability, and lock-in. Recommend diversification or contract protections.

## Best Practices

- Include diverse stakeholders in risk identification to cover blind spots.
- Score based on impact if the risk occurs, not expectation of occurrence.
- Review monthly for active projects, quarterly for ongoing operations.
- Do not score all risks as medium -- if every risk is the same score, the assessment is not useful.
- Assign owners who have authority and resources to act.
- When presenting to leadership, focus on critical and high risks with specific recommendations.
