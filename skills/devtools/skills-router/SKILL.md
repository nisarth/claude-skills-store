---
name: skills-router
description: >-
  Find and load the best skills from this Claude Skills Store for any task. Searches the
  full skill index (1100+ skills across WordPress, web dev, app platforms, mobile, AI agents,
  automation, research, SEO, marketing, ecommerce, branding, design, images, video and more)
  and proposes a skill chain.
  Use when the user says "which skill should I use", "find a skill for", "what skills do
  you have for", "use the best skills for this", or at the start of a large multi-step task.
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [devtools, routing, skills, discovery]
---

# Skills Router

Pick the right specialist skills before starting work, so every step uses the best instructions available.

## Process

### Step 1: Classify the task
Name the domain(s) and the deliverable. Big tasks usually span several domains (for example a website = branding + web dev + SEO + images).

### Step 2: Start from a playbook when one fits
| Task | Start with |
|---|---|
| Website or WordPress site | `website-build-playbook` (then `wordpress-router` for WP code) |
| Brand, logo, style guide | `brand-identity-kit`, `logo-design` |
| Marketing, growth, leads | `digital-marketing-playbook` |
| Research, comparisons, finding tools | `deep-web-research` |
| Work that benefits from parallel agents | `agent-team-orchestration` |
| Video | `video-production-pipeline` |
| Images and graphics | `image-asset-pipeline` |
| n8n or workflow automation | `using-n8n-skills-official`, `n8n-workflow-patterns` |
| LLM apps, RAG, embeddings | `rag-implementation`, `prompt-engineering-patterns`, `llm-evaluation` |
| Online store (Shopify, Etsy, eBay, Amazon) | `ecommerce-growth-playbook` |
| Local business (Google Maps, GBP, citations, reviews) | `local-seo-audit`, `gbp-optimization`, `review-management`, `local-reporting` |
| Cold outreach | `sales-icp-definition`, `sales-outbound-sequence`, `cold-email-deliverability` |
| Astro site | `astro-framework`, `astro-best-practices` |
| Check every claim before publishing | `claims-register`, `fact-check-workflow`, `source-verification` |
| SEO, AEO or GEO audit as a Word or PDF file | `search-audit-report` |
| What AI assistants say about a business | `ai-answer-audit`, `build-ai-visibility-panel`, `citation-foodchain` |
| Listings and address fixes in India | `india-local-listings` |
| FSSAI or other Indian registration papers | `india-registration-paperwork` |
| Cheap small site, go live, domain and email | `low-cost-site-go-live` |
| Brand film, ad film or premium reel, start to finish | `production-house-workflow` |
| Better editing, pacing, transitions | `edit-craft`, `talking-head-b-roll` |
| Colour, cinematic look | `color-grade-ffmpeg`, `davinci-resolve` |
| Sound, music, mix | `sound-design-mix` |
| Motion graphics, titles, video ads | `motion-art-direction`, `motion-effects`, `lower-thirds`, `ad-creative-video` |
| Is this video ready to deliver | `video-master-qc` |
| Brand strategy, naming, packaging, rebrand | `brand-strategy`, `brand-positioning`, `brand-naming`, `brand-packaging`, `rebranding` |
| Batch of Shorts or Reels | `shorts-batch-qa`, `yt-package`, `yt-retention` |
| LinkedIn plan for a quarter | `linkedin-content-quarter` |
| Daily outreach routine | `outreach-daily-run` |
| Labels and shop print files | `label-print-files` |
| WhatsApp for a shop | `whatsapp-business-playbook` |
| Hindi, Gujarati or Hinglish content | `indian-language-content` |
| Product photos with a phone | `phone-product-shoot`; AI scenes: `product-photography` |
| Client problems: scope, price, late payment, complaints | `scope-creep-response`, `the-price-pushback`, `late-invoice-escalation`, `service-complaint-recovery` |
| Trust or NGO work | `case-for-support`, `donor-update`, `impact-report`, `grant-proposal` |
| Python service, database, long-running jobs | `python-testing-patterns`, `postgresql-table-design`, `temporal-developer` |
| Market data and backtest code | `data-scrub`, `backtest-review`, `backtesting-frameworks` |
| Privacy or refund policy page | `privacy-policy-drafter`, `return-refund-policy` |
| Payments | `stripe-best-practices`, `stripe-integration` |
| App backend (Firebase, Supabase, Cloudflare) | `firebase-basics`, `supabase`, `cloudflare` |
| Mobile app | `expo-overview`, `react-native-best-practices` |
| Plan the day, inbox, client admin, reports | `daily-work-os` |
| Word, Excel or PowerPoint files | `office-files-playbook` |
| Proposals, SOWs, contracts | `client-proposal-generator`, `sow-generator`, `contract-analyzer` |
| Make AI work read or look human | `human-touch` (writing, design, images, video, voice) |
| Final polish on any deliverable | `quality-gate` (runs `humanizer`, `stop-slop`, `taste-skill`, review skills) |
| Coding discipline (plans, TDD, debugging) | `using-superpowers`, `writing-plans`, `systematic-debugging`, `tdd` |

### Step 3: Search the index
`REFERENCE.md` next to this file lists every skill as `category/name: description`. Search it with keywords from the task (for example grep for `woocommerce`, `schema`, `remotion`). If this store is cloned locally, `skills-catalog.json` at the repo root has the same data plus source and license.

### Step 4: Propose a chain
Return 3 to 8 skills in order of use, one line each on why. When two skills overlap (names ending in a source suffix such as `-jr`, `-cs`, `-ch` are alternates), prefer the one marked official, then the more specific one. Index lines ending in `[needs: ...]` require a tool, MCP server or API key: check it is available (or ask the user) before picking that skill, and prefer a skill with no needs when two are equal.

### Step 5: Load and follow
Load each skill when its step starts, not all at once, to keep context lean. Finish with `quality-gate`. For the most popular, highest-output picks see `docs/TOP-PICKS.md` in the store.

## Output Format
```
Task: <one line>
Chain:
1. <skill> - <why>
2. ...
Missing: <any gap no skill covers, and how you will handle it>
```
