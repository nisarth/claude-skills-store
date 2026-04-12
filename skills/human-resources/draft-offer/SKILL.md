---
name: draft-offer
description: >
  Draft an offer letter with comp details and terms. Use when a candidate
  is ready for an offer, assembling a total comp package (base, equity,
  signing bonus), writing the offer letter text itself, or prepping
  negotiation guidance for the hiring manager.
tags:
  - human-resources
  - recruiting
  - offer-letter
  - compensation
arguments:
  - name: role
    description: "Job title for the offer"
    required: true
  - name: candidate
    description: "Candidate name"
    required: false
  - name: template
    description: "Offer letter template to use: standard, executive, contractor, intern"
    required: false
---

# Draft Offer Letter

Generate a complete offer letter with compensation details, equity terms, signing bonus, benefits overview, and contingencies. Optionally provide negotiation guidance for the hiring manager.

## Workflow

### Step 1: Collect Offer Details

Gather the following (ask for anything missing):

**Required fields:**
- Candidate full name
- Role title and department
- Hiring manager name
- Start date (or target start window)
- Base salary
- Employment type (full-time, part-time, contractor)

**Compensation components (ask if not provided):**
- Base salary (annual)
- Target bonus percentage and structure
- Equity grant (shares, RSUs, or options with vesting schedule)
- Signing bonus (amount and clawback terms)
- Relocation assistance (if applicable)

**Terms and conditions:**
- Employment classification (exempt/non-exempt, at-will)
- Work location and remote work policy
- Reporting structure
- Offer expiration date
- Background check and other contingencies

### Step 2: Draft the Offer Letter

Structure the letter with these sections:

1. **Opening**: Congratulations and role confirmation
2. **Position details**: Title, department, manager, start date, location
3. **Compensation**:
   - Base salary (stated as annual and per-pay-period)
   - Bonus (target percentage, eligibility timing, payout schedule)
   - Equity (grant size, vesting schedule, cliff, exercise window)
   - Signing bonus (amount, payment timing, repayment terms)
4. **Benefits overview**: Health, dental, vision, 401k, PTO, parental leave
5. **Contingencies**: Background check, I-9 verification, reference checks
6. **At-will statement**: Standard employment-at-will language
7. **Confidentiality and IP**: Reference to PIIA or similar agreement
8. **Expiration**: Date by which the offer must be accepted
9. **Signature block**: Spaces for company representative and candidate

### Step 3: Prepare Negotiation Guidance

If requested, create a negotiation brief for the hiring manager:

- **Approved range**: Min/max for each compensation component
- **Flexibility matrix**: Which components have room (base, equity, signing, start date)
- **Candidate leverage**: Assessment based on competing offers, market demand, candidate strength
- **Counter-offer scripts**: Suggested responses for common negotiation asks
- **Walk-away point**: The maximum package the company should offer
- **Non-monetary levers**: Title adjustment, remote flexibility, PTO, equipment budget

### Step 4: Review and Finalize

Before presenting the draft:
- Verify all numbers are internally consistent (annual salary matches per-period)
- Confirm equity terms match the company's standard vesting schedule
- Check that contingency language covers required compliance items
- Ensure the tone is warm and professional
- Flag any non-standard terms that may need legal review

## Output Format

```
## Offer Letter Draft

**Candidate**: [Name]
**Role**: [Title], [Department]
**Status**: DRAFT — requires [HR/Legal/Hiring Manager] approval

---

[Full offer letter text with all sections]

---

## Compensation Summary Table

| Component       | Details                              |
|----------------|--------------------------------------|
| Base Salary     | $XXX,XXX annually                    |
| Target Bonus    | XX% of base ($XX,XXX at target)      |
| Equity          | X,XXX [RSUs/options], 4yr/1yr cliff   |
| Signing Bonus   | $XX,XXX (repayable if <12 months)    |
| Total Year 1    | $XXX,XXX (estimated)                 |

## Negotiation Guide (if requested)

| Component    | Offered  | Flex Range       | Notes            |
|-------------|----------|------------------|------------------|
| Base         | $XXX,XXX | $XXX-XXX,XXX     | [guidance]       |
| Equity       | X,XXX    | X,XXX-X,XXX      | [guidance]       |
| Signing      | $XX,XXX  | $0-XX,XXX        | [guidance]       |
| Start Date   | [date]   | +/- 2 weeks      | [guidance]       |

## Pre-Send Checklist
- [ ] Comp approved by [approver]
- [ ] Equity grant approved by [board/finance]
- [ ] Background check vendor notified
- [ ] Benefits enrollment materials ready
- [ ] PIIA/NDA attached
```

## Examples

**User**: "Draft an offer for Jane Smith, Senior Product Manager, $185K base, 15% bonus, 10,000 RSUs."
**Action**: Generate complete offer letter with all sections, compensation summary table, and standard terms. Ask about signing bonus, start date, and offer expiration if not specified.

**User**: "We need an offer letter for an intern starting in June."
**Action**: Use intern template with hourly rate, fixed end date, no equity, and simplified terms. Include housing stipend field if applicable.

**User**: "Draft the offer and give me talking points in case she negotiates."
**Action**: Generate offer letter plus negotiation guidance with flexibility ranges and counter-offer scripts.

## Best Practices

- Always state salary in both annual and per-pay-period terms to avoid confusion.
- Include clawback terms for signing bonuses (typically repayable if employee leaves within 12 months).
- Specify equity vesting in plain language: "X shares vesting over 4 years with a 1-year cliff, meaning 25% vests after 12 months and the remainder vests monthly."
- Set a reasonable offer expiration (5-7 business days is standard; extend for senior roles).
- Never include benefits details that might change; instead reference "current benefits package" with a link to the benefits summary.
- For negotiation guidance, always define the walk-away point before the conversation starts.
- Flag any non-standard terms (accelerated vesting, custom PTO, title changes) that require additional approval.
- Use gender-neutral language throughout the offer letter.
- Include the at-will employment disclaimer prominently; omitting it can create implied contract issues.
- Remind the hiring manager to make the verbal offer before sending the written letter.
