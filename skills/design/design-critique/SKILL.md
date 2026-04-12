---
name: design-critique
description: |
  Get structured design feedback on usability, hierarchy, and consistency. Trigger with "review this design", "critique this mockup", "what do you think of this screen?", or when sharing a Figma link or screenshot for feedback at any stage from exploration to final review.
  Trigger phrases: "review this design", "design critique", "critique this mockup",
  "feedback on this UI", "what do you think of this screen", "design review",
  "is this design good", "improve this design", "design feedback", "UX review"
---

# Design Critique

Provide structured, actionable design feedback covering usability, visual hierarchy, consistency, and user experience. Calibrate depth and tone to the design stage.

## Workflow

### Step 1: Understand the Context

Before critiquing, clarify:

1. **Design stage**: Exploration, wireframe, high-fidelity, or final review?
2. **Target user**: Who is this designed for?
3. **Goal of the screen/flow**: What should the user accomplish?
4. **Specific concerns**: Any areas the designer wants focused feedback on?
5. **Constraints**: Brand guidelines, technical limitations, design system in use?

Adjust feedback depth to the stage:
- **Exploration**: Focus on concept and approach, not pixels
- **Wireframe**: Focus on layout, flow, and information architecture
- **High-fidelity**: Focus on visual design, micro-interactions, edge cases
- **Final review**: Focus on polish, consistency, and production readiness

### Step 2: Evaluate Across Dimensions

#### Usability
- Can the user accomplish their primary task without confusion?
- Is the most important action the most prominent?
- Are there unnecessary steps or friction points?
- What happens on error, empty state, or edge case?
- Is the flow recoverable (can users go back, undo, correct mistakes)?

#### Visual Hierarchy
- Where does the eye go first? Is that the right place?
- Are primary, secondary, and tertiary actions visually distinct?
- Is there enough contrast between elements at different hierarchy levels?
- Does the layout guide the user through a logical sequence?
- Is there too much competing for attention?

#### Consistency
- Do similar elements look and behave the same way?
- Does this follow the design system or established patterns?
- Are spacing, typography, and color usage consistent with the rest of the product?
- Would a user who knows the rest of the product recognize this as part of it?

#### Content and Copy
- Is the language clear and concise?
- Do labels, buttons, and headings communicate what they do?
- Is there jargon the user might not understand?
- Are error messages helpful and actionable?

#### Edge Cases
- What happens with no data? Too much data?
- What about very long text, long names, or international content?
- How does this work on mobile, small screens, or with touch input?
- What about first-time vs. returning users?

### Step 3: Structure the Feedback

Organize feedback by priority:

```
### Design Critique: [Screen/Flow Name]
Reviewed: [Date] | Stage: [Exploration/Wireframe/Hi-Fi/Final]

#### What Works Well
- [Positive 1]: [Why it is effective]
- [Positive 2]: [Why it is effective]

#### Critical Issues (Must Fix)
1. **[Issue]**: [What is wrong and why]
   - **Impact**: [How this affects the user]
   - **Suggestion**: [Specific recommendation]

2. **[Issue]**: [What is wrong and why]
   - **Impact**: [How this affects the user]
   - **Suggestion**: [Specific recommendation]

#### Improvements (Should Consider)
1. **[Issue]**: [What could be better]
   - **Suggestion**: [Recommendation]

2. **[Issue]**: [What could be better]
   - **Suggestion**: [Recommendation]

#### Minor Polish (Nice to Have)
- [Observation]: [Suggestion]
- [Observation]: [Suggestion]

#### Questions
- [Question about intent, constraint, or trade-off]
```

### Step 4: Provide Actionable Suggestions

For each piece of feedback:

- **Be specific.** "The CTA is not prominent enough" is vague. "The primary CTA blends with secondary buttons because it uses the same fill color at the same size. Try using a larger size and the brand accent color to differentiate."
- **Explain the why.** Connect feedback to user impact, not personal preference.
- **Suggest, do not dictate.** Offer a direction, not the only solution.
- **Reference patterns.** Point to existing patterns in the product or industry standards.

## Feedback Frameworks

### The "I Like, I Wish, What If" Method
- **I like**: What is working and should be preserved
- **I wish**: What could be improved
- **What if**: Alternative approaches worth exploring

### The Nielsen Heuristics Lens
When a systematic evaluation is needed, check against:
1. Visibility of system status
2. Match between system and real world
3. User control and freedom
4. Consistency and standards
5. Error prevention
6. Recognition over recall
7. Flexibility and efficiency of use
8. Aesthetic and minimalist design
9. Help users recognize, diagnose, and recover from errors
10. Help and documentation

## Examples

### Example 1: Landing Page
**User**: "Review this landing page mockup."
**Response**: Evaluate the visual hierarchy (is the value prop clear above the fold?), CTA prominence (can you find the primary action in 3 seconds?), content flow (does the page answer who, what, why, how in order?), and trust signals (social proof, security, credibility).

### Example 2: Form Design
**User**: "Critique this multi-step form."
**Response**: Check step count (can any be combined?), progress indication (does the user know where they are?), validation approach (inline vs. on-submit), error recovery (can users go back without losing data?), and field labeling (visible labels, not placeholders only).

### Example 3: Dashboard
**User**: "Feedback on this analytics dashboard."
**Response**: Assess information density (is it overwhelming or just right?), hierarchy (what is the most important metric and is it prominent?), scannability (can users get the key message in 5 seconds?), and actionability (can users act on what they see?).

## Best Practices

1. **Start with what works.** Acknowledging strengths builds trust and helps the designer understand what to preserve. Feedback that is only negative is demoralizing and less effective.
2. **Separate opinion from principle.** "I don't like blue" is preference. "Blue on blue creates a contrast ratio below 3:1" is a design principle. Lead with principles.
3. **Ask before assuming.** If something looks intentional but problematic, ask about the reasoning before suggesting a change. There may be a constraint you do not know about.
4. **Prioritize feedback.** Not everything is equally important. Label feedback as critical, important, or nice-to-have so the designer knows where to focus.
5. **Critique the design, not the designer.** Say "the layout creates visual competition between elements" not "you made the layout too busy."
6. **Consider the full flow.** A screen that looks odd in isolation may make sense in context. Ask to see the surrounding screens before flagging inconsistencies.
7. **Test your assumptions.** If you think something will confuse users, frame it as a hypothesis: "Users might not notice the secondary action because..." This invites discussion rather than defensiveness.
8. **Follow up.** Good critique leads to iteration. Offer to review the next version to close the feedback loop.
