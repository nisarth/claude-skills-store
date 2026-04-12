---
name: ticket-triage
description: >
  Triage and prioritize a support ticket or customer issue. Use when a new
  ticket comes in and needs categorization, assigning P1-P4 priority, deciding
  which team should handle it, or checking whether it is a duplicate or known
  issue before routing. Trigger with "triage this ticket", "prioritize this",
  "where should this go", or "is this a duplicate".
tags:
  - customer-support
  - triage
  - prioritization
  - routing
arguments:
  - name: ticket
    description: "Ticket ID, URL, or pasted ticket content to triage"
    required: true
  - name: queue
    description: "Current queue or team context for routing decisions"
    required: false
---

# Ticket Triage

Categorize, prioritize, and route an incoming support ticket. Check for duplicates and known issues before assignment to avoid redundant work.

## Workflow

### Step 1: Read and Classify

Parse the ticket content to determine:

- **Category**: Bug, feature request, how-to question, billing, account management, integration issue, security concern, data request.
- **Product area**: Which feature or module is involved.
- **Severity signal**: Error messages, "production down" language, data loss mentions, urgency cues.
- **Customer tier**: Enterprise, pro, free -- derived from account data.
- **Channel**: Email, chat, phone, social, in-app feedback.

### Step 2: Check for Duplicates

Before routing, search for existing reports:

- **Open tickets**: Search by error message, feature name, and symptom keywords.
- **Known issues**: Check the bug tracker or incident dashboard for active problems.
- **Recent incidents**: Look for ongoing incidents that match the reported behavior.
- **KB articles**: Check if a self-service answer already exists.

If a duplicate or known issue is found, link to it rather than creating a separate investigation.

### Step 3: Assign Priority

Apply the priority matrix based on impact and urgency:

| Priority | Impact | Urgency | Examples |
|----------|--------|---------|----------|
| P1 - Critical | Production down, data loss, security breach | Immediate | Cannot log in, data deleted, payment processing broken |
| P2 - High | Major feature broken, significant workflow disruption | Same day | Reports not generating, integration failing, bulk operations broken |
| P3 - Medium | Feature degraded, workaround available | Next business day | Slow performance, UI glitch with workaround, minor data display error |
| P4 - Low | Cosmetic, enhancement, minor inconvenience | Within a week | Typo in UI, feature suggestion, documentation gap |

Adjust priority upward for:
- Enterprise or high-ARR accounts (one tier bump).
- Issues affecting multiple customers (one tier bump).
- Approaching or breached SLA (one tier bump).
- Security-related concerns (minimum P2).

### Step 4: Route to Team

Determine the right team based on category and required expertise:

| Category | Primary Team | Escalation Path |
|----------|-------------|-----------------|
| Bug (reproducible) | Engineering | Engineering Lead |
| Bug (intermittent) | Support L2 | Engineering |
| Feature request | Product | Product Lead |
| How-to question | Support L1 | Support L2 |
| Billing/account | Billing | Finance |
| Security concern | Security | CISO |
| Integration issue | Integrations | Engineering |
| Data request | Support L2 | Data Engineering |

### Step 5: Produce Triage Summary

Document the triage decision for the ticket record.

## Output Format

```
## Triage Summary

**Ticket**: <ID>
**Received**: <date/time>
**Customer**: <name> | <tier>

### Classification
- **Category**: <category>
- **Product Area**: <feature/module>
- **Priority**: P1 / P2 / P3 / P4
- **Priority Rationale**: <why this priority level>

### Duplicate Check
- **Duplicates found**: Yes / No
- **Related tickets**: <IDs or "none">
- **Known issue**: <bug ID or "none">
- **KB article**: <link or "none">

### Routing
- **Assigned to**: <team>
- **Reason**: <why this team>
- **SLA target**: <response time based on priority>

### Quick Summary
<1-2 sentence description for the receiving team>

### Recommended Action
<specific next step: respond with KB link, investigate, escalate, merge with existing>
```

## Examples

**User**: "Triage this: customer says their dashboard shows wrong numbers since yesterday"
**Action**: Classify as bug, check for known data issues, assign P2 for data accuracy, route to engineering, check for similar reports.

**User**: "New ticket from Acme Corp -- they want to export data in Parquet format"
**Action**: Classify as feature request, assign P4, route to product, note the enterprise tier for prioritization context.

**User**: "Is this a dup? Customer can't log in with Google SSO"
**Action**: Search for open SSO tickets and known auth issues, determine if this matches an existing problem, link or create new based on findings.

## Best Practices

- Triage quickly. The goal is fast, accurate routing -- not solving the problem at this stage.
- Check for duplicates before assigning priority. If 10 customers reported the same issue, it may already be tracked as a P1.
- Include the priority rationale so reviewers can adjust without re-investigating.
- Do not over-prioritize. If everything is P1, nothing is. Reserve critical priority for genuine production-impacting issues.
- When in doubt between two priority levels, consider the customer tier and whether a workaround exists.
- Tag tickets consistently with category and product area to enable reporting and trend analysis.
- For ambiguous tickets, ask one clarifying question rather than guessing incorrectly and misrouting.
