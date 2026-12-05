#!/usr/bin/env python3
"""band_check.py - R52: no frame may open with an empty drawing band.

A beat change is the one moment a flat-icon film can fall apart: the chip has already
switched to the new idea while the new drawing has not arrived yet, so the viewer watches
an empty frame. This checker samples the finished file and measures how much ink sits in
the drawing band.

The drawing band is rows 480-1340 of a 1080x1920 frame, x 80-900: the middle of the frame,
with the title chip above it and the caption below it excluded. Ink is any pixel more than
36 (sum of RGB) away from the band's own background colour.

Usage:
  python3 scripts/band_check.py out/video.mp4
  python3 scripts/band_check.py out/video.mp4 --fps 5 --min-ink 0.005 --strict

Exit 0 unless a frame falls under the threshold and --strict is passed (it reports either way).
"""
import argparse
import subprocess
import sys

import numpy as np

SAFE = (80, 250, 900, 1540)   # x0, y0, x1, y1 in the 1080x1920 frame
BAND = (480, 1340)            # the drawing band inside SAFE: chip and caption excluded
MIN_INK = 0.005               # 0.5% of the band; below this the band reads as blank
THRESH = 36


def frames(path, fps):
    """Yield (index, rgb array) at the sampling rate, scaled to 540x960."""
    probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                            "-of", "csv=p=0", path], capture_output=True, text=True, check=True)
    dur = float(probe.stdout.strip())
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf",
                          "fps=%s,scale=540:960" % fps, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    size = 540 * 960 * 3
    n = min(int(dur * fps), len(raw) // size)
    for i in range(n):
        yield i, np.frombuffer(raw[i * size:(i + 1) * size], np.uint8).reshape(960, 540, 3).astype(np.int16)


def ink_share(a):
    y0, y1 = BAND[0] // 4, BAND[1] // 4          # 1920 -> 960
    x0, x1 = SAFE[0] // 2, SAFE[2] // 2          # 1080 -> 540
    band = a[y0:y1, x0:x1]
    flat = band.reshape(-1, 3)
    q = (flat // 8).astype(np.int32)
    key = q[:, 0] * 4096 + q[:, 1] * 64 + q[:, 2]
    vals, counts = np.unique(key, return_counts=True)
    bg = flat[key == vals[counts.argmax()]].mean(axis=0)
    return float((np.abs(band - bg.reshape(1, 1, 3)).sum(axis=2) > THRESH).mean())


def main():
    ap = argparse.ArgumentParser(description="R52: the drawing band is never blank")
    ap.add_argument("video")
    ap.add_argument("--fps", type=float, default=5.0)
    ap.add_argument("--min-ink", type=float, default=MIN_INK)
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()

    vals = np.array([ink_share(img) for _, img in frames(a.video, a.fps)])
    if not len(vals):
        raise SystemExit("no frames decoded from " + a.video)
    blank = np.where(vals < a.min_ink)[0]
    print("%s  %d frames at %g fps" % (a.video.split("/")[-1], len(vals), a.fps))
    print("  min ink %.3f%%  mean %.3f%%  frames under %.1f%%: %d"
          % (vals.min() * 100, vals.mean() * 100, a.min_ink * 100, len(blank)))
    if len(blank):
        print("R52 · the drawing band must never be empty: the incoming beat has to be on screen "
              "at the frame the chip changes, or the outgoing one has to stay until it is")
        print("  fix: start each beat's drawing before its station starts (a lead-in of about 0.6 s), "
              "or hold the previous drawing until the new one has begun")
        print("  blank at: " + ", ".join("%.1fs" % (i / a.fps) for i in blank[:25]))
        if a.strict:
            sys.exit(1)
        return
    print("PASS: no frame opens with an empty drawing band.")


if __name__ == "__main__":
    main()
