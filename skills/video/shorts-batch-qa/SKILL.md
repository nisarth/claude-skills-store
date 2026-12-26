---
name: shorts-batch-qa
description: >-
  Produce faceless Shorts and Reels in batches with a synthetic voice and get them through
  review: topic batch, sourced script, on-screen cards hedged like the narration,
  pronunciation respellings, how years, dates, money and units are voiced, caption chunk
  length, safe zones, cover checks, and an approval and re-upload log. Use when the user
  says "batch of shorts", "make reels", "faceless channel", "AI voice videos", "the voice
  says it wrong", "captions out of sync", "check these shorts before upload", or "which
  videos are approved".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [video, shorts, reels, tts, captions, qa, batch]
---

# Shorts Batch QA

Passing automated render checks is not the same as passing review. In the source project, batches that passed every pipeline check still failed a frame-by-frame review on weak images, misread numbers and cover text. Plan for both gates.

## When to use
Batches of 40 to 60 s vertical videos with TTS narration, captions and licensed images. For one-off edits use `video-production-pipeline`.

## Step 1: Topic batch
- 6 to 12 topics, rotated across the channel's series. Check none was made before.
- Verify every number at a primary source and keep "name: URL" with the script. Cut popular claims with no traceable origin.
- Date-tied topics get a publish date and wording that stays true on that date ("X years ago this week").
- Test the popular premise itself: several "facts" turned out wrong on research.

## Step 2: Script
| Rule | Value |
|---|---|
| Spoken words | About 110 to 125 (one video with a 16-digit number read aloud ran 64 s) |
| Target length | Under 55 to 60 s |
| Lines | One sentence per line, written to be spoken |
| Structure | Hook in line 0, payoff, loop line echoing the hook, one standard closing line |
| Numbers | Rounded figures the voice can say cleanly. Never long numbers digit by digit |
| Clock times | None in narration. "Just after 3 a.m." Inner pauses in 03:14:07 broke caption timing |
| States and seasons | Do not overstate ("tipping toward summer", not "in summer") until literally true |

## Step 3: Hedge the screen like the voice
Every "about", "up to", "most", "probably", "may", "could", "(est.)" or "of its kind" in the narration must also be on the card, the animation label and the cover. Labels never add a fact that is not in the script and its sources. A cover saying "15 digits" for "15 decimals" was a real failure.

## Step 4: Voice check before rendering
Read `references/spoken-forms.md`. Phonemize every unusual name, year, date, amount and Roman numeral first; add respellings for the voice only, so captions keep the real spelling. For a non-English voice, render samples and let the user pick before making a batch: one local Hindi voice mispronounced and repeated words. Romanised captions with native-script voice text is a workable pattern.

## Step 5: Pictures and cards
- Pin an exact file for every photo scene. Plain search terms returned people, brands and unrelated objects.
- Read the file description: a different rocket of the same family is not the one in the script.
- Licences CC0, public domain or CC BY; put every CC BY credit where the platform caption needs it. Reject watermarks, faces, logos, readable brand names, engraved portraits.
- About 1000 px on the long side at least. At least one photo about every 15 s.
- Labelled diagrams: show whole, no banner over them.
- Animated cards: do not count up through wrong values ("4 to 2" mid-animation); show the unit with the number; preview each one.

## Step 6: Captions and safe zone (1080x1920)
- Max 3 words and 14 characters per chunk (15 let a long two-word chunk pass the right edge). Break at sentence ends and line ends.
- Split hyphenated words over 14 letters for display only; changing the timing word list failed QA.
- Keep text inside x 65 to 890, y 270 to 1250. This is a working rule from third-party guides (no official pixel spec found, checked 2026-12-01).
- Anchor caption timing to real voice pauses and weight numbers by their spoken length.

## Step 7: Cover
- Take the frame from the first photo scene, not an animated hook card, or two headlines collide.
- Blur line drawings under cover text; do not blur museum photos just because the background is white.
- Read the cover words against the script: same number, same unit, same hedge.

## Step 8: QA, then review
Automated: resolution, codec, duration, black frames, long silence, loudness (project target about -14 LUFS, true peak -1 dBTP or lower).
Visual: a reviewer who did not make the video opens about 6 frames plus one per scene and returns PASS or FAIL with fixes. Listen for misread words.
After a fix: check the render really changed. Cached animation clips and cached plans silently reused old output; key caches on the drawing code and re-run from the planning stage.
Log each lesson in one writer brief that is read before the next batch.

## Step 9: Approval and upload log
Nothing is scheduled or posted without the user's yes for the named video IDs. Record it with `references/approval-log.md`.
- A voice or fact fix after upload needs a new approval to replace it. Removing the old upload is a deletion: name it and get a clear yes.
- After each upload, reopen the post and check video, caption, date and time. Some posts once saved without their video.
- Upload limits appear without warning (one channel hit a daily cap near 10 uploads; observed, not an official figure). Stop and record what is left.

## Platform notes (checked 2026-12-01 to 12-04, re-check before relying)
| Note | Source |
|---|---|
| Shorts up to 3 minutes; over 1 minute with an active Content ID claim is blocked | https://developers.google.com/youtube/v3/revision_history and YouTube Help |
| Instagram caps hashtags at 5 per Reel (press report) | https://www.socialmediatoday.com/news/instagrams-implementing-new-limits-on-hashtag-use/808309/ |
| YouTube disclosure targets realistic altered or synthetic content; the page is silent on TTS voices (unverified) | https://support.google.com/youtube/answer/14328491 |
| Templated, mass-produced videos can lose monetisation channel-wide | https://support.google.com/youtube/answer/1311392 |

## Common mistakes (all happened)
"$300" voiced as "dollar three hundred"; years read as "one thousand eight hundred..."; "Mark II" read with "Roman two"; a banner covering diagram labels; a photo with a camera watermark; host rate limits (HTTP 429) stalling a render, so cap retry waits and fetch images one at a time.

## Output
Per video: final file, cover, caption text with credits, sources, QA verdict. Per batch: a table of ID, status, scheduled slot, open issues.

## Related Skills
`video-production-pipeline`, `ffmpeg`, `shot-sheet-qc`, `human-touch`, `quality-gate`
