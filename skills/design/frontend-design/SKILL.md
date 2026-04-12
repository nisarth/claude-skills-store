---
name: frontend-design
description: |
  Implement frontend designs with CSS architecture, responsive layouts, animations, and component styling. Use when translating designs to code, building responsive layouts, creating CSS animations, structuring component styles, or debugging layout issues.
  Trigger phrases: "implement this design", "CSS for this layout", "responsive layout",
  "style this component", "animation for", "CSS architecture", "frontend styling",
  "flexbox layout", "grid layout", "design to code"
---

# Frontend Design Implementation

Implement frontend designs with clean CSS architecture, responsive layouts, meaningful animations, and maintainable component styling.

## Workflow

### Step 1: Analyze the Design

Before writing code, break down the design:

1. **Layout structure**: What is the overall page grid? What are the major sections?
2. **Components**: What reusable components do you see? What are their variants?
3. **Responsive behavior**: How does this change at different breakpoints?
4. **Interactions**: What moves, transitions, or animates?
5. **Design tokens**: What colors, fonts, spacing values are used? Do they match existing tokens?

```
### Design Analysis

**Layout**: [Grid type, columns, max-width]
**Components identified**: [List]
**Breakpoints needed**: [Mobile, Tablet, Desktop, Wide]
**Animations**: [List of interactive elements]
**Token alignment**: [Match with existing system / New tokens needed]
```

### Step 2: Choose the CSS Architecture

Select based on project context:

| Approach | Best For | Key Principle |
|----------|----------|---------------|
| **CSS Modules** | React/Vue component libraries | Scoped by default, co-located |
| **Tailwind** | Rapid development, utility-first teams | Utility classes, consistent constraints |
| **Styled Components / CSS-in-JS** | Dynamic theming, runtime styles | Co-located, props-driven |
| **BEM** | Large teams, global CSS | Naming convention for predictability |
| **Vanilla CSS (custom properties)** | Simple projects, design systems | Native, no build step |

### Step 3: Build the Layout

#### Flexbox Patterns

```css
/* Centered content column */
.page-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  max-width: var(--content-max-width, 1200px);
  margin: 0 auto;
  padding: 0 var(--space-4);
}

/* Sidebar + main layout */
.app-layout {
  display: flex;
  min-height: 100vh;
}
.sidebar {
  width: var(--sidebar-width, 260px);
  flex-shrink: 0;
}
.main-content {
  flex: 1;
  min-width: 0; /* Prevent flex blowout */
}

/* Distribute items with gap */
.toolbar {
  display: flex;
  align-items: center;
  gap: var(--space-3);
}
```

#### Grid Patterns

Use CSS Grid for two-dimensional layouts: `repeat(auto-fill, minmax(280px, 1fr))` for responsive card grids, named grid areas for dashboard layouts with sidebar/main/header regions.

### Step 4: Implement Responsive Behavior

Use mobile-first breakpoints (sm: 640px, md: 768px, lg: 1024px, xl: 1280px). Write base styles for mobile, then add complexity at larger breakpoints with `@media (min-width)`. Use container queries (`container-type: inline-size`) for component-level responsiveness that adapts to parent size rather than viewport.

Responsive checklist:
- [ ] Layout reflows naturally at each breakpoint
- [ ] Text remains readable (16px minimum on mobile)
- [ ] Touch targets are at least 44x44px on mobile
- [ ] Images scale without distortion or overflow
- [ ] No horizontal scrolling at any viewport size
- [ ] Navigation adapts (hamburger, collapsed, full)

### Step 5: Add Animations and Transitions

```css
/* Interaction transitions */
.button {
  transition: background-color 150ms ease-in-out,
              transform 100ms ease-in-out;
}
.button:hover {
  background-color: var(--color-action-hover);
}
.button:active {
  transform: scale(0.98);
}

/* Enter/exit animations */
@keyframes fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to   { opacity: 1; transform: translateY(0); }
}
.modal-enter {
  animation: fade-in 200ms ease-out;
}

/* Respect user preferences */
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
  }
}
```

Animation principles:
- **Duration**: 100-200ms for micro-interactions, 200-400ms for layout transitions
- **Easing**: ease-out for entrances, ease-in for exits, ease-in-out for state changes
- **Purpose**: Animations should provide feedback, orient the user, or show continuity. Never purely decorative.
- **Performance**: Use transform and opacity only for smooth 60fps. Avoid animating width, height, top, left.

### Step 6: Style Components

Use CSS custom properties for component theming: define component-level variables (e.g., `--card-padding`, `--card-bg`) that reference design tokens. Override these variables in modifier classes for variants (e.g., `.card--featured`). Add transitions on interactive properties (box-shadow, background-color) for hover and focus states.

### Step 7: Quality Checklist

Before shipping:

- [ ] Renders correctly in Chrome, Firefox, Safari, Edge
- [ ] Mobile layout tested on actual devices (not just responsive mode)
- [ ] Dark mode supported (if applicable)
- [ ] Focus styles visible for keyboard navigation
- [ ] No layout shifts during loading (CLS-friendly)
- [ ] Images use appropriate format (WebP with fallback) and have explicit dimensions
- [ ] CSS custom properties used for all design tokens
- [ ] No magic numbers (every value references a token or is explained)
- [ ] prefers-reduced-motion respected
- [ ] prefers-color-scheme respected (if applicable)

## Examples

### Example 1: Card Grid
**User**: "Implement a responsive card grid from this design."
**Response**: Use CSS Grid with auto-fill and minmax for automatic responsive reflow. Define the card component with proper spacing tokens. Add hover state with shadow transition. Ensure cards maintain consistent height with flexbox internal layout.

### Example 2: Navigation
**User**: "Build a responsive navbar that collapses on mobile."
**Response**: Desktop: horizontal flex layout with logo, nav links, and user menu. Mobile: hamburger trigger with slide-out or dropdown menu. Use a media query for the breakpoint. Handle focus management for the mobile menu (trap focus when open, return on close).

### Example 3: Animation
**User**: "Add a page transition animation."
**Response**: Use CSS keyframes for fade-in with a subtle translateY. Apply to page content on route change. Keep duration under 300ms. Respect prefers-reduced-motion by disabling animation for users who request it.

## Best Practices

1. **Mobile-first CSS.** Write the mobile layout first, then add complexity at larger breakpoints. This produces simpler, more maintainable CSS.
2. **Use custom properties for tokens.** Colors, spacing, fonts, and shadows should all reference CSS custom properties. This enables theming and consistency.
3. **Avoid magic numbers.** Every pixel value should either come from a token or have a comment explaining why it exists.
4. **Prefer layout primitives.** Use flexbox and grid for layout, not floats, absolute positioning, or margin hacks. Modern CSS layout is powerful and predictable.
5. **Test on real devices.** Browser responsive mode does not catch all mobile issues. Touch behavior, viewport quirks, and font rendering differ on actual devices.
6. **Performance matters.** Avoid large layout reflows. Use will-change sparingly. Prefer transform/opacity for animations. Lazy-load images below the fold.
7. **Respect user preferences.** Support prefers-reduced-motion, prefers-color-scheme, and prefers-contrast where possible. These are not edge cases.
8. **Co-locate styles with components.** Whether using CSS Modules, styled-components, or Tailwind, keep styles close to the components that use them. Global CSS files become unmaintainable.
