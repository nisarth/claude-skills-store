---
name: my-brand-voice
description: >-
  Write or rewrite anything (emails, posts, website copy, proposals, reports, replies) in the
  user's own business voice, using ops/profile/brand-voice.md and their real samples. Use when
  the user says "in my voice", "sound like me", "write as us", "match our tone", or for any
  client-facing text when a brand-voice profile exists.
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [my-business, brand-voice, writing, humanize]
---

# My Brand Voice

## Step 1: Load the voice
Find the ops folder (see `business-profile-setup`) and read `profile/brand-voice.md`. If it is missing, offer to run `business-profile-setup` (voice section); if the user declines, ask for 2 samples and work from those for this task only.

## Step 2: Write
- Follow the tone traits and the "we are not" list strictly
- Use the user's greetings, sign-offs, sentence length and formality level
- Prefer their vocabulary; never use words on the avoid list
- Keep facts, numbers and commitments exactly as given

## Step 3: Check
1. Compare against one sample in `profile/samples/`: would a client notice a difference?
2. Run `human-touch` (writing pass) for AI tells
3. Workspace style rules apply (for example: no em dashes)

## Output
The text, then one line naming any spot where a real detail is still needed.

## Related Skills
`business-profile-setup`, `voice-preserving-rewriter`, `human-touch`, `humanizer`
