---
name: edit-craft
description: >-
  Edit like a professional editor: choose the best moments, build the story cut, set rhythm,
  use J and L cuts, match cuts, speed ramps and transitions with restraint, and tighten
  reels, ads, interviews and brand films. Includes an edit decision list format and tested
  FFmpeg commands. Use when the user says "edit this video", "make the edit tighter",
  "it feels slow", "it feels amateur", "cut this into a reel", "better transitions",
  "pacing", or "professional editing".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [video, editing, pacing, reels, transitions, ffmpeg]
---

# Edit Craft

An edit feels professional when every cut has a reason. Effects cannot rescue a cut without one.

## Step 1: Watch everything, log the good parts
Make a log before cutting: file, in, out, what happens, rating 1 to 3, sound usable or not. If you cannot see the video directly, extract frames (`ffmpeg -i in.mp4 -vf fps=1,scale=360:-2 f_%03d.jpg`) and a transcript, and tell the user you judged from stills.

## Step 2: Write the edit decision list first
Agree this before rendering anything. It is faster to argue with a table than a video.

| # | Clip | In | Out | Length | On screen | Sound | Why this shot, why cut here |
|---|---|---|---|---|---|---|---|

If the "why" column is empty, the shot goes.

## Step 3: Three passes
1. **Story**: right moments in the right order. Too long is fine. No effects, no music.
2. **Rhythm**: remove everything the viewer already understands. Start each shot as late, and leave it as early, as you can.
3. **Polish**: sound joins, transitions, text. Only after the length is agreed.

Then leave it, come back, and watch once without touching anything. Write down every point where your attention drops, and fix those only.

## Why to cut
In order of importance: emotion, story, rhythm, where the eye is looking, then screen direction and continuity. When they conflict, give up the later ones first. (This ordering is editor Walter Murch's well-known "rule of six", shortened.)

- Cut on movement: mid-gesture hides the join.
- Cut when the thought changes, not when the sentence ends.
- Keep the point of interest in the same part of the frame across a cut, especially in vertical video.
- Going wide to close, change size clearly. A small change in size or angle looks like a mistake.
- Hold a shot longer than is comfortable once per film, at the moment that matters.

## Rhythm
Shot length is felt by contrast, not by average. Ten fast shots feel slow if they are all the same length.

| Format | Starting point, then adjust by eye |
|---|---|
| Reel or Short | Something new (shot, text, angle or sound) every 1.5 to 3 s; one deliberate pause |
| Ad film | 1 to 3 s a shot, hero product shot longest |
| Interview | Cut on ideas; cover joins with b-roll; keep real breaths and pauses |
| Brand film | 3 to 6 s, room to feel; quicken towards the turn |
| Process or craft | Let one full action play in real time |

With music: cut some shots on the beat, some just before, and let some run through. Cutting every beat turns into a slideshow.

## The opening
First frame: an image that already contains action or a question. No logo, no fade from black, no "hi everyone". For reels show the result or the strangest moment first. If the second shot is better than the first, delete the first.

## Sound leads the picture
- **J cut**: next scene's sound starts 5 to 15 frames before its picture. Feels smooth.
- **L cut**: sound continues over the next picture. Use it to show the listener.
- A plain cut in picture and sound at the same frame every time is the most common sign of a beginner edit.

J cut by 0.3 s, tested (clip A 0 to 2 s, clip B from 1 s):
```bash
ffmpeg -i a.mp4 -i b.mp4 -filter_complex "[0:v]trim=0:2,setpts=PTS-STARTPTS[v0];[1:v]trim=1:3,setpts=PTS-STARTPTS[v1];[v0][v1]concat=n=2[v];[0:a]atrim=0:1.7,asetpts=PTS-STARTPTS[a0];[1:a]atrim=0.7:3,asetpts=PTS-STARTPTS[a1];[a0][a1]concat=n=2:v=0:a=1[a]" -map "[v]" -map "[a]" out.mp4
```
The audio parts must add up to the same total as the picture parts. Both clips need the same size, frame rate and audio format.

## Transitions
Default is a straight cut. Use another only for a reason:
| Transition | Means |
|---|---|
| Straight cut | Continues |
| Dissolve | Time passes, or a memory |
| Match cut (same shape, motion or colour) | These two things are connected |
| Whip or push, with a whoosh | Energy, change of place |
| Dip to black | A chapter ends |

One or two kinds per film. In automated edits, keep at least a quarter of joins as plain cuts, or the effects stop being noticed. Centre a transition on the join and extend both clips under it, so narration and captions do not shift.

## Speed
- Slow motion needs footage shot at a high frame rate (60 fps or more). Slowing 30 fps footage stutters.
- Speed ramp: fast into the action, normal or slow at the peak. Ramp for one moment, not all of them.

Middle second at double speed, picture only, tested:
```bash
ffmpeg -i in.mp4 -an -vf "setpts='if(lt(T,1),PTS,if(lt(T,2),(1/TB)+(PTS-1/TB)*0.5,PTS-0.5/TB))',fps=30" ramp.mp4
```

## Stills and movement
Slow pushes on photos: about 3 to 6% over the shot, direction decided by where the eye should end. Layered depth moves need the layers' zoom rates very close, or double edges appear, worst on diagrams and labels.

## Text on screen
One idea at a time, up long enough to read aloud twice. Keep it off faces and out of the app buttons. Two sizes and one font family are enough.

## Diagnose a weak edit
| Feels | Usually |
|---|---|
| Slow | Shots explain what we already saw; trim the first and last 10 frames of every shot |
| Frantic | No held shot, everything the same length |
| Amateur | Picture and sound cut together every time, music too loud, many transition types |
| Flat | No change between start and end; find the turn |
| Confusing | Missing a wide shot, or the eye jumps across the frame |
| Like a template | Every cut on the beat, stock clips that match the words literally |

## Output
Decision list, the cut with version number, total length, what was removed and why, and three things you would still improve. Never overwrite source footage.

## Related Skills
`production-house-workflow`, `sound-design-mix`, `color-grade-ffmpeg`, `talking-head-b-roll`, `davinci-resolve-cut-screen-recording`, `yt-retention`, `ffmpeg`
