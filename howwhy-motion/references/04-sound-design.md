# 04 · Sound design: bed, SFX, ducking, mastering

Read this when you place a sound, balance music under a voice, or decide whether a mix is finished. Numbers, not adjectives — they are what lets you check a mix you cannot hear.

## The job of each layer

| Layer | Job | Level (reference) |
|---|---|---|
| Voice | carries the meaning; always the loudest thing | -16 LUFS integrated alone; 10–20 dB over the bed |
| Music bed | keeps energy and covers cuts; never melodic enough to compete | alone -20 LUFS; under voice ≈ -32 LUFS short-term (duck 10–14 dB, default 12) |
| SFX | marks what appears or changes | UI -24 LUFS momentary, peaks ≤ -8 dBFS |
| Transitions | a move that travels far or a scene change | -18 LUFS |
| Impacts | one per big moment, not per cut | -14 LUFS |
| Room tone / air | so gaps do not sound like dropouts | ≈ -32 LUFS |

Master: **-14 LUFS integrated, true peak ≤ -1 dBTP** for Reels/TikTok/YouTube. Loudness range ≤ 8 LU. Limiter doing 0–4 dB; more than 6 dB means something is too hot.

## How many sounds

- Explainer / data story: **1–3 designed cues in the whole video**, plus the ones the mechanism genuinely produces (a tick per second while a clock drifts is content, not decoration).
- Polished product: a cue every 2–3 s.
- Whooshes only for far moves or scene changes.
- Text pops on 20–40 % of texts — the first, the last, the important one. Never every word.
- **One family per video**: same whoosh, same click set, tonal effects in the music's key. A mixed bag of sources sounds cheap.
- No game-UI sounds (`pop`, `ding`, `success`, `coin`) in serious work.
- Silence is a material: 0.25–0.5 s of near-silence before a reveal.

## Alignment (his rule: sound on the appearance)

- The **hit** matters, not the file start: an impact's transient, a whoosh's loudest pass, a riser's landing.
- Put the hit on the first frame the visual is fully visible. Entry sounds may lead by 0–1 frame.
- **Never let sound trail the picture by more than 2 frames (66 ms)** — that is what "out of sync" feels like.
- A riser lands on the reveal; a success chime plays when the result is fully visible, not when it starts appearing.
- At 30 fps a frame is 33.3 ms. Quantize every cue: `t = round(t × 30) / 30`.

## Ducking

- Depth 10–14 dB (12 default), attack 80 ms, hold 300 ms, release 0.4–0.8 s (up to 2 s makes the bed swell only between sentences).
- Better than a deep flat duck: a moderate duck (6–8 dB) plus a **carve** of the voice's own band (weighted 1–4 kHz) — the bed keeps its low end and air and still sounds full.
- Verify: voice-to-music ratio 10–20 dB. Below 8 the words get masked on a phone; above 25 the music sounds switched off.

## Phone speakers

A phone plays almost nothing under ~300 Hz. A sub drop, boom or impact alone on a phone is close to silence, so **land a mid transient on the same hit** (a tick, a short noise burst, a crash) when the moment matters. High-pass everything but the voice at ~40 Hz; if the mix above 300 Hz sits more than 10 LU under the full mix, shelve the bed's lows.

## Building the bed

The bed is composed, not licensed-by-luck. For this format: minimal modern pulse, 88–104 bpm, no vocals, no lead melody, a kick or pulse on the beat, a soft pad, air on top. It must be **beat-mapped to the cut**: choose bpm so that a bar is a whole number of frames (at 96 bpm a beat is 0.625 s = 18.75 frames — round to 0.633 s or pick 100 bpm = 0.6 s = 18 frames).

`scripts/music.py` generates beds procedurally (vibes: `pulse`, `ambient`, `cinematic`) so there is no licensing question and the tempo can be set to the cut.

## Checking a mix you cannot hear

1. `ffmpeg -i final.mp4 -af loudnorm=print_format=json -f null -` → integrated LUFS within ±0.5 of target, true peak ≤ -1 dBTP.
2. `python3 scripts/qa.py final.mp4 --json` → per-window RMS, clipping runs, silent gaps, SFX-vs-voice balance.
3. Look for unexpected silences (< -50 dBFS) and spikes; a spike is usually an impact that is too hot.
4. Compare the SFX bus against the voice bus per section: if SFX is louder anywhere, an effect is covering words.
5. Then a human listens on phone speakers and headphones. The numbers are necessary, not sufficient — say so when you hand the cut over.

## Sound-design test (before the video)

Per the owner's rule, a bed + SFX test under one line of voice goes to him before the picture is built: ~10–15 s, the real bed, the real cues, the real duck, mastered to the delivery target. He approves the sound, then the picture is built to it. Changing the sound later without his OK is a defect.

## Appendix A — the cue-to-event map

This appendix is the **single source** for which cue a film may use and what each one is for. The engine's
full inventory is `scripts/sfx.py` (38 sounds, including the ones this skill bans); the approved palette is
the set named below, and everything else in the engine is out of bounds unless the brief names it. A cue the
engine does not have at all fails `make.py --check`; a cue in the engine but outside this palette passes that
check and still sounds wrong, which is why the palette lives here and not in a checklist.

Approved palette: `reveal`, `hit_soft`, `sweep`, `pulse`, `resolve`, `chime`, `ink`, `transition`, `pop`,
`whoosh`, `slide`, `boom`, `tick`, `riser`, `click`, `zap`, `success`, `error`, `camera`, `magic`.
Banned outright by R14: `pen`, `paper`, `scratch`, `typing` — no pen, marker or typewriter sounds anywhere.

| On screen | Sound |
|---|---|
| a small text or element appears | `pulse` or a soft tick |
| text typed letter by letter | never a typewriter — use one soft tick at the start of the line |
| a big word lands | `hit_soft` |
| the single most important moment (once or twice a film) | a riser into `resolve`, or `chime` |
| a fast transition | `sweep` |
| a calm camera move | `transition` |
| a line being drawn | `ink` at the start of the stroke, never a loop |
| a highlight or selection | `pulse` |
| a lock, a correct answer, a fix | `chime` |
| an error, a wrong belief, a drift | `hit_soft`, or a low `error` tone |
| the ending | `resolve` or a held chord tail |

Density with a voice-over: stay under ~20 onsets per minute; an explainer needs 1–3 designed cues plus the ones the mechanism itself produces.

## Appendix B — levels as numbers

- SFX under a voice: 0.25–0.45 of full scale; with no voice: 0.5–0.8.
- Music under a voice: 0.12–0.2; with no voice: 0.35–0.5.
- Never let music and a loud effect peak at the same instant.
- One SFX family per film; the same whoosh, the same click set, tonal effects in the music's key.
