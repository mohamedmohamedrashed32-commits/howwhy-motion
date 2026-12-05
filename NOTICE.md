# Attribution, provenance and licences

Read this if you are reusing the repository, or if you are wondering where a number came from.

## 1 · Which licence covers what

- **Code** — `howwhy-motion/scripts/` (including `engine.js`), and any code inside the examples: **MIT**,
  full text in [`LICENSE`](LICENSE).
- **Writing** — both `SKILL.md` files (`howwhy-motion/` and `howwhy-script-prompt/`), everything under
  `howwhy-motion/references/` and `howwhy-script-prompt/references/`, the templates, the READMEs and this
  notice: **Creative Commons Attribution 4.0 International (CC BY 4.0)**, summary in
  [`LICENSE-CONTENT`](LICENSE-CONTENT).
- Both allow commercial use, modification and redistribution. The one condition either way is credit: keep
  this file and say where the work came from.

## 2 · Code taken from other projects

**`motalim-ai/motion-starter-kit`** — https://github.com/motalim-ai/motion-starter-kit — MIT,
Copyright (c) 2026 Motalim.

- `howwhy-motion/scripts/analyze.py` is adapted from that repository's
  `.agents/skills/motion-from-reference/scripts/analyze.py`. Behaviour is unchanged, and the original
  copyright and permission notice is retained in the file header, which is what MIT requires.
- The reference-video analysis **method** (contact sheets, motion strips, palette extraction, pace and sound
  density as the things worth measuring), the **SFX cue mapping** and the **Arabic typography rules** were
  adapted from the same skill. Those are ideas and procedures, restated here in our own words and tied to
  rules with checks.

Nothing else in this repository is copied from it: the engine, the scripts other than `analyze.py`, the
rules and the references were written for this skill.

## 3 · Numbers and methods from other projects

These are figures, not code. Each is attributed to where it came from, and each carries the caveat the
skill files themselves state.

| What | Where it came from | Status |
|---|---|---|
| Arabic reel pacing: share of runtime in motion, static hold lengths, transition lengths, end-card holds | `sudadom/arabic-motion-graphics-skill` — https://github.com/sudadom/arabic-motion-graphics-skill — MIT, Copyright (c) 2026 Sudad Hassan (Dev Flow) | **third-party measurement, reused under MIT.** Not re-measured here. What was measured, how, and where it lives: §3.1 below |
| Pacing and sound-design numbers | the `showtime` documentation (faviovazquez.github.io/showtime/docs) | craft writing, restated as defaults |
| Review scorecard shape | 20cuts.com | adapted structure, our own severities |
| Retention and length figures: median 54.96 s, 41.73 % watched, 18.46 % completion, rho −0.473 / −0.390 | "Duration, Retention, and Engagement in Short Science Videos: A Reanalysis of 48 TikTok Posts", Sapiens Global, 2025 — https://sapiensglobal.org/sgij/en/article/view/3 | one observational study; `references/15-length-policy.md` states its four limits and calls it weak corroboration, not the foundation |

### 3.1 · The Arabic reel pacing numbers, exactly

Source file: `skills/arabic-motion-graphics/references/pacing.md` in
https://github.com/sudadom/arabic-motion-graphics-skill, MIT, Copyright (c) 2026 Sudad Hassan (Dev Flow).
That file is the whole record of these numbers; nothing was re-measured for this repository.

**How they were measured, in the source's own terms:** frame differencing at 10 fps, where a frame counts
as "moving" when its mean pixel change passes a small threshold.

**The sample:** "a set of high-performing Arabic reels". The source does not publish how many reels, which
reels, or the threshold value. So these figures cannot be re-derived from either repository, and this notice
does not pretend otherwise: they are that project's measurements, quoted with attribution. Anyone checking
them should read the source file and judge the method there.

**What the numbers are:**

- Per style (flat explainer, kinetic collage, occasion): share of runtime in motion, typical static hold,
  transition length, end-card hold.
- Element timings: word-by-word Arabic text at 120–200 ms per word with 60–120 ms stagger, pill entrance
  300–450 ms, a new step every 0.6–1.2 s, badge pop 350–500 ms, iris mask 500–700 ms, character swap
  500–700 ms, end-card stagger 250–400 ms between items, URL typing 40–60 ms per character, and the rest of
  that table.
- Rhythm rules: something new at least every ~1.5 s in explainers and ~0.8 s in kinetic reels; a hold longer
  than 2.5 s needs secondary motion; transitions cut to the beat or stay in the 0.3–0.7 s band.

**Where this repository uses them:** `references/01-directing-craft.md`, `03-motion-craft.md`,
`13-shot-design-and-retention.md`, and rule R9 in `SKILL.md`. They are starting values with a check attached,
not laws: a cut that beats them and tests better wins.

If you are the owner of any of these and want a figure removed or restated, open an issue: the intent is to
attribute precisely, not to absorb someone else's work silently.

## 4 · Fonts

`assets/fonts/` contains Noto Kufi Arabic and Noto Sans Arabic, licensed under the **SIL Open Font License
1.1**. The licence text ships with them in [`assets/fonts/OFL.txt`](howwhy-motion/assets/fonts/OFL.txt),
which is the OFL as published by the Noto project. Copyright 2022 The Noto Project Authors.

## 5 · Icons

`assets/icons.json` holds Lucide icons — https://lucide.dev — under the **ISC licence**, with portions
Copyright (c) Cole Bemis (Feather, MIT). The licence text ships in
[`assets/ICONS-LICENSE.txt`](howwhy-motion/assets/ICONS-LICENSE.txt).

## 6 · Audio

No third-party audio is shipped. Every sound effect in `assets/sfx/` and every music bed is **synthesised**
at build time by `scripts/sfx.py` and `scripts/music.py`, which is why the repository has no audio licensing
question at all. If you drop your own WAV into `assets/sfx/` to override a sound, that file is yours to
license, and it becomes your responsibility.

## 7 · What is not borrowed

The rules are the channel owner's own instructions, written out and explained. The engine, the pipeline, the
checkers, the comprehension gate, the metaphor rubric, the camera audit and the length policy are original to
this repository.
