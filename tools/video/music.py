"""Music bed and sound effects, synthesised from nothing but numpy (no samples, nothing to license).

    python3 tools/video/music.py --work DIR          # writes DIR/music.wav and DIR/sfx.wav (48 kHz stereo)

The bed is a slow pad on four chords with a soft pulse; the effects are a coin chime where gold
moves (the payment split and the paid steps), a soft tick when a step of a contour appears and
an air swell at hard cuts. Cue times come from the same timeline as the picture.
"""
import argparse
import os
import sys

import numpy as np
import soundfile as sf
from scipy.signal import butter, fftconvolve, sosfilt

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import film  # noqa: E402

SR = 48000
RNG = np.random.default_rng(12)


def hz(n):
    return 440.0 * 2 ** ((n - 69) / 12)


def lowpass(x, f, order=2):
    return sosfilt(butter(order, f, fs=SR, output="sos"), x, axis=0)


def highpass(x, f, order=2):
    return sosfilt(butter(order, f, btype="high", fs=SR, output="sos"), x, axis=0)


def reverb(x, seconds=3.2, mix=0.35):
    n = int(seconds * SR)
    t = np.arange(n) / SR
    ir = RNG.standard_normal((n, 2)) * np.exp(-t * 2.4)[:, None]
    ir = highpass(lowpass(ir, 5200), 180)
    ir /= np.sqrt((ir ** 2).sum(axis=0))
    wet = np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in range(2)], axis=1)
    return x * (1 - mix) + wet * mix * 0.5


def pad_chord(notes, seconds):
    n = int(seconds * SR)
    t = np.arange(n) / SR
    out = np.zeros((n, 2))
    for note in notes:
        f = hz(note)
        for c, det in ((0, -0.0025), (1, 0.0025)):
            for h in range(1, 7):
                amp = 1.0 / h ** 1.3
                ph = RNG.uniform(0, 2 * np.pi)
                trem = 1 + 0.12 * np.sin(2 * np.pi * (0.07 + 0.03 * h) * t + ph)
                out[:, c] += amp * trem * np.sin(2 * np.pi * f * h * (1 + det * (1 + 0.3 * h)) * t + ph)
    return out / len(notes)


def bed(total):
    bar = 8.0                                           # one chord every eight seconds
    chords = [[38, 45, 53, 60, 64], [34, 41, 50, 57, 60], [41, 48, 57, 64, 67], [36, 43, 52, 57, 62]]   # Dm9, Bbmaj7, Fmaj9, C6/9
    n = int(total * SR)
    out = np.zeros((n + int(4 * SR), 2))
    k, t0 = 0, 0.0
    fade = 2.5
    while t0 < total:
        ch = pad_chord(chords[k % 4], bar + fade)
        env = np.ones(len(ch))
        fn = int(fade * SR)
        env[:fn] = np.sin(np.linspace(0, np.pi / 2, fn)) ** 2
        env[-fn:] = np.cos(np.linspace(0, np.pi / 2, fn)) ** 2
        i = int(t0 * SR)
        seg = ch * env[:, None]
        out[i:i + len(seg)] += seg[:len(out) - i]
        # soft pulse: plucked notes of the chord, eighth notes at 60 beats per minute
        for step in range(16):
            if RNG.random() < 0.55:
                note = chords[k % 4][RNG.integers(1, 5)] + 12
                tt = t0 + step * 0.5
                m = int(1.6 * SR)
                ts = np.arange(m) / SR
                pl = np.sin(2 * np.pi * hz(note) * ts) * np.exp(-ts * 5.5) * (0.10 + 0.08 * RNG.random())
                j = int(tt * SR)
                pan = RNG.uniform(0.25, 0.75)
                if j + m < len(out):
                    out[j:j + m, 0] += pl * (1 - pan)
                    out[j:j + m, 1] += pl * pan
        # sub
        m = int((bar + fade) * SR)
        ts = np.arange(m) / SR
        sub = 0.10 * np.sin(2 * np.pi * hz(chords[k % 4][0] - 12) * ts) * env
        out[i:i + m] += sub[:len(out) - i, None][:m]
        k += 1
        t0 += bar
    out = lowpass(out[:n], 4600)
    out = highpass(out, 120, 1)
    out = highpass(out, 45)
    out = highpass(reverb(out), 50)
    t = np.arange(n) / SR
    out *= np.clip(t / 3.0, 0, 1)[:, None] * np.clip((total - t) / 4.0, 0, 1)[:, None]
    return out / np.abs(out).max() * 0.5


def chime(t_len=1.8, base=1318.5):
    t = np.arange(int(t_len * SR)) / SR
    x = sum(a * np.sin(2 * np.pi * base * r * t) * np.exp(-t * d) for r, a, d in ((1, 1.0, 4.0), (2.0, 0.5, 5.5), (3.01, 0.22, 7.0), (4.2, 0.1, 9.0)))
    return x * np.clip(t / 0.004, 0, 1)


def tick():
    t = np.arange(int(0.25 * SR)) / SR
    return np.sin(2 * np.pi * 880 * t) * np.exp(-t * 28) * 0.5 + np.sin(2 * np.pi * 1760 * t) * np.exp(-t * 40) * 0.25


def swell(t_len=1.4):
    n = int(t_len * SR)
    x = lowpass(highpass(RNG.standard_normal((n, 2)), 300), 2400)
    t = np.linspace(0, 1, n)
    return x * (np.sin(np.pi * t) ** 2)[:, None] * 0.5


def place(out, x, t, gain=1.0, pan=0.5):
    i = int(t * SR)
    if i < 0 or i >= len(out):
        return
    if x.ndim == 1:
        x = np.stack([x * (1 - pan), x * pan], axis=1) * 2
    m = min(len(x), len(out) - i)
    out[i:i + m] += x[:m] * gain


def sfx(tl):
    out = np.zeros((int((tl["duration"] + 1) * SR), 2))
    fps = tl["fps"]
    for sc in tl["scenes"]:
        if sc["kind"] == "split":
            t = (film.cue(sc, {"line": sc.get("split_line", 1), "dt": sc.get("split_dt", 2.0)}) - 1) / fps
            for j in range(5):
                place(out, chime(base=1318.5 if j < 4 else 1760.0), t + j * 5 / fps + 0.9, 0.16, 0.7 if j < 4 else 0.3)
        if sc["kind"] == "loop":
            for st, f in zip(sc["steps"], film.cue_frames(sc)):
                place(out, tick(), (f - 1) / fps, 0.14)
                if st.get("pays") and st["stage"] in ("on", "built"):
                    place(out, chime(), (f + 10) / fps, 0.14)
        if sc["kind"] in ("bridge", "outro", "idea"):
            place(out, swell(), sc["t0"] - 0.6, 0.22)
    return reverb(out, 1.8, 0.25)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    a = ap.parse_args()
    tl = film.load(None, os.path.join(a.work, "timing.json"))
    sf.write(os.path.join(a.work, "music.wav"), bed(tl["duration"]).astype(np.float32), SR, subtype="PCM_24")
    sf.write(os.path.join(a.work, "sfx.wav"), sfx(tl).astype(np.float32), SR, subtype="PCM_24")
    print("music and sfx written:", round(tl["duration"], 1), "s")


if __name__ == "__main__":
    main()
