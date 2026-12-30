"""Review of a finished film file: the checks a second pair of eyes would make, run from the delivered mp4 itself.

    python3 tools/video/qc.py --film docs/assets/video/how-asrp-earns.ru.mp4 --lang ru --work DIR

1. Container: H.264 yuv420p, AAC, 1920x1080, 30 fps, Rec. 709 tag, faststart, one chapter per scene, a subtitle track, size.
2. Sound: integrated loudness and true peak (EBU R128).
3. Speech: the audio of the file is transcribed (mlx-whisper, local) and compared with the script word for word;
   each subtitle is compared in time with the words recognised inside it.
4. Picture: a frame every 2.5 s goes to contact sheets (DIR/qc/<lang>_sheet_NN.jpg); share of clipped white pixels;
   neutrality of the grade (a grey ramp through the LUT stays grey).
5. Honesty: no gold coin is drawn on a planned link (checked from the story file), every number of the captions
   and narration is found on the source pages.
Writes DIR/qc/<lang>.json and prints a short table. Exit code 1 if a hard check fails.
"""
import argparse
import difflib
import json
import os
import re
import subprocess
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import film  # noqa: E402

NUM = {"ru": {}, "en": {}}


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def words(s):
    s = s.lower().replace("ё", "е")
    s = re.sub(r"(?<=\d)[\s\u00a0,](?=\d{3}\b)", "", s)          # 1 480 / 1,480 -> 1480
    s = s.replace("%", " percent " if re.search(r"[a-z]", s) else " процентов ")
    s = re.sub(r"[^\w\s]", " ", s)
    return s.split()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--film", required=True)
    ap.add_argument("--lang", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--no-asr", action="store_true")
    a = ap.parse_args()
    lang = a.lang
    out = os.path.join(a.work, "qc")
    os.makedirs(out, exist_ok=True)
    tl = film.load(None, os.path.join(a.work, "timing.json"))
    rep, fails = {}, []

    def check(name, ok, value):
        rep[name] = {"ok": bool(ok), "value": value}
        if not ok:
            fails.append(name)

    # 1. container
    p = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-show_chapters", "-of", "json", a.film]).stdout)
    v = next(s for s in p["streams"] if s["codec_type"] == "video")
    au = next(s for s in p["streams"] if s["codec_type"] == "audio")
    subs = [s for s in p["streams"] if s["codec_type"] == "subtitle"]
    dur = float(p["format"]["duration"])
    size = os.path.getsize(a.film)
    check("video_h264_yuv420p_1080p30", v["codec_name"] == "h264" and v["pix_fmt"] == "yuv420p" and (v["width"], v["height"]) == (1920, 1080) and v["r_frame_rate"] == "30/1",
          f"{v['codec_name']} {v['pix_fmt']} {v['width']}x{v['height']} {v['r_frame_rate']}")
    check("rec709_tag", v.get("color_space") == "bt709", v.get("color_space"))
    check("audio_aac_48k_stereo", au["codec_name"] == "aac" and au["sample_rate"] == "48000" and au["channels"] == 2, f"{au['codec_name']} {au['sample_rate']} {au['channels']}ch")
    check("duration_matches_timeline", abs(dur - tl["duration"]) < 0.1, f"{dur:.2f} s against {tl['duration']:.2f} s")
    check("one_chapter_per_scene", len(p.get("chapters", [])) == len(tl["scenes"]), f"{len(p.get('chapters', []))} chapters, {len(tl['scenes'])} scenes")
    check("subtitle_track_present", len(subs) == 1, len(subs))
    check("size_under_50_mb", size < 50 * 1048576, f"{size} bytes = {size / 1048576:.2f} MB")
    head = open(a.film, "rb").read(4096)
    check("faststart", head.find(b"moov") != -1 and (head.find(b"mdat") == -1 or head.find(b"moov") < head.find(b"mdat")), "moov before mdat")

    # 2. sound
    e = run(["ffmpeg", "-hide_banner", "-i", a.film, "-map", "0:a", "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    e = e[e.rfind("Summary:"):]
    lufs = float(re.search(r"I:\s+(-?[\d.]+) LUFS", e).group(1))
    tp = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", e).group(1))
    check("loudness_minus16_lufs", abs(lufs + 16.0) <= 1.0, lufs)
    check("true_peak_at_most_minus1_dbtp", tp <= -1.0, tp)

    # 3. speech
    if not a.no_asr:
        import mlx_whisper
        wav = os.path.join(out, f"{lang}_audio.wav")
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", a.film, "-map", "0:a", "-ac", "1", "-ar", "16000", wav])
        r = mlx_whisper.transcribe(wav, path_or_hf_repo="mlx-community/whisper-large-v3-turbo", language=lang, word_timestamps=True)
        heard = r["text"].strip()
        open(os.path.join(out, f"{lang}_transcript.txt"), "w", encoding="utf-8").write(heard + "\n")
        script = " ".join(l[lang] for s in tl["scenes"] for l in s["lines"])
        hw, sw = words(heard), words(script)
        sm = difflib.SequenceMatcher(None, sw, hw, autojunk=False)
        diffs = [(tag, " ".join(sw[i1:i2]), " ".join(hw[j1:j2])) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal"]
        rep["speech_differences"] = diffs
        check("speech_matches_script", sm.ratio() >= 0.93, f"word match {sm.ratio():.3f}, {len(diffs)} differences")
        # subtitles against recognised word times
        wt = [(w["start"], w["end"]) for seg in r["segments"] for w in seg.get("words", [])]
        srt = open(os.path.join(os.path.dirname(a.film), f"how-asrp-earns.{lang}.srt"), encoding="utf-8").read()
        cues = re.findall(r"(\d\d):(\d\d):(\d\d),(\d\d\d) --> (\d\d):(\d\d):(\d\d),(\d\d\d)", srt)
        late, total, worst = 0, 0, 0.0
        tt = lambda h, m, s, ms: int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000
        spans = [(tt(*c[:4]), tt(*c[4:])) for c in cues]
        for ws, we in wt:
            mid = (ws + we) / 2
            d = min((0.0 if s0 <= mid <= s1 else min(abs(mid - s0), abs(mid - s1))) for s0, s1 in spans)
            total += 1
            worst = max(worst, d)
            late += d > 0.6
        check("subtitles_cover_speech", total > 0 and late / total < 0.02, f"{total} recognised words, {late} outside a subtitle by more than 0.6 s, worst {worst:.2f} s")
        maxlen = max(len(x) for x in re.sub(r"\d+\n\d\d:.*\n", "", srt).split("\n"))
        check("subtitle_rows_at_most_46_chars", maxlen <= 46, maxlen)

    # 4. picture
    tmp = os.path.join(out, f"{lang}_frames")
    os.makedirs(tmp, exist_ok=True)
    for f in os.listdir(tmp):
        os.remove(os.path.join(tmp, f))
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", a.film, "-vf", "fps=1/2.5,scale=640:360", os.path.join(tmp, "t_%04d.png")])
    names = sorted(os.listdir(tmp))
    clip_max = 0.0
    for i in range(0, len(names), 20):
        sheet = Image.new("RGB", (640 * 4, 360 * 5), (0, 0, 0))
        for k, nm in enumerate(names[i:i + 20]):
            im = Image.open(os.path.join(tmp, nm)).convert("RGB")
            arr = np.asarray(im)
            clip_max = max(clip_max, float((arr.min(axis=2) >= 250).mean()))
            sheet.paste(im, ((k % 4) * 640, (k // 4) * 360))
        sheet.save(os.path.join(out, f"{lang}_sheet_{i // 20 + 1:02d}.jpg"), quality=88)
    check("white_clipping_under_2_percent", clip_max < 0.02, f"worst frame {clip_max * 100:.2f}% of pixels at 250 or more")
    lut = os.path.join(a.work, "grade.cube")
    if os.path.exists(lut):
        ramp = np.repeat(np.linspace(0, 255, 256, dtype=np.uint8)[None, :, None], 3, axis=2).repeat(16, axis=0)
        Image.fromarray(ramp).save(os.path.join(out, "ramp.png"))
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(out, "ramp.png"), "-vf", f"lut3d=file={lut}:interp=tetrahedral", os.path.join(out, "ramp_graded.png")])
        g = np.asarray(Image.open(os.path.join(out, "ramp_graded.png")).convert("RGB")).astype(int)
        chroma = int((g.max(axis=2) - g.min(axis=2)).max())
        check("grade_keeps_grey_neutral", chroma < 2, f"largest channel difference on a grey ramp: {chroma}")

    # 5. honesty
    story = json.load(open(os.path.join(HERE, "story.json"), encoding="utf-8"))
    bad = [f"{s['id']}:{i}" for s in story["scenes"] for i, st in enumerate(s.get("steps", [])) if st.get("pays") and st["stage"] not in ("on", "built")]
    check("no_gold_on_planned_or_dev_steps", not bad, bad or "every paid step is running or built")
    check("wheel_gold_only_on_running_or_built_arcs", story["meta"]["arc_stage"][3] == "plan", "arc payment -> research is 'plan': hollow coin, no gold dots")
    pages = ["docs/MONEY_WHEEL.ru.md", "docs/PRODUCT_LINES.ru.md"] if lang == "ru" else ["docs/MONEY_WHEEL.md", "docs/PRODUCT_LINES.md"]
    src = "".join(re.sub(r"[\s\u00a0\u202f,]", "", open(os.path.join(REPO, f), encoding="utf-8").read()) for f in pages + ["docs/data/money_wheel.json", "docs/data/product_lines.json"])
    texts = []

    def walk(o):
        if isinstance(o, dict):
            for k, v2 in o.items():
                if isinstance(v2, str) and k in (lang, "note_" + lang):
                    texts.append(v2)
                elif not isinstance(v2, str):
                    walk(v2)
        elif isinstance(o, list):
            for v2 in o:
                walk(v2)
    walk(story["scenes"])
    nums = sorted({re.sub(r"[\s\u00a0,]", "", m) for t in texts for m in re.findall(r"\d[\d\s\u00a0,]*\d|\d", t)}, key=lambda x: (len(x), x))
    missing = [n for n in nums if n not in src]
    rep["numbers"] = nums
    check("every_number_is_on_the_source_pages", not missing, missing or f"{len(nums)} numbers, all found")

    json.dump(rep, open(os.path.join(out, f"{lang}.json"), "w"), ensure_ascii=False, indent=1)
    for k, v2 in rep.items():
        if isinstance(v2, dict):
            print(("PASS " if v2["ok"] else "FAIL ") + k + ": " + str(v2["value"]))
    for d in rep.get("speech_differences", []):
        print("   diff", d)
    raise SystemExit(1 if fails else 0)


if __name__ == "__main__":
    main()
