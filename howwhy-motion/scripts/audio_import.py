#!/usr/bin/env python3
"""Attach ready audio to a scene and measure it.

This build has no text-to-speech. You record or generate each line with the voice you chose
(any tool, any provider), then import the clips here: the script writes each station's `voice`
path and measures its duration from the audio itself, with the scene's `speed` and the station's
`pause` applied, so the timing you build on is the timing that will play.

Usage:
  python3 scripts/audio_import.py scene.json --voice 1=line1.wav --voice 2=line2.wav
  python3 scripts/audio_import.py scene.json --dir audio/        # clips named 1.wav, 2.wav, ...
  python3 scripts/audio_import.py scene.json --report            # measure what is attached, write nothing
"""
import argparse
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sfx
from make import decode

AUDIO_EXT = (".wav", ".mp3", ".m4a", ".flac", ".ogg", ".opus")


def main():
    a = argparse.ArgumentParser(description="import ready audio into a scene and measure it")
    a.add_argument("json")
    a.add_argument("--voice", action="append", default=[], metavar="N=PATH",
                   help="station number and the clip for it; repeat for each station")
    a.add_argument("--dir", help="folder of clips named after the station number (1.wav, 2.wav, ...)")
    a.add_argument("--pause", type=float, help="override the silence added after every station")
    a.add_argument("--report", action="store_true", help="measure and print; write nothing")
    a.add_argument("-o", "--out", help="write the updated scene here instead of in place")
    args = a.parse_args()

    path = os.path.abspath(args.json)
    base = os.path.dirname(path)
    p = json.load(open(path, encoding="utf-8"))
    stations = p.get("stations", [])
    if not stations:
        raise SystemExit("no stations in " + path)
    speed = float(p.get("speed", 1.0))

    clips = {}
    for spec in args.voice:
        if "=" not in spec:
            raise SystemExit("--voice wants N=PATH, got " + repr(spec))
        k, v = spec.split("=", 1)
        clips[int(k)] = v
    if args.dir:
        for f in sorted(glob.glob(os.path.join(args.dir, "*"))):
            stem = os.path.splitext(os.path.basename(f))[0]
            if f.lower().endswith(AUDIO_EXT) and stem.isdigit():
                clips.setdefault(int(stem), f)

    if not clips and not args.report:
        raise SystemExit("nothing to import: pass --voice N=PATH or --dir FOLDER")

    print("%2s  %-30s %6s  %5s  %7s" % ("#", "clip", "read", "pause", "station"))
    total = 0.0
    for i, s in enumerate(stations, 1):
        clip = clips.get(i) or s.get("voice")
        if not clip:
            raise SystemExit("station %d: no clip given and none attached" % i)
        full = clip if os.path.isabs(clip) else os.path.join(base, clip)
        if not os.path.isfile(full):
            raise SystemExit("station %d: no such file: %s" % (i, full))
        read = len(decode(full, speed=speed)) / sfx.SR
        pause = args.pause if args.pause is not None else float(s.get("pause", 0.25))
        s["voice"] = clip if not os.path.isabs(clip) else full
        s["duration"] = round(read + pause, 2)
        total += s["duration"]
        print("%2d  %-30s %6.2f  %5.2f  %7.2f" % (i, os.path.basename(full), read, pause, s["duration"]))
    print("total %.2fs over %d stations" % (total, len(stations)))

    if args.report:
        print("report only: the scene was not changed")
        return
    out = args.out or path
    json.dump(p, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("wrote", out)


if __name__ == "__main__":
    main()
