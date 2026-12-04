# Customer Support

Skills for customer support operations including ticket triage, response drafting, escalation handling, and knowledge base management.

## Skills

| Skill | Description | Tier |
|-------|-------------|------|
| [customer-escalation](customer-escalation/) | Package escalations for engineering, product, or leadership with full context and impact | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [draft-response](draft-response/) | Draft professional customer-facing responses tailored to situation and relationship | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [customer-research](customer-research/) | Research customer questions across multiple sources with attribution and confidence scoring | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [kb-article](kb-article/) | Draft knowledge base articles from resolved issues or common questions for self-service | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [ticket-triage](ticket-triage/) | Triage and prioritize support tickets with categorization, severity, and routing recommendations | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [sentiment-analysis](sentiment-analysis/) | Analyze customer sentiment from tickets, reviews, and feedback to identify satisfaction trends | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [csat-report](csat-report/) | Generate customer satisfaction reports with score breakdowns, trends, and improvement areas | ![Verified](https://img.shields.io/badge/tier-verified-green) |

## Installation

Install all customer-support skills:
```bash
./scripts/install.sh --category customer-support
```

Or install individual skills:
```bash
cp skills/customer-support/draft-response/SKILL.md ~/.claude/commands/draft-response.md
```

<!-- skills-index:start -->
## Full Skill Index (7)

| Skill | What it does | Source |
|---|---|---|
| [csat-report](csat-report/SKILL.md) | Generate CSAT reports with score trends, driver analysis, improvement recommendations, and industry benchmarks. Use when preparing monthly or quarterly custo... | store original |
| [customer-escalation](customer-escalation/SKILL.md) | Package an escalation for engineering, product, or leadership with full context. Use when a bug needs engineering attention beyond normal support, multiple c... | store original |
| [customer-research](customer-research/SKILL.md) | Multi-source research on a customer question or topic with source attribution. Use when a customer asks something you need to look up, investigating whether ... | store original |
| [draft-response](draft-response/SKILL.md) | Draft a professional customer-facing response tailored to the situation and relationship. Use when answering a product question, responding to an escalation ... | store original |
| [kb-article](kb-article/SKILL.md) | Draft a knowledge base article from a resolved issue or common question. Use when a ticket resolution is worth documenting for self-service, the same questio... | store original |
| [sentiment-analysis](sentiment-analysis/SKILL.md) | Analyze customer sentiment from tickets, reviews, NPS responses, or feedback channels. Identify trends, pain points, and satisfaction drivers. Use when prepa... | store original |
| [ticket-triage](ticket-triage/SKILL.md) | Triage and prioritize a support ticket or customer issue. Use when a new ticket comes in and needs categorization, assigning P1-P4 priority, deciding which t... | store original |
