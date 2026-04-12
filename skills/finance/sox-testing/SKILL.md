---
name: sox-testing
description: >
  Generate SOX sample selections, testing workpapers, and control assessments.
  Use when planning quarterly or annual SOX 404 testing, pulling a sample for a control
  (revenue, P2P, ITGC, close), building a testing workpaper template, or evaluating
  and documenting control effectiveness. Trigger with "SOX sample", "control testing",
  "SOX workpaper", "ITGC testing", or "SOX assessment".
tags:
  - finance
  - sox
  - internal-controls
  - compliance
arguments:
  - name: control_id
    description: "Control ID from the controls matrix (e.g., REV-01, ITGC-05)"
    required: false
  - name: action
    description: "Action: sample, test, assess, plan, or report"
    required: false
  - name: cycle
    description: "Business cycle: revenue, procure-to-pay, payroll, close, ITGC, or entity-level"
    required: false
---

# SOX Testing

Generate SOX 404 sample selections, build testing workpapers, execute control assessments, and produce testing status reports across business cycles.

## Workflow

### Step 1: Scope the Testing

Determine what needs to be tested:

- **Cycle**: Revenue, procure-to-pay, payroll, financial close, ITGC, or entity-level.
- **Control type**: Key control vs. non-key; preventive vs. detective; manual vs. automated.
- **Risk level**: High, moderate, or low inherent risk.
- **Testing approach**: Test of design (TOD) or test of operating effectiveness (TOE).
- **Reliance strategy**: Whether external audit will rely on internal testing (dual-purpose).

### Step 2: Generate Sample Selection

Determine sample size based on PCAOB guidance:

**Manual Controls**:
| Frequency       | Population | Minimum Sample |
|-----------------|-----------|----------------|
| Annual          | 1         | 1              |
| Quarterly       | 4         | 2              |
| Monthly         | 12        | 3              |
| Weekly          | 52        | 8-15           |
| Daily           | ~250      | 20-25          |
| Per-transaction | Varies    | 25-40          |

**Automated Controls (ITGC-dependent)**:
- If ITGCs are effective: test 1 instance + verify ITGC effectiveness.
- If ITGCs have exceptions: treat as manual control and increase sample size.

**Selection methodology**:
- Document the population source and completeness assertion.
- Apply random, systematic, or stratified selection.
- For high-risk controls, increase sample by 10-20%.
- Document selection parameters (random seed, interval, strata definitions).

### Step 3: Execute Testing

For each sample item:

1. **Obtain evidence**: Retrieve the document, screenshot, system log, or report.
2. **Evaluate timeliness**: Was the control performed within the expected timeframe?
3. **Evaluate completeness**: Were all required elements of the control performed?
4. **Evaluate accuracy**: Did the control achieve its intended objective?
5. **Document result**: Pass or fail with specific detail.

### Step 4: Assess Control Effectiveness

Aggregate results and determine the conclusion:

- **No exceptions**: Control is operating effectively.
- **Isolated exception (1 of 25+)**: Likely a deficiency; evaluate root cause and compensating controls.
- **Multiple exceptions**: Likely a significant deficiency or material weakness; escalate.
- **Systemic pattern**: Indicates a design or operating failure; recommend remediation.

### Step 5: Produce the Testing Report

Compile results into a testing status summary.

## Output Format

```
## SOX Testing Workpaper: [Control ID]

### Control Information
| Field              | Detail                                              |
|--------------------|-----------------------------------------------------|
| Control ID         | [e.g., REV-01]                                      |
| Control Description| [What the control does]                             |
| Process/Cycle      | [Revenue / P2P / Payroll / Close / ITGC]            |
| Control Owner      | [Name and title]                                    |
| Frequency          | [Per-transaction / Daily / Weekly / Monthly / etc.] |
| Type               | [Preventive / Detective] - [Manual / Automated]     |
| Assertion(s)       | [Completeness, Existence, Valuation, etc.]          |
| Risk Rating        | [High / Moderate / Low]                             |
| Key Control        | [Yes / No]                                          |

### Sample Selection
- **Population**: [Source and count]
- **Sample size**: [N]
- **Method**: [Random / Stratified / Systematic]
- **Selection date**: [Date performed]

### Test Results
| # | Item ID   | Date       | Timely | Complete | Accurate | Result | Notes          |
|---|-----------|------------|--------|----------|----------|--------|----------------|
| 1 | TXN-1234  | 2026-01-05 | Yes    | Yes      | Yes      | Pass   |                |
| 2 | TXN-2345  | 2026-01-18 | Yes    | No       | N/A      | Fail   | Missing sign-off|

### Exception Summary
- **Exceptions found**: [N] of [Sample size] ([X]%)
- **Exception detail**: [Description of each exception]
- **Root cause**: [Why the exception occurred]

### Conclusion
**Assessment**: Effective / Deficiency / Significant Deficiency / Material Weakness
**Rationale**: [Supporting analysis]
**Compensating controls**: [If applicable]
**Remediation required**: [Yes/No - with timeline if yes]
```

## Examples

**User**: "Pull a SOX sample for our monthly revenue recognition review control"
**Action**: Identify the population (12 months), generate a random sample of 3 months, document the selection methodology and population source.

**User**: "Build a testing plan for our P2P cycle controls"
**Action**: List all P2P controls, determine sample sizes by frequency, create a testing timeline, and assign testers.

**User**: "We failed 3 out of 25 samples on invoice approval. What's the assessment?"
**Action**: Evaluate the 12% exception rate, analyze whether the failures are systemic or isolated, assess compensating controls, and classify the deficiency.

## Best Practices

- Always verify population completeness before sampling. An incomplete population invalidates the test.
- Document everything as if the reader has no prior context. Workpapers should stand alone.
- Test the control as designed, not how it should work. Design gaps require a separate design assessment.
- For automated controls, always confirm ITGC effectiveness before reducing sample sizes.
- Roll-forward testing (testing a subset later in the year) is acceptable but must cover additional periods.
- Keep exception descriptions factual and specific. Avoid subjective language.
- Track remediation to closure; an open remediation from a prior period compounds risk.
