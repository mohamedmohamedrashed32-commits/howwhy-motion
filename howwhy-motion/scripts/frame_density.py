#!/usr/bin/env python3
"""frame_density.py - the R40 gate: is the frame full enough to watch?

R40 says a beat has to be a drawn frame, not one small object in white space. Two of its
requirements are measurable, so this checker measures them:

  from the scene (no browser needed)
    drawn      how many custom path segments the beat draws, and how many ready-made icons it leans on
    supports   how many separate elements carry the beat besides the first one

  from the rendered stills (pass --stills)
    ink        the share of the safe zone covered by anything that is not the background
    dead       the share of a 5x9 tile grid inside the safe zone that is empty
    edges      the share of pixels sitting on an edge: how much detail there is to look at

Usage:
  python3 scripts/frame_density.py scene.json
  python3 scripts/frame_density.py scene.json --stills out/stills
  python3 scripts/frame_density.py scene.json --stills out/stills --strict

Exit code is 0 unless --strict and a threshold is missed.
"""
import argparse
import glob
import json
import os
import sys

import numpy as np
from PIL import Image, ImageFilter

# Thresholds, set from real frames (see references/16-frame-density.md for the calibration):
INK_MIN = 0.030        # 3.0% of the safe zone is the least that reads as a composed frame
SOLID_MIN = 0.020      # structural ink, hairlines eroded: the real subject and its parts
DEAD_MAX = 0.30        # at most 30% of the safe-zone tiles may be empty (measured on structural ink)
EDGE_MIN = 0.008       # 0.8% of pixels on an edge: below this the frame is a few flat shapes
PATHS_MIN = 8          # custom path segments per beat
SUPPORTS_MIN = 3       # separate elements per beat
ICON_MAX = 2           # ready-made icons allowed, and never as the only thing drawn

SAFE = (80, 250, 900, 1540)   # x0, y0, x1, y1 in the 1080x1920 frame


def safe_box(w, h):
    x0, y0, x1, y1 = SAFE
    return (int(x0 * w / 1080), int(y0 * h / 1920), int(x1 * w / 1080), int(y1 * h / 1920))


def pixel_metrics(path):
    im = Image.open(path).convert("RGB")
    w, h = im.size
    a = np.asarray(im, dtype=np.int16)
    x0, y0, x1, y1 = safe_box(w, h)
    a = a[y0:y1, x0:x1]

    flat = a.reshape(-1, 3)
    # the background is the most common colour in the box
    q = (flat // 8).astype(np.int32)
    keys = q[:, 0] * 4096 + q[:, 1] * 64 + q[:, 2]
    vals, counts = np.unique(keys, return_counts=True)
    bg_key = vals[counts.argmax()]
    bg = flat[keys == bg_key].mean(axis=0)
    dist = np.abs(a - bg.reshape(1, 1, 3)).sum(axis=2)
    ink = float((dist > 36).mean())

    # Structural ink: erode the ink mask by one pixel so hairline background texture (a floor grid,
    # a ruled sheet) does not count as content. A grid must not be able to pass a sparse frame.
    mask = (dist > 36).astype(np.uint8) * 255
    eroded = np.asarray(Image.fromarray(mask).filter(ImageFilter.MinFilter(3))) > 127
    solid = float(eroded.mean())

    th, tw = a.shape[0] // 9, a.shape[1] // 5
    dead = 0
    for r in range(9):
        for c in range(5):
            tile = eroded[r * th:(r + 1) * th, c * tw:(c + 1) * tw]
            if tile.size and float(tile.mean()) < 0.010:
                dead += 1
    dead_share = dead / 45.0

    edges = np.asarray(im.convert("L").filter(ImageFilter.FIND_EDGES), dtype=np.int16)
    edges = edges[y0:y1, x0:x1]
    edge = float((edges > 24).mean())
    return {"ink": ink, "solid": solid, "dead": dead_share, "edge": edge}


def scene_metrics(p):
    rows = []
    for i, s in enumerate(p.get("stations", []), 1):
        items = s.get("items", [])
        paths = 0
        icons = 0
        for it in items:
            if it.get("type") in ("svg", "scene") and isinstance(it.get("paths"), list):
                paths += len(it["paths"])
            elif it.get("type") == "icon":
                icons += 1
        rows.append({"station": i, "items": len(items), "paths": paths, "icons": icons,
                     "say": (s.get("say") or "")[:34]})
    return rows


def main():
    ap = argparse.ArgumentParser(description="R40 frame-density gate")
    ap.add_argument("json")
    ap.add_argument("--stills", help="folder of still_*.png rendered from this scene")
    ap.add_argument("--strict", action="store_true", help="exit 1 when a threshold is missed")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()

    p = json.load(open(a.json, encoding="utf-8"))
    rows = scene_metrics(p)
    findings = []

    if not a.quiet:
        print("%2s  %5s  %5s  %5s  %s" % ("#", "items", "paths", "icons", "first words"))
        for r in rows:
            print("%2d  %5d  %5d  %5d  %s" % (r["station"], r["items"], r["paths"], r["icons"], r["say"]))

    for r in rows:
        w = "station %d" % r["station"]
        if r["paths"] < PATHS_MIN:
            findings.append("%s: %d drawn path segments (R40 wants at least %d: a beat is a drawing, not a placeholder)"
                            % (w, r["paths"], PATHS_MIN))
        if r["items"] < SUPPORTS_MIN:
            findings.append("%s: %d elements (R40 wants at least %d: a subject plus supporting elements)"
                            % (w, r["items"], SUPPORTS_MIN))
        if r["icons"] > ICON_MAX:
            findings.append("%s: %d ready-made icons (R40 allows at most %d, and never as the only drawing)"
                            % (w, r["icons"], ICON_MAX))
        if r["paths"] == 0 and r["icons"] > 0:
            findings.append("%s: nothing is drawn, only ready-made icons (R40)" % w)

    if a.stills:
        files = sorted(glob.glob(os.path.join(a.stills, "still_*.png")))
        if not files:
            raise SystemExit("no still_*.png in " + a.stills)
        if not a.quiet:
            print("\n%2s  %6s  %6s  %6s  %6s  %s" % ("#", "ink", "solid", "dead", "edges", "file"))
        for i, f in enumerate(files, 1):
            m = pixel_metrics(f)
            if not a.quiet:
                print("%2d  %5.1f%%  %5.1f%%  %5.0f%%  %5.2f%%  %s"
                      % (i, m["ink"] * 100, m["solid"] * 100, m["dead"] * 100, m["edge"] * 100, os.path.basename(f)))
            w = "still %d" % i
            if m["ink"] < INK_MIN:
                findings.append("%s: ink covers %.1f%% of the safe zone (R40 wants at least %.1f%%)"
                                % (w, m["ink"] * 100, INK_MIN * 100))
            if m["solid"] < SOLID_MIN:
                findings.append("%s: structural ink on %.1f%% of the safe zone (R40 wants %.1f%%: a grid or a hairline outline is not a drawing)"
                                % (w, m["solid"] * 100, SOLID_MIN * 100))
            if m["dead"] > DEAD_MAX:
                findings.append("%s: %.0f%% of the safe-zone tiles are empty (R40 allows at most %.0f%%)"
                                % (w, m["dead"] * 100, DEAD_MAX * 100))
            if m["edge"] < EDGE_MIN:
                findings.append("%s: detail on %.2f%% of pixels (R40 wants at least %.2f%%: too few shapes to look at)"
                                % (w, m["edge"] * 100, EDGE_MIN * 100))

    if findings:
        print("\nFINDINGS:")
        for f in findings:
            print(" -", f)
        if a.strict:
            sys.exit(1)
    else:
        print("\nPASS: the frame is full enough by R40.")


if __name__ == "__main__":
    main()
