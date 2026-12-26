# Legal

Skills for legal workflows including contract review, compliance checks, NDA triage, risk assessment, and legal briefing preparation.

## Skills

| Skill | Description | Tier |
|-------|-------------|------|
| [brief](brief/) | Generate contextual briefings for legal work including daily summaries and topic research | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [compliance-check](compliance-check/) | Run compliance checks on proposed actions surfacing applicable regulations and approvals | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [legal-response](legal-response/) | Generate responses to common legal inquiries using templates with escalation checks | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [legal-risk-assessment](legal-risk-assessment/) | Assess and classify legal risks using severity-by-likelihood framework with escalation criteria | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [meeting-briefing](meeting-briefing/) | Prepare structured briefings for meetings with legal relevance and action item tracking | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [review-contract](review-contract/) | Review contracts against negotiation playbooks, flag deviations, and generate redlines | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [signature-request](signature-request/) | Prepare and route documents for e-signature with pre-signature checklists and signing order | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [triage-nda](triage-nda/) | Rapidly triage incoming NDAs as green, yellow, or red with embedded clause analysis | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [vendor-check](vendor-check/) | Check vendor agreement status across CLM, CRM, and document storage with gap analysis | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [ip-review](ip-review/) | Review intellectual property matters including patent, trademark, and trade secret analysis | ![Verified](https://img.shields.io/badge/tier-verified-green) |

## Installation

Install all legal skills:
```bash
./scripts/install.sh --category legal
```

Or install individual skills:
```bash
cp skills/legal/review-contract/SKILL.md ~/.claude/commands/review-contract.md
```

<!-- skills-index:start -->
## Full Skill Index (13)

| Skill | What it does | Source |
|---|---|---|
| [ai-disclosure-policy](ai-disclosure-policy/SKILL.md) | Decide when and how your product and communications must (or should) label AI-generated content, and write the disclosure policy - surface-by-surface rules, ... | mohitagw15856/pm-claude-skills |
| [brief](brief/SKILL.md) | Generate contextual briefings for legal work -- daily summary, topic research, or incident response preparation. Use when starting your day and need a scan o... | store original |
| [compliance-check](compliance-check/SKILL.md) | Run a compliance check on a proposed action, product feature, or business initiative, surfacing applicable regulations, required approvals, and risk areas. U... | store original |
| [ip-review](ip-review/SKILL.md) | Review intellectual property considerations including patent landscape, trademark conflicts, open source license compliance, and trade secret protection. Use... | store original |
| [legal-response](legal-response/SKILL.md) | Draft responses to common legal inquiries using templates with built-in escalation checks for situations requiring senior counsel. Use when responding to dat... | store original |
| [legal-risk-assessment](legal-risk-assessment/SKILL.md) | Assess and classify legal risks using a severity-by-likelihood framework with escalation criteria. Use when evaluating contract risk, assessing deal exposure... | store original |
| [meeting-briefing](meeting-briefing/SKILL.md) | Prepare structured briefings for meetings with legal relevance. Use when preparing for contract negotiations, board meetings, compliance reviews, or any meet... | store original |
| [privacy-policy-drafter](privacy-policy-drafter/SKILL.md) | Draft a clear, plain-language privacy policy tailored to what a product actually collects and does with data. Use when asked to write a privacy policy, draft... | mohitagw15856/pm-claude-skills |
| [return-refund-policy](return-refund-policy/SKILL.md) | Write a clear, fair returns, refunds & exchanges policy for an online store. Use when asked to write a return policy, refund/exchange policy, or store return... | mohitagw15856/pm-claude-skills |
| [review-contract](review-contract/SKILL.md) | Review a contract against the organization's negotiation playbook -- flag deviations, generate redlines, and provide business impact analysis. Use when revie... | store original |
| [signature-request](signature-request/SKILL.md) | Prepare and route a document for e-signature -- run a pre-signature checklist, configure signing order, and send for execution. Use when a contract is finali... | store original |
| [triage-nda](triage-nda/SKILL.md) | Rapidly triage an incoming NDA and classify it as GREEN (standard approval), YELLOW (counsel review), or RED (full legal review). Screens for embedded non-co... | store original |
| [vendor-check](vendor-check/SKILL.md) | Check the status of existing agreements with a vendor across CLM, CRM, email, and document storage -- with gap analysis and upcoming deadlines. Use when onbo... | store original |
