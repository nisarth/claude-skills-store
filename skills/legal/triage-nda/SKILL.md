---
name: triage-nda
description: >
  Rapidly triage an incoming NDA and classify it as GREEN (standard approval),
  YELLOW (counsel review), or RED (full legal review). Screens for embedded
  non-competes, non-solicits, and non-standard terms. Trigger with "triage
  this NDA", "NDA review", "screen this NDA", "classify NDA", or "check this NDA".
tags:
  - legal
  - nda
  - triage
  - classification
arguments:
  - name: nda
    description: "The NDA text, file path, or URL to triage"
    required: true
  - name: counterparty
    description: "Name of the counterparty"
    required: false
---

# NDA Triage

Rapidly screen incoming NDAs using a traffic-light classification framework. Flag deviations and embedded restrictive covenants.

## Workflow

### Step 1: Extract NDA Basics

Parties, direction (one-way/mutual), permitted purpose, term, governing law, and template origin (our paper, counterparty, third-party).

### Step 2: Screen for Restrictive Covenants

Check every section for: non-compete, non-solicitation, exclusivity, standstill, and non-circumvention clauses. If any found, automatically classify YELLOW or RED.

### Step 3: Check Key Terms

| Term | Standard | Flag if |
|------|----------|---------|
| Definition of CI | Marked or identified | Overly broad / "all information" |
| Exclusions | Public, independent, prior, court order | Any standard exclusion missing |
| Term | 2-3 years | >5 years or perpetual |
| Return/destroy | On request | No obligation |
| Residuals | Not required | Absent when needed |
| Governing law | Preferred jurisdiction | Unfavorable foreign jurisdiction |

### Step 4: Classify

- **GREEN**: Standard terms, no covenants, minor deviations. Approve with standard delegation.
- **YELLOW**: Non-standard terms needing counsel review (embedded non-solicitation, >5yr term, missing exclusions, one-sided obligations).
- **RED**: Full legal review required (embedded non-compete, exclusivity, standstill, perpetual term, IP assignment, high-risk jurisdiction).

## Output Format

```
## NDA Triage Report
**Counterparty**: [Name] | **Date**: [YYYY-MM-DD]
**Classification**: [GREEN / YELLOW / RED]
**Direction**: [Mutual / One-way]

### Restrictive Covenant Screen
| Covenant | Present | Section | Severity |
|----------|---------|---------|----------|
| Non-compete | No | -- | -- |
| Non-solicitation | YES | 4.2 | YELLOW |

### Key Terms
| Term | Contract Position | Standard | Status |
|------|------------------|----------|--------|
| Definition | All information | Marked | FLAG |
| Term | 3 years | 2-3 yrs | OK |

### Recommended Action
[GREEN: Approve / YELLOW: Route to counsel / RED: Route to senior counsel]
```

## Examples

**User**: "Triage this NDA from TechCo for a potential partnership"
**Action**: Extract terms, screen for covenants, compare against standards. Standard mutual NDA with no covenants classifies GREEN. If it contains a non-solicitation, classify YELLOW.

**User**: "We have five NDAs to sign this week -- prioritize them"
**Action**: Triage each NDA, classify GREEN/YELLOW/RED, rank by review urgency. GREEN proceeds immediately; YELLOW and RED need counsel.

## Best Practices

- Check every section for restrictive covenants, not just obviously labeled ones. Non-competes hide in definitions and miscellaneous clauses.
- Verify all four standard exclusions are present.
- For international NDAs, flag governing law requiring foreign litigation.
- Residuals clauses matter when your engineers will be exposed to technical information.
- Track NDA expiration dates and set reminders for return/destroy obligations.
- When triaging multiple NDAs, process GREEN first to clear the queue.
