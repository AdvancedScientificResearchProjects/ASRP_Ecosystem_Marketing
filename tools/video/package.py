"""Posters, the silent loop and the narration scripts for the film page.

    python3 tools/video/package.py --work DIR --dest docs/assets/video

Writes: how-asrp-earns.poster.<lang>.png (a frame of the split scene with the film title),
how-asrp-earns.loop.mp4 and .webp (silent, at most 12 s, no text: the wheel turning),
how-asrp-earns.narration.<lang>.md (the spoken text with time codes).
"""
import argparse
import json
import os
import subprocess
import sys

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import film  # noqa: E402
import overlay  # noqa: E402


def mmss(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--dest", required=True)
    a = ap.parse_args()
    timing = os.path.join(a.work, "timing.json")
    tl = film.load(None, timing)
    by = {s["id"]: s for s in tl["scenes"]}
    os.makedirs(a.dest, exist_ok=True)

    # posters: the last second of the payment split, with the title over it
    s4 = by["s04"]
    pf = s4["f1"] - 20
    for lang in ("ru", "en"):
        o = overlay.Overlay(a.work, lang, timing, None)
        img = o.frame(pf).convert("RGBA")
        ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        title = tl["meta"]["title"][lang]
        sub = {"ru": "Одно колесо. Восемь контуров.", "en": "One wheel. Eight contours."}[lang]
        for row in range(700, 1080, 4):
            d.rectangle((0, row, 1920, row + 4), fill=(8, 12, 24, int(225 * min(1.0, (row - 700) / 120))))
        ft, fs = overlay.font(84, True), overlay.font(36)
        d.text(((1920 - d.textlength(title, font=ft)) / 2, 850), title, font=ft, fill=(240, 244, 255, 255))
        d.text(((1920 - d.textlength(sub, font=fs)) / 2, 962), sub, font=fs, fill=(245, 190, 60, 255))
        # play mark
        cx, cy, r = 960, 470, 74
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(8, 12, 24, 170), outline=(240, 244, 255, 230), width=5)
        d.polygon([(cx - 22, cy - 36), (cx - 22, cy + 36), (cx + 40, cy)], fill=(240, 244, 255, 240))
        img.alpha_composite(ov)
        img.convert("RGB").save(os.path.join(a.dest, f"how-asrp-earns.poster.{lang}.png"), optimize=True)

    # silent loop without any text: ten seconds of the wheel (payment split), cross-faded into itself
    f0 = film.cue(s4, {"line": 1, "dt": 0.0})
    n = min(300, s4["f1"] - f0 - 2)
    lst = os.path.join(a.work, "loop.txt")
    with open(lst, "w") as f:
        for k in range(n):
            f.write(f"file '{os.path.join(a.work, 'frames', 'f_%05d.png' % (f0 + k))}'\nduration {1 / 30:.6f}\n")
    fade = 0.5
    dur = n / 30
    vf = (f"fps=30,scale=1280:720:flags=lanczos,fade=t=in:st=0:d={fade},fade=t=out:st={dur - fade:.3f}:d={fade}")
    mp4 = os.path.join(a.dest, "how-asrp-earns.loop.mp4")
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-vf", vf, "-an", "-c:v", "libx264", "-preset", "slow",
                    "-crf", "23", "-pix_fmt", "yuv420p", "-movflags", "+faststart", mp4], check=True)
    webp = os.path.join(a.dest, "how-asrp-earns.loop.webp")
    # animated WebP written with Pillow (many FFmpeg builds have no WebP encoder): 12 frames a second, 800x450
    tmp = os.path.join(a.work, "loop_frames")
    os.makedirs(tmp, exist_ok=True)
    for f in os.listdir(tmp):
        os.remove(os.path.join(tmp, f))
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", mp4, "-vf", "fps=12,scale=800:450:flags=lanczos", os.path.join(tmp, "l_%04d.png")], check=True)
    ims = [Image.open(os.path.join(tmp, f)).convert("RGB") for f in sorted(os.listdir(tmp))]
    ims[0].save(webp, save_all=True, append_images=ims[1:], duration=83, loop=0, quality=60, method=4)

    for lang in ("ru", "en"):
        head = {"ru": "# Как зарабатывает ASRP: текст диктора\n\nГолос синтезирован. Время указано от начала фильма.\n",
                "en": "# How ASRP earns: narration script\n\nThe voice is synthetic. Times are from the start of the film.\n"}[lang]
        rows = [head]
        for sc in tl["scenes"]:
            rows.append(f"\n## {mmss(sc['t0'])} · {sc['chapter'][lang]}\n")
            rows.append(" ".join(l[lang] for l in sc["lines"]))
        open(os.path.join(a.dest, f"how-asrp-earns.narration.{lang}.md"), "w", encoding="utf-8").write("\n".join(rows) + "\n")
    for name in sorted(os.listdir(a.dest)):
        print(f"{os.path.getsize(os.path.join(a.dest, name)):>10}  {name}")


if __name__ == "__main__":
    main()
