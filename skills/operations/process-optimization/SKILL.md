---
name: process-optimization
description: >
  Analyze and improve business processes by identifying bottlenecks, eliminating
  waste, and measuring improvements. Use when a process is slow, has too many
  steps, or produces inconsistent results. Trigger with "optimize this process",
  "process improvement", "streamline", "bottleneck analysis", "too many steps",
  or "waste elimination".
tags:
  - operations
  - process
  - optimization
  - lean
arguments:
  - name: process
    description: "The process to optimize"
    required: true
  - name: goal
    description: "Goal: speed, cost, quality, consistency, scalability"
    required: false
---

# Process Optimization

Analyze processes to identify bottlenecks and waste. Apply structured improvement methods and measure results.

## Workflow

### Step 1: Map Current State

Document every step, decision point, handoff, and wait state. Measure: cycle time (total elapsed), processing time (active work), efficiency (processing/cycle, typically 5-30%), volume, error rate, and cost per execution.

### Step 2: Identify Waste (DOWNTIME Framework)

- **Defects**: Rework or corrections.
- **Overproduction**: More than the customer needs.
- **Waiting**: Idle time between steps (approvals, queues).
- **Non-utilized talent**: Work below skill level.
- **Transportation**: Unnecessary data/information movement.
- **Inventory**: WIP piling up between steps.
- **Motion**: Unnecessary steps within a task.
- **Extra processing**: Steps adding no customer value.

Identify bottlenecks: steps where WIP accumulates, longest cycle time, highest error rate, single-person dependencies.

### Step 3: Analyze Root Causes

Process design (obsolete steps), technology gaps (manual work automatable), organizational (team handoff latency), policy (over-engineered approvals), information gaps, or skill gaps.

### Step 4: Design Improvements

Eliminate (remove no-value steps), automate (replace manual), parallelize (run concurrent), simplify (reduce decision complexity), standardize (templates/checklists), consolidate (merge handoffs). Estimate effort, impact, and risk for each.

### Step 5: Measure

Baseline metrics, target metrics, measurement method, and review cadence (30-60 days post-implementation).

## Output Format

```
## Process Optimization Report
**Process**: [Name] | **Goal**: [Speed / Cost / Quality]
**Current cycle time**: [X] | **Target**: [Y]

### Current vs Target
| Metric | Current | Target | Gap |
|--------|---------|--------|-----|
| Cycle time | [X] | [Y] | [Z] |
| Error rate | [X]% | [Y]% | |

### Waste Analysis
| Waste Type | Location | Impact | Root Cause |
|-----------|----------|--------|------------|
| Waiting | Step 3-4 handoff | HIGH | Manual approval queue |

### Recommendations
| # | Change | Impact | Effort | Priority |
|---|--------|--------|--------|----------|
| 1 | Automate approval <$5K | -2 days | MEDIUM | HIGH |

### Implementation
1. [Change] -- Owner: [Name] -- Timeline: [Start-End]
```

## Examples

**User**: "Our vendor onboarding takes 6 weeks -- speed it up"
**Action**: Map end-to-end, identify wait states (legal queue, IT provisioning, background check), quantify delays, recommend parallel execution and automation.

**User**: "We keep making errors in our invoicing process"
**Action**: Analyze error types and locations, identify root causes (manual entry, ambiguous pricing), recommend validation automation and lookup tables.

## Best Practices

- Measure before you optimize. Without baselines, you cannot demonstrate improvement.
- Focus on the bottleneck first -- optimizing non-bottleneck steps does not improve throughput.
- Do not automate a bad process. Fix the design first, then automate.
- Start with highest-impact, lowest-effort improvements to build momentum.
- Account for exception handling when redesigning.
- Review 30-60 days after implementation to verify improvements.
