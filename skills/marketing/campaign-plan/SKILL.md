---
name: Campaign Plan
description: >
  Generate a full campaign brief with objectives, audience, messaging,
  channel strategy, content calendar, and success metrics.
  Trigger phrases: "plan a campaign", "campaign brief", "launch plan",
  "create a marketing campaign", "campaign strategy",
  "build a campaign plan", "product launch campaign"
category: marketing
version: 1.0.0
tags:
  - campaign
  - strategy
  - planning
  - launch
  - content-calendar
---

# Campaign Plan

Generate a comprehensive campaign brief covering objectives, target audience, messaging framework, channel strategy, week-by-week content calendar, budget allocation, and success metrics.

## When to Use

- Planning a product launch, feature release, or brand awareness push
- Building a lead-generation or demand-gen campaign from scratch
- Creating a structured brief for agency or team handoff
- Preparing quarterly or seasonal marketing initiatives
- Coordinating multi-channel campaigns that need a single source of truth

## Workflow

### Step 1: Define Campaign Parameters

Gather the following from the user:

1. **Campaign goal** -- What outcome matters most? (awareness, leads, activation, retention, revenue)
2. **Product or offer** -- What is being promoted?
3. **Target audience** -- Who are we reaching? (demographics, firmographics, pain points)
4. **Timeline** -- Start and end dates, key milestones
5. **Budget** -- Total budget or budget range; any channel constraints
6. **Competitive context** -- What else is in market? Any differentiation to emphasize?
7. **Existing assets** -- What content, creative, or data already exists?

### Step 2: Build the Messaging Framework

Construct a messaging hierarchy:

1. **Campaign theme / big idea** -- The unifying concept that ties everything together
2. **Primary message** -- The single most important thing the audience should remember
3. **Supporting messages** (3-5) -- Proof points, benefits, or features that ladder up
4. **Proof points** -- Data, testimonials, case studies that back the claims
5. **CTAs by funnel stage** -- Awareness CTA, consideration CTA, decision CTA

### Step 3: Select and Prioritize Channels

Map channels to audience behavior and campaign goals:

| Channel | Role in Campaign | Content Type | Frequency |
|---|---|---|---|
| Organic social | Awareness, engagement | Posts, stories, carousels | Daily-3x/week |
| Paid social | Reach, targeting | Ads, promoted posts | Continuous |
| Email | Nurture, conversion | Sequences, newsletters | 2-3x/week |
| Blog / SEO | Discovery, education | Articles, guides | Weekly |
| Webinars / events | Engagement, qualification | Live sessions | 1-2 per campaign |
| PR / media | Credibility, reach | Press releases, pitches | At launch |
| Paid search | Intent capture | Search ads | Continuous |
| Partner / co-marketing | Extended reach | Joint content | As arranged |

### Step 4: Create the Content Calendar

Build a week-by-week plan with specific deliverables:

- Map content to funnel stages (TOFU, MOFU, BOFU)
- Assign owners and due dates for each asset
- Note dependencies between pieces
- Include content repurposing strategy (blog -> social -> email -> etc.)
- Plan for pre-launch tease, launch, and post-launch sustain phases

### Step 5: Define Success Metrics

Set measurable KPIs for each objective:

| Objective | Primary KPI | Target | Measurement Tool |
|---|---|---|---|
| Awareness | Impressions, reach | [target] | Analytics, social |
| Engagement | CTR, engagement rate | [target] | Social, email |
| Leads | MQLs generated | [target] | CRM, forms |
| Pipeline | SQLs, pipeline value | [target] | CRM |
| Revenue | Closed-won, ROI | [target] | CRM, finance |

### Step 6: Compile the Brief

Assemble all elements into the final campaign brief document.

## Output Format

```markdown
# Campaign Brief: [Campaign Name]

## Executive Summary
[2-3 sentences: what, why, when, expected impact]

## Objectives
1. **Primary:** [objective + measurable target]
2. **Secondary:** [objective + measurable target]
3. **Tertiary:** [objective + measurable target]

## Target Audience
### Primary Audience
- **Who:** [description]
- **Pain points:** [list]
- **Where they are:** [channels, communities]
- **What moves them:** [motivations, triggers]

### Secondary Audience
[Same structure]

## Messaging Framework
### Campaign Theme
[Big idea in one sentence]

### Key Messages
1. **Primary:** [message]
2. **Supporting:** [message]
3. **Supporting:** [message]

### Proof Points
- [data point or testimonial]
- [data point or testimonial]

## Channel Strategy
[Channel table with role, content type, frequency, budget allocation %]

## Content Calendar
### Pre-Launch (Weeks 1-2)
| Date | Channel | Content | Owner | Status |
|---|---|---|---|---|
| [date] | [channel] | [deliverable] | [name] | [status] |

### Launch (Week 3)
[Same table format]

### Post-Launch / Sustain (Weeks 4-8)
[Same table format]

## Budget Allocation
| Category | Amount | % of Total |
|---|---|---|
| Paid media | $X | X% |
| Content production | $X | X% |
| Events | $X | X% |
| Tools / tech | $X | X% |
| **Total** | **$X** | **100%** |

## Success Metrics & Measurement
[KPI table with targets, measurement frequency, and tools]

## Risks & Mitigations
| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| [risk] | H/M/L | H/M/L | [plan] |

## Timeline & Milestones
[Key dates: briefing, asset deadlines, launch, reviews, wrap-up]

## Appendix
- Brand guidelines reference
- Competitive context
- Historical campaign performance
```

## Examples

### Example 1: SaaS Product Launch

**Input:** "Plan a 6-week campaign for our new AI-powered analytics feature targeting mid-market CFOs. Budget is $50K. Goal is 200 demo requests."

**Output:** Full brief with CFO-specific messaging about time savings and accuracy, LinkedIn and email as primary channels, a webinar as the anchor event, and weekly content cadence.

### Example 2: Brand Awareness Campaign

**Input:** "We're a fintech startup entering the SMB market. Plan a Q3 awareness campaign. No budget yet -- help us figure out what we need."

**Output:** Brief with budget recommendations by tier ($25K / $50K / $100K), channel priorities for SMB reach, and content themes around financial empowerment.

## Best Practices

1. **Start with the objective, not the channels.** Channels are tactics -- let the goal dictate the strategy.
2. **Be specific on audience.** "Small business owners" is too broad. "E-commerce founders with $1-5M revenue struggling with inventory forecasting" is actionable.
3. **Build in measurement checkpoints.** Don't wait until the campaign ends to evaluate -- plan weekly or bi-weekly reviews.
4. **Account for content production time.** A 6-week campaign with 20 assets needs production to start well before launch.
5. **Plan the post-launch phase.** Most campaigns die after launch week. Plan sustain content to extend impact.
6. **Include a repurposing strategy.** Every long-form piece should become 5-10 derivative assets across channels.
7. **Budget for testing.** Allocate 10-15% of paid budget for A/B testing creative and targeting in week one.
8. **Document assumptions.** State what you're assuming about audience size, conversion rates, and competitive activity so stakeholders can challenge them.
