---
name: website-build-playbook
description: >-
  End-to-end playbook to plan, design, build, optimize and launch a website (WordPress
  block theme, page builder, or a static/Next.js site) by chaining the right skills in
  this store. Use when the user says "build me a website", "new WordPress site",
  "redesign my site", "launch a website", "website from scratch", or "site for my business".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [wordpress, website, web-development, seo, launch]
---

# Website Build Playbook

One ordered workflow from brief to launch. Each phase names the skills to load so the work uses the best specialist instructions available.

## Step 0: Pick the stack
| Situation | Stack | Key skills |
|---|---|---|
| Client must edit content easily, blog, SEO | WordPress block theme | `wordpress-router`, `wp-block-themes`, `wp-block-development` |
| Existing Elementor/Divi/Bricks site | Page builder | `prime-the-agent`, `respira-builder-edits`, migration skills |
| Store | WooCommerce | `wp-woocommerce-dev`, `woocommerce-health-check` |
| App-like site, developer team | Next.js or React | `nextjs-developer`, `react-best-practices` |
| One landing page, fast | Static HTML + Tailwind | `landing-page`, `frontend-design` |

## Phase 1: Discovery and plan
- Goals, audience, conversion action, pages, content owner, budget, deadline
- Competitor scan with `deep-web-research` and `competitor-profiling`
- Sitemap and URL plan with `site-architecture`; keyword map with `keyword-clustering`
- Output: `site/PLAN.md` (pages, purpose, primary keyword, CTA per page)

## Phase 2: Brand and design system
- `brand-identity-kit` (or `logo-design` + `color-palette` if brand exists)
- `design-system` / `ui-ux-pro-max` / `frontend-design` for layout language
- Translate tokens into `theme.json` (WordPress) or Tailwind theme (`tailwind-theme-builder`)

## Phase 3: Local environment
- WordPress: `wp-env` or `wp-playground` / `blueprint` (no server needed), or `wp-docker`
- Keep everything in the project folder; credentials in `.env`, never in code

## Phase 4: Build
- Templates and patterns: `wp-block-themes`, `wp-patterns`
- Custom blocks: `wp-block-development`, interactivity with `wp-interactivity-api`
- Custom content: `wp-acf-and-content-modeling`, `custom-post-type-architect`
- Plugins: `wp-plugin-development`, security with `wp-security-review`
- Animations if wanted: `gsap-animations`

## Phase 5: Content
- Copy: `copywriting`, `cro`, `content-humanizer`; images: `image-asset-pipeline`
- On-page SEO per page: `seo-page`, `seo-schema`, `wp-structured-data`

## Phase 6: Quality gates (all must pass)
| Gate | Skills | Target |
|---|---|---|
| Accessibility | `wp-accessibility-review`, `accessibility-engineering` | WCAG 2.2 AA |
| Performance | `wp-performance`, `wp-performance-review` | LCP < 2.5 s, CLS < 0.1, INP < 200 ms |
| SEO technical | `seo-technical`, `seo-sitemap` | indexable, sitemap, canonical, robots |
| Forms and email | `form-testing` | every form delivers |
| Visual QA | `visual-qa`, `webapp-testing` | desktop, tablet, mobile |
| Security | `wp-security-review` | nonces, caps, escaping, updates |

## Phase 7: Launch
- `site-launch-checklist`: backups, redirects (301 map from old URLs), analytics (`analytics`, `conversion-tracking`), Search Console, caching
- Post-launch: `seo-drift` monitoring, `stale-content-detector` quarterly

## Output Format
Keep a running `site/STATUS.md`: phase, done, blocked, next. At the end, deliver the gate table with real measured values (or "not measured" honestly).

## Related Skills
`wordpress-router`, `wp-project-triage`, `wp-site-audit-and-onboarding`, `digital-marketing-playbook`, `skills-router`
