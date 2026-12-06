"""Build the Angosta One concept model and export it for the web.

The faceplate follows the reference render: a pick-shaped plate with a
black camo panel, the red low-poly dragon and a raised ANGOSTA band along
the lower-left edge. Outline, band and lettering positions come from
tools/3d/angosta_shape.json; the panel art is tools/3d/textures/faceplate.png
(made by faceplate_texture.cjs from the same render).

Everything behind the faceplate is a concept: a smooth resin shell lofted
from the faceplate outline into the nozzle, a DUNU-style wide-bore silicone
tip, and the internal parts used by the exploded view. None of it is a
specification.

Run headless:
    blender -b --python tools/3d/build_angosta_one.py -- <out_dir> [--no-render]

Units: 1 Blender unit = 1 mm. Model frame: faceplate faces +Z, the nozzle
points mostly -Z. Everything hangs off a root empty that maps model +Z to
glTF +Z, so the web code can explode parts along each node's local Y.
"""
import json
import math
import os
import sys
import traceback

import bmesh
import bpy
from mathutils import Matrix, Quaternion, Vector
from mathutils.bvhtree import BVHTree

ARGV = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
OUT = next((a for a in ARGV if not a.startswith("--")), os.getcwd())
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
SHAPE = json.load(open(os.path.join(HERE, "angosta_shape.json"), encoding="utf-8"))
LOG = open(os.path.join(OUT, "build.log"), "w")


def log(*a):
    LOG.write(" ".join(str(x) for x in a) + "\n")
    LOG.flush()


# ---------------------------------------------------------------- reference frame
K = SHAPE["mm_per_px"]
CX, CY = SHAPE["center"]
TEX = SHAPE["texture"]


def mm(p):
    """Reference-render pixel -> model mm (y up)."""
    return Vector(((p[0] - CX) * K, -(p[1] - CY) * K, 0.0))


def uv_of(co):
    """Model mm -> faceplate texture UV (planar, matches faceplate_texture.cjs)."""
    x = co.x / K + CX
    y = -co.y / K + CY
    return ((x - TEX["x"]) / TEX["size"], 1.0 - (y - TEX["y"]) / TEX["size"])


def smoothstep(a, b, x):
    t = max(0.0, min(1.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def lerp(a, b, t):
    return a + (b - a) * t


# ---------------------------------------------------------------- 2D polygon tools
def catmull(points, n):
    out = []
    N = len(points)
    for i in range(N):
        p0, p1, p2, p3 = (points[(i + d) % N] for d in (-1, 0, 1, 2))
        for k in range(n):
            f = k / n
            out.append(0.5 * (2 * p1 + (-p0 + p2) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f * f + (-p0 + 3 * p1 - 3 * p2 + p3) * f ** 3))
    return out


def resample(poly, count, closed=True):
    pts = poly + ([poly[0]] if closed else [])
    seg = [(pts[i + 1] - pts[i]).length for i in range(len(pts) - 1)]
    total = sum(seg)
    out, i, acc = [], 0, 0.0
    n = count if closed else count - 1
    for k in range(count):
        target = total * k / n
        while i < len(seg) - 1 and acc + seg[i] < target:
            acc += seg[i]
            i += 1
        f = 0.0 if seg[i] == 0 else (target - acc) / seg[i]
        out.append(pts[i].lerp(pts[i + 1], min(1.0, f)))
    return out


def signed_area(poly):
    return 0.5 * sum(poly[i].x * poly[(i + 1) % len(poly)].y - poly[(i + 1) % len(poly)].x * poly[i].y for i in range(len(poly)))


def ccw(poly):
    return poly if signed_area(poly) > 0 else list(reversed(poly))


def normals_out(poly):
    """Outward 2D normals of a counter-clockwise polygon."""
    out = []
    for i in range(len(poly)):
        t = (poly[(i + 1) % len(poly)] - poly[i - 1]).normalized()
        out.append(Vector((t.y, -t.x, 0.0)))
    return out


def offset(poly, d):
    """Move a CCW polygon inward by d (negative d grows it)."""
    return [p - n * d for p, n in zip(poly, normals_out(poly))]


def chaikin(poly, iterations=2):
    for _ in range(iterations):
        nxt = []
        for i in range(len(poly)):
            a, b = poly[i], poly[(i + 1) % len(poly)]
            nxt += [a.lerp(b, 0.25), a.lerp(b, 0.75)]
        poly = nxt
    return poly


# ---------------------------------------------------------------- Blender helpers
def hexrgb(h):
    h = h.lstrip("#")
    srgb = [int(h[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in srgb)


def material(name, color, metallic=0.0, roughness=0.5, coat=0.0, coat_rough=0.05, image=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*hexrgb(color), 1)
    b.inputs["Metallic"].default_value = metallic
    b.inputs["Roughness"].default_value = roughness
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Coat Roughness"].default_value = coat_rough
    if image:
        tex = nt.nodes.new("ShaderNodeTexImage")
        tex.image = bpy.data.images.load(image)
        tex.interpolation = "Cubic"
        nt.links.new(tex.outputs["Color"], b.inputs["Base Color"])
    return m


def link(ob, parent=None):
    bpy.context.collection.objects.link(ob)
    if parent:
        ob.parent = parent
    return ob


def mesh_object(name, bm, mat, parent=None, smooth=True, split=None):
    me = bpy.data.meshes.new(name)
    bm.normal_update()
    bm.to_mesh(me)
    bm.free()
    ob = link(bpy.data.objects.new(name, me), parent)
    me.materials.append(mat)
    for p in me.polygons:
        p.use_smooth = smooth
    if split:
        m = ob.modifiers.new("split", "EDGE_SPLIT")
        m.split_angle = math.radians(split)
    return ob


def empty(name, parent=None, loc=(0, 0, 0)):
    e = bpy.data.objects.new(name, None)
    e.location = loc
    return link(e, parent)


def aim(ob, direction):
    ob.rotation_mode = "QUATERNION"
    ob.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(Vector(direction).normalized())


def revolve(name, profile, mat, parent=None, seg=72, split=35, closed=True):
    """Surface of revolution about local Z from (r, z) profile points."""
    bm = bmesh.new()
    rings = []
    for r, z in profile:
        if r < 1e-6:
            rings.append([bm.verts.new((0, 0, z))] * seg)
            continue
        rings.append([bm.verts.new((r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z)) for i in range(seg)])
    count = len(rings) if closed else len(rings) - 1
    for j in range(count):
        a, b = rings[j], rings[(j + 1) % len(rings)]
        for i in range(seg):
            q = [a[i], a[(i + 1) % seg], b[(i + 1) % seg], b[i]]
            q = [v for k, v in enumerate(q) if v not in q[:k]]
            if len(q) >= 3:
                bm.faces.new(q)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_object(name, bm, mat, parent, split=split)


def rounded_box(name, size, mat, parent=None, loc=(0, 0, 0), bevel=0.2, segments=3):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    ob = mesh_object(name, bm, mat, parent, smooth=True)
    ob.location = loc
    bv = ob.modifiers.new("bevel", "BEVEL")
    bv.width = bevel
    bv.segments = segments
    bv.harden_normals = False
    es = ob.modifiers.new("split", "EDGE_SPLIT")
    es.split_angle = math.radians(40)
    return ob


def apply_all(ob):
    bpy.context.view_layer.objects.active = ob
    for o in bpy.context.selected_objects:
        o.select_set(False)
    ob.select_set(True)
    for mod in list(ob.modifiers):
        bpy.ops.object.modifier_apply(modifier=mod.name)


def adopt(ob, parent, model_matrix=None):
    """Parent ob to a node whose local frame is the model frame, keeping ob's model-space placement."""
    m = (model_matrix or ob.matrix_world).copy()
    ob.parent = parent
    ob.matrix_parent_inverse.identity()
    ob.matrix_basis = m
    return ob


def bvh(ob):
    dg = bpy.context.evaluated_depsgraph_get()
    return BVHTree.FromObject(ob.evaluated_get(dg), dg)


def import_svg_mesh(path, name):
    before = set(bpy.data.objects)
    bpy.ops.import_curve.svg(filepath=path)
    curves = [o for o in bpy.data.objects if o not in before]
    for o in bpy.context.selected_objects:
        o.select_set(False)
    for c in curves:
        c.select_set(True)
    bpy.context.view_layer.objects.active = curves[0]
    bpy.ops.object.convert(target="MESH")
    if len(curves) > 1:
        bpy.ops.object.join()
    ob = bpy.context.view_layer.objects.active
    ob.name = name
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    for col in list(ob.users_collection):
        col.objects.unlink(ob)
    bpy.context.collection.objects.link(ob)
    return ob


def normalise_text(ob, height, center=True):
    """Scale a flat text mesh to a given height (along its local Y) and centre it on the origin."""
    me = ob.data
    xs = [v.co.x for v in me.vertices]
    ys = [v.co.y for v in me.vertices]
    k = height / (max(ys) - min(ys))
    cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    for v in me.vertices:
        v.co = Vector(((v.co.x - cx) * k, (v.co.y - cy) * k, 0.0))
    return (max(xs) - min(xs)) * k


def project(ob, tree, direction, lift, fallback=None):
    """Drop every vertex of ob (world space) onto the surface in tree along direction."""
    mw = ob.matrix_world
    inv = mw.inverted()
    d = Vector(direction).normalized()
    for v in ob.data.vertices:
        w = mw @ v.co
        hit, nrm, _, _ = tree.ray_cast(w - d * 20, d, 60)
        if hit is None and fallback is not None:
            hit, nrm, _, _ = fallback.ray_cast(w - d * 20, d, 60)
        if hit is not None:
            v.co = inv @ (hit - d * lift)


# ---------------------------------------------------------------- the build
SEG = 128  # samples around the outline
WALL = 2.0  # straight shell wall under the faceplate
FP_T = 1.6  # faceplate thickness at the edge
NDIR = Vector((0.55, -0.08, -0.83)).normalized()  # nozzle axis
R_NECK = 3.35  # tube radius where the shell becomes the nozzle
NECK_TOP = Vector((3.0, -2.1, -7.6))  # centre of the ring where the body has become a tube
BEND_R = 3.6  # radius of the elbow that turns the tube onto the nozzle axis (> R_NECK: no folds)


def elbow():
    """Frames along the elbow from straight down (-Z) to NDIR: list of (centre, rotation)."""
    t0 = Vector((0, 0, -1))
    n0 = (NDIR - t0 * NDIR.dot(t0)).normalized()
    axis = t0.cross(NDIR).normalized()
    phi = t0.angle(NDIR)
    centre = NECK_TOP + n0 * BEND_R
    frames = []
    for k in range(1, 7):
        th = phi * k / 6
        q = Quaternion(axis, th)
        frames.append((centre + q @ (NECK_TOP - centre), q))
    return frames


ELBOW = elbow()
NOZZLE_BASE = ELBOW[-1][0] + NDIR * 0.25  # where the separate nozzle part starts


def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene

    M = {
        "resin": material("resin", "#0b0b0b", 0.0, 0.16, coat=1.0, coat_rough=0.04),
        "plate": material("plate", "#ffffff", 0.0, 0.32, coat=0.4, coat_rough=0.02, image=os.path.join(HERE, "textures", "faceplate.png")),
        "band": material("band", "#222224", 0.15, 0.62),
        "ink": material("ink", "#ecebe6", 0.0, 0.45),
        "print": material("print", "#9a9891", 0.0, 0.6),
        "socket": material("socket", "#111111", 0.0, 0.42),
        "gold": material("gold", "#d6a85a", 1.0, 0.22),
        "steel": material("steel", "#b5b3ad", 1.0, 0.3),
        "mesh": material("mesh", "#3a3a3a", 1.0, 0.55),
        "dark": material("dark", "#141414", 0.3, 0.6),
        "red": material("red", "#c4161c", 0.0, 0.35),
        "silicone": material("silicone", "#55575b", 0.0, 0.4),
        "board": material("board", "#1d3326", 0.1, 0.5),
        "part": material("part", "#c7a56a", 0.2, 0.45),
        "ceramic": material("ceramic", "#e4e1d8", 0.0, 0.55),
        "brass": material("brass", "#b08a3c", 1.0, 0.32),
        "tube": material("tube", "#d9d6cc", 0.0, 0.35),
    }

    root = empty("angosta_one_concept")
    # glTF is Y-up: Blender (x, y, z) -> glTF (x, z, -y). Rotating the root by
    # +90 deg about X sends model +Z to Blender -Y, which lands on glTF +Z.
    root.rotation_euler = (math.radians(90), 0, 0)

    # outline in mm, uniform spacing, counter-clockwise
    dense = catmull([mm(p) for p in SHAPE["outline"]], 40)
    OUTL = ccw(resample(dense, SEG))
    NOUT = normals_out(OUTL)
    C = sum(OUTL, Vector()) / len(OUTL)
    log("outline bbox x", round(min(p.x for p in OUTL), 2), round(max(p.x for p in OUTL), 2), "y", round(min(p.y for p in OUTL), 2), round(max(p.y for p in OUTL), 2))

    # ------------------------------------------------ 02 faceplate
    crown = lambda d: 0.32 * (1 - (1 - min(d, 9.0) / 9.0) ** 2)
    R = 0.75  # edge radius
    prof = [(0.0, 0.0), (0.0, FP_T - R)]
    for a in range(1, 7):
        t = math.radians(15 * a)
        prof.append((R - R * math.cos(t), FP_T - R + R * math.sin(t)))
    prof += [(1.2, FP_T), (1.8, FP_T), (2.6, FP_T), (3.6, FP_T)]
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("UVMap")
    rings = []
    for d, z in prof:
        ring = offset(OUTL, d)
        rings.append([bm.verts.new((p.x, p.y, z + (crown(d) if d > 0 else 0.0))) for p in ring])
    inner = offset(OUTL, 3.6)
    for f in (0.8, 0.6, 0.4, 0.2):
        deq = 3.6 + (1 - f) * 5.4
        rings.append([bm.verts.new((C.x + (p.x - C.x) * f, C.y + (p.y - C.y) * f, FP_T + crown(deq))) for p in inner])
    centre = bm.verts.new((C.x, C.y, FP_T + crown(9.0)))
    for j in range(len(rings) - 1):
        a, b = rings[j], rings[j + 1]
        for i in range(SEG):
            bm.faces.new((a[i], a[(i + 1) % SEG], b[(i + 1) % SEG], b[i]))
    for i in range(SEG):
        bm.faces.new((rings[-1][i], rings[-1][(i + 1) % SEG], centre))
    bottom = bm.verts.new((C.x, C.y, 0.0))
    for i in range(SEG):
        bm.faces.new((rings[0][(i + 1) % SEG], rings[0][i], bottom))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        for lp in f.loops:
            lp[uv].uv = uv_of(lp.vert.co)
    plate = mesh_object("faceplate", bm, M["plate"], root, split=50)
    apply_all(plate)

    # ANGOSTA band: a smooth matte wrap along the lower-left edge. It follows
    # the faceplate's own surface (flush, no step), rolls over the rounded rim
    # onto the side, and closes in rounded ends, like the soft-edged panels
    # on resin shells.
    tree = bvh(plate)

    def surface_z(p):
        hit, _, _, _ = tree.ray_cast(Vector((p.x, p.y, 10)), Vector((0, 0, -1)), 20)
        return hit.z if hit else FP_T

    BAND = SHAPE["band"]
    fine = ccw(resample(dense, 1024))
    fine_n = normals_out(fine)
    near = lambda px_: min(range(len(fine)), key=lambda k: (fine[k] - mm(px_)).length)
    i_s, i_c, i_e = near(BAND["start"]), near(BAND["corner"]), near(BAND["end"])
    walk, k = [], i_s
    while True:
        walk.append(k)
        if k == i_e:
            break
        k = (k + 1) % len(fine)
    if i_c not in walk:  # go the other way round
        walk, k = [], i_s
        while True:
            walk.append(k)
            if k == i_e:
                break
            k = (k - 1) % len(fine)
    walk = walk[:: max(1, len(walk) // 220)]
    Wtop = BAND["width_mm"] + BAND["gap_mm"]  # how far the band reaches in from the rim, on top
    arc_half = R * math.pi / 4
    side_len = FP_T - R - 0.2  # how far it wraps down the side
    top_len = Wtop - R
    lift = 0.012  # just proud of the faceplate, so it never z-fights

    def profile(k, s):
        """Point and normal on the faceplate surface at outline sample k,
        arc length s from the middle of the rounded edge (+ inward over the
        top, - down the side)."""
        o, n_ = fine[k], fine_n[k]
        if -arc_half <= s <= arc_half:
            a = math.pi / 4 + s / R
            d = R - R * math.cos(a)
            z = FP_T - R + R * math.sin(a) + crown(d)
            nrm = (n_ * math.cos(a) + Vector((0, 0, math.sin(a)))).normalized()
        elif s > arc_half:
            d = R + (s - arc_half)
            p_ = o - n_ * d
            z = surface_z(p_)
            nrm = Vector((0, 0, 1))
        else:
            d = 0.0
            z = FP_T - R - (-arc_half - s)
            nrm = n_
        p_ = o - n_ * d
        return Vector((p_.x, p_.y, z)) + nrm * lift

    # length along the edge, for the rounded ends
    along = [0.0]
    for a_, b_ in zip(walk, walk[1:]):
        along.append(along[-1] + (fine[b_] - fine[a_]).length)
    total = along[-1]
    END = 1.6  # length of each rounded end

    def taper(t):
        e = min(t, total - t)
        x = min(1.0, e / END)
        return math.sqrt(max(0.0, 1 - (1 - x) ** 2))

    M_ACROSS = 28
    bm = bmesh.new()
    grid = []
    for k, t in zip(walk, along):
        tp = taper(t)
        lo_s, hi_s = -(arc_half + side_len) * tp, (arc_half + top_len) * tp
        grid.append([bm.verts.new(profile(k, lo_s + (hi_s - lo_s) * j / (M_ACROSS - 1))) for j in range(M_ACROSS)])
    for r0, r1 in zip(grid, grid[1:]):
        for j in range(M_ACROSS - 1):
            bm.faces.new((r0[j], r1[j], r1[j + 1], r0[j + 1]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bm.normal_update()
    if sum(f.normal.z for f in bm.faces) < 0:
        bmesh.ops.reverse_faces(bm, faces=bm.faces)
    band = mesh_object("faceplate_band", bm, M["band"], plate)

    # diagonal run for the lettering: from the band start to the corner
    o_s, o_c = fine[i_s], fine[i_c]
    d1 = (o_c - o_s).normalized()
    n1 = Vector((-d1.y, d1.x, 0))
    if n1.dot(C - o_s) < 0:
        n1 = -n1
    Wb = Wtop

    # lettering: Lambda N G O S T Lambda, set along the band's curve. Each
    # glyph is placed on the band's centre line and turned to follow it, so
    # the word bends with the band instead of running in a straight line.
    txt = import_svg_mesh(os.path.join(HERE, "art", "angosta-text.svg"), "faceplate_text")
    cap = 0.55
    width = normalise_text(txt, cap)
    d_mid = (R + Wtop) / 2 + 0.05
    centre_line = [fine[k] - fine_n[k] * d_mid for k in walk]
    cl_len = [0.0]
    for a_, b_ in zip(centre_line, centre_line[1:]):
        cl_len.append(cl_len[-1] + (b_ - a_).length)

    def at(t):
        """Point and unit tangent on the centre line at arc length t."""
        t = max(0.0, min(cl_len[-1], t))
        i = max(1, min(len(cl_len) - 1, next((j for j, L in enumerate(cl_len) if L >= t), len(cl_len) - 1)))
        f = (t - cl_len[i - 1]) / max(1e-9, cl_len[i] - cl_len[i - 1])
        p_ = centre_line[i - 1].lerp(centre_line[i], f)
        lo, hi = centre_line[max(0, i - 3)], centre_line[min(len(centre_line) - 1, i + 2)]
        return p_, (hi - lo).normalized()

    # split the word into glyphs (one connected island each), left to right
    bmt = bmesh.new()
    bmt.from_mesh(txt.data)
    islands, seen = [], set()
    for f in bmt.faces:
        if f.index in seen:
            continue
        stack, isl = [f], []
        seen.add(f.index)
        while stack:
            g = stack.pop()
            isl.append(g)
            for e in g.edges:
                for h in e.link_faces:
                    if h.index not in seen:
                        seen.add(h.index)
                        stack.append(h)
        verts = {v for g in isl for v in g.verts}
        cx = sum(v.co.x for v in verts) / len(verts)
        islands.append((cx, verts))
    islands.sort(key=lambda it: it[0])
    usable = cl_len[-1] - 2 * END
    k_ = min(1.0, usable / width)
    t_mid = END + usable / 2
    for cx, verts in islands:
        pos, tan = at(t_mid + cx * k_)
        rot = Matrix.Rotation(math.atan2(tan.y, tan.x), 3, "Z")
        for v in verts:
            local = Vector(((v.co.x - cx) * k_, v.co.y * k_, 0.0))
            w = pos.to_3d() + rot @ local
            v.co = Vector((w.x, w.y, surface_z(w) + lift + 0.01))
    bmt.to_mesh(txt.data)
    bmt.free()
    txt.matrix_world = Matrix.Identity(4)
    txt.data.materials.clear()
    txt.data.materials.append(M["ink"])
    adopt(txt, plate)
    log("band: centre line mm", round(cl_len[-1], 2), "text mm", round(width * k_, 2), "glyphs", len(islands))

    # a tiny marker for the web callout dot: on the band, at the corner
    mark_p = o_c + n1 * ((R + Wb) / 2) - d1 * 0.8
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=0.05)
    anchor = mesh_object("faceplate_anchor", bm, M["band"], plate)
    anchor.location = (mark_p.x, mark_p.y, surface_z(mark_p) + 0.05)

    # ------------------------------------------------ 01 shell (lofted into the nozzle)
    bulge_dir = Vector((-0.75, -0.25, 0)).normalized()
    bm = bmesh.new()
    rings = []
    for z in (0.0, -0.9, -1.8, -WALL):
        rings.append([bm.verts.new((p.x, p.y, z)) for p in OUTL])
    # Body: one cubic Bezier per meridian, from the bottom of the straight
    # wall (heading straight down) to the matching point on the neck ring
    # (also heading straight down). Each meridian is a smooth curve and
    # neighbours stay close, so the surface cannot fold.
    NB = 22
    dirs = [(Vector((p.x, p.y, 0)) - C.to_3d()).normalized() for p in OUTL]
    meridians = []
    for p, nrm, u in zip(OUTL, NOUT, dirs):
        p0 = Vector((p.x, p.y, -WALL))
        p3 = NECK_TOP + u * R_NECK
        reach = (p3.xy - p0.xy).length
        fullness = 0.55 + 0.6 * max(0.0, u.dot(bulge_dir))
        p1 = p0 + Vector((0, 0, -3.0)) + nrm * fullness
        p2 = p3 + Vector((0, 0, 0.7 + 0.15 * reach))
        meridians.append((p0, p1, p2, p3))
    for j in range(1, NB + 1):
        t = j / NB
        ring = []
        for p0, p1, p2, p3 in meridians:
            ring.append(bm.verts.new(p0 * (1 - t) ** 3 + p1 * 3 * (1 - t) ** 2 * t + p2 * 3 * (1 - t) * t * t + p3 * t ** 3))
        rings.append(ring)
    for centre, q in ELBOW:
        rings.append([bm.verts.new(centre + q @ (u * R_NECK)) for u in dirs])
    for a in (0.12, 0.25):
        centre, q = ELBOW[-1][0] + NDIR * a, ELBOW[-1][1]
        rings.append([bm.verts.new(centre + q @ (u * R_NECK)) for u in dirs])
    for j in range(len(rings) - 1):
        a, b = rings[j], rings[j + 1]
        for i in range(SEG):
            bm.faces.new((a[i], a[(i + 1) % SEG], b[(i + 1) % SEG], b[i]))
    bm.normal_update()
    probe = Vector((1.5, -1.0, -5.0))
    if sum((f.calc_center_median() - probe).dot(f.normal) for f in bm.faces) < 0:
        bmesh.ops.reverse_faces(bm, faces=bm.faces)
    shell = mesh_object("shell", bm, M["resin"], root)
    sub = shell.modifiers.new("smooth", "SUBSURF")
    sub.levels = sub.render_levels = 1
    sol = shell.modifiers.new("wall", "SOLIDIFY")
    sol.thickness = 0.9
    sol.offset = -1
    sol.use_even_offset = True
    sol.use_rim = True
    es = shell.modifiers.new("split", "EDGE_SPLIT")
    es.split_angle = math.radians(55)
    apply_all(shell)
    shell_tree = bvh(shell)

    def on_wall(name, outline_px, z, mat, build, parent):
        """Place a part on the straight wall at the outline point nearest outline_px."""
        p = mm(outline_px)
        i = min(range(SEG), key=lambda k: (OUTL[k] - p).length)
        nrm, tan = NOUT[i], (OUTL[(i + 1) % SEG] - OUTL[i - 1]).normalized()
        frame = Matrix((tan, Vector((0, 0, 1)), nrm)).transposed().to_4x4()
        frame.translation = OUTL[i] + Vector((0, 0, z))
        ob = build(name, mat, None)
        return adopt(ob, parent, frame)

    # connector: a flush 0.78 mm 2-pin socket set into the upper left wall
    def socket_body(name, mat, parent):
        bm = bmesh.new()
        L, H, R2 = 4.0, 1.9, 0.95
        pts = []
        for k in range(24):
            a = math.pi / 2 + math.pi * k / 23
            pts.append((-L / 2 + R2 + R2 * math.cos(a), R2 * math.sin(a) * H / (2 * R2)))
        for k in range(24):
            a = -math.pi / 2 + math.pi * k / 23
            pts.append((L / 2 - R2 + R2 * math.cos(a), R2 * math.sin(a) * H / (2 * R2)))
        front = [bm.verts.new((x, y, 0.03)) for x, y in pts]
        back = [bm.verts.new((x, y, -1.3)) for x, y in pts]
        bm.faces.new(front)
        bm.faces.new(list(reversed(back)))
        for i in range(len(pts)):
            bm.faces.new((front[i], back[i], back[(i + 1) % len(pts)], front[(i + 1) % len(pts)]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        return mesh_object(name, bm, mat, parent, split=40)

    socket = on_wall("socket", (292, 452), -1.3, M["socket"], socket_body, shell)
    for idx, x in enumerate((-0.8, 0.8)):
        pin = revolve(f"socket_pin_{idx}", [(0, 0.06), (0.36, 0.06), (0.36, -0.05), (0.22, -0.05), (0.22, -0.4), (0, -0.4)], M["gold"], socket, seg=24, split=50)
        pin.location = (x, 0, 0)
    dot = revolve("socket_r_mark", [(0, 0.07), (0.22, 0.07), (0.22, 0.0), (0, 0.0)], M["red"], socket, seg=20, split=50)
    dot.location = (1.55, 0.55, 0)

    # pressure vent on the right wall
    def vent_body(name, mat, parent):
        return revolve(name, [(0, 0.02), (0.55, 0.02), (0.62, -0.02), (0.62, -0.4), (0, -0.4)], mat, parent, seg=32, split=45)

    vent = on_wall("vent", (999, 640), -1.3, M["steel"], vent_body, shell)
    grille = revolve("vent_mesh", [(0, 0.03), (0.44, 0.03), (0.44, 0.0), (0, 0.0)], M["mesh"], vent, seg=32, split=50)

    # laser-printed wordmark and serial on the inner shell
    def print_on_shell(svg, name, height, centre_hint, along, mirror=False):
        d = (centre_hint - Vector((1.0, -0.5, -6.0))).normalized()
        hit, nrm, _, _ = shell_tree.ray_cast(centre_hint + d * 20, -d, 60)
        if hit is None:
            log("print miss", name)
            return None
        if nrm.dot(d) < 0:  # make the normal face the side the ray came from
            nrm = -nrm
        ob = import_svg_mesh(svg, name)
        normalise_text(ob, height)
        if mirror:  # this SVG imports mirrored; flip it back and keep faces pointing up
            for v in ob.data.vertices:
                v.co.x = -v.co.x
            bmf = bmesh.new()
            bmf.from_mesh(ob.data)
            bmesh.ops.reverse_faces(bmf, faces=bmf.faces)
            bmf.to_mesh(ob.data)
            bmf.free()
        x = (Vector(along) - nrm * Vector(along).dot(nrm)).normalized()
        y = nrm.cross(x).normalized()
        ob.matrix_world = Matrix((x, y, nrm)).transposed().to_4x4()
        ob.matrix_world.translation = hit + nrm * 1.5
        bpy.context.view_layer.update()
        bmw = bmesh.new()
        bmw.from_mesh(ob.data)
        bmesh.ops.subdivide_edges(bmw, edges=bmw.edges, cuts=2, use_grid_fill=True)
        bmw.to_mesh(ob.data)
        bmw.free()
        project(ob, shell_tree, -nrm, 0.015)
        ob.data.materials.clear()
        ob.data.materials.append(M["print"])
        return adopt(ob, shell)

    print_on_shell(os.path.join(REPO, "docs", "brand", "echelis-wordmark-on-dark.svg"), "shell_wordmark", 0.85, Vector((-2.6, 2.2, -6.0)), (-1, 0.15, 0))
    print_on_shell(os.path.join(HERE, "art", "serial-text.svg"), "shell_serial", 0.42, Vector((-2.2, 0.6, -6.6)), (-1, 0.15, 0))

    # ------------------------------------------------ 03 nozzle (+ filter)
    n0 = NOZZLE_BASE
    nozzle = empty("nozzle", root, n0)
    aim(nozzle, NDIR)
    revolve(
        "nozzle_body",
        [(R_NECK, 0.0), (R_NECK, 0.15), (3.1, 0.5), (2.95, 0.7), (2.95, 2.0), (3.02, 2.12), (3.3, 2.25), (3.42, 2.48), (3.42, 2.82), (3.32, 3.05), (3.1, 3.16), (2.5, 3.16), (2.45, 3.05), (2.45, 0.0)],
        M["resin"],
        nozzle,
        seg=96,
        split=38,
    )
    revolve("nozzle_filter", [(0, 3.01), (2.46, 3.01), (2.46, 2.94), (0, 2.94)], M["mesh"], nozzle, seg=64, split=50)
    revolve("nozzle_filter_ring", [(2.2, 3.05), (2.46, 3.05), (2.46, 2.92), (2.2, 2.92)], M["steel"], nozzle, seg=64, split=50)

    # ------------------------------------------------ ear tip: wide-bore silicone, DUNU-style
    tip = empty("eartip", root, n0)
    aim(tip, NDIR)
    stem_in, stem_out = 2.98, 3.62
    top = 3.6  # just past the nozzle lip
    cap_outer = [(stem_out, top), (4.6, top - 0.06), (5.6, top - 0.34), (6.45, top - 0.9), (7.05, top - 1.75), (7.35, top - 2.8), (7.3, top - 3.9), (7.0, top - 4.85), (6.55, top - 5.5)]
    cap_inner = [(6.22, top - 5.32), (6.6, top - 4.75), (6.82, top - 3.85), (6.84, top - 2.85), (6.58, top - 1.95), (6.05, top - 1.3), (5.35, top - 0.88), (4.5, top - 0.68), (stem_out, top - 0.62)]
    profile = [(stem_in, 0.3), (stem_in, top - 0.12), (stem_in + 0.12, top)] + cap_outer + [(6.36, top - 5.6)] + cap_inner + [(stem_out, 0.42), (stem_out - 0.15, 0.25), (stem_in + 0.1, 0.2)]
    body = revolve("eartip_body", profile, M["silicone"], tip, seg=96, split=None)
    sub = body.modifiers.new("smooth", "SUBSURF")
    sub.levels = sub.render_levels = 1
    apply_all(body)
    tip.location = n0 + NDIR * 0.15

    # ------------------------------------------------ 04 drivers (+ tubes)
    drivers = empty("drivers", root)
    mouth = NECK_TOP + Vector((0, 0, 0.6))
    dd_c = Vector((-0.6, 0.9, -2.7))
    dd = empty("driver_dd", drivers, dd_c)
    aim(dd, Vector((0.25, -0.2, -1.0)))
    revolve("dd_can", [(0, -1.0), (3.4, -1.0), (3.65, -0.8), (3.65, 0.8), (3.45, 1.0), (0, 1.0)], M["steel"], dd, seg=72, split=40)
    revolve("dd_rim", [(3.0, 1.0), (3.6, 1.0), (3.6, 1.18), (3.0, 1.18)], M["dark"], dd, seg=72, split=40)
    revolve("dd_grille", [(0, 1.02), (2.8, 1.02), (2.8, 1.1), (0, 1.1)], M["mesh"], dd, seg=72, split=50)
    revolve("dd_vent", [(0, -1.0), (0.45, -1.0), (0.45, -1.12), (0, -1.12)], M["dark"], dd, seg=24, split=50)
    ba_c = Vector((1.6, -0.8, -3.6))
    ba = rounded_box("driver_ba", (3.2, 1.9, 2.5), M["steel"], drivers, ba_c, bevel=0.25)
    aim(ba, mouth - ba_c)
    spout = revolve("ba_spout", [(0, 0), (0.65, 0), (0.65, 1.4), (0.5, 1.5), (0, 1.5)], M["steel"], ba, seg=24, split=40)
    spout.location = (0, 0, 1.2)
    pz_c = Vector((-2.4, -2.0, -2.3))
    pz = empty("driver_piezo", drivers, pz_c)
    aim(pz, mouth - pz_c)
    revolve("piezo_disc", [(0, -0.15), (2.2, -0.15), (2.3, 0.0), (2.2, 0.15), (0, 0.15)], M["brass"], pz, seg=64, split=40)
    revolve("piezo_ceramic", [(0, 0.15), (1.7, 0.15), (1.7, 0.32), (0, 0.32)], M["ceramic"], pz, seg=64, split=40)

    def tube(name, start, end, bend):
        cu = bpy.data.curves.new(name, "CURVE")
        cu.dimensions = "3D"
        cu.bevel_depth = 0.55
        cu.bevel_resolution = 4
        cu.resolution_u = 16
        sp = cu.splines.new("BEZIER")
        sp.bezier_points.add(1)
        a, b = sp.bezier_points
        a.co, b.co = start, end
        for p in (a, b):
            p.handle_left_type = p.handle_right_type = "FREE"
        a.handle_right = start + bend
        a.handle_left = start - bend
        b.handle_left = end - NDIR * 2.0
        b.handle_right = end + NDIR * 2.0
        ob = link(bpy.data.objects.new(name, cu), drivers)
        cu.materials.append(M["tube"])
        return ob

    tube("tube_dd", dd_c + (mouth - dd_c).normalized() * 1.5, mouth + Vector((0.7, 0.3, 0)), (mouth - dd_c).normalized() * 1.5)
    tube("tube_ba", ba_c + (mouth - ba_c).normalized() * 3.2, mouth + Vector((-0.5, 0.5, 0)), (mouth - ba_c).normalized() * 0.8)
    tube("tube_piezo", pz_c + (mouth - pz_c).normalized() * 0.6, mouth + Vector((-0.2, -0.7, 0)), (mouth - pz_c).normalized() * 2.0)

    # ------------------------------------------------ 05 crossover
    cross = empty("crossover", root, (-1.2, 3.6, -0.55))
    cross.rotation_euler = (0, 0, math.radians(-12))
    rounded_box("crossover_board", (7.2, 4.4, 0.6), M["board"], cross, bevel=0.15)
    parts = [((-2.1, 0.9, 0.55), (1.6, 0.8, 0.5), "part"), ((-0.1, 0.9, 0.55), (1.6, 0.8, 0.5), "part"), ((2.1, 0.9, 0.5), (1.0, 0.55, 0.4), "dark"),
             ((-1.7, -0.9, 0.5), (1.0, 0.55, 0.4), "dark"), ((1.0, -0.9, 0.65), (2.0, 1.2, 0.7), "dark")]
    for n_, (loc, size, mat) in enumerate(parts):
        rounded_box(f"crossover_part_{n_}", size, M[mat], cross, loc, bevel=0.08, segments=2)
    for n_, x in enumerate((-3.0, -2.3, 2.6, 3.1)):
        rounded_box(f"crossover_pad_{n_}", (0.5, 0.7, 0.08), M["gold"], cross, (x, -1.75, 0.33), bevel=0.02, segments=1)

    # ------------------------------------------------ finalise
    bpy.context.view_layer.update()
    for ob in list(bpy.data.objects):
        if ob.type == "CURVE":
            for o in bpy.context.selected_objects:
                o.select_set(False)
            ob.select_set(True)
            bpy.context.view_layer.objects.active = ob
            bpy.ops.object.convert(target="MESH")
            for p in ob.data.polygons:
                p.use_smooth = True
        elif ob.type == "MESH" and ob.modifiers:
            apply_all(ob)

    # sanity check: internal parts must stay inside the shell. From a point on
    # the body's axis, the first shell hit toward a part's vertex must lie
    # beyond that vertex.
    stree = bvh(shell)
    axis_pts = [Vector((C.x, C.y, z)).lerp(NECK_TOP, max(0.0, (-z - WALL) / (-NECK_TOP.z - WALL))) for z in (-1.0, -3.0, -5.0, -7.0, -9.0)]
    poke = {}
    for grp in ("drivers", "crossover"):
        node = bpy.data.objects[grp]
        for ob in [node] + list(node.children_recursive):
            if ob.type != "MESH":
                continue
            mw = root.matrix_world.inverted() @ ob.matrix_world
            for v in list(ob.data.vertices)[::7]:
                w = mw @ v.co
                a_ = min(axis_pts, key=lambda q: abs(q.z - w.z))
                dvec = w - a_
                if dvec.length < 1e-6:
                    continue
                hit, _, _, dist = stree.ray_cast(a_, dvec.normalized(), 50)
                if hit is not None and dist < dvec.length:
                    poke[ob.name] = poke.get(ob.name, 0) + 1
    log("parts poking through shell:", poke or "none")

    tris = {}
    for ob in bpy.data.objects:
        if ob.type == "MESH":
            ob.data.calc_loop_triangles()
            top_ = ob
            while top_.parent and top_.parent != root:
                top_ = top_.parent
            tris[top_.name] = tris.get(top_.name, 0) + len(ob.data.loop_triangles)
    log("triangles per part:", tris, "total", sum(tris.values()))
    return root, scene


# ---------------------------------------------------------------- previews
EXPLODE = {"shell": -7, "faceplate": 21, "nozzle": -19, "eartip": -30, "drivers": 2, "crossover": 11.5}


def to_world(v):
    """Model mm -> Blender world (root rotated +90 deg about X)."""
    return Vector((v[0], -v[2], v[1]))


def render(scene, root, path, view):
    moved = []
    if view == "exploded":
        for ob in root.children:
            if ob.name in EXPLODE:
                moved.append((ob, ob.location.copy()))
                ob.location = ob.location + Vector((0, 0, EXPLODE[ob.name]))
    hidden = []
    for a in ARGV:
        if a.startswith("--only="):
            keep = a[len("--only="):].split(",")
            for ob in root.children:
                if ob.name not in keep:
                    for o in [ob] + list(ob.children_recursive):
                        if not o.hide_render:
                            o.hide_render = True
                            hidden.append(o)
    cam_d = bpy.data.cameras.new("cam")
    cam_d.lens = 85
    cam = bpy.data.objects.new("cam", cam_d)
    scene.collection.objects.link(cam)
    setups = {
        # (target in model mm, view direction in model space, distance)
        "front": ((1.5, -1.0, -3.0), (0.32, 0.12, 1.0), 118),
        "hero": ((1.5, -1.0, -3.0), (0.6, 0.25, 0.8), 118),
        "back": ((2.0, -1.0, -6.0), (-0.75, 0.35, -0.65), 112),
        "side": ((2.5, -1.5, -7.0), (1.0, 0.18, -0.15), 120),
        "exploded": ((2.0, -1.0, -13.0), (-0.95, 0.35, 0.35), 250),
        "poster": ((2.2, -1.5, -3.5), (0.38, 0.1, 1.0), 112),
        "plate": ((0.0, 0.0, 1.0), (0.0, 0.0, 1.0), 95),
        "band": ((-5.0, -6.0, 1.5), (0.05, 0.05, 1.0), 38),
        "under": ((1.0, -1.0, -6.0), (-0.2, -0.3, -1.0), 115),
        "print": ((-2.4, 1.4, -6.0), (-0.45, 0.35, -0.82), 45),
        "left": ((0.0, 0.0, -5.0), (-1.0, 0.1, -0.2), 115),
    }
    tgt, d, dist = setups[view]
    target = to_world(tgt)
    cam.location = target + to_world(Vector(d).normalized()) * dist
    cam.rotation_euler = (target - cam.location).to_track_quat("-Z", "Y").to_euler()
    scene.camera = cam
    lights = []
    for name, loc, energy, size, col in (
        ("key", (55, -70, 70), 70000, 45, (1, 0.96, 0.9)),
        ("rim", (-70, 55, 40), 45000, 35, (0.85, 0.9, 1)),
        ("strip", (80, 20, 10), 26000, 12, (1, 1, 1)),
        ("fill", (-60, -40, -60), 9000, 40, (1, 1, 1)),
    ):
        ld = bpy.data.lights.new(name, "AREA")
        ld.energy, ld.size, ld.color = energy, size, col
        lo = bpy.data.objects.new(name, ld)
        lo.location = loc
        lo.rotation_euler = (Vector((0, 5, 0)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        scene.collection.objects.link(lo)
        lights.append(lo)
    world = bpy.data.worlds.new("w")
    world.use_nodes = True
    nt = world.node_tree
    bg = nt.nodes["Background"]
    env = nt.nodes.new("ShaderNodeTexEnvironment")
    hdri = os.path.join(bpy.utils.system_resource("DATAFILES"), "studiolights", "world", "studio.exr")
    if os.path.exists(hdri):
        env.image = bpy.data.images.load(hdri)
        nt.links.new(env.outputs["Color"], bg.inputs["Color"])
        bg.inputs[1].default_value = 0.15
    scene.world = world
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 96 if view == "poster" else 64
    scene.cycles.use_denoising = True
    square = view in ("poster",)
    scene.render.resolution_x, scene.render.resolution_y = (1100, 1100) if square else (1400, 900)
    scene.render.film_transparent = True
    scene.render.image_settings.color_mode = "RGBA"
    scene.view_settings.view_transform = "Standard"
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)
    for o in [cam] + lights:
        bpy.data.objects.remove(o)
    for ob, loc in moved:
        ob.location = loc
    for o in hidden:
        o.hide_render = False


try:
    root, scene = build()
    glb = os.path.join(OUT, "angosta-one-concept.raw.glb")
    bpy.ops.export_scene.gltf(filepath=glb, export_format="GLB", export_apply=True, export_yup=True, export_cameras=False, export_lights=False, export_materials="EXPORT", export_image_format="AUTO")
    log("exported", glb, os.path.getsize(glb), "bytes")
    if "--no-render" not in ARGV:
        views = [a[len("--views="):].split(",") for a in ARGV if a.startswith("--views=")]
        for view in (views[0] if views else ["front", "back", "side", "exploded", "poster"]):
            render(scene, root, os.path.join(OUT, f"preview-{view}.png"), view)
        log("rendered previews")
    log("DONE")
except Exception:
    log("FAILED\n" + traceback.format_exc())
finally:
    LOG.close()
    open(os.path.join(OUT, "done.flag"), "w").write("x")
