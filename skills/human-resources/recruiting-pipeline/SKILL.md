---
name: recruiting-pipeline
description: >
  Track and manage recruiting pipeline stages. Trigger with "recruiting
  update", "candidate pipeline", "how many candidates", "hiring status",
  or when the user discusses sourcing, screening, interviewing, or
  extending offers.
tags:
  - human-resources
  - recruiting
  - pipeline
  - hiring-metrics
arguments:
  - name: role
    description: "Job title or requisition to report on"
    required: false
  - name: report_type
    description: "Report type: status, metrics, bottleneck, forecast"
    required: false
  - name: data
    description: "Path to ATS export or pipeline data file (CSV/XLSX)"
    required: false
---

# Recruiting Pipeline

Track recruiting pipeline status, analyze stage conversion rates, identify bottlenecks, forecast time-to-fill, and generate hiring metrics reports.

## Workflow

### Step 1: Define Pipeline Stages

Use the standard recruiting funnel (customize if the user has a different process):

1. **Sourced/Applied**: Candidate identified or application received
2. **Recruiter Screen**: Initial recruiter phone screen
3. **Hiring Manager Screen**: HM review of candidate
4. **Technical/Skills Assessment**: Technical interview, take-home, or skills test
5. **Onsite/Final Round**: Full interview loop
6. **Offer Extended**: Formal offer sent
7. **Offer Accepted**: Candidate accepted
8. **Started**: Candidate began employment

Track exits at each stage:
- Rejected (by company)
- Withdrawn (by candidate)
- No response / ghosted

### Step 2: Gather Pipeline Data

Collect data from available sources:

- **ATS export**: Parse CSV/XLSX with candidate stage, dates, source
- **Manual input**: User provides counts per stage
- **Requisition details**: Role, team, hiring manager, open date, target start

Build the pipeline snapshot:
- Candidates at each stage (current count)
- Movement since last update (new entries, advances, exits)
- Days in current stage per candidate (flag stale candidates)
- Source breakdown (referral, inbound, outbound, agency)

### Step 3: Calculate Metrics

**Conversion rates (stage-to-stage):**
- Application to screen rate
- Screen to interview rate
- Interview to offer rate
- Offer to acceptance rate
- Overall funnel yield (applications per hire)

**Velocity metrics:**
- Time-to-fill (requisition open to start date)
- Time-in-stage (days candidates spend at each stage)
- Sourcing-to-offer cycle time
- Offer response time (days from offer to decision)

**Quality metrics:**
- Source quality (conversion rates by source)
- Interviewer pass-through rates (by interviewer)
- Offer acceptance rate
- 90-day retention of hires

**Volume metrics:**
- Applications per week
- Screens per week
- Interviews per week
- Offers per week

### Step 4: Identify Bottlenecks

Flag pipeline problems:

- **Stage stalls**: Candidates stuck in a stage beyond threshold (e.g., >5 days at recruiter screen)
- **Conversion drops**: Stages with conversion below benchmark
- **Capacity constraints**: Interviewer availability limiting throughput
- **Source underperformance**: Channels with high volume but low conversion
- **Offer declines**: Pattern of losing candidates at offer stage
- **Candidate ghosting**: High no-response rates at any stage

### Step 5: Generate Report

Produce a report tailored to the audience:

- **Recruiter**: Tactical view with action items per candidate
- **Hiring manager**: Role-specific status with candidate summaries
- **HR leadership**: Aggregate metrics with trends and forecasts
- **Executive**: Summary dashboard with key numbers and risks

## Output Format

```
## Recruiting Pipeline Report

**Date**: [date]
**Scope**: [specific role / all open roles / department]
**Open Requisitions**: [count]

### Pipeline Snapshot

| Stage                  | Count | Avg Days in Stage | Conv Rate |
|-----------------------|-------|-------------------|-----------|
| Sourced/Applied        | XX    | X.X               | --        |
| Recruiter Screen       | XX    | X.X               | XX%       |
| HM Screen              | XX    | X.X               | XX%       |
| Technical Assessment   | XX    | X.X               | XX%       |
| Final Round            | XX    | X.X               | XX%       |
| Offer Extended         | XX    | X.X               | XX%       |
| Offer Accepted         | XX    | X.X               | XX%       |
| **Total Active**       | **XX**|                   |           |

### Key Metrics
| Metric                    | Current | Benchmark | Status  |
|--------------------------|---------|-----------|---------|
| Time-to-Fill (median)     | XX days | XX days   | On/Off  |
| Offer Acceptance Rate     | XX%     | >XX%      | On/Off  |
| Funnel Yield              | XX:1    | XX:1      | On/Off  |
| Cost-per-Hire             | $X,XXX  | $X,XXX    | On/Off  |

### Bottlenecks
1. **[Bottleneck]**: [Description, impact, recommended action]
2. **[Bottleneck]**: [Description, impact, recommended action]

### Source Performance
| Source      | Candidates | Hires | Conv Rate | Cost/Hire |
|------------|-----------|-------|-----------|-----------|
| Referral    | XX        | X     | XX%       | $XXX      |
| Inbound     | XX        | X     | XX%       | $XXX      |
| Outbound    | XX        | X     | XX%       | $XXX      |
| Agency      | XX        | X     | XX%       | $X,XXX    |

### Forecast
- Projected hires this month: X
- Projected time-to-fill remaining reqs: X-X weeks
- Pipeline health: HEALTHY / AT RISK / CRITICAL

### Action Items
- [ ] [Action 1 with owner and deadline]
- [ ] [Action 2 with owner and deadline]
```

## Examples

**User**: "Where are we on hiring for the 3 open engineering roles?"
**Action**: Pull pipeline data for engineering requisitions, show candidates at each stage, flag any stalled candidates, and forecast expected fill dates.

**User**: "Our offer acceptance rate dropped. What's going on?"
**Action**: Analyze offer-stage data for the past quarter, compare to prior periods, identify patterns (comp competitiveness, process length, candidate experience), and recommend fixes.

**User**: "Here's our ATS export. Give me a recruiting dashboard."
**Action**: Parse the data file, calculate all pipeline metrics, identify top bottlenecks, compare source performance, and produce a comprehensive dashboard.

## Best Practices

- Refresh pipeline data at least weekly. Stale data leads to stale candidates and missed opportunities.
- Track time-in-stage, not just total time-to-fill. A 45-day fill time is fine if stages are flowing; it is a problem if candidates sit 20 days waiting for interviewer availability.
- Referrals typically convert at 3-5x the rate of inbound applications. If referral volume is low, the referral program needs attention.
- Set stage SLAs (e.g., recruiter screen within 48 hours of application, offer within 24 hours of final interview) and measure compliance.
- Candidate experience degrades after 2 weeks in-process. Every additional week of process loses candidates to competing offers.
- Offer acceptance rate below 80% signals a compensation or candidate experience problem. Investigate before adding more top-of-funnel volume.
- Source attribution should credit the original source, not the last touchpoint. A referral who also applied on the website is a referral.
- Agency cost-per-hire is typically 3-5x internal. Track agency usage as a percentage of hires and set targets to reduce dependency.
- Report on diversity at each pipeline stage, not just at hire. Drop-off at specific stages reveals where bias may exist.
