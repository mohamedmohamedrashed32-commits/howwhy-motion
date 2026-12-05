# How & Why — Living Motion Director (v5.0)

A skill for making fast, narration-led 9:16 explainer videos for "إزاي وليه؟ | How & Why": custom
vector drawing frame by frame on a whiteboard (navy + orange identity), real imagery when the subject
is real, designed sound, and a critique loop that rejects anything not clean.

Written so that **any AI agent** — not only the one that wrote it — can pick it up, follow the rules,
and produce a film that looks and sounds like the channel.

## Start here

1. `SKILL.md` — the operating manual: 39 numbered rules, the pipeline table, the engine commands, and a
   section written directly to an agent ("If you are an AI agent reading this").
2. `references/02-beat-plan.md` — the two tables you must write before any code: the per-second plan, and what the viewer learns.
3. `references/05-critique-loop.md` — the passes, the scorecard, and how to use a second model as critic.

## References

| File | Covers |
|---|---|
| `01-directing-craft.md` | how directors plan shots; measured Arabic short-form numbers (motion share, holds, transitions, end cards); three narrative structures; the loop hook; a transition vocabulary with timings |
| `02-beat-plan.md` | the mandatory second-by-second plan, the scene JSON format, the checks a plan must pass |
| `03-motion-craft.md` | easing, durations, holds, camera, type, anti-patterns, and measured element timings |
| `04-sound-design.md` | bed, SFX, ducking, mastering; the cue-to-event map; levels as numbers |
| `05-critique-loop.md` | the critique passes, the defect log, the release gate, and §6 on a second model as critic |
| `06-assets-and-images.md` | draw versus photograph, image classes, hybrid beats, and provenance |
| `07-render-verify.md` | render, inspect, the common failures, and the six checks nobody skips |
| `08-arabic-on-screen.md` | Arabic typography: joins, kashida, digits, safe zones, fonts, per-style notes |
| `09-reference-analysis.md` | turning a reference video into numbers and a style bible |
| `10-tooling-landscape.md` | every renderer and library worth considering, and when it earns its place |
| `11-style-vocabulary.md` | ten visual styles, what each is, and which topic each fits |
| `12-pronunciation.md` | spoken versus display text, acronyms, numbers and units, Arabic vowel marks, and how to verify a read before you animate |
| `13-shot-design-and-retention.md` | shot sizes, eye path, camera grammar, density budget, keeping the middle alive, and the rulings where rules collide |
| `14-verification-and-claims.md` | rule precedence, controlled exceptions, how each rule is verified, claim status, the three reviews and the comprehension gate |
| `15-length-policy.md` | the evidence behind 30 to 45 seconds, the 35 second default, and how to choose a length for a real script |
| `16-comprehension-and-metaphor.md` | the comprehension gate as five fixed questions with a pass threshold, and the metaphor mapping rubric with its repair moves |
| `17-camera-audit.md` | the camera checks a script can run, the thresholds, and the fix for each finding |

## Scripts

| Script | What it does |
|---|---|
| `scripts/make.py` | build a scene JSON into HTML, render it frame by frame, mux the audio |
| `scripts/engine.js` | the SVG engine: a frame is a pure function of time |
| `scripts/qa.py` | measured checks: loudness, peaks, clipping, gaps, frozen stretches, frame count |
| `scripts/music.py` | procedural beds (pulse / ambient / cinematic), tempo locked to the frame rate |
| `scripts/sfx.py` | the studio SFX palette, synthesised, no licence |
| `scripts/analyze.py` | study a reference video: contact sheets, motion strips, palette, pace, sound density |
| `scripts/claims_check.py` | cross-check every number in a scene against `CLAIMS.md`; exit 1 on an unlisted number |
| `scripts/camera_audit.py` | audit the camera per beat: moves per beat, zoom ratio, pan speed, moves during a read |

## Assets and examples

`assets/` holds the Arabic display and body fonts and the generated SFX. `examples/` holds three
working scene files (`en`, `ar`, `director-example`) that render as-is.

## Templates

`templates/STYLE.template.md` — the style bible you fill in after studying a reference.
`templates/critique.template.md` — the scorecard, defect log and second-opinion table for each version.

## Open for any AI agent

This skill is open. Any AI agent, and any person, may read it, use it, adapt it, build on it and republish it, including commercially. The one condition is credit: say where it came from and keep the attribution in NOTICE.md. That is what MIT (for the code) and CC BY 4.0 (for the writing) mean in plain words.

## Requirements

ffmpeg, python3 with numpy, and playwright (or `channel="chrome"`) for the render page. Nothing else.
`analyze.py` also needs pillow.

## Attribution

Reference-video analysis, the SFX mapping, the Arabic typography rules and the one-round-of-questions
pattern are adapted from **motalim-ai/motion-starter-kit** (MIT). Pacing and sound numbers are adapted
from the **showtime** docs and from **sudadom/arabic-motion-graphics-skill**. The review scorecard is
adapted from 20cuts.com. See `10-tooling-landscape.md` for the full list and licences.

## Rule of thumb

If a frame does not earn its tenth of a second, cut it. If the eye cannot read it in one pass, redraw
it. If the sound does not match the picture, silence it. Nothing ships below the gate in `SKILL.md`.
