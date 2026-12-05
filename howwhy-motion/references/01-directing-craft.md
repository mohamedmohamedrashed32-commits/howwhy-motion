# 01 · Directing craft: how directors actually work, and the numbers behind it

Read this before you write a beat plan. It is the thinking behind the rules in `SKILL.md`.

## What a director does (and what you are doing)

A director does not decorate a script. A director decides, beat by beat, **what the audience should know, feel and wonder**, and then chooses the smallest set of shots that produces that. Four questions per beat:

1. What does the viewer learn here that they did not know one second ago?
2. What do they see that proves it?
3. What do they want to know next?
4. What is the one thing their eye should be on?

If a beat cannot answer all four, it is not a beat. Cut it or merge it.

The director's real instrument is **attention**. Human vision locks onto motion, contrast, brightness and faces. In a 9:16 explainer the audience is holding a phone at arm's length, half-distracted: you get one focal point, and everything else must recede (dim, desaturate, shrink). Two things competing for the eye is the single most common amateur defect.

## Storyboarding

A storyboard is a thinking tool, not an art test. Directors board to find out whether the sequence works before it costs money: crude boxes are fine if each one answers "where is the camera, what is in frame, what changes".

What a board must fix before production:

- the **shot order** and what each shot is for;
- the **framing** (wide establishing vs. detail) and why;
- the **transition** into and out of the shot (cut, move, match, reveal);
- the **one action** that happens in the shot;
- continuity: the object, the number, the colour, the position that must persist.

Boards are drawn in order and read in order. If a board frame needs a caption to be understood, the shot is not designed yet.

For this studio a "board" is a set of rendered stills from the actual engine, one per beat, at the moment the beat lands — not sketches. That way the board already tells the truth about legibility at phone size.

## Shot planning: the shot list

Every shot gets: number, duration, camera (size + move), subject, action, the narration line it covers, the sound cue, and the transition out.

Rules that survive contact with real work:

- **One idea per shot.** If the shot needs two ideas, it is two shots.
- **The cut is the punctuation.** Cut on the action or on the stressed word, not on a pause. Cutting 1–2 frames *before* the beat reads as confident; after it reads as late.
- **Vary the lengths.** short–short–long, with the longest hold on the key message. Equal-length shots read as a template.
- **Establish, then detail, then consequence.** Wide to orient, close to explain, wide again to show what changed.
- **Match the geometry across a cut** when you want a smooth join (same shape, same position, same direction of motion) and break it deliberately when you want a jolt.

## Pacing: the numbers

| Thing | Number |
|---|---|
| Short-form: a change on screen | every 2–4 s (cut, camera move, new drawing, state change) |
| Longest static shot | ~4 s, and only as a deliberate held beat |
| Explainer shot length | 3–6 s; data/chart state 4–8 s |
| Hype/teaser shot length | 0.5–1.5 s |
| Reading speed | ~3 words/s; captions ≤ 17 characters/s |
| Minimum settled hold, label | 0.8 s |
| Minimum settled hold, headline | `max(1.2, 0.3 × words)` s |
| Minimum settled hold, something to understand (diagram, chart) | 1.5–2.5 s |
| Number with a unit, after the count-up lands | 1.2 s |
| End card | ≥ 2.5 s |
| Element entrance | 0.3–0.6 s |
| Exit | 60–80 % of the entrance |
| Scene-scale move | 0.5–0.8 s |
| Camera push / drift | 1–4 s |
| Count-up | 0.8–1.5 s short-form, up to 2.5 s for a hero number |
| Stagger between items | 30–100 ms; whole group ≤ 0.5 s |
| First motion after a cut | 0.1–0.3 s; hero visible by 0.5 s |
| Contrast of pace | the slowest scene ≈ 3× slower than the fastest |

Two rules that matter more than the table:

- **Fast in, then hold.** Speed comes from cuts and motion, never from pulling text before it can be read. A line that appears and vanishes in 0.4 s is a defect even in a fast video.
- **Plan one held beat.** One deliberate 1–2 s of near-stillness after motion is more powerful than constant movement. Put it on the key message, or right before the reveal. Silence and stillness are materials.

## Narration budget

Words ≈ `duration × words_per_second × 0.85`. Egyptian Arabic narration at a brisk delivery runs ~2.6–3.0 words/s; measure the real clips, never guess. For a 42 s cut that is ~100–115 words of speech, leaving room for pauses and the ending.

Keep the voice starting 0.3–0.6 s into the film and ending at least 1 s before the end card.

## Framing for 9:16

- The vertical frame is a **column**: compose top-to-bottom, not left-to-right. One subject per band.
- Reserve the top ~220 px and bottom ~380 px for platform UI (captions, buttons, handle).
- The focal subject lives between y = 300 and y = 1500; anything important outside that is a defect.
- Headline ≥ 7 % of frame height; body text ≥ 48 px at 1080 wide. If you cannot read it on a phone held at arm's length, it is decoration.
- Leave negative space where the caption will be. Never let the caption box cover the thing being explained.
- Arabic is RTL: keep the reading direction consistent inside a frame, and never split a number from its unit across lines.

## Curiosity (his brief asks for it explicitly)

Mechanics that reliably hold attention in an explainer:

1. **Open a loop in the first 1.5 s.** A question the viewer cannot answer ("your phone never talks to the satellite") or a claim that contradicts what they believe.
2. **Pay the loop late.** Name the question early, answer it after the mechanism, not immediately.
3. **Pattern interrupt every 15–25 s.** A colour flip, a full-bleed scene, a silence, a change of scale (orbit → street).
4. **Show the consequence before the mechanism.** "11 km off the road" first, then why.
5. **Concrete numbers beat adjectives.** 20,200 km, 300 m, 38 µs/day, 11 km/day. Numbers are the curiosity engine of this channel.

## Continuity rules

- A number, colour or object introduced once keeps its identity for the whole film (the cyan dot is *your* position, always).
- When the world changes scale (space → street), keep one element constant across the cut so the viewer does not get lost.
- Never re-introduce the same idea with a different visual language; the audience reads that as a new idea.

## Sources

Craft numbers and rules above were distilled from published practice; keep this list updated when you add a rule.

- Storyboarding and pre-visualisation practice: studentfilmmakers.com/planning-a-shoot-my-way-of-storyboarding/, backstage.com (what a storyboard is), training.filmskills.com (storyboards and pre-viz).
- Shot-by-shot construction and where to aim the camera: Scorsese master class notes (cinephiliabeyond.org).
- Short-form hook and retention editing: descript.com/blog/article/edit-short-form-video, pixel8production.com (cold open, first 3 seconds), clip-forge.io retention playbook.
- Pacing, hold times, cut rhythm, word budgets, flash safety: showtime docs, `references/pacing.md` (faviovazquez.github.io/showtime/docs/pacing.html).
- Motion timing, easing, stagger, holds, camera moves: showtime `references/motion-craft.md`; Figma Learn "Motion design fundamentals: Timing / Easing"; Thebes "Timing, spacing and easing".
- Review method and scorecard: 20cuts.com/toolkit/review-scorecard.md; filmfreebies academy final quality checklist; kanon.com.cn reviewing-an-edit.

## Appendix A — measured Arabic short-form numbers

Measured from high-performing Arabic reels by frame-differencing at 10 fps (a frame counts as moving when its mean pixel change passes a small threshold). Starting values, not laws. Source: sudadom/arabic-motion-graphics-skill.

| Style | Share of runtime in motion | Typical static hold | Transition length | End-card hold |
|---|---|---|---|---|
| Flat explainer | 35–50 % | 0.5–2.5 s | 0.2–0.8 s | 3–7.5 s |
| Kinetic collage | 70–90 % | almost none | continuous camera moves | 2–3 s |
| Occasion / heritage | ~40 % | 1–4 s (final) | 0.8 s reveal | 4 s |

Rhythm: something new at least every ~1.5 s in explainers, every ~0.8 s in kinetic reels. A hold longer than 2.5 s needs secondary motion (drift, rotation, particles) or it reads frozen. Transitions 0.3–0.7 s unless they are cut to music. The last 3 s are for reading and screenshotting: no new information, only the ending.

## Appendix B — three narrative structures that work in Arabic shorts

**1. Problem → solution → features → outcome** (25–35 s). Open 0–2 s (a scene that sets the place), empathy line 2–5 s, problem 5–9 s, reveal 9–11 s (iris, push or panel wipe), steps 11–22 s (numbered pills accumulate, one every ~1 s, the UI changes with each), proof 22–24 s (background blurs, a badge pops), outcome 24–26 s, end card 26–32 s held.

**2. Hook question → tension → turn → value → push** (15–35 s). Hook 0–2 s (a direct dialect question, word by word, camera already moving), tension 2–8 s (contrast imagery, keyword in the accent colour), turn 8–12 s ("بس…" / "والسبب…"), value 12–25 s (2–4 short proof points, each with its own visual), push last 3–5 s (a CTA question).

**3. Build → reveal → statement → sign-off** (8–12 s). For occasions: pattern detail fills the frame, camera pulls back to the full scene, a large slogan settles, a small logo fades in.

For this channel the GPS/birr films are structure 2 with a science mechanism in the "value" block.

## Appendix C — the loop hook

The strongest ending for a vertical short closes the opening question rather than summarising it: the last shot returns to the first idea (the street, the phone, the question) with the sound dropping to near-silence, so the viewer watches again to re-hear what they missed. Build it into the beat plan from the start — the first and last rows are a pair.

## Appendix D — transition vocabulary (with timings)

| Transition | Use | Timing / curve |
|---|---|---|
| Iris (circle mask) | move from an intro scene to the subject | 500–700 ms, ease-in-out |
| Push / slide with motion blur | a change of place or step | 250–400 ms, expo-out, blur peaks mid-move |
| Background blur → badge pop | proof or payoff | blur 250–400 ms, pop 350–500 ms with overshoot |
| Cross-fade + scale | gentle brand or scene change | 400–500 ms |
| Diagonal panel wipe | contrast two ideas | 400–600 ms, right → left for RTL |
| Colour panel wipe | section break before a reveal | 600–800 ms, panels staggered 80–120 ms |
| Camera pan across one canvas | continuous world, no cuts | continuous; each word visible ≥ 0.6 s |
| Pull-back reveal | start tight, reveal the whole | 2–3 s, ease-out |

## Appendix E — what the audience actually does

From a 2025 reanalysis of 48 geoscience education videos on TikTok (Sapiens Global, sapiensglobal.org/sgij/en/article/view/3): median length 55 s, average share watched 41.7 %, completion 18.5 %, and a negative association between length and retention (rho = -0.473). Observational, single account, no causation claimed.

Plan against those numbers rather than against hope. At 55 seconds, most viewers see about 23 seconds and fewer than one in five sees the ending. That is why the payoff sits before the end card, why the loop back is worth building, and why the film must still make sense to someone who arrives at second 8 and leaves at second 30.
