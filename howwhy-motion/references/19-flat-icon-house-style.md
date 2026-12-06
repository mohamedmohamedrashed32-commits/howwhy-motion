# 19 · The flat-icon house style (reverse-engineered from a 33 s reference film)

Source: a 1080x1920, 30 fps, 33.3 s Arabic short supplied by the client as the target look
("اتعلم" - learn this). Every number below was measured from that file, not remembered.
Measurement method: 6 fps decode at 180x320 for timing and density, full-resolution frames for
geometry, 20 ms RMS envelope for the sound bed.

This is the second house style the skill supports. It is **not** the whiteboard style (R20-R28)
and not the isometric style. Pick one style per film and keep it for the whole film.

## The measured palette

| Role | Hex | Share of frame |
|---|---|---|
| Paper (background) | `#F8FAFB` | 92.7% |
| Pale fill (icon bodies) | `#ECF5FC` | 2.6% |
| Blue (signal, arrows, waves) | `#09A3E8` | 0.23% |
| Orange (accent, caption, chip bar) | `#FC6819` | 0.21% |
| Ink (strokes, title) | `#111820`-ish near-black | 0.4-1.2% |
| Grey (secondary marks) | `#A5ABB6` | 0.08% |

Six colours, and the two accents never exceed 0.25% of the frame each. A film that puts orange
on a large area is already off-style.

## Geometry, at 1080x1920

- **Title chip**: white rounded rect, top edge y = 275-330, height 110-115, left edge x = 54-108,
  right edge x = 786-900 (it varies by title length, it is not a fixed width), corner radius ~26,
  soft shadow. A **solid orange bar, 11-13 px wide, full chip height**, sits on the chip's left
  edge. Title text: near-black, bold, cap height 58-64 px, centred in the chip.
- **Icon stack**: 1 to 4 line icons stacked vertically, each 300-620 px tall, centred on x = 540,
  occupying y = 500-1400. Stroke weight 8-10 px, round caps and joins, no gradients, no shadows
  on the icons themselves. Flat fills inside the strokes.
- **Caption**: one line, orange, bold, ~40 px, centred, sitting 60-90 px under the last icon.
  One caption per beat. It is the spoken line shortened, not a second sentence.
- **Background**: a very faint dot grid (dot every ~48 px, ~3% contrast). It is texture, not
  content: it must never be the thing that makes a frame look full.

## Density, measured

- Ink covers **2.4-5.8%** of the frame on a normal beat, **10.4%** on the one dense beat
  (19-20 s). This is 3-10x sparser than the isometric direction, and it still reads as full
  because the elements are large, not because there are many of them.
- Elements of 500 px or more per frame: **15-24**. The frame is a small stack of big pieces,
  not one icon (the brief said "one icon"; the measurement says 3-5 pieces per beat).
- Component count jumps from 1 to 9 within the first second: the frame builds in one move.

## Motion, measured

- Voice is continuous with a soft music bed under it. The RMS envelope never drops to zero
  between beats; it dips to ~0.02-0.05 for 0.3-0.5 s at each beat boundary and comes back.
- Speech/SFX onsets sit at 0.96, 7.48, 14.10, 20.96, 22.84, 24.58, 26.12 s. There is **no
  per-element tick, whoosh or pen sound**: the sound design is voice + bed, nothing else.
- The chip holds still for the whole beat. The caption holds still. Only the icon stack moves.
- Element entry is one move per element, in the direction the idea flows (down for "what
  happens", up for "power arrives"). Measured at 30 fps, the centroid of the frame moves for
  **0.63-0.87 s per entry** (windows at 0.27-0.93, 2.83-3.53, 5.57-6.20, 8.80-9.67,
  10.93-11.57, 13.53-14.17, 16.03-16.70 s), with short 0.03-0.13 s micro-moves between them.
  Then it holds: the last ~3 s of the film have an identical ink mass frame to frame, so the
  close is a still frame, not a loop or a drift.

## Rules this adds (R41-R46)

**R41 · Six colours, two accents.** Paper, pale fill, blue, orange, ink, grey. Neither accent
covers more than 0.3% of the frame. Any other hue fails the style.

**R42 · The chip is the only frame furniture.** A rounded white chip with an orange bar on its
left edge, title inside, top of the safe area. No eyebrow pill above it, no rulers, no spec
strips, no register columns, no corner leaders. Furniture is not what fills a frame in this
style.

**R43 · Big pieces, not many pieces.** 1-4 line icons per beat, each 300-620 px tall, stroke
8-10 px, round joins, flat fills. Detail comes from the icon's own construction, never from
adding more icons.

**R44 · One caption, orange, under the drawing.** One line, ~40 px, bold, centred, 60-90 px
below the lowest icon. It repeats the idea in fewer words than the voice.

**R45 · Hold, then move once.** The chip and the caption do not animate. Each icon makes one
move of its own, in the direction of the idea, lasting 0.6-0.9 s, and then holds. Micro-moves of
0.03-0.13 s are allowed as follow-through; a second full move is not.

**R46 · No SFX on individual elements.** Voice and a bed, plus one soft pop on each scene
change when the film calls for it. The pop sits on the boundary, not on the line start, and is
short and quiet enough that it never lands on a word. An SFX on an element appearing inside a
beat fails. The bed ducks under the voice and lifts in the gaps.

## The beat handoff (R52)

A beat change is where this style breaks. The chip switches to the new idea the instant the
station starts, so if the new drawing also starts at that instant the viewer gets a frame of
empty paper between two ideas. Measured on a 42 s film at 5 fps, 14 of 210 frames had under
0.5% ink in the drawing band, one at every boundary, lasting 0.2-0.6 s.

The fix is a lead-in: each beat's drawing enters about **0.6 s before its station starts**, so
at the frame the chip changes the drawing is already on screen, and the paths keep drawing into
the first half second so the beat still moves. Check it with `scripts/band_check.py`; the band is
rows 480-1340 of the frame (chip above, caption below), and 0.5% ink is the floor.

## Drawing craft: circles and the band

- **A circle must be drawn with arc segments.** Four quadratic segments is an octagon, and at 1080
  wide an octagon reads as a polygon at a glance. Use `A r r 0 1 1` arcs (two of them make a full
  circle) or a cubic bezier circle. The same goes for any shape whose curve is the point of it.
- **The drawing band is the middle of the frame.** Centre the drawings on the frame's midline and
  keep the band at 600-650 px for a 1080x1920 film; a band of 520 px centred high leaves the lower
  45% as empty paper, which is the fault this style is meant to avoid.
- **The caption sits under the band with clear paper.** 60-70 px of clear space measured from the
  drawing's lowest pixel is the working figure; `frame_mass.py` fails under 40 px.

## What this style is not

- It is not dense in the R40 sense. R40's 30% dead-tile ceiling still applies as a floor, but the
  target here is a full *upper* frame with a deliberately quiet lower third. Measure the icon
  band (y 250-1400) separately from the caption band when checking this style.
- It is not a stack of ready-made icons. The icons are drawn: the strokes are the drawing.

## The transition curve (measured at 30 fps)

Tracking the largest element's bounding box frame by frame through two beat changes gives the
same shape both times. Inside the 0.63-0.87 s motion window there are two phases:

| Phase | Frames | Per-frame displacement (quarter-scale px) | Curve |
|---|---|---|---|
| old element leaves upward | 8.87 → 9.10 s | 3, 6, 9, 15, 21, 27, then gone | **accelerating**: ease-in |
| new element enters from below | 3.17 → 3.45 s | 31, 24, 18, 13, 8, 5, 2, then holds | **decelerating**: ease-out |

- Travel distance: 157 px of a 480 px frame height at quarter scale, i.e. **about a third of the
  frame height (~630 px at 1080x1920)**. The old element exits off the top of the safe area and
  the new one settles into the position the old one held.
- The handover is one continuous push: there is no moment where the frame is empty. The new
  element is already visible as the old one leaves.
- The entry lands and stops dead (last deltas 2, then 0 for the rest of the beat). No overshoot,
  no bounce, no settle wobble.
- So: **ease-in for the exit, ease-out for the entry, same duration for both, ~0.2-0.25 s each,
  with the whole change inside 0.4 s** and the remaining time in the motion window is the
  incoming element finishing its deceleration.


## The worked example: `examples/flat-icon-push.json`

One station, 8 s, three drawings taking the frame in turn. It is the motion from the reference,
reproduced on the engine:

- one station, so the chip and the caption band are literally the same elements for the whole
  clip; only the drawing group moves;
- each group is two items (an `svg` drawing and its caption `text`) sharing one keyframe array,
  so the drawing and its caption cannot drift apart;
- keyframes, per group, with `BASE = -40`, `TRAVEL = 700` (36% of the 1920 frame height):

| t | y | opacity | ease |
|---|---|---|---|
| 0 and t_in | BASE + TRAVEL | 0 | (holds below, invisible) |
| t_in + 0.10 | BASE + TRAVEL | 1 | (visible while still below) |
| t_in + 0.35 | BASE | 1 | `out` |
| t_out | BASE | 1 | (holds) |
| t_out + 0.25 | BASE - TRAVEL | 0 | `in` |

- `t_in` is 2.55 s before `t_out`, so the incoming drawing starts rising while the outgoing one
  is still leaving: at no frame is the area empty.
- The caption does **not** travel. It fades in at its final position once the drawing lands
  (`t_in + 0.30` to `t_in + 0.45`) and fades out before the drawing leaves (`t_out - 0.15` to
  `t_out`). A caption that rides up with the drawing crosses the title chip, which reads as a
  mistake.
- The engine needed one change for this: keyframes carry `ease: 'in' | 'out' | 'linear' |
  'inout'`, because a push needs both curves at the same time. `evalKF` used to force
  ease-in-out on every segment, which is wrong for both halves of the reference's motion.

Render: `python3 scripts/make.py examples/flat-icon-push.json -o out` (a silent cut; the example
carries no voice track).

## Open measurement to finish

- The bed's instrument and level relative to the voice: needs a spectral pass, not just RMS.

## The three checks a beat change has to survive

`scripts/frame_mass.py --stills <dir> --strict` (rule names are printed with every failure):

| Rule | What it measures | Why |
|---|---|---|
| R48 | the drawing band's height per beat, against the median | if one beat draws 500px and the next 200px, the fixed travel stops reading as the same gesture |
| R49 | ink in the final frame | a blank closing frame is a failure, not a fade: hold the last drawing to the end |
| R50 | the clear paper between the drawing and the caption, and that the caption is a real line | a drawing that enters the caption band is what makes Arabic text read as squashed |

`scripts/title_check.py out/video.mp4` (R51) reads the finished file, not the stills: it samples
each station mid-hold and fails when the title band is empty. This is the check that would have
caught the baseOpacity bug, where the title never appeared in any video but appeared in every
still.

Both checks are meant to be run on the rendered output before anything is shown.

## The end card (R54)

The last 2.5-4 s is a card, inside the total length and not added to it. It carries two things and
nothing else: the takeaway in the same words the film used, and the handle of the channel the film
is going to.

The handle is the part that goes wrong. A set of English films once shipped ending on the Arabic
channel's handle, so every English viewer was sent somewhere that could not help them; the picture
was right, the caption was right, and nothing caught it until a person read the last frame.

- One handle, and it is the channel's own. Arabic films and English films never share one.
- `scripts/endcard.py --append scene.json --handle @SomeHandle --takeaway "the line"` writes the
  card in the scene's language and direction; `--check` fails a build whose card is short, carries
  no handle, carries two, or where the two languages share one.
- A bare `@handle` is exempt from R53, in both languages: a name has no translation.
