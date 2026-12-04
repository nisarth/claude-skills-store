---
name: image-asset-pipeline
description: >-
  Create, edit and optimize every image a website or campaign needs: AI generation with
  strong prompts, brand-consistent styling, resizing for each platform, WebP/AVIF
  compression, alt text and SEO-friendly file names. Use when the user says "make images",
  "generate a hero image", "social media graphics", "optimize my images", "thumbnails",
  "product photos", or "blog images".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [images, ai-image, optimization, webp, alt-text, social]
---

# Image Asset Pipeline

Produce on-brand images and ship them in the right sizes and formats with accessibility and SEO done.

## Step 1: Inventory
List every image needed with: placement, purpose, size, ratio, text on image (yes/no), deadline. Pull brand colors, fonts and imagery style from `brand/` if present.

## Step 2: Choose the source
| Need | Best route |
|---|---|
| Photoreal scenes, lifestyle | AI generation (`ai-image-generator`, `baoyu-image-gen`) |
| Text inside the image (titles, thumbnails, banners) | `ideogram4`, or HTML/SVG rendered to PNG for exact type |
| Diagrams, infographics | `baoyu-diagram`, `baoyu-infographic`, or SVG by hand |
| Article illustrations, covers | `baoyu-article-illustrator`, `baoyu-cover-image` |
| Edits to an existing photo | `qwen-edit` or local tools |
| Icons, logos | `icon-set-generator`, `logo-design` |
| Generative art | `algorithmic-art`, `canvas-design` |

AI services need the user's own API key in an environment variable; never write keys into files.

## Step 3: Prompt formula (for AI generation)
`[subject] + [action/context] + [setting] + [composition and camera] + [lighting] + [style and brand palette] + [mood] + [aspect ratio]`
Generate 3 to 4 variations, pick with the user, then iterate on one. Avoid real people's likeness, trademarks and copyrighted characters.

## Step 4: Sizes
| Use | Size |
|---|---|
| Website hero | 1920x1080 (plus 1280 and 768 widths for srcset) |
| Blog featured / Open Graph | 1200x630 |
| Instagram post / portrait | 1080x1080 / 1080x1350 |
| Story, Reel, Short cover | 1080x1920 |
| YouTube thumbnail | 1280x720 |
| LinkedIn post | 1200x627 |

## Step 5: Optimize (`image-processing`, `baoyu-compress-image`)
- Export WebP (quality 75 to 82) or AVIF, keep a JPG/PNG fallback when needed
- Target under 200 KB for heroes, under 100 KB for inline images
- Strip metadata, set explicit width and height to prevent layout shift
- File names: lowercase-hyphenated, descriptive (`blue-ceramic-mug-front.webp`)

## Step 6: Accessibility and SEO
Write alt text for each image (what it shows and why it matters, under 125 characters, empty alt for purely decorative images). For WordPress media libraries see `wordpress-ai-image-optimizer` and `seo-images`.

## Output Format
Images saved under `assets/images/<campaign>/`, plus `assets/images/<campaign>/MANIFEST.md` listing file, size, KB, alt text, source (AI tool and prompt, or photographer and license).

## Related Skills
`brand-identity-kit`, `video-production-pipeline`, `favicon-gen`, `slack-gif-creator`, `seo-image-gen`
