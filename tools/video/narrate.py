"""Narration with a local voice (OmniVoice, open weights, no cloud): one clip per line, then timing, tracks and subtitles.

    python3 tools/video/narrate.py --work DIR --omnivoice PATH_TO_OmniVoice-Studio [--lang ru en] [--only s04 c1] [--check]

For each language a reference voice is designed once (voice design by instruction) and every
line is then cloned from that reference, so the voice stays the same through the film.
Each clip is transcribed with mlx-whisper and compared with the script; a clip that does not
match is generated again. Outputs in DIR: vo/<lang>/<hash of the sentence>.wav (stems), timing.json,
narration.<lang>.wav (48 kHz, placed on the shared timeline), subs.<lang>.srt / .vtt,
vo_report.json. The voice is synthetic; the stems are kept so a human voice can replace it.
"""
import argparse
import difflib
import hashlib
import json
import os
import re
import sys

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import film  # noqa: E402

VOICE = {
    "ru": {"language": "Russian", "instruct": "male, low pitch",
           "ref": "Здравствуйте. Это спокойный и уверенный рассказ о том, как устроена экосистема и как в ней движутся деньги."},
    "en": {"language": "English", "instruct": "male, low pitch, british accent",
           "ref": "Hello. This is a calm and confident story about how the ecosystem is built and how money moves inside it."},
}
SR_OUT = 48000


def clip_path(work, lang, say):
    """One clip per spoken sentence, named by a hash of its text, so editing the script only re-makes changed lines."""
    return os.path.join(work, "vo", lang, hashlib.sha1(say.encode("utf-8")).hexdigest()[:12] + ".wav")


def norm(s):
    s = s.lower().replace("ё", "е")
    s = re.sub(r"[^\w\s]", " ", s)
    return " ".join(s.split())


def similar(heard, *expected):
    h = norm(heard)
    return max(difflib.SequenceMatcher(None, h, norm(e)).ratio() for e in expected)


def resample(x, sr, to):
    import torch
    import torchaudio
    return torchaudio.functional.resample(torch.from_numpy(x).float(), sr, to).numpy()


def split_sub(text, limit=80):
    """Split a long subtitle into parts at punctuation or spaces; returns [(text, share of duration)]."""
    if len(text) <= limit:
        return [(text, 1.0)]
    parts, cur = [], ""
    for chunk in re.split(r"(?<=[,;:—])\s+", text):
        if len(cur) + len(chunk) + 1 <= limit or not cur:
            cur = (cur + " " + chunk).strip()
        else:
            parts.append(cur)
            cur = chunk
    parts.append(cur)
    out = []
    for p in parts:
        while len(p) > limit:
            k = p.rfind(" ", 0, limit)
            out.append(p[:k])
            p = p[k + 1:]
        out.append(p)
    total = sum(len(p) for p in out)
    return [(p, len(p) / total) for p in out]


def stamp(t, vtt=False):
    h, m, s = int(t // 3600), int(t % 3600 // 60), t % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}" if vtt else f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")


def two_rows(text, width=42):
    """At most two rows of at most 46 characters, broken at the space nearest the middle."""
    if len(text) <= width:
        return text
    spaces = [i for i, c in enumerate(text) if c == " "]
    k = min(spaces, key=lambda i: (max(i, len(text) - i - 1) > 46, abs(i - len(text) / 2)))
    return text[:k] + "\n" + text[k + 1:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--omnivoice")
    ap.add_argument("--lang", nargs="+", default=["ru", "en"])
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--assemble", action="store_true", help="skip synthesis; rebuild timing, tracks and subtitles from the stems")
    ap.add_argument("--speed", type=float, default=1.0)
    a = ap.parse_args()
    story = json.load(open(os.path.join(HERE, "story.json"), encoding="utf-8"))
    report_path = os.path.join(a.work, "vo_report.json")
    report = json.load(open(report_path)) if os.path.exists(report_path) else {}

    if not a.assemble:
        import mlx_whisper
        import torch
        sys.path.insert(0, a.omnivoice)
        from omnivoice.models.omnivoice import OmniVoice
        model = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="mps", dtype=torch.float16)
        sr = model.sampling_rate

        def hear(path, lang):
            r = mlx_whisper.transcribe(path, path_or_hf_repo="mlx-community/whisper-large-v3-turbo", language=lang)
            return r["text"].strip()

        for lang in a.lang:
            v = VOICE[lang]
            d = os.path.join(a.work, "vo", lang)
            os.makedirs(d, exist_ok=True)
            ref = os.path.join(d, "_reference.wav")
            if not os.path.exists(ref):
                best = None
                for seed in (11, 23, 37):
                    torch.manual_seed(seed)
                    w = model.generate(text=v["ref"], language=v["language"], instruct=v["instruct"], num_step=32)[0].squeeze().float().cpu().numpy()
                    sf.write(ref, w, sr)
                    sc = similar(hear(ref, lang), v["ref"])
                    if best is None or sc > best[0]:
                        best = (sc, w)
                    if sc > 0.95:
                        break
                sf.write(ref, best[1], sr)
            prompt = model.create_voice_clone_prompt(ref, v["ref"])
            for sc in story["scenes"]:
                if a.only and sc["id"] not in a.only:
                    continue
                for i, ln in enumerate(sc["lines"]):
                    say = ln[lang + "_say"]
                    path = clip_path(a.work, lang, say)
                    key = f"{lang}/{os.path.basename(path)[:-4]}"
                    if os.path.exists(path) and report.get(key, {}).get("say") == say and report[key]["score"] >= 0.86:
                        continue
                    best = None
                    for seed in (1, 7, 19, 31):
                        torch.manual_seed(seed)
                        w = model.generate(text=say, language=v["language"], voice_clone_prompt=prompt, num_step=32, speed=a.speed)[0].squeeze().float().cpu().numpy()
                        sf.write(path, w, sr)
                        heard = hear(path, lang)
                        score = similar(heard, say, ln[lang])
                        if best is None or score > best[0]:
                            best = (score, w, heard, seed)
                        if score >= 0.9:
                            break
                    sf.write(path, best[1], sr)
                    report[key] = {"say": say, "heard": best[2], "score": round(best[0], 3), "seed": best[3], "seconds": round(len(best[1]) / sr, 2)}
                    report[key]["scene"] = f"{sc['id']}_{i}"
                    print(f"{key} {sc['id']}_{i} {report[key]['seconds']}s score={report[key]['score']} | {best[2][:90]}", flush=True)
                    json.dump(report, open(report_path, "w"), ensure_ascii=False, indent=1)

    # timing from the stems
    timing = {}
    for sc in story["scenes"]:
        rows = []
        for i, ln in enumerate(sc["lines"]):
            row = {}
            for lang in ("ru", "en"):
                p = clip_path(a.work, lang, ln[lang + "_say"])
                if os.path.exists(p):
                    row[lang] = round(sf.info(p).duration, 3)
            rows.append(row)
        timing[sc["id"]] = rows
    tpath = os.path.join(a.work, "timing.json")
    json.dump(timing, open(tpath, "w"), indent=1)
    tl = film.load(None, tpath)
    print(f"timeline: {tl['duration']:.1f} s, {tl['frames']} frames")
    for lang in a.lang:
        track = np.zeros(int((tl["duration"] + 0.5) * SR_OUT), dtype=np.float32)
        srt, vtt, n = [], ["WEBVTT", ""], 0
        words = 0
        for sc in tl["scenes"]:
            for i, ln in enumerate(sc["lines"]):
                p = clip_path(a.work, lang, ln[lang + "_say"])
                if not os.path.exists(p):
                    continue
                x, sr = sf.read(p, dtype="float32")
                x = resample(x, sr, SR_OUT)
                t0 = sc["t0"] + film.LEAD + sc["line_t"][i]
                k = int(t0 * SR_OUT)
                track[k:k + len(x)] += x[:len(track) - k]
                dur = len(x) / SR_OUT
                words += len(ln[lang + "_say"].split())
                tt = t0
                for part, share in split_sub(ln[lang]):
                    n += 1
                    t1 = tt + dur * share
                    end = t1 + (0.25 if share == 1.0 or part is split_sub(ln[lang])[-1][0] else 0.0)
                    srt += [str(n), f"{stamp(tt)} --> {stamp(end)}", two_rows(part), ""]
                    vtt += [f"{stamp(tt, True)} --> {stamp(end, True)}", two_rows(part), ""]
                    tt = t1
        sf.write(os.path.join(a.work, f"narration.{lang}.wav"), track, SR_OUT, subtype="PCM_24")
        open(os.path.join(a.work, f"subs.{lang}.srt"), "w", encoding="utf-8").write("\n".join(srt))
        open(os.path.join(a.work, f"subs.{lang}.vtt"), "w", encoding="utf-8").write("\n".join(vtt))
        speech = sum(r.get(lang, 0) for rows in timing.values() for r in rows)
        print(f"{lang}: {words} spoken words, {speech:.1f} s of speech, {words / speech * 60:.0f} words per minute while speaking, "
              f"{words / tl['duration'] * 60:.0f} over the film")


if __name__ == "__main__":
    main()
