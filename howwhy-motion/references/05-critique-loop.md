# 05 · The critique loop: reject like a big director

Read this after every render, before you show anyone anything.

## The stance

You are not checking that it rendered. You are trying to find the reason a stranger would stop watching. Assume the cut is flawed and go hunting; a version that you cannot fault is a version you have not watched carefully enough.

The gate is absolute: **if it is not clean, it is rejected.** Not "good for a first pass", not "we can fix it later". You fix it now, re-render, and watch again.

## How to watch (do all four)

1. **Phone size, sound on, no pausing.** Full attention, once. Note the second you got bored, confused, or looked away.
2. **Phone size, muted.** The picture must still tell the story. Anything that only makes sense with the words is a picture defect.
3. **Sound only, screen off.** The voice and mix must hold on their own. Anything that needs the picture to be understood is a script defect.
4. **Frame by frame, on the stills.** Look for clipped elements, text collisions, unreadable type, ugly in-betweens, a face/edge cut by the safe area.

Then run the measured checks (`scripts/qa.py`): loudness, true peak, per-second RMS, silent gaps, frozen stretches, and frame-diff motion.

## The six passes

### Pass 1 — Story and curiosity
- Can a stranger say what the video is about after 2 s? After 10 s?
- Is there a question the viewer wants answered, opened early and paid late?
- Does every beat add something, or does one repeat another?
- Is the ending the answer to the opening, or just the last fact?
- Where would *you* have scrolled away? That timestamp is a blocker.

### Pass 2 — Picture and framing
- One focal point per beat; everything else recedes.
- Nothing important outside y = 300…1500; nothing under the caption bar or the platform UI.
- No element clipped by the frame edge, no two elements colliding, no label over a line.
- Legible at phone size: read every label from a screenshot at 1× zoom, not on a big monitor.
- Background changes are intentional (board → space → map), not accidental.

### Pass 3 — Drawing quality
- Is the drawing the actual mechanism, or a symbol standing in for it?
- Stroke weights consistent; line joins clean; no wobbly hand-drawn paths that look like errors.
- Fill reveals after the outline, never before.
- Do the geometry and the physics hold? (spheres intersect where they should; the dot lands where the math says)
- Would a real illustrator sign this frame?

### Pass 4 — Motion and sync
- Every element that moves, moves for a reason.
- The reveal lands on the word that names it, within 2 frames.
- Holds are real holds; nothing is frozen for > 4 s; no element appears before its word.
- Camera moves are deliberate, one per beat, no wobble.
- Nothing moves off-screen or behind the caption.

### Pass 5 — Voice
- Every line intelligible at 1×; no clipped word-ends, no swallowed syllables.
- Numbers pronounced as the visuals show them.
- Pace even; the emphasis lands on the number or the contradiction, not on filler.
- No line is longer than the shot it lives in.
- If the voice was sped up: does it still sound like a person?

### Pass 6 — Sound and mix
- A cue on every meaningful appearance, and none on decorative ones.
- Every cue within 2 frames of its visual.
- Bed audible but never competing; it ducks under the voice, and you can hear it breathe between sentences.
- No clicks, no clipped tails, no SFX louder than the voice anywhere.
- Loudness and peaks inside target; the phone-speaker check passed.
- The ending resolves (a final chime, a held bed tail), it does not just stop.

## The defect log

Every round writes `critique/vN.md`, newest defects first:

```text
V3 — 2026-12-05 08:40 — picture, sound
BLOCKERS
1. 00:07.2  The second sphere clips the right frame edge; the intersection is cut off.
            Viewer consequence: the whole trilateration idea breaks at the moment it is explained.
            Fix: pull the group 60 px left and scale 0.9, re-check 00:07–00:10.
2. 00:18.6  "٣٠٠ متر" label is 26 px at 1080 wide — unreadable on a phone.
            Fix: 52 px, own the beat, hold 1.2 s.
MAJOR
3. 00:11.0  Card fades in with nothing drawn; reads as a template slide.
            Fix: draw the clock face, then the packet leaves it.
MINOR
4. 00:22.4  SFX lands 3 frames after the dot snaps. Move cue to 22.3.
PASSED
- Hook lands at 0.6 s; mix measures -14.1 LUFS / -1.4 dBTP.
```

Severity: **blocker** (breaks understanding or looks broken), **major** (reads cheap or slow), **minor** (polish). A version ships only with zero open blockers and zero open majors.

## Iteration rules

- Fix by **changing the design**, not by adding time everywhere. "Add two seconds" slows scenes that already worked.
- Each round must reduce the defect count. Two rounds with no reduction means the beat is wrong — rebuild the beat, not the pixels.
- Re-watch the whole film after a fix, not just the fixed moment: the neighbours move.
- Keep the previous version. Compare vN with vN-1 on the same timestamp.
- Maximum 6 rounds before escalating to the owner with the specific trade-off. Do not burn his time on round 9 of a detail he did not ask about.

## The fresh-viewer test

Before delivery, describe the film to yourself in three sentences without looking at the beat plan. Then check: does the film actually say that? If the description is better than the film, the film is not done.

That self-test is not the gate. The gate is **R39**: one viewer who has not seen the brief, one phone-sized
viewing, then five fixed questions asked in order, plus the ten-second "what is this film about" question.
Pass is four passes and zero fails, any fail names the beat that carried it, and the answers go in
`critique/comprehension.md` verbatim. The owner is not the test subject — he already knows what the film is
trying to say. Questions, scoring and the fix for each failure type: `16-comprehension-and-metaphor.md` §1.

## The ten defects that most often survive

1. Hook explains the topic instead of provoking a question.
2. A card does the job of a drawing.
3. Text too small at phone size (anything under ~40 px at 1080 wide).
4. Element clipped by the frame edge.
5. Everything appears in the first second of a beat, then freezes.
6. SFX on every pop, none on the moment that matters.
7. Bed too loud under the voice, or ducked so hard it disappears.
8. A number on screen for less than 1.2 s.
9. Ending pulls back to an overview, or stops dead.
10. Equal-length shots from top to bottom — the metronome.

## 6 · Other models as critics

One model grading its own work is the weakest link in the loop. The fix is other models, with no attachment to the draft, told to attack it. Use three when they are reachable (Gemini, ChatGPT, Claude): they fail differently, and the disagreements are where the real problems are.

**How it was done and worked** (recorded so it can be repeated):

1. Open the owner's signed-in browser and a chat model he is already signed into. Do not create an account or pay for anything.
2. Paste the **plan, not the video**: the script with timecodes, the beat plan rows, the palette, the intended sound plan. A model cannot watch a film; it can read a table.
3. Ask one message with a fixed rubric and require a numbered list back. Use this wording:

> You are a hostile motion-graphics critic. Below is a plan for a 45-second Arabic vertical explainer (9:16) that has not been made yet. Do not be kind. Judge it on: (1) does each beat earn its seconds, (2) is every number and unit on screen arithmetically correct, (3) is every claim shown, not just said, (4) where will a viewer stop watching, (5) does the ending loop back, (6) what is missing that the topic demands. Reply as a numbered list of problems, worst first, one line each, then one line of what to keep.

4. Read every point from every model. **Check each factual claim yourself** — a second model is confidently wrong about arithmetic as often as the first. Recompute every number it questions, and every number it does not.
5. Write what you accepted and what you rejected into `critique.md` with a reason per line. A rejected point with a reason is worth more than a silent one.

**What the second model caught on a real plan, and what it changed:**

| Point it raised | Adopted as |
|---|---|
| one shot ran 9.8 s with nothing new to see | R9: no shot over 4 s without a state change |
| `0.067 s × 300 000 km/s` printed as 20 200 km | R7: recompute every printed number, and the sum |
| the wrong candidate point was crossed out with no reason shown | the mechanism must show *why* the second answer is wrong |
| the "why does 1 µs equal 300 m" moment came too late | put the explanation of the unit before the moment that depends on it |
| the ending summarised instead of looping back | Appendix C: first and last row are a pair |
| no silence anywhere, so no contrast | one deliberate near-silent beat before the answer |

**Rules for using a second model:** it is a critic, never an author — its words never enter the script verbatim; it never sees the owner's private files or account details; every number it produces is checked before it is written anywhere; and the owner hears the outcome, not the transcript.

## 6.1 · When a model is unreachable

The rotation is Gemini, ChatGPT and Claude. Two of them can be down for reasons that have nothing to do
with the film, and the honest move is to record that instead of pretending three reviewers saw it:

| Model | What happens | What to do |
|---|---|---|
| Claude | refuses the owner's address ("linked to another account or used too recently") | ask which address is his, once; if none, drop it for this round |
| DeepSeek | the site has no guest mode, and "Log in with Google" opens a popup that never loads | do not grind it: it needs either a signed-in session he sets up himself, or an API key from `platform.deepseek.com` used through the API |
| Gemini, ChatGPT | sign-in through his own Google account in the browser | the normal path |

Record in `critique/` which models actually reviewed the cut, which did not, and why. A critique file
that names three reviewers when two ran is a false record, and the owner reads those files.
