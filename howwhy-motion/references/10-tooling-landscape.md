# 10 · Tooling landscape: what to use, and when

Read this before adding a dependency, or when the built-in engine cannot do something.

The default is the bundled engine: SVG drawn frame by frame, rendered by headless Chrome, muxed by ffmpeg. It is deterministic, has no licence to check, and produces a frame that is a pure function of time. Everything below is a considered alternative, not an upgrade by default.

## Renderers (HTML/SVG/React → MP4)

| Tool | What it is | Verdict for this studio |
|---|---|---|
| **built-in engine** (`make.py` + `engine.js`) | SVG + keyframes, Chrome seek per frame, ffmpeg mux, numpy mix | **Default.** Zero install beyond playwright + ffmpeg, full control of the drawing, one JSON per film |
| **vawe** (`@vawe/cli`) | one HTML page in, one deterministic mp4 out; seeks in Chrome, mixes `<audio>` offline | The closest open alternative. Use it if a film needs real HTML/CSS/Web Animations or three.js. Adds npm + its own conventions |
| **HyperFrames** (HeyGen, Apache-2.0) | HTML/CSS/JS → deterministic MP4, CLI + agent skills + an editor app | Good if a human will also edit the timeline, or if you want its catalog of components. Heavier |
| **Revideo** (midrender) | TypeScript scene API, headless renderer, Motion Canvas lineage | Strong for generator-heavy work (particles, loops, data-driven scenes). TypeScript project, not a JSON scene |
| **Remotion** | React components as video; the ecosystem the owner's repo is built on | Excellent if the film is React-shaped and someone will use the Studio preview. Commercial licence above a small team size — check before shipping |
| **VideoFlow / Motion Canvas** | JSON/TS composition, GLSL effects, transitions | Useful catalogs of transitions and effects to steal *ideas* from |

Rule: one renderer per film. Do not mix a Remotion scene into an engine film.

## Drawing and motion libraries (use inside whatever renderer)

| Library | What it gives you | When it earns its place |
|---|---|---|
| **perfect-freehand** (MIT) | pressure-shaped strokes from a point list; a real hand-drawn pen | when a frame must look genuinely hand-drawn rather than "a stroke with round caps" |
| **rough.js** (MIT) | sketchy rectangles, circles, hatching | quick whiteboard objects; beware it reads as a *style*, not as a drawing |
| **GSAP** (+ DrawSVG, MorphSVG) | timelines, path drawing, path morphing | path **morphing** between two shapes, which the built-in engine cannot do; DrawSVG duplicates what dash-offset already does |
| **anime.js** (MIT) | small animation engine, timeline, springs | if you want spring/stagger helpers without GSAP's licence terms |
| **mojs / theatre.js** | motion toolbelt / visual keyframe editor | theatre.js only if a human will tune keyframes by hand |
| **@remotion/paths**, `getPointAtLength` | path sampling | driving a marker along a path, or hand-drawing a stroke point by point |

## Arabic-specific

| Tool | What it fixes | When |
|---|---|---|
| **harakah** (`harakah-fixer`) | per-letter splitting that breaks joins (adds ZWJ), direction, letter-spacing, fonts, digits; verifies against a real render | when a film animates letters or uses a template that splits text |
| **veyra-core** `splitText` | script-aware splitting, kashida on ranked connections, RTL-safe | when kinetic type is the main event |
| **arabic-motion-graphics-skill** | an agent skill with measured Arabic reel pacing, RTL rules, transitions, structures | a knowledge source to cite; its numbers are already merged into `01`/`03`/`08` |
| **Google Fonts Arabic families** | Cairo, Tajawal, IBM Plex Sans Arabic, Readex Pro, Alexandria, Changa, Lalezar, El Messiri, Amiri, Reem Kufi | choosing a display face that is not Noto Kufi |

## Audio

| Tool | Use |
|---|---|
| bundled `sfx.py` | the studio palette: reveal, hit_soft, sweep, pulse, resolve, chime, ink, transition |
| bundled `music.py` | procedural beds (pulse / ambient / cinematic), tempo locked to the frame rate, no licence |
| ffmpeg `loudnorm`, `alimiter` | mastering to −14 LUFS / −1 dBTP, and true-peak safety |
| `qa.py` | the measured check: loudness, peaks, clipping, gaps, frozen stretches |

## Judging a new library

Before adding one, answer in writing: what does it do that the engine cannot; what is its licence; how many dependencies does it drag in; does it render deterministically; can it run offline in the render page. If any answer is bad, draw it yourself.

## Attribution

Adapted ideas and code patterns come from: motalim-ai/motion-starter-kit (MIT) — reference-video analysis, SFX mapping, Arabic typography rules, the one-round-of-questions pattern; FavioVazquez/showtime (docs) — pacing and sound-design numbers; sudadom/arabic-motion-graphics-skill — measured Arabic reel pacing and RTL rules; 20cuts.com — the review scorecard. Keep this list current; it is how the studio stays honest.

## Appendix · tools found in the field

Checked while writing this skill. Each entry says what it is for, because a tool with no job is a liability.

| Tool | Job | Notes |
|---|---|---|
| **whisperX** (`m-bain/whisperX`) | word-level timestamps from the finished voice | turns a read into the timing table the beat plan needs; better than eyeballing waveform peaks |
| **Multilingual-Word-Aligner** (`MLSpeech`) | forced alignment without a large model | lighter alternative when whisperX is too heavy |
| **ctc-forced-aligner** (`B-Lounes`) | Arabic-friendly CTC alignment | for Arabic audio where whisper's timings drift |
| **av-drift-detector** (`AlexHayton`) | measures audio-video drift across a file | the slow drift that per-beat checks miss |
| **gruut** (`rhasspy/gruut`) | grapheme to phoneme | for building a pronunciation dictionary rather than guessing spellings |
| **Habibi-TTS** (`SWivid`) and **SILMA TTS** | Arabic speech models | options when a generic voice mangles Egyptian Arabic; check licence and quality on the actual script |
| **Google's Universal Safe Zones for YouTube** (services.google.com PDF) | the platform's own safe-zone reference | check it when the UI changes rather than trusting an old template |
| **safezonetemplates.com / Quelta / FramePad** | free 1080×1920 safe-zone overlays | drop one over a still to check placement, do not design by it |

Two more that already existed in this skill and now have a stated job: `analyze.py` for the reference pass, and `qa.py` for checks 1 and 2 above.

## Appendix 2 · legibility and evidence checks

| Tool | Job | Notes |
|---|---|---|
| **Fonttik** (`electronicarts/fonttik`, BSD-3) | scans an image or video and flags text that is too small for the resolution or too low-contrast against its background | the closest thing to a machine check for "is the Arabic label readable on a phone". C++ console tool; run it on a rendered still or the finished file |
| **CCAe** (`ThePacielloGroup/CCAe`) and the WCAG contrast checkers | contrast ratio between two colours | use on the palette itself before a film is built, not after |
| **open SFX kits** (`rse/soundfx`, `arnofaure/free-sfx`, and similar) | extra effect material | check the licence per file before it goes in a film; the bundled `sfx.py` palette avoids the question entirely |

## Appendix 3 · what the platform data says about length

A reanalysis of 48 geoscience education videos on TikTok (Sapiens Global, 2025, `sapiensglobal.org/sgij/en/article/view/3`) reports a median duration of 55 s, an average of 41.7 % of the video watched, and 18.5 % completion, with duration inversely associated with retention (rho = -0.473). It is observational, one account, and it does not prove causation, so do not quote it as a rule. It is useful as a calibration: on a science short of that length, roughly four in ten seconds are watched and fewer than one viewer in five reaches the end. That is the arithmetic behind the owner's 30 to 45 second rule, and the reason a film must be worth watching twice rather than merely long enough to explain everything.

## Appendix 4 · Sound libraries

**The rule that governs this whole appendix: the drawing is the film.** The engine, the hand-drawn SVG and the voice stay the base. These libraries are support: a bed when the procedural one is not good enough, an effect the palette lacks, a mixing tool. A film whose visuals came out of a library instead of the board is off-brand, whatever the licence says.

The bundled `music.py` and `sfx.py` exist so that no licence question blocks a film. Reach for an outside library only when the bundled sound is measurably wrong for the beat, and record the file, the source and the licence in the project's `assets/SOURCES.md`.

| Source | What it gives | Licence and conditions | When to use |
|---|---|---|---|
| **Pixabay audio** (pixabay.com) | beds, whooshes, pops, ambience, a large SFX catalogue | Pixabay Content License. Free for commercial use, no attribution required. It does not allow redistributing the sound as a standalone file, and it does not allow using a recognisable person or brand. Check the summary page before each download | a bed or effect the palette cannot synthesise |
| **Free Music Archive** (freemusicarchive.org) | independent music, per-track Creative Commons | **per track**, not per site: some are CC BY, some CC BY-NC, some no-derivatives. NC is not usable on a monetised channel. Read the licence line on the track page | a real instrument bed when a procedural one sounds synthetic |
| **Creative Commons "Legal Music for Videos"** (creativecommons.org/legalmusicforvideos) | the explanation of which CC licences are safe for monetised video | reference, not a catalogue | when a licence line is ambiguous |
| **YouTube Audio Library** | free beds and effects for a YouTube channel | usable on YouTube; terms for other platforms are not the same. Check before posting the same film to TikTok | a YouTube-only film |
| **Open SFX kits** (`rse/soundfx`, `arnofaure/free-sfx` and similar) | raw effects | licence varies per file | never, unless the licence is stated per file |

**Mixing and measurement** are not libraries: ffmpeg (`loudnorm`, `alimiter`, `loudnorm` two-pass), the bundled `qa.py`, and the −14 LUFS / −1 dBTP target in `04-sound-design.md`. That chain is what makes an outside bed sit under an Arabic voice without masking it.

**Arabic-safe music**: there is no such thing as an "Arabic-safe" licence, only a licence that allows monetised use. What matters musically is that the bed has no vocal and no strong melodic hook in the same register as the narration, or the voice fights it. Check the track, not the genre.

## Appendix 5 · Graphics libraries

Same rule: the drawn engine is primary. A library earns its place only when it does something SVG keyframes cannot, and when its licence survives a monetised channel.

| Library | Job | Licence (checked 5 Dec 2026) | Condition of use |
|---|---|---|---|
| **perfect-freehand** | pressure-shaped pen strokes from a point list | MIT | a frame that must look genuinely hand-drawn rather than a round-capped stroke |
| **rough.js** | sketchy rectangles, circles, hatching | MIT | quick board objects; it reads as a style, so use it for one element, never the whole frame |
| **anime.js** | small animation engine with timelines and springs | MIT | only if a beat needs spring or stagger maths the engine lacks |
| **GSAP** (+ DrawSVG, MorphSVG) | path drawing, path **morphing**, timelines | free for most uses under GSAP's own licence; the plugins have their own terms. Check the current licence page | morphing between two shapes, which the engine cannot do. Read the licence before shipping |
| **tsparticles** | particle systems (dust, sparks, starfields) | MIT | a background field that would take a day to draw by hand. Never on top of text |
| **dotlottie-web** (`lottiefiles`) | plays Lottie/dotLottie files | MIT | only for an asset that already exists as Lottie. Do not author the film's main motion in Lottie, it breaks the frame-is-a-function-of-time rule |
| **d3-graphviz** | lays out and animates graphs from DOT | MIT | a real graph or state diagram whose layout must be correct |
| **ApexCharts** | charts | open source with **premium features behind a licence key** | avoid unless the free tier covers the chart; a plain SVG bar chart drawn by the engine is usually better on brand |
| **Google Fonts variable fonts** | Arabic faces with weight and width axes | SIL Open Font License for the Noto families used here | animating weight or width as an emphasis device, which is cheaper than a second typeface |

**What is deliberately not on this list**: icon packs and illustration sets. The channel's visual identity is its own drawing; a stock icon reads as stock the moment it appears next to a hand-drawn element. If an icon is needed, draw it in the board's line weight.

**Text and Arabic**: the Arabic handling that matters is in `08-arabic-on-screen.md` and `12-pronunciation.md`, plus `harakah` and `veyra-core` from Appendix 1. A typography library will not fix a script that splits letters.

## Appendix 6 · The determinism test, applied to the list above

A renderer that seeks frame by frame needs `frame = R(scene, t)`. A library that computes `frame_n = U(frame_{n-1}, dt)` is a different machine: it carries state, so a re-render from a different starting point, a dropped frame, or a parallel worker produces a different picture. That single test re-sorts the graphics list:

| Library | Verdict under the determinism test |
|---|---|
| **perfect-freehand** | keep. It is a geometry generator: points in, outline out, no state |
| **rough.js** | keep, and **seed it**. Unseeded, it redraws different scribbles every render. Seed once per element and cache the path |
| **anime.js** | demote. Its playback model is stateful. Use it only to *generate* values offline, then bake them into keyframes the engine evaluates. Never let it drive the render |
| **GSAP** | keep conditionally, for path morphing, and read its licence before shipping. It is not MIT, and the plugins have their own terms. Bake the result or seek the timeline deterministically, never let it free-run |
| **tsparticles** | **removed from the core stack.** A particle system is a simulation with its own clock and random source. If particles are needed, generate the positions as a function of `t` in the engine, or bake a deterministic field once |
| **dotlottie-web** | conditional. A player has lifecycle and async asset loading. Acceptable for a small asset that is preloaded and seeked, never for the film's main motion |
| **d3-graphviz** | preprocessing, not frame loop. Layout depends on asynchronous WASM and browser text metrics. Compute the layout once, export the coordinates, draw them with the engine |
| **ApexCharts** | avoid. Chart machinery plus premium licensing, for something a bar chart drawn by hand does better on brand |
| **Google Fonts variable Arabic** | keep, with care: changing width changes glyph advance and line breaking. Test the frame where the axis moves |
| **Fonttik** | QA, not a dependency. It checks a rendered frame; it does not render |

Three additions the same review argued for, with their licences checked where possible:

| Tool | Job | Licence |
|---|---|---|
| **harfbuzzjs** (`harfbuzz/harfbuzzjs`) | real Arabic shaping and glyph positioning when the browser's own shaping is not enough, and for measuring text before layout | MIT (verified 5 Dec 2026) |
| **Paper.js** (`paperjs/paper.js`) | vector geometry: offsetting, boolean operations, refining hand-drawn paths | its repository shows "Other"; read the licence file before shipping |
| **OpenBone** | 2D character animation (bones) | not verified; check the repository and licence before it goes anywhere near a film |

The rule that survives all of this: a dependency is allowed only if a test corpus of five fixed scenes renders byte-identical twice, in a different order, on a cold start. If it cannot pass that, it is a preprocessing tool or it is out.
