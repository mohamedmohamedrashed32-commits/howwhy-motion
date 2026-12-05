# 02 · The beat plan: plan every second, then build

Read this first, every project. Nothing gets built before this file exists.

## 1. Why per second

The owner's rule is literal: **plan each second before you execute**. A scene built from a paragraph of narration produces a slideshow, because the builder only knows "something about timing" and fills it with cards. A scene built from a second-by-second table cannot: each second has an owner, a focal point and a change.

The table is also the only cheap place to fix rhythm. Moving a beat by 0.4 s in a table costs nothing; moving it after a render costs a re-render and your trust.

## 2. The table

One row per beat. A beat is a single visual idea, 1.5–4 s long. Fill every column; an empty column is a decision you have not made.

| # | in | dur | voice (exact line or fragment) | on screen (focal point) | what moves (frame by frame) | camera | sound | note |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.00 | 2.2 | "فاكر إن موبايلك بيبعت إشارة…" | hand-drawn phone, upward dashed arrow | arrow draws 0.3→1.4 s, satellite fades in | hold, 4 % push | `ink` on the arrow | hook: the wrong belief |
| 2 | 2.20 | 1.8 | "…الحقيقة إن القمر ميعرفش إنك موجود!" | same frame, crimson cross slams the arrow | cross draws 0.2 s, arrow dims to 28 % | punch to 1.06 | `hit_soft` on the cross | debunk |
| … | | | | | | | | |

Rules for filling it:

- **One focal point per row.** If the row needs two, split the row.
- **Every row has a change.** A row with no motion is a still, and stills belong only to the one deliberate held beat.
- **Voice column carries the exact words**, not a paraphrase. This is what syncs the drawing to speech later.
- **Sound column names the cue and the frame it lands on**, not "some sfx".
- **Camera column says whether the camera moves**, because a camera move is a change and counts toward the 2–4 s rhythm.


## 2b. The second table: what the viewer learns

Timing is half the plan. The other half is what changes in the viewer's head. One row per beat, alongside the timing table:

| # | knows before | new (the one thing) | model after | claim # | exception |
|---|---|---|---|---|---|
| 1 | a battery "stores electricity" | it stores chemical energy and turns it back into current on demand | charge is not a tank of electrons waiting to be poured out | - | - |
| 2 | … | … | … | 1 | beat 6: 6.4 s decoding hold |

- **new** empty means the beat is decoration. Delete it or give it a job.
- **model after** equal to **knows before** means the beat taught nothing.
- **claim #** points at the row in `CLAIMS.md` (`14-verification-and-claims.md`).
- **exception** carries the written reason for any broken rule.

**If a beat teaches through a metaphor, the plan carries the mapping table (R38).** Two columns, what each
element of the known thing stands for in the subject, every source with a target and every target with a
source, plus the sentence that states where the analogy stops being true. A mapping written after the
animation is a description of what got drawn, not a plan, and a source element with no target is decoration
that costs a second and says nothing. `16-comprehension-and-metaphor.md` §2 has the worked mapping.

## 3. Rhythm check before you build

Run these over the finished table:

1. Total duration inside 30–45 s (or the approved length).
2. Longest row ≤ 4 s; the sum of any two consecutive rows with no change ≤ 4 s.
3. At least one held beat of 1–2 s on the key message.
4. No three consecutive rows with the same length.
5. The hook answers "what is this about" inside 1.5 s.
6. The last row resolves and holds ≥ 1.2 s after the final word.
7. Every number the voice says has its own row where it is visible and readable for ≥ 1.2 s.

## 4. Word budget

`words ≈ duration × wps × 0.85`, with wps measured from the delivered voice clips (Egyptian Arabic brisk ≈ 2.6–3.0, a planning band, not a constant). Measure the delivered clips; do not derive wps from a rate percentage, because speech rate is not linear in duration. If the script is longer than the budget, do not speed the voice past 1.20× — cut words, and get the cut approved.

## 5. Scene JSON (the format the engine eats)

```jsonc
{
  "lang": "ar",                  // ar | en
  "format": "9:16",              // 9:16 | 9:16 only: the format this skill is for
  "speed": 1.0,                  // atempo applied to voice clips; stay 0.95–1.20
  "sfx_gain": 0.35,
  "music": "audio/bed.wav",      // null = no bed (only if the brief says so)
  "music_gain": 0.10,
  "show_captions": false,        // short-form: use explicit per-beat captions instead
  "end_pullback": false,         // never zoom out to the whole canvas at the end
  "colors": { "orange": "#FF6B1A" },
  "stations": [
    {
      "id": "hook",
      "bg": "board",             // board | navy | #hex
      "duration": 4.0,
      "voice": "audio/L1.wav",   // measured; overrides duration
      "pause": 0.25,             // silence after the line
      "camera": { "zoom": 1.04, "x": 0, "y": -20, "kf": [{"t":0,"zoom":1.0},{"t":4,"zoom":1.08}] },
      "items": [
        {
          "type": "svg",         // svg | scene | flow | connector | meter | card | callout | icon | number | image | text | word | bubble
          "at": 0.3,             // seconds into the station
          "x": 0, "y": -120,
          "paths": [{"d": "M…", "stroke": "navy", "fill": "#EFF6FF", "width": 6, "delay": 0.2, "dur": 0.7}],
          "kf": [{"t": 1.2, "x": 0, "y": -120}, {"t": 3.4, "x": 40, "y": -150, "scale": 1.1}],
          "exit": 3.8,           // fade out at this time (station-relative)
          "dimAt": 2.6,          // rack focus: recede to 28 % when the next idea arrives
          "sfx": "ink"
        }
      ],
      "captions": [{"at": 0.1, "end": 2.0, "text": "موبايلك مش بيبعت للقمر"}]
    }
  ]
}
```

### Item types worth knowing

| type | use | key fields |
|---|---|---|
| `svg` / `scene` | the main tool: custom multi-path drawing | `paths[]` with `delay`/`dur`, `scale`, `kf` |
| `flow` | causal arrow with a travelling pulse | `from`, `to`, `bendX/Y`, `pulse` |
| `meter` | bar that fills | `value`, `label`, `color` |
| `number` | count-up | `from`, `to`, `prefix`, `suffix`, `label` |
| `card` | labelled panel (use sparingly) | `title`, `text`, `color` |
| `image` | treated real photo | `src`, `width`, `height`, `radius`, `fit` |
| `text` | a bare label with control | `text`, `fontSize`, `color`, `anchor`, `maxWidth` |
| `mark` | hand-drawn circle / cross / underline over an item | `mark: circle \| cross \| underline` |

### Timing vocabulary

- `at` — when the item starts entering (station-relative, seconds). This is your voice sync.
- `kf` — continuous motion keyframes after entry: `t`, `x`, `y`, `scale`, `rotate`, `opacity`. Interpolated with ease-in-out. This is what makes drawing feel alive rather than "appear then freeze".
- `dimAt` — the moment this item recedes because the next idea owns the eye.
- `exit` — fade out; keep exits 60–80 % of the entrance.
- `sfx` — a sound on arrival; the engine aligns it to the arrival frame.

## 6. Worked example (short)

Script line: "قمر واحد يحطك على سطح كورة. قمر تاني يضيقها لدايرة. قمر تالت يحصر مكانك في نقطتين."

| # | in | dur | voice | on screen | what moves | camera | sound |
|---|---|---|---|---|---|---|---|
| 1 | 0.0 | 2.0 | "قمر واحد يحطك على سطح كورة" | satellite A + translucent sphere | sphere outline draws 0.2→1.1 s, fill 1.2→1.6 s | hold | `reveal` |
| 2 | 2.0 | 2.0 | "قمر تاني يضيقها لدايرة" | satellite B + sphere B | B enters 0.1 s, intersection ring draws 0.7→1.5 s | push 1.03 | `pulse` on the ring |
| 3 | 4.0 | 2.2 | "قمر تالت يحصر مكانك في نقطتين" | satellite C + two candidate dots | C enters, ring collapses to two dots 0.9→1.7 s, one dot turns orange | push 1.05 | `chime` on the collapse |

Three rows, three focal points, every second owned.
