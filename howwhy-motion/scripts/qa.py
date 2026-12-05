#!/usr/bin/env python3
"""Measured QA for a rendered cut: loudness, peaks, gaps, clipping, frozen stretches.

Usage:
  python3 scripts/qa.py out/video.mp4 [--json] [--sheet out/sheet.png] [--max-hold 4.0]

Exit code 0 = passes the measured gates, 1 = a gate failed. Read the numbers, not the
verdict: the human pass (references/05-critique-loop.md) is still required.
"""
import argparse
import json
import os
import subprocess
import sys
import wave

import numpy as np

SR = 44100


def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def probe(path):
    r = sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
            "stream=width,height,r_frame_rate,nb_frames", "-show_entries", "format=duration",
            "-of", "json", path])
    d = json.loads(r.stdout or "{}")
    st = (d.get("streams") or [{}])[0]
    fr = st.get("r_frame_rate", "30/1").split("/")
    fps = float(fr[0]) / float(fr[1] or 1)
    return {
        "width": st.get("width"), "height": st.get("height"), "fps": round(fps, 3),
        "duration": float((d.get("format") or {}).get("duration", 0) or 0),
        "has_audio": bool(sh(["ffprobe", "-v", "error", "-select_streams", "a:0",
                              "-show_entries", "stream=codec_name", "-of", "csv=p=0", path]).stdout.strip()),
    }


def loudness(path):
    r = sh(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af",
            "loudnorm=I=-14:TP=-1:LRA=8:print_format=json", "-f", "null", "-"])
    t = r.stderr
    i, j = t.rfind("{"), t.rfind("}")
    if i < 0:
        return {}
    try:
        d = json.loads(t[i:j + 1])
    except Exception:
        return {}
    return {"lufs": float(d.get("input_i", -99)), "true_peak": float(d.get("input_tp", 0)),
            "lra": float(d.get("input_lra", 0)), "thresh": float(d.get("input_thresh", -99))}


def audio_stats(path):
    tmp = "/tmp/qa_audio.wav"
    sh(["ffmpeg", "-v", "error", "-y", "-i", path, "-ac", "1", "-ar", str(SR), tmp])
    if not os.path.isfile(tmp):
        return {}
    with wave.open(tmp, "rb") as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768.0
    if not len(x):
        return {}
    win = int(0.5 * SR)
    n = len(x) // win
    rms = np.sqrt(np.mean(x[: n * win].reshape(n, win) ** 2, axis=1)) if n else np.array([0.0])
    db = 20 * np.log10(np.maximum(rms, 1e-9))
    clipped = int(np.sum(np.abs(x) > 0.999))
    # longest run of samples at full scale
    runs = 0
    if clipped:
        idx = np.where(np.abs(x) > 0.999)[0]
        split = np.split(idx, np.where(np.diff(idx) > 1)[0] + 1)
        runs = max(len(s) for s in split)
    gaps = []
    for k, v in enumerate(db):
        if v < -50:
            gaps.append((round(k * 0.5, 2), round(v, 1)))
    return {"rms_db_per_half_second": [round(float(v), 1) for v in db],
            "mean_rms_db": round(float(np.mean(db)), 1),
            "silent_windows": gaps[:20], "clipped_samples": clipped,
            "longest_clip_run": runs}


def frozen(path, max_hold):
    info = probe(path)
    w, h = 135, 240
    tmp = "/tmp/qa_frames.gray"
    sh(["ffmpeg", "-v", "error", "-y", "-i", path, "-vf",
        f"fps=4,scale={w}:{h},format=gray", "-f", "rawvideo", tmp])
    if not os.path.isfile(tmp):
        return {"frozen_runs": [], "motion_mean": None}
    buf = np.fromfile(tmp, np.uint8)
    if not len(buf):
        return {"frozen_runs": [], "motion_mean": None}
    frames = buf.reshape(-1, h, w).astype(np.int16)
    diffs = np.abs(np.diff(frames, axis=0)).mean(axis=(1, 2))
    thr = 0.35  # mean abs difference below this at 4 fps reads as frozen
    runs, cur = [], None
    for i, d in enumerate(diffs):
        if d < thr:
            cur = (cur[0], i) if cur else (i, i)
        else:
            if cur and (cur[1] - cur[0] + 1) / 4.0 >= max_hold:
                runs.append({"start": round(cur[0] / 4.0, 2), "end": round((cur[1] + 1) / 4.0, 2),
                             "seconds": round((cur[1] - cur[0] + 1) / 4.0, 2)})
            cur = None
    if cur and (cur[1] - cur[0] + 1) / 4.0 >= max_hold:
        runs.append({"start": round(cur[0] / 4.0, 2), "end": round((cur[1] + 1) / 4.0, 2),
                     "seconds": round((cur[1] - cur[0] + 1) / 4.0, 2)})
    return {"frozen_runs": runs, "motion_mean": round(float(diffs.mean()), 3) if len(diffs) else None}


def sheet(path, out, step=2.0):
    r = sh(["ffmpeg", "-v", "error", "-y", "-i", path, "-vf",
            f"fps=1/{step},scale=270:480,tile=4x5:padding=6:margin=6:color=0x0B1220",
            "-frames:v", "1", out])
    return out if os.path.isfile(out) else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--sheet")
    ap.add_argument("--max-hold", type=float, default=4.0)
    ap.add_argument("--target", type=float, default=-14.0)
    a = ap.parse_args()

    info = probe(a.video)
    res = {"file": a.video, **info}
    if info["has_audio"]:
        res["loudness"] = loudness(a.video)
        res["audio"] = audio_stats(a.video)
    res.update(frozen(a.video, a.max_hold))
    if a.sheet:
        res["sheet"] = sheet(a.video, a.sheet)

    gates = []
    L = res.get("loudness") or {}
    if L:
        gates.append(("loudness -14 ± 0.5 LUFS", abs(L["lufs"] - a.target) <= 0.5, L["lufs"]))
        gates.append(("true peak ≤ -1 dBTP", L["true_peak"] <= -1.0, L["true_peak"]))
    A = res.get("audio") or {}
    if A:
        gates.append(("no clipping", A["clipped_samples"] == 0, A["clipped_samples"]))
    gates.append(("no frozen stretch > %.1fs" % a.max_hold, not res["frozen_runs"],
                  [r["seconds"] for r in res["frozen_runs"]]))
    res["gates"] = [{"check": c, "pass": bool(p), "value": v} for c, p, v in gates]
    res["pass"] = all(g["pass"] for g in gates)

    if a.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print(f"{a.video}  {info['width']}x{info['height']}  {info['fps']}fps  {info['duration']:.2f}s")
        for g in res["gates"]:
            print(("  PASS  " if g["pass"] else "  FAIL  ") + g["check"] + f"   {g['value']}")
        if res.get("motion_mean") is not None:
            print(f"  motion mean {res['motion_mean']} (low = static cut)")
        if res.get("sheet"):
            print("  sheet ->", res["sheet"])
    sys.exit(0 if res["pass"] else 1)


if __name__ == "__main__":
    main()
