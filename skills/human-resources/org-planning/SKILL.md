---
name: org-planning
description: >
  Headcount planning, org design, and team structure optimization.
  Trigger with "org planning", "headcount plan", "team structure",
  "reorg", "who should we hire next", or when the user is thinking
  about team size, reporting structure, or organizational design.
tags:
  - human-resources
  - org-design
  - headcount
  - planning
arguments:
  - name: scope
    description: "Scope of planning: team, department, division, or company-wide"
    required: false
  - name: scenario
    description: "Planning scenario: growth, restructure, reduction, merger"
    required: false
  - name: data
    description: "Path to org data file (CSV/XLSX) with current headcount"
    required: false
---

# Org Planning

Perform headcount planning, organizational design, team structure optimization, and span-of-control analysis. Support growth planning, restructuring, and resource allocation decisions.

## Workflow

### Step 1: Assess Current State

Gather information about the existing organization:

- **Headcount snapshot**: Total FTEs, contractors, open requisitions by team
- **Org structure**: Reporting lines, levels, and layers from IC to executive
- **Span of control**: Number of direct reports per manager
- **Cost structure**: Fully loaded cost per team (salary + benefits + overhead)
- **Attrition data**: Trailing 12-month voluntary and involuntary turnover by team

If the user provides an org data file, analyze it for:
- Manager-to-IC ratios by department
- Level distribution (are there too many seniors and not enough mid-levels?)
- Single points of failure (teams with only one person in a critical function)
- Reporting depth (number of layers from IC to CEO)

### Step 2: Identify Structural Issues

Analyze the current org for common problems:

- **Span too narrow** (<3 direct reports): Manager overhead without sufficient leverage
- **Span too wide** (>10 direct reports): Insufficient coaching and career development
- **Too many layers**: More than 6-7 levels from IC to CEO slows decision-making
- **Skill gaps**: Missing competencies that block current or planned initiatives
- **Bus factor**: Critical functions depending on a single person
- **Empire building**: Teams that have grown disproportionate to their output
- **Misalignment**: Team boundaries that create unnecessary cross-team dependencies

### Step 3: Model Scenarios

Based on the planning scenario, model options:

**Growth scenario:**
- Prioritized hiring plan: which roles to fill first based on impact
- Phased headcount ramp with quarterly milestones
- Manager capacity: when to promote or hire managers vs. add ICs
- Budget projection with fully loaded costs

**Restructure scenario:**
- Proposed new org chart with rationale for changes
- Impact analysis: who moves, who gains/loses scope
- Transition timeline with communication plan
- Risk assessment for key-person retention

**Reduction scenario:**
- Criteria for role elimination (performance, redundancy, strategic fit)
- Span-of-control optimization after reductions
- Knowledge transfer plan for eliminated roles
- Legal and compliance considerations

### Step 4: Build Recommendations

Produce a structured recommendation:

- Recommended org chart (text-based or described for visualization)
- Headcount changes with justification for each
- Sequencing and dependencies (hire X before Y)
- Budget impact (incremental cost or savings)
- Success metrics to track post-implementation
- Communication plan for organizational changes

## Output Format

```
## Org Planning Analysis: [Scope]

### Current State Summary
| Metric                  | Value    |
|------------------------|----------|
| Total Headcount         | XX FTEs  |
| Open Requisitions       | XX       |
| Contractors             | XX       |
| Avg Span of Control     | X.X      |
| Org Layers (IC to CEO)  | X        |
| Trailing 12mo Attrition | XX%      |

### Structural Assessment

#### Strengths
- [What is working well]

#### Issues Identified
| Issue                | Severity | Team/Area   | Detail                |
|---------------------|----------|-------------|----------------------|
| [Narrow span]        | Medium   | [Team X]    | Manager with 2 reports|
| [Skill gap]          | High     | [Team Y]    | No security expertise |
| [Single point]       | Critical | [Team Z]    | One DBA, no backup    |

### Recommended Changes

#### Headcount Plan
| Priority | Role                  | Team     | Justification              | Timeline |
|----------|----------------------|----------|-----------------------------|----------|
| P0       | [Role]               | [Team]   | [why this is urgent]        | Q1       |
| P1       | [Role]               | [Team]   | [why this is important]     | Q2       |
| P2       | [Role]               | [Team]   | [why this is nice to have]  | Q3       |

#### Structural Changes
- [Change 1 with rationale]
- [Change 2 with rationale]

### Budget Impact
| Item              | Current   | Proposed  | Delta     |
|------------------|-----------|-----------|-----------|
| Total Headcount   | XX        | XX        | +/-XX     |
| Annual Cost       | $X.XM     | $X.XM     | +/-$XXK   |
| Contractor Spend  | $XXK      | $XXK      | +/-$XXK   |

### Implementation Timeline
[Phased plan with milestones]

### Success Metrics
- [Metric 1 with target]
- [Metric 2 with target]
```

## Examples

**User**: "We're planning to grow the engineering team from 20 to 35. Help me plan."
**Action**: Analyze current team structure, identify gaps, recommend hiring sequence, flag when new managers are needed, and project budget impact.

**User**: "Is our org structure right? Here's our headcount data."
**Action**: Load the data, calculate span of control per manager, identify structural issues, and recommend adjustments.

**User**: "We need to cut 15% of headcount. Help me think through this."
**Action**: Analyze current org for redundancies and low-leverage roles, model reduction scenarios, and create a transition plan.

## Best Practices

- Optimal span of control varies by function: engineering managers do well with 5-8 reports; sales managers can handle 8-12; support leads can manage 10-15.
- When growing, hire the manager before the team exceeds 6 ICs. Retroactive manager hires are harder.
- Track the ratio of ICs to managers and ICs to staff/principal ICs. A healthy engineering org is roughly 70% IC, 15% management, 15% staff+.
- Avoid creating new layers just to give promotions. Promote into existing layers or expand scope horizontally.
- In restructures, model the future state first, then work backward to the transition. Starting from the current state and making incremental changes often preserves dysfunction.
- For reductions, always have legal review the plan before communicating. Selection criteria must be defensible.
- Pair headcount requests with business outcomes. "We need 3 more engineers" is weaker than "3 engineers will let us ship X by Q3, worth $Y in revenue."
- Revisit org structure at least quarterly. Annual planning is too infrequent for fast-growing companies.
- Document the rationale for every structural decision. When someone asks "why is it set up this way" in 6 months, the reasoning should be findable.
