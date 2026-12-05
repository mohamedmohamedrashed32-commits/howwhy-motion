# 08 · Arabic on screen

Read this the first time you put Arabic in a frame, and again before every delivery. Every rule below came from a real bug in a real render.

## Shaping: never split a word into letters

Arabic letters connect. Put each letter in its own element and the browser draws each one in its isolated form — the word falls apart. This is the single most common way an Arabic motion video looks broken.

- Animate **words** or **lines**, not letters.
- If a letter-level effect is essential (a typewriter, a wipe), draw the whole word and reveal it with a mask: `clip-path: inset(-20% 0 -20% X%)` moving from right to left. The negative vertical inset protects dots and diacritics from being clipped.
- Splitting a sentence into words is fine (karioke highlighting): one span per word, real spaces between them.
- If you must animate parts of a word at different sizes, keep the parts adjacent — each starts where the previous ended — and never scale a part around its own centre: the joins overlap and detach. The simple answer is to scale the whole word.
- A zero-width joiner (U+200D) after each letter keeps the joined form when a per-letter split is unavoidable; that is what the `harakah` fixer automates (see `10-tooling-landscape.md`).

## Spacing and width

- **Never** `letter-spacing` on Arabic: it breaks the joins.
- To stretch a word, use kashida (tatweel, U+0640) between letters that connect forward — never after ا د ذ ر ز و ة ء — or scale the whole word horizontally.

## Direction

- `dir="rtl"` and `lang="ar"` on every Arabic text container.
- Reading order is right to left: entrances come from the right, exits leave to the left; wipes, pushes and progress bars travel right → left.
- Mirror the whole layout: timelines, arrows, step order, numbered lists (number on the right, label to its left).
- Latin inside Arabic (brand names, `km/s`, `ms`) must be isolated: `<bdi>` or `unicode-bidi: isolate`. Without it, punctuation jumps to the wrong end.
- A trailing Arabic question mark or full stop renders at the left end of the line. Check it in a still.

## Height, clipping and collisions

- Line-height ≥ 1.35 for Arabic; the ascenders, dots and diacritics exceed the Latin box.
- Leave headroom inside any `overflow: hidden` or mask, top and bottom.
- Two large lines stacked: keep at least 1.3 × font-size between their centres, or the hamzas and dots collide.

## Fonts

- Use a font that actually contains Arabic. Check a still for empty boxes (□) — that is a missing glyph, not a rendering glitch.
- Never rely on a Latin font falling back to a system Arabic font: the result differs per machine.
- Bundled with this skill: Noto Kufi Arabic (Regular/Bold) and Noto Sans Arabic Bold. For a heavier display face, Google Fonts has Cairo, Tajawal, IBM Plex Sans Arabic, Readex Pro, Alexandria, Changa, Lalezar, El Messiri, Amiri, Reem Kufi, Aref Ruqaa.
- Load the font and wait before the first frame (`document.fonts.ready` in the render page).

## Digits

- Choose Western (1 2 3) or Arabic-Indic (١ ٢ ٣) once and keep it for the whole film. Western digits are easier to read at small sizes on a phone; ask if the owner has a preference.
- Never mix them in one frame.
- A number and its unit stay together; never let a line break between them.

## Numbers, units and equations

- Recompute every number you put on screen. A science channel loses authority on one wrong figure.
- If you round, round consistently or use "≈". (`0.067 s × 300,000 km/s` is 20,100 km; the true flight time for 20,200 km is 0.0673 s.)
- Units in Latin (`km`, `ms`, `µs/day`) are fine inside an Arabic frame; isolate them, and keep them small and secondary.

## Why the browser shapes Arabic, and when that stops being true

The engine renders SVG in Chrome, and Chrome shapes Arabic correctly inside SVG `<text>`: it joins the
letters, applies the font's contextual forms, and handles the bidi order, provided the text is in one text
node. That is why this skill can draw Arabic in SVG at all.

It stops being true the moment the renderer changes. Server-side SVG libraries (librsvg, resvg, cairosvg,
most PDF exporters) draw the characters you give them in the order you give them, with no shaping: you get
disconnected letters, or letters in the wrong order, or both. So:

- keep the renderer a browser, or
- if you must leave the browser, shape the text first with HarfBuzz (`harfbuzzjs` in JS, `uharfbuzz` in
  Python) and feed the shaped glyph run to the SVG as paths, or
- as a last resort, split into per-letter `<text>` nodes with a zero-width joiner after each letter, which is
  what the `harakah` fixer automates (`10-tooling-landscape.md`).

A film that reads correctly in the preview and wrong in the exported MP4 is almost always this: a different
renderer, or text split across nodes.

## Safe zones (9:16, 1080×1920)

- Top 250 px: platform header and search. Bottom 380 px: caption, handle, buttons. Right ~120 px on Reels/TikTok: the like/comment/share column.
- Keep text and focal elements inside x 80–900, y 250–1540.
- Captions sit around y 1700 only if they are the only thing there, and they must not cover the subject.
- With an RTL layout the eye lands on the right, which is exactly where the platform puts its buttons: keep the rightmost 120 px free of meaning.

## Speed

Arabic reads slower than it is heard. Hold each line for at least `0.3 s per word + 0.6 s`, and never animate text faster than it can be read.

## Which numbers, and where they came from

Two different overlays are easy to confuse. They answer different questions.

**Shorts interface** (the numbers used above): top 250 px, bottom 380 px, right ~120 px, keep content in x 80–900 and y 250–1540. These protect against the caption, the handle, the action column and the search header. Measured from the Shorts player and the Arabic motion skill's reference set.

**YouTube's own universal ad safe zones** (verified 5 Dec 2026, from Google's "Universal Video Ad Safe Zones" document at services.google.com/fh/files/misc/universalsafezones-youtube.pdf, vertical 1080×1920 example): top 288 px, left 48 px, right 192 px, bottom 672 px. These protect against ad overlays, CTAs and buy buttons, and the bottom band is much larger than the Shorts interface band.

When the two disagree, the stricter one wins for anything that must be read: today that means the ad safe zone's bottom 672 px if the film may ever run as an ad, and the Shorts band otherwise. Check the platform's current document when the UI changes rather than trusting either list forever.
