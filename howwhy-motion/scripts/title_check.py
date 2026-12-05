#!/usr/bin/env python3
"""title_check.py - does the title chip actually appear in the rendered video?

The engine once pushed the title group without a baseOpacity, so the computed opacity was NaN.
Chrome silently ignores an invalid style.opacity, so the element kept the 0 it was given on the
first frame: the title and eyebrow never appeared in the video, while every still showed them.
A still cannot catch that. This check reads the finished file.

Usage:
  python3 scripts/title_check.py out/video.mp4 --stations 10 --duration 33.3
  python3 scripts/title_check.py out/video.mp4 --times 1.2,4.0,7.4

Exit 0 when every sampled frame carries the title band; 1 when any frame is missing it.
"""
import argparse
import subprocess
import sys
import tempfile
import os

import numpy as np
from PIL import Image

BAND = (0.10, 0.30)   # the title band as a share of frame height: 10% to 30%
INK_MIN = 0.020       # the chip plus its text covers at least 2% of that band


def frame_at(video, t):
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as f:
        path = f.name
    subprocess.run(["ffmpeg", "-v", "error", "-ss", "%.3f" % t, "-i", video, "-frames:v", "1", "-y", path],
                   check=True)
    return path


def title_ink(path):
    a = np.asarray(Image.open(path).convert("RGB"), dtype=np.int16)
    h, w, _ = a.shape
    band = a[int(h * BAND[0]):int(h * BAND[1]), int(w * 0.08):int(w * 0.92)]
    flat = band.reshape(-1, 3)
    q = (flat // 8).astype(np.int32)
    key = q[:, 0] * 4096 + q[:, 1] * 64 + q[:, 2]
    vals, counts = np.unique(key, return_counts=True)
    bg = flat[key == vals[counts.argmax()]].mean(axis=0)
    return float((np.abs(band - bg.reshape(1, 1, 3)).sum(axis=2) > 36).mean())


def main():
    ap = argparse.ArgumentParser(description="verify the title chip appears in the rendered video")
    ap.add_argument("video")
    ap.add_argument("--times", help="comma-separated sample times in seconds")
    ap.add_argument("--stations", type=int, default=10, help="number of stations, sampled mid-hold")
    ap.add_argument("--duration", type=float, default=None, help="body duration (before the tail)")
    a = ap.parse_args()

    if a.times:
        times = [float(x) for x in a.times.split(",")]
    else:
        body = a.duration if a.duration else a.stations * 3.0
        step = body / a.stations
        times = [i * step + step * 0.6 for i in range(a.stations)]

    bad = []
    for t in times:
        p = frame_at(a.video, t)
        ink = title_ink(p)
        os.unlink(p)
        flag = "ok " if ink >= INK_MIN else "MISSING"
        print("  t=%6.2fs  title band ink %5.2f%%  %s" % (t, ink * 100, flag))
        if ink < INK_MIN:
            bad.append(t)

    if bad:
        print("\nFAIL: the title chip is missing at %d of %d sampled frames (first at %.2fs).\n"
              "R51 · the title must be visible in the video, not only in the stills. Check that the\n"
              "title item carries baseOpacity: 1 (engine.js, both title pushes); without it the\n"
              "computed opacity is NaN and Chrome keeps the element's initial 0."
              % (len(bad), len(times), bad[0]))
        sys.exit(1)
    print("\nPASS: the title chip is on screen at every sampled frame.")


if __name__ == "__main__":
    main()
