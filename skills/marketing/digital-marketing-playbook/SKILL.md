---
name: digital-marketing-playbook
description: >-
  Plan and run a full digital marketing program (SEO, AI search visibility, content, social,
  email, paid ads, CRO, analytics) by routing each piece to the best skill in this store
  and tracking it in local files. Use when the user says "market my business", "digital
  marketing plan", "grow my traffic", "get more leads", "marketing strategy", or
  "what marketing should I do".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [marketing, seo, content, ads, social, email, cro]
---

# Digital Marketing Playbook

A 90-day operating plan that turns marketing skills into one system with measurable goals.

## Step 1: Baseline (week 1)
- Business context file with `marketing-context` (audience, offer, positioning, proof)
- Measurement: `analytics` and `conversion-tracking`; define 1 north-star metric and 3 inputs (traffic, conversion rate, lead value)
- Audit current state: `seo-audit`, `cro`, `social-media-analyzer`, `competitor-profiling`
- Output: `marketing/BASELINE.md` with numbers and the 5 biggest leaks

## Step 2: Strategy
- Choose 2 to 3 channels max for 90 days using `marketing-plan` and `marketing-ideas`
- ICE score each idea (Impact, Confidence, Ease, 1 to 10) and pick the top items
- Output: `marketing/PLAN.md` with goals, channels, budget, owners, weekly cadence

## Step 3: Channel playbooks
| Channel | Skills to load |
|---|---|
| SEO | `seo-plan`, `keyword-clustering`, `seo-content-brief`, `seo-technical`, `programmatic-seo`, `link-building` |
| AI search (GEO/AEO) | `ai-seo`, `seo-geo`, `aeo`, `geo-optimizer`, `llms-txt-checker` |
| Content | `content-strategy`, `blog-strategy`, `blog-write`, `copywriting`, `content-humanizer`, `stop-slop` |
| Social | `social`, `social-media-manager`, `x-twitter-growth`, `linkedin-ghostwriting`, `youtube-full` |
| Email | `emails`, `lead-magnets`, `cold-email` |
| Paid ads | `ads`, `ad-creative`; creative via `image-asset-pipeline` and `video-production-pipeline` |
| Conversion | `cro`, `signup`, `popups`, `ab-testing-ch`, `offers`, `pricing` |
| Local business | `seo-local`, `local-seo-manager`, `seo-maps` |
| Launches and PR | `launch`, `public-relations`, `press-release-writer` |

## Step 4: Weekly loop
1. Ship the planned assets (content, ads, emails)
2. Review metrics against targets with `campaign-analytics`
3. Keep, kill or iterate each experiment; log it in `marketing/EXPERIMENTS.md`
4. Update next week's plan

## Step 5: Monthly report
`marketing/REPORT-<yyyy-mm>.md`: results vs targets, wins, losses, learnings, next month's bets. Offer a .pptx or .xlsx version if the user wants Microsoft files.

## Rules
- Never publish, post, email or spend on ads without the user's explicit yes for that exact action
- Claims in copy must be true and provable; no fake reviews or testimonials
- Respect platform policies and privacy law (consent for email and tracking)

## Related Skills
`brand-identity-kit`, `website-build-playbook`, `deep-web-research`, `skills-router`
