---
name: design-handoff
description: |
  Generate developer handoff specs from a design. Use when a design is ready for engineering and needs a spec sheet covering layout, design tokens, component props, interaction states, responsive breakpoints, edge cases, and animation details.
  Trigger phrases: "design handoff", "dev handoff", "spec for engineering", "developer spec",
  "handoff document", "implementation spec", "design to code", "engineering spec",
  "component spec", "build spec for this design"
---

# Design Handoff Spec Generator

Generate comprehensive developer handoff specifications from designs. Cover layout structure, design tokens, component props, interaction states, responsive behavior, edge cases, and animations.

## Workflow

### Step 1: Identify What Needs Speccing

Clarify the scope:

| Scope | What to Document |
|-------|-----------------|
| **Single component** | Props, states, tokens, accessibility |
| **Screen/page** | Layout, component composition, data flow, responsive |
| **User flow** | Screen transitions, state management, error handling |
| **Design system addition** | Naming, variants, API, usage guidelines |

### Step 2: Document Layout and Structure

```
### Layout Specification

**Container**: [Max-width, padding, alignment]
**Grid**: [Columns, gutter, breakpoint behavior]

#### Component Tree
```
Page
  +-- Header
  |     +-- Logo
  |     +-- Navigation
  |     +-- UserMenu
  +-- Main
  |     +-- SectionTitle
  |     +-- CardGrid
  |     |     +-- Card (repeated)
  |     |           +-- CardImage
  |     |           +-- CardTitle
  |     |           +-- CardMeta
  |     +-- Pagination
  +-- Footer
```

#### Spacing
| Between | Value | Token |
|---------|-------|-------|
| Header and Main | 32px | space-8 |
| Section title and cards | 24px | space-6 |
| Cards (horizontal) | 16px | space-4 |
| Cards (vertical) | 16px | space-4 |
```

### Step 3: Specify Design Tokens

Document all tokens used, organized by category:

- **Colors**: Map each usage (background, text, actions, borders) to token names and hex values
- **Typography**: Font family, size, weight, and line height for each text level, mapped to tokens
- **Dimensions**: Border radius, shadows, input heights, and other dimensional values mapped to tokens
```

### Step 4: Define Component Props and States

For each component:

```
### Component: [Name]

#### Props
| Prop | Type | Default | Required | Description |
|------|------|---------|----------|-------------|
| title | string | - | Yes | Card heading text |
| description | string | - | No | Optional body text |
| variant | 'default' | 'featured' | 'default' | No | Visual variant |
| onClick | () => void | - | No | Click handler |
| disabled | boolean | false | No | Disabled state |

#### States
| State | Visual Change | Trigger |
|-------|--------------|---------|
| Default | [Description] | Initial |
| Hover | Background darkens, cursor pointer | Mouse enter |
| Active/Pressed | Scale 0.98, shadow reduces | Mouse down |
| Focus | 2px ring, offset 2px, color-action-primary | Tab focus |
| Disabled | Opacity 0.5, cursor not-allowed | disabled=true |
| Loading | Skeleton placeholder | Data fetching |
| Error | Red border, error message below | Validation failure |
| Empty | Illustration + CTA | No data |
```

### Step 5: Specify Responsive Behavior

```
### Responsive Breakpoints

| Breakpoint | Width | Layout Change |
|-----------|-------|--------------|
| Mobile | < 640px | Single column, stacked layout |
| Tablet | 640-1024px | Two-column grid |
| Desktop | 1024-1280px | Three-column grid |
| Wide | > 1280px | Max-width container, centered |

#### Mobile-Specific Changes
- Navigation collapses to hamburger menu
- Cards stack vertically with full width
- Touch targets minimum 44x44px
- Font sizes scale down: heading 20px, body 14px

#### Component Behavior by Breakpoint
| Component | Mobile | Tablet | Desktop |
|-----------|--------|--------|---------|
| CardGrid | 1 col | 2 col | 3 col |
| Navigation | Hamburger | Horizontal | Horizontal |
| Sidebar | Hidden, drawer | Collapsed | Visible |
```

### Step 6: Document Interactions and Animations

```
### Interactions

#### [Interaction Name]
- **Trigger**: [User action]
- **Animation**: [Property], [Duration], [Easing]
- **Result**: [End state]

Example:
- **Trigger**: User clicks "Add to cart" button
- **Animation**: Button text cross-fades to checkmark, 200ms, ease-out
- **Result**: Button shows "Added" state for 2s, then reverts

#### Transitions
| Element | Property | Duration | Easing | Trigger |
|---------|----------|----------|--------|---------|
| Card hover | background-color | 150ms | ease-in-out | Mouse enter |
| Modal open | opacity + transform | 200ms | ease-out | Button click |
| Modal close | opacity + transform | 150ms | ease-in | Close/escape |
| Toast | translateY | 300ms | spring(1, 80, 10) | Programmatic |
```

### Step 7: Compile the Handoff Document

```
## Design Handoff: [Feature/Page Name]
Designer: [Name] | Date: [Date] | Figma: [Link]

### Overview
[1-2 sentences: what this is and what it does]

### Layout and Structure
[From Step 2]

### Design Tokens
[From Step 3]

### Components
[From Step 4]

### Responsive Behavior
[From Step 5]

### Interactions and Animations
[From Step 6]

### Edge Cases, Accessibility, and Open Questions
[Edge cases, a11y requirements, and questions for engineering]
```

## Examples

### Example 1: New Page
**User**: "Create a handoff spec for this settings page design."
**Response**: Document the page layout, navigation structure, form components with all states, validation behavior, save/cancel flow, responsive breakpoints, and error handling for each settings section.

### Example 2: Component
**User**: "Spec out this new notification component."
**Response**: Define props (type, message, action, dismissable), all visual states (info, success, warning, error), animation (slide-in, auto-dismiss timer), stacking behavior (max 3, queue after), and accessibility (role=alert, aria-live=assertive).

### Example 3: Flow
**User**: "Handoff spec for the checkout flow."
**Response**: Document each step (cart review, shipping, payment, confirmation), transition between steps, validation at each stage, error handling (payment failure, out of stock), loading states during payment processing, and the confirmation/receipt screen.

## Best Practices

1. **Link to the source.** Always include the Figma (or equivalent) link. The spec supplements the design; it does not replace it.
2. **Spec the invisible states.** Loading, empty, error, and disabled states are often missed in mockups but critical for implementation.
3. **Use tokens, not raw values.** Reference design system tokens instead of hex codes and pixel values. This makes the implementation maintainable.
4. **Be explicit about behavior.** "The modal closes" is ambiguous. "The modal fades out over 150ms and focus returns to the trigger button" is implementable.
5. **Include real content examples.** Spec with realistic data: long names, empty fields, truncated text. Specs using "Lorem ipsum" miss layout-breaking edge cases.
6. **Note what is not in the mockup.** If the mockup shows the happy path, explicitly list the states the engineer needs to build that are not designed yet.
7. **Review with engineering before finalizing.** A handoff is a collaboration. Engineers often spot missing specs, impossible interactions, or simpler alternatives.
8. **Version the spec.** When designs change after handoff, update the spec and note what changed so engineers know what to revisit.
