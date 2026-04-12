---
name: brief
description: >
  Generate contextual briefings for legal work -- daily summary, topic research,
  or incident response preparation. Use when starting your day and need a scan
  of legal-relevant items, when researching a specific legal question, or when
  preparing legal context for an incident. Trigger with "legal brief", "daily
  legal summary", "research this legal topic", or "brief me on".
tags:
  - legal
  - briefing
  - research
arguments:
  - name: type
    description: "Briefing type: daily, topic-research, or incident-response"
    required: false
  - name: topic
    description: "Specific topic, question, or incident to brief on"
    required: false
---

# Legal Briefing Generator

Generate structured legal briefings tailored to context -- daily summaries, deep-dive topic research with authorities, or rapid incident response preparation with exposure analysis.

## Workflow

### Step 1: Determine Briefing Type

- **Daily summary**: Scan connected sources for legal-relevant items due today or this week. Surface deadlines, pending approvals, and new inbound matters.
- **Topic research**: Research a specific legal question. Identify applicable statutes, regulations, and internal precedent. Provide balanced analysis with risk factors.
- **Incident response prep**: Assemble legal context for an incident -- preservation obligations, notification requirements, privilege considerations, and regulatory exposure.

### Step 2: Gather Source Material

- **Daily**: Calendar events, flagged emails, contract deadlines within 14 days, pending signatures, open action items.
- **Topic research**: Internal knowledge bases, playbooks, prior memos, governing jurisdiction, and regulatory framework.
- **Incident response**: Nature of incident, affected data/systems, jurisdictions, breach notification laws, litigation hold requirements.

### Step 3: Analyze and Prioritize

- Rank items by urgency: immediate, this week, informational.
- Flag regulatory deadlines with penalties for non-compliance.
- Identify items requiring outside counsel. Note privilege concerns.
- For topic research, distinguish settled law from areas of uncertainty.

### Step 4: Structure the Briefing

Conclude with concrete next steps, decisions needed, escalation recommendations, and follow-up research.

## Output Format

```
## Legal Briefing: [Type]
**Date**: [YYYY-MM-DD] | **Scope**: [Daily / Topic / Incident]

### Executive Summary
[2-3 sentence overview of key findings and most urgent items]

### Priority Items
| # | Item | Urgency | Owner | Deadline |
|---|------|---------|-------|----------|
| 1 | [Description] | IMMEDIATE | [Name] | [Date] |

### Analysis
[Detailed findings organized by sub-topic]

### Recommended Actions
1. [Action] -- Owner: [Name] -- By: [Date]
```

## Examples

**User**: "Brief me on what's happening today"
**Action**: Generate a daily legal summary scanning calendar, email, and contract deadlines. Prioritize by urgency and flag anything requiring immediate attention.

**User**: "Research our obligations under CPRA for employee data"
**Action**: Produce a topic research briefing covering CPRA applicability, exemption sunset dates, required disclosures, and comparison to current privacy notice.

**User**: "We had a data breach last night -- prep me for the legal response"
**Action**: Generate an incident response briefing with preservation obligations, breach notification statutes by jurisdiction, notification timelines, and privilege protocol.

## Best Practices

- Always state the date and scope so the briefing can be filed and referenced later.
- For daily briefings, lead with deadlines that carry financial or regulatory penalties.
- For topic research, present both sides of uncertain questions and note confidence level.
- For incident response, front-load the earliest mandatory notification deadline.
- When citing regulations, include the specific section number and a plain-language summary.
- Include enough context that someone reading cold can act without further research.
