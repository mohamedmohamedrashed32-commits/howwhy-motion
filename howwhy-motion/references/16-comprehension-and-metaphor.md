# 16 · Comprehension and metaphor: the two gates that cannot be automated

Read this before the first render of any film, and again before delivery. It exists because
`05-critique-loop.md` measures what a machine can measure, and the two things that decide whether a film
works — did the viewer understand it, and did the picture carry the idea — were left to taste. They are
not taste. Both can be tested with fixed questions and fixed thresholds, and both fail in recognisable ways.

## 1 · The comprehension gate

The gate is a person who has not seen the brief, does not know the topic, and is not the owner. The owner
approves the film; he is not the test, because he already knows what the film is trying to say.

### Procedure (about four minutes, no tools)

1. Phone-sized, sound on, played once, start to finish. No pausing, no rewinding, no commentary.
2. Ask the five questions immediately, in this order, and write the answers down verbatim. Do not
   explain, prompt or correct.
3. At the ten-second mark on a second viewing, pause and ask question 0.

**Question 0 (at 10 s).** What is this film about?
**Q1.** What was being explained? (the subject, in their words)
**Q2.** How does it work? One sentence, the mechanism, including what causes what.
**Q3.** What was the number, and what was it for?
**Q4.** What did the film say people usually get wrong?
**Q5.** What should you remember tomorrow?

### Scoring

| Answer | Pass | Partial | Fail |
|---|---|---|---|
| Q0 | names the subject and the question it asks | names the subject only | wrong subject, or "not sure" |
| Q1 | the subject, correctly | roughly, with a wrong detail | a different subject |
| Q2 | cause and effect in the right order | the right pieces, no causal link | restates the subject, no mechanism |
| Q3 | the number and its purpose | the number only | wrong number, or none |
| Q4 | the wrong belief, correctly | half of it | none |
| Q5 | the takeaway, close to the intended one | a related idea | unrelated |

**The gate passes at four passes and zero fails.** One fail means the film is not done: the beat that
carried that answer is the defect, and it is named in `critique/comprehension.md` with its timestamp.

### Reading the failures

| Failing question | What actually went wrong | The fix |
|---|---|---|
| Q0 | the question was never asked in words, only implied | say the question in the first 1.5 s, or show it as the opening card |
| Q1 | the subject arrived as decoration | the subject needs its own beat with its own name |
| Q2 | the drawing showed the object but not the relation | draw the relation: an arrow with a cause, a before and after, a path |
| Q3 | the number arrived before its purpose | the purpose line comes first, the number second, never the reverse |
| Q4 | the wrong belief was skipped to save time | the wrong belief is the hook; cutting it costs more than it saves |
| Q5 | no restatement at the end | the end card says the takeaway in the same words the film used |

### Record

`critique/comprehension.md`, one block per viewing:

```
viewer: <who, and what they knew beforehand>
date: <date> · version: v<N>
Q0 (10 s): "<verbatim>"
Q1..Q5: "<verbatim>" each, then the score
verdict: pass (4/5, 0 fails) | fail (which question, which beat)
fix: <the change, or "none">
```

Two viewers are better than one when the topic is hard, and the second one must not hear the first one's
answers. A film that passes one viewer and fails another has a beat that only works for someone who
already half-knows the topic: that is the beat to rewrite.

### What this gate is not

It is not a likeability score. A viewer can understand the film and not enjoy it, or enjoy it and learn
nothing. Both are recorded; only comprehension decides whether the film ships.

## 2 · The metaphor rubric

A metaphor is a mapping, not a picture. It carries a mechanism from something the viewer already knows
onto something they do not. When the mapping is incomplete, the viewer builds a wrong model and the film
has taught them something false, which is worse than teaching nothing.

### The mapping test (write it before you animate)

Two columns, and every line must be filled:

| In the known thing (source) | In the subject (target) |
|---|---|
| the pump | the satellite's clock |
| the pipe | the signal path |
| the leak | the clock error |

Rules that follow from the table:

- **Every target has a source, and every source has a target.** A source element with no target is
  decoration: cut it, it costs a second and says nothing.
- **One-to-one.** One source element cannot stand for two targets in the same film.
- **The mapping must be sayable in one sentence** after one watch: "X is like Y because Z". If the
  sentence needs a second sentence, the metaphor is doing too much.
- **The break point is stated.** Every analogy stops being true somewhere, and the film says where
  (`14-verification-and-claims.md`, R34). A metaphor without a break point is a claim with no limits.

### Repair moves, in order of preference

1. **Replace with the mechanism.** If the thing can be drawn as itself — a path, a wave, a container —
   draw it and drop the metaphor. The best explainer metaphor is the mechanism drawn plainly.
2. **Split it.** Two simple metaphors in two beats beat one compound metaphor in one beat.
3. **Anchor it.** Name the mapping on screen for one beat ("the pipe = the signal") and then drop the
   label. Anchoring costs about 0.8 s and saves a confused viewer.

### Patterns that work, and what each cannot carry

| Pattern | Carries well | Cannot carry |
|---|---|---|
| **scale** (zoom out to a city, a planet) | size, distance, how small we are | anything with a direction or a cause |
| **flow** (water, traffic, a queue) | rate, congestion, delay, throughput | precision, or a number that must be exact |
| **container** (a box, a tank, a battery) | capacity, running out, filling up | anything that changes shape |
| **switch** (on, off, a gate) | state, thresholds, decisions | continuous change |
| **lens** (focus, blur, a filter) | what is kept versus discarded | sequence |
| **two rooms** (before and after) | change caused by one variable | more than one variable |

### Red flags

- Two metaphors for the same thing in one film: the viewer keeps the second one and loses the first.
- A metaphor carrying a number ("the tank holds 20,200 litres"): the number is now attached to a fiction.
- A metaphor that needs a label to be understood and the label is missing.
- A metaphor that is prettier than it is informative: it holds the eye and stops the explanation.

### Record

In the beat plan, one line per metaphor: `source → target`, the break point, and which repair move was
used if it was repaired. That line is the check; a beat plan without it fails R38.

## 3 · Why these two are here and not in the loop

The critique loop (`05-critique-loop.md`) measures loudness, frames, holds, sync, safe zones and defect
counts. Those numbers cannot tell you whether a viewer understood the film, and no script can tell you
whether a metaphor maps cleanly. Making them explicit, with fixed questions and fixed thresholds, is the
closest thing to a measurement: the same questions, the same scoring, the same record, every film.
