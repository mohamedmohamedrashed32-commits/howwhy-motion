# 12 · Pronunciation: making every word come out right

Read this before the voice is recorded or generated, on every project. If a word is wrong, everything built on top of that audio is wrong, and the animation is built on top of the audio.

## 1 · Two texts, always

Every narration line carries three fields:

```json
{ "spoken": "مية وخمسين كيلومتر فوق سطح الأرض",
  "display": "150 km فوق سطح الأرض",
  "notes": "«مية» مش «مئة»: كلام مصري" }
```

- **spoken** is what the voice says. It is Arabic words, spelled the way an Egyptian says them, with no raw symbols.
- **display** is what appears on screen. It can carry Latin terms, digits, units and symbols.
- **notes** is metadata for the human: dialect choices, stress, exceptions. The voice never reads it.

They are never assumed to be the same string. A script that has only one field will be read wrong.

## 2 · Never let the voice guess

A text-to-speech voice or a reader decides three things on its own unless you stop it: whether an English word is spoken in English or spelled in Arabic, whether a digit string is a number or a series, and where a symbol is read literally. Take all three decisions yourself.

- Never leave a Latin term inside an Arabic sentence and hope. Write it the way it should sound.
- Never leave a digit string for the voice to interpret. Write the number in words.
- Never send `-`, `/`, `^2`, `µ`, `%`, `°`, `±` or `π` to a voice. Write the relationship in words.

## 3 · Acronyms and Latin terms

Write the spoken form in Arabic letters, and keep the Latin form on screen. The approved readings:

| On screen | Spoken |
|---|---|
| URL | يو آر إل |
| AI | إيه آي |
| API | إيه بي آي |
| USB | يو إس بي |
| CPU | سي بي يو |
| RAM | رام |
| 5G | الجيل الخامس (preferred in narration), or فايف جي |
| Wi-Fi | واي فاي |
| NASA | ناسا (a word, not letters) |
| ESA | إيسا |
| JPL | جي بي إل |
| km/s | كيلومتر في الثانية |
| m/s² | متر في الثانية تربيع |
| GHz | جيجاهيرتز |
| nm | نانومتر |
| µs | ميكروثانية |
| ms | مللي ثانية |
| % | في المية |
| ° | درجة |
| ± | زائد أو ناقص |
| π | باي |

Rules behind the table:

1. **Initialisms are said as letters, acronyms are said as words.** API and URL are letters; NASA and ESA are words. Do not apply one rule to both.
2. **Never space or hyphen the letters** (`A P I`, `A-P-I`). It breaks the voice and it looks wrong on screen.
3. **Never invent an Arabic spelling** for a term before checking how Egyptians actually say it. If you are unsure, say the full Arabic term instead of the abbreviation: a full term is always safe, an invented reading is not.
4. **Do not translate an established abbreviation just to dodge pronunciation.** Keep it on screen, and translate its meaning only when the viewer needs the meaning.
5. **One approved reading per term per film**, recorded in the project's `pronunciation.json`. The voice provider does not get to choose.

## 4 · Numbers

- **Write the number in words in the spoken field.** `150` is not a narration string.
- **Egyptian words, not MSA book-words.** Egyptians say ميتين, تلتمية, ألفين. Write what he would say.
- **Group by what the number means.** 150 km is "مية وخمسين كيلومتر", not "واحد خمسة صفر…".
- **Decimals are a warning sign.** `0.4 seconds` should not be read as a decimal at all: it is 400 milliseconds, "أربعمية مللي ثانية". Convert to a human unit before you write the line. If a decimal is genuinely needed, use فاصلة: "تسعة فاصلة تمانية".
- **Years are years**: 2026 is "سنة ألفين وستة وعشرين", not "ألفين وستة وعشرين" alone when it could be a count.
- **Ranges are relationships**: "من عشرين لتلاتين كيلومتر", not "عشرين شرطة ثلاثين".
- **Zero and leading zeros**: never left to the voice. `0.067` is never "صفر فاصلة صفر ستة سبعة" in a science explainer.
- **Do not fake precision.** If the script rounds, the voice says the rounded value, and the screen shows the same rounded value.

## 5 · Units and formulas

- Spell the unit in words in the spoken field, every time: كيلومتر، ثانية، ميكروثانية، كيلومتر في الثانية، متر في الثانية تربيع.
- One unit convention per film. Do not mix "كم" and "كيلومتر" in the same narration.
- A formula is a spoken sentence: "السرعة تساوي المسافة على الزمن" and the screen shows `v = d / t`.
- A multiplication is "في" or "ضرب", a division is "على", a power is "تربيع" or "تكعيب", a square root is "جذر".

## 6 · Arabic that needs a vowel mark

Arabic without diacritics is not a pronunciation instruction. Put a vowel mark on any word whose reading changes the meaning, and on technical words the voice will flatten:

| Word | With marks | Why |
|---|---|---|
| مدار | مَدَار | orbit, not a place you turn around |
| تردد | تَرَدُّد | frequency |
| إزاحة | إِزَاحَة | displacement |
| قياس | قِيَاس | measurement |
| جاذبية | جَاذِبِيَّة | gravity |
| انحراف | اِنْحِرَاف | deviation |

Keep a `pronunciation.json` in the project with every approved reading, so the next film reuses it instead of re-deciding.

## 7 · Register, sentence length, breath

The narration is **Egyptian Arabic**, and that is a decision, not a default:

- **Verbs and connectives are Egyptian**: إزاي، ليه، عشان، مش، بيحصل، دلوقتي، كده، برضه، خلّي بالك، يعني، طبعًا.
- **Technical nouns stay as Egyptians say them**, even when the written form looks formal: الأقمار الصناعية، الإشارة، المستقبِل، التردد، المدار.
- **Never mix registers inside one film.** One formal MSA sentence in an otherwise colloquial script sounds like a mistake, and a TTS voice will read the MSA sentence with a different rhythm.
- **Quoted formal text is the exception**: a law, a definition, a textbook line. Say it is quoted, and keep it short.
- **Sentence length**: aim for 8 to 12 words, and never more than 16 without a breath. Arabic scientific phrasing runs longer than the English equivalent, so a 45 second script in Arabic carries fewer ideas than the same length in English. Budget for that before writing.
- **One idea per sentence.** A sentence with two clauses and a number is a sentence the viewer has to re-listen to.
- **Breath**: a comma is a hint, not a pause. Write short sentences and let the pauses fall between them; do not rely on punctuation to make a voice breathe.
- **The read must sound like him**, not like a news bulletin. If the scratch read sounds formal, the script is the problem, not the voice.

## 8 · Verify the read before you animate

Never build on unverified audio.

1. Lock the **spoken** script and freeze it. A later wording change means a new audio version and a new sync pass, not a quiet edit.
2. Generate a scratch read (or record him) at the real speed.
3. Listen at 1× and check every item in the list: acronyms, numbers, units, dates, names, and any word that could carry two readings. Write the result in the project's `critique/voice.md` as a list of words, pass or fail.
4. Compare the read against the display script word by word. If the voice says a number differently from what is on screen, the film is wrong even if the audio is fine.
5. Only then build the drawing on the timings from this audio. If a word boundary is off by more than a fifth of a second, re-time the beat, do not stretch the voice.

If you need word-level timings, use a forced aligner rather than guessing from waveform peaks (see `10-tooling-landscape.md`).

## 9 · Forbidden

- Letter-spacing to force pronunciation.
- All-caps Latin strings in the spoken field.
- Latin transliteration dropped into an Arabic sentence as a shortcut.
- Raw mathematical notation, slashes, carets, degree signs or Greek letters in the spoken field.
- Ellipses used as a pause instruction.
- Invisible direction marks as an improvised fix.
- Arabic-Indic numerals used as a pronunciation hack.
- Changing the spoken wording after the audio was approved, without re-recording and re-syncing.

## Which voice, and how the dictionary reaches it

This build has **no voice of its own**: it makes no call to a voice provider and needs no key. You pick the
voice (the owner's current pick among the voices he auditioned, Puck as the base), generate or record the read
outside the build, and import the clips:

```bash
python3 scripts/audio_import.py scene.json --voice 1=lines/01.wav --voice 2=lines/02.wav
```

`scripts/make.py` never synthesises a line. A station that carries `say` text and no `voice` clip stops the
render and prints the import command for that station. The full contract is in
[docs/AUDIO.md](../../docs/AUDIO.md).

That matters for pronunciation because the control a provider gives you varies: some take IPA or SSML, some
take text and nothing else. You control the read by controlling the text, which is why the pronunciation
dictionary is a text transform and not a phoneme file:

1. `templates/pronunciation.json` holds, per line, the **spoken form** (what the voice is given) and the
   **display form** (what appears on screen). They are allowed to differ, and often must: `٠.٠٦٧ ثانية` is
   spoken "سبعة وستين مللي ثانية".
2. Numbers, units, acronyms and Latin words are rewritten in the spoken form using Arabic letters that the
   voice reads unambiguously, or kept in Latin if the voice handles them cleanly (it usually does for tech
   terms, and usually does not for bare digits in Arabic).
3. A different voice changes the rewrite rules, not the dictionary's structure. If the voice accepts SSML or
   phonemes, the same two columns still describe the job, and the extra control goes in the spoken form.

The check is unchanged: generate the read, listen to it, and record what you heard in the pronunciation file
before anything is timed to it (R29).
