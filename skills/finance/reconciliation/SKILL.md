---
name: reconciliation
description: >
  Reconcile accounts by comparing GL balances to subledgers, bank statements, or third-party data.
  Use when performing bank reconciliations, GL-to-subledger recs, intercompany reconciliations,
  or identifying and categorizing reconciling items. Trigger with "reconcile", "bank rec",
  "account reconciliation", "reconciling items", or "GL to subledger".
tags:
  - finance
  - accounting
  - reconciliation
  - controls
arguments:
  - name: account
    description: "Account or type to reconcile (e.g., 'cash', 'AR', 'intercompany', 'prepaids')"
    required: false
  - name: period
    description: "Reconciliation period end date (e.g., 2026-03-31)"
    required: false
  - name: type
    description: "Reconciliation type: bank, subledger, intercompany, or third-party"
    required: false
---

# Account Reconciliation

Reconcile account balances by comparing the general ledger to supporting sources: bank statements, subledger reports, third-party confirmations, or intercompany counterparts. Identify, categorize, and resolve reconciling differences.

## Workflow

### Step 1: Identify the Reconciliation Parameters

Gather the required inputs:

- **Account**: GL account number, name, and balance.
- **Source**: What the GL is being reconciled to (bank statement, subledger, counterparty).
- **Period end**: The as-of date for the reconciliation.
- **Currency**: Functional currency and whether FX translation applies.
- **Prior period**: Last reconciled balance and any carryforward items.

### Step 2: Obtain and Compare Balances

Pull the two data sources to compare:

**GL Side**:
- Ending GL balance per the trial balance.
- Detail of transactions posted during the period.

**Source Side**:
- Bank statement ending balance, subledger total, or counterparty confirmation.
- Detail of transactions from the source.

Calculate the initial difference: GL balance minus source balance.

### Step 3: Identify Reconciling Items

Categorize all differences into standard types:

**Timing Differences** (self-resolving):
- Outstanding checks (issued but not yet cleared).
- Deposits in transit (recorded but not yet credited by bank).
- Invoices posted in GL but not yet received by counterparty.
- Month-end cutoff items that will clear in the next period.

**Permanent Differences** (require action):
- Bank fees or interest not yet recorded in GL.
- Errors in GL posting (wrong amount, wrong account, wrong period).
- Duplicate transactions.
- Missing transactions (in source but not in GL, or vice versa).
- Unauthorized or unrecognized transactions.

**Prior Period Carryforward**:
- Items from the prior reconciliation that have not yet cleared.
- Aged items requiring follow-up or write-off.

### Step 4: Resolve and Escalate

For each permanent difference:

- **Record**: Post correcting journal entries for GL errors.
- **Investigate**: Research unrecognized items with supporting documentation.
- **Escalate**: Flag items above a materiality threshold or older than 60 days.
- **Write-off**: Propose write-off for immaterial aged items with approval.

### Step 5: Document and Certify

Complete the reconciliation workpaper with sign-off.

## Output Format

```
## Account Reconciliation

**Account**: [Number] - [Name]
**Period end**: [YYYY-MM-DD]
**Prepared by**: [Name] | **Date**: [YYYY-MM-DD]
**Reviewed by**: [Name] | **Date**: [YYYY-MM-DD]

### Balance Comparison
| Source                          | Amount         |
|---------------------------------|---------------|
| GL ending balance               | $1,245,678.90 |
| Bank / subledger / counterparty | $1,238,432.15 |
| **Difference**                  | **$7,246.75** |

### Reconciling Items
| # | Type     | Description                    | Amount      | Age  | Status       | Action Required    |
|---|----------|--------------------------------|-------------|------|--------------|--------------------|
| 1 | Timing   | Outstanding check #4521        | ($3,200.00) | 5d   | Expected     | Monitor            |
| 2 | Timing   | Deposit in transit 03/31       | $2,500.00   | 1d   | Expected     | Confirm clearance  |
| 3 | Permanent| Bank fee - March               | ($46.75)    | 0d   | Open         | Post JE            |
| 4 | Permanent| Duplicate payment to vendor    | ($8,000.00) | 15d  | Investigating| Contact vendor     |
| 5 | Carryfw  | Outstanding check #4102 (Feb)  | ($500.00)   | 35d  | Stale        | Void and reissue   |

### Reconciled Balance
| Description                               | Amount         |
|-------------------------------------------|---------------|
| GL ending balance                          | $1,245,678.90 |
| Less: outstanding checks                  | ($3,700.00)   |
| Add: deposits in transit                   | $2,500.00     |
| Less: unrecorded bank fees                | ($46.75)      |
| **Adjusted GL balance**                   | **$1,244,432.15** |
| Bank / source balance                     | $1,238,432.15 |
| **Remaining unreconciled difference**     | **$6,000.00** |
| Memo: duplicate payment under investigation| ($8,000.00)  |

### Certification
- [ ] All reconciling items are supported with documentation
- [ ] Items older than 30 days have been investigated
- [ ] Correcting journal entries have been posted or queued
- [ ] Reconciliation is complete and balanced within tolerance
```

## Examples

**User**: "Reconcile our operating cash account for March 2026"
**Action**: Compare the GL cash balance to the bank statement, identify timing differences and permanent items, and produce the reconciliation workpaper.

**User**: "We have a $50K intercompany difference between US and UK entities"
**Action**: Break down the difference by transaction, identify timing and FX items, and recommend resolution steps.

**User**: "Show me all aged reconciling items over 60 days"
**Action**: Pull carryforward items from prior reconciliations, flag anything over 60 days, and recommend disposition (investigate, write-off, or escalate).

## Best Practices

- Reconcile monthly at minimum; high-risk accounts (cash, revenue) may require more frequent reconciliation.
- Always start with the prior period reconciliation to carry forward uncleared items.
- Set a materiality threshold; differences below the threshold can be noted but do not require investigation.
- Age all reconciling items and escalate anything unresolved beyond 60 days.
- For bank reconciliations, always review the outstanding check list for stale items (typically >90 days).
- Intercompany reconciliations should net to zero after eliminations; any difference indicates a booking error.
- Document the source of every reconciling item; a reconciliation without supporting detail is incomplete.
