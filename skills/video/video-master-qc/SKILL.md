---
name: video-master-qc
description: >-
  Check a finished video before it goes to a client or a platform: size, length, codec,
  colour tags, black or frozen frames, silence, loudness and true peak, with a script that
  can also master the audio into a new file. Then a human watch-through checklist. Use when
  the user says "is this video ready", "check the final export", "video QC", "delivery
  check", "too quiet on Instagram", "fix the audio level", or "export for reels and YouTube".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [video, qc, mastering, loudness, export, delivery, ffmpeg]
---

# Video Master QC

Needs Python and FFmpeg on the PC. Nothing else is installed and nothing is uploaded.

## Step 1: Technical check
```bash
python scripts/master_qc.py final.mp4 --preset reel
```
| Preset | Size | Notes |
|---|---|---|
| `reel` | 1080x1920 | Fails over 180 s (limit used here; check the platform's current one) |
| `feed` | 1080x1350 | |
| `square` | 1080x1080 | |
| `wide` | 1920x1080 | |
| `uhd` | 3840x2160 | |

FAIL must be fixed. WARN means look at that timecode: a freeze or a silence can be deliberate.

## Step 2: Fix what it found
| Finding | Fix |
|---|---|
| Loudness or true peak | `--fix-audio new-name.mp4`: picture copied untouched, audio mastered in two passes. It never overwrites a file |
| Pixel format | Re-export as `yuv420p` |
| Colour tags missing | For normal footage add `setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709` in the export. HDR must be converted, not relabelled |
| Wrong size | Go back to the edit and reframe. Do not stretch |
| Starts on black | Trim: that frame may become the thumbnail |
| Variable frame rate | Convert the source to a constant rate before editing |
| Audio and picture lengths differ | Fix in the edit, then check the sync at the end of the film |

Measure again after every fix. Fix in the project and export once; do not re-encode an export.

## Step 3: Watch it, in this order
1. All the way through at normal speed, no pausing. Note only where attention drops.
2. Muted: does it still make sense? Is every caption right and on screen long enough?
3. On a phone, in the app's own frame: text clear of buttons and captions?
4. Frame by frame around each cut: flash frames, jumps, half-finished transitions.
5. The last 3 seconds: logo, link, legal line, clean ending.

A second person reads every word on screen aloud: names, prices, dates, phone number, web address. This catches the mistakes that cost the most.

## Step 4: Delivery sheet
```
File | Size | Length | Loudness | QC result | Version | Approved by, date
Captions file:        Thumbnail:
Music, footage, font and voice licences:
Claims checked:       AI content label needed:
```

## What it does not check
Story, taste, spelling, lip sync, rights, or whether the picture is attractive. Loudness of -14 LUFS is this store's working target, not an official rule; a broadcaster's or client's written spec replaces it (edit the constants at the top of the script).

## Output
The QC result as printed, what was fixed, who still has to watch it, and the delivery sheet. Uploading needs the user's yes.

## Related Skills
`production-house-workflow`, `sound-design-mix`, `color-grade-ffmpeg`, `video-conform`, `shot-sheet-qc`, `reel-export`, `davinci-resolve-export-multi-platform`
