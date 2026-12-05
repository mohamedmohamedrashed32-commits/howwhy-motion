#!/usr/bin/env python3
"""frame_mass.py - three checks a beat change has to survive.

R48 · the drawing band is the same every beat. If one beat's drawing is 500px tall and the next
      is 200px, a fixed travel distance stops reading as the same gesture.
R49 · the film closes on content. A blank final frame is a failure, not a fade.
R50 · the caption band is clear. No drawing may enter it, and the caption must not touch the
      drawing: overlapping marks are what makes Arabic text look squashed.

Usage:
  python3 scripts/frame_mass.py --stills out/stills            # all three checks
  python3 scripts/frame_mass.py --stills out/stills --strict

Exit 0 unless a check fails.
"""
import argparse
import glob
import os
import sys

import numpy as np
from PIL import Image

SAFE = (80, 250, 900, 1540)
BAND_TOL = 0.20        # a drawing may differ from the median band height by at most 20%
CAPTION_GAP_MIN = 40   # px of clear paper between the drawing and the caption
FINAL_INK_MIN = 0.015  # the last frame carries at least 1.5% ink


def masks(path):
    im = Image.open(path).convert("RGB")
    a = np.asarray(im, dtype=np.int16)
    h, w, _ = a.shape
    x0, y0, x1, y1 = (int(SAFE[0] * w / 1080), int(SAFE[1] * h / 1920),
                      int(SAFE[2] * w / 1080), int(SAFE[3] * h / 1920))
    box = a[y0:y1, x0:x1]
    flat = box.reshape(-1, 3)
    q = (flat // 8).astype(np.int32)
    key = q[:, 0] * 4096 + q[:, 1] * 64 + q[:, 2]
    vals, counts = np.unique(key, return_counts=True)
    bg = flat[key == vals[counts.argmax()]].mean(axis=0)
    ink = np.abs(box - bg.reshape(1, 1, 3)).sum(axis=2) > 36
    return ink, box, (x0, y0)


def rows(ink):
    return np.where(ink.any(axis=1))[0]


def split_drawing_caption(ink):
    """The caption is the lowest separate band of ink; the drawing is everything above it."""
    prof = ink.sum(axis=1)
    on = prof > 0
    if not on.any():
        return None, None
    bands, start = [], None
    for i, v in enumerate(on):
        if v and start is None:
            start = i
        elif not v and start is not None:
            bands.append((start, i - 1))
            start = None
    if start is not None:
        bands.append((start, len(on) - 1))
    # drop 1-2px rows (antialiasing noise) and merge bands separated by less than 45px
    # (a caption's own diacritics, the parts of one drawing)
    bands = [b for b in bands if b[1] - b[0] >= 6]
    merged = []
    for b in bands:
        if merged and b[0] - merged[-1][1] < 45:
            merged[-1] = (merged[-1][0], b[1])
        else:
            merged.append(list(b))
    # the top band is the title chip, which every beat carries; the bottom band is the caption
    # only if it is tall enough to be a line of text
    if len(merged) < 2:
        return (merged[0][0], merged[-1][1]), None
    top = merged[0]
    rest = merged[1:]
    last = rest[-1]
    if (last[1] - last[0] + 1) >= 30 and (last[0] - top[1]) > 200:
        return (rest[0][0], rest[-2][1]) if len(rest) > 1 else (None, None), (last[0], last[1])
    return (rest[0][0], rest[-1][1]), None


def main():
    ap = argparse.ArgumentParser(description="R48/R49/R50 beat-change checks")
    ap.add_argument("--stills", required=True)
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()

    files = sorted(glob.glob(os.path.join(a.stills, "still_*.png")))
    if not files:
        raise SystemExit("no still_*.png in " + a.stills)

    findings, bands = [], []
    print("%2s  %8s  %8s  %6s  %s" % ("#", "drawing", "caption", "gap", "file"))
    for i, f in enumerate(files, 1):
        ink, box, _ = masks(f)
        share = float(ink.mean())
        drawing, caption = split_drawing_caption(ink)
        d = (drawing[1] - drawing[0] + 1) if drawing else 0
        c = (caption[1] - caption[0] + 1) if caption else 0
        gap = (caption[0] - drawing[1]) if (caption and drawing) else -1
        bands.append(d)
        print("%2d  %8d  %8s  %6s  %s" % (i, d, c or "-", gap if gap >= 0 else "-", os.path.basename(f)))
        if i == len(files):
            if share < FINAL_INK_MIN:
                findings.append("still %d: the final frame is %.1f%% ink (R49 wants at least %.1f%%: "
                                "the film closes on content, never on a blank field; hold the last "
                                "drawing until the end of the station)" % (i, share * 100, FINAL_INK_MIN * 100))
        if caption and gap < CAPTION_GAP_MIN:
            findings.append("still %d: the caption sits %dpx from the drawing (R50 wants at least %dpx: "
                            "no drawing may enter the caption band; move the drawing up or the caption down)"
                            % (i, gap, CAPTION_GAP_MIN))

    drawing_bands = [b for b in bands if b]
    if drawing_bands:
        med = float(np.median(drawing_bands))
        for i, b in enumerate(drawing_bands, 1):
            if med and abs(b - med) / med > BAND_TOL:
                findings.append("still %d: the drawing is %dpx tall against a median of %dpx (R48 allows "
                                "%.0f%%: every beat draws in the same band, or the fixed travel stops "
                                "reading as one move)" % (i, b, med, BAND_TOL * 100))

    if findings:
        print("\nFINDINGS:")
        for f in findings:
            print(" -", f)
        if a.strict:
            sys.exit(1)
    else:
        print("\nPASS: same band, clear caption, content at the end.")


if __name__ == "__main__":
    main()
