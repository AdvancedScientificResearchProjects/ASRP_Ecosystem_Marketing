"""The permanent set of the film: wheel, stations, sources, points of sale, bridge deck, lights, render settings.

Imported by scene.py inside Blender. Stage of every link comes from docs/data/money_wheel.json,
so the rails of the wheel show the same stages as the figure on the page.
"""
import math

import bpy
from mathutils import Vector

import world as W
from world import R, DECK_Z, STATION_ANGLE, polar, station

RAIL_Z = 0.20        # channel floor of the wheel
COIN_Z = 0.36        # coin centre when riding the rail upright


def facing(pos, target=(0, 0, 0)):
    """Z rotation that turns a model's front (-Y) towards target."""
    d = Vector(target) - Vector(pos)
    return math.atan2(d.y, d.x) + math.pi / 2


def outward(pos):
    """Z rotation that turns a model's front (-Y) away from the wheel centre."""
    return math.atan2(pos[1], pos[0]) + math.pi / 2


def build_wheel(M, arc_stage):
    """Ring with a coin channel, five stations and the stage rails between them.

    arc_stage: list of five stage keys for arcs 1->2, 2->3, 3->4, 4->5, 5->1.
    """
    out = {}
    prof = [(7.15, 0.0), (8.85, 0.0), (8.85, 0.34), (8.52, 0.34), (8.52, RAIL_Z), (7.48, RAIL_Z), (7.48, 0.34), (7.15, 0.34)]
    out["ring"] = W.revolve("wheel_ring", prof, M["hull"], segments=160, bevel=0.03)
    # thin luminous lips so the ring reads in the dark
    W.ring("wheel_lip_o", (0, 0, 0.345), 8.69, 0.012, M["e_sky"], tseg=6, segments=160).scale = (1, 1, 0.6)
    W.ring("wheel_lip_i", (0, 0, 0.345), 7.31, 0.012, M["e_sky"], tseg=6, segments=160).scale = (1, 1, 0.6)
    # skirt and struts down to the bridge deck: one connected structure, nothing floats
    W.revolve("wheel_skirt", [(7.4, -0.5), (8.6, -0.5), (8.6, 0.0), (7.4, 0.0)], M["deck"], segments=160, bevel=0.03)
    for i in range(10):
        a = i * 36
        p = polar(8.0, a)
        W.box(f"strut{i}", (p.x, p.y, (DECK_Z - 0.5) / 2 - 0.0), (0.34, 0.34, -DECK_Z - 0.5 + 0.02), M["hull"], 0.04, rot=(0, 0, math.radians(a)))
        W.box(f"strut_led{i}", (polar(8.18, a).x, polar(8.18, a).y, (DECK_Z - 0.5) / 2), (0.02, 0.06, -DECK_Z - 1.2), M["e_sky"], 0, rot=(0, 0, math.radians(a)))
    # stations
    for k in range(1, 6):
        p = station(k)
        W.cyl(f"station{k}", (p.x, p.y, -0.05), 1.42, 0.62, M["hull_hi"], 0.05, segments=72, r2=1.3)
        W.ring(f"station{k}_trim", (p.x, p.y, 0.575), 1.2, 0.022, M["e_gold"], tseg=6, segments=72)
        W.cyl(f"station{k}_top", (p.x, p.y, 0.57), 1.12, 0.012, M["deck"], 0, segments=72)
    # rails between stations, drawn in the stage style of the figure
    gap = 11.5   # degrees hidden under a station
    for i in range(5):
        a0 = STATION_ANGLE[i] - gap
        a1 = STATION_ANGLE[i] - 72 + gap
        st = arc_stage[i]
        parts = W.arc_strip(f"rail{i + 1}", R, a0, a1, 0.2, RAIL_Z, M["e_" + W.STAGE_COLOR[st]], W.STYLE[st])
        out[f"rail{i + 1}"] = W.join(parts, f"rail{i + 1}")
    return out


def build_floor(M):
    # upper stage disc inside the wheel (the roads of the lines run on it)
    W.revolve("stage_disc", [(0.0, -0.3), (7.2, -0.3), (7.2, 0.0), (0.0, 0.0)], M["deck"], segments=160, bevel=0.02)
    for r in (2.2, 4.4, 6.6):
        W.ring(f"stage_groove{r}", (0, 0, 0.004), r, 0.008, M["hull_hi"], tseg=4, segments=128)
    # bridge deck one storey below
    W.revolve("bridge_deck", [(0.0, DECK_Z - 0.4), (11.5, DECK_Z - 0.4), (11.5, DECK_Z), (0.0, DECK_Z)], M["deck"], segments=160, bevel=0.05)
    W.ring("bridge_edge", (0, 0, DECK_Z + 0.01), 11.3, 0.02, M["e_indigo"], tseg=6, segments=160)
    # sea of darkness under everything
    W.revolve("ground", [(0.0, DECK_Z - 0.6), (90.0, DECK_Z - 0.6), (90.0, DECK_Z - 0.4), (0.0, DECK_Z - 0.4)], M["floor"], segments=64)
    # outer apron at wheel level for the sources and points of sale
    W.revolve("apron", [(8.85, -0.3), (13.2, -0.3), (13.2, 0.0), (8.85, 0.0)], M["deck"], segments=160, bevel=0.03)
    W.ring("apron_edge", (0, 0, 0.005), 13.05, 0.016, M["hull_hi"], tseg=6, segments=160)


def build_bridge(M):
    """Under the wheel: the helm (AION), 915 agents in 53 columns, 1,274 knowledge slabs."""
    out = {}
    helm = W.m_helm(M, "aion_helm")
    W.place(helm, (0, -4.6, DECK_Z), 0.0, 1.5)
    out["helm"] = helm
    # agents: 53 radial columns; 17 rows of 53 = 901, plus 14 in an 18th row = 915
    verts, faces = [], []

    def cube(cx, cy, cz, s, h, ang):
        c, sn = math.cos(ang), math.sin(ang)
        base = len(verts)
        for dz in (0, h):
            for dx, dy in ((-s, -s), (s, -s), (s, s), (-s, s)):
                verts.append((cx + dx * c - dy * sn, cy + dx * sn + dy * c, cz + dz))
        b = base
        faces.extend([(b, b + 3, b + 2, b + 1), (b + 4, b + 5, b + 6, b + 7), (b, b + 1, b + 5, b + 4), (b + 1, b + 2, b + 6, b + 5), (b + 2, b + 3, b + 7, b + 6), (b + 3, b, b + 4, b + 7)])

    n = 0
    tops_v, tops_f = [], []
    for row in range(18):
        cols = 53 if row < 17 else 14
        for c in range(cols):
            ang = math.radians(152 + (c + 0.5) * (106 / 53))      # sector on the left (-X) side
            r = 4.2 + row * 0.36
            x, y = r * math.cos(ang), r * math.sin(ang)
            cube(x, y, DECK_Z, 0.085, 0.2, ang)
            b = len(tops_v)
            s = 0.045
            ca, sa = math.cos(ang), math.sin(ang)
            for dx, dy in ((-s, -s), (s, -s), (s, s), (-s, s)):
                tops_v.append((x + dx * ca - dy * sa, y + dx * sa + dy * ca, DECK_Z + 0.203))
            tops_f.append((b, b + 1, b + 2, b + 3))
            n += 1
    out["agents_count"] = n
    out["agents"] = W.obj_from("agents", verts, faces, M["hull_hi"], smooth=False)
    out["agents_led"] = W.obj_from("agents_led", tops_v, tops_f, M["e_green"], smooth=False)
    # knowledge: 1,274 slabs = 7 shelves x 182
    verts, faces = [], []
    tv, tf = [], []
    k = 0
    for shelf in range(7):
        for c in range(182):
            ang = math.radians(282 + (c + 0.5) * (106 / 182))     # sector on the right (+X) side
            r = 4.4 + shelf * 0.9
            x, y = r * math.cos(ang), r * math.sin(ang)
            h = 0.5 + 0.22 * ((c * 7 + shelf * 3) % 5) / 4
            c2, s2 = math.cos(ang), math.sin(ang)
            base = len(verts)
            sx, sy = 0.16, 0.014     # radial depth, tangential thickness
            for dz in (0, h):
                for dx, dy in ((-sx, -sy), (sx, -sy), (sx, sy), (-sx, sy)):
                    verts.append((x + dx * c2 - dy * s2, y + dx * s2 + dy * c2, DECK_Z + dz))
            b = base
            faces.extend([(b, b + 3, b + 2, b + 1), (b + 4, b + 5, b + 6, b + 7), (b, b + 1, b + 5, b + 4), (b + 1, b + 2, b + 6, b + 5), (b + 2, b + 3, b + 7, b + 6), (b + 3, b, b + 4, b + 7)])
            b = len(tv)
            for dx, dy in ((-sx, -sy), (sx, -sy), (sx, sy), (-sx, sy)):
                tv.append((x + dx * c2 - dy * s2, y + dx * s2 + dy * c2, DECK_Z + h + 0.003))
            tf.append((b, b + 1, b + 2, b + 3))
            k += 1
    out["facts_count"] = k
    out["facts"] = W.obj_from("facts", verts, faces, M["hull_hi"], smooth=False)
    out["facts_led"] = W.obj_from("facts_led", tv, tf, M["e_sky"], smooth=False)
    return out


def build_stations(M, stage):
    """Hero objects on the five stations, six attention sources and five points of sale.

    stage: dict node id -> stage key (from money_wheel.json).
    Returns anchors: name -> object (for labels).
    """
    A = {}

    def put(kind, name, pos, rot, scale=1.0, st="on", ped=True, **kw):
        if ped:
            p = W.m_pedestal(M, name + "_ped", r=0.62 * scale, h=0.2, stage=st)
            W.place(p, (pos[0], pos[1], 0.0), 0)
        o = W.MODELS[kind](M, name, **kw)
        W.place(o, (pos[0], pos[1], 0.2 if ped else pos[2]), rot, scale)
        if st == "plan":
            W.ghostify(o, M, "plan")
        elif st == "dev":
            W.ghostify(o, M, "dev")
        A[name] = o
        return o

    # 1 attention: a beacon dish that gathers the six streams
    p = station(1, z=0.58)
    b = W.empty("beacon")
    W.cyl("beacon_col", (0, 0, 0), 0.09, 0.9, M["hull_hi"], 0.01, parent=b)
    W.ring("beacon_r1", (0, 0, 0.95), 0.42, 0.03, M["e_white"], parent=b, tseg=8)
    W.ring("beacon_r2", (0, 0, 0.95), 0.66, 0.016, M["e_white"], parent=b, tseg=8)
    W.sphere("beacon_core", (0, 0, 0.95), 0.16, M["e_white"], parent=b)
    W.place(b, p, 0)
    A["attention"] = b
    src = [("journal", "book", {"accent": "e_sky"}), ("media", "screen", {}), ("social", "screen", {"play": True}), ("press", "news", {}), ("geo", "chip", {}), ("bot", "phone", {})]
    for i, (nid, kind, kw) in enumerate(src):
        ang = 126 + 38 - i * 15.2          # fan on the apron outside station 1
        pos = polar(11.6, ang)
        put(kind, "src_" + nid, pos, outward(pos), 1.45, stage.get(nid, "on"), **kw)
    # 2 one account
    p = station(2, z=0.58)
    A["account"] = W.place(W.m_id_card(M, "asrp_id"), p, outward(p), 1.8)
    # 3 points of sale: a counter on the station, five stalls on the apron
    p = station(3, z=0.58)
    c = W.empty("counter")
    W.box("counter_b", (0, 0, 0.3), (1.3, 0.6, 0.6), M["hull"], 0.04, parent=c)
    W.box("counter_t", (0, 0, 0.62), (1.4, 0.7, 0.05), M["hull_hi"], 0.015, parent=c)
    W.box("counter_l", (0, -0.31, 0.45), (1.1, 0.01, 0.04), M["e_gold"], 0, parent=c)
    W.place(c, p, outward(p))
    A["sale"] = c
    stalls = [("school", "course", {}), ("shop", "crystal", {}), ("reading", "lockdoc", {}), ("art", "art", {}), ("donate", "heart", {})]
    for i, (nid, kind, kw) in enumerate(stalls):
        ang = -18 + 30 - i * 15
        pos = polar(11.6, ang)
        put(kind, "sale_" + nid, pos, outward(pos), 1.5, stage.get(nid, "on"), **kw)
    # 4 ecosystem payment: the splitter gate with two trays
    p = station(4, z=0.58)
    g = W.empty("splitter")
    for s in (-1, 1):
        W.box(f"gate_post{s}", (s * 0.62, 0, 0.55), (0.16, 0.3, 1.1), M["hull_hi"], 0.03, parent=g)
        W.box(f"gate_led{s}", (s * 0.535, -0.152, 0.55), (0.02, 0.006, 0.9), M["e_gold"], 0, parent=g)
    W.box("gate_beam", (0, 0, 1.16), (1.56, 0.34, 0.16), M["hull_hi"], 0.03, parent=g)
    W.box("gate_slot", (0, -0.172, 1.16), (0.9, 0.006, 0.05), M["e_gold"], 0, parent=g)
    W.place(g, p, 0.0)
    A["payment"] = g
    # trays in front of the station on the apron (towards the camera, -Y)
    ta = W.empty("tray_author")
    W.cyl("tray_author_b", (0, 0, 0), 0.95, 0.16, M["hull"], 0.03, parent=ta, segments=64)
    W.ring("tray_author_t", (0, 0, 0.16), 0.86, 0.02, M["e_gold"], parent=ta, tseg=6)
    W.place(ta, (station(4).x + 2.1, station(4).y - 2.2, 0.0), 0)
    A["tray_author"] = ta
    tp = W.empty("tray_platform")
    W.cyl("tray_platform_b", (0, 0, 0), 0.7, 0.16, M["hull_hi"], 0.03, parent=tp, segments=64)
    W.ring("tray_platform_t", (0, 0, 0.16), 0.62, 0.03, M["e_gold"], parent=tp, tseg=6)
    W.ring("tray_platform_t2", (0, 0, 0.16), 0.5, 0.012, M["e_gold"], parent=tp, tseg=6)
    W.place(tp, (station(4).x - 2.0, station(4).y - 2.2, 0.0), 0)
    A["tray_platform"] = tp
    # 5 research
    p = station(5, z=0.58)
    A["research"] = W.place(W.m_atom(M, "research_atom"), p, 0, 1.5)
    return A


def build_lights(target=(0, 0, 0)):
    """Key, fill and rim. Returns their data for the key-to-fill check of the lighting stage."""
    def area(name, loc, look, power, size, color):
        d = bpy.data.lights.new(name, "AREA")
        d.energy, d.size, d.color = power, size, color
        d.shape = "DISK"
        o = bpy.data.objects.new(name, d)
        bpy.context.scene.collection.objects.link(o)
        o.location = loc
        o.rotation_euler = (Vector(look) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        return o

    key = area("key", (-9, -16, 17), (0, -2, 0), 4200, 10, (0.86, 0.92, 1.0))
    fill = area("fill", (17, -12, 8), (0, 0, 0), 1355, 16, (0.55, 0.68, 1.0))
    rim = area("rim", (4, 20, 9), (0, 0, 0), 5200, 12, (0.35, 0.62, 1.0))
    rim2 = area("rim2", (-18, 9, 5), (0, 0, 0), 2400, 10, (0.5, 0.5, 1.0))
    low = area("bridge_key", (0, -9, DECK_Z + 3.0), (0, 2, DECK_Z), 900, 9, (0.7, 0.78, 1.0))
    low2 = area("bridge_rim", (0, 9, DECK_Z + 2.6), (0, 0, DECK_Z), 1100, 9, (0.45, 0.5, 1.0))
    return {"key": key, "fill": fill, "rim": rim, "rim2": rim2, "bridge_key": low, "bridge_rim": low2}


def irradiance_ratio(lights, subject=(0, 0, 0)):
    """Key-to-fill ratio by inverse-square irradiance at the subject (lighting acceptance: 1.5 to 3)."""
    def e(o):
        d = (o.location - Vector(subject)).length
        return o.data.energy / (d * d)
    return e(lights["key"]) / e(lights["fill"])


def setup_render(w=1920, h=1080, samples=24, fps=30, glare=True):
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_EEVEE"
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = w, h, 100
    sc.render.fps = fps
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGB"
    sc.render.image_settings.compression = 15
    sc.render.film_transparent = False
    ee = sc.eevee
    ee.taa_render_samples = samples
    ee.use_raytracing = True
    ee.ray_tracing_method = "SCREEN"
    try:
        ee.ray_tracing_options.resolution_scale = "2"
        ee.ray_tracing_options.screen_trace_quality = 0.25
    except Exception:
        pass
    ee.use_shadows = True
    ee.shadow_ray_count, ee.shadow_step_count = 1, 4
    ee.use_fast_gi = False
    sc.view_settings.view_transform = "AgX"
    try:
        sc.view_settings.look = "AgX - Medium High Contrast"
    except Exception:
        pass
    sc.view_settings.exposure = 0.0
    wd = bpy.data.worlds.new("world")
    wd.use_nodes = True
    bg = wd.node_tree.nodes["Background"]
    bg.inputs[0].default_value = W.lin("bg")
    bg.inputs[1].default_value = 0.35
    sc.world = wd
    if glare:
        ng = bpy.data.node_groups.new("comp", "CompositorNodeTree")
        ng.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
        rl = ng.nodes.new("CompositorNodeRLayers")
        gl = ng.nodes.new("CompositorNodeGlare")
        out = ng.nodes.new("NodeGroupOutput")
        gl.inputs["Type"].default_value = "Bloom"
        gl.inputs["Threshold"].default_value = 1.2
        gl.inputs["Strength"].default_value = 0.55
        gl.inputs["Size"].default_value = 0.55
        ng.links.new(rl.outputs["Image"], gl.inputs["Image"])
        ng.links.new(gl.outputs["Image"], out.inputs[0])
        sc.compositing_node_group = ng
    return sc


def make_camera(lens=40):
    cd = bpy.data.cameras.new("cam")
    cd.lens = lens
    cd.sensor_width = 36
    cd.clip_start, cd.clip_end = 0.1, 400
    cam = bpy.data.objects.new("cam", cd)
    bpy.context.scene.collection.objects.link(cam)
    tgt = W.empty("cam_target")
    c = cam.constraints.new("TRACK_TO")
    c.target, c.track_axis, c.up_axis = tgt, "TRACK_NEGATIVE_Z", "UP_Y"
    cd.dof.use_dof = True
    cd.dof.focus_object = tgt
    cd.dof.aperture_fstop = 2.8
    bpy.context.scene.camera = cam
    return cam, tgt
