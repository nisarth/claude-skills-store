---
name: Proposal Generator
description: >
  Generate sales proposals with executive summary, solution overview,
  pricing, implementation timeline, and ROI analysis.
  Trigger phrases: "generate a proposal", "write a sales proposal",
  "build a proposal for", "create a quote",
  "proposal for this deal", "draft a proposal",
  "SOW for this deal"
category: sales
version: 1.0.0
tags:
  - proposal
  - pricing
  - roi
  - sow
  - deal
---

# Proposal Generator

Generate comprehensive sales proposals with executive summary, solution overview, pricing and packaging, implementation timeline, ROI analysis, and terms.

## When to Use

- Creating a formal proposal after a discovery and demo cycle
- Drafting a statement of work (SOW) for a services engagement
- Building a pricing proposal with multiple tier options
- Generating an ROI analysis to justify the investment
- Preparing a renewal or expansion proposal for existing customers

## Workflow

### Step 1: Gather Proposal Inputs

Collect from the user:

1. **Prospect** -- Company name, contact, industry, size
2. **Solution** -- Products, features, or services being proposed
3. **Pain points** -- Problems this proposal addresses (from discovery)
4. **Requirements** -- Specific needs the prospect has expressed
5. **Pricing** -- Pricing model, amounts, discounts, payment terms
6. **Timeline** -- Implementation schedule, go-live target
7. **Competitive context** -- Who else is being evaluated
8. **Decision criteria** -- What matters most to the buyer
9. **Stakeholders** -- Who will read and approve this proposal
10. **Prior conversations** -- Key points from discovery and demo calls

### Step 2: Structure the Proposal

Standard proposal sections:

1. **Cover page** -- Prospect name, your company, date, contact info
2. **Executive summary** -- 1-page overview of the opportunity and solution
3. **Understanding of needs** -- Demonstrate you listened during discovery
4. **Proposed solution** -- What you're recommending and why
5. **Implementation plan** -- Phases, timeline, milestones, responsibilities
6. **Investment** -- Pricing, packaging, payment terms
7. **ROI analysis** -- Quantified business case for the investment
8. **Team and support** -- Who will work with them, support model
9. **Customer references** -- Relevant case studies and testimonials
10. **Terms and conditions** -- Legal and contractual terms
11. **Next steps** -- Clear path to signing

### Step 3: Write the Executive Summary

The most important page -- many decision makers read only this:

- **Paragraph 1:** Acknowledge their situation and challenges (show you understand)
- **Paragraph 2:** Summarize the proposed solution and key benefits
- **Paragraph 3:** Quantify the expected outcome (ROI, time savings, risk reduction)
- **Paragraph 4:** State the investment and recommended next step

Keep it to one page. Use their language, not product jargon.

### Step 4: Build the Solution Section

Map your solution to their requirements:

| Their Need | Our Solution | Expected Outcome |
|---|---|---|
| [requirement 1] | [product/feature] | [measurable result] |
| [requirement 2] | [product/feature] | [measurable result] |
| [requirement 3] | [product/feature] | [measurable result] |

Include only features and capabilities discussed during the sales process. Don't pad with irrelevant product descriptions.

### Step 5: Create the Pricing Section

Present pricing clearly:

**Option-based pricing (recommended):**

| Component | Option A: Essential | Option B: Professional | Option C: Enterprise |
|---|---|---|---|
| [product/service] | [scope] | [scope] | [scope] |
| [feature tier] | [included/excluded] | [included] | [included] |
| **Annual investment** | **$X** | **$X** | **$X** |

Include:
- One-time fees vs. recurring fees
- Payment terms and billing schedule
- Discount rationale (if applicable)
- What's included in the price (support, training, etc.)
- Valid-until date for the pricing

### Step 6: Build the ROI Analysis

Quantify the business case:

```
Current Cost of Problem:
  [Pain point 1]: $X/year (labor, tools, opportunity cost)
  [Pain point 2]: $X/year
  Total annual cost of status quo: $X

Proposed Investment:
  Year 1 (includes implementation): $X
  Ongoing annual: $X

Projected Savings / Value:
  [Benefit 1]: $X/year
  [Benefit 2]: $X/year
  Total annual value: $X

ROI: (Total value - Investment) / Investment = X%
Payback period: X months
3-year NPV: $X
```

### Step 7: Define the Implementation Plan

Outline the path from signature to value:

| Phase | Activities | Duration | Milestone |
|---|---|---|---|
| Phase 1: Setup | Account config, integrations | Weeks 1-2 | Environment ready |
| Phase 2: Pilot | Team onboarding, initial use | Weeks 3-4 | Pilot complete |
| Phase 3: Rollout | Full deployment, training | Weeks 5-8 | Go-live |
| Phase 4: Optimize | Review, refine, expand | Weeks 9-12 | Value realized |

## Output Format

```markdown
# Proposal: [Solution] for [Company Name]
**Prepared for:** [contact name, title]
**Prepared by:** [your name, title]
**Date:** [date]
**Valid through:** [date]

---

## Executive Summary
[1-page summary: situation, solution, value, investment, next step]

## Understanding Your Needs
[2-3 paragraphs demonstrating understanding of their challenges]

### Key Challenges
1. [Challenge with business impact]
2. [Challenge with business impact]
3. [Challenge with business impact]

## Proposed Solution

### Solution Overview
[Description of what you're proposing]

### Solution-to-Needs Mapping
| Your Need | Our Solution | Expected Outcome |
|---|---|---|---|
| [need] | [solution] | [outcome] |

### Key Capabilities
[3-5 most relevant capabilities with brief descriptions]

## Implementation Plan
[Phase table with timeline, activities, milestones]

### Roles and Responsibilities
| Activity | Your Team | Our Team |
|---|---|---|
| [activity] | [role] | [role] |

## Investment

### Pricing Summary
[Option-based pricing table]

### Payment Terms
[Billing schedule, payment terms, discount conditions]

### What's Included
[List of included items: support, training, updates, etc.]

## Return on Investment
[ROI calculation with inputs, savings, payback period]

## About [Your Company]
[Brief company overview, relevant expertise, support model]

## Customer References
### [Customer Name] -- [Industry]
- **Challenge:** [similar to prospect's]
- **Solution:** [what was implemented]
- **Results:** [quantified outcomes]

## Terms and Conditions
[Standard terms or link to full T&Cs]

## Next Steps
1. [Review proposal and gather feedback] -- By [date]
2. [Address questions in a follow-up call] -- [date]
3. [Finalize terms and execute agreement] -- By [date]
4. [Kick off implementation] -- [date]

---

**Questions?** Contact [name] at [email] or [phone]
```

## Examples

### Example 1: SaaS Platform Proposal

**Input:** "Generate a proposal for DataCorp (500 employees, fintech). They need our analytics platform for their compliance team. 3-year deal, ~$120K/year. Main pain is manual reporting taking 40 hours/month."

**Output:** Full proposal with executive summary emphasizing compliance automation, 3-tier pricing (Essential $90K, Professional $120K, Enterprise $160K), ROI showing 480 hours/year saved at loaded cost, 12-week implementation plan, fintech customer reference.

### Example 2: Services SOW

**Input:** "Create a SOW for a 6-month implementation project. Client is a healthcare company. Fixed fee $250K. Includes data migration, integration, training."

**Output:** SOW with phased delivery (migration, integration, UAT, training, go-live), milestone-based payment schedule, RACI matrix, assumptions and exclusions, change order process, acceptance criteria.

## Best Practices

1. **Lead with their problem, not your product.** The executive summary should feel like a mirror of their situation, not a brochure.
2. **Offer pricing options.** Three options (good/better/best) give the buyer control and anchor the middle option as the natural choice.
3. **Quantify everything.** Vague promises don't close deals. "$400K in annual savings with 6-month payback" closes deals.
4. **Include an expiration date.** Create urgency by making the pricing valid for 30-60 days.
5. **Map solution to stated needs.** Don't describe features the prospect never asked about. Show you listened.
6. **Make next steps concrete.** "Let us know your thoughts" is weak. "Review by March 15, follow-up call March 17, target signing March 24" is strong.
7. **Keep it scannable.** Use tables, headers, and bullets. Executives skim proposals -- make key points impossible to miss.
8. **Send a walkthrough video.** Don't just email the proposal -- record a 5-minute video walking through the key sections and send it alongside the document.
