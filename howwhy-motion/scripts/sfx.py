"""Studio-grade synthesized SFX engine (zero-dependency, warm cinematic palette).
Any WAV file placed at assets/sfx/<name>.wav overrides the synthesized sound."""
import numpy as np

SR = 44100


def _t(d):
    return np.arange(int(SR * d)) / SR


def _sweep(f):
    return np.sin(2 * np.pi * np.cumsum(f) / SR)


def _lp_noise(n, cutoff_passes=8, seed=1):
    x = np.random.default_rng(seed).uniform(-1, 1, n)
    k = np.ones(cutoff_passes) / cutoff_passes
    return np.convolve(x, k, "same")


def _env_ad(t, attack=0.01, decay=8.0):
    a = np.minimum(1.0, t / max(attack, 1e-4))
    return a * np.exp(-decay * t)


def make(name):
    # --- Studio / Cinematic Palette (Preferred) ---
    if name == "reveal":
        # Warm harmonic pad swell + soft bell transient
        t = _t(0.75)
        freqs = (261.63, 329.63, 392.00, 523.25)  # Cmaj7
        y = sum(np.sin(2 * np.pi * f * t) * (0.45 / (i + 1)) for i, f in enumerate(freqs))
        y *= _env_ad(t, attack=0.03, decay=4.2)
    elif name == "hit_soft":
        # Controlled sub-bass cinematic thud (never harsh)
        t = _t(0.45)
        y = _sweep(105 * np.exp(-9 * t) + 42) * _env_ad(t, attack=0.005, decay=8.5)
    elif name == "sweep":
        # Restrained airy transition whoosh
        t = _t(0.55)
        n1 = _lp_noise(len(t), 18, seed=7)
        n2 = _lp_noise(len(t), 6, seed=11) * 0.35
        env = np.sin(np.pi * t / 0.55) ** 1.8
        y = (n1 + n2) * env * 1.4
    elif name == "pulse":
        # Soft UI / node activation marimba-like ping
        t = _t(0.28)
        y = (np.sin(2 * np.pi * 587.33 * t) + 0.35 * np.sin(2 * np.pi * 1174.66 * t)) * _env_ad(t, 0.004, 14.0)
    elif name == "resolve":
        # Clean two-note fifth resolution (G4 -> D5)
        t = _t(0.65)
        g4 = np.sin(2 * np.pi * 392.0 * t) * _env_ad(t, 0.01, 6.0)
        t2 = np.clip(t - 0.11, 0, None)
        d5 = np.sin(2 * np.pi * 587.33 * t2) * (t >= 0.11) * _env_ad(t2, 0.01, 4.5)
        y = 0.55 * g4 + 0.75 * d5
    elif name == "chime":
        # Delicate glass harmonic accent
        t = _t(0.7)
        y = (np.sin(2 * np.pi * 1046.5 * t) * 0.6 + np.sin(2 * np.pi * 1567.98 * t) * 0.3) * _env_ad(t, 0.006, 5.5)
    elif name == "ink":
        # Subtle dry marker / chalk stroke (soft, never grating)
        t = _t(0.28)
        n = _lp_noise(len(t), 5, seed=3) - _lp_noise(len(t), 14, seed=3)
        y = n * np.sin(np.pi * t / 0.28) ** 1.2 * 1.1
    elif name == "transition":
        # Smooth tonal pitch glide for camera pans
        t = _t(0.5)
        y = (_sweep(180 + 260 * (t / 0.5) ** 1.5) * 0.3 + _lp_noise(len(t), 16, 5) * 0.7) * np.sin(np.pi * t / 0.5) ** 1.5

    # --- Legacy / Compatible SFX (Refined so they don't clip or sound harsh) ---
    elif name == "pop":
        t = _t(0.14)
        y = _sweep(280 + 520 * np.exp(-22 * t)) * _env_ad(t, 0.003, 24)
    elif name == "whoosh":
        t = _t(0.5)
        y = _lp_noise(len(t), 14, seed=2) * (np.sin(np.pi * t / 0.5) ** 1.8) * 1.8
    elif name == "boom":
        t = _t(0.55)
        y = _sweep(115 * np.exp(-7 * t) + 38) * _env_ad(t, 0.005, 6.5)
    elif name == "riser":
        t = _t(0.65)
        y = (_sweep(180 + 700 * (t / 0.65) ** 2.2) * 0.35 + _lp_noise(len(t), 10, 9) * 0.65) * (t / 0.65) ** 2
    elif name == "pen":
        t = _t(0.32)
        y = (_lp_noise(len(t), 4, 4) - _lp_noise(len(t), 11, 4)) * np.sin(np.pi * t / 0.32)
    elif name == "paper":
        t = _t(0.28)
        y = _lp_noise(len(t), 4, 6) * _env_ad(t, 0.01, 9)
    elif name == "scratch":
        t = _t(0.30)
        y = _lp_noise(len(t), 7, 8) * _sweep(120 + 240 * np.abs(np.sin(2 * np.pi * 5 * t))) * _env_ad(t, 0.01, 7)
    elif name == "ding":
        t = _t(0.6)
        y = (np.sin(2 * np.pi * 1046.5 * t) + 0.35 * np.sin(2 * np.pi * 2093 * t)) * _env_ad(t, 0.004, 6.5) * 0.6
    elif name == "tick":
        t = _t(0.045)
        y = np.sin(2 * np.pi * 1400 * t) * _env_ad(t, 0.002, 85)
    elif name == "tada":
        t = _t(0.85)
        y = sum(np.sin(2 * np.pi * f * t) for f in (392, 493.88, 587.33, 783.99)) * 0.22 * _env_ad(t, 0.015, 3.2)
    elif name == "success":
        t = _t(0.55)
        y = np.sin(2 * np.pi * np.select([t < 0.1, t < 0.22], [523.25, 659.25], 783.99) * t) * _env_ad(t, 0.006, 4.0)
    elif name == "error":
        t = _t(0.35)
        y = np.tanh(1.5 * np.sin(2 * np.pi * 165 * t)) * (np.abs(t - 0.16) > 0.025) * _env_ad(t, 0.008, 6.0) * 0.55
    elif name == "slide":
        t = _t(0.35)
        y = _sweep(900 - 620 * t / 0.35) * 0.45 * np.sin(np.pi * t / 0.35)
    elif name == "boing":
        t = _t(0.4)
        y = _sweep(200 + 80 * np.sin(2 * np.pi * 12 * t) * np.exp(-5 * t)) * _env_ad(t, 0.005, 6)
    elif name == "click":
        t = _t(0.035)
        y = _lp_noise(len(t), 2, 12) * _env_ad(t, 0.001, 110)
    elif name == "bubble":
        t = _t(0.16)
        y = _sweep(240 + 1100 * (t / 0.16) ** 2) * np.sin(np.pi * t / 0.16)
    elif name == "zap":
        t = _t(0.22)
        y = np.tanh(2 * _sweep(1400 * np.exp(-10 * t) + 90)) * _env_ad(t, 0.003, 10) * 0.5
    elif name == "laser":
        t = _t(0.26)
        y = _sweep(1800 * np.exp(-9 * t) + 180) * _env_ad(t, 0.003, 7)
    elif name == "drum":
        t = _t(0.28)
        y = _sweep(160 * np.exp(-12 * t) + 52) * _env_ad(t, 0.003, 11)
    elif name == "snare":
        t = _t(0.20)
        y = (_lp_noise(len(t), 3, 14) * 1.1 + np.sin(2 * np.pi * 185 * t)) * _env_ad(t, 0.002, 18)
    elif name == "clap":
        t = _t(0.22)
        y = _lp_noise(len(t), 3, 15) * (np.exp(-60 * (t % 0.015)) * (t < 0.045) + np.exp(-22 * t) * (t >= 0.045))
    elif name == "drumroll":
        t = _t(0.85)
        y = _lp_noise(len(t), 4, 16) * np.exp(-35 * (t % 0.04)) * (0.3 + t)
    elif name == "coin":
        t = _t(0.38)
        y = np.sin(2 * np.pi * np.where(t < 0.07, 988, 1319) * t) * _env_ad(t, 0.004, 6)
    elif name == "trombone":
        t = _t(0.95)
        y = sum(_sweep(h * np.select([t < 0.22, t < 0.45, t < 0.68], [233, 220, 207], 196 - 6 * np.sin(2 * np.pi * 5 * t))) / h for h in (1, 2, 3)) * np.minimum(1, (0.95 - t) * 5)
    elif name == "wobble":
        t = _t(0.5)
        y = _sweep(280 + 120 * np.sin(2 * np.pi * 8 * t)) * _env_ad(t, 0.01, 4)
    elif name == "spring":
        t = _t(0.45)
        y = _sweep(150 + 420 * t / 0.45 + 75 * np.sin(2 * np.pi * 26 * t)) * _env_ad(t, 0.005, 5.5)
    elif name == "camera":
        t = _t(0.18)
        y = _lp_noise(len(t), 2, 17) * (np.exp(-80 * t) + np.exp(-80 * np.abs(t - 0.10)) * (t >= 0.10))
    elif name == "typing":
        t = _t(0.5)
        y = _lp_noise(len(t), 3, 18) * np.exp(-90 * (t % 0.085))
    elif name == "magic":
        t = _t(0.75)
        y = sum(np.sin(2 * np.pi * f * t) * (t > i * 0.07) * np.exp(-5 * np.clip(t - i * 0.07, 0, None)) for i, f in enumerate((1047, 1319, 1568, 2093, 2637)))
    elif name == "whistle":
        t = _t(0.4)
        y = _sweep(480 + 1100 * t / 0.4) * np.sin(np.pi * t / 0.4)
    else:
        raise SystemExit(f"unknown sfx: {name}")

    fade = min(240, len(y))
    y[-fade:] *= np.linspace(1, 0, fade)
    return y / max(np.abs(y).max(), 1e-9)


NAMES = (
    "reveal hit_soft sweep pulse resolve chime ink transition "
    "pop boing whoosh slide boom pen paper scratch ding tick riser tada "
    "click bubble zap laser drum snare clap drumroll coin success error "
    "trombone wobble spring camera typing magic whistle"
).split()

GAIN = {
    "reveal": 0.34,
    "hit_soft": 0.38,
    "sweep": 0.28,
    "pulse": 0.26,
    "resolve": 0.32,
    "chime": 0.26,
    "ink": 0.18,
    "transition": 0.26,
    "tick": 0.12,
    "pen": 0.16,
    "paper": 0.20,
    "whoosh": 0.28,
    "boom": 0.36,
    "riser": 0.24,
}
