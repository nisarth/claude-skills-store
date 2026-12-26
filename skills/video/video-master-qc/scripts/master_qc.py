#!/usr/bin/env python3
"""Technical check of a finished video before it is delivered. Uses only ffmpeg and ffprobe.

  python master_qc.py final.mp4 --preset reel
  python master_qc.py final.mp4 --preset wide --fix-audio final-mastered.mp4

The input file is never changed. --fix-audio writes a NEW file: picture copied untouched,
audio brought to the preset loudness with a two-pass loudnorm. It refuses to overwrite a file.
Exit code: 0 = no FAIL, 1 = at least one FAIL, 2 = could not run.

Loudness targets are working targets for online video, not official platform rules.
"""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

PRESETS = {
    #            width height  max seconds (None = no limit)
    "reel":     (1080, 1920, 180),
    "feed":     (1080, 1350, None),
    "square":   (1080, 1080, None),
    "wide":     (1920, 1080, None),
    "uhd":      (3840, 2160, None),
}
TARGET_LUFS, LUFS_TOL, MAX_TP = -14.0, 1.5, -1.0


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def probe(path):
    p = run(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)])
    if p.returncode:
        raise RuntimeError(p.stderr.strip() or "ffprobe failed")
    return json.loads(p.stdout)


def analyse(path, has_audio):
    """One decode pass for black, freeze, silence and loudness."""
    cmd = ["ffmpeg", "-hide_banner", "-nostats", "-i", str(path),
           "-map", "0:v:0", "-vf", "scale=480:-2,blackdetect=d=0.3:pix_th=0.10,freezedetect=n=0.001:d=2"]
    if has_audio:
        cmd += ["-map", "0:a:0", "-af", "silencedetect=n=-50dB:d=1.5,ebur128=peak=true"]
    p = run(cmd + ["-f", "null", "-"])
    if p.returncode:
        raise RuntimeError("decode error: " + p.stderr.strip()[-300:])
    return p.stderr


def num(pattern, text):
    m = re.findall(pattern, text)
    try:
        return float(m[-1]) if m else None
    except ValueError:
        return None


def fix_audio(src, dst):
    if dst.exists():
        raise RuntimeError(f"{dst} already exists, choose another name")
    base = f"loudnorm=I={TARGET_LUFS}:TP=-1.5:LRA=11"
    p = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(src), "-map", "0:a:0",
             "-af", base + ":print_format=json", "-f", "null", "-"])
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", p.stderr)
    if not m:
        raise RuntimeError("could not measure loudness")
    d = json.loads(m.group(0))
    if "inf" in d["input_i"]:
        raise RuntimeError("audio is silent, nothing to master")
    af = (f"{base}:measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}"
          f":measured_thresh={d['input_thresh']}:offset={d['target_offset']}:linear=true")
    p = run(["ffmpeg", "-hide_banner", "-nostats", "-n", "-i", str(src), "-map", "0:v:0", "-map", "0:a:0",
             "-c:v", "copy", "-af", af, "-ar", "48000", "-c:a", "aac", "-b:a", "256k",
             "-movflags", "+faststart", str(dst)])
    if p.returncode:
        raise RuntimeError(p.stderr.strip()[-300:])


def check(path, preset):
    out = []
    add = lambda level, name, text: out.append((level, name, text))
    info = probe(path)
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    if not v:
        raise RuntimeError("no video stream")
    want_w, want_h, max_s = PRESETS[preset]
    w, h = v["width"], v["height"]
    dur = float(info["format"].get("duration", 0))
    if (w, h) == (want_w, want_h):
        add("PASS", "size", f"{w}x{h}")
    else:
        same = abs(w / h - want_w / want_h) < 0.01
        add("WARN" if same else "FAIL", "size", f"{w}x{h}, preset {preset} wants {want_w}x{want_h}")
    if max_s:
        add("PASS" if dur <= max_s else "FAIL", "length", f"{dur:.1f} s (limit used here {max_s} s)")
    n, d = (int(x) for x in v.get("avg_frame_rate", "0/1").split("/"))
    fps = n / d if d else 0
    vfr = v.get("avg_frame_rate") != v.get("r_frame_rate")
    add("WARN" if vfr or fps < 23 else "PASS", "frame rate", f"{fps:.2f} fps" + (", looks variable" if vfr else ""))
    add("PASS" if v["codec_name"] == "h264" else "WARN", "codec", v["codec_name"])
    add("PASS" if v.get("pix_fmt") == "yuv420p" else "FAIL", "pixel format", f"{v.get('pix_fmt')} (yuv420p plays everywhere)")
    tags = [v.get("color_space"), v.get("color_transfer"), v.get("color_primaries")]
    add("PASS" if all(t == "bt709" for t in tags) else "WARN", "colour tags", "/".join(str(t) for t in tags) + " (want bt709 x3)")

    log = analyse(path, bool(a))
    blacks = [(float(s), float(e)) for s, e in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", log)]
    inner = [b for b in blacks if b[0] > 0.5 and b[1] < dur - 0.5]
    if blacks and blacks[0][0] <= 0.05:
        add("FAIL" if preset == "reel" else "WARN", "opening", f"starts on black for {blacks[0][1]:.1f} s")
    add("WARN" if inner else "PASS", "black inside", ", ".join(f"{s:.1f}-{e:.1f} s" for s, e in inner[:6]) or "none")
    fr = re.findall(r"freeze_start: ([\d.]+)", log)
    add("WARN" if fr else "PASS", "frozen picture", ("from " + ", ".join(f"{float(x):.1f} s" for x in fr[:6])) if fr else "none over 2 s")
    if not a:
        add("FAIL", "audio", "no audio track")
        return out
    i, tp = num(r"I:\s+(-?[\d.]+) LUFS", log), num(r"Peak:\s+(-?[\d.]+|-inf) dBFS", log)
    if i is None or i <= -69:
        add("FAIL", "loudness", "track is silent")
    else:
        add("PASS" if abs(i - TARGET_LUFS) <= LUFS_TOL else "FAIL", "loudness", f"{i:.1f} LUFS (target {TARGET_LUFS:.0f} +/- {LUFS_TOL})")
        if tp is not None:
            add("PASS" if tp <= MAX_TP else "FAIL", "true peak", f"{tp:.1f} dBTP (keep at or under {MAX_TP:.0f})")
    si = re.findall(r"silence_start: (-?[\d.]+)", log)
    add("WARN" if si else "PASS", "silence", ("from " + ", ".join(f"{max(0, float(x)):.1f} s" for x in si[:6])) if si else "none over 1.5 s")
    add("PASS" if a.get("sample_rate") == "48000" else "WARN", "sample rate", f"{a.get('sample_rate')} Hz")
    ad = float(a.get("duration") or dur)
    vd = float(v.get("duration") or dur)
    add("PASS" if abs(ad - vd) < 0.25 else "WARN", "audio vs picture length", f"{ad:.2f} s vs {vd:.2f} s")
    return out


def main():
    ap = argparse.ArgumentParser(description="Technical check of a finished video")
    ap.add_argument("video", type=Path)
    ap.add_argument("--preset", choices=PRESETS, default="reel")
    ap.add_argument("--fix-audio", type=Path, metavar="NEW.mp4")
    a = ap.parse_args()
    try:
        if not a.video.is_file():
            raise RuntimeError(f"not found: {a.video}")
        target = a.video
        if a.fix_audio:
            fix_audio(a.video, a.fix_audio)
            print(f"Wrote {a.fix_audio}")
            target = a.fix_audio
        rows = check(target, a.preset)
    except (RuntimeError, OSError) as e:
        print(f"ERROR: {e}")
        return 2
    print(f"{target.name} [{a.preset}]")
    for level, name, text in rows:
        print(f"  {level:<4} {name:<24} {text}")
    fails = sum(r[0] == "FAIL" for r in rows)
    warns = sum(r[0] == "WARN" for r in rows)
    print(f"Result: {fails} fail, {warns} to look at. This checks the file, not the craft: still watch it.")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
