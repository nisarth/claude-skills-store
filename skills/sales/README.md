# Sales

Skills for sales workflows including prospecting, pipeline management, call preparation, competitive intelligence, and deal execution.

## Skills

| Skill | Description | Tier |
|-------|-------------|------|
| [account-research](account-research/) | Research companies and contacts for actionable sales intelligence and talking points | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [pipeline-review](pipeline-review/) | Analyze pipeline health, prioritize deals, flag risks, and generate weekly action plans | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [forecast](forecast/) | Generate weighted sales forecasts with best/likely/worst scenarios and gap-to-quota analysis | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [draft-outreach](draft-outreach/) | Research prospects then draft personalized cold outreach emails and sequences | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [competitive-intelligence](competitive-intelligence/) | Research competitors and build interactive battlecards with comparison matrices | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [call-summary](call-summary/) | Process call notes or transcripts into action items, follow-up emails, and CRM updates | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [daily-briefing](daily-briefing/) | Start the day with a prioritized sales briefing covering meetings, deals, and tasks | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [call-prep](call-prep/) | Prepare for sales calls with account context, attendee research, and suggested agenda | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [create-an-asset](create-an-asset/) | Generate tailored sales assets like landing pages, one-pagers, and workflow demos | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [proposal-generator](proposal-generator/) | Draft customized proposals with scope, pricing, timeline, and terms sections | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [objection-handling](objection-handling/) | Build objection-handling playbooks with responses for common sales pushbacks | ![Verified](https://img.shields.io/badge/tier-verified-green) |

## Installation

Install all sales skills:
```bash
./scripts/install.sh --category sales
```

Or install individual skills:
```bash
cp skills/sales/account-research/SKILL.md ~/.claude/commands/account-research.md
```

<!-- skills-index:start -->
## Full Skill Index (18)

| Skill | What it does | Source |
|---|---|---|
| [account-research](account-research/SKILL.md) | Research companies and contacts for actionable sales intelligence. Uses web search, CRM data, LinkedIn signals, and recent news. Trigger phrases: "research t... | store original |
| [call-prep](call-prep/SKILL.md) | Prepare for sales calls with account context, attendee research, suggested agenda, discovery questions, and talking points. Trigger phrases: "prep me for my ... | store original |
| [call-summary](call-summary/SKILL.md) | Process call notes or transcripts -- extract action items, draft follow-up email, and generate an internal summary. Trigger phrases: "summarize this call", "... | store original |
| [cold-email-deliverability](cold-email-deliverability/SKILL.md) | Reviews a cold email draft and its sending setup for deliverability - SPF/DKIM/DMARC alignment, sender reputation and complaint risk, body mechanics (length,... | mbfinotti/sales-skills |
| [cold-email-subject-line-tester](cold-email-subject-line-tester/SKILL.md) | Generates, scores, and split-tests email subject lines, producing angle-distinct variants, a numeric scorecard, and a test plan with sample size and decision... | mbfinotti/sales-skills |
| [competitive-intelligence](competitive-intelligence/SKILL.md) | Research competitors, build battlecards with comparison matrices, objection responses, and win/loss patterns. Trigger phrases: "competitive intel", "build a ... | store original |
| [create-an-asset](create-an-asset/SKILL.md) | Generate tailored sales assets -- one-pagers, landing pages, pitch decks, case study summaries, and workflow demos for specific prospects. Trigger phrases: "... | store original |
| [daily-briefing](daily-briefing/SKILL.md) | Generate a morning sales briefing with today's meetings, priority deals, tasks due, pipeline alerts, and key account updates. Trigger phrases: "morning brief... | store original |
| [draft-outreach](draft-outreach/SKILL.md) | Research prospects then draft personalized cold outreach -- email, LinkedIn messages, and phone scripts. Trigger phrases: "draft outreach to", "write a cold ... | store original |
| [forecast](forecast/SKILL.md) | Generate sales forecasts with weighted pipeline, best/likely/worst scenarios, commit vs. upside breakdown, and gap-to-quota analysis. Trigger phrases: "sales... | store original |
| [objection-handling](objection-handling/SKILL.md) | Build objection handling playbooks with common objections, response frameworks, supporting evidence, and competitive positioning. Trigger phrases: "objection... | store original |
| [outreach-daily-run](outreach-daily-run/SKILL.md) | Run a small, safe daily cold outreach routine for a freelancer or small studio: check replies and bounces, send follow-ups first, find and verify a few leads... | store original |
| [pipeline-review](pipeline-review/SKILL.md) | Analyze pipeline health -- prioritize deals, flag risks, identify stale opportunities, and generate a weekly action plan. Trigger phrases: "pipeline review",... | store original |
| [proposal-generator](proposal-generator/SKILL.md) | Generate sales proposals with executive summary, solution overview, pricing, implementation timeline, and ROI analysis. Trigger phrases: "generate a proposal... | store original |
| [sales-discovery-questions](sales-discovery-questions/SKILL.md) | Builds a sequenced sales discovery question set - pain, root cause, impact, urgency - for a specific deal or persona, sized to the call length, with follow-u... | mbfinotti/sales-skills |
| [sales-icp-definition](sales-icp-definition/SKILL.md) | Defines the company's ideal customer profile (ICP) at sales-leadership altitude - the firmographic, technographic, behavioral and intent criteria, a weighted... | mbfinotti/sales-skills |
| [sales-outbound-sequence](sales-outbound-sequence/SKILL.md) | Plans a touch-by-touch outbound cadence - which channel on which day, touch count, spacing, channel mix, multi-threading, exit and stop rules, recycle and re... | mbfinotti/sales-skills |
| [sales-outreach-personalization](sales-outreach-personalization/SKILL.md) | Turns prospect signals into 2-3 ranked personalization angles for outreach, each pairing a dated, sourced signal with the problem it implies, a one-line hook... | mbfinotti/sales-skills |
