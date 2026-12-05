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
| `beatplan.md` | the motion director | the per-second table and the viewer-knowledge table |

Your package feeds the first three. If a number is in the script and not in the claims table, the film
stops at the claims check — so put the numbers in the handoff with their status, not just in the prose.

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
  {"beat": 1, "say": "قمر واحد يحطك على سطح كورة.",
   "focal": "the sphere around the phone", "action": "the sphere outline draws, then fills",
   "camera": "hold", "sound": "reveal on the sphere", "hold": 0.6, "claims": []},
  {"beat": 2, "say": "قمر تاني يضيقها لدايرة.",
   "focal": "the intersection ring", "action": "a second sphere draws, the ring between them lands",
   "camera": "push", "cameraPurpose": "push in as the ring appears: the ring is the new information",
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
      "eyebrow": "قمر واحد", "title": "كورة حوالين موبايلك", "duration": 2.6,
      "say": "قمر واحد يحطك على سطح كورة.",
      "camera": {"zoom": 1.0},
      "items": [
        {"type": "svg", "x": 0, "y": 0, "at": 0.15, "enter": "draw", "sfx": "reveal",
         "paths": [{"d": "M-150 0 A150 150 0 1 0 150 0 A150 150 0 1 0 -150 0", "stroke": "sky", "width": 5, "delay": 0, "dur": 0.8}]}
      ]
    },
    {
      "eyebrow": "قمر تاني", "title": "دايرة أضيق", "duration": 2.4,
      "say": "قمر تاني يضيقها لدايرة.",
      "camera": {"zoom": 1.0, "purpose": "push in as the ring appears: the ring is the new information",
                 "kf": [{"t": 0.0, "zoom": 1.0}, {"t": 1.8, "zoom": 1.05}]},
      "items": [
        {"type": "svg", "x": 120, "y": -40, "at": 0.1, "enter": "draw", "sfx": "pulse",
         "paths": [{"d": "M-40 -160 A160 160 0 1 0 280 -160 A160 160 0 1 0 -40 -160", "stroke": "sky", "width": 5, "delay": 0, "dur": 0.8}]}
      ]
    }
  ]
}
```

Notice what the conversion did and did not do: it kept the words untouched, turned each `action` into one
item with an arrival time and a cue, moved the camera purpose into `camera.purpose`, and left the durations
as estimates for the voice pass to replace.

## 5 · Sound cues the engine actually has

`reveal`, `hit_soft`, `sweep`, `pulse`, `resolve`, `chime`, `ink`, `transition`, `pop`, `whoosh`, `slide`,
`boom`, `tick`, `riser`, `click`, `zap`, `success`, `error`, `camera`, `magic`. Writing a cue that is not
on this list fails the scene check, and the fix is a different cue, not a new sound.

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
