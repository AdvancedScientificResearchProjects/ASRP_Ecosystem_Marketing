"""Geometry, materials and models of the film world (Blender, bpy).

Imported by scene.py inside Blender. Everything is built by code; no .blend file
is needed. Units are metres, Z is up. The wheel lies in the plane z = 0, the
bridge deck (AION, agents, knowledge) is one storey below it.
"""
import math
import random

import bmesh
import bpy
from mathutils import Vector

# ---------------------------------------------------------------- palette (tools/theme/asrp-dark.json)
HEX = {
    "bg": "#0B1220", "bg2": "#0F1A2E", "panel": "#121E34", "panel_hi": "#18284A", "border": "#2A3B5E",
    "text": "#E8EEF8", "muted": "#A5B4CE", "sky": "#38BDF8", "indigo": "#818CF8", "green": "#34D399",
    "gold": "#FBBF24", "grey": "#94A3B8",
}
STAGE_COLOR = {"on": "green", "built": "sky", "dev": "indigo", "plan": "grey"}
STYLE = {"on": "solid", "built": "double", "dev": "dash", "plan": "dot"}


def lin(h):
    h = HEX.get(h, h).lstrip("#")
    out = []
    for i in (0, 2, 4):
        c = int(h[i:i + 2], 16) / 255
        out.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return out + [1.0]


# ---------------------------------------------------------------- layout
R = 8.0                      # wheel radius
DECK_Z = -3.4                # bridge deck level
STATION_ANGLE = [126, 54, -18, -90, -162]   # degrees, clockwise seen from above


def polar(r, deg, z=0.0):
    a = math.radians(deg)
    return Vector((r * math.cos(a), r * math.sin(a), z))


def station(k, r=R, z=0.0):
    """Position of station k (1..5)."""
    return polar(r, STATION_ANGLE[k - 1], z)


# ---------------------------------------------------------------- materials
_M = {}


def mat(name, color, metal=0.0, rough=0.5, emit=None, emit_strength=0.0, alpha=1.0):
    if name in _M:
        return _M[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = lin(color) if isinstance(color, str) else list(color)[:3] + [1.0]
    b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough
    if emit is not None:
        b.inputs["Emission Color"].default_value = lin(emit)
        b.inputs["Emission Strength"].default_value = emit_strength
    if alpha < 1.0:
        b.inputs["Alpha"].default_value = alpha
        m.surface_render_method = "BLENDED"
        m.use_transparency_overlap = False
    _M[name] = m
    return m


def materials():
    return {
        "hull": mat("hull", (0.030, 0.045, 0.085), metal=0.85, rough=0.38),
        "hull_hi": mat("hull_hi", (0.075, 0.105, 0.19), metal=0.8, rough=0.3),
        "deck": mat("deck", (0.012, 0.019, 0.038), metal=0.6, rough=0.42),
        "floor": mat("floor", (0.006, 0.009, 0.018), metal=0.2, rough=0.55),
        "panel": mat("panel", "panel", metal=0.2, rough=0.55),
        "paper": mat("paper", (0.78, 0.83, 0.92), rough=0.65, emit="text", emit_strength=0.12),
        "ink": mat("ink", (0.02, 0.03, 0.06), rough=0.5),
        "gold": mat("gold", (1.0, 0.62, 0.12), metal=1.0, rough=0.22, emit="gold", emit_strength=0.4),
        "gold_dim": mat("gold_dim", (1.0, 0.62, 0.12), metal=1.0, rough=0.3, emit="gold", emit_strength=0.25),
        "crystal": mat("crystal", (0.03, 0.22, 0.75), metal=0.1, rough=0.08, emit="#1D7FE8", emit_strength=1.6),
        "e_green": mat("e_green", "green", rough=0.4, emit="green", emit_strength=2.6),
        "e_sky": mat("e_sky", "sky", rough=0.4, emit="sky", emit_strength=2.4),
        "e_indigo": mat("e_indigo", "indigo", rough=0.4, emit="#7468F8", emit_strength=2.6),
        "e_grey": mat("e_grey", "grey", rough=0.4, emit="grey", emit_strength=0.8),
        "e_gold": mat("e_gold", "gold", rough=0.4, emit="gold", emit_strength=3.4),
        "e_white": mat("e_white", "text", rough=0.4, emit="text", emit_strength=2.6),
        "screen": mat("screen", (0.01, 0.03, 0.07), rough=0.2, emit="sky", emit_strength=1.1),
        "ghost": mat("ghost", "grey", rough=0.6, emit="grey", emit_strength=0.5, alpha=0.10),
        "ghost_wire": mat("ghost_wire", "grey", rough=0.6, emit="grey", emit_strength=0.7),
        "dev": mat("dev", "indigo", rough=0.6, emit="indigo", emit_strength=0.6, alpha=0.16),
        "dev_wire": mat("dev_wire", "#6D5CF6", rough=0.6, emit="#6D5CF6", emit_strength=2.4),
        "red": mat("red", (0.75, 0.12, 0.16), rough=0.45, emit="#F87171", emit_strength=0.5),
        "choc": mat("choc", (0.10, 0.045, 0.02), rough=0.45),
    }


# ---------------------------------------------------------------- mesh helpers
def _finish(o, m=None, bevel=0.0, seg=3, smooth=True, parent=None):
    if m is not None:
        o.data.materials.append(m)
    if smooth:
        for p in o.data.polygons:
            p.use_smooth = True
        try:
            o.data.set_sharp_from_angle(angle=math.radians(40))
        except Exception:
            pass
    if bevel > 0:
        b = o.modifiers.new("bevel", "BEVEL")
        b.width, b.segments, b.limit_method, b.angle_limit = bevel, seg, "ANGLE", math.radians(40)
    if parent is not None:
        o.parent = parent
    return o


def obj_from(name, verts, faces, m=None, bevel=0.0, smooth=True, parent=None, seg=3):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    return _finish(o, m, bevel, seg, smooth, parent)


def box(name, loc, size, m=None, bevel=0.02, rot=(0, 0, 0), parent=None, seg=3):
    """Box with full sizes (sx, sy, sz) centred at loc."""
    sx, sy, sz = (s / 2 for s in size)
    v = [(-sx, -sy, -sz), (sx, -sy, -sz), (sx, sy, -sz), (-sx, sy, -sz), (-sx, -sy, sz), (sx, -sy, sz), (sx, sy, sz), (-sx, sy, sz)]
    f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    o = obj_from(name, v, f, m, bevel, smooth=bevel > 0, parent=parent, seg=seg)
    o.location, o.rotation_euler = loc, rot
    return o


def revolve(name, profile, m=None, segments=96, a0=0.0, a1=360.0, bevel=0.0, loc=(0, 0, 0), parent=None, rot=(0, 0, 0)):
    """Revolve a closed (r, z) profile (counter-clockwise in the r-z plane) around Z from a0 to a1 degrees."""
    full = abs((a1 - a0) - 360.0) < 1e-6
    n = segments if full else segments + 1
    verts, faces = [], []
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * i / segments)
        c, s = math.cos(a), math.sin(a)
        verts += [(r * c, r * s, z) for r, z in profile]
    k = len(profile)
    for i in range(segments):
        j = (i + 1) % n
        for p in range(k):
            q = (p + 1) % k
            faces.append((i * k + p, j * k + p, j * k + q, i * k + q))
    if not full:
        faces.append(tuple(range(k - 1, -1, -1)))
        faces.append(tuple((n - 1) * k + p for p in range(k)))
    o = obj_from(name, verts, faces, m, bevel, parent=parent)
    o.location, o.rotation_euler = loc, rot
    return o


def cyl(name, loc, r, h, m=None, bevel=0.02, segments=48, parent=None, rot=(0, 0, 0), r2=None):
    """Cylinder (or frustum with top radius r2) standing on loc (base centre)."""
    r2 = r if r2 is None else r2
    verts, faces = [(0, 0, 0), (0, 0, h)], []
    for i in range(segments):
        a = 2 * math.pi * i / segments
        verts += [(r * math.cos(a), r * math.sin(a), 0), (r2 * math.cos(a), r2 * math.sin(a), h)]
    for i in range(segments):
        j = (i + 1) % segments
        b0, t0, b1, t1 = 2 + 2 * i, 3 + 2 * i, 2 + 2 * j, 3 + 2 * j
        faces += [(b0, b1, t1, t0), (0, b1, b0), (1, t0, t1)]
    o = obj_from(name, verts, faces, m, bevel, parent=parent)
    o.location, o.rotation_euler = loc, rot
    return o


def ring(name, loc, r, tube, m=None, parent=None, rot=(0, 0, 0), segments=64, tseg=12):
    prof = [(r + tube * math.cos(2 * math.pi * i / tseg), tube * math.sin(2 * math.pi * i / tseg)) for i in range(tseg)]
    return revolve(name, prof, m, segments=segments, loc=loc, parent=parent, rot=rot)


def sphere(name, loc, r, m=None, parent=None, seg=24):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=max(8, seg // 2), radius=r)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    _finish(o, m, 0, smooth=True, parent=parent)
    o.location = loc
    return o


def prism(name, loc, r, h, sides, m=None, parent=None, bevel=0.01, rot=(0, 0, 0), r2=None):
    """Faceted prism, flat shaded (crystal, play triangle, card suit)."""
    r2 = r if r2 is None else r2
    verts, faces = [(0, 0, 0), (0, 0, h)], []
    for i in range(sides):
        a = 2 * math.pi * i / sides
        verts += [(r * math.cos(a), r * math.sin(a), 0), (r2 * math.cos(a), r2 * math.sin(a), h)]
    for i in range(sides):
        j = (i + 1) % sides
        b0, t0, b1, t1 = 2 + 2 * i, 3 + 2 * i, 2 + 2 * j, 3 + 2 * j
        faces += [(b0, b1, t1, t0), (0, b1, b0), (1, t0, t1)]
    o = obj_from(name, verts, faces, m, bevel, smooth=False, parent=parent)
    o.location, o.rotation_euler = loc, rot
    return o


def empty(name, loc=(0, 0, 0), parent=None):
    e = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(e)
    e.location = loc
    e.empty_display_size = 0.2
    if parent is not None:
        e.parent = parent
    return e


def arc_strip(name, r, a0, a1, width, z, m, style="solid", height=0.025, parent=None):
    """Stage rail on the wheel from angle a0 to a1 (degrees).

    solid = running, double = built, dash = in development, dot = planned.
    """
    objs = []
    span = a1 - a0
    length = abs(math.radians(span)) * r

    def piece(nm, rr, b0, b1, w):
        prof = [(rr - w / 2, z), (rr + w / 2, z), (rr + w / 2, z + height), (rr - w / 2, z + height)]
        lo, hi = (b0, b1) if b0 < b1 else (b1, b0)
        seg = max(2, int(abs(hi - lo) / 1.5))
        return revolve(nm, prof, m, segments=seg, a0=lo, a1=hi, parent=parent)

    if style == "solid":
        objs.append(piece(name, r, a0, a1, width))
    elif style == "double":
        objs.append(piece(name + "_a", r - width * 0.75, a0, a1, width * 0.55))
        objs.append(piece(name + "_b", r + width * 0.75, a0, a1, width * 0.55))
    else:
        unit = 0.62 if style == "dash" else 0.34
        fill = 0.62 if style == "dash" else 0.30
        n = max(1, int(length / unit))
        for i in range(n):
            objs.append(piece(f"{name}_{i}", r, a0 + span * (i / n), a0 + span * ((i + fill) / n), width))
    return objs


def line_strip(name, p0, p1, width, m, style="solid", height=0.02, parent=None):
    """Straight stage rail between two points (same styles as arc_strip)."""
    p0, p1 = Vector(p0), Vector(p1)
    d = p1 - p0
    length = d.length
    ang = math.atan2(d.y, d.x)
    nrm = Vector((-d.y, d.x, 0)).normalized()
    objs = []

    def piece(nm, t0, t1, off, w):
        mid = p0 + d * ((t0 + t1) / 2) + nrm * off
        return box(nm, (mid.x, mid.y, mid.z + height / 2), (length * (t1 - t0), w, height), m, bevel=0, rot=(0, 0, ang), parent=parent)

    if style == "solid":
        objs.append(piece(name, 0, 1, 0, width))
    elif style == "double":
        objs += [piece(name + "_a", 0, 1, -width * 0.75, width * 0.55), piece(name + "_b", 0, 1, width * 0.75, width * 0.55)]
    else:
        unit = 0.5 if style == "dash" else 0.28
        fill = 0.62 if style == "dash" else 0.30
        n = max(1, int(length / unit))
        for i in range(n):
            objs.append(piece(f"{name}_{i}", i / n, (i + fill) / n, 0, width))
    return objs


def join(objs, name):
    """Join mesh objects into one (keeps materials)."""
    objs = [o for o in objs if o is not None]
    if not objs:
        return None
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    if len(objs) > 1:
        bpy.ops.object.join()
    o = bpy.context.view_layer.objects.active
    o.name = name
    return o


def place(root, loc, rot_z=0.0, scale=1.0):
    root.location = loc
    root.rotation_euler = (root.rotation_euler[0], root.rotation_euler[1], rot_z)
    root.scale = (scale, scale, scale)
    return root


def ghostify(root, M, kind="plan"):
    """The 'not built yet' look: translucent body plus a luminous wire frame (grey = planned, indigo = in development)."""
    body, wire = (M["ghost"], M["ghost_wire"]) if kind == "plan" else (M["dev"], M["dev_wire"])
    for o in [root] + list(root.children_recursive):
        if o.type != "MESH":
            continue
        o.data.materials.clear()
        o.data.materials.append(body)
        o.data.materials.append(wire)
        for md in list(o.modifiers):
            o.modifiers.remove(md)
        w = o.modifiers.new("wire", "WIREFRAME")
        w.thickness, w.use_replace, w.material_offset, w.use_even_offset = 0.009, False, 1, True
        o.visible_shadow = False
    return root


# ---------------------------------------------------------------- models (built around the origin, standing on z = 0, front = -Y)
def m_coin(M, name="coin", r=0.26, t=0.06, hollow=False):
    """Gold token; hollow=True is the empty outline the coin becomes on planned links."""
    if hollow:
        return ring(name, (0, 0, 0), r * 0.93, 0.02, M["e_grey"], tseg=8)
    c = revolve(name, [(0.0, -t / 2), (r, -t / 2), (r, t / 2), (0.0, t / 2)], M["gold"], segments=48, bevel=0.012)
    ring(name + "_r1", (0, 0, t / 2), r * 0.78, 0.012, M["gold"], parent=c, tseg=8)
    ring(name + "_r2", (0, 0, -t / 2), r * 0.78, 0.012, M["gold"], parent=c, tseg=8)
    return c


def m_book(M, name="book", w=0.62, d=0.46, t=0.14, cover="hull_hi", accent="e_sky"):
    root = empty(name)
    cov = box(name + "_c", (0, 0, t / 2), (w, d, t), M[cover], 0.015, parent=root)
    box(name + "_pg", (0.02, 0, 0), (w - 0.02, d - 0.05, t - 0.035), M["paper"], 0.004, parent=cov)
    box(name + "_bd", (-w / 2 + 0.1, 0, t / 2 + 0.002), (0.05, d, 0.006), M[accent], 0, parent=cov)
    return root


def m_book_stand(M, name="bookstand", accent="e_gold"):
    """A book shown upright on a stand (the 2018 Tarot book, the 2023 paper as a bound report)."""
    root = empty(name)
    cyl(name + "_base", (0, 0, 0), 0.26, 0.04, M["hull_hi"], 0.01, parent=root)
    b = box(name + "_c", (0, 0, 0.42), (0.52, 0.12, 0.7), M["hull_hi"], 0.018, parent=root, rot=(-0.16, 0, 0))
    box(name + "_pg", (0.02, 0.0, 0), (0.5, 0.085, 0.66), M["paper"], 0.004, parent=b)
    box(name + "_t1", (0, -0.062, 0.16), (0.32, 0.004, 0.05), M[accent], 0, parent=b)
    box(name + "_t2", (0, -0.062, 0.06), (0.22, 0.004, 0.025), M[accent], 0, parent=b)
    prism(name + "_s", (0, -0.06, -0.14), 0.1, 0.004, 4, M[accent], parent=b, bevel=0, rot=(math.pi / 2, 0, 0))
    return root


def m_sheet(M, name="sheet", w=0.42, h=0.56, lines=5, seal=None):
    """Standing document sheet with text lines and an optional seal."""
    root = empty(name)
    s = box(name + "_s", (0, 0, h / 2 + 0.02), (w, 0.02, h), M["paper"], 0.006, parent=root, rot=(-0.2, 0, 0))
    for i in range(lines):
        ww = w * (0.7 if i % 3 else 0.5)
        box(f"{name}_l{i}", (-(w * 0.7 - ww) / 2, -0.012, h * 0.32 - i * h * 0.13), (ww, 0.004, 0.022), M["ink"], 0, parent=s)
    if seal:
        cyl(name + "_seal", (w * 0.22, -0.012, -h * 0.30), 0.075, 0.012, M[seal], 0, parent=s, rot=(math.pi / 2, 0, 0), segments=24)
    return root


def m_sheets(M, name="sheets", n=3, seal=None, spread=0.3):
    root = empty(name)
    for i in range(n):
        s = m_sheet(M, f"{name}{i}", seal=seal)
        s.parent = root
        k = i - (n - 1) / 2
        s.location = (k * spread, k * 0.1, 0)
        s.rotation_euler = (0, 0, k * -0.2)
    return root


def m_screen(M, name="screen", w=0.9, h=0.55, play=False):
    root = empty(name)
    cyl(name + "_base", (0, 0, 0), 0.2, 0.03, M["hull_hi"], 0.008, parent=root)
    box(name + "_neck", (0, 0.02, 0.13), (0.06, 0.04, 0.24), M["hull_hi"], 0.008, parent=root)
    fr = box(name + "_fr", (0, 0, 0.25 + h / 2), (w, 0.045, h), M["hull_hi"], 0.012, parent=root)
    box(name + "_sc", (0, -0.024, 0), (w - 0.06, 0.004, h - 0.06), M["screen"], 0, parent=fr)
    if play:
        prism(name + "_pl", (0.0, -0.03, 0), 0.13, 0.012, 3, M["e_white"], parent=fr, bevel=0, rot=(math.pi / 2, 0, 0))
    else:
        box(name + "_h", (-0.12, -0.028, 0.14), (w * 0.5, 0.004, 0.05), M["e_white"], 0, parent=fr)
        for i in range(3):
            box(f"{name}_t{i}", (-0.02, -0.028, 0.03 - i * 0.08), (w * 0.72, 0.004, 0.025), M["e_sky"], 0, parent=fr)
    return root


def m_phone(M, name="phone"):
    """The school bot: a phone with a chat."""
    root = empty(name)
    b = box(name + "_b", (0, 0, 0.38), (0.38, 0.045, 0.7), M["hull_hi"], 0.03, parent=root, rot=(-0.2, 0, 0))
    box(name + "_s", (0, -0.024, 0), (0.33, 0.004, 0.63), M["screen"], 0, parent=b)
    box(name + "_b1", (-0.03, -0.03, 0.17), (0.2, 0.006, 0.09), M["e_white"], 0.0, parent=b)
    box(name + "_b2", (0.03, -0.03, 0.03), (0.2, 0.006, 0.09), M["e_green"], 0.0, parent=b)
    box(name + "_b3", (-0.03, -0.03, -0.11), (0.2, 0.006, 0.09), M["e_white"], 0.0, parent=b)
    box(name + "_foot", (0, 0.1, 0.03), (0.3, 0.3, 0.06), M["hull_hi"], 0.012, parent=root)
    return root


def m_chip(M, name="chip"):
    """AI answers: a processor on a board."""
    root = empty(name)
    box(name + "_pcb", (0, 0, 0.03), (0.7, 0.7, 0.04), M["hull_hi"], 0.01, parent=root)
    box(name + "_die", (0, 0, 0.1), (0.36, 0.36, 0.1), M["hull"], 0.015, parent=root)
    box(name + "_core", (0, 0, 0.152), (0.2, 0.2, 0.01), M["e_sky"], 0, parent=root)
    for i in range(5):
        for s in (-1, 1):
            box(f"{name}_px{i}{s}", ((i - 2) * 0.07, s * 0.25, 0.055), (0.025, 0.14, 0.012), M["gold_dim"], 0, parent=root)
            box(f"{name}_py{i}{s}", (s * 0.25, (i - 2) * 0.07, 0.055), (0.14, 0.025, 0.012), M["gold_dim"], 0, parent=root)
    return root


def m_news(M, name="news"):
    """Press: a stack of folded papers."""
    root = empty(name)
    for i in range(4):
        box(f"{name}{i}", (0.02 * (i % 2), 0.015 * i, 0.03 + i * 0.05), (0.62, 0.44, 0.045), M["paper"], 0.012, parent=root, rot=(0, 0, 0.06 * (i - 1.5)))
    box(name + "_h", (-0.08, -0.12, 0.206), (0.36, 0.06, 0.004), M["ink"], 0, parent=root, rot=(0, 0, 0.09))
    for i in range(3):
        box(f"{name}_l{i}", (0, -0.03 + i * 0.06, 0.206), (0.5, 0.018, 0.004), M["ink"], 0, parent=root, rot=(0, 0, 0.09))
    return root


def m_lectern(M, name="lectern", accent="e_green"):
    """A course: lectern with an open programme."""
    root = empty(name)
    cyl(name + "_base", (0, 0, 0), 0.26, 0.04, M["hull_hi"], 0.01, parent=root)
    box(name + "_col", (0, 0.04, 0.36), (0.1, 0.1, 0.66), M["hull_hi"], 0.015, parent=root)
    top = box(name + "_top", (0, 0.0, 0.74), (0.7, 0.5, 0.04), M["hull_hi"], 0.012, parent=root, rot=(0.6, 0, 0))
    pg = box(name + "_pg", (0, 0.01, 0.026), (0.58, 0.4, 0.012), M["paper"], 0.004, parent=top)
    for i in range(4):
        box(f"{name}_l{i}", (0, 0.12 - i * 0.075, 0.008), (0.42, 0.022, 0.004), M["ink"], 0, parent=pg)
    box(name + "_acc", (0, -0.255, 0.0), (0.7, 0.012, 0.045), M[accent], 0, parent=top)
    return root


def m_diploma(M, name="diploma", seal="red"):
    """Numbered certificate: framed sheet with a seal."""
    root = empty(name)
    fr = box(name + "_fr", (0, 0, 0.36), (0.74, 0.04, 0.56), M["hull_hi"], 0.012, parent=root, rot=(-0.2, 0, 0))
    sh = box(name + "_sh", (0, -0.022, 0), (0.66, 0.006, 0.48), M["paper"], 0, parent=fr)
    box(name + "_h", (0, -0.006, 0.14), (0.4, 0.004, 0.045), M["ink"], 0, parent=sh)
    for i in range(3):
        box(f"{name}_l{i}", (0, -0.006, 0.04 - i * 0.06), (0.5, 0.004, 0.018), M["ink"], 0, parent=sh)
    cyl(name + "_seal", (0.2, -0.006, -0.15), 0.065, 0.014, M[seal], 0, parent=sh, rot=(math.pi / 2, 0, 0), segments=24)
    box(name + "_leg", (0, 0.12, 0.17), (0.05, 0.03, 0.36), M["hull_hi"], 0.006, parent=root, rot=(0.45, 0, 0))
    return root


def m_cards(M, name="cards", n=5):
    """Study cards fanned on a stand."""
    root = empty(name)
    box(name + "_st", (0, 0.03, 0.03), (0.74, 0.24, 0.06), M["hull_hi"], 0.012, parent=root)
    for i in range(n):
        a = (i - (n - 1) / 2) * 0.22
        c = box(f"{name}{i}", (math.sin(a) * 0.42, i * 0.014, 0.3 + math.cos(a) * 0.06), (0.24, 0.012, 0.42), M["paper"], 0.01, parent=root, rot=(-0.12, -a, 0))
        box(f"{name}f{i}", (0, -0.008, 0), (0.19, 0.003, 0.36), M["panel"], 0, parent=c)
        prism(f"{name}s{i}", (0, -0.011, 0.0), 0.055, 0.004, 4, M["e_gold"], parent=c, bevel=0, rot=(math.pi / 2, 0, 0))
    return root


def m_deck(M, name="deck"):
    """A full deck: box with a card leaning on it."""
    root = empty(name)
    b = box(name + "_box", (0, 0, 0.28), (0.36, 0.22, 0.56), M["hull_hi"], 0.015, parent=root)
    prism(name + "_s", (0, -0.113, 0.0), 0.09, 0.004, 4, M["e_gold"], parent=b, bevel=0, rot=(math.pi / 2, 0, 0))
    box(name + "_card", (0.32, -0.04, 0.22), (0.24, 0.012, 0.42), M["paper"], 0.01, parent=root, rot=(-0.25, 0.0, -0.3))
    return root


def m_id_card(M, name="idcard"):
    """ASRP ID: one account card standing in a reader."""
    root = empty(name)
    cyl(name + "_base", (0, 0, 0), 0.32, 0.05, M["hull_hi"], 0.012, parent=root)
    box(name + "_slot", (0, 0, 0.09), (0.56, 0.14, 0.1), M["hull_hi"], 0.015, parent=root)
    c = box(name + "_card", (0, 0, 0.47), (0.9, 0.03, 0.58), M["panel"], 0.03, parent=root, rot=(-0.12, 0, 0))
    box(name + "_edge", (0, -0.017, 0.2), (0.74, 0.004, 0.035), M["e_sky"], 0, parent=c)
    box(name + "_chip", (-0.24, -0.018, 0.0), (0.16, 0.006, 0.12), M["gold"], 0.004, parent=c)
    sphere(name + "_head", (0.2, -0.02, 0.04), 0.065, M["e_white"], parent=c, seg=16).scale = (1, 0.2, 1)
    cyl(name + "_body", (0.2, -0.018, -0.16), 0.1, 0.012, M["e_white"], 0, parent=c, rot=(math.pi / 2, 0, 0), segments=24).scale = (1, 1, 1)
    return root


def m_stamp(M, name="stamp"):
    """Accreditation: a seal press on a glowing plate."""
    root = empty(name)
    cyl(name + "_plate", (0, 0, 0), 0.3, 0.04, M["hull_hi"], 0.01, parent=root)
    cyl(name + "_mark", (0, 0, 0.04), 0.22, 0.008, M["e_sky"], 0, parent=root)
    cyl(name + "_die", (0, 0, 0.2), 0.17, 0.09, M["hull_hi"], 0.012, parent=root)
    cyl(name + "_neck", (0, 0, 0.29), 0.06, 0.2, M["hull_hi"], 0.01, parent=root)
    sphere(name + "_knob", (0, 0, 0.55), 0.11, M["gold_dim"], parent=root)
    return root


def m_frame(M, name="frame", qr=False):
    """ASRP.art: a framed work on an easel; qr=True adds the certificate tag with a QR code."""
    root = empty(name)
    fr = box(name + "_fr", (0, 0, 0.62), (0.78, 0.05, 0.6), M["gold_dim"], 0.014, parent=root, rot=(-0.14, 0, 0))
    box(name + "_cv", (0, -0.027, 0), (0.66, 0.006, 0.48), M["panel"], 0, parent=fr)
    sphere(name + "_sun", (0.14, -0.03, 0.08), 0.085, M["e_gold"], parent=fr, seg=16).scale = (1, 0.1, 1)
    prism(name + "_m1", (-0.12, -0.032, -0.2), 0.2, 0.005, 3, M["e_indigo"], parent=fr, bevel=0, rot=(math.pi / 2, 0, 0))
    prism(name + "_m2", (0.12, -0.034, -0.22), 0.15, 0.005, 3, M["e_sky"], parent=fr, bevel=0, rot=(math.pi / 2, 0, 0))
    for s in (-1, 1):
        box(f"{name}_leg{s}", (s * 0.26, 0.05, 0.3), (0.04, 0.04, 0.64), M["hull_hi"], 0.006, parent=root, rot=(0.1, s * 0.12, 0))
    box(name + "_leg0", (0, 0.24, 0.3), (0.04, 0.04, 0.66), M["hull_hi"], 0.006, parent=root, rot=(0.6, 0, 0))
    if qr:
        tag = box(name + "_tag", (0.5, -0.06, 0.4), (0.28, 0.012, 0.28), M["paper"], 0.004, parent=root, rot=(-0.14, 0, 0))
        rnd = random.Random(7)
        for i in range(6):
            for j in range(6):
                corner = (i < 2 and j < 2) or (i < 2 and j > 3) or (i > 3 and j > 3)
                if corner or rnd.random() < 0.45:
                    box(f"{name}_q{i}{j}", ((i - 2.5) * 0.036, -0.008, (j - 2.5) * 0.036), (0.032, 0.003, 0.032), M["ink"], 0, parent=tag)
    return root


def m_crystal(M, name="crystal", seal=False):
    """DAAT crystal: a numbered blue crystal disc in a holder (a product, nothing more)."""
    root = empty(name)
    cyl(name + "_base", (0, 0, 0), 0.3, 0.06, M["hull_hi"], 0.012, parent=root)
    box(name + "_cradle", (0, 0, 0.1), (0.4, 0.16, 0.1), M["hull_hi"], 0.02, parent=root)
    d = prism(name + "_disc", (0, 0.06, 0.5), 0.34, 0.12, 8, M["crystal"], parent=root, bevel=0.02, rot=(math.pi / 2, 0, math.pi / 8))
    prism(name + "_in", (0, 0, 0.122), 0.2, 0.006, 8, M["e_sky"], parent=d, bevel=0)
    if seal:
        cyl(name + "_seal", (0.3, -0.1, 0.16), 0.09, 0.016, M["e_gold"], 0, parent=root, rot=(math.pi / 2, 0, 0), segments=24)
    return root


def m_lock_doc(M, name="lockdoc"):
    """Paid reading: a document with a lock."""
    root = empty(name)
    s = m_sheet(M, name + "_sh", w=0.5, h=0.64, lines=4)
    s.parent = root
    b = box(name + "_lk", (0, -0.12, 0.2), (0.2, 0.06, 0.16), M["gold"], 0.015, parent=root)
    ring(name + "_sh2", (0, 0, 0.09), 0.065, 0.016, M["gold"], parent=b, rot=(math.pi / 2, 0, 0), segments=24, tseg=8)
    return root


def m_heart(M, name="heart"):
    """Support for authors: a heart token on a stand."""
    root = empty(name)
    cyl(name + "_base", (0, 0, 0), 0.24, 0.05, M["hull_hi"], 0.012, parent=root)
    box(name + "_col", (0, 0, 0.16), (0.05, 0.05, 0.24), M["hull_hi"], 0.008, parent=root)
    sphere(name + "_a", (-0.1, 0, 0.52), 0.14, M["red"], parent=root, seg=20).scale = (1, 0.7, 1)
    sphere(name + "_b", (0.1, 0, 0.52), 0.14, M["red"], parent=root, seg=20).scale = (1, 0.7, 1)
    cyl(name + "_c", (0, 0, 0.26), 0.02, 0.24, M["red"], 0, parent=root, r2=0.215, segments=24).scale = (1.0, 0.6, 1)
    return root


def m_atom(M, name="atom"):
    """Research: an instrument with orbit rings."""
    root = empty(name)
    cyl(name + "_base", (0, 0, 0), 0.34, 0.06, M["hull_hi"], 0.012, parent=root)
    cyl(name + "_col", (0, 0, 0.06), 0.05, 0.5, M["hull_hi"], 0.008, parent=root)
    sphere(name + "_core", (0, 0, 0.9), 0.15, M["e_sky"], parent=root)
    names = []
    for i, rot in enumerate([(0.3, 0.2, 0), (1.3, 0.5, 0.4), (1.2, -0.7, 1.9)]):
        piv = empty(f"{name}_piv{i}", (0, 0, 0.9), parent=root)
        piv.rotation_euler = rot
        rg = ring(f"{name}_o{i}", (0, 0, 0), 0.46, 0.014, M["hull_hi"], parent=piv, tseg=8)
        sphere(f"{name}_e{i}", (0.46, 0, 0), 0.05, M["e_white"], parent=rg, seg=12)
        names.append(rg.name)
    root["rings"] = names
    return root


def m_trainer(M, name="trainer"):
    """Inspira-X: a two-belt breathing trainer (a wellness trainer, not a medical device)."""
    root = empty(name)
    cyl(name + "_base", (0, 0, 0), 0.3, 0.05, M["hull_hi"], 0.012, parent=root)
    cyl(name + "_torso", (0, 0, 0.05), 0.2, 0.66, M["panel"], 0.02, parent=root, r2=0.25, segments=32)
    for i, z in enumerate((0.28, 0.52)):
        ring(f"{name}_belt{i}", (0, 0, z), 0.235 + i * 0.022, 0.03, M["hull_hi"], parent=root, tseg=8).scale = (1, 1, 1.6)
        box(f"{name}_mod{i}", (0, -0.26 - i * 0.02, z), (0.2, 0.06, 0.12), M["hull_hi"], 0.02, parent=root)
        box(f"{name}_led{i}", (0, -0.293 - i * 0.02, z), (0.1, 0.004, 0.03), M["e_green"], 0, parent=root)
    return root


def m_chocolate(M, name="choc"):
    root = empty(name)
    b = box(name + "_bar", (0, 0, 0.32), (0.4, 0.05, 0.6), M["choc"], 0.012, parent=root, rot=(-0.2, 0, 0))
    for i in range(2):
        for j in range(3):
            box(f"{name}_{i}{j}", ((i - 0.5) * 0.18, -0.028, (j - 1) * 0.18), (0.15, 0.012, 0.15), M["choc"], 0.012, parent=b)
    box(name + "_wrap", (0, 0, -0.2), (0.42, 0.064, 0.22), M["gold_dim"], 0.006, parent=b)
    return root


def m_person(M, name="person"):
    """A person on the road: a simple pawn, white like attention."""
    root = empty(name)
    cyl(name + "_body", (0, 0, 0), 0.15, 0.36, M["e_white"], 0.0, parent=root, r2=0.05, segments=24)
    sphere(name + "_head", (0, 0, 0.46), 0.11, M["e_white"], parent=root, seg=20)
    return root


def m_helm(M, name="helm"):
    """AION: a ship's wheel on a console, the bridge."""
    root = empty(name)
    box(name + "_console", (0, 0.5, 0.45), (2.6, 0.7, 0.9), M["hull"], 0.05, parent=root)
    top = box(name + "_desk", (0, 0.3, 0.98), (2.6, 0.9, 0.08), M["hull_hi"], 0.02, parent=root, rot=(0.45, 0, 0))
    for i in range(5):
        box(f"{name}_scr{i}", ((i - 2) * 0.5, 0, 0.045), (0.42, 0.7, 0.006), M["screen"], 0, parent=top)
        box(f"{name}_ln{i}", ((i - 2) * 0.5, 0.2, 0.05), (0.3, 0.04, 0.004), M["e_indigo" if i != 2 else "e_white"], 0, parent=top)
    cyl(name + "_post", (0, -0.45, 0), 0.09, 1.2, M["hull_hi"], 0.015, parent=root)
    hub = empty(name + "_hub", (0, -0.58, 1.3), parent=root)
    hub.rotation_euler = (math.pi / 2, 0, 0)
    spin = empty(name + "_spin", (0, 0, 0), parent=hub)
    ring(name + "_rim", (0, 0, 0), 0.52, 0.045, M["hull_hi"], parent=spin, tseg=10)
    ring(name + "_glow", (0, 0, 0.0), 0.52, 0.05, M["e_indigo"], parent=spin, tseg=6).scale = (1.0, 1.0, 0.25)
    cyl(name + "_boss", (0, 0, -0.06), 0.11, 0.12, M["gold_dim"], 0.015, parent=spin)
    for i in range(8):
        a = i * math.pi / 4
        cyl(f"{name}_sp{i}", (0, 0, 0), 0.022, 0.7, M["hull_hi"], 0, parent=spin, rot=(0, math.pi / 2, a), segments=12)
        sphere(f"{name}_kn{i}", (0.72 * math.cos(a), 0.72 * math.sin(a), 0), 0.05, M["hull_hi"], parent=spin, seg=12)
    root["spin"] = spin.name
    return root


def m_pedestal(M, name="ped", r=0.55, h=0.22, stage="on"):
    """Pedestal of a road step; the trim ring shows the stage (solid, double, dashed, dotted)."""
    root = empty(name)
    cyl(name + "_b", (0, 0, 0), r, h, M["hull"], 0.03, parent=root, r2=r * 0.92)
    trim = M["e_" + STAGE_COLOR[stage]]
    if stage in ("on", "built"):
        ring(name + "_t", (0, 0, h), r * 0.84, 0.016, trim, parent=root, tseg=6)
        if stage == "built":
            ring(name + "_t2", (0, 0, h), r * 0.72, 0.012, trim, parent=root, tseg=6)
    else:
        n = 14 if stage == "dev" else 28
        fill = 0.6 if stage == "dev" else 0.3
        parts = []
        for i in range(n):
            a0 = 360 * i / n
            prof = [(r * 0.82, h), (r * 0.86, h), (r * 0.86, h + 0.02), (r * 0.82, h + 0.02)]
            parts.append(revolve(f"{name}_t{i}", prof, trim, segments=3, a0=a0, a1=a0 + 360 * fill / n))
        j = join(parts, name + "_trim")
        j.parent = root
    return root


def m_globe(M, name="globe", accent="e_indigo"):
    """A global system (GMS): a sphere of meridians with nodes."""
    root = empty(name)
    cyl(name + "_base", (0, 0, 0), 0.3, 0.05, M["hull_hi"], 0.012, parent=root)
    cyl(name + "_col", (0, 0, 0.05), 0.04, 0.2, M["hull_hi"], 0.008, parent=root)
    sphere(name + "_core", (0, 0, 0.66), 0.33, M["panel"], parent=root)
    for i in range(4):
        ring(f"{name}_m{i}", (0, 0, 0.66), 0.4, 0.01, M[accent], parent=root, rot=(math.pi / 2, 0, i * math.pi / 4), tseg=6)
    for z, rr in ((0.66, 0.4), (0.86, 0.345), (0.46, 0.345)):
        ring(f"{name}_p{z}", (0, 0, z), rr, 0.01, M[accent], parent=root, tseg=6)
    rnd = random.Random(3)
    for i in range(9):
        a, b = rnd.uniform(0, 6.28), rnd.uniform(-1.0, 1.0)
        sphere(f"{name}_n{i}", (0.4 * math.cos(a) * math.cos(b), 0.4 * math.sin(a) * math.cos(b), 0.66 + 0.4 * math.sin(b)), 0.035, M["e_white"], parent=root, seg=10)
    return root


def m_chart(M, name="chart", accent="e_sky"):
    """A forecast or an exchange board: a screen with a rising line of bars."""
    root = empty(name)
    cyl(name + "_base", (0, 0, 0), 0.24, 0.04, M["hull_hi"], 0.01, parent=root)
    box(name + "_neck", (0, 0.03, 0.14), (0.06, 0.04, 0.24), M["hull_hi"], 0.008, parent=root)
    fr = box(name + "_fr", (0, 0, 0.6), (0.96, 0.05, 0.68), M["hull_hi"], 0.014, parent=root, rot=(-0.1, 0, 0))
    box(name + "_sc", (0, -0.027, 0), (0.88, 0.004, 0.6), M["screen"], 0, parent=fr)
    for i, h in enumerate((0.12, 0.2, 0.16, 0.3, 0.26, 0.42)):
        box(f"{name}_b{i}", (-0.33 + i * 0.13, -0.032, -0.24 + h / 2), (0.08, 0.006, h), M[accent], 0, parent=fr)
    box(name + "_ax", (0, -0.032, -0.26), (0.8, 0.006, 0.012), M["e_white"], 0, parent=fr)
    return root


def m_token(M, name="token", accent="e_green"):
    """An internal balance unit (Kapusta): a green token, not a coin of money."""
    root = empty(name)
    cyl(name + "_base", (0, 0, 0), 0.26, 0.05, M["hull_hi"], 0.012, parent=root)
    box(name + "_col", (0, 0, 0.14), (0.05, 0.05, 0.2), M["hull_hi"], 0.008, parent=root)
    d = cyl(name + "_d", (0, 0.03, 0.56), 0.3, 0.06, M["hull_hi"], 0.012, parent=root, rot=(math.pi / 2, 0, 0))
    ring(name + "_r", (0, 0, 0.065), 0.23, 0.014, M[accent], parent=d, tseg=6)
    prism(name + "_k", (0, 0, 0.06), 0.11, 0.008, 6, M[accent], parent=d, bevel=0)
    return root


def m_operator(M, name="operator", accent="e_gold"):
    """A person in a role (operator, expert, engineer): a pawn with a badge ring."""
    root = empty(name)
    cyl(name + "_base", (0, 0, 0), 0.26, 0.04, M["hull_hi"], 0.01, parent=root)
    cyl(name + "_body", (0, 0, 0.04), 0.2, 0.5, M["paper"], 0.0, parent=root, r2=0.07, segments=24)
    sphere(name + "_head", (0, 0, 0.68), 0.14, M["paper"], parent=root, seg=20)
    ring(name + "_halo", (0, 0, 0.3), 0.3, 0.016, M[accent], parent=root, tseg=6)
    cyl(name + "_badge", (0.0, -0.17, 0.36), 0.06, 0.014, M[accent], 0, parent=root, rot=(math.pi / 2 + 0.3, 0, 0), segments=20)
    return root


def m_gear(M, name="gear"):
    """Engineering work: a gear on a stand."""
    root = empty(name)
    cyl(name + "_base", (0, 0, 0), 0.26, 0.04, M["hull_hi"], 0.01, parent=root)
    box(name + "_col", (0, 0.03, 0.16), (0.06, 0.05, 0.28), M["hull_hi"], 0.008, parent=root)
    g = cyl(name + "_g", (0, 0.03, 0.6), 0.27, 0.08, M["hull_hi"], 0.012, parent=root, rot=(math.pi / 2, 0, 0))
    for i in range(10):
        a = i * math.pi / 5
        box(f"{name}_t{i}", (0.3 * math.cos(a), 0.3 * math.sin(a), 0.04), (0.11, 0.09, 0.08), M["hull_hi"], 0.01, parent=g, rot=(0, 0, a))
    cyl(name + "_h", (0, 0, 0.082), 0.1, 0.006, M["e_sky"], 0, parent=g)
    return root


def m_diary(M, name="diary"):
    """A dream diary: a book with a crescent."""
    root = m_book_stand(M, name, accent="e_indigo")
    return root


def m_box(M, name="box", accent="e_gold"):
    """Goods in the shop: a shipping box."""
    root = empty(name)
    box(name + "_b", (0, 0, 0.26), (0.62, 0.5, 0.48), M["hull_hi"], 0.02, parent=root)
    box(name + "_tape", (0, 0, 0.502), (0.1, 0.5, 0.006), M[accent], 0, parent=root)
    box(name + "_tape2", (0, -0.252, 0.3), (0.1, 0.006, 0.4), M[accent], 0, parent=root)
    box(name + "_lbl", (0.17, -0.252, 0.2), (0.18, 0.006, 0.12), M["paper"], 0, parent=root)
    return root


def m_pillow(M, name="pillow"):
    """Sleep goods: a pillow on a stand."""
    root = empty(name)
    cyl(name + "_base", (0, 0, 0), 0.3, 0.05, M["hull_hi"], 0.012, parent=root)
    p = sphere(name + "_p", (0, 0, 0.3), 0.36, M["paper"], parent=root, seg=24)
    p.scale = (1.0, 0.72, 0.36)
    return root


def m_gift(M, name="gift"):
    """A patron's gift: a box with a ribbon (a gift, not revenue)."""
    root = empty(name)
    box(name + "_b", (0, 0, 0.22), (0.5, 0.5, 0.4), M["paper"], 0.02, parent=root)
    box(name + "_lid", (0, 0, 0.45), (0.56, 0.56, 0.1), M["paper"], 0.02, parent=root)
    box(name + "_r1", (0, 0, 0.26), (0.08, 0.57, 0.5), M["e_gold"], 0.0, parent=root)
    box(name + "_r2", (0, 0, 0.26), (0.57, 0.08, 0.5), M["e_gold"], 0.0, parent=root)
    return root


MODELS = {
    "book": m_book_stand, "sheets": m_sheets, "sheet": m_sheet, "screen": m_screen, "phone": m_phone, "chip": m_chip, "news": m_news,
    "course": m_lectern, "certificate": m_diploma, "cards": m_cards, "deck": m_deck, "id": m_id_card, "stamp": m_stamp, "art": m_frame,
    "crystal": m_crystal, "lockdoc": m_lock_doc, "heart": m_heart, "atom": m_atom, "trainer": m_trainer, "chocolate": m_chocolate,
    "person": m_person, "helm": m_helm, "coin": m_coin,
    "globe": m_globe, "chart": m_chart, "token": m_token, "operator": m_operator, "gear": m_gear, "diary": m_diary, "box": m_box,
    "pillow": m_pillow, "gift": m_gift, "paper": m_sheets, "banner": m_screen,
}
