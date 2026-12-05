# howwhy-motion

An open pipeline in two skills for short, narration-led **9:16 explainer videos**: **howwhy-script-prompt**
turns a topic into a script, a beat plan and a production handoff, then **howwhy-motion** builds it into a
film — drawing frame by frame in front of the viewer, Arabic typography handled properly, designed sound, and
a critique loop that rejects the film until the defects are gone.

Written for one channel — **"إزاي وليه؟ | How & Why"**, Egyptian Arabic explainers — and written so that any
AI agent, or any person, can pick it up and work to the same standard without being told twice.

![Stills rendered by the engine from the demo scenes](docs/img/contact-sheet.png)

*Frames rendered by `scripts/make.py` from the demo scenes in `examples/`. Arabic shaping, the navy/orange
identity and the caption system are the engine's, not a mockup.*

## Two skills, three stages

The repository is two skills that hand off to each other:

```
topic ─► howwhy-script-prompt ─► script, runtime, direction, handoff block ─► howwhy-motion ─► scene JSON ─► film
```

- [`howwhy-script-prompt/`](howwhy-script-prompt) writes the film: narration, an honest runtime, voice and
  sound direction, a beat-by-beat visual plan, and a handoff block shaped like the scene file.
- [`howwhy-motion/`](howwhy-motion) builds it: the SVG engine, the sound, the render, and the checkers that
  decide whether it is finished.

The contract between them is
[`howwhy-script-prompt/references/handoff-to-motion.md`](howwhy-script-prompt/references/handoff-to-motion.md):
field mapping, a worked conversion, and the three commands that prove it. Either skill works on its own;
together they remove the step where a long prompt has to be translated into a scene file by hand.

## Licensing, in one line

**Code is MIT** ([`LICENSE`](LICENSE)). **Writing is CC BY 4.0** ([`LICENSE-CONTENT`](LICENSE-CONTENT)).
Both allow commercial use and modification; the one condition either way is credit, which lives in
[`NOTICE.md`](NOTICE.md). Nothing here is "all rights reserved".

## Why this exists

Most "AI video" output fails the same three ways: it explains with cards instead of drawing, it puts Arabic
on screen the way a Latin layout would, and nobody looks at the result critically before it ships. This
repository is one director's answer to those three failures, written down as rules with a check attached to
each one, plus the small engine that makes the rules executable.

It is not a template library and not a render farm. It is the standard, the checks, and the minimum tooling
to meet the standard.

## What is inside

| Path | What it is |
|---|---|
| [`howwhy-script-prompt/SKILL.md`](howwhy-script-prompt/SKILL.md) | the writing half: the script, the runtime arithmetic, narration and sound direction, the handoff block, and the contract into the scene schema |
| [`howwhy-motion/SKILL.md`](howwhy-motion/SKILL.md) | the operating manual: **40 numbered rules**, each with *what*, *why* and *how you check it*, the pipeline, and the engine commands |
| [`howwhy-motion/references/`](howwhy-motion/references) | **17 reference files** — directing craft, beat planning, motion, sound, critique, assets, render checks, Arabic on screen, reference analysis, tooling, styles, pronunciation, shot design, verification, length, comprehension and metaphor, camera audit |
| [`howwhy-motion/scripts/`](howwhy-motion/scripts) | the engine and the checkers: `make.py`, `engine.js`, `audio_import.py`, `qa.py`, `music.py`, `sfx.py`, `analyze.py`, `claims_check.py`, `camera_audit.py` |
| [`howwhy-motion/templates/`](howwhy-motion/templates) | the four documents every project starts from |
| [`howwhy-motion/examples/`](howwhy-motion/examples) | three working scene files you can render right now |
| [`docs/`](docs) | [architecture](docs/ARCHITECTURE.md), [setup](docs/SETUP.md), [audio: import a read](docs/AUDIO.md), and [what is proven and what is not](docs/VALIDATION.md) |
| [`AGENTS.md`](AGENTS.md) | the entry point for an AI agent: what to read, in what order, and which gates it must not skip |

### The four templates

| Template | What you fill in |
|---|---|
| [`STYLE.template.md`](howwhy-motion/templates/STYLE.template.md) | the style bible for one look: palette with shares, type, texture, motion signature, what is banned |
| [`critique.template.md`](howwhy-motion/templates/critique.template.md) | the scorecard and defect log for one version: passes, severities, second-opinion table |
| [`CLAIMS.md`](howwhy-motion/templates/CLAIMS.md) | the claims ledger: every number on screen with its status, source and arithmetic |
| [`pronunciation.json`](howwhy-motion/templates/pronunciation.json) | the spoken form of every line: what is said versus what is displayed, numbers, acronyms, units |

## Quick start

```bash
python3 -m pip install -r requirements.txt          # numpy, pillow, playwright
python3 scripts/audio_import.py scene.json --voice 1=clip.wav   # attach your read; the timing is measured from it
python3 scripts/make.py examples/ar.json --check    # validate: no browser needed
python3 scripts/make.py examples/ar.json --stills -o out/ar   # key frames + contact sheet
python3 scripts/make.py examples/ar.json -o out/ar            # render the MP4
python3 scripts/qa.py out/ar/video.mp4                        # measured checks on the result
```

A film is one JSON scene file. A beat looks like this, and the full schema is in
[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md):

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

## The three checkers that make the rules enforceable

| Command | Fails when |
|---|---|
| `python3 scripts/claims_check.py scene.json` | a number on screen or in the voice has no row in `CLAIMS.md` |
| `python3 scripts/camera_audit.py scene.json --strict` | two moves in one beat, a zoom past 1.6×, a pan past 600 px/s, a move during a pure read, a move with no purpose |
| `python3 scripts/qa.py out/video.mp4` | frame count or duration is off, loudness outside −14 LUFS, true peak above −1 dBTP, clipping, silent gaps, frozen stretches |

They run in CI on every push ([`.github/workflows/check.yml`](.github/workflows/check.yml)), on Python 3.10
and 3.12, with no browser and no network.

## Reading order

1. [`howwhy-motion/SKILL.md`](howwhy-motion/SKILL.md) — the rules and the pipeline.
2. [`howwhy-motion/references/02-beat-plan.md`](howwhy-motion/references/02-beat-plan.md) — the per-second
   plan and the scene format; you write this before any code.
3. [`howwhy-motion/references/05-critique-loop.md`](howwhy-motion/references/05-critique-loop.md) — the
   passes and the scorecard you are judged by.
4. Everything else as the work needs it; §0 of `SKILL.md` says which file to open when.

## Requirements

ffmpeg, Python 3.9+, numpy, pillow, and a Chromium (Playwright's, or a system Chrome). The build makes no voice of its own: you import a ready read and it measures the timing from it
([docs/AUDIO.md](docs/AUDIO.md)). Arabic fonts ship in `assets/fonts`. Exact versions, install commands and the no-browser path: [docs/SETUP.md](docs/SETUP.md).

## Status: what is proven and what is not

The engine renders, the checkers fire, and the examples run. The **quality claim is still a hypothesis**:
no film has been taken end to end with this version and judged by a viewer. [docs/VALIDATION.md](docs/VALIDATION.md)
states exactly what has been verified, what has not, the flaws left visible in the demo scenes, and the
test that would settle it.

## Credits

- [`motalim-ai/motion-starter-kit`](https://github.com/motalim-ai/motion-starter-kit) (MIT): `scripts/analyze.py`
  is adapted from it, with the original copyright header retained, and the reference-video analysis method,
  the SFX cue mapping and the Arabic typography rules were adapted from the same skill.
- Pacing and sound numbers are adapted from published craft writing, and the Arabic reel pacing figures come
  from the public `sudadom/arabic-motion-graphics-skill` reference set — see `NOTICE.md` for exactly which
  numbers, and the provenance note on them.
- Fonts: Noto Kufi Arabic and Noto Sans Arabic, SIL Open Font License. Sound: every SFX and every music bed
  is synthesised by `scripts/sfx.py` and `scripts/music.py` at build time; no third-party audio is shipped.

Full attribution, including the review scorecard source: [`NOTICE.md`](NOTICE.md).
