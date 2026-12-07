---
name: human-touch
description: >-
  Make anything made with AI (writing, web pages, designs, images, video, voiceover, social
  posts, emails, code comments) look and feel like a skilled, dedicated person made it:
  real voice, specific detail, deliberate choices, none of the generic AI tells. Picks the
  right humanize skill per medium and runs a final human-review checklist. Use when the user
  says "make it sound human", "doesn't look AI", "make it feel real", "too generic",
  "sounds like ChatGPT", "humanize this", or "make it look hand made".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [humanize, writing, design, images, video, voice, quality]
---

# Human Touch

AI output looks like AI because it is the statistical average: safe words, even rhythm, symmetric layouts, perfect lighting, no opinions, no specifics. A dedicated person does the opposite: they make choices, include details only they would know, and leave out what does not matter. This skill turns averaged output into chosen output.

## Ground rules (always)
- **Honest, not fake.** Never invent experiences, quotes, testimonials, reviews, credentials, data or "I tried this for 30 days" stories. Ask the user for real details instead, or leave them out.
- **Better, not undetectable.** The goal is quality a reader trusts. Do not use this to pass off AI work where disclosure is required (school or exam work, journalism rules, client contracts, platform AI-label policies). If disclosure is required, say so.
- **Keep meaning.** Humanizing must not change facts, numbers, claims or commitments.

## Step 1: Get the human inputs (the part AI cannot supply)
Ask only what is missing, in one message:
1. Who is this from, and who is it for (one real reader in mind)?
2. A sample of the person's or brand's real writing or work (2 to 3 pieces), if any
3. Real specifics: names, numbers, places, dates, what actually happened, what went wrong
4. The one opinion or stance this piece takes
If the user says "just do it", proceed and mark `[add real detail]` where a true specific belongs.

## Step 2: Make it with choices, not defaults
Pick a deliberate direction before generating anything: a tone, a structure, a visual style, a point of view. Write down one sentence on what this piece will NOT do (for example: "no hype words, no lists, no stock-photo people").

## Step 3: Run the medium pass

### Writing (articles, pages, emails, posts, scripts, docs)
Load one main skill, not all of them:
| Situation | Skill |
|---|---|
| General rewrite, most cases | `humanizer` or `avoid-ai-writing` |
| Keep a specific person's voice | `voice-preserving-rewriter` (with their samples) |
| Business docs, proposals, RFPs, decks | `humanize-business-prose` |
| Drafting from scratch with guardrails on | `unslop` or `antislop` |
| Check only, do not rewrite | `ai-writing-detector`, then `false-positive-reviewer` |
| Spanish or bilingual text | `humanizalo`; German: `unslop` |
| Make sure nothing important changed | `preservation-verifier` |

Common tells to remove: stock openers ("In today's fast-paced world"), "not X, but Y" contrasts, groups of three everywhere, hype words (delve, leverage, seamless, robust, elevate, unlock, game-changer, testament), every paragraph the same length, a summary line closing each section, hedges ("it's important to note"), em dashes everywhere, fake enthusiasm, emoji bullets.
What humans do instead: start with the point, use concrete nouns and numbers, vary sentence length (some very short), take a side, mention a real constraint or mistake, cut the conclusion if the piece already landed.

### Web pages and UI
Use `frontend-design-deslop`, `taste-skill` or `impeccable`. Tells: purple-to-blue gradients, Inter everywhere, three identical feature cards with icons, centered hero with two buttons, glassmorphism by default, emoji as icons, "Trusted by" logo strips with fake logos. Human moves: one strong typographic choice, an asymmetric or editorial layout, real product screenshots and real photos, copy written for one audience, a detail that shows care (custom illustration, considered empty states, a footer with personality).

### Images and graphics
Use `image-asset-pipeline` with `ai-image-prompts` for prompt craft. Tells: plastic skin, perfect symmetry, glossy lighting, extra fingers, garbled text, everyone smiling at the camera, impossible cleanliness. Human moves: prompt for a real camera and moment (for example "35mm, natural window light, slightly off-center, candid"), mild imperfection (grain, clutter, real textures), real locations and real products. Prefer the user's real photos for people, team and product shots; use AI for backgrounds, concepts and illustrations. Never generate images of real people without consent, and never present AI images as real events.

### Video and voiceover
Use `video-production-pipeline`. Tells: stock B-roll montage, robotic pacing, perfect TTS with no breaths, captions that read like an essay. Human moves: open on a real moment, cut on action, leave natural pauses, vary shot length, write the script for speaking (contractions, short lines), record a real voice when trust matters; if using AI voice, choose a natural model and add pauses and emphasis by hand.

### Social posts and emails
Use `humanizer` plus channel skills (`linkedin-ghostwriting`, `social-media-manager`, `emails`). Tells: hook-then-listicle format on every post, "Here's the thing:", hashtags stacks, "I hope this email finds you well". Human moves: one idea per post, a specific moment, reply-worthy question, plain subject lines, short emails.

### Code and comments
Tells: comments that restate the code, over-abstracted helpers, verbose docstrings, "This function...". Human moves: comment only the why, match the codebase's existing style, delete dead code (`reducing-entropy`, `code-simplifier`).

## Step 4: The human review checklist
Score each 1 to 5; fix anything under 4:
| Check | Question |
|---|---|
| Specific | Does it contain details only this person or business would know? |
| Voiced | Would someone who knows the author recognize them? |
| Chosen | Is there at least one bold, deliberate choice (style, angle, structure)? |
| Clean | Are the medium's AI tells gone? |
| True | Is every claim, quote and number real and unchanged? |
| Read aloud | Does it sound natural spoken (writing and scripts)? |

## Step 5: Hand back
Give the result, then a short list: what changed, where real details are still needed (`[add real detail]` markers), and any disclosure the user should consider.

## Related Skills
`quality-gate`, `humanizer`, `stop-slop`, `avoid-ai-writing`, `voice-preserving-rewriter`, `brand-voice-synthesizer`, `taste-skill`, `frontend-design-deslop`, `image-asset-pipeline`, `video-production-pipeline`
