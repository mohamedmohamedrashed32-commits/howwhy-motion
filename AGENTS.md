# AGENTS.md — how an AI agent should use this repository

This repository is a skill, not a library. It teaches an agent how to make one kind of film: a short,
narration-led, 9:16 explainer in Egyptian Arabic or English, drawn frame by frame in SVG and rendered in a
browser. If you are an agent and you were pointed here, read this file first and then do exactly what it says.

## Where the skill is

- `howwhy-motion/SKILL.md` — the operating manual. 39 numbered rules, the pipeline, and the engine commands.
- `howwhy-motion/references/` — 17 files the rules point into. Read the one a rule names, not all of them.
- `howwhy-motion/scripts/` — the engine and the checkers you will run.
- `howwhy-motion/templates/` — the four documents every project starts from.

## The shortest correct path

1. Read `howwhy-motion/SKILL.md` §0 (reading order), §2 (the rules) and §3 (the pipeline gates).
2. Read `howwhy-motion/references/02-beat-plan.md` before writing any code, and `01-directing-craft.md`
   before planning shots.
3. Write `brief.md` and `beatplan.md` first. The scene file comes after both exist.
4. Build, then check with the three scripts before you show anyone:
   `make.py --check`, `claims_check.py`, `camera_audit.py`.
5. Run the critique loop (`references/05-critique-loop.md`) and the comprehension gate
   (`references/16-comprehension-and-metaphor.md`) before delivery. Delivery needs the owner's approval.

## The rules that decide arguments

`references/14-verification-and-claims.md` §1 gives precedence when two rules collide: the owner's verbatim
script, then his stated taste, then factual correctness, then pacing and clarity, then style. A rule in the
files never outranks his own message.

Rule numbers are stable. New rules are appended (R40, R41 …) and nothing is renumbered, so a reference to
"R34" keeps meaning the same thing forever. If you need a rule changed, say so with the evidence instead of
editing a number in place.

## What is not proven

The skill has not yet been validated on a finished film. Read `docs/VALIDATION.md` before you claim
otherwise to anyone. The examples are structural demos, and the stills in the README come from them.

## Licence

Code is MIT (`LICENSE`), the written material is CC BY 4.0 (`LICENSE-CONTENT`). Use it, adapt it, republish
it commercially; keep the credit in `NOTICE.md`. Details: `NOTICE.md` § "Which licence covers what".
