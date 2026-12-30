"""Final edit: mix, grade, encode, chapters, subtitles, poster. One call per language.

    python3 tools/video/edit.py --work DIR --lang ru --dest docs/assets/video [--max-mb 48]

Inputs in DIR: picture.<lang>.mp4 (overlay.py), narration.<lang>.wav, subs.<lang>.srt/.vtt
(narrate.py), music.wav, sfx.wav (music.py), timing.json.
Sound: music is ducked under the voice, then the mix is brought to -16 LUFS integrated with a
true peak of at most -1.5 dBTP in the encoded file (two-pass loudnorm, target -2.2 before AAC); the measured numbers go to DIR/loudness.<lang>.json.
Grade: one 3D LUT (contrast curve applied to luminance only, so greys stay neutral), Rec. 709 tags.
Delivery: H.264 yuv420p + AAC, faststart, chapters, a subtitle track, size under the limit.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import film  # noqa: E402

SR = 48000


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def duck_mix(work, lang):
    voice, _ = sf.read(os.path.join(work, f"narration.{lang}.wav"), dtype="float32")
    music, _ = sf.read(os.path.join(work, "music.wav"), dtype="float32")
    fx, _ = sf.read(os.path.join(work, "sfx.wav"), dtype="float32")
    n = max(len(voice), len(music), len(fx))

    def fit(x):
        if x.ndim == 1:
            x = np.stack([x, x], axis=1)
        out = np.zeros((n, 2), dtype=np.float32)
        out[:len(x)] = x
        return out

    v, m, f = fit(voice), fit(music), fit(fx)
    v /= max(1e-6, np.abs(v).max()) / 0.7
    # envelope of the voice: 50 ms blocks, held and smoothed -> music goes down 10 dB under speech
    blk = int(0.05 * SR)
    env = np.sqrt(np.maximum.reduceat((v[:, 0] ** 2), np.arange(0, n, blk)))
    active = (env > 0.02).astype(np.float32)
    k = 14                                                  # hold 0.7 s so the bed does not pump between words
    held = np.convolve(active, np.ones(k), mode="same") > 0
    g = np.where(held, 10 ** (-10 / 20), 1.0)
    sm = np.convolve(g, np.hanning(17) / np.hanning(17).sum(), mode="same")
    gain = np.interp(np.arange(n), np.arange(len(sm)) * blk + blk / 2, sm).astype(np.float32)
    mix = v + m * gain[:, None] * 0.42 + f * 0.8
    path = os.path.join(work, f"mix.{lang}.raw.wav")
    sf.write(path, mix, SR, subtype="PCM_24")
    sf.write(os.path.join(work, f"music_ducked.{lang}.wav"), m * gain[:, None] * 0.42, SR, subtype="PCM_24")
    return path


def loudnorm(src, dst, i=-16.0, tp=-2.2, lra=11.0):      # -2.2 before AAC leaves the encoded file at or under -1.5 dBTP
    p = run(["ffmpeg", "-hide_banner", "-i", src, "-af", f"loudnorm=I={i}:TP={tp}:LRA={lra}:print_format=json", "-f", "null", "-"])
    m = json.loads(re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", p.stderr, re.S).group(0))
    af = (f"loudnorm=I={i}:TP={tp}:LRA={lra}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true:print_format=json")
    run(["ffmpeg", "-y", "-hide_banner", "-i", src, "-af", af, "-ar", str(SR), "-c:a", "pcm_s24le", dst])
    return measure(dst)


def measure(path):
    p = run(["ffmpeg", "-hide_banner", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"])
    tail = p.stderr[p.stderr.rfind("Summary:"):]
    g = lambda pat: float(re.search(pat, tail).group(1))
    return {"integrated_lufs": g(r"I:\s+(-?[\d.]+) LUFS"), "lra_lu": g(r"LRA:\s+(-?[\d.]+) LU"), "true_peak_dbtp": g(r"Peak:\s+(-?[\d.]+) dBFS")}


def write_lut(path, n=33, contrast=1.10, pivot=0.18, lift=0.0):
    """A .cube LUT that bends luminance only: every grey input stays grey (R = G = B)."""
    def curve(y):
        y = np.clip(y, 0, 1)
        return y + (contrast - 1.0) * 1.6 * (y * y * (3 - 2 * y) - y)      # gentle S-curve, end points fixed
    with open(path, "w") as f:
        f.write(f"TITLE \"asrp film\"\nLUT_3D_SIZE {n}\n")
        for b in range(n):
            for g in range(n):
                for r in range(n):
                    rgb = np.array([r, g, b]) / (n - 1)
                    y = 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]
                    k = (curve(y) / y) if y > 1e-6 else 1.0
                    out = np.clip(rgb * k, 0, 1)
                    f.write("%.6f %.6f %.6f\n" % tuple(out))


def chapters(tl, lang, path):
    rows = [";FFMETADATA1", f"title={tl['meta']['title'][lang]}", "language=" + ("rus" if lang == "ru" else "eng")]
    for sc in tl["scenes"]:
        rows += ["[CHAPTER]", "TIMEBASE=1/1000", f"START={int(sc['t0'] * 1000)}", f"END={int((sc['t0'] + sc['dur']) * 1000)}", f"title={sc['chapter'][lang]}"]
    open(path, "w", encoding="utf-8").write("\n".join(rows) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--lang", required=True)
    ap.add_argument("--dest", required=True)
    ap.add_argument("--max-mb", type=float, default=47.0)
    ap.add_argument("--poster-frame", type=int)
    a = ap.parse_args()
    w, lang = a.work, a.lang
    os.makedirs(a.dest, exist_ok=True)
    tl = film.load(None, os.path.join(w, "timing.json"))
    raw = duck_mix(w, lang)
    mix = os.path.join(w, f"mix.{lang}.wav")
    loud = loudnorm(raw, mix)
    lut = os.path.join(w, "grade.cube")
    write_lut(lut)
    meta = os.path.join(w, f"chapters.{lang}.ffmeta")
    chapters(tl, lang, meta)
    dur = tl["duration"]
    kbps_a = 160
    kbps_v = int(a.max_mb * 8192 / dur - kbps_a - 12)
    kbps_v = min(kbps_v, 6000)
    out = os.path.join(a.dest, f"how-asrp-earns.{lang}.mp4")
    pic = os.path.join(w, f"picture.{lang}.mp4")
    vf = f"lut3d=file={lut}:interp=tetrahedral,format=yuv420p"
    common = ["-c:v", "libx264", "-preset", "medium", "-b:v", f"{kbps_v}k", "-maxrate", f"{int(kbps_v * 1.8)}k", "-bufsize", f"{kbps_v * 3}k", "-pix_fmt", "yuv420p",
              "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-r", str(film.FPS)]
    log = os.path.join(w, f"x264_{lang}")
    p1 = run(["ffmpeg", "-y", "-hide_banner", "-i", pic, "-vf", vf, *common, "-pass", "1", "-passlogfile", log, "-an", "-f", "null", "-"])
    title = tl["meta"]["title"][lang]
    p2 = run(["ffmpeg", "-y", "-hide_banner", "-i", pic, "-i", mix, "-i", os.path.join(w, f"subs.{lang}.srt"), "-i", meta,
              "-map", "0:v", "-map", "1:a", "-map", "2:s", "-map_metadata", "3", "-map_chapters", "3", "-vf", vf, *common, "-pass", "2", "-passlogfile", log,
              "-c:a", "aac", "-b:a", f"{kbps_a}k", "-ar", str(SR), "-c:s", "mov_text", "-metadata:s:s:0", "language=" + ("rus" if lang == "ru" else "eng"),
              "-metadata:s:a:0", "language=" + ("rus" if lang == "ru" else "eng"), "-metadata", f"title={title}", "-t", f"{dur:.3f}", "-movflags", "+faststart", out])
    if p2.returncode:
        print(p2.stderr[-2000:])
        raise SystemExit(1)
    for ext in ("srt", "vtt"):
        shutil.copy(os.path.join(w, f"subs.{lang}.{ext}"), os.path.join(a.dest, f"how-asrp-earns.{lang}.{ext}"))
    final = measure(out)
    size = os.path.getsize(out)
    probe = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-show_chapters", "-of", "json", out]).stdout)
    rep = {"file": out, "bytes": size, "mb": round(size / 1048576, 2), "duration_s": float(probe["format"]["duration"]),
           "video": next({k: s.get(k) for k in ("codec_name", "width", "height", "pix_fmt", "r_frame_rate", "color_space")} for s in probe["streams"] if s["codec_type"] == "video"),
           "audio": next({k: s.get(k) for k in ("codec_name", "sample_rate", "channels")} for s in probe["streams"] if s["codec_type"] == "audio"),
           "subtitle_tracks": sum(1 for s in probe["streams"] if s["codec_type"] == "subtitle"), "chapters": len(probe.get("chapters", [])),
           "scenes": len(tl["scenes"]), "mix_loudness": loud, "final_loudness": final, "video_kbps": kbps_v}
    json.dump(rep, open(os.path.join(w, f"delivery.{lang}.json"), "w"), indent=1)
    print(json.dumps(rep, indent=1))


if __name__ == "__main__":
    main()
