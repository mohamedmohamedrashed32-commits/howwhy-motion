# 17 · The camera audit

`13-shot-design-and-retention.md` §4 gives the grammar: every move states a relationship, one move per
beat. Grammar is a rule, and a rule you cannot check is a wish. This file turns it into numbers you can
run, and says what to do with each finding.

## 1 · Run it

```bash
python3 scripts/camera_audit.py video.json            # table per beat + findings
python3 scripts/camera_audit.py video.json --strict    # exit 1 on any finding
```

The script reads the scene, not the pixels: it knows every station's duration, its camera block
(`x`, `y`, `zoom`, `kf`), and what kind of items the beat holds. That covers the four failures that
actually happen. Judging whether the move is *good* is still a person's job (§4).

## 2 · The thresholds, and where they come from

These are craft defaults, not measurements from the owner's films. They are set from the grammar in
`13-shot-design-and-retention.md` and from what reads comfortably at phone size; treat them as a starting
calibration and tighten them against his own films once there are films to measure.

| Check | Threshold | Why |
|---|---|---|
| moves per beat | 1 | two moves in one beat means neither reads (§4) |
| zoom ratio inside one beat | 1.0 to 1.6× (or 1.0 to 0.62× out) | past 1.6× the frame change reads as a cut, not a push |
| pan speed | ≤ 600 px/s on a 1080-wide frame | faster and the eye cannot track the subject it is supposed to follow |
| camera during a pure read | none | if the beat is a number or a line of text being read, the camera holds |
| keyframed move with no stated purpose | flagged as advisory | a move with no `purpose` string is a move nobody can defend in critique |

## 3 · The findings, and the fix for each

| Finding | What it looks like on screen | Fix |
|---|---|---|
| `two-moves` | the frame pushes in while also sliding | keep the one that states the relationship; cut the other |
| `zoom-too-far` | a push that feels like a jump | split into two beats, or reduce the ratio to 1.4× |
| `pan-too-fast` | the subject smears, the eye gives up | slow it, or cut to the new framing instead of panning |
| `move-during-read` | the number moves while it is being read | hold the camera; let the drawing carry the change |
| `no-purpose` | a move that feels arbitrary | write the purpose or delete the move |

## 4 · What the script cannot judge

- **Whether the move means anything.** A push that says "this matters" and a push that says nothing have
  identical numbers. Read the beat plan line for the move; if it has no sentence, the move fails.
- **Whether the subject stays in frame.** The script checks speeds and ratios, not composition. That is
  the safe-zone and clipping pass on the stills (`07-render-verify.md`).
- **Whether the eye has somewhere to go.** The eye path (§5 of `13-shot-design-and-retention.md`) is a
  person watching the animatic, not a number.
- **Whether the move survives the mute.** Watch the animatic muted; a move that only makes sense with the
  narration is decoration.

## 5 · Record

`critique/camera-vN.md`: the table the script prints, then one line per finding — kept or fixed, and the
reason. A finding that is kept is written as a controlled exception with the reason, in the same shape as
`14-verification-and-claims.md` §3.
