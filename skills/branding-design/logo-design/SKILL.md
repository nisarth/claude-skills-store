---
name: logo-design
description: >-
  Design a professional logo from a brief and deliver production-ready SVG files,
  color and mono variants, favicon and social sizes, and a one-page usage guide.
  Use when the user says "design a logo", "make me a logo", "logo for my business",
  "wordmark", "brand mark", "redesign my logo", or "logo concepts".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [branding, logo, svg, identity, design]
---

# Logo Design

Create a distinctive, scalable logo as clean hand-written SVG, then package it with every variant a business actually needs. Works fully locally: no image API is required (optional AI image tools can be used for mood exploration only).

## When This Skill Applies
- A new business, product, channel or website needs a logo
- An existing logo needs a refresh, simplification or a vector rebuild
- The user needs a favicon, app icon or social avatar derived from a logo

## Process

### Step 1: Brief (ask only what is missing)
Collect, in one short message:
1. Name exactly as it should appear (spelling, capitalization), plus tagline if any
2. What the business does and for whom (one sentence)
3. Three personality words (for example: calm, premium, technical)
4. Competitors or logos they like and dislike
5. Where it will live most: website header, app icon, signage, print, social avatar
6. Hard constraints: existing colors, fonts, must-keep symbols

If the user says "just go", infer sensible answers from context and state them.

### Step 2: Strategy
Write a 5-line creative strategy: positioning, audience, personality, the one idea the mark should express, and what to avoid (cliches in this industry, for example a lightbulb for "ideas", a globe for "global").

### Step 3: Concepts (3 distinct directions)
Produce three concepts that differ in type, not just color:
- **Wordmark**: custom typographic treatment of the name (letter spacing, a modified glyph, a ligature)
- **Lettermark or monogram**: initials built on a geometric grid
- **Symbol plus wordmark**: an abstract or pictorial mark that encodes the one idea

For each concept give: name, rationale (2 sentences), and an SVG.

### Step 4: SVG construction rules
- `viewBox` based, no fixed width/height, no embedded raster images
- Convert type to paths when possible, or use widely available fonts and say which; never rely on a font the user does not have
- Build on a grid (multiples of 4 or 8), consistent stroke widths, optical alignment over mathematical alignment
- Max 2 to 3 colors; the mark must work in one color
- Keep paths minimal; no hidden layers, no editor metadata
- Test at 16 px, 32 px, 64 px and 512 px mentally: details that vanish at 32 px must go

### Step 5: Review against the checklist
| Check | Pass condition |
|---|---|
| Distinctive | Not confusable with a well-known logo in the same space |
| Simple | Recognizable in 1 second, drawable from memory |
| Scalable | Readable as a 16 px favicon and on a billboard |
| Versatile | Works in full color, one color black, one color white (reversed) |
| Balanced | Visual weight centered; no tangents or awkward near-touches |
| Legal sanity | Avoid trademarked shapes; recommend a trademark search before launch |

Revise the chosen concept until every row passes. State any row you could not verify.

### Step 6: Deliverables (write files into the project, for example `brand/logo/`)
```
brand/logo/
  logo-primary.svg          full color, horizontal lockup
  logo-stacked.svg          vertical lockup
  logo-mark.svg             symbol only
  logo-black.svg / logo-white.svg
  favicon.svg               simplified mark for 16 to 32 px
  png/                      16, 32, 180, 192, 512, 1024 px exports (if a converter is available)
  logo-usage.md             usage guide
```
For PNG export use what exists locally, in this order: `rsvg-convert`, `inkscape --export-type=png`, `magick`, or a Node/Python script with `sharp` or `cairosvg`. If none is installed, ask before installing anything and leave the SVGs as the source of truth.

### Step 7: Usage guide (`logo-usage.md`)
Include: clear space (for example, the height of the mark's main letter), minimum size, color values (HEX, RGB, CMYK approximation), approved backgrounds, and 4 to 6 "do not" rules (do not stretch, recolor, add effects, rotate, place on busy photos, rebuild the type).

## Output Format
1. Strategy (5 lines)
2. Three concepts with rationale and inline SVG
3. The refined chosen logo and the checklist table
4. The file list written to disk

## Best Practices
- Fewer elements beat clever ones; remove until it breaks, then add one back
- Pick colors with the `color-palette` skill and check contrast with WCAG 4.5:1 for text use
- Name files lowercase with hyphens; keep SVG source as the master
- Never claim a design is trademark-cleared

## Related Skills
- `brand-identity-kit` (full brand system around the logo)
- `color-palette`, `favicon-gen`, `icon-set-generator`, `brand-guidelines`, `theme-factory`
