---
name: Email Sequence
description: >
  Design multi-email sequences with full copy, timing, branching logic,
  exit conditions, and performance benchmarks.
  Trigger phrases: "build an email sequence", "create a drip campaign",
  "design an onboarding flow", "nurture sequence",
  "re-engagement emails", "win-back campaign",
  "email automation flow"
category: marketing
version: 1.0.0
tags:
  - email
  - automation
  - sequences
  - nurture
  - onboarding
  - drip
---

# Email Sequence

Design and draft multi-email sequences with full copy, timing, subject lines, branching logic, exit conditions, and performance benchmarks. Covers onboarding, nurture, re-engagement, win-back, and product launch flows.

## When to Use

- Building onboarding email sequences for new users or customers
- Creating lead nurture flows for marketing-qualified leads
- Designing re-engagement campaigns for dormant users
- Planning win-back sequences for churned customers
- Building product launch or feature announcement drip campaigns
- Setting up post-purchase or post-event follow-up sequences

## Workflow

### Step 1: Define Sequence Parameters

Gather from the user:

1. **Sequence type** -- Onboarding, nurture, re-engagement, win-back, launch, post-purchase
2. **Entry trigger** -- What action puts someone into this sequence?
3. **Audience** -- Who enters? What do they know/want at entry?
4. **Goal** -- What should the recipient do by the end?
5. **Number of emails** -- Typical ranges by type:
   - Onboarding: 5-7 emails over 14-21 days
   - Nurture: 6-10 emails over 30-60 days
   - Re-engagement: 3-5 emails over 14-21 days
   - Win-back: 3-4 emails over 21-30 days
6. **Exit conditions** -- What removes someone from the sequence?
7. **Brand voice** -- Tone and style guidelines
8. **Available assets** -- Content, case studies, demos to reference

### Step 2: Map the Sequence Architecture

Design the flow before writing any copy:

1. **Define the narrative arc** -- What emotional journey does the recipient go through?
2. **Assign each email a single job:**
   - Email 1: Welcome / set expectations
   - Email 2: Quick win / value delivery
   - Email 3: Education / deeper value
   - Email 4: Social proof / credibility
   - Email 5: Overcome objection
   - Email 6: Create urgency / final CTA
3. **Set timing between emails:**
   - Day 0: Trigger event
   - Day 1: Welcome
   - Day 3: Quick win
   - Day 5: Education
   - Day 8: Social proof
   - Day 12: Objection handling
   - Day 15: Final push
4. **Plan branching logic:**
   - If opened but didn't click -> send variant
   - If clicked but didn't convert -> send deeper content
   - If converted -> exit sequence, enter next
   - If no engagement after 3 emails -> reduce frequency

### Step 3: Write Each Email

For every email in the sequence, produce:

- **Subject line** (3 options with character counts)
- **Preview text** (90 characters)
- **Body copy** (150-300 words, mobile-friendly)
- **CTA** (button text and link destination)
- **Send timing** (day and time relative to trigger)
- **Conditional notes** (any branching logic for this email)

### Step 4: Define Exit and Suppression Rules

Document when and why someone leaves:

| Exit Condition | Action |
|---|---|
| Completes desired action | Move to next sequence or tag |
| Unsubscribes | Remove and suppress |
| Hard bounce | Remove from sequence |
| No opens after N emails | Move to re-engagement or suppress |
| Replies with objection | Route to sales / manual follow-up |

### Step 5: Set Benchmarks

Provide expected performance ranges:

| Metric | Good | Great | Action if Below |
|---|---|---|---|
| Open rate | 25-35% | 35%+ | Test subject lines |
| Click rate | 3-5% | 5%+ | Test CTA and content |
| Conversion rate | 1-3% | 3%+ | Review offer and landing page |
| Unsubscribe rate | <0.5% | <0.2% | Review frequency and relevance |

## Output Format

```markdown
# Email Sequence: [Sequence Name]

## Sequence Overview
- **Type:** [onboarding / nurture / re-engagement / win-back]
- **Entry trigger:** [event or action]
- **Total emails:** [N]
- **Duration:** [X days]
- **Goal:** [desired outcome]
- **Exit conditions:** [list]

## Sequence Map
[Visual flow: Email 1 (Day 0) -> Email 2 (Day 3) -> Branch -> ...]

---

## Email 1: [Job/Purpose]
**Send:** Day [X], [time recommendation]
**Subject lines:**
1. [Option A] (XX chars)
2. [Option B] (XX chars)
3. [Option C] (XX chars)

**Preview text:** [90 chars]

**Body:**
[Full email copy]

**CTA:** [Button text] -> [destination]

**Branch logic:** [If opened/clicked -> X. If not -> Y]

---

## Email 2: [Job/Purpose]
[Same structure]

---

[Continue for all emails]

---

## Branching Logic Summary
[Flowchart or table of all conditional paths]

## Performance Benchmarks
[Metrics table with targets and remediation actions]

## Implementation Notes
- **ESP setup:** [any platform-specific notes]
- **Personalization tokens:** [list of merge fields used]
- **Segmentation:** [any audience splits to configure]
- **Testing plan:** [A/B tests to run in first 2 weeks]
```

## Examples

### Example 1: SaaS Onboarding Sequence

**Input:** "Build a 7-email onboarding sequence for new trial users of our project management tool. Goal: get them to invite a teammate within 14 days."

**Output:** 7 emails over 14 days progressing from welcome -> first project setup -> template gallery -> invite prompt -> social proof -> advanced features -> trial expiring.

### Example 2: Win-Back Sequence

**Input:** "Create a 4-email win-back campaign for customers who cancelled in the last 90 days. We just launched a major update."

**Output:** 4 emails over 21 days: "We miss you + what's new" -> product update deep-dive -> customer success story -> limited-time return offer with deadline.

## Best Practices

1. **One job per email.** Don't try to educate, convert, and entertain in the same email. Pick one objective.
2. **Subject lines make or break.** Spend as much time on subject lines as on body copy. Always provide 3 options for testing.
3. **Respect timing.** Don't send daily for 2 weeks. Space emails based on the decision timeline of your audience.
4. **Plan the exit before the entry.** Know what success looks like and when to stop sending before you write a word.
5. **Use plain text style.** Heavily designed emails often perform worse than clean, text-forward emails in B2B.
6. **Personalize beyond first name.** Reference the trigger action, their company, their role, or their use case.
7. **Always include branching.** A linear sequence ignores engagement signals. Branch based on opens, clicks, and conversions.
8. **Test early.** A/B test subject lines on Email 1 in the first week. Apply learnings to the rest of the sequence.
9. **Write emails that stand alone.** Recipients may skip or miss emails. Each should make sense independently.
