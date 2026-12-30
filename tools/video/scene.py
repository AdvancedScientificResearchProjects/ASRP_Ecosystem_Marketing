"""Builds the film world in Blender and renders frames (picture only, no text).

    blender -b -P tools/video/scene.py -- --out DIR [--timing timing.json] [--frames A B] [--every N]
            [--res 1920 1080] [--samples 24] [--stills 120,900,...]

The animation is procedural: pose(frame) places every moving object, so any frame range
can be rendered on its own and several Blender processes can share the film. For every
rendered frame the screen positions of the label anchors are written next to the image
(anchors_A_B.json); overlay.py draws the text from them, once per language.
"""
import json
import math
import os
import sys
import time

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import film            # noqa: E402
import stage as S      # noqa: E402
import world as W      # noqa: E402
from world import R, DECK_Z, polar, station  # noqa: E402


def args():
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    o = {"out": "/tmp/film", "timing": None, "frames": None, "every": 1, "res": (1920, 1080), "samples": 24, "stills": None, "story": None}
    i = 0
    while i < len(a):
        k = a[i].lstrip("-")
        if k == "frames":
            o[k] = (int(a[i + 1]), int(a[i + 2])); i += 3
        elif k == "res":
            o[k] = (int(a[i + 1]), int(a[i + 2])); i += 3
        elif k in ("every", "samples"):
            o[k] = int(a[i + 1]); i += 2
        elif k == "stills":
            o[k] = [int(x) for x in a[i + 1].split(",")]; i += 2
        else:
            o[k] = a[i + 1]; i += 2
    return o


# ---------------------------------------------------------------- small maths
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(t):
    t = clamp(t)
    return t * t * (3 - 2 * t)


def lerp(a, b, t):
    return a + (b - a) * t


def pop(frame, cue, d=11):
    """Scale of an object that pops in at frame cue (small overshoot)."""
    t = (frame - cue) / d
    if t <= 0:
        return 0.0
    if t >= 1:
        return 1.0
    s = ease(t)
    return s * (1 + 0.18 * math.sin(math.pi * t))


def setscale(o, s):
    s = max(s, 1e-4)
    o.scale = (s, s, s)


# ---------------------------------------------------------------- camera poses (polar: r, angle, z; target r, angle, z; lens)
def P(r, a, z, tr, ta, tz, lens=40, f=4.0):
    return dict(r=r, a=a, z=z, tr=tr, ta=ta, tz=tz, lens=lens, f=f)


def st_angle(k):
    """Station angle on the camera's continuous clockwise path (station 1 = -234)."""
    return -234 - 72 * (k - 1)


def ST(k, da=0.0):
    a = st_angle(k) + da
    if k in (1, 3):      # stations with a fan of objects on the apron: stand further back
        return P(25.0, a, 6.6, 10.4, st_angle(k) + da * 0.4, 0.6, 36, 4.0)
    return P(20.5, a, 5.2, 9.9, st_angle(k) + da * 0.4, 0.7, 40, 4.0)


WIDE = P(27, -90, 13, 2.5, -90, 0, 32, 5.6)
LOOPCAM = P(15.4, -90, 15.4, 1.1, -90, 0.0, 34, 5.6)


def cam_keys(sc, prev):
    """Camera keys of a scene: list of (t, pose). prev = last pose of the previous scene."""
    k = sc["kind"]
    if k == "title":
        return [(0, P(35, -82, 18, 2.5, -90, 0, 32, 5.6)), (1, WIDE)]
    if k == "station":
        n = sc["k"]
        return [(0, prev), (0.34, ST(n, 7)), (1, ST(n, -5))]
    if k == "split":
        a = st_angle(4)
        return [(0, prev), (0.24, P(19.6, a + 5, 5.6, 10.3, a, 0.3, 46, 4.0)), (1, P(19.2, a - 4, 5.4, 10.3, a, 0.3, 46, 4.0))]
    if k == "idea":
        p = dict(LOOPCAM); p["a"] = -450; p["r"] = 22; p["z"] = 19
        q = dict(LOOPCAM); q["a"] = -450
        return [(0, prev), (0.45, p), (1, q)]
    if k == "loop":
        d = 5 if sc.get("n", 1) % 2 else -5
        p = dict(LOOPCAM); p["a"] = -450 - d
        q = dict(LOOPCAM); q["a"] = -450 + d; q["r"] = 14.8
        return [(0, p), (1, q)]
    if k == "bridge":
        return [(0, P(13.0, -99, DECK_Z + 2.1, 2.2, -90, DECK_Z + 0.7, 24, 4.0)), (1, P(12.6, -81, DECK_Z + 2.2, 2.2, -90, DECK_Z + 0.7, 24, 4.0))]
    if k == "outro":
        return [(0, P(27, -96, 11, 1.5, -90, 0, 32, 5.6)), (1, P(37, -84, 19, 1.5, -90, 0, 32, 5.6))]
    return [(0, WIDE), (1, WIDE)]


def cam_pose(keys, t):
    for (t0, p0), (t1, p1) in zip(keys, keys[1:]):
        if t <= t1 or (t1 == keys[-1][0]):
            u = ease((t - t0) / max(1e-6, t1 - t0))
            return {k: lerp(p0[k], p1[k], u) for k in p0}
    return keys[-1][1]


# ---------------------------------------------------------------- build
class Film:
    def __init__(self, o):
        self.o = o
        self.tl = film.load(o["story"], o["timing"])
        self.M = W.materials()
        mw = json.load(open(os.path.join(HERE, "..", "..", "docs", "data", "money_wheel.json"), encoding="utf-8"))
        self.node_stage = {n["id"]: n["stage"] for n in mw["nodes"]}
        M = self.M
        S.build_floor(M)
        self.arc_stage = self.tl["meta"].get("arc_stage", ["on", "built", "built", "plan", "on"])
        S.build_wheel(M, self.arc_stage)
        self.A = S.build_stations(M, self.node_stage)
        self.B = S.build_bridge(M)
        self.L = S.build_lights()
        self.key_fill = S.irradiance_ratio(self.L)
        self.sc = S.setup_render(o["res"][0], o["res"][1], o["samples"])
        self.cam, self.tgt = S.make_camera(40)
        # anchors: name -> (object, top height above its origin)
        self.anchor = {k: (v, 1.9) for k, v in self.A.items()}
        for k in ("attention", "account", "sale", "payment", "research"):
            self.anchor[k] = (self.A[k], 2.3)
        self.anchor["tray_author"] = (self.A["tray_author"], 0.9)
        self.anchor["tray_platform"] = (self.A["tray_platform"], 0.9)
        self.anchor["aion_helm"] = (self.B["helm"], 3.1)
        ea = W.empty("anchor_agents", polar(6.2, 205, DECK_Z)); ef = W.empty("anchor_facts", polar(6.4, 335, DECK_Z))
        self.anchor["agents"] = (ea, 1.0)
        self.anchor["facts"] = (ef, 1.5)
        self._moving()
        self._loops()
        self._heights()
        # camera keys per scene
        prev = WIDE
        self.keys = {}
        for sc in self.tl["scenes"]:
            ks = cam_keys(sc, prev)
            self.keys[sc["id"]] = ks
            prev = ks[-1][1]

    # ---- moving parts of the wheel
    def _moving(self):
        M = self.M
        self.carrier = W.empty("coin_carrier")
        self.coin = W.m_coin(M, "ride_coin", r=0.3)
        self.coin.parent = self.carrier
        self.coin.location = (R, 0, S.COIN_Z + 0.12)
        self.hollow = W.m_coin(M, "ride_hollow", r=0.3, hollow=True)
        self.hollow.parent = self.carrier
        self.hollow.location = (R, 0, S.COIN_Z + 0.12)
        self.anchor["coin"] = (self.hollow, 0.5)
        # traffic dots on the rails: white = attention, gold = money; none on planned or in-development arcs
        self.dots = []
        kinds = ["white", "white", "gold", None, "white"]
        for i, kind in enumerate(kinds):
            if kind is None or self.arc_stage[i] not in ("on", "built"):
                continue
            for j in range(4):
                d = W.sphere(f"dot{i}_{j}", (0, 0, 0), 0.07, M["e_white" if kind == "white" else "e_gold"], seg=10)
                self.dots.append((d, i, j))
        # attention pulses from the six sources to station 1
        self.pulses = []
        for name in ("src_journal", "src_media", "src_social", "src_press", "src_geo", "src_bot"):
            for j in range(3):
                d = W.sphere(f"pulse_{name}_{j}", (0, 0, 0), 0.06, M["e_white"], seg=10)
                self.pulses.append((d, name, j))
        # the payment example: five coins, four to the author, one to the platform
        self.stack = []
        for j in range(5):
            c = W.m_coin(M, f"stack{j}", r=0.34, t=0.09)
            self.stack.append(c)
        e = W.empty("anchor_stack", station(4, z=0.58))
        self.anchor["stack"] = (e, 1.2)
        self.atom_rings = [bpy.data.objects[n] for n in self.A["research"]["rings"]]
        self.helm_spin = bpy.data.objects[self.B["helm"]["spin"]]

    # ---- contours and lines on the stage disc
    def _loops(self):
        M = self.M
        self.loops = {}
        for sc in self.tl["scenes"]:
            if sc["kind"] != "loop":
                continue
            steps = sc["steps"]
            n = len(steps)
            angs, r = film.loop_layout(n, sc.get("closed", True))
            root = W.empty("loop_" + sc["id"])
            groups, coins = [], []
            for i, stp in enumerate(steps):
                g = W.empty(f"{sc['id']}_g{i}")
                g.parent = root
                p = polar(r, angs[i])
                g.location = (p.x, p.y, 0.0)
                ped = W.m_pedestal(M, f"{sc['id']}_ped{i}", r=0.8, h=0.2, stage=stp["stage"])
                ped.parent = g
                fn = W.MODELS[stp["model"]]
                obj = fn(M, f"{sc['id']}_m{i}", **stp.get("kw", {}))
                obj.parent = g
                obj.location = (0, 0, 0.2)
                obj.scale = (1.75, 1.75, 1.75)
                if stp["stage"] in ("plan", "dev"):
                    W.ghostify(obj, M, stp["stage"])
                groups.append(g)
                self.anchor[f"{sc['id']}:{i}"] = (g, 2.1)
                c = None
                if stp.get("pays") and stp["stage"] in ("on", "built"):   # gold only where the link runs or is built
                    c = W.m_coin(M, f"{sc['id']}_pay{i}", r=0.3)
                    c.parent = g
                    c.location = (0.0, -1.05, 0.9)
                coins.append(c)
            links = sc.get("links", [])
            gap = math.degrees(math.asin(min(0.99, 0.95 / r)))
            m = n if sc.get("closed", True) else n - 1
            parts = []
            for i in range(m):
                a0 = angs[i] - gap
                a1 = angs[(i + 1) % n] + gap
                if a1 > a0:
                    a1 -= 360
                stg = links[i] if i < len(links) else "plan"
                if stg == "none":
                    continue
                mat = M["e_" + W.STAGE_COLOR[stg]]
                parts += W.arc_strip(f"{sc['id']}_l{i}", r, a0, a1, 0.14, 0.012, mat, W.STYLE[stg], height=0.02)
                tip = polar(r, a1 + 1.5, 0.012)
                parts.append(W.prism(f"{sc['id']}_ar{i}", (tip.x, tip.y, tip.z), 0.22, 0.02, 3, mat, bevel=0, rot=(0, 0, math.radians(a1 - 90))))
            if sc.get("vision") or sc.get("ring"):     # a container (GMS) or the long-term vision: a dashed indigo halo around the contour
                parts += W.arc_strip(f"{sc['id']}_vis", r + 1.75, 0, 360, 0.05, 0.012, M["e_indigo"], "dash", height=0.02)
            rails = W.join(parts, f"{sc['id']}_rails")
            rails.parent = root
            tok = W.m_person(M, f"{sc['id']}_token")
            tok.parent = root
            halo = W.ring(f"{sc['id']}_halo", (0, 0, 0.2), 0.26, 0.02, M["e_gold"], parent=tok, tseg=6)
            rtop = W.empty(f"{sc['id']}_ringtop", polar(r + 1.75, 90))
            rtop.parent = root
            self.anchor[f"{sc['id']}:ring"] = (rtop, 0.0)
            ctr = W.empty(f"{sc['id']}_centre")
            ctr.parent = root
            self.anchor[f"{sc['id']}:centre"] = (ctr, 0.0)
            self.loops[sc["id"]] = dict(root=root, groups=groups, coins=coins, angs=angs, r=r, tok=tok, halo=halo, n=n,
                                        closed=sc.get("closed", True), cues=film.cue_frames(sc), links=links)

    def _heights(self):
        """Label anchors sit just above the real top of each object (from its bounding boxes)."""
        bpy.context.view_layer.update()
        for k, (o, h) in list(self.anchor.items()):
            zs = []
            for c in [o] + list(o.children_recursive):
                if c.type == "MESH":
                    zs += [(c.matrix_world @ Vector(b)).z for b in c.bound_box]
            if zs and not k.endswith(":centre") and not k.endswith(":ring"):
                self.anchor[k] = (o, max(zs) - o.matrix_world.translation.z + 0.12)

    # ---- the pose of everything at a frame
    def scene_at(self, frame):
        for sc in self.tl["scenes"]:
            if sc["f0"] <= frame < sc["f1"]:
                return sc
        return self.tl["scenes"][-1]

    def pose(self, frame):
        sc = self.scene_at(frame)
        t = (frame - sc["f0"]) / max(1, sc["frames"] - 1)
        kind = sc["kind"]
        # camera
        p = cam_pose(self.keys[sc["id"]], t)
        c = polar(p["r"], p["a"], p["z"])
        self.cam.location = c
        self.tgt.location = polar(p["tr"], p["ta"], p["tz"])
        self.cam.data.lens = p["lens"]
        self.cam.data.dof.aperture_fstop = p["f"]
        # riding coin
        gold, hollow, ang = 0.0, 0.0, 126.0
        if kind in ("station", "split"):
            k = sc["k"]
            a_to = W.STATION_ANGLE[0] - 72 * (k - 1)
            a_from = a_to + 72
            u = ease(t / 0.34)
            ang = lerp(a_from - 11, a_to + (0 if k == 4 else 11), u) if k != 1 else lerp(a_from - 11, a_to + 11, u)
            stage_in = self.arc_stage[(k - 2) % 5]
            vis = ease(t / 0.05) * (1 - ease((t - 0.9) / 0.1)) if k != 4 else ease(t / 0.05) * (1 - ease((t - 0.3) / 0.04))
            if k == 1:
                vis = 0.0          # research -> attention carries publications, not money
            if stage_in in ("on", "built"):
                gold = vis
            else:
                hollow = vis
        self.carrier.rotation_euler = (0, 0, math.radians(ang))
        spin = frame * 0.09
        self.coin.rotation_euler = (math.pi / 2, 0, spin)
        self.hollow.rotation_euler = (math.pi / 2, 0, spin)
        setscale(self.coin, gold)
        setscale(self.hollow, hollow)
        # rail traffic
        for d, i, j in self.dots:
            a0 = W.STATION_ANGLE[i] - 11.5
            u = ((frame / 70.0) + j / 4.0) % 1.0
            d.location = polar(R, a0 - (72 - 23) * u, S.RAIL_Z + 0.1)
            setscale(d, math.sin(math.pi * u) ** 0.5)
        beacon = station(1, z=1.5)
        for d, name, j in self.pulses:
            src = self.A[name].location
            u = ((frame / 55.0) + j / 3.0 + (hash(name) % 7) / 7.0) % 1.0
            q = Vector((lerp(src.x, beacon.x, u), lerp(src.y, beacon.y, u), 0.9 + 0.9 * math.sin(math.pi * u) + 0.6 * u))
            d.location = q
            setscale(d, math.sin(math.pi * u) ** 0.5)
        # idle motion
        for i, rg in enumerate(self.atom_rings):
            rg.rotation_euler = (0, 0, frame * (0.05 + 0.02 * i))
        self.helm_spin.rotation_euler = (0, 0, 0.5 * math.sin(frame / 50.0))
        # payment example
        s4 = next((s for s in self.tl["scenes"] if s["kind"] == "split"), None)
        base = station(4, z=0.6)
        for j, coin in enumerate(self.stack):
            if s4 is None or frame < s4["f0"] or frame >= s4["f1"] + 40:
                setscale(coin, 0)
                continue
            f_app = s4["f0"] + int(0.3 * s4["frames"]) + j * 3
            f_split = film.cue(s4, {"line": s4.get("split_line", 1), "dt": s4.get("split_dt", 2.0)}) + j * 5
            start = Vector((base.x, base.y, base.z + 0.06 + j * 0.1))
            if j < 4:
                tr = self.A["tray_author"].location
                end = Vector((tr.x + (0.38 if j % 2 else -0.38) * (1 if j < 2 else 0.0), tr.y + (0.0 if j < 2 else (0.36 if j == 2 else -0.36)), 0.22))
            else:
                tr = self.A["tray_platform"].location
                end = Vector((tr.x, tr.y, 0.22))
            u = ease((frame - f_split) / 28.0)
            q = start.lerp(end, u)
            q.z += 1.6 * math.sin(math.pi * u)
            coin.location = q
            coin.rotation_euler = (u * math.pi * 2, 0, 0)
            setscale(coin, pop(frame, f_app) * (1 - ease((frame - s4["f1"] - 20) / 20.0)))
        # contours
        for sid, L in self.loops.items():
            lsc = next(s for s in self.tl["scenes"] if s["id"] == sid)
            if frame < lsc["f0"] or frame >= lsc["f1"]:
                setscale(L["root"], 0)
                continue
            vis = ease((frame - lsc["f0"]) / 12.0) * (1 - ease((frame - (lsc["f1"] - 9)) / 9.0))
            setscale(L["root"], vis)
            cues = L["cues"]
            for i, g in enumerate(L["groups"]):
                setscale(g, pop(frame, cues[i] - 4))
                if L["coins"][i] is not None:
                    c = L["coins"][i]
                    setscale(c, pop(frame, cues[i] + 10) * (1 - ease((frame - cues[i] - 70) / 14.0)))
                    c.rotation_euler = (math.pi / 2, 0, frame * 0.12)
            # the person walks from step to step
            n, r, angs = L["n"], L["r"], L["angs"]
            close_f = lsc["f0"] + int(0.93 * lsc["frames"])
            idx, u = 0, 1.0
            for i in range(n):
                if frame >= cues[i] - 22:
                    idx, u = i, ease((frame - (cues[i] - 22)) / 22.0)
            a_prev = angs[idx - 1] if idx > 0 else angs[0]
            a_now = angs[idx]
            if a_now > a_prev:
                a_now -= 360
            a = lerp(a_prev, a_now, u)
            hop = math.sin(math.pi * u) * 0.55 if idx > 0 else 0.0
            done = 0.0
            closing_ok = L["closed"] and all(x in ("on", "built") for x in L["links"])
            if L["closed"] and frame >= close_f - 24:
                v = ease((frame - (close_f - 24)) / 24.0)
                a_last = angs[-1]
                a = lerp(a_last, angs[0] - 360, v)
                hop = math.sin(math.pi * v) * 0.55
                done = v if closing_ok else 0.0
            q = polar(r - 1.25, a, 0.02 + hop)
            L["tok"].location = q
            setscale(L["tok"], 1.7 * pop(frame, cues[0] - 2) * (1.0 + 0.3 * done))
            setscale(L["halo"], done)      # returns stronger only when every link of the contour runs or is built

    # ---- screen positions of the label anchors
    def anchors(self, frame):
        sc = self.scene_at(frame)
        bpy.context.view_layer.update()
        out = {}
        names = [l["anchor"] for l in sc.get("labels", [])]
        if sc["kind"] == "loop":
            names = [f"{sc['id']}:{i}" for i in range(len(sc["steps"]))] + [f"{sc['id']}:centre", f"{sc['id']}:ring"]
        for nm in set(names):
            if nm not in self.anchor:
                continue
            o, h = self.anchor[nm]
            base = o.matrix_world.translation
            pts = []
            for dz in (0.0, h):
                v = world_to_camera_view(self.sc, self.cam, base + Vector((0, 0, dz)))
                pts += [round(v.x, 5), round(1 - v.y, 5)]
            pts.append(round(v.z, 3))
            out[nm] = pts
        return out


def main():
    o = args()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    t0 = time.time()
    F = Film(o)
    tl = F.tl
    print(f"FILM frames={tl['frames']} duration={tl['duration']:.1f}s scenes={len(tl['scenes'])} key_to_fill={F.key_fill:.2f} build={time.time() - t0:.1f}s")
    os.makedirs(os.path.join(o["out"], "frames"), exist_ok=True)
    if o["stills"]:
        frames = o["stills"]
    else:
        a, b = o["frames"] or (1, tl["frames"])
        frames = list(range(a, b + 1, o["every"]))
    anchors = {}
    t1 = time.time()
    for n, f in enumerate(frames):
        path = os.path.join(o["out"], "frames", f"f_{f:05d}.png")
        bpy.context.scene.frame_set(f)
        F.pose(f)
        anchors[f] = F.anchors(f)
        if o.get("anchors") or (os.path.exists(path) and not o["stills"]):      # --anchors 1: caption positions only, no rendering
            continue
        F.sc.render.filepath = path
        bpy.ops.render.render(write_still=True)
        if n % 30 == 0:
            el = time.time() - t1
            print(f"RENDER {f} ({n + 1}/{len(frames)}) {el:.0f}s elapsed, {el / (n + 1):.2f} s/frame", flush=True)
    tag = "stills" if o["stills"] else f"{frames[0]:05d}_{frames[-1]:05d}"
    if o.get("anchors"):
        tag = "all_" + tag
    json.dump(anchors, open(os.path.join(o["out"], f"anchors_{tag}.json"), "w"))
    print(f"DONE {len(frames)} frames in {time.time() - t1:.0f}s")


main()
