#!/usr/bin/env python3
"""endcard.py - R54: the film ends on a card that points at the right channel.

The failure this exists for: a set of English films shipped ending on the Arabic channel's
handle, so every English viewer was sent to the wrong place. Nothing in the picture looked
wrong, and no other gate reads the handle.

  python3 scripts/endcard.py --check scene.json [more.json ...]
  python3 scripts/endcard.py --append scene.json --handle @SomeHandle --takeaway "the line"

--check enforces, on every scene given:
  * the last station is an end card: 2.5 s or longer, and it is the last thing in the film
  * it carries exactly one @handle
  * it restates the takeaway: at least one text string that is not the handle
  * across scenes, one handle per language, and the Arabic and English handles differ -
    that is the rule that catches an English film pointing at the Arabic channel

--append writes the card in, in the scene's own language and direction, so a build never has
to hand-author one. It refuses to append twice.

Exit 1 on any finding.
"""
import argparse
import json
import re
import sys

HANDLE = re.compile(r"@[A-Za-z0-9_.]{2,}")
MIN_SECONDS = 2.5


def card_texts(st):
    out = []
    for it in st.get("items") or []:
        for key in ("text", "title", "label"):
            if isinstance(it.get(key), str) and it[key].strip():
                out.append(it[key].strip())
    for cap in st.get("captions") or []:
        if cap.get("text"):
            out.append(cap["text"].strip())
    return out


def check(path):
    scene = json.load(open(path, encoding="utf-8"))
    lang = scene.get("lang")
    sts = scene.get("stations") or []
    if not sts:
        return None, ["%s: no stations" % path]
    last = sts[-1]
    errs = []
    dur = float(last.get("duration") or 0)
    if dur < MIN_SECONDS:
        errs.append("%s: last station is %.2fs, an end card needs %.1fs or more"
                    % (path, dur, MIN_SECONDS))
    texts = card_texts(last)
    handles = sorted({m.group(0) for t in texts for m in HANDLE.finditer(t)})
    if not handles:
        errs.append("%s: the last station carries no @handle" % path)
    if len(handles) > 1:
        errs.append("%s: the last station carries %d handles: %s" % (path, len(handles), ", ".join(handles)))
    body = [t for t in texts if not HANDLE.search(t)]
    if not body:
        errs.append("%s: the end card has no takeaway line, only a handle" % path)
    return (lang, handles[0] if handles else None), errs


def append(path, handle, takeaway, seconds):
    scene = json.load(open(path, encoding="utf-8"))
    if scene.get("stations") and scene["stations"][-1].get("id") == "card":
        raise SystemExit("%s already ends on a card" % path)
    lang = scene.get("lang")
    d = "rtl" if lang == "ar" else "ltr"
    card = {"id": "card", "bg": "#F8FAFB", "pos": {"x": 0, "y": 0}, "duration": seconds,
            "title": takeaway, "say": "",
            "items": [
                {"type": "text", "text": takeaway, "x": 0, "y": 0, "fontSize": 76 if lang == "ar" else 68,
                 "color": "#111820", "at": 0.10, "dir": d, "maxWidth": 820, "weight": 800,
                 "kf": [{"t": 0.0, "x": 0, "y": -140, "opacity": 0},
                        {"t": 0.32, "x": 0, "y": -140, "opacity": 1}]},
                {"type": "text", "text": handle, "x": 0, "y": 0, "fontSize": 54,
                 "color": "#09A3E8", "at": 0.34, "dir": "ltr", "maxWidth": 820, "weight": 800,
                 "kf": [{"t": 0.0, "x": 0, "y": 60, "opacity": 0},
                        {"t": 0.56, "x": 0, "y": 60, "opacity": 1}]},
            ],
            "captions": [{"at": 0.0, "end": round(seconds - 0.05, 2), "text": takeaway}]}
    scene["stations"].append(card)
    json.dump(scene, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("appended end card %s to %s (%.1fs)" % (handle, path, seconds))


def main():
    ap = argparse.ArgumentParser(description="R54: a language-correct end card")
    ap.add_argument("scenes", nargs="+")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--append", action="store_true")
    ap.add_argument("--handle")
    ap.add_argument("--takeaway")
    ap.add_argument("--seconds", type=float, default=2.8)
    a = ap.parse_args()

    if a.append:
        if not (a.handle and a.takeaway):
            raise SystemExit("--append needs --handle and --takeaway")
        for p in a.scenes:
            append(p, a.handle, a.takeaway, a.seconds)
        return

    errs, by_lang = [], {}
    for p in a.scenes:
        got, e = check(p)
        errs += e
        if got:
            lang, handle = got
            by_lang.setdefault(lang, set()).add(handle)

    for lang, hs in sorted(by_lang.items()):
        if len(hs) > 1:
            errs.append("%s films use %d different handles: %s" % (lang, len(hs), ", ".join(sorted(hs))))
    if "ar" in by_lang and "en" in by_lang:
        shared = by_lang["ar"] & by_lang["en"]
        if shared:
            errs.append("Arabic and English films share the handle %s - one of them points at "
                        "the wrong channel" % ", ".join(sorted(shared)))

    if errs:
        for e in errs:
            print("  " + e)
        print("R54 · the end card names the handle of the channel the film is going to, and "
              "restates the takeaway.")
        sys.exit(1)
    summary = ", ".join("%s: %s" % (k, ", ".join(sorted(v))) for k, v in sorted(by_lang.items()))
    print("PASS: end card present on %d scene(s) - %s" % (len(a.scenes), summary))


if __name__ == "__main__":
    main()
