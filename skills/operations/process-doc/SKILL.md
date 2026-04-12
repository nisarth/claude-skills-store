---
name: process-doc
description: >
  Document business processes -- flowcharts, RACI matrices, SOPs, and exception
  handling. Use when formalizing a process that lives in someone's head, building
  a RACI to clarify ownership, writing an SOP for handoff or audit, or capturing
  edge cases. Trigger with "document this process", "process documentation",
  "create an SOP", "RACI matrix", or "process flowchart".
tags:
  - operations
  - process
  - documentation
  - sop
  - raci
arguments:
  - name: process
    description: "The process to document"
    required: true
  - name: format
    description: "Format: sop, raci, flowchart, full (all formats)"
    required: false
---

# Process Documentation

Document business processes in structured, maintainable formats: SOPs, RACI matrices, flowcharts, and exception handling guides.

## Workflow

### Step 1: Capture Current Process

Interview stakeholders and observe: trigger (event, schedule, request), inputs, steps in sequence, decision points, outputs, exceptions, and participants at each step.

### Step 2: Build RACI Matrix

- **R (Responsible)**: Does the work. Exactly one per step.
- **A (Accountable)**: Approves/answers. One per step.
- **C (Consulted)**: Input sought (two-way). Max three per step.
- **I (Informed)**: Notified after (one-way).

Validate: no step missing R or A, no person both R and A (separation of duties).

### Step 3: Map Process Flow

Start/end events, activity steps, decision diamonds with branches, parallel forks/joins, swim lanes by role, and exception paths distinct from the happy path.

### Step 4: Write SOP

Purpose, scope, prerequisites, step-by-step instructions (detailed enough for a new team member), exception handling, quality checks, and references.

### Step 5: Validate

Walk through with a daily operator. Have a new member attempt to follow it. Verify RACI with each named participant. Set review cadence (quarterly or semi-annually).

## Output Format

```
## Process Documentation: [Name]
**Version**: [X.Y] | **Owner**: [Name] | **Status**: [Draft / Approved]

### Purpose
[Why this process exists]

### RACI Matrix
| Step | [Role A] | [Role B] | [Role C] |
|------|----------|----------|----------|
| 1. Receive request | R | A | I |
| 2. Validate inputs | R | | C |

### Process Flow
START --> Receive --> Validate --> [Valid?]
  YES --> Process --> Review --> Deliver --> END
  NO  --> Return --> END

### SOP
**Step 1: [Action]**
- Who: [Role] | System: [Tool] | Output: [Result]

### Exception Handling
| Exception | Condition | Action | Escalation |
|-----------|-----------|--------|------------|
```

## Examples

**User**: "Document our customer onboarding process"
**Action**: Capture end-to-end flow from contract signature to go-live, build RACI across sales/CS/engineering, write SOP with detailed steps, document exception handling for custom implementations.

**User**: "Create a RACI for the monthly close process"
**Action**: List each close activity, map R/A/C/I to accounting staff, managers, controller, and CFO, validate separation of duties.

## Best Practices

- Document how the process actually works, not how you wish it worked.
- Every process needs a single owner accountable for keeping documentation current.
- Write SOPs at the level a competent new team member could follow without questions.
- Include the "why" behind key steps to help operators handle edge cases.
- Exception handling is as important as the happy path.
- Set a review schedule and enforce it. Stale documentation is worse than none.
