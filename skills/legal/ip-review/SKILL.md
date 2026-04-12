---
name: ip-review
description: >
  Review intellectual property considerations including patent landscape, trademark
  conflicts, open source license compliance, and trade secret protection. Use when
  launching a product, evaluating acquisition IP, checking open source licenses,
  or assessing freedom to operate. Trigger with "IP review", "patent landscape",
  "trademark check", "open source license review", or "freedom to operate".
tags:
  - legal
  - intellectual-property
  - patent
  - trademark
  - open-source
arguments:
  - name: scope
    description: "Scope: patent-landscape, trademark, open-source, trade-secret, full-review"
    required: false
  - name: subject
    description: "Product, feature, technology, or brand name to review"
    required: true
---

# IP Review

Conduct intellectual property reviews covering patent landscape, trademark screening, open source license compliance, and trade secret protection.

## Workflow

### Step 1: Define Scope

Determine which dimensions to assess: patent landscape (FTO, competitive positions), trademark (name/logo conflicts), open source (license compatibility, copyleft), trade secrets (protection adequacy), or full review (all).

### Step 2: Patent Landscape

Identify technology domain and patent classifications. Search for relevant patents in target jurisdictions. Map key holders. Assess freedom to operate and design-around options. Note expirations and standard-essential patents with FRAND terms.

### Step 3: Trademark Screening

Search trademark databases (USPTO, EUIPO, WIPO) for identical and confusingly similar marks in relevant Nice classes. Check common law usage: domains, social media, business registrations. Classify: CLEAR, WATCH (similar/different class), BLOCK (direct conflict).

### Step 4: Open Source Audit

Inventory all components with name, version, and license. Classify: permissive (MIT, BSD, Apache -- low risk), weak copyleft (LGPL, MPL -- moderate), strong copyleft (GPL, AGPL -- high if distributing). Check compatibility with distribution model. Flag unlicensed components and AGPL risk for SaaS.

### Step 5: Trade Secret Assessment

Identify qualifying information. Evaluate protective measures (NDAs, access controls, employee agreements). Assess exposure risks (departures, vendor access, reverse engineering).

## Output Format

```
## IP Review Report
**Subject**: [Product/feature] | **Date**: [YYYY-MM-DD]
**Scope**: [Patent / Trademark / Open Source / Trade Secret / Full]
**Overall Risk**: [LOW / MEDIUM / HIGH / CRITICAL]

### Patent Landscape
| # | Patent | Holder | Status | Relevance | FTO Risk |
|---|--------|--------|--------|-----------|----------|

### Trademark Screening
| # | Mark | Owner | Classes | Similarity | Risk |
|---|------|-------|---------|-----------|------|

### Open Source Audit
| # | Component | Version | License | Risk | Action |
|---|-----------|---------|---------|------|--------|
| 1 | [Library] | X.Y.Z | AGPL-3.0 | HIGH | Replace |

### Recommendations
1. [Action] -- Priority: [HIGH/MEDIUM/LOW] -- Owner: [Name]
```

## Examples

**User**: "IP review for our new ML-powered search feature"
**Action**: Patent landscape for ML search patents, audit open source ML libraries for license compatibility, assess trade secret protection for training data and model architecture.

**User**: "Check if we can use the name 'DataFlow' for our new product"
**Action**: Search USPTO, EUIPO, and common law for "DataFlow" and similar marks in relevant classes. Report conflict risk.

**User**: "Audit open source licenses in our mobile app before release"
**Action**: Inventory components, classify licenses, check compatibility with app store distribution, identify copyleft obligations, generate attribution notice.

## Best Practices

- For patents, cast a wide net initially -- important patents may use unexpected terminology.
- In trademark screening, check beyond identical matches; confusingly similar marks in related classes pose real risk.
- For open source, use automated SCA scanning as a starting point but manually verify.
- When AGPL code is in a SaaS product, evaluate whether the network interaction clause is triggered.
- Flag jointly owned or license-back IP -- these create complex usage rights.
- For acquisitions, check for encumbrances: liens, pledges, exclusive licenses, prior assignments.
