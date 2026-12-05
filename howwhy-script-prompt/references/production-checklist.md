# Checklist: script, narration, handoff

Run this before the package leaves. It checks the writing and the plan. The film's measured checks belong
to the motion skill and are not repeated here — see the last section.

## Narration is the spine

The script must be clear and enjoyable with your eyes closed. Motion and sound support it, never compete
with it. Natural Egyptian Arabic, energetic, understandable.

## Story quality

- The hook is specific and honest, and it asks a question the film answers.
- The explanation is a causal chain in order, not a list of facts.
- Every line creates curiosity, explains, connects, or pays off. Cut any line that does none.
- The ending answers or reframes the opening, in the same words the film used.
- No invented statistic, quote or experiment. Every simplified claim is marked as simplified.

## Visual beats

- Every beat has a custom drawing idea, not a stock icon.
- One focal point per beat; the previous one recedes when the next arrives.
- The action is drawable inside the motion environment (SVG paths, no 3D, no live action).
- Each beat states what changes: a draw, a transform, a comparison, an opening, an arrival.
- Arabic labels are whole words, one element per word or line, no letter-spacing.
- Text and focal elements sit inside x 80–900, y 250–1540 on 1080×1920.
- Whiteboard and navy are the starting look, not a requirement.

## Sound

- Music supports the arc and stays under the voice.
- Cues attach to meaningful events only: a reveal, an arrival, a transformation, a consequence.
- No pen, writing, typing or scribble sounds; no comic pops or boings; no cue per drawing stroke.
- Quiet moments are planned where comprehension needs them.
- Every cue name exists in the engine's cue set (see `handoff-to-motion.md` §5).

## Duration and shape

- Word count divided by the pace band gives the target, and the range is stated.
- The target sits inside 30–45 s unless the brief records an approval for longer.
- Beats run 1.5–4 s, and no two consecutive beats repeat the same length.
- The last beat holds at least 1.2 s after the final word.

## Handoff

- The handoff block has one entry per beat, with `say`, `focal`, `action`, `camera`, `sound` and `claims`.
- Every number appears in the claims table with status, source and arithmetic.
- A scene built from the block passes `make.py --check`, `claims_check.py` and `camera_audit.py --strict`.
- Durations are marked as estimates until the voice clips are measured.

## Checks that are the motion skill's, not a second standard

Do not write parallel criteria for these. The motion skill owns them, its rules are numbered, and its
scripts measure them:

| Check | Owner | Where |
|---|---|---|
| Arabic typography and RTL shaping | motion R12, R13 | `howwhy-motion/references/08-arabic-on-screen.md` |
| Safe area and platform furniture | motion R13 | same file, the safe-zone section |
| Sync of drawing to the voice | motion R3 | `references/07-render-verify.md` |
| Every number has a ledger row | motion R30, R34 | `scripts/claims_check.py` |
| Camera grammar | motion R10, R37 | `scripts/camera_audit.py` |
| Length policy | motion R36 | `references/15-length-policy.md` |
| Sound design and loudness | motion R14–R17 | `scripts/qa.py`, `references/04-sound-design.md` |
| Comprehension and metaphor | motion R38, R39 | `references/16-comprehension-and-metaphor.md` |
| The critique loop | motion R20–R22 | `references/05-critique-loop.md` |

If a check here and a check there disagree, the motion skill wins: it is the one that measures the pixels
and the audio.
