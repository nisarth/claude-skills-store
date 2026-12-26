---
name: claims-register
description: >-
  Keep a register of every factual claim in published content: evidence, status,
  confidence, date checked, re-check date, and what to do when a source changes. Covers
  the first sweep, QA passes before publishing and scheduled re-checks. Use when the
  user says "claims register", "fact check this site", "is every claim true", "verify
  before publishing", "QA pass on these articles", "re-check the facts", or before a
  website, article series or scheduled posts go live.
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [writing, fact-check, qa, evidence, publishing, maintenance]
---

# Claims Register

## When to use
A website, article series or post queue makes statements someone could challenge: identity, dates, prices, capabilities, results, platform rules, legal points, statistics. For a single one-off blog post with cited links, `blog-factcheck` is enough.

## Core rules
1. Nothing marked unverified ships. Evidence it, remove it, or hold the launch.
2. If only the owner can know it (money, timelines, people, clients and results, guarantees, registration, contact details, in-house versus partner work, coverage), ask at the moment you find the gap. Never write a plausible value. Use `PRICE TO CONFIRM` style markers, not a believable number.
3. A number with no primary source you have actually read is not published. Write the direction instead ("clear pages are easier to quote", not a percentage).
4. Test: could a competent stranger verify this without asking the owner? If no, it needs an owner answer.

## Status and confidence
| Status | Meaning |
| --- | --- |
| CONFIRMED | Evidenced. Safe to publish |
| CORRECTED | Was wrong, fixed against a named source |
| UNVERIFIED | Plausible, unevidenced. Must not ship |
| REMOVED | False or unsupportable. Deleted, with the reason kept so it does not return |
| ACTION | Needs something outside the files (a profile, a registration, a provider) |

For research claims add a tier: A vendor-confirmed, B measured study, C your own inference (say so in the text), D unsupported marketing claim (never publish).

## Step 1: First sweep
1. List every place text lives: page copy, headers, footers, FAQ answers, structured data (JSON-LD), meta titles and descriptions, llms.txt, image text, alt text, banners and logo files, social captions, old scheduled posts.
2. Search by pattern, not by page: numbers, "%", "since", "years", "all", "every", "free", "guarantee", "certified", "registered", "tested", "trusted", "best", "premium", place names, delivery and return words, health words.
3. Register one row per claim, including claims hidden in several data fields of the same item. Template: `references/register-template.md`.
4. Ask the owner the open questions in one ordered list, most blocking first. A spreadsheet of "every sentence with no confirmed row" works well.
5. Record each answer with who and when. A later answer supersedes an earlier one: keep both, marked.

## Step 2: QA passes before publishing
Run two independent passes for anything public and scheduled.

**Pass 1** (fresh reader or agent):
- Back up each file first.
- Open every source today. Compare wording, not topic: "one or more" is not "several", a cap on an estimate is not a hard cap, a default is not a boundary.
- Check internal consistency: the same figure across sibling pieces, counts that match the image ("eight fields" must be eight), text against diagram, alt text against the actual image, captions and newsletter versions against the corrected article.
- Read every image one by one.

**Pass 2** (different reader): do a full review of your own first, and only then read the pass 1 report. Re-check every pass 1 change for drift. Passes like this have caught a paraphrase that moved off the source, a redirect recorded backwards, a fix that broke heading numbering and an image that contradicted its own title.

Each pass writes a report: change table (location, before, after, reason, source, "changes published text" yes or no), "checked and left as is", "not verified", score, verdict. Unreadable source (blocked page, login wall): drop it or re-credit the claim to one you can read, and list it under not verified.

## Step 3: Verify the built output
Check the rendered HTML or exported file, not only the source. A visible answer and its FAQ schema are often two separate strings that drift. Where possible generate both from one data structure and fail the build if a schema answer is not in the page verbatim.

## Step 4: Scheduled re-checks
| Claim type | Re-check |
| --- | --- |
| Platform features, menus, limits | Before publishing, again for anything scheduled more than 6 weeks ahead |
| Statistics and market figures | At each content refresh |
| Legal and regulatory rules | Before every reuse, on the official page |
| Owner facts (hours, services, delivery, address) | When the owner reports a change, plus a periodic review |
| Relative times ("18 months ago") | Replace with month and year, so they stop ageing |

## Step 5: When a source changes
1. Grep every output for the old wording, including drafts, captions, newsletters, images and other channels that copied the text before QA.
2. Fix published and scheduled copies, not only the file. Editing a live or scheduled item needs the user's yes.
3. Mark the row CORRECTED with the new source and date.
4. Re-open each scheduled or external copy and confirm it saved.

## Mistakes that happened
- "All unverifiable claims removed" was wrong: footer and JSON-LD strings survived.
- A "no health claims" rule was written down and not enforced for weeks. Sweep every field, not the obvious one.
- Old banner and logo files still carried a wrong phone number and claims the business could not back.
- Social profile links were listed for accounts nobody had confirmed exist.
- Two posts stated different frequencies for the same routine.
- A new date stamp on unchanged pages signals false freshness. Date from real edits or omit.

## Output
Register file, pass reports, the open questions for the owner, and a one-line verdict: ready, or blocked by which rows. Say plainly what could not be verified.

## Related Skills
`blog-factcheck`, `deep-web-research`, `quality-gate`, `human-touch`
