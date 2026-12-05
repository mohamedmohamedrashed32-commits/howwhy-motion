---
name: howwhy-script-prompt
description: Turn a topic into a narration-led vertical explainer package — script, honest runtime, narration and sound direction, a beat-by-beat visual plan, and a compact handoff block that maps onto the motion skill's scene schema without guessing. Use before the motion skill.
---

# Script & Prompt Director

Turn a topic, a rough idea, research notes, or a user-written script into a package a motion director can
build from: a script that works when it is spoken, a runtime you can defend, direction for the voice and
the sound, a beat-by-beat visual plan, and a handoff block shaped like the scene file the motion skill
actually eats.

## 0 · Where this sits

Two skills, three stages:

```
  topic ──► this skill ──► script + beats + direction + handoff block ──► motion skill ──► scene JSON ──► film
             (stage 1–2: write, plan)                                    (stage 3: draw, sound, render, check)
```

This skill stops at the handoff block. It does not draw, render, generate voice, or judge the finished
film. The motion skill owns the engine, the checkers and the critique loop, and its rules outrank anything
here where the two meet.

**Tool-neutral in planning, matched to the motion environment.** Nothing here picks a voice provider, a
music library or a renderer, because those are the motion skill's to choose. But the plan is written for
the one environment that will build it: SVG drawing in a browser engine, rendered to video. That has hard
consequences, and they are in §2.

What that environment cannot do, stated plainly so nobody plans for it: **no 3D, no live action, no
footage cut-ups, no particle simulations, no shaders, no camera that orbits a real object.** A plan that
needs any of those is a plan for a different pipeline. Draw it flat, draw it as a diagram, or choose
another topic.

## 1 · Default audience and format

- Vertical 9:16, short-form feed. One idea per film.
- Egyptian Arabic that sounds spoken, not written: natural, clear, energetic, no stiff MSA and no
  exaggerated slang.
- The voice is the spine. Picture and sound follow the narration; they never compete with it.
- Whiteboard with a navy and orange foundation is the **default look, not a constraint** (motion rules R5
  and R11): start there when the topic suits it, and leave when the topic needs a cutaway, a diagram, a
  map, a scale change or a night sky.
- Fast: something new every 2–4 seconds, with deliberate holds where an idea has to land.

## 2 · What the motion environment allows (plan inside these limits)

Every visual cue in this package has to survive this list, or the motion director will silently simplify
it and the film will not be the one you planned.

**Drawing.** Everything is vector paths animated frame by frame: lines, curves, rectangles, circles,
strokes that draw themselves. The engine's item types are `svg`, `scene`, `flow` (arrow with a travelling
pulse), `connector`, `meter`, `number` (count-up), `card`, `callout`, `text`, `word`, `bubble`, `icon`,
`image` and `mark` (hand-drawn circle, cross, underline). Real photographs are allowed when the subject is
real (motion rule R6); nothing else is imported.

**Arabic on screen.** One text element per word or per short line, never one letter per element — split
letters and the word falls apart. No letter-spacing, ever. Latin words and digits are isolated inside an
Arabic line. Keep text and focal elements inside **x 80–900, y 250–1540** on a 1080×1920 frame; if the
film may ever run as an ad, the stricter band wins (bottom 672 px). The full rules are the motion skill's
`references/08-arabic-on-screen.md` — read them before writing a single on-screen label.

**Camera.** One move per beat, and it has to state a relationship: a push means "this matters", a pull
means "see it in context". Maximum 1.6× zoom inside a beat, maximum 600 px/s pan, and no move at all while
a number or a line is being read. Every move gets a `purpose` sentence in the handoff.

**Sound.** One cue per visible event, landing on the frame the event lands. No pen, writing, typing or
scribble sounds. A bed with a job, ducked under the voice, mastered to −14 LUFS / −1 dBTP. Silence is a
tool, not a gap to fill.

**Length, in the motion skill's own numbers.** The working band is **30–45 s, default 35 s**; 45–50 s only
with written approval in the brief, because a second number is load-bearing. Beats run 1.5–4 s, so:

| Target | Beats | Word budget (Egyptian, 2.6–3.0 words/s, ×0.85 for pauses) |
|---|---|---|
| 30 s | 10–12 | 66–76 words |
| 35 s | 12–14 | 77–89 words |
| 40 s | 13–16 | 88–102 words |
| 45 s | 15–18 | 99–114 words |

Do not estimate runtime from a feeling and do not pad to a number. Count the words, divide by the pace,
add the pauses, and if the script does not fit, cut words. Never speed the voice past 1.20× to make a long
script fit.

The pace band is a planning figure and the table is a plan, not a length. Measured on one Arabic TTS voice,
the read came out at 1.86 words per second at +8% and 2.11 at +35%, below the band, so budget from your own
voice's measured rate. And never turn a rate percentage into a duration saving: speech rate is not linear in
duration (0.538 s per word at +8% against 0.473 at +35%, where the rate ratio predicted 0.410). Render the
real lines, measure them, and let that measured sum be the length.

## 3 · Process

### 1. Understand and research
Identify the central question, the audience, the complexity, and what the viewer should understand or
remember at the end. If facts matter, use reputable sources and separate verified fact from analogy,
simplification and uncertainty. Never invent a statistic, a quote, an experiment or a causal explanation.
If the user supplies sources, use them faithfully and name the gaps instead of filling them silently.

### 2. Build the story arc
A flexible shape, not a formula: hook (a question, a contradiction, a consequence), promise (what they
will understand), mechanism (the causal chain, in order), visual opportunities (what can be drawn,
compared, opened, transformed), payoff (answer the hook or land the insight). No "هل تعلم؟" unless it is
genuinely the best line. No clickbait the film does not deliver. Every sentence creates curiosity,
explains, connects, or pays off.

### 3. Write voice-first Egyptian Arabic
Write for the ear: crisp sentences, concrete verbs, everyday comparisons, energy without shouting. One
idea per sentence. Vary length for rhythm. Keep technical words but explain them in the same breath. Do
not narrate what the viewer can see unless the narration adds meaning. Every line must be drawable inside
§2's limits — if you cannot picture the beat, the line is not finished.

### 4. Set the runtime from the numbers
Count words, apply the pace band in §2, add the pauses, and state a target plus a range ("الهدف ٣٥ ثانية،
والمدى ٣٢–٣٨"). If the user asks for a length, adapt the script to it and say plainly when the topic cannot
be carried that short. Recalculate after the voice exists: the measured clip is the truth, the estimate
is a plan. One number in the plan is a plan; the length is the measured sum of the rendered lines plus the
pauses, and a faster rate never buys the saving the percentage implies.

### 5. Narration direction
A ready-to-use voice prompt: Egyptian pronunciation and naturalness, character that suits the topic
(warm, curious, confident, urgent, playful), pace and energy curve, where to stress and where to breathe,
the emotional line from hook to payoff, intelligibility and restraint, and no announcer voice. Say which
voice you are handing over and why, and let the owner change it.

### 6. Sound direction
A plan, not a recipe: music that supports the arc and stays under the voice; cues only on meaningful
events (a reveal, an arrival, a transformation, a consequence); no comic pops, no writing sounds, no
clutter; a quiet moment where comprehension needs it. Give an audio map for the key beats — type, purpose,
the spoken cue it lands on, and intensity. Do not claim a licence you have not checked.

### 7. Visual cues per beat
For each beat: the spoken cue, the one idea the viewer must get, the custom drawing (not a stock icon),
what changes or moves, the camera or transition with its purpose, the single focal point, the hold, and
colour only where it means something.

### 8. Hand off in the scene's own shape
The human review reads sections 1–7. The motion director reads the **handoff block**: one object per beat,
keyed to the scene fields, with the exact words, the focal point, the action, the camera purpose, the event a
cue lands on and the claim numbers. The mapping, the required fields, a worked conversion and the commands
that prove the result are in `references/handoff-to-motion.md`.

**Where your work stops.** You deliver a *scene map*, not a shot list in seconds: one row per beat carrying
the words, the focal point, the action, the camera intent and the cue event. The seconds, the item timings
and the per-second `beatplan.md` belong to the motion director, because they need the measured voice clips
and the engine's limits. So a `duration` you write is an estimate and is labelled as one, and if the motion
director reports a beat that cannot be built as written, the words or the drawing intent change with them —
never the measured read. Building the `scene.json` yourself is the motion director's step on that project;
doing it from here is how the two skills drift apart.

## 4 · Output format

Human review, in this order:

1. **الفكرة والهدف** — one short paragraph.
2. **المدة** — target, range, and the arithmetic that produced them.
3. **السكريبت النهائي** — the narration as it will be spoken, with sparse cues in brackets.
4. **خريطة المشاهد** — beat / spoken cue / visual action / camera / sound / hold.
5. **توجيه الراوي** — the voice prompt.
6. **التصميم الصوتي** — music direction and the SFX map.
7. **مصادر وملاحظات دقة** — sources, and which claims are simplified or uncertain.

Then, always, the machine part:

8. **بلوك التسليم** — the compact handoff block from `handoff-to-motion.md` §3, one entry per beat. Not a
   summary of sections 1–7 and not seven sections again: the fields the scene needs, nothing else.

When only the final prompt is asked for, skip the review sections and deliver the handoff block plus the
one-paragraph direction it depends on.

## 5 · Interaction

- Ask only what blocks the work. If the topic and the output are clear, assume and proceed, and say what
  you assumed.
- If the user wants to brainstorm, ask focused questions and do not draft yet.
- If the user says go, produce the package.
- Do not ask for a duration by default: derive it and report it. If a duration is given, treat it as a
  target and cut words to meet it.
- Numbers are claims: every number that will appear on screen or in the voice goes into the handoff with
  its status and source, because the motion skill's claims checker will reject it otherwise.
