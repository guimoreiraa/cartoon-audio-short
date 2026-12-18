#!/usr/bin/env python3
"""Mix the stems under the voice:  python3 mix.py voice.mp3 music.wav sfx.wav [--out mix_raw.wav]

Music = 50 % of the voice's gated RMS (-6 dB). SFX = 50 % or less, peaks capped at 0.7x the voice peak.
The voice is never edited. No ducking: the only gain on the whole mix is one linear trim if it would clip.
"""
import argparse, subprocess, wave
import numpy as np

SR = 48000

def load(path):
    ch = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels", "-of", "csv=p=0", path],
                            capture_output=True, text=True, check=True).stdout.strip().split(",")[0])
    keep = 1 if ch == 1 else 2
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-map", "0:a:0", "-ac", str(keep), "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).astype(np.float64).reshape(-1, keep)
    return np.repeat(x, 2, axis=1) if keep == 1 else x

def gated_rms(x):
    """RMS over 400 ms blocks, skipping silence (-70 dBFS) and blocks 10 dB below the average."""
    n, hop = int(0.4 * SR), int(0.1 * SR)
    p = np.mean(x ** 2, axis=1)
    if len(p) < n: p = np.pad(p, (0, n - len(p)))
    c = np.concatenate([[0.0], np.cumsum(p)]); i = np.arange(0, len(p) - n + 1, hop)
    b = (c[i + n] - c[i]) / n
    b = b[b > 1e-7]
    if not len(b): return 0.0
    return float(np.sqrt(b[b > b.mean() * 0.1].mean()))

def cap_peaks(x, limit):
    """Look-ahead limiter: smooth gain dips around hits, guaranteed to stay at or under limit."""
    hop = int(0.002 * SR); m = -(-len(x) // hop); r = 8
    pk = np.abs(np.pad(x, ((0, m * hop - len(x)), (0, 0)))).reshape(m, -1).max(axis=1)
    g = np.minimum(1.0, limit / np.maximum(pk, 1e-12))
    win = lambda a, k: np.lib.stride_tricks.sliding_window_view(np.pad(a, k, mode="edge"), 2 * k + 1)
    g = win(win(g, r + 1).min(axis=1), r).mean(axis=1)
    return x * np.interp(np.arange(len(x)), (np.arange(m) + 0.5) * hop, g)[:, None]

def main():
    a = argparse.ArgumentParser(); a.add_argument("voice"); a.add_argument("music"); a.add_argument("sfx"); a.add_argument("--out", default="mix_raw.wav")
    a = a.parse_args()
    voice = load(a.voice); N = len(voice); vr = gated_rms(voice); vp = np.abs(voice).max()
    if vr == 0: raise SystemExit("voice is silent")
    def fit(x): return x[:N] if len(x) >= N else np.pad(x, ((0, N - len(x)), (0, 0)))
    def level(x):
        r = gated_rms(x); return x * (0.5 * vr / r) if r else x
    music = level(fit(load(a.music))); sfx = cap_peaks(level(fit(load(a.sfx))), 0.7 * vp)
    mix = voice + music + sfx
    trim = min(1.0, 0.98 / np.abs(mix).max()); mix *= trim
    with wave.open(a.out, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.round(mix * 32767).astype("<i2").tobytes())
    db = lambda v: 20 * np.log10(max(v, 1e-12))
    print(f"voice  {db(vr):6.1f} dBFS gated RMS, peak {db(vp):5.1f}")
    for name, x in (("music", music), ("sfx", sfx)):
        r = gated_rms(x); print(f"{name:6s} {db(r / vr):+6.1f} dB vs voice, peak {np.abs(x).max() / vp:.2f}x voice peak" if r else f"{name:6s} silent")
    print(f"mix    {N / SR:.3f} s, linear trim {db(trim):+.1f} dB -> {a.out}")

if __name__ == "__main__": main()
