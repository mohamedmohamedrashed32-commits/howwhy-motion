# 15 · How long a film should be

Read this when the script exists and you are deciding how many seconds it gets, or when someone asks why 30 to 45 and not 60.

## 1 · The evidence

**The measurement.** A 2025 reanalysis of 48 geoscience education videos posted on TikTok (Sapiens Global, `sapiensglobal.org/sgij/en/article/view/3`) reports:

| Measure | Value |
|---|---|
| median duration | 54.96 s |
| average share of the video watched | 41.73 % |
| completion rate | 18.46 % |
| association between duration and retention | negative, rho = −0.473 (adjusted p < 0.001) |
| association between duration and completion | negative, rho = −0.390 (adjusted p = 0.011) |

It is observational, one account, one subject area, and it does not establish causation. Read it with four limits, which a second review of this file raised and which are correct:

1. **The share-watched figure is a ratio, so it shrinks with length by construction.** A 50 s film watched for 22 s scores 44 %; a 35 s film watched for 18 s scores 51 %, while delivering *four seconds less* attention. Never use share-watched alone to argue for shorter films.
2. **The data sit above the range this policy targets.** The median is 55 s, so a negative correlation across roughly 30 to 90 s does not prove that 35 s beats 45 s.
3. **Length is confounded with difficulty.** Harder topics run longer and lose casual viewers earlier, so cutting a hard film shorter can strip the scaffolding that was holding people.
4. **Distribution bias.** A feed tests a performing film on colder audiences, which depresses its completion relative to a short film that never left its warm niche.

So the study is **weak corroboration, not the foundation**. The foundation is: his own rule (30 to 45 s, fast), the craft arithmetic (a change every ~1.5 s, so a 35 s film is about 14 beats and can carry a question, a mechanism, one number and a turn), and the fact that a shorter film needs a denser payoff rather than a thinner one.

**The craft measurement.** Measured Arabic reels change something every ~1.5 s and hold a still beat for 0.5 to 2.5 s (`01-directing-craft.md` appendix A). A film's usable information is therefore roughly its length divided by 1.5 to 3 seconds per idea.

**The format.** Vertical short-form feeds surface films under a minute; anything longer competes with content the viewer did not choose to commit to.

## 2 · The policy

| Length | Verdict |
|---|---|
| under 25 s | too short to carry a mechanism plus a number plus a turn. Only for a teaser or a single-fact film |
| **30 to 45 s** | **the working range.** 35 s is the default target |
| 45 to 50 s | allowed only when the topic needs a second number or a proof, and only with his approval written in the brief |
| over 50 s | not this format. Split it into two films or cut the script |

**Default: 35 seconds**, inside his 30 to 45 second band. It is the shortest length that still holds the four parts, not the longest that still fits. Long enough for a question, a mechanism, one number and a turn; short enough that a viewer who watches 42 % of it still reaches the payoff. The reasoning is arithmetic, not taste: if attention is a shrinking share of runtime, every second you add is a second most viewers will not see, and the seconds they do see are diluted by the ones they skip.

**The 30 second floor** exists because below it the film cannot show a mechanism *and* land a number *and* turn. **The 45 second ceiling** exists because the reference set shows retention falling with length, and past 45 seconds the added explanation is competing with the end of the viewer's patience.

## 3 · Choosing the length for a real script

1. Count the spoken words.
2. Render a scratch read of the real script with the real voice and measure it: `ffprobe` on each clip, summed with the pauses. The measured read is the length. `length ≈ words / wps + pauses` is a plan, not a length, and the pace band (2.6 to 3.0 words per second for brisk Egyptian Arabic) is a planning figure to be checked against your own voice, not a constant.
3. **Never convert a rate percentage into a duration saving.** Speech rate is not linear in duration. Measured on one real build (Arabic, nine sentences, 98 words, edge-tts): 0.538 s per word at +8% and 0.473 s per word at +35%, while scaling by the rate percentages predicted 0.410 s per word, 13 % optimistic. The 27-point rate increase bought 12 % off the duration, not 24 %. So "speed it up 35 % and it will fit" is not a plan, and any length worked out from a rate ratio is an optimistic guess.
4. The number in the plan is therefore a range with its uncertainty stated ("الهدف ٣٥ ثانية، والمدى ٣٢–٣٨"), and the number the film is built to is the measured sum.
5. If the measured total lands inside 30 to 45 s, that is the length. If it lands over 45, do not speed the voice past 1.20×; cut 20 % of the words or split the film, and get the cut approved. Re-measure after the cut: fewer words change the read, so they change the total, and the change is not proportional either.
6. If it lands under 25 s, check whether a mechanism is missing. A 20 second film usually means the script explained nothing.

## 4 · Exceptions, with their conditions

| Case | Length | Condition |
|---|---|---|
| a proof film (two numbers that must be compared) | up to 50 s | his approval in the brief; the second number is load-bearing, not decoration |
| a teaser for a longer film | 15 to 25 s | it promises, it does not explain; no number that needs a mechanism |
| a topic he explicitly wants at 60 s | 60 s | the film must then be built in two movements, each with its own hook, because nobody watches a 60 second film as one unit |

## 5 · What to do with the length once chosen

- It sets the beat count: roughly `length / 2.5` beats, each 1.5 to 4 s (`02-beat-plan.md`).
- It sets the word budget (`02-beat-plan.md` section 4).
- It sets the sound budget: under ~20 cue onsets per minute with a voice (`04-sound-design.md`).
- It sets the expectation for the end card: 3 to 5 s, inside the total, not added to it.

## 6 · How to settle it on his own channel

The default is a reasoned starting point, and his analytics outrank this file. A clean test, when he wants one: 12 to 16 uploads, matched topic difficulty, half cut to 32 to 38 s and half allowed to reach their natural length inside 45 to 50 s, same cadence in both. Decide on **absolute average watch time in seconds**, **the 3-second hold rate**, **the retention slope between second 10 and second 30**, and **saves plus shares per 1,000 views**, not on completion percentage, which is a ratio and will always favour the shorter cut. If the longer cut holds more absolute attention and more saves without losing more than five points at the 30 second mark, the default moves and this file records the new number with its date.

## 7 · What the numbers do not say

They do not say 35 s will beat 55 s for these films, because no one has measured this audience. They say the association is negative and consistent with craft experience. So the policy is a default with a reason, not a law: if his own analytics later show a different optimum for his audience, that measurement replaces this one, and this file gets updated with the number and the date.
