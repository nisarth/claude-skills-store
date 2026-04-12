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
