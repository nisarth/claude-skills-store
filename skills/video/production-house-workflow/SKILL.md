---
name: production-house-workflow
description: >-
  Run a video project the way a production house does: brief, creative idea, treatment,
  script, storyboard, shoot or asset plan, offline edit, picture lock, colour, sound,
  graphics, master and versions, with an approval gate between stages. For brand films,
  ad films, product films, launch videos and premium reels. Use when the user says
  "production house level video", "brand film", "ad film", "TVC style", "cinematic video",
  "commercial for my client", "premium reel", or "professional video from start to finish".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [video, production, brand-film, commercial, post-production, workflow]
---

# Production House Workflow

What separates a production house from a template is order: the idea is approved before anything is made, and the picture is locked before anyone grades or mixes. Late changes cost the most, so each gate exists to catch them early.

For a quick single clip use `video-production-pipeline`. For batches of voiced Shorts use `shorts-batch-qa`.

## The stages and gates
| Stage | You produce | Skills | Gate: do not go on until |
|---|---|---|---|
| 1. Brief | One page: one viewer, one message, one feeling, one action, where it runs, budget, must-haves | `creative-brief`, `grill-the-brief` | User agrees the one message |
| 2. Idea | 3 different ideas, one line each, plus why each would be remembered | `creative-direction`, `brand-story` | User picks one |
| 3. Treatment | Template below | `art-direction`, `motion-art-direction` | User approves look, tone and references |
| 4. Script and boards | Timed script, storyboard, shot list, rough timed animatic | `video-director`, `shot-list`, `video-animatic` | Animatic holds attention with no polish |
| 5. Make | Shoot plan, or list of footage, stills, 3D and AI shots with licence for each | `cinematic-shot-prompting`, `image-asset-pipeline` | Every shot on the list exists or has a replacement |
| 6. Offline edit | Story cut with rough sound, no effects | `edit-craft` | **Picture lock**: user approves length and order |
| 7. Colour | Matched shots, then the look | `color-grade-ffmpeg` | Shots match side by side |
| 8. Sound | Dialogue, effects, ambience, music, mix | `sound-design-mix` | Works on a phone speaker and headphones |
| 9. Graphics | Titles, supers, logo end card | `lower-thirds`, `motion-effects`, `title-sequence-3d` | Spelling and legal lines checked by a second reader |
| 10. Master | Master, then cut-downs | `video-master-qc` | 0 FAIL, and a person has watched it end to end |

If the user changes the cut after picture lock, say what must be redone (colour, sound sync, captions) before doing it.

## Test the idea first
- Say it in one sentence. If you need two, it is two films.
- Swap in a competitor's logo. If the film still works, the idea is generic.
- What does the viewer see in the first 2 seconds that they have not seen before?
- Could it work with the sound off? With the picture off?
- Can this budget make it well? A small idea made well beats a big one made badly.

## Treatment template
```
Title and length:
The idea in one sentence:
What the viewer feels at the start / middle / end:
Story in 5 to 8 lines, present tense:
Look: light, colour, lens feel, camera movement (and what we will NOT do)
Sound: music mood, silence, signature sound
Cast, place, props, wardrobe:
Text on screen:
Three references, and the ONE thing we take from each:
Risks and what we need from the client:
```
References guide mood or technique. Never copy another film's shots, music or characters.

## Film shapes that work
| Type | Length | Shape |
|---|---|---|
| Ad film | 15 to 30 s | Tension or question, turn, product as the answer, logo |
| Brand film | 60 to 120 s | A person who wants something, what stands in the way, what they believe, the brand arrives late |
| Product film | 20 to 45 s | Detail, reveal, one benefit in use, hero shot |
| Craft or process film | 30 to 90 s | Raw material, hands, sound of the work, finished thing |
| Premium reel | 10 to 30 s | Result first, how it happened, loop back |

## Coverage that saves the edit
For every scene get: a wide, a medium, a close detail, one shot of hands or action, one reaction, and 10 s of clean room sound. Hold each shot 3 s before and after the action. Shoot vertical and wide separately when both matter; cropping a wide shot loses the framing.

**No crew or budget?** Pick a style where that is not visible: macro details, hands, stills with depth, bold type, one location, natural window light. Do not imitate drone and crowd shots with weak footage. AI shots suit texture, abstract and impossible images; use real footage for the client's actual people, place and product.

## Versions
Agree the list at the brief: 16:9 master, 9:16, 4:5, 30 s, 15 s, 6 s, clean version without text, stills, captions file. A 15 s cut-down is its own edit with its own opening, not the first 15 s.

## Client reviews
- One link or file, one list of numbered comments with timecodes, one person who decides.
- Restate each note as the problem behind it ("make the logo bigger" often means "I did not notice the brand").
- Agree the number of review rounds before starting.

## Before it is public
- Written permission for people, places, music, fonts, footage and AI voices. Keep a licence list with the project.
- Every claim on screen or in the voice is true and provable (`claims-register`). No actor or AI person presented as a real customer.
- Check whether the platform requires a label for realistic AI content.
- Publishing, uploading or spending on ads needs the user's yes.

## Folder
```
project/ 01_brief 02_treatment 03_script_boards 04_footage 05_audio
         06_graphics 07_edit 08_exports 09_delivery licences.csv notes.md
```
Name exports `client_film_v03_2026-01-15.mp4`. Never name anything "final". Never overwrite footage.

## Output
At each stage: the file, the decision needed, and what happens next. At the end: delivery files, QC result, licence list, and what was not done.

## Related Skills
`edit-craft`, `color-grade-ffmpeg`, `sound-design-mix`, `video-master-qc`, `video-director`, `shot-list`, `brand-identity-kit`, `ad-creative-video`, `launch-video`
