# 03 · Motion craft: easing, timing, holds, camera, type

Read this when choosing how anything moves, or when a draft "feels off" and you cannot say why.

## The five rules

1. **Smooth beats bouncy.** Default to a strong ease-out (fast start, long settle). Overshoot only in a playful register, never on text that must be read.
2. **Reveal as it is said.** Nothing appears before the narration mentions it, and reveals spread across the back half of the beat. Front-load everything and freeze = slideshow.
3. **Hold after it lands.** ≥ 0.5 s of stillness after a move before the next change; 1.5–2.5 s for anything to be read or understood. Nothing freezes: a hold longer than ~2 s keeps a slow push (≈1 %/s) so it reads as intended, not stuck.
4. **One thing leads.** What moves first is what matters most. Stagger in importance order; keep a group's total stagger ≤ 0.5 s.
5. **Something changes every 2–4 s.** A cut, a camera move, a reveal, a state change.

## Easing by character

| Use | Curve | Note |
|---|---|---|
| entrances, reveals (workhorse) | `easeOutCubic` / `power3.out` / `expo.out` | fast start, long settle |
| exits | `power2.in` | accelerate away; 60–80 % of the entrance duration |
| moves between rest positions, camera | `easeInOutCubic` | never for a hero arrival |
| ambient, crossfade, Ken Burns | `sine.inOut` | |
| UI micro-motion | 100–250 ms, standard ease | |
| physical settle | spring, damping 0.8–0.85 | overshoot ≤ 2 % |
| counters, mechanical ticks | steps / linear | |

The engine ships `easeOutCubic`, `easeInOutCubic`, `easeOutBack`, `spring`. If you need a new curve, add it to `engine.js` and document it here.

## Durations

| What | Duration |
|---|---|
| micro UI (tick, toggle) | 0.10–0.25 s |
| element entrance | 0.30–0.60 s (0.15–0.30 urgent) |
| exit | 60–80 % of entrance |
| scene / layout move | 0.50–0.80 s |
| count-up | 0.8–1.5 s short-form, up to 2.5 s hero |
| camera push / drift | 1–4 s |
| chart state change | ~1 s per stage (axis, then marks, then labels) |
| first motion after the cut | 0.10–0.30 s |
| hero visible | by 0.5 s |

## Stagger

- letters 15–25 ms, words 30–60 ms, items 60–100 ms.
- Whole group ≤ 0.4–0.5 s. Over ~9 items, use one wipe instead of per-item stagger.
- Stagger by importance, not by list order.

## Entrances and exits

- Animate transforms only: `translate`, `scale`, `rotate`, `opacity`.
- Scale in from 0.94–0.98; travel 16–40 px. A big zoom-in from 0.5 reads as a cheap template.
- Only the final scene exits on its own; mid-film items leave by being cut away or dimmed, not by sliding off.
- Motion blur only on 1–3 snap beats in a whole video (a slam, a whip, a scale punch), and only on the element that snaps.

## Camera

- A push is 1.00 → 1.04–1.08 over a shot. It is a feeling, not a zoom.
- Punch-ins are for emphasis at a revelation, not every cut.
- A drift belongs on the background layer, not on the whole frame.
- Camera moves between stations: 0.5–0.8 s, ease-in-out, one move per beat.
- Never wobble, never idle-jitter. A camera that breathes on its own reads as a bug.
- **Never zoom out to an overview at the end of a vertical short.** The end frame is the payoff; it holds, it does not reveal the stage.

## Type in motion

- Headline ≥ 7 % of frame height; body ≥ 48 px at 1080×1920.
- Text-only hold: `max(1.0, 0.5 + characters/13)` s.
- No per-letter animation except on a 1–2 word title.
- Arabic: the line shape must be whole at rest. Animate the block (rise, scale from 0.96), not the letters.
- Numbers get their own visual weight: a number is a hero element, not a label.

## Anti-patterns and the fix

| Smell | Why it reads cheap | Fix |
|---|---|---|
| cards fading in one after another | template, not explanation | draw the mechanism, use cards only for a verdict |
| everything appears in the first 25 % and freezes | slideshow | spread reveals; tie each to its word |
| constant camera wobble | nausea, amateur | hold the camera; move once, deliberately |
| every element pops with a sound | noisy, childish | one sound per *meaningful* event |
| overshoot on text | looks like a toy | ease-out only on type |
| 8 equal-length shots | metronome | short–short–long |
| icon grid as the explanation | says nothing | custom drawing of the actual mechanism |
| end pull-back to the whole canvas | reveals the stage | hold the last frame |

## Appendix — measured element timings (Arabic reels)

| Element | Value |
|---|---|
| word-by-word Arabic text | 120–200 ms per word, 60–120 ms stagger |
| pill label entrance (scale-x from the right + fade) | 300–450 ms |
| accumulating steps | a new step every 0.6–1.2 s |
| badge / sticker pop with overshoot | 350–500 ms |
| background blur before a badge | 250–400 ms |
| iris / circle-mask transition | 500–700 ms |
| push / slide with motion blur | 250–400 ms |
| cross-fade + scale | 400–500 ms |
| character swap | 500–700 ms |
| end-card stagger (logo → tagline → rows → code) | 250–400 ms between items |
| URL typing on an end card | 40–60 ms per character |

Source: sudadom/arabic-motion-graphics-skill (measured from Arabic reels). Use them as defaults, then measure your own cut with `analyze.py`.
