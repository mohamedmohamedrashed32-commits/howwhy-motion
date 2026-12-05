# Handoff to the motion skill: the contract

This file is the bridge. Without it the script package is a long prompt and the motion director has to
translate prose into a scene file by hand, which is where sync, timing and meaning get lost.

Read it before writing the handoff block, and read the motion skill's `references/02-beat-plan.md` §5 for
the scene format itself.

## 1 · What the motion skill consumes

One film is four files in its own project folder (motion rule R2: every film is its own project):

| File | Written by | What it carries |
|---|---|---|
| `scene.json` | the motion director, from your handoff block | everything the engine draws, says and sounds |
| `CLAIMS.md` | you start it, the motion director finishes it | every number on screen or in the voice, with status and source |
| `pronunciation.json` | you start it | the spoken form of every risky word, term and number |
| `beatplan.md` | the motion director, from your scene map | the per-second table and the viewer-knowledge table, in seconds |

Your package feeds the first three. If a number is in the script and not in the claims table, the film
stops at the claims check — so put the numbers in the handoff with their status, not just in the prose.

**Who writes what, and where the boundary is.** You deliver a *scene map*: one row per beat carrying the
words, the focal point, the action, the camera intent and the cue — the shape in §3, no seconds. The motion
director turns that map into the per-second `beatplan.md` and the `scene.json` stations: only they hold the
measured clip lengths, the frame budget and the engine's limits, so the seconds and the item timings are
theirs to set. You never write a per-second table, and they never rewrite your words. If a beat cannot be
built as written, the motion director comes back with the constraint that blocks it, not with a new script.

## 2 · Field mapping: beat → station

A scene is `{"lang", "format", "voice_name", "speed", "music", "sfx_gain", "stations": [...]}`. Each beat
becomes one station.

| In your handoff block | In the scene | Required | Notes |
|---|---|---|---|
| `beat` (1, 2, 3 …) | array order | yes | order is the film; there is no `id` field in the engine |
| `say` (exact words) | `say` | yes | the spoken words only, no bracketed cues: the TTS reads this string |
| — | `eyebrow` | no | a 2–4 word label above the title |
| `focal` / the beat's idea | `title` | no | one short line, the beat's claim in the viewer's words |
| `duration` | `duration` | yes | seconds; the motion director replaces it with the measured clip length + pause |
| `action` (what moves) | `items[]` | yes | one entry per drawn object, with `at`, `enter`, `sfx` |
| `camera` + `cameraPurpose` | `camera: {zoom, kf, purpose}` | purpose yes if the camera moves | one move per beat, ≤1.6× zoom, ≤600 px/s |
| `sound` (cue + which event) | `item.sfx` | yes when the beat has an event | the engine has a fixed cue set; see §5 |
| `hold` | the last `kf` point, or `duration` slack | yes | a hold is planned, not left over |
| `claim #` | `CLAIMS.md` row | yes for every number | status + source + arithmetic |

Item fields that matter: `type`, `at` (seconds into the station), `enter` (`draw`, `rise`, `pop`, `slam`,
`drop`, `slide_left`, `slide_right`, `fade`, `spin`, `swing`), `sfx`, `kf` (continuous motion after entry),
`dimAt` (when it recedes because the next idea owns the eye), `exit`.

## 3 · The handoff block

One object per beat, and nothing else. This is what the motion director reads:

```json
{
  "film": {
    "topic": "…",
    "takeaway": "the one sentence the viewer must leave with",
    "lang": "ar",
    "format": "9:16",
    "target_seconds": 35,
    "beats": 13
  },
  "voice": { "character": "…", "pace": "…", "stresses": ["…"], "pauses": ["…"] },
  "look": { "base": "board | navy | other", "palette_roles": { "signal": "sky", "error": "crimson" } },
  "beats_detail": [
    {
      "beat": 1,
      "say": "exact words, no cues",
      "focal": "what the eye must land on",
      "action": "what draws, moves, opens, transforms",
      "camera": "hold | push | pull",
      "cameraPurpose": "the sentence that defends the move",
      "sound": "cue on the arrival of X",
      "hold": 0.8,
      "claims": [1]
    }
  ],
  "claims": [
    { "n": 1, "on_screen": "…", "spoken": "…", "status": "measured", "source": "…", "arithmetic": "…" }
  ],
  "constraints": ["no pen sounds", "no icon slideshow", "one focal point per beat"]
}
```

Rules for filling it:

- `say` is the final narration, word for word. If a performance cue matters, put it in `voice`, not in
  `say`.
- Every beat has one focal point and one change. If a beat needs two, it is two beats.
- `cameraPurpose` is required whenever `camera` is not `hold`. A move with no sentence fails the camera
  audit.
- Every number carries a `claims` entry. A number with no entry stops the film.
- Sum of `duration` (or the measured clips plus pauses) must land inside 30–45 s unless the brief records
  an approval for longer.

## 4 · Worked conversion (two beats, real and checkable)

Handoff:

```json
{"beats_detail": [
  {"beat": 1, "say": "العدسة بتحوّل الضوء كله في نقطة واحدة.",
   "focal": "the lens outline", "action": "the lens draws as a circle, then takes a soft fill",
   "camera": "hold", "sound": "reveal on the lens", "hold": 0.6, "claims": []},
  {"beat": 2, "say": "وكل ما تقرّب، النقطة تصغر.",
   "focal": "the point the lens closes on", "action": "a second, smaller ring draws inside the lens and closes on the point",
   "camera": "push", "cameraPurpose": "push in as the ring closes: the smaller point is the new information",
   "sound": "pulse on the ring", "hold": 0.5, "claims": []}
]}
```

Scene:

```json
{
  "lang": "ar", "format": "9:16", "voice_name": "ar-EG-ShakirNeural", "speed": 1.0,
  "sfx_gain": 0.30, "music": null, "show_captions": false,
  "stations": [
    {
      "eyebrow": "العدسة", "title": "الضوء في نقطة", "duration": 2.6,
      "say": "العدسة بتحوّل الضوء كله في نقطة واحدة.",
      "camera": {"zoom": 1.0},
      "items": [
        {"type": "svg", "x": 0, "y": 0, "at": 0.15, "enter": "draw", "sfx": "reveal",
         "paths": [{"d": "M-150 0 A150 150 0 1 1 150 0 A150 150 0 1 1 -150 0", "stroke": "sky", "width": 5, "delay": 0, "dur": 0.8}]}
      ]
    },
    {
      "eyebrow": "كل ما تقرّب", "title": "نقطة أصغر", "duration": 2.4,
      "say": "وكل ما تقرّب، النقطة تصغر.",
      "camera": {"zoom": 1.0, "purpose": "push in as the ring appears: the ring is the new information",
                 "kf": [{"t": 0.0, "zoom": 1.0}, {"t": 1.8, "zoom": 1.05}]},
      "items": [
        {"type": "svg", "x": 120, "y": -40, "at": 0.1, "enter": "draw", "sfx": "pulse",
         "paths": [{"d": "M-40 -160 A160 160 0 1 1 280 -160 A160 160 0 1 1 -40 -160", "stroke": "sky", "width": 5, "delay": 0, "dur": 0.8}]}
      ]
    }
  ]
}
```

Notice what the conversion did and did not do: it kept the words untouched, turned each `action` into one
item with an arrival time and a cue, moved the camera purpose into `camera.purpose`, and left the durations
as estimates for the voice pass to replace.

**Two arcs, one circle, and the flags are the whole story.** `M-150 0 A150 150 0 1 1 150 0 A150 150 0 1 1 -150 0`
is the form used here: start at the left point, draw one semicircle, then draw the other semicircle back to
the start. Both halves turning the same way (`sweep=1` and `sweep=1`) closes the circle.

The same circle can be written with `sweep=0` twice, and the two versions are the same picture: rendered at
420×420 with a 6 px stroke, the difference is **0 pixels out of 176,400**, with a maximum channel difference
of 0 — the two PNGs are byte-identical. We use the `sweep=1` pair because the second arc then visibly
continues in the same rotational direction as the first, which is easier to read when you are checking a
path by eye.

The error that actually breaks a circle is **mixing** the flags — first `sweep=0`, second `sweep=1` — which
retraces the same half twice and leaves a semicircle. `examples/ar.json` uses the two-arc form at a smaller
radius, and the one-arc form `M-55 -20 A16 16 0 1 1 -54.9 -20 Z` closes a near-full circle by offsetting the
end point by a tenth of a unit. Check any new arc by rendering it before it ships.

## 5 · Sound cues the engine actually has

There is one approved cue set and one place that defines it: the motion skill's
`references/04-sound-design.md` Appendix A, the cue-to-event map. Name the event in your handoff ("reveal on
the lens"), and the motion director picks the cue from that appendix. Do not carry a cue list of your own
here: a second copy drifts, and a cue the engine does not have fails `make.py --check` while a cue outside the
approved palette passes the check and still sounds wrong. The engine's full inventory is `scripts/sfx.py`;
the appendix says which of those a film may use.

## 6 · Prove the handoff before it leaves

Run these from the film's project folder; the motion skill's scripts are the only authority on whether the
handoff converted correctly:

```bash
python3 <motion>/scripts/make.py scene.json --check      # structure, assets, fonts, timing
python3 <motion>/scripts/claims_check.py scene.json      # every number has a ledger row
python3 <motion>/scripts/camera_audit.py scene.json --strict   # one move per beat, with a purpose
```

A handoff is done when the scene built from it passes all three, and the durations in it are within
0.2 s of the measured voice clips. Until then it is a draft, and saying otherwise is the one failure this
document exists to prevent.
