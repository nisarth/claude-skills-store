---
name: search-audit-report
description: >-
  Produce a client-ready website audit covering SEO, AEO and GEO (classic search and AI
  answers), delivered as a designed Word file plus PDF, with evidence for every finding
  and prioritised fixes, built by a script. Use when the user says "audit report for a
  client", "SEO audit document", "AEO GEO audit", "pitch audit", "pre-launch audit",
  "new site review before launch", or wants audit findings as a docx or PDF.
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [seo, aeo, geo, audit, client-report, docx, pdf]
---

# Search Audit Report

This skill is about the deliverable and the evidence. For the checks themselves use `seo-audit`, `seo-technical` and `seo-geo`.

## Step 1: Pick the version
| Version | When | Contents |
| --- | --- | --- |
| Pitch (short) | Before the client signs | What is wrong, the evidence, what it costs them. Method kept back. About five minutes to read |
| Full | After signing, or internal | Every issue page by page, fix steps, owner and priority |

Keep the full version archived when you cut the pitch version from it. For a redesign not yet live, frame findings as launch risk: what must be fixed before launch day.

## Step 2: Gather evidence
- Crawl every URL in the sitemap: status, title, description, canonical, H1, alt text, JSON-LD parse.
- Speed test on phone and computer; record the date.
- Walk the site and two or three competitors in a browser at phone width (about 375 px). Look, do not add to cart or submit anything.
- Sample competitors' sitemaps and pages; check the live results for the buyer queries in the client's market and search engine (Google, Yandex, Bing as relevant).
- Check the other addresses: is a staging or test copy indexable? Does a redesign change URLs without redirects? Is content lost from the old site?
- Check what blocks the business itself (a missing licence, policy or price), not only page tags.
- Screenshot each major finding and save with a clear name.

State limits in the report: which paid tools were not used, where the search tool ran from (positions from another country are UNVERIFIED for this market), pages that would not load.

## Step 3: Write each finding
Every finding has: title in plain words, **What we found** (a count, URL or measurement), **What it costs you** (business effect), priority, and in the full version the fix.

| Priority | Meaning |
| --- | --- |
| P1 / Fix before launch | Loses enquiries or rankings now, or on launch day |
| P2 / Month 1 | Worth fixing soon |
| P3 / Plan in | Polish |

Count honestly: "X of N sitemap URLs are empty filter pages" beats "many thin pages". No finding without evidence; if you cannot show it, move it to "to check".

## Step 4: Claims you must not make
| Do not write | Write instead |
| --- | --- |
| llms.txt improves AI visibility | Cheap convenience; no vendor confirmed it uses it, and Google says it ignores it |
| Schema gets you cited by AI | Schema helps rich results and entity clarity |
| We will get you cited by ChatGPT, or a ranking position | We do the work correctly and report the numbers |
| "Answer-first pages get N% more citations" | Direction only, unless you name the study and its limits |

Reasonably supported (measured studies, state as best evidence): key content present in raw server HTML, because several AI crawlers do not run JavaScript while some engines do; clear answer-first structure; sources and quotes; earned third-party coverage. Platform notes checked December 2026 (re-check on Google's pages): FAQ rich results stopped for all sites in May 2026; Search Console's Generative AI report shows impressions only, no clicks. Do not recommend self-serving review star markup.

Also reject tactics you will not sell: city doorway pages, invented reviews, health or legal claims the business cannot back. Say why in the report.

## Step 5: Structure
1. Cover: one plain headline stating the situation, client name, date.
2. The short version: what is good (first), the main problem, total issue count, 4 to 6 stat tiles.
3. Scorecard by area (structure, content, local or market engine, AI answers, technical, speed) with Strong / Needs work / At risk.
4. The top six problems as numbered cards.
5. Everything else, one table: area, number of issues, examples, risk.
6. Competitor matrix (yes / no / not seen) and the client's real edge.
7. Plan in phases (protect, fix, grow, lead) with what they will see monthly.
8. Next step and a short "how we did this review" with dates.

"Not seen" is not "No": use it when you could not observe something.

## Step 6: Build with a script
Use python-docx, two files: a design module (palette, tiles, callouts, problem cards, tables, footer with page numbers) and a build script holding the content. Rebuild after edits instead of hand-editing the docx. Pattern and pitfalls: `references/build-pattern.md`. Export PDF (LibreOffice if present, else Word's Save as PDF; install nothing without a yes), then open the PDF and read every page: split cards, orphan headings, overflowing columns, missing screenshots.

## Common mistakes
- Saying technical SEO is the problem when it is clean: the weakness may be conversion and content depth (a form rejecting normal phone formats, price tables below the fold, contact actions buried).
- Judging by source instead of the built page.
- Recommending online payment or ads before checking the legal and operational blockers.
- Stale numbers: every measurement carries its date.
- A missing screenshot silently skipped by the script. Check the image count.

## Output
DOCX and PDF paths, the three most urgent findings, what is UNVERIFIED, and what the client must supply. Do not send it.

## Related Skills
`seo-audit`, `seo-technical`, `seo-geo`, `aeo`, `office-files-playbook`, `claims-register`, `quality-gate`
