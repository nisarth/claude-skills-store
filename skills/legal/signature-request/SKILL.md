---
name: signature-request
description: >
  Prepare and route a document for e-signature -- run a pre-signature checklist,
  configure signing order, and send for execution. Use when a contract is finalized
  and ready to sign, verifying entity names and signature blocks, or configuring
  multi-party signing. Trigger with "send for signature", "signature request",
  "route for signing", or "e-signature".
tags:
  - legal
  - signature
  - e-signature
  - execution
arguments:
  - name: document
    description: "The document to be signed"
    required: true
  - name: signers
    description: "List of signers with names and roles"
    required: false
---

# Signature Request Preparation

Prepare documents for e-signature by running a pre-signature checklist, configuring signing order and routing, and verifying all prerequisites.

## Workflow

### Step 1: Pre-Signature Checklist

- **Final version**: Confirmed with all negotiated changes incorporated.
- **Entity names**: Match official registered names for all parties.
- **Signature blocks**: Signer name, title, and entity correct.
- **Dates**: Effective date, term dates, milestones verified.
- **Exhibits**: All referenced exhibits attached and complete.
- **Internal approvals**: Legal, finance, and business approvals obtained.
- **Authority**: Each signer authorized for this contract type and value.
- **Clean copy**: Draft watermarks, track changes, and comments removed.

### Step 2: Configure Signing Order

- **Sequential**: Counterparty signs first, then internal signer. Use when one signature depends on another.
- **Parallel**: All signers receive simultaneously. Use for independent signers or time-sensitive execution.
- **Hybrid**: Mix of sequential and parallel for multi-party agreements.

Roles: Signer, Initialer, Approver (review only), CC/Observer.

### Step 3: Set Notifications and Deadlines

- Envelope expiration (default: 14 days), reminders (default: every 3 days).
- Completion notifications for stakeholders.
- Post-execution filing location (CLM, matter folder).

## Output Format

```
## Signature Request
**Document**: [Title] | **Date**: [YYYY-MM-DD]

### Pre-Signature Checklist
- [x] Final version confirmed (v[X])
- [x] Entity names verified
- [x] Signature blocks correct
- [x] Exhibits attached ([N] total)
- [x] Internal approvals obtained
- [ ] Draft markings removed

### Signing Order
| Order | Signer | Title | Entity | Role | Email |
|-------|--------|-------|--------|------|-------|
| 1 | [Name] | [Title] | [Entity] | Signer | [email] |

### Configuration
- Order: [Sequential / Parallel] | Expiration: [X days]
- Post-execution filing: [Location]
```

## Examples

**User**: "Send the Acme Corp MSA for signature"
**Action**: Run pre-signature checklist, verify entities and authority, configure sequential signing (Acme first), set 14-day expiration with 3-day reminders.

**User**: "The board resolution needs all directors' signatures today"
**Action**: Configure parallel signing for all directors, set 24-hour expiration, enable hourly reminders, flag urgency in cover message.

## Best Practices

- Never send without completing the pre-signature checklist. Entity name errors can invalidate the agreement.
- Have the counterparty sign first to retain the option not to countersign.
- Verify signer authority against the delegation of authority matrix for the contract value.
- After execution, file the fully executed copy and set reminders for key dates.
- For multi-entity agreements, triple-check each entity's signer and signature block match.
