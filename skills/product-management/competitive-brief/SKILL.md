---
name: competitive-brief
description: |
  Create a competitive analysis brief for one or more competitors or a feature area. Use when informing product strategy or feature prioritization, building sales battle cards, prepping board or investor materials, or deciding where to differentiate vs. match.
  Trigger phrases: "competitive analysis", "competitor comparison", "how do we compare to",
  "battle card for", "competitive landscape", "what is X doing", "feature comparison",
  "competitive brief on", "analyze our competitors", "positioning vs"
---

# Competitive Analysis Brief

Create structured competitive analysis briefs that inform product strategy, sales positioning, and executive decision-making. Compare features, pricing, positioning, strengths, and weaknesses.

## Workflow

### Step 1: Scope the Analysis

Clarify before starting:

1. **Competitors**: Which specific companies or products? Limit to 2-4 for depth.
2. **Dimensions**: Features, pricing, positioning, GTM, or all of the above?
3. **Audience**: Sales team (battle card), exec team (strategic), or product team (tactical)?
4. **Your product**: What is your current positioning and key differentiators?

If the user provides a competitor name without context, ask: "What dimension matters most right now -- are you trying to win deals against them, decide what to build next, or understand their strategy?"

### Step 2: Gather Intelligence

For each competitor, collect across these categories:

| Category | What to Capture |
|----------|----------------|
| **Product** | Core features, recent launches, platform/integrations, UX approach |
| **Positioning** | Tagline, target persona, key messaging, value prop |
| **Pricing** | Model (per-seat, usage, flat), tiers, published pricing, free tier |
| **GTM** | Sales motion (PLG, sales-led, hybrid), channels, partnerships |
| **Strengths** | What they do better than you or the market |
| **Weaknesses** | Where they fall short, common complaints, gaps |
| **Trajectory** | Funding, hiring patterns, recent announcements, strategic direction |

Sources to check: product pages, pricing pages, changelog/release notes, G2/Capterra reviews, job postings, press releases, analyst reports.

### Step 3: Build the Comparison

#### Feature Matrix

| Feature | Your Product | Competitor A | Competitor B |
|---------|-------------|-------------|-------------|
| [Feature 1] | Full | Partial | None |
| [Feature 2] | Partial | Full | Full |
| [Feature 3] | None | Full | Partial |

Use: Full / Partial / Beta / None / Unknown. Add brief notes for nuance.

#### Positioning Map

Place competitors on two axes most relevant to the market:

```
                    Enterprise-grade
                         |
           [Comp B]      |      [You]
                         |
  Simple ----------------+---------------- Powerful
                         |
           [Comp C]      |      [Comp A]
                         |
                    SMB-focused
```

Choose axes that reveal strategic gaps, not ones where everyone clusters.

#### Pricing Comparison

| | Your Product | Competitor A | Competitor B |
|---|---|---|---|
| **Free tier** | Yes/No | Yes/No | Yes/No |
| **Entry price** | $/mo | $/mo | $/mo |
| **Mid-tier** | $/mo | $/mo | $/mo |
| **Enterprise** | Custom | Custom | Custom |
| **Model** | Per-seat | Usage | Flat |

### Step 4: Derive Insights

For each competitor, write:

```
### [Competitor Name]

**In one sentence**: [What they are and who they serve]

**Where they win**: [1-2 specific areas where they outperform you]

**Where they lose**: [1-2 specific areas where they fall short]

**Their bet**: [The strategic direction they are pursuing]

**Your response**: [What you should do about it -- match, differentiate, or ignore]
```

### Step 5: Compile the Brief

```
## Competitive Analysis: [Topic/Area]
Date: [Date] | Author: [Name]

### Executive Summary
[3-5 sentences: market landscape, your position, key takeaway]

### Competitor Profiles
[One section per competitor]

### Feature Comparison
[Matrix]

### Positioning Map
[2x2 or narrative]

### Pricing Landscape
[Comparison table]

### Strategic Implications
1. [Where to differentiate]
2. [Where to match / reach parity]
3. [Where to ignore]

### Recommendations
- [Action 1]: [Rationale]
- [Action 2]: [Rationale]
- [Action 3]: [Rationale]
```

## Output Variants

**For sales teams (battle card)**:
- Lead with objection handling and win/loss talking points
- Include "When they say X, we say Y" scripts
- Keep to one page per competitor

**For executives**:
- Lead with strategic implications and market dynamics
- Include market share estimates and trajectory
- Focus on where to invest vs. divest

**For product teams**:
- Lead with feature gaps and parity requirements
- Include user experience comparisons
- Map to roadmap decisions

## Examples

### Example 1: Direct Competitor
**User**: "Create a competitive brief on Notion vs. our wiki product."
**Response**: Compare along documentation, collaboration, integrations, pricing, and enterprise readiness. Highlight where Notion's flexibility is a strength (customization) and weakness (lack of structure for large teams).

### Example 2: Feature Area
**User**: "How does our AI feature compare to competitors?"
**Response**: Build a feature matrix of AI capabilities across 3-4 competitors. Note which are shipping AI as core vs. add-on, pricing implications, and user reception from review sites.

### Example 3: Market Entry
**User**: "We're entering the analytics space. Who are we up against?"
**Response**: Map the competitive landscape by segment (enterprise vs. SMB, technical vs. business user). Identify the most and least crowded positions. Recommend a positioning angle.

## Best Practices

1. **Be specific, not generic.** "Their search is faster" is useless. "Their search returns results in <200ms with typo tolerance; ours takes 1-2s without" is actionable.
2. **Separate fact from opinion.** Label what is verified (pricing page, product demo) vs. inferred (strategy, roadmap).
3. **Update regularly.** Competitive landscapes shift. Note the date of analysis and flag areas likely to change.
4. **Include your weaknesses.** The brief loses credibility if it only highlights where you win. Honest assessment drives better strategy.
5. **Focus on what matters to customers.** Competitors may have 50 features you lack, but only 3 matter to your buyers.
6. **Check G2 and Capterra reviews.** Real user complaints reveal weaknesses that marketing hides.
7. **Watch their job postings.** Hiring patterns reveal strategic direction 6-12 months before product launches.
8. **Talk to churned customers.** Users who left you for a competitor (or vice versa) are the best source of competitive insight.
