# Architecture

Four pieces: a scene file, a builder, a frame engine, and a set of checkers. Everything else is content.

```
  brief.md + beatplan.md          (human/director work, references/02-beat-plan.md)
            │
            ▼
       scene.json  ──►  scripts/make.py  ──►  build/page.html  ──►  Chrome (headless)
            │                │                                        │
            │                │  voice: your imported clips            │  engine.js renders
            │                │  music/SFX: music.py, sfx.py          │  frame(t) as SVG
            │                ▼                                        ▼
            │           build/audio.wav (voice + sfx + music)                      PNG frames (30 fps)
            │                └──────────────► ffmpeg ◄───────────────┘
            │                                   │
            ▼                                   ▼
  scripts/claims_check.py                 out/video.mp4 (1080×1920, H.264 + AAC, −14 LUFS)
  scripts/camera_audit.py                 scripts/qa.py measures the result
```

## The scene file

One JSON file per film. Top level:

| Key | Meaning |
|---|---|
| `lang` | `ar` or `en`; sets RTL and the default voice |
| `format` | `9:16` (default) or `16:9` |
| `voice_style`, `speed` | how the read should sound, and the rate applied when a clip is imported |
| `music`, `sfx_gain`, `show_captions` | bed file or `null`, SFX level, burned captions on or off |
| `stations[]` | the beats, in order |

A station is one beat: `eyebrow`, `title`, `layout`, `duration` (seconds), `say` (the narration line),
`items[]` (what is on screen), and an optional `camera` block. A minimal station:

```json
{
  "title": "one microsecond is 300 metres",
  "duration": 3.2,
  "say": "كل ميكروثانية تأخير معناها ٣٠٠ متر غلط",
  "camera": {"zoom": 1.0, "purpose": "static: the number is being read"},
  "items": [
    {"type": "number", "to": 300, "at": 0.2, "unit": "متر"},
    {"type": "word", "text": "تأخير الإشارة", "at": 1.1, "sfx": "pop"}
  ]
}
```

Item types: `svg`, `scene`, `flow`, `meter`, `number`, `card`, `image`, `text`, `icon`, `word`, `bubble`.
Per-item keys that matter: `at` (when it arrives, synced to the voice), `kf` (keyframes for continuous
motion), `sfx` (a cue on arrival), `dimAt` (recede), `mark` (hand-drawn circle or cross), plus geometry
(`x`, `y`, `scale`, `width`, `fontSize`). The full list is in `references/02-beat-plan.md`.

## The engine

`scripts/engine.js` is a pure function of time: `render(t)` draws the whole frame for time `t` from the
scene, and `setup(scene)` returns the total duration. Nothing accumulates between frames, so a still at
`t = 4.2` is exactly the frame that appears at 4.2 s in the film, and a re-render is deterministic.

Arabic is shaped by the browser's text engine, not by us: the render page sets `direction: rtl` and
`unicode-bidi: plaintext`, and Chrome shapes the joined forms correctly in SVG `<text>`. Two consequences:
per-letter animations must use the ZWJ technique in `references/08-arabic-on-screen.md` §1, and a renderer
that is not a browser (librsvg, resvg, most server-side SVG) will *not* shape Arabic, so do not swap the
renderer without handling shaping yourself.

## The builder

`scripts/make.py` does four things and no more: it attaches and measures the audio you imported, it assembles
`build/page.html` with the scene and the engine inlined, it drives Chrome through Playwright to screenshot
every frame (or a set of stills), and it muxes the frames with the audio through ffmpeg.

- `--check` validates structure, assets, fonts and timing **without a browser**. This is what CI runs.
- `--stills` renders key frames plus a contact sheet.
- `--html` writes an interactive preview you can open yourself.
- No flag renders the MP4.

The browser is Playwright's bundled Chromium when it exists, otherwise an installed Chrome
(`HOWWHY_BROWSER=chrome|chromium` forces one).

## The checkers

| Script | Reads | Catches | Exits non-zero when |
|---|---|---|---|
| `make.py --check` | scene | missing assets, missing fonts, unparseable structure, timing that does not add up | anything is wrong |
| `claims_check.py` | scene + `CLAIMS.md` | a number on screen or in the voice that has no ledger row | any number is unlisted, or (with `--strict`) a row has no source |
| `camera_audit.py` | scene | two moves in a beat, a zoom past 1.6×, a pan past 600 px/s, a move during a pure read, a move with no purpose | `--strict` and any finding |
| `qa.py` | the rendered MP4 | wrong frame count or duration, loudness outside −14 LUFS, true peak above −1 dBTP, clipping, silent gaps, frozen stretches | a measured gate fails |

`qa.py` measures; it does not judge. It reports integrated loudness (LUFS), true peak, silence runs,
clipped samples, frozen frame runs longer than `--max-hold`, and writes a contact sheet. The judgement
passes are in `references/05-critique-loop.md`.

## The reference analyzer

`analyze.py` is not a checker: it studies a video someone points at (the owner's "like this") and turns it
into numbers the beat plan can copy. It needs **ffmpeg on PATH** and **numpy + pillow**, nothing else:
ffmpeg does the decoding, frame grabbing and audio extraction, and pillow only draws the contact sheets
and palette swatches. There is no OpenCV and no video library in the dependency list because nothing here
decodes video in Python.

```
python3 scripts/analyze.py reference.mp4 --out analysis/ref
```

| Output | What it is |
|---|---|
| `report.md` | duration, fps, frame size, whether it has audio, scene-cut times, motion curve summary, palette, pace and sound density |
| `sheets/` | contact sheets of the whole film, four columns, time-stamped |
| `motion/` | horizontal strips through transitions, so movement can be read frame to frame |
| `palette.png`, `palette.json` | the k-means palette of the film, with shares |
| `audio.wav` | the extracted audio bed for loudness and cue work |

What to read out of it, and the order to read it in, is in `references/09-reference-analysis.md`. The
script reports; the director decides what to borrow.

## What is deliberately not here

No timeline editor, no asset store, no cloud render, no model calls. Every dependency is either the
standard library, numpy, or ffmpeg, and the film is reproducible from the scene file alone.
