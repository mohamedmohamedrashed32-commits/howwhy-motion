#!/usr/bin/env python3
"""lang_check.py - R53: a film carries only its own language.

An English film with one Arabic label left in it looks careless to anyone who reads both
scripts, and it is invisible to a check that only reads the captions: the label is a small
text item beside a drawing. This walks every string a viewer can see - the chip, the
captions and every text item - and fails when it finds the other language.

Rules, by the scene's `lang`:
  en  no Arabic letters anywhere (U+0621-U+064A), and no Arabic-Indic digits
  ar  no Latin words of three letters or more. A brand handle ("@SomeHandle") is exempt in
      both languages: it is a name, it has no translation, and the end card must carry it. Units and single letters are allowed
      ("2°/s", "15°/h", "400 Hz"), because a film that puts its numbers in Latin digits
      on purpose must not be failed for it. A Latin word inside brackets is allowed too:
      "نموذج لغوي (LLM)" is how an Arabic film names a term that only exists in English.
      Mixed text such as an English phrase inside an Arabic sentence is caught, which is
      the failure this exists for.

Usage:
  python3 scripts/lang_check.py scene.json
  python3 scripts/lang_check.py scene.json --warn     # report, exit 0

Exit 1 on any finding unless --warn.
"""
import argparse
import json
import re
import sys

ARABIC = re.compile(r"[\u0621-\u064A\u0660-\u0669]")
LATIN_WORD = re.compile(r"[A-Za-z]{3,}")
PARENS = re.compile(r"\([^)]*\)|（[^）]*）")
HANDLE = re.compile(r"@[A-Za-z0-9_.]{2,}")


def strings(scene):
    """Every viewer-visible string in the scene, with where it came from."""
    for i, st in enumerate(scene.get("stations", []), 1):
        where = "station %d" % i
        if st.get("title"):
            yield where + " chip", st["title"]
        if st.get("say"):
            yield where + " say", st["say"]
        for cap in st.get("captions") or []:
            if cap.get("text"):
                yield where + " caption", cap["text"]
        for it in st.get("items") or []:
            for key in ("text", "title", "label"):
                if isinstance(it.get(key), str) and it[key].strip():
                    yield where + " item", it[key]


def main():
    ap = argparse.ArgumentParser(description="R53: no wrong-language text in the film")
    ap.add_argument("scene")
    ap.add_argument("--warn", action="store_true", help="report findings, exit 0")
    a = ap.parse_args()

    scene = json.load(open(a.scene, encoding="utf-8"))
    lang = scene.get("lang")
    if lang not in ("ar", "en"):
        raise SystemExit("scene lang must be 'ar' or 'en'")

    pattern = ARABIC if lang == "en" else LATIN_WORD
    want = "Arabic letters" if lang == "en" else "Latin words of 3+ letters"

    findings = []
    for where, text in strings(scene):
        probe = PARENS.sub(" ", text) if lang == "ar" else text
        probe = HANDLE.sub(" ", probe)
        hit = pattern.search(probe)
        if hit:
            findings.append((where, hit.group(0), text))

    if not findings:
        print("PASS: every string is in the film's own language (%s)." % lang)
        return

    print("%d string(s) in a %s film contain %s:" % (len(findings), lang, want))
    for where, hit, text in findings:
        print("  %s: %r  in  %r" % (where, hit, text))
    print("R53 · a film carries only its own language. The chip, the captions and every text "
          "item are checked; a label left in the other script is the failure this catches.")
    print("  fix: make the string follow the scene's lang, or drop it")
    if not a.warn:
        sys.exit(1)


if __name__ == "__main__":
    main()
