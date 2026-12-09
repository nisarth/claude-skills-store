---
name: my-services
description: >-
  Answer and plan with the user's real services, packages, process and prices from
  ops/profile/services.md and pricing.md: scope a request, pick the right package, estimate
  time and cost, spot out-of-scope asks. Use when the user says "what should I quote",
  "which package fits", "scope this", "is this in scope", "estimate this job", or before
  writing any proposal or quote.
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [my-business, services, pricing, scoping, quotes]
---

# My Services

## Step 1: Load
Read `profile/services.md` and `profile/pricing.md` from the ops folder. If missing, offer `business-profile-setup` (services and pricing sections).

## Step 2: Scope the request
1. Restate what the client wants in one paragraph
2. Map it to services and packages; list deliverables
3. Flag anything not in `services.md` as out of scope or a custom add-on
4. List what the client must provide (content, logins handled by them, approvals)
5. Note risks (unclear content ownership, migrations, tight dates)

## Step 3: Price it
Use only prices and rates from `pricing.md`. For custom work, show the calculation (hours x rate) and mark it as an estimate for the user to confirm. Never invent a price; if one is missing, write `TBD` and ask.

## Output Format
| Item | Package or custom | Deliverables | Time | Price |
|---|---|---|---|---|
Then: total, payment terms from `pricing.md`, assumptions, out-of-scope list, questions for the client.

## Related Skills
`my-proposal`, `client-proposal-generator`, `sow-generator`, `trade-quote-builder`, `job-profitability-analyzer`
