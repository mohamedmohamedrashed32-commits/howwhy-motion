# 20 · One scene, more than one language track

A film can ship in Arabic and in English from the same script structure. The scene must not
hardcode the Arabic timing.

## The rule

**R47 · Timing comes from the track being rendered, never from the scene file.** A scene carries
structure (beats, items, captions per language) and gets its `duration` per station from the
audio track chosen at build time. Rendering English with Arabic durations desyncs every beat.

## How it works in this skill

1. Keep one folder of line clips per language: `lines/ar/1.wav … 10.wav`, `lines/en/1.wav … 10.wav`.
2. Build the scene structure once (`build.py` writes beats and items, with placeholder durations).
3. Import the chosen track: `python3 scripts/audio_import.py scene.json --dir lines/en
   --expect-total 35.38` (or `lines/ar --expect-total 31.54`). It writes each station's `duration`
   as clip length / speed + the pause, so the station boundary lands on the measured end of that
   language's line, and it **fails** when the summed stations do not match the full track's length
   within 0.2 s. That one number catches a missing clip, a wrong folder, a stale line set and a
   wrong pause, all of which otherwise produce a scene that renders happily at the wrong length.
4. Re-run the checkers after every switch: `make.py --check`, `frame_density.py --stills`,
   `camera_audit.py`. A different track changes the beat lengths, so a cut that was clean in one
   language can drift in the other.
5. Render, then verify the finished file's duration against the track's total.

## What to keep per language

- the spoken line and its on-screen caption (they are not translations of each other, they are
  two shortenings of the same idea);
- the on-screen numbers, which do not change between languages;
- the beat order, which does not change either.

## Pitfall: a pipe hides the exit code

`python3 scripts/audio_import.py … | tail -1` prints the error and still returns 0 to the shell,
so a broken import looks like a success and the build continues on placeholder durations. Run the
import unpiped, or check `${PIPESTATUS[0]}`. Real case: a ten-line set was imported from a folder
holding seven clips; the error scrolled past and the Arabic scene rendered at 30.00 s instead of
31.54 s.

## Pitfall

Do not scale one language's durations by a ratio to get the other. Measure both. Two tracks of
the same script commonly differ by 10-15% in total length, and the difference is not spread
evenly across the lines.
