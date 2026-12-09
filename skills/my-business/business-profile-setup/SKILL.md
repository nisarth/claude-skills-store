---
name: business-profile-setup
description: >-
  One-time interview that captures how YOUR business works (brand voice, services, packages,
  prices, process, report and proposal formats, clients) and saves it as local profile files
  that every other skill reads. Run it first, then re-run any section to update it. Use when
  the user says "set up my profile", "learn my business", "learn my writing style", "update my
  prices", "update my services", or when a my-* skill finds no profile.
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [my-business, profile, setup, brand-voice, services, pricing]
---

# Business Profile Setup

Generic skills write generic work. This skill teaches them your business once, in plain files you own.

## Where the profile lives (the ops folder)
Use the first that exists: the `OPS_HOME` environment variable; an `ops/` folder in the current folder or any parent folder; otherwise ask the user where to create it (suggest the workspace root, for example `D:\projects\ops`). Never store it in a git repository that is pushed to a public remote.

```
ops/
  profile/
    business.md       who you are, audience, positioning, contact basics (no passwords)
    brand-voice.md    tone rules, words you use and avoid, before/after examples
    services.md       services, packages, deliverables, process, what you do not do
    pricing.md        rates, package prices, payment terms, currency, discounts policy
    report-format.md  monthly client report sections, KPIs, branding
    proposal-format.md proposal structure, terms, validity, signature block
    samples/          3 to 5 real emails, posts, proposals or reports (source for voice)
  clients/<client>/   one folder per client (see client-context)
  templates/          .docx / .pptx / .xlsx templates if you have them
  TODAY.md  WEEK.md  TASKS.md
```

## Interview (one section at a time, skip what the user already gave)
1. **Business**: name as used publicly, what you do in one sentence, ideal clients, locations served, top 3 differentiators.
2. **Voice**: ask for samples in `ops/profile/samples/` (or pasted). From them, write `brand-voice.md` with: 5 tone traits as "we are / we are not" pairs, sentence style (length, formality, contractions, emoji yes/no), words and phrases to use, words to avoid, how you greet and sign off, and 3 before/after rewrites. Confirm with the user.
3. **Services**: each service with deliverables, timeline, what the client provides, and exclusions. Your build or delivery process step by step.
4. **Pricing**: rates and packages exactly as the user states them. Never invent or "suggest" prices into this file; mark unknowns as `TBD`.
5. **Report format**: sections, KPIs per service (for example traffic, rankings, leads, conversions), period, file type (Word or PowerPoint), branding.
6. **Proposal format**: sections, standard terms, payment schedule, validity period, how to accept.
7. **Clients**: list current clients; for each, offer to create `ops/clients/<client>/` with `client-context`.

## Rules
- Write only what the user said or approved; show each file's content before saving
- No passwords, API keys, bank or card numbers in any profile file
- Keep files short and scannable; other skills load them often

## Output
The list of files written and any `TBD` items the user still needs to fill in.

## Related Skills
`my-brand-voice`, `my-services`, `my-proposal`, `my-client-report`, `client-context`, `voice-preserving-rewriter`
