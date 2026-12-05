#!/usr/bin/env python3
"""Cross-check every number in a scene against the project's CLAIMS.md.

Usage:
  python3 scripts/claims_check.py video.json [--claims CLAIMS.md] [--strict] [--ignore 1,2,3]

Exit 0 = every on-screen and spoken number is in the ledger.
Exit 1 = at least one number is not, or (with --strict) a ledger row is missing a source.

This checks provenance, not truth: a row in CLAIMS.md says where a number came from, not that
it is correct. See references/14-verification-and-claims.md.
"""
import argparse
import json
import os
import re
import sys

AR = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
# a number, optionally decimal, optionally with a unit glued on
NUM = re.compile(r"\d+(?:[.,]\d+)*")
UNIT = re.compile(r"(km|m|cm|mm|ms|µs|us|s|kg|g|%|x|px|hz|km/s|kmh|lux|db|°)", re.I)

TEXT_KEYS = ("text", "label", "value", "unit", "to", "say", "caption", "title", "eyebrow", "sub")


def norm(tok):
    t = tok.translate(AR).replace(",", "").replace(" ", "")
    if re.fullmatch(r"\d+\.\d+", t):
        t = t.rstrip("0").rstrip(".")
    return t


def walk(obj, path, out):
    """Collect strings with their location: stations[i] > items[j] > key."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            walk(v, path + [str(k)], out)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            walk(v, path + [str(i)], out)
    elif isinstance(obj, str):
        out.append(("/".join(path), obj))


def scene_numbers(scene):
    """[(number, where, raw)] for every number in the scene's text-bearing fields."""
    found = []
    stations = scene.get("stations") or []
    for i, st in enumerate(stations):
        fields = [(f"station{i + 1}/say", st.get("say") or "")]
        for key in ("title", "eyebrow", "caption", "sub"):
            if st.get(key):
                fields.append((f"station{i + 1}/{key}", str(st[key])))
        for j, it in enumerate(st.get("items") or []):
            if not isinstance(it, dict):
                continue
            for key in TEXT_KEYS:
                if key in it and isinstance(it[key], (str, int, float)):
                    fields.append((f"station{i + 1}/item{j + 1}/{key}", str(it[key])))
            # a numeric item states its target as `to`
            if it.get("type") == "number" and "to" in it:
                fields.append((f"station{i + 1}/item{j + 1}/to", str(it["to"])))
        for where, text in fields:
            for m in NUM.finditer(text):
                found.append((norm(m.group(0)), where, m.group(0)))
    # de-duplicate on (number, where)
    seen, uniq = set(), []
    for n, where, raw in found:
        if (n, where) in seen:
            continue
        seen.add((n, where))
        uniq.append((n, where, raw))
    return uniq


def ledger_rows(path):
    """[(row_number, claim_text, spoken_text, status, source, verified)] from the CLAIMS.md table."""
    rows = []
    if not os.path.exists(path):
        return rows
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if not line.strip().startswith("|"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 4:
                continue
            if set("".join(cells)) <= set("-: "):
                continue
            head = cells[0].lower()
            if head in ("#", "no", "no.", "id") or "claim as it appears" in head:
                continue
            try:
                num = int(re.sub(r"\D", "", cells[0]) or 0)
            except ValueError:
                continue
            if num == 0:
                continue
            rows.append({
                "n": num,
                "claim": cells[1] if len(cells) > 1 else "",
                "spoken": cells[2] if len(cells) > 2 else "",
                "status": cells[3] if len(cells) > 3 else "",
                "source": cells[4] if len(cells) > 4 else "",
                "verified": cells[6] if len(cells) > 6 else "",
            })
    return rows


def ledger_numbers(rows):
    """{normalised number: [row numbers]} from every numeric token in a row."""
    index = {}
    for r in rows:
        blob = " ".join([r["claim"], r["spoken"]])
        for m in NUM.finditer(blob):
            index.setdefault(norm(m.group(0)), []).append(r["n"])
    return index


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scene")
    ap.add_argument("--claims", default=None)
    ap.add_argument("--strict", action="store_true", help="also fail when a row has no source or is unverified")
    ap.add_argument("--ignore", default="", help="comma-separated numbers to ignore, e.g. beat ordinals")
    ap.add_argument("--allow-missing-ledger", action="store_true",
                    help="dry run only: do not fail when CLAIMS.md is absent")
    args = ap.parse_args()

    with open(args.scene, encoding="utf-8") as fh:
        scene = json.load(fh)

    claims_path = args.claims or os.path.join(os.path.dirname(os.path.abspath(args.scene)), "CLAIMS.md")
    if not os.path.exists(claims_path):
        claims_path = os.path.abspath("CLAIMS.md")
    ledger_missing = not os.path.exists(claims_path)
    rows = ledger_rows(claims_path)
    index = ledger_numbers(rows)
    ignore = {norm(x) for x in args.ignore.split(",") if x.strip()}

    found = scene_numbers(scene)
    uncovered, covered = [], []
    for n, where, raw in found:
        if n in ignore:
            continue
        if n in index:
            covered.append((n, where, raw, index[n]))
        else:
            uncovered.append((n, where, raw))

    print(f"scene:   {args.scene}")
    print(f"ledger:  {claims_path} ({len(rows)} rows)" if rows else f"ledger:  {claims_path} (missing or empty)")
    print(f"numbers: {len(found)} found, {len(covered)} in the ledger, {len(uncovered)} not\n")

    if covered:
        print("in the ledger")
        for n, where, raw, rn in covered:
            print(f"  {raw:<14} {where:<34} row {', '.join(map(str, rn))}")
        print()

    if uncovered:
        print("NOT in the ledger")
        for n, where, raw in uncovered:
            print(f"  {raw:<14} {where}")
        print()

    problems = []
    if ledger_missing and not args.allow_missing_ledger:
        problems.append(f"no claims ledger at {claims_path}: every project needs one before the first render (R34)")
    if uncovered:
        problems.append(f"{len(uncovered)} number(s) with no ledger row")

    if args.strict:
        for r in rows:
            if not r["source"] or r["source"].strip() in ("-", "—", ""):
                problems.append(f"row {r['n']} has no source: {r['claim'][:60]}")
            if r["verified"].lower() not in ("yes", "y", "✓"):
                problems.append(f"row {r['n']} is not verified: {r['claim'][:60]}")

    if problems:
        print("FAIL")
        for p in problems:
            print("  -", p)
        print("\nEvery number goes in CLAIMS.md with its source before it goes on screen (R34).")
        return 1

    print("PASS: every number is accounted for.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
