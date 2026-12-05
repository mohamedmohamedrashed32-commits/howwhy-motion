#!/usr/bin/env python3
"""Audit the camera in a scene against the grammar in references/17-camera-audit.md.

Usage:
  python3 scripts/camera_audit.py video.json [--strict] [--max-zoom 1.6] [--max-pan 600]

Exit 0 = no findings. Exit 1 = at least one finding (with --strict), or a scene that will not parse.
The script reads the scene, not the pixels: it checks moves per beat, zoom ratio, pan speed, moves
during a pure read, and moves with no stated purpose. Judging whether a move is good is a person's job.
"""
import argparse
import json
import sys

TEXT_TYPES = {"word", "number", "text", "caption", "label", "sub", "eyebrow"}
FRAME_W = 1080


def kf_points(cam):
    pts = []
    for k in cam.get("kf") or []:
        if not isinstance(k, dict):
            continue
        t = k.get("t", k.get("time", k.get("at", 0)))
        pts.append({
            "t": float(t or 0),
            "x": float(k.get("x", cam.get("x", 0)) or 0),
            "y": float(k.get("y", cam.get("y", 0)) or 0),
            "zoom": float(k.get("zoom", cam.get("zoom", 1)) or 1),
        })
    pts.sort(key=lambda p: p["t"])
    return pts


def audit(scene, max_zoom, max_pan):
    findings, rows = [], []
    for i, st in enumerate(scene.get("stations") or []):
        name = st.get("title") or st.get("eyebrow") or f"station {i + 1}"
        dur = float(st.get("duration") or 0) or 0.0001
        cam = st.get("camera") or {}
        pts = kf_points(cam)
        items = st.get("items") or []

        if pts:
            z0, z1 = pts[0]["zoom"], pts[-1]["zoom"]
            pan = sum(abs(b["x"] - a["x"]) + abs(b["y"] - a["y"]) for a, b in zip(pts, pts[1:]))
        else:
            z0 = z1 = float(cam.get("zoom") or 1)
            pan = 0.0

        ratio = (z1 / z0) if z0 else 1.0
        pan_speed = pan / dur
        moves = []
        if abs(ratio - 1) > 0.02:
            moves.append("zoom")
        if pan > 8:
            moves.append("pan")
        text_only = bool(items) and all(
            (it.get("type") in TEXT_TYPES) for it in items if isinstance(it, dict)
        )

        rows.append({
            "beat": i + 1, "name": name[:34], "dur": round(dur, 2),
            "zoom": f"{z0:.2f}->{z1:.2f}", "ratio": round(ratio, 2),
            "pan": round(pan), "pan_speed": round(pan_speed),
            "moves": "+".join(moves) or "static", "text_only": text_only,
        })

        base = f"beat {i + 1} ({name[:30]})"
        if len(moves) > 1:
            findings.append(("two-moves", base, f"{' and '.join(moves)} in one beat: keep the one that states the relationship"))
        if ratio > max_zoom or ratio < 1.0 / max_zoom:
            findings.append(("zoom-too-far", base, f"ratio {ratio:.2f} exceeds {max_zoom}x: split the beat or pull it back"))
        if pan_speed > max_pan:
            findings.append(("pan-too-fast", base, f"{pan_speed:.0f} px/s over {max_pan}: slow it or cut instead of panning"))
        if text_only and moves:
            findings.append(("move-during-read", base, f"{'+'.join(moves)} while the beat is a pure read: hold the camera"))
        if moves and not cam.get("purpose"):
            findings.append(("no-purpose", base, "no `purpose` string on the camera block: write it or delete the move"))
    return rows, findings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scene")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--max-zoom", type=float, default=1.6)
    ap.add_argument("--max-pan", type=float, default=600.0)
    args = ap.parse_args()

    try:
        with open(args.scene, encoding="utf-8") as fh:
            scene = json.load(fh)
    except Exception as exc:
        print(f"cannot read scene: {exc}")
        return 1

    rows, findings = audit(scene, args.max_zoom, args.max_pan)

    print(f"scene: {args.scene}  ({len(rows)} beats)\n")
    print(f"{'beat':>4}  {'duration':>8}  {'zoom':>11}  {'ratio':>5}  {'pan':>5}  {'px/s':>5}  {'moves':<12} {'read':<5} name")
    for r in rows:
        print(f"{r['beat']:>4}  {r['dur']:>8}  {r['zoom']:>11}  {r['ratio']:>5}  {r['pan']:>5}  "
              f"{r['pan_speed']:>5}  {r['moves']:<12} {'yes' if r['text_only'] else 'no':<5} {r['name']}")

    if not findings:
        print("\nno findings: one move per beat at most, speeds inside the thresholds.")
        return 0

    print(f"\n{len(findings)} finding(s):")
    for kind, where, detail in findings:
        print(f"  [{kind}] {where}: {detail}")
    print("\nFix each one, or record it as a controlled exception with its reason (references/17-camera-audit.md §5).")
    return 1 if args.strict else 0


if __name__ == "__main__":
    sys.exit(main())
