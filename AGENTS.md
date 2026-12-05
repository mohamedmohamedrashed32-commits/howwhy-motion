# AGENTS.md — how an AI agent should use this repository

This repository is two skills that make one film. You were probably pointed here with a topic and a job:
make a video about it. Here is the whole route, so you do not have to guess.

```
  topic ──► howwhy-script-prompt ──► script + runtime + beats + handoff block ──► howwhy-motion ──► film
            (write and plan)                                                    (draw, sound, render, check)
```

## The two skills

| Skill | What it does | Start at |
|---|---|---|
| `howwhy-script-prompt/` | Turns a topic, a rough idea or research notes into a narration script, an honest runtime, voice and sound direction, a beat-by-beat visual plan, and a handoff block shaped like the scene file. | `howwhy-script-prompt/SKILL.md` |
| `howwhy-motion/` | Builds the film: a frame-by-frame SVG engine rendered in a browser, synthesised sound, a measured QA pass, and a critique loop. 40 numbered rules. | `howwhy-motion/SKILL.md` |

Neither skill needs the other to be useful — a script can be written for a human editor, and a scene can be
built from an approved script — but the route above is the one this repository is built around.

**The contract between them** is `howwhy-script-prompt/references/handoff-to-motion.md`. It maps a beat plan
onto the scene fields one by one, gives a worked conversion, lists the sound cues the engine actually has,
and names the three commands that prove the conversion. If you are moving from a script to a film, that file
is not optional: skipping it is how a good plan becomes a slideshow.

## You have a topic and nothing else

1. Read `howwhy-script-prompt/SKILL.md` §2 first: it lists what the motion environment can and cannot draw
   (SVG paths, no 3D, no live action, no particle simulation). A topic that needs a camera orbit around a
   real object is a different pipeline.
2. Run the script skill: research, story arc, voice-first Egyptian Arabic, runtime from the word count
   (30–45 s band, 35 s default), narration and sound direction, visual cues per beat.
3. Deliver its handoff block, then convert it to `scene.json` with `handoff-to-motion.md` §2–§4.
4. Build and check with the motion skill: `make.py --check`, `claims_check.py`, `camera_audit.py --strict`,
   then render, then `qa.py`, then the critique loop and the comprehension gate.

## Where everything is

- `howwhy-script-prompt/SKILL.md` — the writing half, plus its `references/`.
- `howwhy-motion/SKILL.md` — the operating manual: 40 numbered rules, the pipeline, the engine commands.
- `howwhy-motion/references/` — 17 files the rules point into. Read the one a rule names, not all of them.
- `howwhy-motion/scripts/` — the engine, the checkers, and `audio_import.py`: the build makes no voice of its own, you import a ready read and it measures the timing from it (`docs/AUDIO.md`).
- `howwhy-motion/templates/` — the four documents every project starts from.
- `howwhy-motion/examples/` — three scene files the CI runs on; render one to see the engine working.
- `docs/` — architecture, setup, audio import, and what is and is not proven.

## The rules that decide arguments

`howwhy-motion/references/14-verification-and-claims.md` §1 gives precedence when two rules collide: the
owner's verbatim script, then his stated taste, then factual correctness, then pacing and clarity, then
style. A rule in the files never outranks his own message, and nothing is published without his approval.

Rule numbers are stable. New rules are appended (R40, R41 …) and nothing is renumbered, so a reference to
"R34" keeps meaning the same thing forever. If you think a rule is wrong, say so with the evidence instead of
editing a number in place.

## What is not proven

The playbook has not yet been validated on a finished film. Read `docs/VALIDATION.md` before you claim
otherwise to anyone. The examples are structural demos, and the stills in the README come from them.

## Licence

Code is MIT (`LICENSE`), the written material is CC BY 4.0 (`LICENSE-CONTENT`). Use it, adapt it, republish
it commercially; keep the credit in `NOTICE.md`. Details: `NOTICE.md` § "Which licence covers what".
