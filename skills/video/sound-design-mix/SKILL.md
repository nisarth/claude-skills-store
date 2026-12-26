---
name: sound-design-mix
description: >-
  Design and mix sound for reels, ads and brand films: clean the voice, choose and edit
  music, add ambience, effects and silence, duck music under speech, build a sonic logo,
  and master to online loudness. FFmpeg commands are tested. Use when the user says "sound
  design", "mix the audio", "music is too loud", "clean this voice", "add sound effects",
  "it sounds cheap", "audio ducking", "sonic logo", or "fix the loudness".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [video, audio, sound-design, mixing, music, ffmpeg, loudness]
---

# Sound Design and Mix

Viewers forgive soft pictures but leave bad sound. It is also the cheapest way to make a small video feel expensive.

## The five layers
Build from the top. Stop when it works; more is not better.
| Layer | Job | Typical fault |
|---|---|---|
| 1. Voice | Every word understood on a phone speaker | Music on top of it |
| 2. Ambience | A real place: room, street, kitchen | Missing, so cuts sound like holes |
| 3. Spot effects | Things we see make a sound: pour, click, cloth | Too loud, wrong size |
| 4. Designed effects | Whoosh, low hit, riser: guide attention | One on every cut |
| 5. Music | Emotion and pace | Chosen first and never changed |

**Silence** is the sixth. Drop everything for half a second before the key line or reveal.

## Step 1: Spotting
Watch once with the user's cut and list the sounds before touching audio:

| Time | What we see | Sound | Layer | Source and licence |
|---|---|---|---|---|

Sound that belongs to the product (crackle, zip, engine, bell) should be the star. Record it on a phone, close, in a quiet room; it will beat a library sound.

## Step 2: Clean the voice
Re-record if you can. No filter repairs echo or heavy distortion well. Otherwise, in this order (tested):
```bash
ffmpeg -i in.mp4 -vn -af "highpass=f=80,afftdn=nr=10:nf=-40,deesser=i=0.3,equalizer=f=300:t=q:w=1:g=-2,equalizer=f=4000:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=3:attack=10:release=150:makeup=2" -ar 48000 voice.wav
```
Rumble out, noise down a little, soft "s", less boxiness, more clarity, even level. Watery or metallic voice means too much noise reduction: lower `nr`. Take breaths down, do not delete them.

## Step 3: Music
- Decide the feeling at the start, turn and end, then search. Try three very different tracks against the cut.
- Edit the music to the film: cut on a bar line, end on a real ending. A fade-out in the middle of a phrase sounds unfinished.
- Avoid busy melody or singing under speech.
- **Licence**: record the track, source, licence, proof and what it covers (client work, ads, all platforms). A song available inside an app is not licensed for ads or for other platforms. Tracks registered with automatic copyright systems can still be claimed even when licensed.

## Step 4: Duck music under voice (tested)
```bash
ffmpeg -i voice.wav -i music.wav -filter_complex "[0:a]asplit[v][k];[1:a]volume=-14dB[m];[m][k]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[d];[v][d]amix=inputs=2:duration=first:normalize=0[a]" -map "[a]" mix.wav
```
Set `volume` so music feels right in the gaps, then `ratio` for how far it drops. If you hear it pumping, raise `release`. `normalize=0` matters: without it `amix` lowers everything.

Better than ducking alone: cut a little out of the music where speech lives (`equalizer=f=2500:t=q:w=1:g=-4`).

## Step 5: Effects
Make a simple whoosh without any library, then place it at 1.2 s (tested):
```bash
ffmpeg -f lavfi -i "anoisesrc=r=48000:d=0.8:a=0.5" -af "bandpass=f=1200:t=h:w=900,afade=t=in:d=0.5,afade=t=out:st=0.5:d=0.3" whoosh.wav
ffmpeg -i mix.wav -i whoosh.wav -filter_complex "[1:a]volume=-3dB,adelay=1200:all=1[s];[0:a][s]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.84[a]" -map "[a]" mix2.wav
```
- The loudest point of a whoosh lands **on** the cut, so start it earlier. This one peaks about 0.5 s in: for a cut at 1.7 s, delay it by 1200 ms.
- Effects sit under the voice. If you notice one as an effect, lower it by 3 to 6 dB.
- Match size: a small label does not land with a cinema boom.
- Vary them. The same whoosh five times sounds like a template.
- Run ambience a few frames across each cut to hide the join.

## Step 6: Sonic logo
2 to 3 seconds, 3 to 5 notes or one distinctive real sound, recognisable without the picture, and with a version that works quietly. Use it the same way at the end of every video. Compose it or commission it; do not imitate a known brand's sound.

## Step 7: Master
Working target for online video here: about **-14 LUFS** integrated, true peak at or under **-1 dBTP**. This is common practice, not an official rule for every platform; broadcasters give their own written spec, so ask for it.
```bash
python scripts/master_qc.py film.mp4 --preset reel --fix-audio film-mastered.mp4
```
(The script is in the `video-master-qc` skill.) Loudness is the last step, never a fix for a bad balance.

## Step 8: Listen three ways
1. Phone speaker at half volume: can you follow every word? Is the bass-only effect gone? Then it needs some higher sound too.
2. Headphones: clicks, hiss, bad joins.
3. Eyes closed: does the story still work?
Claude cannot hear the file. Measure what can be measured, say so, and ask the user to do these three checks.

## Common mistakes
- Music at the same level from start to end.
- Loud intro music before a quiet voice.
- Dead silence between clips in place of room sound.
- Stereo voice recorded on one side only: `-af "pan=mono|c0=c0"` keeps the good channel.
- Mixing on laptop speakers only.

## Output
Mixed file, separate voice, music and effects files, the spotting list with licences, measured loudness, and what the user should listen for.

## Related Skills
`edit-craft`, `video-master-qc`, `elevenlabs`, `acestep`, `davinci-resolve-audio-cleanup-podcast`, `video-conform`, `production-house-workflow`
