# 14 · Rule precedence, exceptions, claims and sign-off

Read this before you argue with a rule, and before you call a film finished. It answers the two questions every reviewer asks: *which rule wins when two collide*, and *how do you know the film is actually right*.

## 1 · Precedence when rules collide

Rules in this skill are not equal. From strongest to weakest:

1. **His script, verbatim.** Never cut, rewrite or "improve" his words without his approval. If a rule cannot be satisfied without changing his script, the rule gives way, and you say so.
2. **His stated taste.** A rule in these files is a summary of what he asked for; if a file and his own message disagree, his message wins and the file gets fixed.
3. **Factual correctness.** A wrong number or a wrong unit is never acceptable, whatever the schedule.
4. **Pacing and clarity.** The timing rules exist to protect attention. A measured need to hold longer outranks a nominal limit, with the exception written down (section 2).
5. **Style.** Palette, texture, transition choice, decoration.

## 2 · Controlled exceptions

Any violated rule needs a line in the beat plan:

```
EXCEPTION beat 6: 6.4 s static diagram, breaks R9 (4 s limit).
Reason: decoding beat, five labels, voice dense, viewer must read.
Approved by: <owner or the director role> on <date>.
```

An exception without a written reason is a defect. An exception used to make a shot feel more dynamic is a defect. Two exceptions in a 40 second film is a pattern; check whether the beat plan is wrong.

## 3 · How each rule is verified

| Rule | Verifiable? | How |
|---|---|---|
| script verbatim | yes | diff the script against his message, word for word |
| every number in the ledger | yes | the ledger covers every number in the scene JSON |
| pronunciation of every term | yes, with a listen | native scratch read, word by word against the display script |
| timing (shot length, change cadence) | yes | `make.py --beats` plus the change-point list |
| decoding hold | partly | the reading task is named in the plan; a viewer test is the only real proof |
| density budget | partly | count the layers and the moving layer per beat, not comprehension |
| one focal object | partly | contrast check on the still: one element wins size, colour or motion |
| camera grammar | by review | each move's stated reason sits in the plan; a reviewer agrees or not |
| eye path | partly | one numbered focal marker per beat on the still, plus a contrast check |
| narration sync | yes | word timings from the approved audio against element onset, flag any delta over 0.2 s (0.4 s for a deliberately late reveal) |
| question chain, turn, recap | yes, structurally | they are rows in the beat plan, present or not |
| claim correctness | no, not by the ledger | the ledger proves provenance, not truth. Needs a subject check |
| muted watch, small screen | yes | actually watch it that way |
| comprehension | no | only a cold viewer who has not seen the script can answer |

Rules that cannot be checked mechanically are still rules; they are checked by a person looking, and the check is written down. A rule nobody can check and nobody writes down is decoration, and should be deleted from the skill.

## 4 · Claim hierarchy

Every claim in the film has an epistemic status, recorded in `CLAIMS.md`:

| Status | Meaning | What the visual may imply |
|---|---|---|
| **measured** | a measured value with a source | "this is the number" |
| **derived** | computed from measured values, arithmetic shown | "this follows from the numbers" |
| **modelled** | a model's output or a textbook approximation | "this is the model's answer", never "this is what nature does" |
| **inference** | a reasonable conclusion not directly observed | "this is the best explanation" |
| **analogy** | a comparison used to teach | "this is like that", and the film says so |
| **unknown** | genuinely unsettled | the film says it is unknown |
| **illustrative** | a demo or placeholder value that is not a factual claim | nothing: it belongs in a skill example, never in a film |

An illustrative value is only for the demo scenes in `examples/`. It cannot appear in a film: a real
film has no row whose source is "invented for the demo".

A visual never implies more certainty than its claim's status. A derived number does not get a photograph of a real measurement; an analogy is not drawn in the same visual language as a measurement.

## 5 · Causal storyboard, in the beat plan

Each beat states three things beyond its timing:

- **knows before**: what the viewer already understands entering this beat;
- **new**: the one thing this beat adds;
- **model after**: what the viewer should understand leaving it.

If "new" is empty, the beat is decoration. If "model after" equals "knows before", the beat taught nothing. This is what makes a mechanism feel like a story instead of a list.

## 6 · Runtime allocation (30 to 45 seconds)

| Slice | Share | Job |
|---|---|---|
| hook and question | 0 to 3 s | pose the question in his words, movement already happening |
| initial model | 3 to 10 s | the naive explanation the viewer already has |
| reveal and consequence | 10 to 30 s | the mechanism, its number, and what follows from it |
| turn | 40 to 50 % of runtime | what the viewer thought was happening changes |
| close | last 3 to 5 s | the loop back, then the end card, no new information |

If the film is 45 s and the mechanism is still being introduced at 30 s, the script is too long for the format and that is a conversation with him, not a faster read.

## 7 · Metaphor policy

A metaphor earns its place only when it has all four: what it maps to, where it breaks, the line where the film says so ("زي ما بنقول… بس مش بالظبط"), and a return to the real mechanism before the end. A metaphor with no break point teaches something false.

## 8 · The three reviews before delivery

Nobody signs off their own work alone. Three separate passes, recorded in `critique/`:

1. **Science**: every claim in the ledger checked against its source, uncertainty stated, no visual implying more than the source.
2. **Arabic**: dialect consistent, terminology natural, every term pronounced as an Egyptian says it, the read approved.
3. **Picture**: pacing, density, continuity, sync, the muted watch, the safe zones.

He is the fourth and final approval. The three passes make his review short.

## 9 · Comprehension gate

The only real proof that the film works is a person who has not seen the script. At delivery, ask him one thing: watch it once, then explain the mechanism back in one sentence. If his sentence misses the mechanism, the film taught a mood, not a fact. Record his sentence in `critique/`.

The agent cannot run this test on itself. Saying "I watched it and it is clear" is not the gate.

## 10 · Versions

Script, voice, picture and export are versioned together: `v1`, `v2`. A change to the script after the voice exists means a new voice version and a new sync pass; a change to the picture means a new render and a re-run of the checks. Record which checks were re-run, and never present an old export as the new version.
