# Audio: import a read, never synthesise one

This build has **no text-to-speech**. Nothing here calls a voice provider, and nothing here needs
an account, a key or a network connection to make a voice.

You choose the voice, you record or generate the read with whatever tool you trust, and you hand the
clips to the build. The owner's current pick is **Google Gemini's Puck**, and the voice step in `SKILL.md`
(R19) points there; a provider that is banned stays banned, and this build never calls one itself. The build measures them and everything downstream is timed from that measurement.

## The contract

| Field | Who writes it | What it means |
|---|---|---|
| `say` | the script pass | the final narration, word for word. Never synthesised by this build. |
| `voice` | you, through `audio_import.py` | path to a ready clip for that station, relative to the scene file or absolute |
| `pause` | the beat plan | silence added after the clip, default 0.25 s |
| `duration` | the build, measured | `clip / speed + pause`, measured with ffmpeg. Never authored by hand, never converted from a rate percentage. |

`duration` is the only thing the animation trusts. Every item's `at`, every camera keyframe and the
cue list are in seconds from the station's start, so re-importing a different read re-times the film
without touching a single drawing instruction.

## Importing

```bash
# one clip per station, in station order
python3 scripts/audio_import.py scene.json --voice 1=lines/01.wav --voice 2=lines/02.wav

# or a folder of clips named after the station number: 1.wav, 2.wav, 3.wav ...
python3 scripts/audio_import.py scene.json --dir lines/

# measure what is already attached, change nothing
python3 scripts/audio_import.py scene.json --report
```

The script prints the measured table and writes `voice` and `duration` back into the scene:

```
 #  clip                              read  pause  station
 1  01.wav                            4.21   0.25     4.46
 2  02.wav                            3.30   0.25     3.55
total 8.01s over 2 stations
```

Accepted formats: `.wav` (best), `.mp3`, `.m4a`, `.flac`, `.ogg`, `.opus`. Mono, 24 kHz or better,
peaks below −1 dBTP. Importing a 48 kHz stereo file works; it is resampled on the way in.

## If your provider gives you one long file

Split it per line first, because each station is timed by its own clip:

```bash
ffmpeg -i full.wav -ss 0    -to 4.5  lines/01.wav
ffmpeg -i full.wav -ss 4.5  -to 8.0  lines/02.wav
```

Keep the splits on the real boundaries of the read, not on estimates, and leave 80 ms of air at each
end so no word is clipped. Then import as above and check the measured total against the length band
(`references/15-length-policy.md`) before building anything.

## What the build does with a missing clip

- `make.py scene.json --check` validates structure, and prints a note for any station that has `say`
  text but no clip yet. It does not fail: a script is drafted before a voice exists.
- `make.py scene.json -o out` (a render) refuses a station that has `say` and no `voice`, and tells
  you the import command for that station. A scene with no audio at all renders a silent cut from
  the authored durations and says so on stderr.

## Why it works this way

The voice is the spine of the film: the picture is drawn against it, and a read that arrives later
must not force a re-draw. Measuring on import keeps one source of truth for timing, keeps the build
free of provider accounts and keys, and lets you change voice without touching the scene.
