# 09 · Studying a reference video

Read this when the owner points at a video and says "like this", or when you want a style's numbers instead of adjectives.

An agent cannot watch a video the way a person does. So turn the video into things you can look at and numbers you can quote, then write a style bible before you build a single frame.

## The pipeline

```bash
python3 scripts/analyze.py reference.mp4 --out analysis/ref
```

It writes, under `analysis/ref/`:

| Output | What it is for |
|---|---|
| `report.md` | duration, size, fps, hard cuts per minute, shot-length mean/median/min/max, motion share, still share, brightness, background and accent colour, sound density |
| `sheets/sheet_NN.jpg` | contact sheets: one frame per shot plus an even sample, each stamped with its time |
| `motion/strip_NN.jpg` | the six busiest moments, eight frames 0.1 s apart — how things move, not just how they look |
| `palette.png` / `palette.json` | dominant colours with their share of the picture, plus the background and the accent |
| `audio.wav` | the soundtrack, 16 kHz mono, for the sound pass |

Read `report.md` first, then **look at every sheet and strip**. The strips are the most valuable: count the frames from the start of a movement to its end and you have the duration in tenths of a second. That is where a style's timing actually lives.

## Then write `STYLE.md`

Numbers, not adjectives. "Smooth motion" is useless; "the word rises 40 px in 0.45 s on an ease-out" is a specification. The template (section by section): feel, palette with shares and the accent rule, type roles and sizes, composition and margins, recurring elements, motion vocabulary with durations and curves, rhythm (shot length, cuts per minute, still share, words on screen at once), texture and finishing, sound (voice? music? effect density), five do's, five don'ts, and what will not be copied.

## What to copy and what never to copy

Copy the **style**: palette, rhythm, motion vocabulary, line weight, texture, sound density.
Never copy the **content**: the script, the logo, the footage, the music, the brand marks. A style is a method; content is somebody's property.

## Using the numbers

- Shot lengths → your beat plan's row durations.
- Cuts per minute → your change cadence.
- Motion share → how much of the film may sit still.
- Accent share → how often the accent colour appears (usually far less than a beginner guesses).
- Onset density → your SFX budget (see `04-sound-design.md`).

## When there is no reference

Use the channel defaults: 2–4 s per change, 30–45 s total, board + navy + orange, a designed bed at −14 LUFS, and the pacing table in `01-directing-craft.md`.
