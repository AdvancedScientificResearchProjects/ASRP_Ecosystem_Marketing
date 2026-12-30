"""Motion-graphics pass: draws the text of one language over the rendered frames and writes a silent video.

    python3 tools/video/overlay.py --work DIR --lang ru --out DIR/picture.ru.mp4 [--timing DIR/timing.json]
    python3 tools/video/overlay.py --work DIR --lang en --png 1234 --out frame.png        # one frame, for review

The 3D frames carry no text, so the same render serves both languages. Label positions come
from the anchors written by scene.py. Stage words and colours are those of the wheel figure:
running / built / in development / planned.
"""
import argparse
import glob
import json
import math
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import film  # noqa: E402

C = {"bg": (11, 18, 32), "panel": (18, 30, 52), "border": (42, 59, 94), "text": (232, 238, 248), "muted": (165, 180, 206),
     "sky": (56, 189, 248), "indigo": (129, 140, 248), "green": (52, 211, 153), "gold": (251, 191, 36), "grey": (148, 163, 184)}
STAGE_COLOR = {"on": "green", "built": "sky", "dev": "indigo", "plan": "grey"}
W, H = 1920, 1080


def font_path(bold=False):
    """DejaVu Sans, the first family of the theme's font stack (shipped with matplotlib under the DejaVu licence)."""
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for base in (os.environ.get("FILM_FONTS", ""), os.path.join(HERE, "fonts")):
        if base and os.path.exists(os.path.join(base, name)):
            return os.path.join(base, name)
    import matplotlib
    return os.path.join(os.path.dirname(matplotlib.__file__), "mpl-data", "fonts", "ttf", name)


_F = {}


def font(size, bold=False):
    k = (size, bold)
    if k not in _F:
        _F[k] = ImageFont.truetype(font_path(bold), size)
    return _F[k]


def tw(text, f):
    return f.getlength(text)


def wrap(text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(t, f) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


class Overlay:
    def __init__(self, work, lang, timing=None, story=None):
        self.work, self.lang = work, lang
        self.tl = film.load(story, timing)
        mw = json.load(open(os.path.join(HERE, "..", "..", "docs", "data", "money_wheel.json"), encoding="utf-8"))
        self.stage_word = {k: v[lang] for k, v in mw["stages"].items()}
        self.anch = {}
        for p in sorted(glob.glob(os.path.join(work, "anchors_*.json"))):
            for k, v in json.load(open(p)).items():
                self.anch[int(k)] = v
        self.level = {}

    def scene_at(self, frame):
        for sc in self.tl["scenes"]:
            if sc["f0"] <= frame < sc["f1"]:
                return sc
        return self.tl["scenes"][-1]

    # ---- a label chip: title, optional note, optional stage line
    def chip_size(self, lab, big=False):
        ft = font(40 if big else 31, True)
        fn = font(24)
        title = lab[self.lang]
        note = lab.get("note_" + self.lang)
        st = lab.get("stage")
        lines = [(title, ft)]
        w = tw(title, ft)
        h = (48 if big else 38)
        note_lines = []
        if note:
            note_lines = wrap(note, fn, 430)
            for ln in note_lines:
                w = max(w, tw(ln, fn))
            h += 31 * len(note_lines)
        if st:
            w = max(w, 30 + tw(self.stage_word[st], fn))
            h += 33
        return int(w + 36), int(h + 22), note_lines

    def draw_chip(self, d, cx, cy, lab, alpha=1.0, big=False, hot=True):
        w, h, note_lines = self.chip_size(lab, big)
        x0 = int(max(16, min(W - w - 16, cx - w / 2)))
        y0 = int(max(98, min(H - h - 70, cy - h / 2)))
        a = int(235 * alpha)
        st = lab.get("stage")
        edge = C["gold"] if lab.get("gold") or big else (C[STAGE_COLOR[st]] if st else C["border"])
        d.rounded_rectangle((x0, y0, x0 + w, y0 + h), 12, fill=C["bg"] + (int(238 * alpha),), outline=edge + (int((255 if hot else 150) * alpha),), width=2)
        y = y0 + 9
        ft = font(40 if big else 31, True)
        col = C["gold"] if (lab.get("gold") or big) else C["text"]
        d.text((x0 + 18, y), lab[self.lang], font=ft, fill=col + (int(255 * alpha),))
        y += 48 if big else 38
        fn = font(24)
        for ln in note_lines:
            d.text((x0 + 18, y), ln, font=fn, fill=C["muted"] + (int(255 * alpha),))
            y += 31
        if st:
            sc = C[STAGE_COLOR[st]]
            self.stage_dot(d, x0 + 28, y + 15, st, sc, alpha)
            d.text((x0 + 46, y), self.stage_word[st], font=fn, fill=sc + (int(255 * alpha),))
        return (x0, y0, x0 + w, y0 + h)

    @staticmethod
    def stage_dot(d, x, y, st, col, alpha=1.0):
        """Stage icon as in the figure: full dot, ringed dot, half dot, dotted ring (never colour alone)."""
        a = int(255 * alpha)
        r = 9
        if st == "on":
            d.ellipse((x - r, y - r, x + r, y + r), fill=col + (a,))
        elif st == "built":
            d.ellipse((x - r, y - r, x + r, y + r), outline=col + (a,), width=3)
            d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=col + (a,))
        elif st == "dev":
            d.ellipse((x - r, y - r, x + r, y + r), outline=col + (a,), width=2)
            d.pieslice((x - r, y - r, x + r, y + r), 90, 270, fill=col + (a,))
        else:
            for i in range(8):
                ang = i * math.pi / 4
                px, py = x + r * math.cos(ang), y + r * math.sin(ang)
                d.ellipse((px - 2, py - 2, px + 2, py + 2), fill=col + (a,))

    def legend(self, d, alpha):
        fn = font(22)
        x, y = 40, H - 46
        total = sum(46 + tw(self.stage_word[s], fn) for s in ("on", "built", "dev", "plan"))
        d.rounded_rectangle((24, y - 9, 24 + total + 14, y + 36), 10, fill=C["bg"] + (int(200 * alpha),))
        for st in ("on", "built", "dev", "plan"):
            col = C[STAGE_COLOR[st]]
            self.stage_dot(d, x + 10, y + 13, st, col, alpha)
            d.text((x + 28, y), self.stage_word[st], font=fn, fill=col + (int(255 * alpha),))
            x += 46 + tw(self.stage_word[st], fn)

    def chapter(self, d, sc, alpha):
        txt = sc.get("chapter", {}).get(self.lang, "")
        if not txt:
            return
        f = font(26, True)
        d.rounded_rectangle((24, 34, 76 + tw(txt.upper(), f), 86), 10, fill=C["bg"] + (int(200 * alpha),))
        d.rectangle((40, 44, 44, 76), fill=C["sky"] + (int(255 * alpha),))
        d.text((58, 44), txt.upper(), font=f, fill=C["muted"] + (int(255 * alpha),))

    def title(self, d, sc, t, y=800, f=None):
        a = ease(t / 0.12) * (1 - ease((t - 0.88) / 0.12))
        if sc["kind"] == "outro":
            a = ease(t / 0.25)
        ft = font(76, True)
        title = sc["title"][self.lang]
        sub = sc.get("sub", {}).get(self.lang)
        cards = sc.get("cards")
        if cards and f is not None:             # the opening: one statement per sentence, then the film title
            cues = [film.cue(sc, c) for c in cards] + [film.cue(sc, {"line": sc.get("title_line", len(sc["lines"]) - 1)})]
            k = max([i for i, c in enumerate(cues) if f >= c] or [0])
            start = cues[k] if f >= cues[0] else sc["f0"]
            end = cues[k + 1] if k + 1 < len(cues) else sc["f1"]
            a = ease((f - start) / 9.0) * (1 - ease((f - (end - 8)) / 8.0))
            if k < len(cards):
                ft = font(58, True)
                title, sub = cards[k][self.lang], cards[k].get("sub_" + self.lang)
        lines = wrap(title, ft, 1320 if (cards and ft.size == 58) else W - 240)
        yy = y - (len(lines) - 1) * 46
        top = yy - 90
        for row in range(top, H, 4) if a > 0.004 else ():   # a dark band under the title so it reads over the bright rails
            k = min(1.0, (row - top) / 110.0)
            d.rectangle((0, row, W, row + 4), fill=C["bg"] + (int(205 * k * a),))
        for ln in lines:
            d.text(((W - tw(ln, ft)) / 2 + 3, yy + 3), ln, font=ft, fill=(0, 0, 0, int(160 * a)))
            d.text(((W - tw(ln, ft)) / 2, yy), ln, font=ft, fill=C["text"] + (int(255 * a),))
            yy += 92
        if sub:
            fs = font(34)
            d.text(((W - tw(sub, fs)) / 2, yy + 8), sub, font=fs, fill=C["gold"] + (int(255 * a),))

    def frame(self, f, base=None):
        sc = self.scene_at(f)
        t = (f - sc["f0"]) / max(1, sc["frames"] - 1)
        img = base if base is not None else Image.open(os.path.join(self.work, "frames", f"f_{f:05d}.png")).convert("RGB")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        an = self.anch.get(f, {})
        kind = sc["kind"]
        fade_in = ease((f - sc["f0"]) / 10.0)
        if kind in ("title", "idea", "outro"):
            tt = t
            if sc.get("flow"):                  # the title makes room for the chain
                end = (film.cue(sc, sc["flow"][0]) - 6 - sc["f0"]) / sc["frames"]
                tt = min(0.87, t) if t < end - 0.02 else 0.88 + 0.12 * min(1.0, (t - (end - 0.02)) / 0.02)
            self.title(d, sc, tt, f=f)
        self.chapter(d, sc, fade_in if kind != "title" else 0.0)
        if kind not in ("title",):
            self.legend(d, 1.0)
        placed = []
        if sc.get("flow"):                      # a small 2D chain over the empty disc: course -> diploma -> roles
            gone = 1 - ease((f - (sc["f1"] - 8)) / 8.0)
            boxes = {}
            for it in sc["flow"]:
                on = film.cue(sc, it)
                if f < on:
                    continue
                al = ease((f - on) / 10.0) * gone
                boxes[it["id"]] = (self.draw_chip(d, it["x"], it["y"], it, al), al)
            for it in sc["flow"]:
                src = it.get("from")
                if src in boxes and it["id"] in boxes:
                    (ax0, ay0, ax1, ay1), _ = boxes[src]
                    (bx0, by0, bx1, by1), al = boxes[it["id"]]
                    p0, p1 = (ax1 + 8, (ay0 + ay1) / 2), (bx0 - 14, (by0 + by1) / 2)
                    col = C[STAGE_COLOR[it.get("link", it.get("stage", "plan"))]] + (int(255 * al),)
                    n = max(2, int(math.hypot(p1[0] - p0[0], p1[1] - p0[1]) / 16))
                    solid = it.get("link", it.get("stage")) in ("on", "built")
                    for k in range(n):
                        if solid or k % 2 == 0:
                            q0 = (p0[0] + (p1[0] - p0[0]) * k / n, p0[1] + (p1[1] - p0[1]) * k / n)
                            q1 = (p0[0] + (p1[0] - p0[0]) * (k + 1) / n, p0[1] + (p1[1] - p0[1]) * (k + 1) / n)
                            d.line((q0, q1), fill=col, width=5)
                    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
                    d.polygon([(p1[0] + 12 * math.cos(ang), p1[1] + 12 * math.sin(ang)),
                               (p1[0] - 10 * math.cos(ang) + 11 * math.sin(ang), p1[1] - 10 * math.sin(ang) - 11 * math.cos(ang)),
                               (p1[0] - 10 * math.cos(ang) - 11 * math.sin(ang), p1[1] - 10 * math.sin(ang) + 11 * math.cos(ang))], fill=col)
        if kind in ("station", "split", "bridge"):
            for i, lab in enumerate(sc.get("labels", [])):
                f_on, f_off = film.cue(sc, lab), film.cue_until(sc, lab)
                if f < f_on or f >= f_off or lab["anchor"] not in an:
                    continue
                a = ease((f - f_on) / 9.0) * (1 - ease((f - (f_off - 8)) / 8.0)) * (1 - ease((f - (sc["f1"] - 8)) / 8.0))
                bx, by, tx, ty, _ = an[lab["anchor"]]
                px, py = tx * W, ty * H
                w, h, _ = self.chip_size(lab, lab.get("big"))
                cx, cy = px, py - 30 - h / 2
                key = (sc["id"], i)
                if key not in self.level:
                    x0c = max(16, min(W - w - 16, cx - w / 2))
                    y0c = max(98, min(H - h - 70, cy - h / 2))
                    lvl, rect = 0, (x0c, y0c, x0c + w, y0c + h)
                    while any(not (rect[2] < r[0] - 8 or rect[0] > r[2] + 8 or rect[3] < r[1] - 8 or rect[1] > r[3] + 8) for r in placed) and lvl < 6:
                        lvl += 1
                        rect = (rect[0], rect[1] - (h + 12), rect[2], rect[3] - (h + 12))
                    self.level[key] = lvl
                cy -= self.level[key] * (h + 12)
                d.line((px, py - 4, px, cy + h / 2), fill=C["muted"] + (int(170 * a),), width=2)
                d.ellipse((px - 4, py - 8, px + 4, py), fill=C["text"] + (int(255 * a),))
                placed.append(self.draw_chip(d, cx, cy, lab, a, lab.get("big")))
        if kind == "loop":
            cues = film.cue_frames(sc)
            ctr = an.get(f"{sc['id']}:centre")
            vis = ease((f - sc["f0"]) / 12.0) * (1 - ease((f - (sc["f1"] - 9)) / 9.0))
            if ctr:
                cxs, cys = ctr[0] * W, ctr[1] * H
                num = str(sc.get("n", ""))
                fb = font(150, True)
                d.text((cxs - tw(num, fb) / 2, cys - 118), num, font=fb, fill=C["gold"] + (int(70 * vis),))
                rl = sc.get("ring", {}).get(self.lang)
                if sc.get("vision"):
                    rl = "Долгосрочное видение. Не продукт, не прогноз и не предложение." if self.lang == "ru" else "Long-term vision. Not a product, not a forecast, not an offer."
                top = an.get(f"{sc['id']}:ring")
                if rl and top:
                    fr = font(26, True)
                    x, y = W / 2 - tw(rl, fr) / 2, 962
                    d.rounded_rectangle((x - 14, y - 6, x + tw(rl, fr) + 14, y + 38), 10, fill=C["bg"] + (int(235 * vis),), outline=C["indigo"] + (int(255 * vis),), width=2)
                    d.text((x, y), rl, font=fr, fill=(196, 190, 255, int(255 * vis)))
            cur = max([i for i, c in enumerate(cues) if f >= c] or [-1])
            for i, stp in enumerate(sc["steps"]):
                key = f"{sc['id']}:{i}"
                if f < cues[i] or key not in an or not ctr:
                    continue
                a = ease((f - cues[i]) / 9.0) * vis
                bx, by, tx, ty, _ = an[key]
                dx, dy = bx - ctr[0], (by - ctr[1]) * H / W
                n = math.hypot(dx, dy) or 1.0
                dx, dy = dx / n, dy / n
                px, py = (bx + tx) / 2 * W, (by + ty) / 2 * H
                w, h, _ = self.chip_size(stp)
                ext = min((w / 2) / max(abs(dx), 1e-3), (h / 2) / max(abs(dy), 1e-3))
                push = 118
                cx, cy = px + dx * (push + ext), py + dy * (push + ext)
                self.draw_chip(d, cx, cy, stp, a * (1.0 if i == cur else 0.92), hot=(i == cur))
        img = img.convert("RGBA")
        img.alpha_composite(ov)
        img = img.convert("RGB")
        # dips at the start, at the end and at hard cuts
        dip = 1.0
        if sc["kind"] in ("bridge", "outro") or sc is self.tl["scenes"][0]:
            dip = min(dip, ease((f - sc["f0"]) / 12.0))
        nxt = next((s for s in self.tl["scenes"] if s["f0"] == sc["f1"]), None)
        if nxt is not None and nxt["kind"] in ("bridge", "outro"):
            dip = min(dip, ease((sc["f1"] - 1 - f) / 9.0))
        if nxt is None:
            dip = min(dip, ease((sc["f1"] - 1 - f) / 30.0))
        if dip < 0.999:
            img = Image.blend(Image.new("RGB", (W, H), C["bg"]), img, dip)
        return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--lang", default="ru")
    ap.add_argument("--timing")
    ap.add_argument("--story")
    ap.add_argument("--out", required=True)
    ap.add_argument("--png", type=int)
    ap.add_argument("--range", type=int, nargs=2)
    ap.add_argument("--crf", type=int, default=16)
    a = ap.parse_args()
    o = Overlay(a.work, a.lang, a.timing, a.story)
    if a.png:
        o.frame(a.png).save(a.out)
        return
    f0, f1 = a.range or (1, o.tl["frames"])
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(film.FPS), "-i", "-",
           "-c:v", "libx264", "-preset", "medium", "-crf", str(a.crf), "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
           "-color_trc", "bt709", "-movflags", "+faststart", a.out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    last = None
    for f in range(f0, f1 + 1):
        path = os.path.join(a.work, "frames", f"f_{f:05d}.png")
        if os.path.exists(path):
            last = o.frame(f)
        elif last is None:
            raise SystemExit(f"missing frame {f}")
        p.stdin.write(last.tobytes())
        if f % 300 == 0:
            print("overlay", a.lang, f, flush=True)
    p.stdin.close()
    p.wait()


if __name__ == "__main__":
    main()
