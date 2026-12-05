#!/usr/bin/env python3
"""Procedural music beds for the How & Why channel (no licensing, tempo locked to the cut).

Usage:
  python3 scripts/music.py bed --vibe pulse --bpm 96 --bars 12 -o out/bed.wav
  python3 scripts/music.py bed --vibe ambient --bpm 84 --bars 8 --key D -o out/bed.wav

Vibes: pulse (modern minimal tech pulse), ambient (drone + air), cinematic (low tension).
Deterministic: the same arguments always produce the same file.
"""
import argparse
import wave

import numpy as np

SR = 44100
KEYS = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}
MINOR = [0, 3, 7, 10]      # m7 pad
MAJOR = [0, 4, 7, 11]


def hz(semi, root):
    return 440.0 * 2 ** ((semi + root - 9) / 12.0)


def env_ad(n, attack, decay):
    t = np.arange(n) / SR
    a = np.clip(t / max(attack, 1e-4), 0, 1)
    return a * np.exp(-t * decay)


def kick(n, f0=52, f1=38, decay=9.0):
    t = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-18 * t)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * env_ad(n, 0.004, decay)
    return y


def noise(n, seed=1):
    return np.random.default_rng(seed).uniform(-1, 1, n)


def lp(x, k=8):
    ker = np.ones(k) / k
    return np.convolve(x, ker, "same")


def hat(n, seed=3):
    t = np.arange(n) / SR
    x = noise(n, seed) - lp(noise(n, seed + 1), 12)
    return x * np.exp(-t * 55) * 0.5


def pad(n, freqs, seed=5):
    t = np.arange(n) / SR
    y = np.zeros(n)
    for i, f in enumerate(freqs):
        vib = 1 + 0.0015 * np.sin(2 * np.pi * (0.2 + 0.05 * i) * t)
        y += np.sin(2 * np.pi * f * vib * t) * (0.32 / (i + 1))
        y += 0.06 * np.sin(2 * np.pi * f * 2 * t)
    att = np.clip(t / 1.2, 0, 1)
    rel = np.clip((n / SR - t) / 1.2, 0, 1)
    return y * att * rel


def pluck(n, f, seed=7):
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * f * 2 * t)) * np.exp(-t * 7) * 0.4


def build(vibe, bpm, bars, key, beats_per_bar=4):
    beat = 60.0 / bpm
    total = bars * beats_per_bar * beat
    n = int(total * SR) + SR
    out = np.zeros(n)
    root = KEYS.get(key.upper(), 2)
    chord = [hz(s, root) for s in MINOR]

    def add(y, t, g=1.0):
        i = max(0, int(t * SR))
        y = y[: max(0, n - i)]
        out[i:i + len(y)] += y * g

    if vibe == "pulse":
        for b in range(bars * beats_per_bar):
            t = b * beat
            add(kick(int(0.5 * SR)), t, 0.85)
            if b % 2 == 1:
                add(hat(int(0.08 * SR), seed=10 + b % 3), t + beat * 0.5, 0.22)
        # pad chords, one per bar, two-chord loop
        for bar in range(bars):
            ch = chord if bar % 2 == 0 else [hz(s + 5, root) for s in MINOR]
            add(pad(int(beats_per_bar * beat * SR), ch), bar * beats_per_bar * beat, 0.22)
        # sparse pluck on the offbeat every second bar
        for bar in range(0, bars, 2):
            add(pluck(int(0.6 * SR), hz(7, root) * 2), bar * beats_per_bar * beat + beat * 1.5, 0.10)

    elif vibe == "ambient":
        add(pad(int(total * SR), chord), 0, 0.55)
        add(pad(int(total * SR), [hz(s + 12, root) for s in MINOR]), 0, 0.12)
        # air
        air = lp(noise(int(total * SR), 21), 40) * 0.05
        air *= np.clip(np.arange(len(air)) / (2 * SR), 0, 1)
        add(air, 0, 1.0)
        for bar in range(0, bars, 3):
            add(pluck(int(1.2 * SR), hz(12, root) * 2), bar * beats_per_bar * beat + 1.0, 0.06)

    else:  # cinematic
        add(pad(int(total * SR), [hz(0, root), hz(7, root)]), 0, 0.5)
        for b in range(0, bars * beats_per_bar, 2):
            add(kick(int(0.7 * SR), 44, 30, 5.0), b * beat, 0.6)
        # slow swell every 4 bars
        for bar in range(0, bars, 4):
            m = int(beats_per_bar * beat * 4 * SR)
            t = np.arange(m) / SR
            sw = lp(noise(m, 33), 24) * (np.clip(t / (len(t) / SR), 0, 1) ** 2) * 0.12
            add(sw, bar * beats_per_bar * beat, 1.0)

    out = np.tanh(out * 0.9) / np.tanh(0.9)
    out = out / max(np.max(np.abs(out)), 1e-6) * 0.7
    # 40 ms fade at both ends
    f = int(0.04 * SR)
    out[:f] *= np.linspace(0, 1, f)
    out[-f:] *= np.linspace(1, 0, f)
    return out, total


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["bed"])
    ap.add_argument("--vibe", default="pulse", choices=["pulse", "ambient", "cinematic"])
    ap.add_argument("--bpm", type=float, default=96)
    ap.add_argument("--bars", type=int, default=12)
    ap.add_argument("--key", default="D")
    ap.add_argument("--beats-per-bar", type=int, default=4)
    ap.add_argument("-o", "--out", default="bed.wav")
    a = ap.parse_args()
    y, total = build(a.vibe, a.bpm, a.bars, a.key, a.beats_per_bar)
    with wave.open(a.out, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(y, -1, 1) * 32000).astype(np.int16).tobytes())
    print(f"{a.out}  {a.vibe} {a.bpm}bpm {a.bars} bars  {total:.2f}s  (beat {60/a.bpm:.3f}s = {60/a.bpm*30:.2f} frames at 30fps)")


if __name__ == "__main__":
    main()
