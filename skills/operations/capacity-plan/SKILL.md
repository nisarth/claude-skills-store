---
name: capacity-plan
description: >
  Plan resource capacity -- workload analysis, utilization forecasting, and
  hiring decisions. Use when heading into quarterly planning, the team feels
  overallocated, deciding whether to hire or deprioritize, or stress-testing
  upcoming projects against available capacity. Trigger with "capacity plan",
  "resource planning", "workload analysis", "utilization forecast", or
  "can we take on this project".
tags:
  - operations
  - capacity
  - resource-planning
  - utilization
arguments:
  - name: team
    description: "Team or department to plan capacity for"
    required: false
  - name: period
    description: "Planning period: next-quarter, next-half, next-year"
    required: false
  - name: scenario
    description: "Scenario: current-state, with-hiring, with-attrition, stress-test"
    required: false
---

# Capacity Planning

Analyze current workload, forecast utilization, and model scenarios to support hiring, prioritization, and project intake decisions.

## Workflow

### Step 1: Inventory Current Resources

Catalog: headcount by role/level/FTE, available hours (minus PTO, holidays, training), productive capacity (available hours x 60-75% for overhead), specialized skills, and constraints (part-time, shared, contractor end dates).

### Step 2: Map Workload

Quantify demand: active projects (remaining effort by role), committed work (planned with start dates), recurring operations (support, maintenance, on-call), unplanned buffer (historically 15-25%), and pipeline work (weighted by probability).

### Step 3: Calculate Utilization

- Current utilization = Allocated hours / Productive capacity x 100.
- Target: 75-85%. Above 85% risks burnout; below 70% suggests underutilization.
- Break down by role to find imbalances. Compare to prior periods for trends.

### Step 4: Model Scenarios

- **Baseline**: Current headcount + committed work.
- **With pipeline**: Add weighted pipeline projects.
- **With hiring**: Add planned hires (account for 1-3 month ramp-up).
- **With attrition**: Remove expected departures using historical attrition rates.
- **Stress test**: Two major projects landing simultaneously or key person leaving.

### Step 5: Recommend

Hire (demand exceeds capacity by >1 FTE), deprioritize (which projects to defer), redistribute (rebalance across team), outsource (suitable for contractors), or accept risk (short-term overutilization).

## Output Format

```
## Capacity Plan
**Team**: [Name] | **Period**: [Q/Half/Year] | **Status**: [ON TRACK / AT RISK / OVER CAPACITY]

### Resource Summary
| Role | Headcount | FTE | Productive Hrs/Qtr | Allocated | Utilization |
|------|-----------|-----|---------------------|-----------|-------------|
| Sr Engineer | 3 | 3.0 | 1,440 | 1,296 | 90% |

### Scenario Analysis
| Scenario | Utilization | Gap/Surplus | Feasible |
|----------|-------------|-------------|----------|
| Baseline | 82% | +180 hrs | YES |
| + Pipeline | 91% | -120 hrs | AT RISK |
| + 1 Hire (Aug) | 78% | +340 hrs | YES |

### Recommendations
1. [Action] -- Impact: [X hrs] -- Timeline: [Date]
```

## Examples

**User**: "Can we take on Project Atlas next quarter?"
**Action**: Calculate committed capacity for Q2, add Atlas estimated effort, check utilization by role. If senior engineers hit 95%, recommend hiring, deferring a lower-priority project, or extending the timeline.

**User**: "We need a capacity plan for Q3 -- the team feels stretched"
**Action**: Inventory resources, map all work, calculate utilization by role. Identify roles above 85% and recommend specific actions.

## Best Practices

- Use productive capacity as the denominator, not raw hours.
- Account for ramp-up time when modeling new hires (3-4 months to full productivity).
- Build in an unplanned work buffer based on historical data.
- Break capacity by role and skill, not just headcount. Five junior hours do not replace one senior hour.
- Update the plan monthly -- conditions change faster than quarterly plans assume.
- When recommending deprioritization, present trade-offs clearly.
