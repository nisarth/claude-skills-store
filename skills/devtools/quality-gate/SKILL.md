---
name: quality-gate
description: >-
  Final quality pass before handing any work to the user: runs the store's best
  "outstanding output" skills on the deliverable (humanizer and stop-slop for writing,
  taste-skill and impeccable for UI, verification and review skills for code, fact checks
  for research). Use when the user says "polish this", "make it outstanding", "final check",
  "make it not sound like AI", "is this ready", or at the end of any big task.
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [quality, review, polish, writing, design, code]
---

# Quality Gate

Most AI output fails in predictable ways: generic design, AI-sounding prose, unverified claims, untested code. This skill catches them before the user does.

## Step 1: Identify the deliverable type
Writing, UI or web page, code, research or report, image or video, or a mix. Run every matching pass below.

## Step 2: Run the matching passes

### Writing (copy, posts, emails, docs, reports)
For anything that must read as made by a real person, run `human-touch` first (it picks the right humanize skill per medium).
1. `humanizer`: remove AI tells (forced triads, "not X but Y" contrasts, staged openers, inflated claims, one-line zingers)
2. `stop-slop`: cut filler, hedges and cliches
3. `writing-clearly-and-concisely`: shorter sentences, active voice, concrete nouns
4. Check the workspace style rules (for example: no em dashes)

### UI, web pages, slides
1. `taste-skill` or `impeccable`: kill generic AI layouts (default gradients, identical cards, centered everything, emoji icons)
2. `frontend-design` principles: one bold aesthetic direction, real typography choices, intentional spacing
3. `web-design-guidelines` and `accessibility-engineering`: contrast, focus states, alt text, keyboard use
4. Check at mobile, tablet and desktop widths in a real browser if one is available

### Code
1. `verification-before-completion`: run the tests and the app; never claim "done" without evidence
2. `find-bugs` or `code-review`: correctness, edge cases, error handling
3. `security-review` for anything touching auth, input, files or money
4. `code-simplifier` or `reducing-entropy`: remove what is not needed

### Research and reports
1. Every key claim has a source; numbers and dates are checked against the source
2. Conflicts and unknowns are stated, not hidden (see `deep-web-research`)
3. The bottom line comes first and answers the actual question

### Images and video
Brand colors and fonts match, text in images is spelled right, sizes fit the platform, alt text and captions exist (`image-asset-pipeline`, `video-production-pipeline`).

## Step 3: Score and fix
Rate each pass 1 to 5. Fix everything under 4, then re-check once. Do not loop more than twice; report what is still weak instead.

## Output Format
```
Quality gate: <deliverable>
| Pass | Score | Fixed |
|---|---|---|
...
Still open: <anything not fixed or not verified>
```

## Related Skills
`skill-judge` (rate a skill itself), `grill-me` (stress-test a plan by questioning), `skills-router`
