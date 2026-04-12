<p align="center">
  <h1 align="center">Claude Skills Store</h1>
  <p align="center">The largest curated collection of production-ready Claude Code skills</p>
</p>

<p align="center">
  <a href="#categories"><img src="https://img.shields.io/badge/skills-165%2B-blue" alt="Skills"></a>
  <a href="#categories"><img src="https://img.shields.io/badge/categories-18-green" alt="Categories"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-yellow" alt="License"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen" alt="PRs Welcome"></a>
</p>

---

**Claude Skills Store** is a comprehensive, community-driven repository of real, working [Claude Code](https://claude.ai/code) skills. Each skill is a standalone `SKILL.md` file that extends Claude's capabilities with domain-specific expertise, workflows, and best practices.

Whether you're an engineer, data analyst, marketer, product manager, or researcher — there's a skill here that will supercharge your workflow.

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
| [Design](skills/design/) | 10 | UX copy, accessibility, design systems, critique, handoff |
| [Marketing](skills/marketing/) | 12 | Campaigns, content, email sequences, SEO, competitive analysis |
| [Sales](skills/sales/) | 11 | Outreach, pipeline, forecasting, call prep, competitive intel |
| [Finance](skills/finance/) | 9 | Statements, journal entries, reconciliation, SOX, variance |
| [Customer Support](skills/customer-support/) | 7 | Triage, escalation, KB articles, response drafting |
| [Human Resources](skills/human-resources/) | 10 | Hiring, onboarding, comp analysis, performance reviews |
| [Legal](skills/legal/) | 10 | Contract review, compliance, NDA triage, risk assessment |
| [Operations](skills/operations/) | 11 | Runbooks, process docs, capacity planning, risk, vendor review |
| [SEO](skills/seo/) | 6 | Audits, keyword research, content briefs, technical SEO |
| [Productivity](skills/productivity/) | 8 | Task management, meeting notes, daily planning, focus mode |
| [DevTools](skills/devtools/) | 6 | Skill creation, MCP servers, prompt engineering, agents |
| [Bio-Research](skills/bio-research/) | 6 | Single-cell RNA, Nextflow, scientific problem selection |
| [Brand Voice](skills/brand-voice/) | 3 | Brand discovery, voice enforcement, guideline generation |
| [Writing](skills/writing/) | 7 | Blog posts, technical writing, newsletters, academic papers |
| [Education](skills/education/) | 5 | Lesson planning, quizzes, tutoring, curriculum design |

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

All skills are attributed to their original source. See [docs/SOURCING.md](docs/SOURCING.md) for full attribution.

---

## License

MIT License. See [LICENSE](LICENSE) for details.

---

<p align="center">
  <sub>Built with Claude Code. Star this repo if you find it useful!</sub>
</p>
