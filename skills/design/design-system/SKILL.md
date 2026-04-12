---
name: design-system
description: |
  Audit, document, or extend your design system. Use when checking for naming inconsistencies or hardcoded values across components, writing documentation for a component's variants, states, and accessibility notes, or designing a new pattern that fits the existing system.
  Trigger phrases: "design system audit", "document this component", "design system review",
  "naming conventions", "add to design system", "component documentation",
  "design tokens", "pattern library", "extend the design system", "system consistency"
---

# Design System Management

Audit, document, and extend design systems. Ensure naming consistency, comprehensive component documentation, and patterns that scale.

## Workflow

### Step 1: Determine the Task

| Task Type | Approach |
|-----------|----------|
| **Audit** | Review existing system for inconsistencies, gaps, and technical debt |
| **Document** | Write or improve documentation for existing components |
| **Extend** | Design a new component or pattern that fits the system |
| **Refactor** | Rename, restructure, or consolidate existing patterns |

### Step 2: Audit the System (if auditing)

Check each layer:

#### Token Audit
```
### Token Consistency Check

#### Colors
- [ ] Named semantically (color-text-primary, not color-gray-900)
- [ ] No hardcoded hex values in components
- [ ] Dark mode / theme-aware tokens exist
- [ ] Consistent naming pattern (color-{usage}-{variant})

#### Typography
- [ ] Type scale follows a consistent ratio
- [ ] No orphan font sizes outside the scale
- [ ] Font weights are tokenized (not raw 400, 600)
- [ ] Line heights are paired with font sizes

#### Spacing
- [ ] Spacing scale is consistent (4px base, 8px increments, etc.)
- [ ] No arbitrary spacing values in components
- [ ] Spacing tokens used for margin and padding

#### Shadows, Radii, Borders
- [ ] Consistent elevation system (shadow-sm, shadow-md, shadow-lg)
- [ ] Border radius values are tokenized
- [ ] Border colors reference color tokens
```

#### Component Audit
```
### Component Consistency Check

| Component | Naming | Variants | States | A11y | Docs | Score |
|-----------|--------|----------|--------|------|------|-------|
| Button | OK | Full | Full | Yes | Yes | 5/5 |
| Input | OK | Partial | Missing error | No | Partial | 2/5 |
| Card | Inconsistent | None | None | No | No | 1/5 |
```

Score components on: naming consistency, variant coverage, state coverage, accessibility attributes, and documentation quality.

### Step 3: Document Components (if documenting)

Use this template for each component:

```
## [Component Name]

### Purpose
[One sentence: what this component is for and when to use it]

### When to Use
- [Use case 1]
- [Use case 2]

### When NOT to Use
- [Anti-pattern 1]: Use [Alternative] instead
- [Anti-pattern 2]: Use [Alternative] instead

### Anatomy, Variants, States, Props, Accessibility

Document each component's anatomy (parts and their roles), variants (visual options with purpose), states (default through loading with visual changes), props/API (type, default, description), and accessibility requirements (ARIA role, keyboard behavior, screen reader announcements, focus management).

### Usage Examples
[Code examples showing common usage patterns]

### Do's and Don'ts
| Do | Don't |
|----|-------|
| Use for primary page actions | Use more than one primary button per section |
| Include clear, action-oriented labels | Use vague labels like "Click here" |
```

### Step 4: Extend the System (if adding)

When adding a new component or pattern:

1. **Check for existing patterns.** Does something similar already exist? Can an existing component be extended instead?

2. **Follow the naming convention.** Match the existing system's naming patterns:
   ```
   Existing: Button, ButtonGroup, IconButton
   New: LinkButton (follows pattern)
   Wrong: BtnLink (breaks pattern)
   ```

3. **Use existing tokens.** New components should reference existing tokens, not introduce new values.

4. **Design all states.** Before documenting, ensure these are designed:
   - Default, Hover, Active, Focus, Disabled
   - Loading, Empty, Error (where applicable)
   - Responsive variants (if layout changes at breakpoints)

5. **Define composition rules.** How does this component work with others?

### Step 5: Compile the Output

For audits:
```
## Design System Audit: [System Name]
Date: [Date]

### Summary
- **Components audited**: [N]
- **Issues found**: [N critical, N major, N minor]
- **Overall health**: [Good / Needs work / Significant gaps]

### Token Issues
[Findings]

### Component Issues
[Findings with priority]

### Recommendations
1. [Action item with priority]
2. [Action item with priority]

### Roadmap
[Suggested order of improvements]
```

## Examples

### Example 1: System Audit
**User**: "Audit our design system for consistency issues."
**Response**: Review tokens for naming patterns and orphan values. Check each component for state coverage and documentation. Identify hardcoded values that should be tokens. Report findings ranked by impact.

### Example 2: Component Documentation
**User**: "Document our Modal component."
**Response**: Write the full component doc including purpose, anatomy (overlay, container, header, body, footer), variants (default, alert, confirmation), states (opening, open, closing), props, accessibility (focus trap, Escape to close, aria-modal), and composition with other components.

### Example 3: New Pattern
**User**: "We need an empty state pattern for our design system."
**Response**: Review how other empty states in the product look (if any). Propose a pattern with: illustration slot, heading, body text, and CTA button. Define variants (first-time, no results, error). Document sizing, spacing using existing tokens, and when to use each variant.

## Best Practices

1. **Semantic naming over visual naming.** Use `color-text-primary` not `color-dark-gray`. Semantic names survive theme changes and rebrands.
2. **Document the why, not just the what.** "Use Primary for the single most important action on a screen" is more useful than "Primary: blue button."
3. **Include anti-patterns.** Showing what not to do is as valuable as showing what to do. Developers reference these when making decisions.
4. **Version components.** When making breaking changes, version the component API so consumers can migrate gradually.
5. **Audit regularly.** Design systems drift as products evolve. Quarterly audits catch inconsistencies before they compound.
6. **Single source of truth.** Tokens should be defined once and consumed everywhere. If a token changes, it should propagate automatically.
7. **Design for composition.** Components should combine predictably. Test common compositions and document how components work together.
8. **Accessibility is not optional.** Every component needs keyboard behavior, screen reader support, and focus management documented. This is a baseline, not an enhancement.
