# howwhy-motion

A production playbook for short, narration-led 9:16 explainer videos: custom vector drawing frame by frame, Arabic typography rules, designed sound, and a critique loop that rejects anything that is not clean. Written so an AI agent can pick it up and follow it without being told twice.

## What is inside

- `howwhy-motion/SKILL.md`: 39 numbered rules, each with what / why / how to check, the pipeline, and the engine commands.
- `howwhy-motion/references/`: 17 files, from directing craft and beat planning to Arabic on screen, pronunciation, shot design, reference analysis, tooling and verification.
- `howwhy-motion/scripts/`: `make.py` (build and render), `engine.js` (the SVG engine), `qa.py` (measured checks), `music.py`, `sfx.py`, `analyze.py` (study a reference video), `claims_check.py` (every number against the claims ledger), `camera_audit.py` (camera grammar per beat).
- `howwhy-motion/templates/`: style bible, critique scorecard, claims ledger, pronunciation dictionary.
- `howwhy-motion/examples/`: three working scene files.

## Open for any AI agent

This skill is open. Any AI agent, and any person, may read it, use it, adapt it, build on it and republish it, including commercially. The one condition is credit: say where it came from and keep the attribution in NOTICE.md. That is what MIT (for the code) and CC BY 4.0 (for the writing) mean in plain words.

## Requirements

ffmpeg, python3 with numpy, and playwright (or an installed Chrome) for the render page. `analyze.py` also needs pillow.

## Reading order

`SKILL.md`, then `references/02-beat-plan.md`, then `references/05-critique-loop.md`. The rest is read as the work needs it.

## Credits

Reference-video analysis, the SFX mapping, the Arabic typography rules and the one-round-of-questions pattern are adapted from [motalim-ai/motion-starter-kit](https://github.com/motalim-ai/motion-starter-kit) (MIT). Pacing and sound numbers are adapted from published craft writing and from measured Arabic reels. Full attribution in `NOTICE.md`.
