---
name: performance-review
description: >
  Structure a performance review with self-assessment, manager template,
  and calibration prep. Use when review season kicks off and you need a
  self-assessment template, writing a manager review for a direct report,
  prepping rating distributions and promotion cases for calibration, or
  creating development plans.
tags:
  - human-resources
  - performance
  - reviews
  - calibration
arguments:
  - name: type
    description: "Review type: self-assessment, manager-review, calibration-prep, development-plan, 360-feedback"
    required: true
  - name: role
    description: "Role or level of the person being reviewed"
    required: false
  - name: period
    description: "Review period: H1, H2, annual, quarterly"
    required: false
---

# Performance Review

Structure performance reviews including self-assessment templates, manager review frameworks, calibration preparation materials, and development plans. Ensure consistent, fair, and growth-oriented evaluation.

## Workflow

### Step 1: Select Review Framework

Based on the review type, prepare the appropriate framework:

- **Self-assessment**: Template for the employee to reflect on accomplishments, growth areas, and goals
- **Manager review**: Structured evaluation covering results, competencies, and development
- **Calibration prep**: Rating distribution analysis, promotion cases, and comparison matrices
- **Development plan**: Forward-looking growth plan with skill gaps, actions, and milestones
- **360-feedback**: Multi-rater feedback collection framework with peer and cross-functional input

Collect context:
- Company values or competency framework (if available)
- Level expectations document or job ladder
- Key results or OKRs for the review period
- Prior review notes or development plan

### Step 2: Build the Review Document

**Self-Assessment Template:**
1. Key accomplishments (3-5 with impact metrics)
2. Challenges faced and lessons learned
3. Skills developed during the period
4. Areas for growth and development
5. Goals for the next period
6. Feedback on team and manager support

**Manager Review Template:**
1. Results summary: What was delivered against expectations
2. Competency assessment: How work was done (collaboration, communication, technical depth)
3. Strengths: 2-3 key strengths with specific examples
4. Development areas: 1-2 areas with actionable recommendations
5. Overall rating with justification
6. Promotion readiness assessment (if applicable)
7. Compensation recommendation (if part of the cycle)

**Calibration Prep:**
1. Rating distribution across the team
2. Forced ranking or stack ranking (if required)
3. Promotion nominees with supporting evidence
4. Retention risk flags for top performers
5. Performance improvement candidates with documentation

### Step 3: Apply Rating Framework

Use a consistent rating scale:

| Rating              | Definition                                                     |
|--------------------|---------------------------------------------------------------|
| Exceptional (5)     | Consistently exceeds expectations, delivers outsized impact    |
| Exceeds (4)         | Regularly exceeds expectations in most areas                   |
| Meets (3)           | Fully meets expectations, solid and reliable contributor       |
| Developing (2)      | Partially meets expectations, improvement needed in key areas  |
| Below (1)           | Does not meet expectations, immediate improvement required     |

Target distribution (guidelines, not quotas):
- Exceptional: 5-10%
- Exceeds: 20-25%
- Meets: 50-60%
- Developing: 10-15%
- Below: 0-5%

### Step 4: Generate Development Plan

For each person reviewed, create forward-looking development actions:

- **Skill gaps**: Specific competencies to build (tied to level expectations)
- **Development actions**: Concrete steps (courses, projects, mentoring, stretch assignments)
- **Timeline**: Quarterly milestones for each development area
- **Support needed**: Resources, coaching, or opportunities the manager should provide
- **Success criteria**: How progress will be measured

## Output Format

```
## Performance Review: [Type]

**Employee**: [Name] | **Role**: [Title] | **Level**: [Level]
**Review Period**: [dates] | **Manager**: [Name]

---

### [Self-Assessment / Manager Review]

#### Key Accomplishments
1. **[Accomplishment]**: [Impact with metrics]
   - Evidence: [specific examples]
2. **[Accomplishment]**: [Impact with metrics]
   - Evidence: [specific examples]

#### Competency Assessment
| Competency              | Rating (1-5) | Evidence                    |
|------------------------|--------------|----------------------------|
| [Technical Excellence]  | X            | [specific example]          |
| [Collaboration]         | X            | [specific example]          |
| [Execution]             | X            | [specific example]          |
| [Leadership/Influence]  | X            | [specific example]          |

#### Strengths
- [Strength with example]
- [Strength with example]

#### Development Areas
- [Area]: [Current state] -> [Target state]. Action: [specific step]

#### Overall Rating: [X/5 — Label]
**Justification**: [2-3 sentences explaining the rating]

#### Promotion Readiness
- [ ] Ready now  [ ] Ready in 6 months  [ ] Not yet (needs: [what])

### Development Plan
| Skill Gap         | Action                  | Timeline | Success Metric        |
|------------------|------------------------|----------|-----------------------|
| [Gap 1]           | [Specific action]       | Q1       | [How to measure]      |
| [Gap 2]           | [Specific action]       | Q2       | [How to measure]      |

### Calibration Notes (manager eyes only)
- Retention risk: LOW / MEDIUM / HIGH
- Comp adjustment recommended: Yes / No
- Additional context: [notes]
```

## Examples

**User**: "I need to write my self-assessment for annual review."
**Action**: Provide the self-assessment template with prompts for accomplishments, growth areas, and goals. Coach on how to quantify impact.

**User**: "Help me write reviews for my 6 direct reports."
**Action**: Create a manager review template, then guide through each report with prompts to surface specific examples and calibrate ratings consistently.

**User**: "Prep me for calibration. I have 12 people to rate."
**Action**: Generate a calibration worksheet with rating distribution, promotion cases, and talking points for each rating decision.

## Best Practices

- Write reviews with specific examples, not general statements. "Delivered Project X 2 weeks early, saving $50K" beats "good at execution."
- Separate results (what was achieved) from competencies (how it was achieved). Someone can hit targets through unsustainable methods.
- Calibrate across the team before finalizing individual ratings. Review all ratings together to ensure consistency.
- Development areas should be forward-looking and actionable, not a restatement of failures.
- Limit to 1-2 development areas. More than that dilutes focus and feels punitive.
- For self-assessments, encourage employees to quantify impact wherever possible: revenue, time saved, users impacted, bugs prevented.
- Avoid recency bias. Review the full period, not just the last month. Keep running notes throughout the cycle.
- For calibration, prepare promotion cases with evidence mapped to the next-level job description, not just "they've been here long enough."
- Never surprise someone in a review. If performance is below expectations, that feedback should have been delivered in real-time during the period.
- Keep calibration notes separate from the review shared with the employee. Retention risk and comp recommendations are manager-only data.
