# 13 · Shot design, eye path, and keeping the middle alive

Read this while planning shots. It answers what the timing rules cannot: *what* changes, *where* the eye goes, and *why* the viewer stays past second 15.

## 1 · What a "change" actually is

The rules say a shot must change every few seconds and something new must appear every 1.5 s. Those numbers come from measured Arabic reels and from the owner's own instruction that the viewer must never get bored. They do not mean "add a new object".

A change can be any of these, and the quiet ones are usually better:

| Kind of change | Example | Cost to the viewer |
|---|---|---|
| new element | a label appears | high |
| state change of an existing element | a value counts up, a line extends, a colour flips | low |
| attention change | the camera pushes in, the accent moves | low |
| spatial change | a pan to a new zone of the same board | medium |
| idea change | the drawing contradicts what the voice just said | low, and the most valuable |

A film that only uses the first kind is exhausting. A film that uses the other four holds attention without adding clutter.

**When a static shot is allowed**: a shot may hold up to 6 seconds with no change when the voice is dense and the drawing is being *read* (a diagram with several labels, an equation, a map with three stops). That is decoding, not dead air. It still needs to be a shot the owner has approved as a hold.

## 2 · Visual density budget

At phone size the viewer can hold **three visual voices** at once. Count them: the moving subject, one label set, one accent mark. That is three. A fourth (a caption, a second diagram, a logo) makes the frame unreadable.

Budget per frame:
- one focal object;
- at most four short labels, and they belong to the same object;
- one accent colour use;
- subtitles are a separate layer and count as a visual voice, so when they are on, drop one label.

If a frame needs more than this, it is two frames.

## 3 · Shot sizes on a board

| Shot | What it is | Use |
|---|---|---|
| **wide** | the whole board, one idea visible | opening a section, orienting, the loop-back |
| **medium** | one zone, three or four elements | the working shot, most of the film |
| **close** | one element filling half the frame | the moment that matters, a number, a hand |
| **insert** | a detail with no context | proof, a texture, a real photograph |

A 30 to 45 second film is mostly medium with two or three close shots and one wide at each end. All-wide reads flat; all-close reads claustrophobic.

## 4 · Camera grammar

Every camera move states a spatial relationship. If it states nothing, cut it.

- **push in** = this matters, get closer (attention).
- **pull back** = context, look at the whole (reveal).
- **pan** = these two things are in the same space (relation).
- **orbit or rotate** = this has depth (understanding a 3D object).
- **reframe** (the subject stays, the frame shifts) = the emphasis moves, not the subject.
- **static** = the drawing is doing the work.

One move per beat. Two moves in one beat means neither reads.

The grammar above is checkable, so check it before the first full render (**R37**):
`python3 scripts/camera_audit.py scene.json --strict`. It fails more than one move in a beat, a zoom past
1.6× inside a beat, a pan faster than 600 px/s, any move during a beat that is only a number or a line of
text being read, and any move with no stated purpose. Fix the scene, or record the finding in
`critique/camera-vN.md` as a controlled exception with its reason. Thresholds: `17-camera-audit.md`.

## 5 · Eye path

In a vertical frame the eye enters near the centre-top and falls. Decide three things before you animate:

1. **First fixation**: the thing the voice names in the first half second of the beat. It must be the biggest contrast in the frame.
2. **Second destination**: where the eye goes next, usually the consequence of the first (the number, the arrow's end).
3. **Resting point**: where the eye settles when the beat ends, so the cut does not feel lost.

If two elements have equal contrast, the eye picks neither. Hierarchy is contrast: size, colour, motion, or isolation. One element wins each frame.

## 6 · Narration and animation: which comes first

Three legitimate relationships. Pick one per beat and write it in the beat plan.

| Relationship | What happens | Use for |
|---|---|---|
| **anticipatory** | the drawing appears a beat before the word | a punchline, a reveal, a "ها؟" moment |
| **simultaneous** | the drawing lands with the word | mechanisms, the default |
| **explanatory** | the drawing completes after the sentence | a number that needs a moment to land, a consequence |

Never show the answer before the question, and never let the visual lag more than about 0.4 s behind the word that names it. A lag reads as a mistake, not as style.

## 7 · Keeping the middle alive

The opening 2 seconds and the last 3 seconds get all the attention, and the middle is where the viewer leaves. Three tools:

1. **A question that evolves.** Every answer produces a smaller question. "The signal takes 67 ms" produces "why 67?", which produces "because the clock is cheap", which produces "so how does it survive?". Write the chain in the beat plan; if a beat answers nothing and asks nothing, it is decoration.
2. **A turn.** Around 40 to 50 % of the runtime, the film changes what the viewer thought was happening ("بس فيه مشكلة"). Without a turn, the middle is a list.
3. **A recap in one sentence.** If a viewer looks up at second 20, one line puts them back: "فاحنا دلوقتي عارفين إن…". It costs 1.5 s and buys back a lost viewer.

## 8 · Stakes

A mechanism becomes a story when something can go wrong. Name the failure: the satellite clock drifts 10 km a day, the wrong code costs a hospital, the number was off by 200. State the failure early, resolve it at the turn. A film with no failure is a definition.

## 9 · The three tests before delivery

1. **Muted test**: watch with the sound off. Can you still follow the mechanism? If not, the drawing is not carrying the explanation, the voice is.
2. **Small-screen test**: watch at 30 % scale on a phone. Every label readable, nothing in the UI bands (`08-arabic-on-screen.md`), no thumb-zone collisions.
3. **Answer test**: after the last frame, can a viewer answer the question the first two seconds asked? If the ending loops back without answering, the loop is a dodge.

## 10 · Where the model critiques landed

Two independent models reviewed these rules (Gemini and ChatGPT, separately, same brief). What was adopted:

- a change does not have to be a new element (section 1);
- a decoding hold is allowed and has a limit (section 1);
- density budget and focal hierarchy, missing before (sections 2 and 5);
- camera moves have grammar (section 4);
- narration and animation have three legitimate relationships (section 6);
- the middle needs a question chain, a turn and a recap (section 7);
- stakes, muted test, answer test (sections 8 and 9).

What was rejected, with the reason:

- "drop the 4 second and 1.5 second rules as cargo cult": they are measured from Arabic reels and they are the owner's own instruction; they stay, with the decoding exception above.
- "the last three seconds should be free": no. The end card is the screenshot and the owner approves it; no new information there is a rule, not a habit.
- "loop endings can feel unfinished": only when they dodge the answer, which is now the answer test.

## 11 · The collisions, resolved

A second round of review found rules that pull against each other. These are the rulings, so no agent has to guess.

| Collision | Ruling |
|---|---|
| the 4 s shot limit vs the 6 s decoding hold | the decoding hold is the exception and it wins, but only with a written reason, only when the voice is dense, and only once or twice in a film |
| the 1.5 s change cadence vs "the photograph is still in a hybrid" | the drawn layer is the change; a hybrid beat is never a static beat |
| "one move per beat" vs "the camera is already moving in the hook" | the hook's move is the beat's one move; it does not also get a push |
| object continuity vs cutting to a close shot of the same object | continuity is identity, angle and treatment. Reframing, pushing and cutting closer are allowed; a different angle of the same object is a new setup and needs a reason |
| subtitles vs the three-voice budget | burned-in captions count as one visual voice. Display text that is part of the drawing (a label, a number) is a label, not a voice. Platform captions you do not control are ignored in the budget but checked in the safe-zone pass |
| "an idea change is the drawing contradicting the voice" vs "never show the answer before the question" | a contradiction is allowed only when the voice has already set the expectation being contradicted. Showing the answer before the question is still forbidden |
| the recap at 40 to 50 % vs the question chain | the recap answers the question that is currently open, in one sentence, and then the turn happens. If the recap restates old ground, cut it |
| the question chain vs the ending | the chain terminates: the last answer closes the opening question. A chain that never terminates is a film with no ending |
| "one focal object" vs a comparison beat | a comparison is a named beat type with two objects and one of them dominant: the one the voice names first. Write it as a comparison, do not let it happen by accident |
| a generated illustration vs "generated images are never evidence" | a clean illustration of an unphotographable thing is allowed and often clearer than a forced photograph. It is labelled an illustration, drawn in the film's own visual language, and never carries a measured claim |
| a turn in every film | a simple fact does not need a reversal. If there is no turn, the beat plan says so and the middle is carried by the question chain alone |
