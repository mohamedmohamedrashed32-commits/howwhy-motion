# 07 · Render and verify

Read this while rendering and before every delivery.

## Environment

- Headless Chrome (installed) renders the SVG engine; `ffmpeg` muxes. No GUI editor is available: everything is code.
- `playwright` must be importable; the launcher uses `channel="chrome"`.
- Fonts are bundled in `assets/fonts` and inlined as base64 by the builder, so the render is deterministic.

## Commands

```bash
python3 scripts/make.py video.json --check            # structure, assets, fonts, timing
python3 scripts/make.py video.json --beats             # the beat map of the cut, second by second
python3 scripts/make.py video.json --stills -o out     # one still per station + contact sheet
python3 scripts/make.py video.json --html -o out       # preview.html to watch in a browser
python3 scripts/make.py video.json -o out              # full render
python3 scripts/qa.py out/video.mp4 --json             # measured QA
python3 scripts/qa.py out/video.mp4 --sheet out/sheet.png   # contact sheet every N seconds
```

## What to check on every render

1. `--check` clean, no warnings ignored.
2. Duration matches the beat plan ±0.3 s; the last frame is not black.
3. Stills: every station's key frame inspected at full size (not thumbnails).
4. Contact sheet: the film reads as a progression, not as the same layout eight times.
5. `qa.py`: loudness -14 ± 0.5 LUFS, true peak ≤ -1 dBTP, no clipped runs, no silent gap > 0.5 s inside the body, no frozen stretch > 4 s.
6. Watch it end to end at phone size. Then do the muted pass and the sound-only pass (`05-critique-loop.md`).
7. Arabic shaping: check a still with a full sentence — connected letters, correct direction, no broken ligature, numbers not mirrored.

## Common failures and their cause

| Symptom | Cause | Fix |
|---|---|---|
| Black or empty frames | a station with no items, or `at` beyond the station duration | check the beat map |
| Text invisible | color equals the background (navy on navy) | pass `color` explicitly |
| Arabic letters disconnected | a font without Arabic shaping | use the bundled Noto Kufi / Noto Sans Arabic |
| Element cut at the edge | x/y outside ±540 × ±960 at scale 1 | pull in and rescale |
| Voice and picture drift | station durations typed by hand instead of measured from clips | let `voice` set the duration |
| Render is 10× too slow | full-page screenshots at 4× device scale | keep 1080×1920 at 1× |
| Audio click at a cut | an SFX tail cut by the buffer | pad 0.05 s and fade the last 20 ms |
| Caption covers the subject | caption bar at y=1710 with the subject low | move the subject up, not the caption |

## Appendix · the six checks nobody skips

Run all six on every film. The first three are automatic, the last three are a person looking at it.

1. **Frame and duration** (`qa.py`): the frame count matches the duration at the frame rate, no frame is missing, no frozen stretch longer than the plan allows.
2. **Loudness and peaks** (`qa.py`): integrated loudness at −14 LUFS, true peak at or under −1 dBTP, no clipping, no silent gap in the voice.
3. **Sync**: for every beat, the element's onset is within 0.2 s of its word in the approved audio. If a beat is off by more than that, fix the timing rather than stretching the voice. A drift check across the whole film (compare the last cue against the last word) catches the slow kind that per-beat checks miss.
4. **Muted watch**: sound off, 30 % scale, phone in hand. If the mechanism is not followable, the drawing is not doing its job.
5. **Safe-zone watch**: nothing important inside the top and bottom UI bands or under the thumb, nothing clipped at the edges (`08-arabic-on-screen.md`).
6. **Claims watch**: every number, unit and constant on screen is in the project's `CLAIMS.md` with its source and the arithmetic written out. A number that is not in the ledger does not ship.
