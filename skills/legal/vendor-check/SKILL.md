---
name: vendor-check
description: >
  Check the status of existing agreements with a vendor across CLM, CRM, email,
  and document storage -- with gap analysis and upcoming deadlines. Use when
  onboarding or renewing a vendor, or when checking for expiring contracts
  and missing documents. Trigger with "vendor check", "check vendor status",
  "what agreements do we have with", or "vendor due diligence".
tags:
  - legal
  - vendor
  - agreements
arguments:
  - name: vendor
    description: "Vendor name or domain to check"
    required: true
  - name: scope
    description: "Scope: agreements-only, full-diligence, renewal-check"
    required: false
---

# Vendor Agreement Check

Search connected systems to build a consolidated view of the agreement relationship with a vendor. Identify active agreements, coverage gaps, and upcoming deadlines.

## Workflow

### Step 1: Search Connected Systems

Query CLM (all agreement types by vendor name/domain/entity), CRM (vendor records, contacts, deal history), email (recent contract correspondence), document storage (filed agreements, certificates), and procurement (POs, approved vendor list, spend data).

### Step 2: Inventory Existing Agreements

Catalog each agreement: type (MSA, NDA, SOW, DPA, SLA, Order Form, Amendment, BAA), status, key dates (effective, expiration, renewal, notice deadline), auto-renewal terms, financial terms, and key contacts.

### Step 3: Gap Analysis

Identify: missing DPA when personal data is processed, expired insurance certificates or SOC 2 reports, unsigned agreements, MSA/SOW term mismatches, missing vendor security questionnaire.

### Step 4: Deadline and Renewal Analysis

Map: agreements expiring within 90 days, auto-renewal opt-out deadlines, rate review windows, compliance attestation refresh dates.

## Output Format

```
## Vendor Agreement Status
**Vendor**: [Name] | **Date**: [YYYY-MM-DD]
**Overall Status**: [CURRENT / GAPS IDENTIFIED / CRITICAL GAPS]

### Agreement Inventory
| # | Type | Title | Status | Effective | Expires | Auto-Renew | Owner |
|---|------|-------|--------|-----------|---------|------------|-------|
| 1 | MSA | Master Services | Active | 2023-01-15 | 2025-01-14 | Yes-60d | [Name] |
| 4 | DPA | Data Processing | MISSING | -- | -- | -- | -- |

### Gap Analysis
| # | Gap | Severity | Action |
|---|-----|----------|--------|
| 1 | No DPA despite processing PII | HIGH | Execute immediately |

### Upcoming Deadlines
| Date | Item | Action Required |
|------|------|----------------|
| 2024-11-15 | MSA opt-out deadline | Decide: renew or renegotiate |
```

## Examples

**User**: "What agreements do we have with CloudCorp?"
**Action**: Search all systems for CloudCorp agreements. Produce inventory showing MSA, SOWs, NDA, and missing DPA. Flag the DPA gap and MSA renewal deadline.

**User**: "We're renewing with DataVendor -- what's the current state?"
**Action**: Pull full inventory, check for expired compliance documents, identify renewal notice deadline, flag gaps to address during negotiation.

## Best Practices

- Search by multiple identifiers: vendor name, domain, entity name, and aliases.
- Always check for a DPA when the vendor processes any personal data -- most commonly missing agreement.
- Flag auto-renewal deadlines at least 90 days out for negotiation leverage.
- Note the difference between "not found" and "does not exist" -- agreements may exist outside searched systems.
- Prioritize gaps by legal risk: a missing DPA with an active data processor is higher priority than an expired insurance certificate.
