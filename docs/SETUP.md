# Setup

Two minutes, one machine. Nothing here needs a GPU, a cloud account or a paid service.

## What you need

| Piece | Version checked | Why | If it is missing |
|---|---|---|---|
| Python | 3.10.12 | everything runs on it | `make.py` needs 3.9 or newer |
| ffmpeg | 8.1.3 | mux the audio, measure the cut | `apt install ffmpeg`, `brew install ffmpeg` |
| numpy | 2.2.6 | sound synthesis, QA maths | `pip install -r requirements.txt` |
| pillow | 12.3.0 | contact sheets, reference analysis | same |
| a Chromium | any current | renders the frames | bundled Playwright browser, or a system Chrome |
| fonts | in `assets/fonts` | Arabic display and body text | nothing to install, they ship here |

`requirements.txt` pins the versions these examples were checked with. There is no lockfile because there
are no transitive dependencies that matter: numpy and pillow are the whole tree.

## Install

```bash
python3 -m pip install -r requirements.txt
# optional, only if you do not have a system Chrome:
python3 -m playwright install chromium
```

The renderer looks for Playwright's bundled Chromium first and falls back to an installed Chrome, so a
server with Chrome and no Playwright browser still renders. Force one with
`HOWWHY_BROWSER=chrome` or `HOWWHY_BROWSER=chromium`.

## Check the install without rendering anything

```bash
python3 scripts/make.py examples/en.json --check      # structure, assets, fonts, timing
python3 scripts/camera_audit.py examples/ar.json       # camera findings per beat
python3 scripts/claims_check.py examples/ar.json       # every number against examples/CLAIMS.md
```

All three run without a browser, without a network and in under a second. That is exactly what CI runs
(`.github/workflows/check.yml`) on every push.

## Render something

```bash
python3 scripts/make.py examples/ar.json --stills -o out/ar      # key frames + contact sheet
python3 scripts/make.py examples/ar.json --html -o out/ar        # interactive preview
python3 scripts/make.py examples/ar.json -o out/ar               # MP4 (Chrome + ffmpeg)
```

A render uses the audio you imported with `scripts/audio_import.py`, and measures the cut from it
([AUDIO.md](AUDIO.md)). The build never synthesises a voice and never touches the network.

## Server notes

- No display is needed; Chrome runs headless.
- Fonts are loaded from `assets/fonts` by the render page, so a bare container does not need system fonts
  for Arabic to shape correctly.
- `qa.py` shells out to ffmpeg and ffprobe; both must be on `PATH`.
