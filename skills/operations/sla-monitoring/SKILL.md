---
name: sla-monitoring
description: >
  Monitor SLA compliance across services -- uptime, response time, resolution
  time, and breach alerting. Use when tracking service level performance,
  preparing compliance reports, or investigating potential breaches. Trigger
  with "SLA monitoring", "SLA compliance", "are we meeting our SLAs", "uptime
  report", or "service level report".
tags:
  - operations
  - sla
  - monitoring
  - uptime
arguments:
  - name: service
    description: "Service or system to monitor"
    required: false
  - name: period
    description: "Period: last-24h, last-7d, last-30d, last-quarter, custom"
    required: false
---

# SLA Monitoring

Track SLA compliance for uptime, response time, resolution time, and other contracted metrics. Generate compliance reports and investigate breaches.

## Workflow

### Step 1: Define Metrics

Identify SLA commitments: availability/uptime (e.g., 99.9% = max 43.8 min/month downtime), response time (P1: 15 min, P2: 1 hr), resolution time (P1: 4 hrs), throughput, error rate (<0.1%), data freshness. For each: target, measurement methodology, breach consequences, and exclusions.

### Step 2: Collect Data

Pull from monitoring systems (uptime, latency, error rates), incident records (downtime events), ticket systems (response/resolution timestamps), synthetic monitoring (external checks), and maintenance records (for exclusions).

### Step 3: Calculate Compliance

- Uptime = (Total minutes - Unplanned downtime) / Total minutes x 100.
- Response compliance = % of tickets responded within target.
- Resolution compliance = % of incidents resolved within target.
- Budget remaining = downtime/breach allowance left in period.

### Step 4: Identify Breaches

Flag: active breaches (below target), near-misses (within 10% of target), trending risks (degrading trajectory), and recurring patterns. For each breach: when, how long, root cause, notification requirements, and credit implications.

## Output Format

```
## SLA Compliance Report
**Service**: [Name] | **Period**: [Date range]
**Overall**: [COMPLIANT / AT RISK / BREACHED]

### Compliance Summary
| Metric | Target | Actual | Status | Budget Left |
|--------|--------|--------|--------|-------------|
| Uptime | 99.95% | 99.97% | COMPLIANT | 12.6 min |
| P1 Response | 15 min | 11 min avg | COMPLIANT | -- |
| Error Rate | <0.1% | 0.08% | COMPLIANT | 0.02% |

### Downtime Events
| Date | Minutes | Cause | Excluded | Impact |
|------|---------|-------|----------|--------|
| [Date] | 8 | [Cause] | No | [Users] |

### Breaches and Near-Misses
| # | Metric | Date | Actual | Target | Type |
|---|--------|------|--------|--------|------|
| 1 | Uptime | [Date] | 99.91% | 99.95% | BREACH |

### Credit Implications
- [Breach]: [Credit amount per SLA terms]

### Trend Analysis
[3-6 period trend summary]
```

## Examples

**User**: "Are we meeting our SLAs with Enterprise Customer X?"
**Action**: Pull uptime, response, and resolution data for the customer's environment. Calculate compliance, identify breaches, produce report with credit implications.

**User**: "We might have breached our uptime SLA -- investigate"
**Action**: Pull precise downtime data, cross-reference incidents and maintenance windows, apply contractual measurement methodology, determine if breach occurred, calculate credit obligation.

## Best Practices

- Use the SLA measurement methodology defined in the contract, not your preferred method.
- Exclude maintenance only if the SLA permits it and proper notice was given.
- Track downtime budgets proactively -- do not wait until month-end.
- Set internal targets (SLOs) tighter than external SLAs for a safety buffer.
- Investigate near-misses with the same rigor as breaches.
- Automate calculations -- manual computation is error-prone.
- When breaches occur, notify the customer proactively before they discover it.
