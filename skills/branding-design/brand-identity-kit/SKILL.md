---
name: brand-identity-kit
description: >-
  Build a complete brand identity system end to end: positioning, name check, logo,
  color palette, typography, voice and tone, imagery style, and ready-to-use templates,
  saved as a local brand folder. Use when the user says "create my brand", "brand kit",
  "brand identity", "rebrand", "style guide for my business", or "branding package".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [branding, identity, style-guide, logo, design-system]
---

# Brand Identity Kit

Orchestrate the branding skills in this store to produce one coherent, documented brand system that a website, social channels, ads and print can all use.

## When This Skill Applies
- New business or product launch
- Rebrand or brand cleanup (inconsistent colors, fonts, tone across channels)
- Preparing brand assets before a website build (pairs with `website-build-playbook`)

## Process

### Phase 1: Discovery
Ask (one message, skip what is known): business, audience, offer, 3 competitors, 3 personality words, price position (budget, mid, premium), existing assets to keep.
If a website exists, extract its current design tokens with the `design-system` or `design-system-synthesizer` skill.

### Phase 2: Strategy (write `brand/01-strategy.md`)
- Positioning statement: For [audience] who [need], [brand] is the [category] that [benefit] because [proof]
- Brand promise, 3 values, personality sliders (formal/casual, playful/serious, classic/modern, 1 to 5)
- Messaging pillars (3) with one proof point each
- Use `business-name-fit` if the name itself is undecided

### Phase 3: Visual identity
1. Logo: run `logo-design` (writes `brand/logo/`)
2. Color: run `color-palette` from the primary brand hex; keep 1 primary, 1 secondary, 1 accent, neutrals, and semantic colors (success, warning, error). Record contrast ratios.
3. Typography: choose 1 heading and 1 body family (Google Fonts or system stack), a type scale (for example 1.25 ratio), line heights, and web font loading notes
4. Imagery: photo style, illustration style, iconography (use `icon-set-generator`), and 3 example prompts for AI image tools that match the style
5. Design tokens: export `brand/tokens.json` and `brand/tokens.css` (CSS custom properties) so developers and WordPress `theme.json` can consume them

### Phase 4: Verbal identity (write `brand/04-voice.md`)
Voice traits with "we are / we are not" pairs, tone shifts per channel, vocabulary to use and avoid, 3 before/after rewrites. The `brand-voice-synthesizer` and `brand-guidelines` skills can help.

### Phase 5: Templates
Create starter assets as files: social post template (SVG/HTML 1080x1080), Open Graph image (1200x630), email signature (HTML), business card (SVG 85x55 mm), and a one-page brand sheet (`brand/brand-sheet.html`).

### Phase 6: Brand book
Assemble `brand/BRAND-GUIDE.md` (or .docx/.pptx if the user wants a Microsoft file) linking every asset, with a "quick rules" box at the top.

## Output Format
```
brand/
  01-strategy.md  04-voice.md  BRAND-GUIDE.md  brand-sheet.html
  tokens.json  tokens.css
  logo/  colors/  templates/  imagery/
```
End with a summary table of every file created and any decisions the user still needs to make.

## Best Practices
- Consistency beats novelty: fewer colors and fonts, used everywhere
- Every color pair used for text must pass WCAG AA
- Keep the source of truth in tokens; regenerate exports from them
- Do not claim trademark availability; recommend a professional search

## Related Skills
`logo-design`, `color-palette`, `brand-guidelines`, `theme-factory`, `brand`, `banner-design`, `favicon-gen`, `website-build-playbook`
