# 06 · Real images, drawn images, and the decision between them

Read this when the subject exists in the world (a planet, a satellite, a chip, a device, a place) rather than being an abstract mechanism.

## 1 · The decision, in three questions

Ask them in this order and stop at the first yes.

1. **Does the viewer have to believe this thing exists and looks like this?** A planet, a real satellite, a chip die, a place, a person, a historical object. Photograph it. A cartoon Jupiter in a film about the solar system is a miss, and the owner has said so.
2. **Is the geometry the explanation?** Orbits, signal timing, clock drift, sphere intersection, a street map, a pipeline, a waveform. Draw it. You cannot photograph a mechanism you need to control to the tenth of a second.
3. **Is it both?** A real antenna that must feed a drawn wavefront; a real satellite whose labelled parts explain the signal path; a real chip with drawn signal lanes. This is the hybrid case, and it has its own rules (section 3).

If the answer to all three is no, the beat is abstract: draw it.

**Never let a photograph carry an explanation it cannot show.** A photo of a satellite explains nothing about orbits. A drawing of an orbit explains nothing about what the hardware looks like. Pick the mode that does the job of the beat, not the mode that matches the noun.

## 2 · What kind of image is it

Classify every image in the project's `assets/SOURCES.md` as one of these. They are not interchangeable, and the viewer must never be misled about which one they are looking at.

| Class | What it is | Allowed to claim |
|---|---|---|
| **Documentary** | a real photograph of the actual thing (NASA/JPL, ESA, a photo you took) | "this is what it looks like" |
| **Official rendering** | the agency's or maker's own render of the real object | "this is what it looks like", and say it is a render if the beat is technical |
| **Scientific visualisation** | data rendered as an image (a map, a spectrum, a simulation) | "this is the measurement" |
| **Illustration (drawn)** | your drawing | "this is how it works" |
| **Generated** | an AI-generated image | "this is an illustration", never evidence |

**Generated images are for what cannot be photographed**: a cutaway of an imaginary device, an abstract field, a scene from the deep past. They are never used for real hardware, a real planet, a real person or a real place, because a generated satellite has impossible connectors and a generated chip has the wrong layout, and a viewer who knows the subject will spot it. Record the model, the prompt and the date in `SOURCES.md`.

## 3 · Mixing a photograph with drawing

Mixing is allowed when the two modes do different jobs, and forbidden when they do the same job.

| Allowed | Why it works |
|---|---|
| a real planet with a drawn orbit arc over it | photo = identity, drawing = motion |
| a real satellite with drawn signal cones leaving it | photo = the hardware, drawing = the invisible field |
| a real chip die with drawn lanes and labels on the die | photo = the physical object, drawing = the wiring |
| a real map with a drawn route | photo = the place, drawing = the path |

| Forbidden | Why it fails |
|---|---|
| a photo of a phone next to a drawing of a phone | two versions of one thing, the eye compares and loses |
| a photo with a drawn duplicate of its own subject | same |
| a photo used as background wallpaper behind dense text | nothing reads, and the image becomes noise |
| two photographs and a drawing fighting in one frame | three focal points is two too many |

When you mix, exactly one layer moves and the other is still. The photograph never moves inside a hybrid beat; the drawn layer animates over it.

## 4 · What makes an image read as cheap stock

Not resolution. These:

- glowing circuit boards, anonymous labs, handshakes, generic satellite clip art, a stock "space" gradient;
- a stock composition that could illustrate ten unrelated videos;
- flat frontal lighting and a sterile background;
- an image that does not match the narration's specific claim (a generic rocket for a specific satellite).

What reads as authored: a crop chosen for this beat, the focal detail filling the frame, the palette matched, and one drawn mark that ties the image to the sentence.

## 5 · Treatment

Apply at most **two** treatments per image. Three or more and it looks like a filter, which is the same failure as stock.

- **Crop to the beat**: the part the sentence is about fills the frame. Crop from the original, not from a thumbnail.
- **Match the palette**: slight desaturation and navy-tinted shadows, or a single warm accent kept. Pick one of the two.
- **Mask or cut out**: a circular mask when it sits on the board, a soft edge, never a hard rectangle floating in white.
- **One drawn mark**: a navy line, an arc, a label plate. One, not three.
- **Labels over an image go on a plate**: a solid navy chip with white Arabic text, placed off the subject's face or focal detail. Free text over a photograph is unreadable at phone size.
- **Radius by role**: cards and insets 16–24 px; full-bleed images 0; evidence insets 8–16 px. There is no universal radius.
- **Resolution**: at least 2× the on-screen pixel size of the *crop*, not of the original file.
- **Scale cue**: any real object whose size matters carries a scale reference (a bar, a familiar object, a known dimension). A planet photo with no scale teaches nothing about size.

## 6 · Continuity

An object keeps its crop, orientation and colour treatment across beats unless a beat explicitly reframes it. If a satellite appears in beat 3 and beat 7, it is the same satellite, at the same angle, unless the film says otherwise. One transformation per object per film: it does not drift into a diagram, back into a photo, and into a drawing again.

## 7 · Provenance

Every image: URL, author, licence, download date, class (section 2). Download into `assets/` so the film renders offline and the file cannot change under you. Never hotlink. If no licensed image exists for the exact thing, draw it rather than scraping something unlicensed.

## 8 · Image items in the engine

```json
{ "type": "image", "src": "assets/jupiter.jpg", "width": 620, "height": 620,
  "radius": 310, "fit": "cover", "at": 0.4, "kf": [{"t":0.4,"scale":0.96},{"t":3,"scale":1.06}],
  "sfx": "reveal" }
```

`fit: cover` crops to fill; `radius` masks to a circle when it equals half the size. Keep images inside the safe band, and never let one carry text you cannot read at 1080 px wide.
