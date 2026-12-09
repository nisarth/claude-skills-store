---
name: my-proposal
description: >-
  Write a client proposal in the user's own format, voice and prices: brief, scope, packages,
  timeline, price table, terms, next steps, saved as Word (.docx) and markdown in the client's
  folder. Use when the user says "write a proposal for", "send a quote to", "proposal for
  <client>", or "turn this brief into a proposal". Drafts only; never sends.
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [my-business, proposal, quote, sales, docx]
---

# My Proposal

## Step 1: Gather
- Profile: `profile/proposal-format.md`, `services.md`, `pricing.md`, `brand-voice.md` (missing pieces: offer `business-profile-setup`)
- Client: `clients/<client>/BRIEF.md` (create with `client-context` if new) and any notes the user pasted
- Pressure-test the brief with `grill-the-brief` if goals or budget are unclear

## Step 2: Scope and price
Run `my-services` to produce the scope and price table. Unknown prices stay `TBD`.

## Step 3: Write
Follow `proposal-format.md` section order. Default if none: 1) their goal in their words, 2) our recommendation, 3) scope and deliverables, 4) timeline, 5) investment table, 6) what we need from you, 7) terms, 8) next step. Write in `my-brand-voice`; one page summary first for busy readers. Use real case results only if the user provides them.

## Step 4: Produce files
Save `clients/<client>/proposals/<yyyy-mm-dd>-proposal.md`, then build the .docx with `office-files-playbook` (use `templates/proposal.docx` if it exists). Run `human-touch` and `quality-gate`.

## Output
File paths, the price total, and open `TBD` items. Do not email or share; the user sends it.

## Related Skills
`my-services`, `client-proposal-generator`, `sow-generator`, `contract-redliner`, `office-files-playbook`
