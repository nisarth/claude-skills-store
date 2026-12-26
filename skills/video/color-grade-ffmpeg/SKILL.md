---
name: color-grade-ffmpeg
description: >-
  Colour correct and grade footage to a consistent, cinematic look with free tools: fix
  exposure and white balance, match shots, protect skin tones, apply a look or LUT, read
  scopes, and export with correct colour tags. FFmpeg commands are tested; the same order
  works in DaVinci Resolve. Use when the user says "color grade this", "colour correction",
  "make it cinematic", "shots do not match", "skin looks orange", "apply a LUT", "footage
  looks flat", or "washed out after export".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [video, color-grading, colour, lut, ffmpeg, cinematic]
---

# Colour Grade with FFmpeg

Correct first, match second, style last. A look applied on top of uncorrected shots makes the differences worse.

Grade after picture lock. For complex work (tracked masks, many shots, skin isolation) say plainly that DaVinci Resolve is the better tool and use the `davinci-resolve` skills.

## Step 0: What is the footage?
```bash
ffprobe -v error -select_streams v -show_entries stream=pix_fmt,color_space,color_transfer,color_primaries,color_range -of default=nw=1 in.mp4
```
- Looks grey and flat: probably **log**. It needs the camera maker's own conversion LUT first (`lut3d=file.cube`), then grading. Never add a creative LUT straight onto log.
- `smpte2084` or `arib-std-b67`: HDR phone footage. Convert to standard range first, or it exports washed out.
- 8-bit footage breaks into bands when pushed. Keep changes small.

## Step 1: Look at scopes, not only the picture
Your eyes adapt within seconds; scopes do not.
```bash
ffmpeg -ss 1 -i in.mp4 -filter_complex "[0:v]split=3[p][w][v];[p]scale=640:360[p1];[w]waveform=mode=column,scale=640:360[wf];[v]format=yuv444p,vectorscope=mode=color2,scale=360:360[vs];[p1][wf][vs]hstack=inputs=3" -frames:v 1 scopes.png
```
For vertical footage change `[p]scale=640:360` to `[p]scale=-2:360`. Read it like this:
- Waveform touching the very top or bottom over a wide area: detail is lost there.
- Real black objects near the bottom, white objects high but not flattened.
- Vectorscope blob off centre on a scene with neutral greys: colour cast.
- Skin of every complexion sits close to the same line on a vectorscope, between red and yellow. It differs in brightness, not much in hue.

## Step 2: Correct each shot
Order: exposure, white balance, contrast, saturation.
```bash
-vf "exposure=exposure=0.3,colortemperature=temperature=5600,eq=contrast=1.05:saturation=1.05"
```
`exposure` is in stops: work in steps of 0.1 to 0.3. `colortemperature` 6500 is neutral; lower is warmer, higher is cooler. Find something that should be grey or white and make it so, unless the light in the scene was meant to be warm.

## Step 3: Match shots
Pick the best shot in each scene as the hero and match the others to it.
```bash
ffmpeg -i shotA.mp4 -i shotB.mp4 -filter_complex "[0:v]scale=-2:720[a];[1:v]scale=-2:720[b];[a][b]hstack" -frames:v 1 compare.png
ffmpeg -loglevel error -i shot.mp4 -vf "signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-" -frames:v 30 -f null -
```
Match brightness first, then warmth, then saturation. Average brightness (YAVG) is only a hint: a shot with more sky will differ and still match. Skin and product colour must match; backgrounds can vary.

## Step 4: One look for the film
Decide in words first ("warm mornings, soft blacks, colour only in the product"). Then keep it gentle:
```bash
# soft contrast with slightly lifted blacks, cool shadows, warm highlights
-vf "curves=master='0/0.02 0.25/0.22 0.75/0.78 1/0.98',colorbalance=rs=-0.03:bs=0.04:rh=0.04:bh=-0.03"
```
| Mood | Direction |
|---|---|
| Premium, luxury | Low saturation, deep clean blacks, one accent colour |
| Food, home, tradition | Warm mids, rich reds and yellows, never grey whites |
| Fresh, health | Clean whites, slight green or blue, bright mids |
| Tech | Neutral, cool shadows, crisp contrast |
| Nostalgic | Lifted blacks, softer highlights, gentle grain |

With a LUT, blend it instead of using it at full strength:
```bash
-filter_complex "[0:v]split[a][b];[b]lut3d=look.cube[l];[a][l]blend=all_mode=normal:all_opacity=0.5"
```
Here opacity is the share of the first input, so 0.5 is half and half. Check the LUT's licence and which input it expects.

**Client colours are facts.** Logo, packaging and product must look like the real thing. Check them after the look and reduce it if they shift.

## Step 5: Finish and tag
```bash
-vf "noise=alls=4:allf=t,vignette=PI/6,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709" -c:v libx264 -crf 16 -pix_fmt yuv420p
```
Grain and vignette should go unnoticed; leave the vignette out of product shots. Grain raises file size and suffers under heavy app compression, so keep it low for reels. `setparams` only labels the file. It is right for normal bt709 footage and wrong for HDR or log that was never converted.

Put all corrections in **one** filter chain and encode once. Every extra encode loses quality.

## Step 6: Judge it
1. Contact sheet of all shots: `-vf "fps=1/2,scale=320:-2,tile=5x4"`. The odd one out is obvious.
2. Before and after side by side. If the grade is the first thing you notice, halve it.
3. On a phone at normal brightness, since that is where it will be watched.
4. Skin, whites, blacks, product.

## Common mistakes
- Strong teal and orange on everything, giving orange faces.
- Crushed blacks that hide the product.
- Raising saturation to fix flat footage that needed contrast.
- Different white balance between two shots of the same person.
- Grading a downloaded, already compressed copy instead of the original.
- "Washed out after export": usually missing or wrong colour tags, or HDR that was not converted.

## Output
Graded file (new name), contact sheet, the settings used per shot, and what needs Resolve or a reshoot. Say whether you judged from still frames.

## Related Skills
`davinci-resolve`, `davinci-resolve-color-grade-webcam`, `edit-craft`, `video-master-qc`, `art-direction`, `production-house-workflow`
