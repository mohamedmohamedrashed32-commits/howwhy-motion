# What is proven, and what is not

This file exists because the repository makes a large claim — that an AI agent can pick the skill up and
produce a good film without being told twice — and a claim that size needs an honest status, not a slogan.

## Status as of 5 Dec 2026

**Not yet validated on a finished film.** No film has been made end to end with this version and judged by
anyone. What exists is:

| Proven | How |
|---|---|
| The three example scenes parse, and the engine renders them | `make.py --check` on all three, and `--stills` produces the images in `docs/img/` |
| A frame is reproducible | the engine is a pure function of time, so the same scene gives the same frame |
| Arabic shapes correctly in the browser | visible in `docs/img/contact-sheet.png`; Chrome's text engine does the shaping |
| The checkers work | `claims_check.py` and `camera_audit.py` were run against a scene built to break the rules, and each finding fired |
| The pipeline runs without a Playwright browser | it fell back to a system Chrome and rendered |

| Not proven | Why it matters |
|---|---|
| that a film made with the skill is good | this is the whole claim, and it needs finished films and a viewer |
| that the rules are sufficient | rules are a summary of one director's taste, not a complete theory of explainers |
| that the timing numbers transfer to his audience | the pacing figures come from other people's films; his own analytics have not been measured |
| that the comprehension gate passes on real work | the gate is written and unused; the first three films are its test |

## What the demo scenes are, and are not

`examples/` holds three structural demos: one English card, one Arabic three-beat explainer, one director
example. They exist to exercise every item type and to give a reader something to run. They are **not**
films the owner approved, and their numbers are invented (`examples/CLAIMS.md` marks them illustrative).

They also carry visible flaws, and that is useful: in `docs/img/contact-sheet.png` the first beat has a
caption sitting on top of a crossed-out element, and the second beat clips a label at the left edge. Those
are exactly the failures the rules exist to catch, left in place because they are honest demo material.

## What would count as evidence

A short, falsifiable programme, run on real films:

1. **Three films end to end**, each through the full pipeline and the critique loop, with the defect count
   per version recorded.
2. **The comprehension gate on each**, with a viewer who has not seen the brief: the five answers and the
   score in `critique/comprehension.md`. Three films passing four-of-five with zero fails is the minimum.
3. **The owner's verdict**, which is the only approval that counts, recorded in one sentence per film.
4. **The length test** in `references/15-length-policy.md` §6, once there are 12 to 16 uploads to compare:
   absolute watch time, three-second hold, retention slope, saves and shares, never completion percentage.
5. **The camera thresholds recalibrated** on those films: 1.6× and 600 px/s are craft defaults, and the
   first two real films are where they get measured.

Until then, the honest sentence about this repository is: a carefully written playbook with a working
engine and working checkers, whose quality claim is a hypothesis under test.

## How to update this file

When a film is finished, add it to a table here with the date, the comprehension score, the defect counts
per version, and the owner's one sentence. If a claim above stops being true, change the claim, not the
evidence.
