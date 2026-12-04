---
name: video-production-pipeline
description: >-
  Produce marketing, explainer, social or product videos end to end with code and AI tools:
  concept, script, storyboard, assets, voiceover, assembly in Remotion or FFmpeg, captions,
  and platform-ready exports. Use when the user says "make a video", "promo video",
  "explainer video", "YouTube video", "reels", "shorts", "product demo video", or
  "edit this video".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [video, remotion, ffmpeg, captions, social, youtube]
---

# Video Production Pipeline

Turn an idea into finished video files using local tools first, AI services only where they add real value and the user has a key.

## Step 0: Check the toolbox (do not install without asking)
Run version checks for `ffmpeg`, `node` (for Remotion), `python` (for MoviePy). Report what is missing and ask before installing. API-based tools (voice, AI video, AI images) need the user's own keys in environment variables or `.env`.

## Step 1: Brief
Goal, audience, platform(s), length, aspect ratio, call to action, brand assets (`brand/` folder if it exists), deadline.

| Platform | Ratio | Length | Notes |
|---|---|---|---|
| YouTube | 16:9 1920x1080 | 2 to 12 min | Hook in first 15 s, chapters |
| Shorts / Reels / TikTok | 9:16 1080x1920 | 15 to 60 s | Hook in 1 to 2 s, burned-in captions |
| LinkedIn / X feed | 1:1 or 4:5 | 30 to 90 s | Works muted |
| Website hero | 16:9, loop | 6 to 15 s | No audio, < 5 MB, WebM + MP4 |

## Step 2: Script and storyboard
- Script with `video-content-strategist` and `copywriting-hooks`: hook, problem, payoff, proof, CTA
- Scene list (`video-beat-board`, `video-director`): per scene, duration, visual, on-screen text, VO line, sound
- Shot prompts for AI footage with `cinematic-shot-prompting`

## Step 3: Assets
- Images and thumbnails: `image-asset-pipeline`, `ideogram4` (text in images), `baoyu-cover-image`
- Voiceover: `elevenlabs` (needs key) or record; music: `acestep` or a licensed library
- Screen recordings: `playwright-recording`, `synthetic-ui-demo`

## Step 4: Assemble
- Programmatic and branded: Remotion (`remotion`, `remotion-official`, `video-design`)
- Cuts, trims, concatenation, audio mix, format conversion: `ffmpeg`
- Python editing: `moviepy`

Common FFmpeg recipes:
```bash
ffmpeg -i in.mp4 -vf "scale=1080:-2" -c:v libx264 -crf 23 -preset medium -c:a aac -b:a 128k out.mp4   # web MP4
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" vertical.mp4                                  # 16:9 to 9:16 center crop
ffmpeg -i in.mp4 -vf subtitles=captions.srt captioned.mp4                                             # burn captions
ffmpeg -i in.mp4 -ss 00:00:05 -frames:v 1 thumb.jpg                                                   # thumbnail frame
```

## Step 5: Captions and QA
- Generate SRT from the script or a transcript; burn in for social, sidecar for YouTube
- Review with `video-perception` if available (watch frames and audio), check: audio levels (around -14 LUFS for social), no typos, brand colors, safe zones for platform UI

## Step 6: Export and package
`video/out/<name>-<platform>.mp4`, thumbnail, captions file, and a `video/out/PUBLISH.md` with title, description, tags and chapters (`youtube-full`). Do not upload or post without an explicit yes.

## Related Skills
`remotion`, `remotion-official`, `ffmpeg`, `video-director`, `video-conform`, `youtube-stats`, `digital-marketing-playbook`
