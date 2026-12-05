#!/usr/bin/env python3
"""Living Motion Maker v2.0
Usage:
  python3 scripts/make.py video.json [--check | --stills | --html] [-o out]
"""
import argparse
import base64
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import wave
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import sfx

FPS = 30
LAYOUTS = {"free", "hub", "steps", "flow", "versus", "split", "focus"}
TYPES = {
    "svg", "scene", "flow", "connector", "meter", "bar",
    "card", "callout", "icon", "number", "word", "bubble", "image", "text"
}
ENTER = {"draw", "rise", "pop", "slam", "drop", "slide_left", "slide_right", "fade", "spin", "swing"}


def decode(path, speed=1.0):
    af = []
    if abs(speed - 1.0) > 0.01:
        # Chain atempo filters if outside [0.5, 2.0]
        s = float(speed)
        while s > 2.0:
            af.append("atempo=2.0")
            s /= 2.0
        while s < 0.5:
            af.append("atempo=0.5")
            s /= 0.5
        af.append(f"atempo={s:.3f}")
    cmd = ["ffmpeg", "-v", "error", "-i", path]
    if af:
        cmd += ["-af", ",".join(af)]
    cmd += ["-f", "f32le", "-ac", "1", "-ar", str(sfx.SR), "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(float)


def attach_audio(p, base):
    """Attach the audio the director imported. This build has no text-to-speech.

    A station carries `voice`: a path to a ready audio file (relative to the scene, or absolute).
    Its duration is measured from that file plus the station's `pause`. A scene with no audio at all
    builds a silent cut from the authored durations, and says so.
    """
    stations = p.get("stations", [])
    silent = 0
    for i, s in enumerate(stations, 1):
        if s.get("voice"):
            vf = os.path.join(base, s["voice"]) if not os.path.isabs(s["voice"]) else s["voice"]
            s["voice"] = vf
            if not os.path.isfile(vf):
                raise SystemExit(
                    f"station {i}: voice file missing: {vf}\n"
                    f"import the clip first: python3 scripts/audio_import.py scene.json --voice {i}=clip.wav\n"
                    "see docs/AUDIO.md"
                )
            pause_after = float(s.get("pause", 0.25))
            s["duration"] = round(len(decode(vf, speed=float(p.get("speed", 1.0)))) / sfx.SR + pause_after, 2)
        elif s.get("say"):
            raise SystemExit(
                f"station {i}: has 'say' text but no 'voice' clip, and this build has no text-to-speech.\n"
                "Record or generate the line with the voice you chose, then import it:\n"
                f"  python3 scripts/audio_import.py scene.json --voice {i}=clip.wav\n"
                "see docs/AUDIO.md"
            )
        else:
            silent += 1
    if stations and silent == len(stations):
        print("no voice attached: building a silent cut from the authored durations", file=sys.stderr)
    return p


def validate(p, base):
    errs = []
    icons_path = os.path.join(ROOT, "assets/icons.json")
    lib = json.load(open(icons_path, encoding="utf-8")) if os.path.isfile(icons_path) else {}
    engine_src = open(os.path.join(ROOT, "scripts/engine.js"), encoding="utf-8").read()
    builtin_icons = set(re.findall(r"^\s+(\w+):\s*'M", engine_src, re.M))
    icons = builtin_icons | set(lib)
    p["lib"] = {}

    if p.get("lang") not in ("ar", "en"):
        errs.append("lang must be 'ar' or 'en'")
    if p.get("format", "9:16") not in ("9:16", "16:9"):
        errs.append("format must be '9:16' or '16:9'")
    p.setdefault("format", "9:16")

    st = p.get("stations") or []
    if not st:
        errs.append("no stations")

    speed = float(p.get("speed", 1.0))

    for i, s in enumerate(st, 1):
        w = f"station {i}"
        lay = s.get("layout", "free")
        s["layout"] = lay
        if lay not in LAYOUTS:
            errs.append(f"{w}: layout must be one of {sorted(LAYOUTS)}")
            continue

        if s.get("voice"):
            vf = os.path.join(base, s["voice"]) if not os.path.isabs(s["voice"]) else s["voice"]
            s["voice"] = vf
            if not os.path.isfile(vf):
                errs.append(f"{w}: voice file missing: {vf}")
                continue
            pause_after = float(s.get("pause", 0.25))
            s["duration"] = round(len(decode(vf, speed=speed)) / sfx.SR + pause_after, 2)

        if s.get("say") and not s.get("voice"):
            print(f"note: {w}: has say text and no voice clip yet; import one before rendering", file=sys.stderr)
        d = float(s.get("duration", 0))
        if d <= 0.5:
            errs.append(f"{w}: duration ({d}s) must be > 0.5s")

        for k, x in enumerate(s.get("items", []), 1):
            n = f"{w} item {k}"
            ty = x.get("type")
            if ty not in TYPES:
                errs.append(f"{n}: bad type '{ty}'")
            if ty == "icon":
                ic = x.get("icon")
                if ic not in icons:
                    errs.append(f"{n}: unknown icon '{ic}' (search: make.py --find word)")
                elif ic in lib:
                    p["lib"][ic] = lib[ic]
            if x.get("enter") and x["enter"] not in ENTER:
                errs.append(f"{n}: enter must be one of {sorted(ENTER)}")
            if x.get("sfx") and x["sfx"] not in sfx.NAMES:
                errs.append(f"{n}: unknown sfx '{x['sfx']}'")
            if x.get("mark") not in (None, "circle", "underline", "cross"):
                errs.append(f"{n}: bad mark '{x.get('mark')}'")
            if ty == "image":
                f = os.path.join(base, x.get("src", ""))
                if not os.path.isfile(f):
                    errs.append(f"{n}: image file missing: {f}")
                else:
                    ext = os.path.splitext(f)[1].lower()
                    mime = {".svg": "svg+xml", ".jpg": "jpeg", ".jpeg": "jpeg",
                            ".webp": "webp", ".png": "png"}.get(ext, "png")
                    x["src"] = f"data:image/{mime};base64," + base64.b64encode(open(f, "rb").read()).decode()

    # R40: the frame has to be full. The structural half runs here so every check sees it; the pixel
    # half needs rendered stills (scripts/frame_density.py --stills). A scene that sets
    # "r40_strict": true is gated here too, which is how CI enforces R40 without a browser.
    try:
        import frame_density as _fd
    except Exception:
        _fd = None
    if _fd is not None:
        strict_r40 = bool(p.get("r40_strict"))
        for row in _fd.scene_metrics(p):
            probs = []
            if row["paths"] < _fd.PATHS_MIN:
                probs.append("station %d: %d drawn path segments (R40 wants %d)"
                             % (row["station"], row["paths"], _fd.PATHS_MIN))
            if row["items"] < _fd.SUPPORTS_MIN:
                probs.append("station %d: %d elements (R40 wants %d)"
                             % (row["station"], row["items"], _fd.SUPPORTS_MIN))
            if row["icons"] > _fd.ICON_MAX:
                probs.append("station %d: %d ready-made icons (R40 allows %d)"
                             % (row["station"], row["icons"], _fd.ICON_MAX))
            for m in probs:
                if strict_r40:
                    errs.append("R40 " + m)
                else:
                    print("note: R40 " + m, file=sys.stderr)

    if errs:
        raise SystemExit("FIX THESE:\n- " + "\n- ".join(errs))


def _rms_env(x, win=0.02):
    w = max(1, int(win * sfx.SR))
    n = len(x) // w
    if n < 1:
        return np.zeros(1)
    e = np.sqrt(np.mean(x[: n * w].reshape(n, w) ** 2, axis=1))
    return e


def _smooth_env(e, attack=0.08, release=0.5, win=0.02):
    a = np.exp(-win / max(attack, 1e-3))
    r = np.exp(-win / max(release, 1e-3))
    out = np.zeros_like(e)
    prev = 0.0
    for i, v in enumerate(e):
        c = a if v > prev else r
        prev = c * prev + (1 - c) * v
        out[i] = prev
    return out


def build_audio(p, events, total, out, master=True):
    """Three buses (voice, sfx, music) with a voice-keyed duck on the bed, then mastering."""
    n = int(total * sfx.SR) + sfx.SR
    voice = np.zeros(n)
    sfxbus = np.zeros(n)
    musicbus = np.zeros(n)
    speed = float(p.get("speed", 1.0))

    def add(bus, y, t, g):
        a = max(0, int(t * sfx.SR))
        y = y[: max(0, len(bus) - a)]
        if len(y):
            bus[a:a + len(y)] += y * g

    voiced = any(s.get("voice") for s in p["stations"])
    sfx_scale = float(p.get("sfx_gain", 0.35 if voiced else 0.9))
    cache = {}
    for e in events:
        nm = e["sfx"]
        if nm not in cache:
            f = os.path.join(ROOT, "assets/sfx", nm + ".wav")
            cache[nm] = decode(f) if os.path.isfile(f) else sfx.make(nm)
        add(sfxbus, cache[nm], e["t"], sfx.GAIN.get(nm, 0.28) * sfx_scale)

    t = 0.0
    for s in p["stations"]:
        if s.get("voice"):
            add(voice, decode(s["voice"], speed=speed), t + 0.08, 1.0)
        t += s["duration"]

    if p.get("music"):
        m = decode(p["music"])
        if len(m) < n:
            m = np.tile(m, int(np.ceil(n / max(len(m), 1))))
        add(musicbus, m, 0, float(p.get("music_gain", 0.12)))

        # Voice-keyed duck: 12 dB down while the voice speaks, 80 ms attack, 500 ms release.
        depth = float(p.get("duck_db", 12.0))
        env = _smooth_env(_rms_env(voice), 0.08, 0.5)
        peak = np.percentile(env[env > 0], 90) if np.any(env > 0) else 1.0
        rel = np.clip(env / max(peak, 1e-6), 0, 1)
        # expand the envelope back to sample rate
        w = max(1, int(0.02 * sfx.SR))
        gdb = -depth * np.repeat(rel, w)[:n]
        if len(gdb) < n:
            gdb = np.pad(gdb, (0, n - len(gdb)))
        musicbus = musicbus * (10 ** (gdb / 20))

    mix = voice + sfxbus + musicbus
    # gentle safety limit; real loudness work happens in master()
    mix = np.tanh(mix * 1.05) / np.tanh(1.05)

    raw = os.path.join(os.path.dirname(out), "_mix_raw.wav")
    with wave.open(raw, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sfx.SR)
        w.writeframes((np.clip(mix, -1, 1) * 32700).astype(np.int16).tobytes())

    if master:
        master_wav(raw, out)
        try:
            os.remove(raw)
        except OSError:
            pass
    else:
        os.replace(raw, out)


def measure_loudness(path):
    """Return {lufs, tp, lra, thresh, offset} from ffmpeg loudnorm's first pass."""
    r = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af",
         "loudnorm=I=-14:TP=-1:LRA=8:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True)
    txt = r.stderr
    i = txt.rfind("{")
    j = txt.rfind("}")
    if i < 0 or j < 0:
        return {}
    try:
        d = json.loads(txt[i:j + 1])
    except Exception:
        return {}
    return {
        "lufs": float(d.get("input_i", -99)),
        "tp": float(d.get("input_tp", 0)),
        "lra": float(d.get("input_lra", 0)),
        "thresh": float(d.get("input_thresh", -99)),
        "offset": float(d.get("target_offset", 0)),
    }


def master_wav(src, dst, target=-14.0, tp=-1.0):
    """Two-pass loudnorm to the delivery target, then encode."""
    m = measure_loudness(src)
    if not m:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, dst], check=True)
        return {}
    af = (f"loudnorm=I={target}:TP={tp}:LRA=8:measured_I={m['lufs']}:measured_TP={m['tp']}:"
          f"measured_LRA={m['lra']}:measured_thresh={m['thresh']}:offset={m['offset']}:linear=true")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", af, "-ar", str(sfx.SR), dst], check=True)
    return measure_loudness(dst)


def contact_sheet(stills, out_png, cols=3):
    if not stills:
        return None
    try:
        subprocess.run(["montage", *stills, "-tile", f"{cols}x", "-geometry", "360x640+8+8",
                        "-background", "#0B1220", out_png], check=True)
        return out_png
    except Exception:
        return None



def launch_browser(pw):
    """Launch Chromium: the bundled build if it is installed, else the system Chrome.

    Playwright's bundled browser is not always downloaded (a fresh clone, a CI runner,
    a server image). The skill only needs a Chromium that can run the render page, so
    fall back to an installed Chrome instead of failing. Set HOWWHY_BROWSER=chrome or
    =chromium to force one.
    """
    import os
    want = os.environ.get("HOWWHY_BROWSER", "").strip().lower()
    order = ["chromium", "chrome"]
    if want in ("chrome", "chromium"):
        order = [want]
    errors = []
    for kind in order:
        try:
            if kind == "chrome":
                return pw.chromium.launch(channel="chrome")
            return pw.chromium.launch()
        except Exception as exc:  # bundled browser missing, no system chrome, etc.
            errors.append(f"{kind}: {exc}")
    raise SystemExit(
        "could not start a browser for the render page:\n  " + "\n  ".join(errors) +
        "\n\nInstall one: `playwright install chromium`, or a system Chrome, "
        "or set HOWWHY_BROWSER=chrome."
    )

def build_html(p, engine_js, include_player=False):
    font_css = []
    for idx, f in enumerate(sorted(glob.glob(os.path.join(ROOT, "assets/fonts/*.ttf")))):
        b64 = base64.b64encode(open(f, "rb").read()).decode()
        weight = 700 if "Bold" in os.path.basename(f) else 400
        font_css.append(
            f"@font-face{{font-family:'BrandArabic';src:url(data:font/ttf;base64,{b64});font-weight:{weight};}}"
        )
    fonts = "\n".join(font_css)
    css = f"""{fonts}
*{{box-sizing:border-box}}
body{{margin:0;background:#090D16;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:100vh;font-family:'BrandArabic','Noto Kufi Arabic','Cairo',sans-serif;color:#fff}}
svg{{display:block;font-family:'BrandArabic','Noto Kufi Arabic','Cairo','Poppins',sans-serif;max-width:100%;height:auto}}
"""
    if not include_player:
        return f"<meta charset=utf-8><style>{css}</style><svg id=s></svg><script>{engine_js}</script>"

    payload = json.dumps(p, ensure_ascii=False)
    player_ui = """
<div style="width:min(440px,95vw);aspect-ratio:9/16;border-radius:20px;overflow:hidden;box-shadow:0 24px 60px rgba(0,0,0,.6);border:1px solid rgba(255,255,255,.12)">
  <svg id="s" style="width:100%;height:100%"></svg>
</div>
<div style="width:min(440px,95vw);margin-top:12px;display:flex;gap:10px;align-items:center;background:#131B2E;padding:10px 14px;border-radius:14px">
  <button id="playBtn" style="background:#FF6B1A;color:#fff;border:0;border-radius:10px;padding:8px 16px;font-weight:700;cursor:pointer">تشغيل / إيقاف</button>
  <input id="scrub" type="range" min="0" max="100" step="0.01" value="0" style="flex:1;accent-color:#FF6B1A">
  <span id="timeLbl" style="font-size:13px;font-variant-numeric:tabular-nums;min-width:72px;text-align:center">0.0s</span>
</div>
<script>
const DATA = """ + payload + """;
const info = setup(DATA);
const scrub = document.getElementById('scrub');
const timeLbl = document.getElementById('timeLbl');
const playBtn = document.getElementById('playBtn');
scrub.max = info.total;
let playing = true, cur = 0, last = performance.now();
function tick(now) {
  const dt = (now - last) / 1000;
  last = now;
  if (playing) {
    cur += dt;
    if (cur > info.total) cur = 0;
    scrub.value = cur;
  }
  render(cur);
  timeLbl.textContent = cur.toFixed(1) + 's / ' + info.total.toFixed(1) + 's';
  requestAnimationFrame(tick);
}
playBtn.onclick = () => { playing = !playing; };
scrub.oninput = () => { playing = false; cur = parseFloat(scrub.value); render(cur); };
requestAnimationFrame(tick);
</script>
"""
    return f"<!doctype html><html lang='{p.get('lang','ar')}'><meta charset=utf-8><title>Motion Preview</title><style>{css}</style>{player_ui}"


def main():
    a = argparse.ArgumentParser()
    a.add_argument("json", nargs="?")
    a.add_argument("--find")
    a.add_argument("-o", default="out")
    a.add_argument("--check", action="store_true")
    a.add_argument("--stills", action="store_true")
    a.add_argument("--html", action="store_true", help="Export interactive preview.html")
    a.add_argument("--beats", action="store_true", help="Print the second-by-second beat map")
    a.add_argument("--contact", action="store_true", help="Contact sheet of the stills")
    a = a.parse_args()

    if a.find:
        lib = json.load(open(os.path.join(ROOT, "assets/icons.json"), encoding="utf-8"))
        print(" ".join(k for k in lib if a.find.lower() in k))
        return

    if not a.json:
        raise SystemExit("Provide a JSON script path or --find <keyword>")

    p = json.load(open(a.json, encoding="utf-8"))
    base = os.path.dirname(os.path.abspath(a.json))
    if p.get("music"):
        p["music"] = os.path.join(base, p["music"])

    if not (a.check or a.html or a.stills or a.beats or a.contact):
        attach_audio(p, base)
    validate(p, base)
    if a.check:
        print("OK")
        return

    if a.beats:
        t = 0.0
        print(f"{'#':>2}  {'in':>6}  {'dur':>5}  {'bg':<7}  voice / first words")
        for i, s in enumerate(p["stations"], 1):
            say = (s.get("say") or "").strip().replace("\n", " ")
            v = os.path.basename(s.get("voice") or "")
            label = v if v else (say[:38] + ("…" if len(say) > 38 else ""))
            print(f"{i:>2}  {t:>6.2f}  {s['duration']:>5.2f}  {str(s.get('bg') or 'board'):<7}  {label}")
            t += s["duration"]
        print(f"total {t:.2f}s  ({len(p['stations'])} stations)")
        return

    os.makedirs(a.o, exist_ok=True)
    if a.contact:
        files = sorted(glob.glob(os.path.join(a.o, "still_*.png")))
        if not files:
            raise SystemExit("no stills in " + a.o)
        print("sheet ->", contact_sheet(files, os.path.join(a.o, "contact.png")))
        return
    engine_js = open(os.path.join(ROOT, "scripts/engine.js"), encoding="utf-8").read()

    if a.html:
        out_html = os.path.join(a.o, "preview.html")
        open(out_html, "w", encoding="utf-8").write(build_html(p, engine_js, include_player=True))
        print(f"preview -> {out_html}")
        return

    from playwright.sync_api import sync_playwright
    html = build_html(p, engine_js, include_player=False)
    W, H = (1920, 1080) if p["format"] == "16:9" else (1080, 1920)
    with sync_playwright() as pw:
        b = launch_browser(pw)
        pg = b.new_page(viewport={"width": W, "height": H})
        errors = []
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.set_content(html)
        pg.evaluate("document.fonts.ready")
        info = pg.evaluate("p => setup(p)", p)
        total = info["total"]
        if errors:
            raise SystemExit(errors[0])

        def shot(t, **kw):
            pg.evaluate("t => render(t)", t)
            return pg.screenshot(**kw)

        if a.stills:
            # Shoot the composed frame, not the exit fade: two thirds into the station, where the
            # title, the drawing and the supporting elements are all on screen. A still taken at the
            # station's tail measures the transition and reports a sparse frame the viewer never sits on.
            t = 0
            times = []
            for s in p["stations"]:
                times.append(t + s["duration"] * 0.66)
                t += s["duration"]
            times.append(max(0.1, total - 0.2))
            for i, x in enumerate(times, 1):
                shot(x, path=os.path.join(a.o, f"still_{i:02}.png"))
            files = sorted(glob.glob(os.path.join(a.o, "still_*.png")))
            sheet = contact_sheet(files, os.path.join(a.o, "contact.png"))
            print("stills in", a.o, "| sheet:", sheet)
            b.close()
            return

        wav = os.path.join(a.o, "audio.wav")
        build_audio(p, info["events"], total, wav)
        mp4 = os.path.join(a.o, "video.mp4")
        ff = subprocess.Popen(
            ["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-i", "-", "-i", wav,
             "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", mp4],
            stdin=subprocess.PIPE
        )
        for n in range(int(total * FPS)):
            ff.stdin.write(shot(n / FPS, type="jpeg", quality=92))
        ff.stdin.close()
        if ff.wait():
            raise SystemExit("ffmpeg failed")
        b.close()
        print(f"{mp4}  {total:.1f}s")


if __name__ == "__main__":
    main()
