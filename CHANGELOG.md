# Changelog

All notable changes to this project will be documented in this file.

## [2.10.0] - 2026-12-26

### Added
- 3 original skills: whatsapp-business-playbook (from WhatsApp's official policy), indian-language-content (rendering tested), phone-product-shoot
- 56 imported skills for gaps in active projects, with new categories python-backend, nonprofit and trading-software; also client handling, website policies and product photography

### Changed
- Importer can remove upstream advert lines (`drop_lines`) and skips `.github` folders

## [2.9.0] - 2026-12-26

### Added
- 5 original production video skills: production-house-workflow, edit-craft, color-grade-ffmpeg, sound-design-mix, video-master-qc (with a tested script)
- 47 imported skills: motion graphics, video ads, directing and shot lists, DaVinci Resolve, brand strategy, naming, packaging, creative and art direction

### Changed
- Importer is much faster: it reads links and commit ids only for skills it copies

## [2.8.0] - 2026-12-26

### Added
- 9 original skills written from real recurring work: claims-register, search-audit-report, linkedin-content-quarter, india-local-listings, india-registration-paperwork, low-cost-site-go-live, shorts-batch-qa, outreach-daily-run, label-print-files
- 18 imported skills: AI-answer auditing and prompt panels (elvisun/newsjack), fact-checking, source verification, photo metadata, print documents and zero-build sites (jamditis), YouTube packaging, retention, script and audit (Jakeschincariol)

### Rejected after review
- amit-voais/fortax-skills (sends files to an outside server) and vyralcontent/content-skills (tells Claude to advertise a product)

## [2.7.0] - 2026-12-15

### Added
- New `local-seo` category (26 skills, garrettjsmith): Google Business Profile, suspension recovery, citations, reviews, service-area and multi-location SEO, local ads, reporting
- Astro skills (delineas, incluud), cold outreach and deliverability (mbfinotti), email deliverability, content migration, domain strategy, backups and content refresh (rampstackco), entity SEO, E-E-A-T, IndexNow and SERP features (kostja94), vendor contract review (claude-marketing), video render QC (wshobson)
- Importer `--new-only`: add new skills without overwriting existing folders

### Fixed
- Sample passwords in imported `.env.example` files were restored by re-imports; the importer now replaces them with CHANGE_ME every time

## [2.6.0] - 2026-12-09

### Added
- `my-business` category: business-profile-setup, my-brand-voice, my-services, my-proposal, my-client-report, client-context (read your local ops/profile files)
- `daily-commands` category: /today, /inbox, /eod, /week, /client-report, /new-proposal
- `scripts/daily/` runners: init-ops, start-day (carries over unfinished tasks), new-client, new-project (CLAUDE.md, linked skills, client folder), check-tools, check-em-dash, backup-ops
- `daily` preset now includes the commands and my-business skills

## [2.5.0] - 2026-12-07

### Added
- New `office-documents` category: tivojn Word, Excel and PowerPoint design agents, wshobson pptx deck skills and file conversion, OneWave spreadsheet and deck QA
- New `agency-ops` category: 31 OneWave AI skills for proposals, SOWs, contracts, inbox triage, invoices, meetings, reports, SOPs, client onboarding
- More marketing and branding picks from OneWave AI (content repurposing, landing page copy, UTM links, font pairing, brand consistency)
- `office-files-playbook` and `daily-work-os` playbooks; `daily` preset in use-skills
- Index flags skills that expect Cowork connectors so they are used with local data instead

## [2.4.0] - 2026-12-07

### Added
- New `humanize` category (16 skills): Conor Bronsdon's avoid-ai-writing suite, timolabs humanize-business-prose, humanizalo (EN/ES), humanize-writing (lguz, jpeggdev), unslop (EN/DE), antislop, ai-humanizer, wshobson avoid-ai-writing
- `human-touch` playbook: makes AI-made writing, web design, images, video, voice and code look like a dedicated person made it, with honesty rules and a human review checklist
- `ai-image-prompts` (YouMind): natural-looking image prompts from a 10,000+ prompt library
- quality-gate, skills-router, presets and TOP-PICKS point to the humanize skills

## [2.3.0] - 2026-12-05

### Fixed
- 37 original skills had display names ("Copywriting") instead of valid skill names; now lowercase-hyphen names that match their folders
- 22 imported skills had descriptions over the 1024-character Agent Skills limit; the importer now shortens them at a sentence end
- Catalog quality tier now comes from the manifest, so official skills (WordPress, Anthropic, Vercel, n8n, Shopify, Stripe, Firebase, Cloudflare, Expo, Stitch) are marked official

### Added
- `requires` field in skills-catalog.json and `[needs: ...]` tags in the router index (tools, MCP servers, API keys)

### Changed
- Retired 2 exact or near-exact duplicates (design/ux-writing-infra, wordpress/wp-performance-review-elvis) into a local `_archive/`

## [2.2.0] - 2026-12-05

### Added
- 37 skills from top creators: humanizer (blader), stop-slop, taste-skill, find-skills and agent-browser (Vercel), Obsidian skills (kepano), frontend-slides, visual-explainer, softaworks agent-toolkit picks
- quality-gate skill: final polish pass using the best output-quality skills
- docs/TOP-PICKS.md: most popular, highest-output skills and recommended plugins (gstack, Compound Engineering)
- Importer supports repos whose SKILL.md sits at the repo root

## [2.1.0] - 2026-12-04

### Added
- 386 more imported skills from 10 more repos: Shopify, Stripe, Firebase, Supabase, Cloudflare, Expo, Google Stitch (official), plus thatrebeccarae/claude-marketing, nexscope-ai/ecommerce-skills, wshobson/agents, mattpocock/skills, getsentry/skills, callstackincubator/agent-skills
- 3 new categories: ecommerce, app-platforms, mobile-apps
- New playbook skill: ecommerce-growth-playbook; skills-router covers the new areas
- use-skills presets: ecommerce, apps

### Changed
- Importer adds a description to upstream skills that lack one (so Claude can auto-load them) and supports nested skill folders

## [2.0.0] - 2026-12-04

### Added
- 565 imported skills from 26 upstream repositories (see docs/SOURCING.md), each with SOURCE.md and LICENSE.txt
- 10 new categories: wordpress, wordpress-page-builders, web-development, ai-agents, ai-automation, ai-coding-workflow, research, branding-design, images, video
- 9 original playbook skills: skills-router, website-build-playbook, brand-identity-kit, logo-design, digital-marketing-playbook, deep-web-research, agent-team-orchestration, video-production-pipeline, image-asset-pipeline
- scripts/use-skills.ps1 and scripts/use-skills.sh: copy or link skills into any other project folder or the user profile
- scripts/import_skills.py and sources/manifest.json: repeatable upstream imports
- scripts/build_index.py: rebuilds skills-catalog.json, category indexes and the router index

### Changed
- scripts/validate.py understands multi-line YAML descriptions
- README: new categories, playbooks, sharing and update instructions

## [1.0.0] - 2026-04-13

### Added
- Initial release with 165 production-ready Claude Code skills
- 18 skill categories: Engineering, Data, Product Management, Design, Marketing, Sales, Finance, Customer Support, Human Resources, Legal, Operations, SEO, Productivity, DevTools, Bio-Research, Brand Voice, Writing, Education
- Installation scripts for bash (Linux/macOS) and PowerShell (Windows)
- CI validation workflow (GitHub Actions)
- Contributing guide with quality checklist
- Skill template for contributors
- Quality tier system (Official/Verified/Community)
- Machine-readable skills-catalog.json
- Comprehensive documentation (Installation, Skill Format, Categories, Quality Tiers, Sourcing)
- GitHub issue templates and PR template

### Skill Counts by Category
| Category | Count |
|----------|-------|
| Engineering | 20 |
| Data | 12 |
| Product Management | 12 |
| Design | 10 |
| Marketing | 12 |
| Sales | 11 |
| Finance | 9 |
| Customer Support | 7 |
| Human Resources | 10 |
| Legal | 10 |
| Operations | 11 |
| SEO | 6 |
| Productivity | 8 |
| DevTools | 6 |
| Bio-Research | 6 |
| Brand Voice | 3 |
| Writing | 7 |
| Education | 5 |
| **Total** | **165** |
