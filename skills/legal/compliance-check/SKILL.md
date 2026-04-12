---
name: compliance-check
description: >
  Run a compliance check on a proposed action, product feature, or business
  initiative, surfacing applicable regulations, required approvals, and risk
  areas. Use when launching a feature touching personal data, entering a new
  market, or evaluating regulatory exposure. Trigger with "compliance check",
  "is this compliant", "regulatory review", or "check regulations for".
tags:
  - legal
  - compliance
  - regulatory
arguments:
  - name: action
    description: "The proposed action, feature, or initiative to check"
    required: true
  - name: jurisdiction
    description: "Target jurisdiction(s)"
    required: false
  - name: domain
    description: "Regulatory domain: privacy, securities, employment, advertising, health, financial"
    required: false
---

# Compliance Check

Evaluate a proposed action against applicable regulatory frameworks. Identify required approvals, flag risk areas, and provide a go/no-go recommendation with conditions.

## Workflow

### Step 1: Scope the Proposed Action

Define what, where, who, what data, and when. Identify all jurisdictions and data types involved.

### Step 2: Identify Applicable Regulations

Map the action to frameworks: GDPR, CCPA/CPRA, HIPAA, COPPA, SOX, PCI-DSS, FTC Act, CAN-SPAM, TCPA, EU AI Act, and industry-specific rules (FDA, FCC, SEC). Include international data localization and transfer restrictions.

### Step 3: Assess Compliance Gaps

For each regulation evaluate: current compliance status, specific gaps, remediation effort (low/medium/high), approvals needed, and whether remediation fits the timeline.

### Step 4: Classify Risk

- **GREEN**: Compliant or minor gaps. Proceed with standard approvals.
- **YELLOW**: Material gaps requiring remediation before launch. Proceed with conditions.
- **RED**: Significant regulatory exposure. Do not proceed without legal counsel review.

## Output Format

```
## Compliance Check Report
**Subject**: [Action] | **Date**: [YYYY-MM-DD]
**Overall Status**: [GREEN / YELLOW / RED]

### Applicable Regulations
| Regulation | Domain | Jurisdiction | Relevance | Status |
|-----------|--------|-------------|-----------|--------|
| GDPR Art. 6 | Privacy | EU | HIGH | YELLOW |

### Gap Analysis
| # | Gap | Regulation | Severity | Remediation |
|---|-----|-----------|----------|-------------|
| 1 | No DPIA completed | GDPR | HIGH | Complete DPIA |

### Required Approvals
- [ ] [Approval type] -- Approver: [Name] -- By: [Date]

### Recommendation
**[PROCEED / PROCEED WITH CONDITIONS / DO NOT PROCEED]**
Conditions: [List any required conditions]
```

## Examples

**User**: "We want to add AI-powered chat to our customer portal"
**Action**: Identify applicable AI regulations (EU AI Act, state AI laws), data privacy requirements, consumer protection obligations, and accessibility requirements.

**User**: "Can we use customer purchase data for targeted advertising?"
**Action**: Check CCPA/CPRA opt-out requirements, GDPR legitimate interest, FTC standards, and contractual data use limitations.

**User**: "We're expanding our SaaS product to Germany"
**Action**: Assess GDPR compliance including data transfers, ePrivacy, BDSG specifics, Impressum, and VAT obligations.

## Best Practices

- Always identify all applicable jurisdictions before beginning the analysis.
- When regulations conflict, apply the most restrictive standard unless there is a specific legal basis to deviate.
- Distinguish between hard legal requirements and industry best practices.
- Include the specific statutory section when citing a regulation.
- Flag regulations with upcoming effective dates that could change the analysis.
- Re-run the check whenever the scope materially changes.
