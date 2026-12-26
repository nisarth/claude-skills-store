<p align="center">
  <h1 align="center">Claude Skills Store</h1>
  <p align="center">The largest curated collection of production-ready Claude Code skills</p>
</p>

<p align="center">
  <a href="#categories"><img src="https://img.shields.io/badge/skills-1440%2B-blue" alt="Skills"></a>
  <a href="#categories"><img src="https://img.shields.io/badge/categories-40-green" alt="Categories"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-yellow" alt="License"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen" alt="PRs Welcome"></a>
</p>

---

**Claude Skills Store** is a comprehensive, community-driven repository of real, working [Claude Code](https://claude.ai/code) skills. Each skill is a standalone `SKILL.md` file that extends Claude's capabilities with domain-specific expertise, workflows, and best practices.

Whether you're an engineer, data analyst, marketer, product manager, or researcher, there's a skill here that will supercharge your workflow.

## Quick Start

### Install All Skills
```bash
git clone https://github.com/anthropics/claude-skills-store.git
cd claude-skills-store

# Linux/macOS
./scripts/install.sh

# Windows (PowerShell)
powershell -File scripts/install.ps1
```

### Install a Single Skill
```bash
# Copy any skill to your Claude commands directory
cp skills/engineering/code-review/SKILL.md ~/.claude/commands/code-review.md

# Then invoke it in Claude Code with:
# /code-review
```

### Install by Category
```bash
./scripts/install.sh --category engineering
./scripts/install.sh --category data --category productivity
```

## What Are Claude Skills?

Claude Skills are modular `SKILL.md` files that give Claude specialized capabilities. Each skill contains:

- **YAML frontmatter** with `name` and `description` (triggers automatic loading or `/slash-command` invocation)
- **Markdown instructions** defining the workflow, steps, output format, and best practices

Skills live in `~/.claude/commands/` (global) or `.claude/commands/` (project-specific).

> **Learn more:** [Skill Format Spec](docs/SKILL-FORMAT.md) | [Installation Guide](docs/INSTALLATION.md) | [Quality Tiers](docs/QUALITY-TIERS.md)

---

## Categories

| Category | Skills | Description |
|----------|--------|-------------|
| [Engineering](skills/engineering/) | 20 | Code review, architecture, debugging, CI/CD, security, testing |
| [Data](skills/data/) | 12 | Analysis, dashboards, SQL, visualization, statistics, ETL |
| [Product Management](skills/product-management/) | 12 | Specs, roadmaps, sprints, brainstorming, metrics, research |
| [Design](skills/design/) | 124 | UX copy, accessibility, design systems, critique, handoff |
| [Marketing](skills/marketing/) | 128 | Campaigns, content, email sequences, SEO, competitive analysis |
| [Sales](skills/sales/) | 18 | Outreach, pipeline, forecasting, call prep, competitive intel |
| [Finance](skills/finance/) | 9 | Statements, journal entries, reconciliation, SOX, variance |
| [Customer Support](skills/customer-support/) | 7 | Triage, escalation, KB articles, response drafting |
| [Human Resources](skills/human-resources/) | 10 | Hiring, onboarding, comp analysis, performance reviews |
| [Legal](skills/legal/) | 13 | Contract review, compliance, NDA triage, risk assessment |
| [Operations](skills/operations/) | 12 | Runbooks, process docs, capacity planning, risk, vendor review |
| [SEO](skills/seo/) | 70 | Audits, keyword research, content briefs, technical SEO |
| [Productivity](skills/productivity/) | 22 | Task management, meeting notes, daily planning, focus mode |
| [DevTools](skills/devtools/) | 13 | Skill creation, MCP servers, prompt engineering, agents |
| [Bio-Research](skills/bio-research/) | 6 | Single-cell RNA, Nextflow, scientific problem selection |
| [Brand Voice](skills/brand-voice/) | 3 | Brand discovery, voice enforcement, guideline generation |
| [Writing](skills/writing/) | 54 | Blog posts, technical writing, newsletters, academic papers |
| [Education](skills/education/) | 5 | Lesson planning, quizzes, tutoring, curriculum design |
| [WordPress](skills/wordpress/) | 80 | Themes, plugins, blocks, WP-CLI, REST, WooCommerce, security, website build playbook |
| [WordPress Page Builders](skills/wordpress-page-builders/) | 55 | Elementor, Bricks, Divi, Oxygen, Breakdance builds and migrations |
| [Web Development](skills/web-development/) | 69 | Frontend design, UI/UX, React, Next.js, testing, accessibility, deploy |
| [AI Agents](skills/ai-agents/) | 33 | Agent orchestration, context engineering, multi-agent patterns, memory, evals |
| [AI Automation](skills/ai-automation/) | 40 | n8n workflows, MCP servers, Claude API |
| [AI Coding Workflow](skills/ai-coding-workflow/) | 70 | Plans, TDD, debugging, code review, worktrees |
| [Research](skills/research/) | 22 | Deep web research, market and product research, dossiers, transcripts |
| [Branding & Design](skills/branding-design/) | 38 | Logo design, brand identity kits, palettes, themes, icons, banners |
| [Images](skills/images/) | 22 | AI image generation and editing, infographics, optimization, GIFs |
| [Video](skills/video/) | 66 | Remotion, FFmpeg, AI voice, video strategy, production pipeline |
| [Ecommerce](skills/ecommerce/) | 182 | Shopify, Etsy, eBay, Amazon, TikTok Shop growth, pricing, Stripe payments |
| [App Platforms](skills/app-platforms/) | 40 | Firebase, Supabase, Cloudflare Workers |
| [Mobile Apps](skills/mobile-apps/) | 30 | Expo and React Native |
| [Humanize](skills/humanize/) | 16 | Make AI-made writing, design, images and video read and look human |
| [Agency Ops](skills/agency-ops/) | 46 | Daily client admin: proposals, SOWs, contracts, inbox, invoices, meetings, reports |
| [Office Documents](skills/office-documents/) | 19 | Word, Excel, PowerPoint files, decks, file conversion |
| [Daily Commands](skills/daily-commands/) | 6 | /today, /inbox, /eod, /week, /client-report, /new-proposal |
| [My Business](skills/my-business/) | 6 | Learns your voice, services, prices, proposal and report formats, client context |
| [Local SEO](skills/local-seo/) | 28 | Google Business Profile, map pack, citations, reviews, local ads and reports |
| [Python Backend](skills/python-backend/) | 18 | Python services, testing, PostgreSQL, login, Temporal |
| [Nonprofit](skills/nonprofit/) | 8 | Donors, grants, impact reports, volunteers, events |
| [Trading Software](skills/trading-software/) | 8 | Checking market data, indicators and backtests (not investment advice) |

---

## Start Here: Playbook Skills

Also see [docs/TOP-PICKS.md](docs/TOP-PICKS.md) for the most popular, highest-output skills by creator.

Original orchestration skills that chain the specialist skills into complete workflows:

| Skill | Use it for |
|-------|-----------|
| [skills-router](skills/devtools/skills-router/) | Finds the best skills for any task from the full index |
| [daily-work-os](skills/agency-ops/daily-work-os/) | Daily, weekly and monthly routine for client work, mapped to the right skills |
| [office-files-playbook](skills/office-documents/office-files-playbook/) | Real Word, Excel and PowerPoint files on Windows, designed and checked |
| [human-touch](skills/humanize/human-touch/) | Make anything made with AI read and look like a dedicated person made it |
| [quality-gate](skills/devtools/quality-gate/) | Final polish: humanizer, stop-slop, taste, review and verification passes |
| [website-build-playbook](skills/wordpress/website-build-playbook/) | Plan, design, build, optimize and launch a website (WordPress or other) |
| [brand-identity-kit](skills/branding-design/brand-identity-kit/) | Full brand system: strategy, logo, colors, type, voice, templates |
| [logo-design](skills/branding-design/logo-design/) | Logo concepts as clean SVG plus favicon, variants and usage guide |
| [digital-marketing-playbook](skills/marketing/digital-marketing-playbook/) | 90-day SEO, AI search, content, social, email, ads and CRO program |
| [deep-web-research](skills/research/deep-web-research/) | Citation-backed research with parallel agents and source grading |
| [agent-team-orchestration](skills/ai-agents/agent-team-orchestration/) | Splitting work across AI agents, briefs, verification |
| [video-production-pipeline](skills/video/video-production-pipeline/) | Script to finished video with Remotion and FFmpeg |
| [image-asset-pipeline](skills/images/image-asset-pipeline/) | Generate, size, compress and alt-text every image |
| [ecommerce-growth-playbook](skills/ecommerce/ecommerce-growth-playbook/) | Launch and grow a Shopify, WooCommerce, Etsy or marketplace store |

## Use These Skills in Any Other Folder

Claude Code loads skills from `<project>/.claude/skills/` and `~/.claude/skills/`. The `use-skills` script copies or links skills from this store into any folder:

```powershell
.\scripts\use-skills.ps1 -List
.\scripts\use-skills.ps1 -Target D:\projects\my-site -Preset website -Link
.\scripts\use-skills.ps1 -Target D:\projects\my-site -Category seo,images -Skill logo-design
.\scripts\use-skills.ps1 -User -Preset core -Link
```

Presets: `core` (playbooks + router), `daily` (agency ops, Office, productivity), `website`, `marketing`, `ecommerce`, `apps`, `creative`, `agents`, `all`. With `-Link` the target gets directory junctions, so updates made here show up everywhere. Existing folders in the target are never overwritten. Linux/macOS: `scripts/use-skills.sh`.

Tip: link only the categories a project needs. Every installed skill adds its description to Claude's context.

## Daily Runner Scripts

`scripts/daily/` has one-command PowerShell runners for the daily routine: `init-ops`, `start-day`, `new-client`, `new-project`, `check-tools`, `check-em-dash`, `backup-ops`. They work on a local `ops` folder (your business profile, clients, plans) that never goes into git. See [scripts/daily/README.md](scripts/daily/README.md).

```powershell
.\scripts\daily\init-ops.ps1 -Path D:\projects\ops     # once
.\scripts\daily\start-day.ps1                          # every morning, then /today in Claude
.\scripts\daily\new-project.ps1 -Path D:\projects\acme-site -Preset website -Client "Acme Bakery"
.\scripts\daily\check-tools.ps1                        # what is installed, what each tool unlocks
```

## Updating Imported Skills

Upstream sources are listed in [sources/manifest.json](sources/manifest.json). To refresh them:

```powershell
python scripts/import_skills.py --clone   # clones missing repos into .sources/ (gitignored), then imports
python scripts/build_index.py             # rebuilds skills-catalog.json, category indexes, router index
python scripts/validate.py
```

Each imported skill keeps a `SOURCE.md` (repo, commit, license) and the upstream `LICENSE.txt`.

`skills-catalog.json` also lists what each skill `requires` beyond Claude (for example ffmpeg, Node.js, Docker, an MCP server or an API key such as `GEMINI_API_KEY`), detected from its instructions. The router index shows the same as `[needs: ...]`. Retired duplicates are moved to a local `_archive/` folder (gitignored), never deleted.

---

## Quality Tiers

Each skill is classified into one of three quality tiers:

| Tier | Badge | Meaning |
|------|-------|---------|
| Official | ![Official](https://img.shields.io/badge/tier-official-gold) | From Anthropic's official repos or documentation |
| Verified | ![Verified](https://img.shields.io/badge/tier-verified-green) | Community skill tested by 2+ reviewers, confirmed working |
| Community | ![Community](https://img.shields.io/badge/tier-community-blue) | Valid structure, passes CI, not yet deeply reviewed |

> See [Quality Tiers](docs/QUALITY-TIERS.md) for full details on how skills are rated.

---

## Contributing

We welcome contributions! Whether you want to add a new skill, improve an existing one, or fix a bug:

1. Fork this repository
2. Create a branch: `git checkout -b feature/<category>/<skill-name>`
3. Copy `templates/SKILL-TEMPLATE.md` to `skills/<category>/<skill-name>/SKILL.md`
4. Fill in all sections and test locally
5. Submit a Pull Request against `develop`

> See [CONTRIBUTING.md](CONTRIBUTING.md) for the full guide, quality checklist, and style guidelines.

---

## Sources & Credits

This collection curates skills from across the Claude ecosystem:

| Source | Type | Link |
|--------|------|------|
| Anthropic Official | Official | [anthropics/skills](https://github.com/anthropics/skills) |
| travisvn | Community | [awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills) |
| ComposioHQ | Community | [awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) |
| karanb192 | Community | [awesome-claude-skills](https://github.com/karanb192/awesome-claude-skills) |
| VoltAgent | Community | [awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills) |
| sickn33 | Community | [antigravity-awesome-skills](https://github.com/sickn33/antigravity-awesome-skills) |
| wshobson | Community | [commands](https://github.com/wshobson/commands) |
| WordPress | Official | [WordPress/agent-skills](https://github.com/WordPress/agent-skills) (GPL-2.0) |
| Anthropic | Official | [anthropics/skills](https://github.com/anthropics/skills) (Apache-2.0) |
| Vercel | Official | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) |
| n8n | Official | [n8n-io/skills](https://github.com/n8n-io/skills) (Apache-2.0) |
| Shopify, Stripe, Firebase, Supabase, Cloudflare, Expo, Google Stitch | Official | See [docs/SOURCING.md](docs/SOURCING.md) |
| More (20+ repos) | Community | See [docs/SOURCING.md](docs/SOURCING.md) and [sources/manifest.json](sources/manifest.json) |

All skills are attributed to their original source. See [docs/SOURCING.md](docs/SOURCING.md) for full attribution.

---

## License

MIT License. See [LICENSE](LICENSE) for details.

---

<p align="center">
  <sub>Built with Claude Code. Star this repo if you find it useful!</sub>
</p>
