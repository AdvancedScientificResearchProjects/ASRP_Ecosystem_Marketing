"""Shared timeline of the film (no Blender imports): reads the story and the narration timing.

story.json holds the scenes in order; every scene has the narration in Russian and English
(``vo``), an optional respelling for the speech engine (``say``), and what the picture shows.
timing.json is written by narrate.py: the measured length of every narration clip. The
picture is cut to the longer of the two languages, so both versions share one picture.
"""
import json
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30
LEAD, TAIL = 0.40, 0.55        # silence before and after the narration inside a scene, seconds
RU_WPS, EN_WPS = 2.05, 2.45    # fallback speaking rates, words per second, when no timing file exists


def spoken_words(text):
    """Rough count of spoken words: digits groups count as several words."""
    n = 0
    for tok in re.findall(r"[\w%$€.,-]+", text):
        if re.search(r"\d", tok):
            n += max(2, len(re.sub(r"\D", "", tok)))
        else:
            n += 1
    return n


GAP = 0.26                     # pause between two narration lines, seconds


def load(story_path=None, timing_path=None):
    """Timeline: every narration line gets a slot as long as the longer language, so both versions share one picture."""
    story = json.load(open(story_path or os.path.join(HERE, "story.json"), encoding="utf-8"))
    timing = {}
    if timing_path and os.path.exists(timing_path):
        timing = json.load(open(timing_path, encoding="utf-8"))
    t = 0.0
    out = []
    for sc in story["scenes"]:
        tm = timing.get(sc["id"], [])
        line_t, lens, x = [], [], 0.0
        for i, ln in enumerate(sc["lines"]):
            m = tm[i] if i < len(tm) else {}
            ru = m.get("ru") or spoken_words(ln["ru_say"]) / RU_WPS
            en = m.get("en") or spoken_words(ln["en_say"]) / EN_WPS
            line_t.append(x)
            lens.append({"ru": ru, "en": en})
            x += max(ru, en) + GAP
        dur = LEAD + x - GAP + TAIL + sc.get("hold", 0.0)
        frames = int(math.ceil(dur * FPS))
        s = dict(sc)
        s.update(t0=t, dur=frames / FPS, f0=int(round(t * FPS)) + 1, frames=frames, line_t=line_t, line_len=lens,
                 vo={"ru": " ".join(l["ru"] for l in sc["lines"]), "en": " ".join(l["en"] for l in sc["lines"])})
        s["f1"] = s["f0"] + frames          # exclusive
        out.append(s)
        t += frames / FPS
    return {"scenes": out, "frames": int(round(t * FPS)), "duration": t, "fps": FPS, "meta": story.get("meta", {})}


def cue(sc, item, key="line", dt_key="dt"):
    """Frame at which a label or a step appears: the start of its narration line plus dt seconds."""
    i = min(item.get(key, 0), len(sc["line_t"]) - 1)
    return sc["f0"] + int(round((LEAD + sc["line_t"][i] + item.get(dt_key, 0.0)) * FPS))


def cue_until(sc, item):
    if "until_line" in item:
        return cue(sc, {"line": item["until_line"]})
    return sc["f1"] + 1


def cue_frames(sc, n=None):
    return [cue(sc, st) for st in sc.get("steps", [])]


def loop_layout(n, closed=True):
    """Angles (degrees) and radius of the n steps of a contour on the stage disc, clockwise from the back left."""
    r = 3.5 if n <= 5 else (4.0 if n <= 7 else 4.5)
    if closed:
        a0, span = 126.0, 360.0
        return [a0 - span * i / n for i in range(n)], r
    a0, span = 200.0, 220.0       # an open road: an arc with a gap towards the camera
    return [a0 - span * i / max(1, n - 1) for i in range(n)], r
