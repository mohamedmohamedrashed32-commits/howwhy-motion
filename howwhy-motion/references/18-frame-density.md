# 18 · Frame density: the gate on the picture itself

Read this before the first render, and again before delivery. It exists because the pipeline had checkers
for the camera, the numbers and the comprehension, and none for the thing the owner actually looks at:
**is the frame full of drawing, or is it one small object in white space.**

A film can pass every other gate and still be rejected with "the video is not good at all". That happened,
and the cause was measurable: the beats were one object and two lines on an empty board. This reference is
the measurement that would have caught it.

## R40. The frame is full, drawn, and supported

*What:* every beat draws a frame, not a placeholder. Four requirements, three of them countable:

1. **Custom drawing.** The beat carries at least **8 drawn path segments** of its own. A ready-made icon is
   never the drawing: at most **2** icons per beat, and never a beat whose only drawing is an icon.
2. **Support.** At least **3** separate elements: the subject, plus something that gives it context
   (a second object, a dimension, a leader line, a measurement, a supporting shape).
3. **Ink.** On the rendered still, at least **3.0%** of the safe zone is ink: anything that differs from
   the background by more than a sum-of-channels distance of 36.
4. **No dead space.** The safe zone is cut into a 5 × 9 tile grid; at most **40%** of the tiles may be
   empty (under 1.5% ink in the tile). And detail: at least **0.8%** of pixels sit on an edge, which is
   what separates a composed frame from three flat shapes.

*Why:* the owner's verdict on a film that passed every other gate was "مش حلو خالص" (not good at all), and
the frames were 42–67% empty tiles with 0–7 drawn segments. Density is not decoration: a full frame is what
makes a beat read as motion graphics rather than a slide. It is also the difference between "whiteboard with
better motion" and a slide deck.

*Check:* `python3 scripts/frame_density.py scene.json --stills out/stills --strict`. It prints the numbers per
beat and per still, and exits 1 on any finding. Without `--stills` it runs the structural half only (no
browser needed), which is what CI can do.

## Calibration: the thresholds are measured, not chosen

Run on the four direction studies for one beat (all passed) and on the rejected film (failed):

| Set | paths/beat | items/beat | ink | dead tiles | edges | verdict |
|---|---|---|---|---|---|---|
| blueprint study | 87 | 12 | 9.7–10.6% | 0–4% | 5.3–6.2% | pass |
| isometric study | 44 | 11 | 26.0–26.4% | 0–7% | 4.0–4.4% | pass |
| x-ray study | 60 | 15 | 17.4% | 16% | 5.6% | pass |
| analyser study | 60 | 13 | 17.6–17.7% | 18% | 4.2–4.7% | pass |
| rejected film, beat 2 | 5 | — | 15.2% | 44% | 1.9% | fail |
| rejected film, beat 6 | 0 | — | — | 53% | — | fail |
| rejected film, beat 7 | 5 | — | — | 67% | — | fail |

The ink figure alone does not separate them: the rejected beats were as "inky" as the studies, because one
big object is a lot of pixels. **Dead tiles and edge detail are the discriminating measures**, which is why
they carry the gate.

## How to fix a failing beat

- **Too few paths:** the subject is probably an icon or a plain rectangle. Draw the object: its outline, its
  parts, its edges, its screen, its contacts. Ten segments is a drawn card; two segments is a box.
- **Too few elements:** add what the beat is actually about. A distance gets a dimension line. A field gets
  arcs. A device gets a second surface. A claim gets a leader line to its label.
- **Too many dead tiles:** the composition is centred and small. Either enlarge the subject to fill the safe
  zone, or move the emptiness to one side and put the supporting material there.
- **Too little edge detail:** the shapes are flat fills. Add inner lines, hatching, ticks, or a second layer.

## What this gate does not decide

It cannot tell a good drawing from a busy one. A frame can pass every number here and still be ugly, and the
critique loop (`05-critique-loop.md`) is what catches that. This gate only removes the failure the owner kept
seeing: a frame with almost nothing in it.
