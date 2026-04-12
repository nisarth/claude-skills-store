---
name: review-contract
description: >
  Review a contract against the organization's negotiation playbook -- flag
  deviations, generate redlines, and provide business impact analysis. Use
  when reviewing vendor or customer agreements, or when generating redline
  recommendations. Trigger with "review this contract", "contract review",
  "redline this agreement", or "check against playbook".
tags:
  - legal
  - contract
  - review
  - redline
arguments:
  - name: contract_type
    description: "Type: msa, nda, sow, dpa, saas, license, employment, partnership"
    required: false
  - name: counterparty
    description: "Name of the counterparty"
    required: false
---

# Contract Review

Review contracts clause-by-clause against the negotiation playbook. Flag deviations, classify risk, generate redline language, and assess business impact.

## Workflow

### Step 1: Identify Contract Type and Playbook

Select the applicable playbook: MSA/SaaS (SLAs, liability, IP), NDA (scope, term, exclusions), SOW (scope, fees, acceptance), DPA (roles, sub-processors, breach notification), License (grant scope, restrictions, audit), Employment (non-compete, IP assignment, severance).

### Step 2: Analyze Key Clauses

For each material clause evaluate: current language, playbook position, deviation direction (favorable/neutral/unfavorable), risk level (LOW/MEDIUM/HIGH/CRITICAL), and business impact.

### Step 3: Generate Redlines

For each MEDIUM+ deviation: draft preferred alternative language, provide a fallback position, and note the business justification for the change.

### Step 4: Check for Missing Provisions

Verify presence of: DPA (if personal data involved), insurance requirements, compliance representation, force majeure, assignment restrictions, audit rights, governing law.

## Output Format

```
## Contract Review Report
**Contract**: [Type] | **Counterparty**: [Name] | **Date**: [YYYY-MM-DD]
**Overall Risk**: [LOW / MEDIUM / HIGH / CRITICAL]
**Recommendation**: [Approve / Approve with Redlines / Reject / Escalate]

### Clause Analysis
| # | Clause | Section | Playbook | Contract | Risk |
|---|--------|---------|----------|----------|------|
| 1 | Liability cap | 8.1 | 12mo fees | Unlimited | CRITICAL |

### Finding 1: [Clause] -- [RISK LEVEL]
- Contract says: [Exact language]
- Playbook requires: [Standard position]
- Business impact: [Why it matters]
- Recommended redline: [Alternative language]
- Fallback: [Secondary position]

### Missing Provisions
- [ ] [Missing clause] -- Risk: [Level]

### Summary
[Total deviations: X | Critical: X | High: X | Medium: X | Low: X]
```

## Examples

**User**: "Review this SaaS vendor agreement"
**Action**: Compare all clauses against the vendor playbook, flag unlimited liability, missing SLA credits, broad IP license, and weak data processing terms. Generate specific redlines for each.

**User**: "Quick review of this NDA -- anything unusual?"
**Action**: Check for embedded non-compete or non-solicitation clauses, overly broad confidential information definition, residuals clause, and excessive term.

## Best Practices

- Review the entire contract, not just sections that seem important. Risk hides in boilerplate.
- Quote exact contract language when flagging deviations.
- Provide both preferred redline and fallback to give negotiators flexibility.
- Assess business impact in practical terms, not just legal terms.
- Check cross-references between sections to catch internal inconsistencies.
- Note governing law and dispute resolution early -- they affect enforceability of every provision.
