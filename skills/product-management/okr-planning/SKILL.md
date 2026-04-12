---
name: okr-planning
description: |
  Define OKRs: company or team objectives, measurable key results, initiative mapping, and scoring framework. Use when setting quarterly or annual goals, cascading company OKRs to teams, reviewing and scoring OKR progress, or aligning teams around shared outcomes.
  Trigger phrases: "set OKRs", "OKR planning", "define objectives", "key results for",
  "quarterly goals", "annual planning", "OKR review", "score our OKRs",
  "cascade OKRs", "align on objectives", "goal setting"
---

# OKR Planning

Define, cascade, and score Objectives and Key Results. Create aligned goal frameworks from company-level strategy down to team-level execution.

## Workflow

### Step 1: Establish Context

Clarify the OKR scope:

1. **Level**: Company, department, team, or individual?
2. **Time horizon**: Annual, half-year, or quarterly?
3. **Strategic context**: What is the company strategy or north star? What were last period's OKRs and results?
4. **Constraints**: Any mandated objectives from leadership? Ongoing commitments?

### Step 2: Draft Objectives

Objectives describe **what** you want to achieve. They should be:

- **Qualitative**: Descriptive, not numeric (numbers belong in key results)
- **Inspiring**: Motivating enough that the team understands why it matters
- **Time-bound**: Achievable within the OKR period
- **Actionable**: Within the team's control or influence

Write 3-5 objectives per team per quarter. Fewer is better.

```
### Objective 1: [Aspirational statement]
**Why this matters**: [Connection to strategy or business impact]
**Owner**: [Person accountable]
**Type**: [Committed / Aspirational]
```

**Committed objectives**: Must be achieved. Failure indicates a problem.
**Aspirational objectives**: Stretch goals. Achieving 70% is success.

### Step 3: Define Key Results

Key results describe **how** you measure progress. Each objective gets 2-4 key results.

```
### Objective: [Statement]

| KR# | Key Result | Baseline | Target | Type |
|-----|-----------|----------|--------|------|
| 1 | [Measurable outcome] | [Current] | [Target] | Metric |
| 2 | [Measurable outcome] | [Current] | [Target] | Metric |
| 3 | [Milestone or deliverable] | Not started | Complete | Milestone |
```

Key result quality checklist:
- [ ] **Measurable**: Can you put a number on it?
- [ ] **Outcome-oriented**: Describes an end state, not an activity
- [ ] **Verifiable**: At the end of the period, you can objectively say yes/no or score 0-1
- [ ] **Within influence**: The team can materially affect this metric
- [ ] **Not sandbagged**: 70% achievement should feel like a stretch
- [ ] **Not a task**: "Launch feature X" is a task. "Increase activation rate from 40% to 55%" is a key result

### Step 4: Map Initiatives

Connect initiatives (the work) to key results (the outcomes):

```
### Initiative Mapping

| Initiative | Key Result | Contribution | Confidence |
|-----------|-----------|-------------|------------|
| [Project A] | O1-KR1 | Primary driver | High |
| [Project B] | O1-KR2 | Partial | Medium |
| [Project C] | O2-KR1 | Enabling | Low |
```

Check for:
- **Orphan initiatives**: Work that does not map to any key result (should it be deprioritized?)
- **Unsupported KRs**: Key results with no mapped initiative (how will you move this metric?)
- **Overloaded KRs**: Too many initiatives mapped to one key result (are they all necessary?)

### Step 5: Align and Cascade

For multi-level OKRs, ensure alignment:

```
Company Objective: [Statement]
  |
  +-- Company KR1: [Metric]
  |     |
  |     +-- Team A Objective: [Statement]
  |     |     +-- Team A KR1: [Contributes to Company KR1]
  |     |
  |     +-- Team B Objective: [Statement]
  |           +-- Team B KR1: [Contributes to Company KR1]
  |
  +-- Company KR2: [Metric]
        |
        +-- Team C Objective: [Statement]
```

Alignment does not mean duplication. Team OKRs should contribute to company OKRs without being identical copies.

### Step 6: Scoring Framework

At the end of the period, score each key result:

| Score | Meaning |
|-------|---------|
| 0.0 | No progress |
| 0.3 | Some progress but fell significantly short |
| 0.5 | Made meaningful progress but did not hit target |
| 0.7 | Hit the target for committed OKRs / strong progress for aspirational |
| 1.0 | Fully achieved or exceeded |

The objective score is the average of its key result scores.

```
### OKR Scorecard: [Period]

| Objective | KR1 | KR2 | KR3 | Avg | Status |
|-----------|-----|-----|-----|-----|--------|
| [O1] | 0.7 | 0.5 | 0.8 | 0.67 | On track |
| [O2] | 0.3 | 0.4 | 0.5 | 0.40 | At risk |
```

Healthy score distribution: committed OKRs should average 0.7-1.0. Aspirational OKRs should average 0.4-0.7. If everything scores 1.0, targets were too easy.

## Output Format

```
## OKRs: [Team/Company] - [Period]
Last updated: [Date]

### Strategic Context
[1-2 sentences on strategy and priorities]

### Objectives and Key Results

#### O1: [Objective Statement] [Committed/Aspirational]
Owner: [Name]
| KR | Key Result | Baseline | Target | Current | Score |
|----|-----------|----------|--------|---------|-------|
| 1 | [KR] | [X] | [Y] | [Z] | [0-1] |
| 2 | [KR] | [X] | [Y] | [Z] | [0-1] |

Initiatives: [Project A], [Project B]

[Repeat for each objective]

### Alignment Map
[How these connect to company/department OKRs]

### Risks to OKR Achievement
- [Risk 1]: [Mitigation]

### Review Schedule
- Mid-quarter check-in: [Date]
- End-of-quarter scoring: [Date]
```

## Examples

### Example 1: Quarterly Team OKRs
**User**: "Help me set Q3 OKRs for our growth team."
**Response**: Ask about the company objectives for context. Propose 3 objectives around acquisition, activation, and retention. Define 2-3 measurable key results per objective with baselines and stretch targets. Map existing projects to KRs.

### Example 2: OKR Review
**User**: "Score our Q2 OKRs. Here are the results."
**Response**: Score each KR on the 0-1 scale. Calculate objective averages. Identify which OKRs hit target and which fell short. Analyze why: was the target too aggressive, did the initiatives not ship, or did the initiatives ship but not move the metric?

### Example 3: Cascading OKRs
**User**: "Company objective is to reach $10M ARR. How do product and engineering teams cascade?"
**Response**: Break down what drives ARR (new revenue, expansion, retention). Map product team OKRs to activation and feature adoption. Map engineering OKRs to reliability and velocity. Ensure each team's KRs contribute to the company KR without duplicating it.

## Best Practices

1. **Less is more.** 3-5 objectives per team. 2-4 key results per objective. More than this dilutes focus.
2. **Outcomes, not outputs.** "Ship feature X" is an output. "Increase metric Y from A to B" is an outcome. OKRs should be outcomes.
3. **Set baselines before targets.** You cannot set a meaningful target without knowing where you are today. Measure the baseline first.
4. **Separate committed from aspirational.** Teams need to know which OKRs are must-hit vs. stretch. This affects resource allocation and risk tolerance.
5. **OKRs are not a performance review.** Aspirational OKRs that score 0.5-0.7 are healthy. If OKRs are tied to compensation, teams will sandbag targets.
6. **Review mid-cycle.** Check OKR progress halfway through the period. If a KR is at 0.1, either intervene or acknowledge it will not be hit.
7. **Carry lessons forward.** What you learned from last period's OKRs should inform next period's targets and approaches.
8. **Make OKRs visible.** OKRs that live in a forgotten document are useless. Post them where the team sees them regularly.
