"""Step 8.5 shared library (exploratory pass, LLM-PLM 7.6): layered params, the dimensions re-derived from the NEW keys,
FreeCAD primitives, and the STEP / metadata writer every 8.5 module uses.

Frames: jig frame z_S (floor 0); params heights are z_A; z_S = z_A + jig.datum_a_above_floor (81.05).
Pure python above the FreeCAD section (the ratings script and pytest import it without FreeCAD).
Work order: research/sean/cr_scratch/step8.4_engineer_work_order.md (1.2 rows 1 to 13, 6.2, 7.1); Design Note 60 rulings D3, D5, D7.
Scratch-run overrides (unset for record builds): STEP8_PARAMS_DEV = a params file in place of params.yaml; STEP8_OUT_DEV = a folder that takes
the STEP files, part records and probe JSON in place of output/step8, parts_cache/step8 and results/probes (star.py then skips frame_profiles.json)."""
import json
import math
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import common  # noqa: E402
import yaml  # noqa: E402

ROOT = common.ROOT
STEP_DIR = pathlib.Path(os.environ["STEP8_OUT_DEV"]) / "step8" if os.environ.get("STEP8_OUT_DEV") else ROOT / "output" / "step8"
META_DIR = pathlib.Path(os.environ["STEP8_OUT_DEV"]) / "meta" if os.environ.get("STEP8_OUT_DEV") else ROOT / "parts_cache" / "step8"
QUINN = ROOT / "research" / "quinn" / "sketch3d" / "out"


# ------------------------------------------------------------------ params (layered, as the suite reads them)
def params():
    p = common.load_params(os.environ.get("STEP8_PARAMS_DEV") or None)
    over = yaml.safe_load((ROOT / "docs" / "sketches" / "proposed_params.yaml").read_text(encoding="utf-8")) or {}

    def fill(dst, src):
        for k, v in src.items():
            if k not in dst:
                dst[k] = v
            elif isinstance(dst[k], dict) and isinstance(v, dict) and not common.is_leaf(dst[k]):
                fill(dst[k], v)
    fill(p, over)
    return p


def G(p, k):
    return common.get(p, k)


QUINN_PARK_Z = 947.84     # upper.park_z of Quinn's 12.4 solids (z_A); the top of the stack sits park_dz above his solids


def park_dz(p):
    """Rise of the upper stack over Quinn's solids: upper.park_z less QUINN_PARK_Z (5.16 at Design Note 63 (h))."""
    return G(p, "upper.park_z") - QUINN_PARK_Z


def quinn(pose="start"):
    d = json.loads((QUINN / f"solids_{pose}.json").read_text(encoding="utf-8"))
    return {s["id"]: s for s in d["solids"]}


# ------------------------------------------------------------------ dimensions re-derived under D5 B (pure python)
def derived(p):
    """Stand, collet, holder, wingnut and washer radii and heights under Design Note 60 (b): cone.alpha 10 over collet.cone_length.
    Existing keys keep their Step 7 values; the growth terms come from collet.cone_length and collet.length (NEW at 8.5)."""
    g = lambda k: G(p, k)
    D = g("jig.datum_a_above_floor")
    tn = math.tan(math.radians(g("cone.alpha")))
    L = g("collet.length")[0]
    Lc = g("collet.cone_length")
    dr = (Lc - g("chain.H")) * tn                                                        # radial growth of the chain at the top
    L_old = g("collet.slit_length") + g("collet.slit_ligament") + g("collet.relief_hole_dia") / 2.0   # Step 5 collet, 32
    dL = L - L_old                                                                       # axial growth of the stack, 64
    r_reg = g("receiver.register_bore_radius") + dr
    r_maj = g("thread.major") / 2.0 + dr
    r_min = g("thread.minor") / 2.0 + dr
    r_hold = r_reg - g("register.g_reg")
    r_cb = r_hold - g("chain.t_h")                                                       # holder cone, bottom
    d_max = g("core.tol") + g("collet.c_i") - g("collet.grip_window_lo")               # 3.5 diametral at K-max
    z_kmax = g("holder.bottom_above_floor_Kmax")
    r_base = r_cb + z_kmax * tn + d_max / 2.0                                           # free collet cone radius at z 0 (contact at K-max)
    pad_top = D + g("base.stand_node_size")[2]
    fl, fh, ft = g("stand.flange_thickness"), g("stand.drain_pocket")[2], g("stand.plinth_slab")      # slab above the cavity (stand.floor_thickness is the flange, 8.6.4)
    floor_top = pad_top + fl + fh + ft
    holder_L = g("holder.length") + dL
    rim = g("receiver.rim_above_floor") + dL
    kd1 = g("collet.grip_window_hi") - 0.0                                              # K d+1: radial closure 0.5 (bore d + 2 on core d + 1)
    close_kd1 = (g("core.tol") + g("collet.c_i") - g("collet.grip_window_hi")) / 2.0
    z_hold = (r_base - r_cb - close_kd1) / tn                                           # holder bottom above the floor at K d+1 (start pose)
    h_wp = g("washer.thickness") - g("nut.washer_pocket_depth")
    hold_top = holder_L + g("holder.flange_thickness") + h_wp + g("nut.plate_thickness") + g("nut.lift_play")
    return {
        "D": D, "tan": tn, "L": L, "Lc": Lc, "dr": dr, "dL": dL, "L_old": L_old,
        "r_reg": r_reg, "r_maj": r_maj, "r_min": r_min, "r_hold": r_hold, "r_cb": r_cb, "r_ct": r_cb - Lc * tn,
        "r_base": r_base, "r_ctop": r_base - L * tn, "d_max": d_max, "close_kd1": close_kd1, "kd1": kd1,
        "pad_top": pad_top, "flange": fl, "cavity": fh, "floor": ft, "floor_top": floor_top,
        "cavity_r": g("receiver.floor_hole_dia") / 2.0 + 4.0, "plinth_r": g("stand.envelope_r") - 5.0,
        "holder_L": holder_L, "rim": rim, "register_depth": holder_L - g("nut.skirt_below_flange"),
        "slit_length": L - g("collet.slit_ligament") - g("collet.relief_hole_dia") / 2.0,
        "z_hold": z_hold, "hold_bot": floor_top + z_hold, "hold_top_rel": hold_top, "collar_t": g("collar.thickness"),
        "r_fl": g("holder.flange_od") / 2.0 + dr, "key_w_holder": g("receiver.key_slot_width") - 2 * 0.22,
        "nut_z0": floor_top + z_hold + holder_L - g("nut.skirt_below_flange"),
        "nut_r_body": g("wingnut.body_od") / 2.0 + dr, "nut_r_bore": r_maj + g("fit.c_r"), "nut_r_crest": r_min + g("fit.c_r"),
        "rim_z": floor_top + g("receiver.rim_above_floor") + dL,
        "nut_r_plate_hole": g("nut.plate_hole_dia") / 2.0 + dr, "nut_r_skirt": g("nut.skirt_r_out") + dr,
        "nut_r_pocket": g("nut.washer_pocket_od") / 2.0 + dr, "nut_r_pad": g("nut.pad_id") / 2.0 + dr,
        "nut_r_tab": g("nut.tab_inner_radius") + dr,
        "washer_ri": g("washer.id") / 2.0 + dr, "washer_ro": g("washer.od") / 2.0 + dr,
        "span": g("wingnut.span"), "key_az": g("receiver.key_offset_deg"), "collet_key_az": g("receiver.key_offset_deg") - 90.0,
        "collet_key_w": 8.0, "collet_slot_w": 8.4,
    }


PRINTED = 1240.0      # placeholder; the probe reads printed_pla.density from params (Prusament PLA, DN 63 (ab))
DENSITY_NOTE = {"steel": 7850.0, "aluminium": 2700.0, "ptfe": 2200.0}   # ASSUMED (catalogue class), kg/m3


# ------------------------------------------------------------------ FreeCAD helpers
def V(x, y=0.0, z=0.0):
    import FreeCAD as App
    return App.Vector(x, y, z)


def box(x0, x1, y0, y1, z0, z1):
    import Part
    return Part.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))


def cyl(c, axis, r, h):
    import Part
    return Part.makeCylinder(r, h, c, axis)


def revolve(pts):
    import Part
    w = Part.makePolygon([V(r, 0, z) for r, z in pts] + [V(pts[0][0], 0, pts[0][1])])
    return Part.Face(w).revolve(V(0, 0, 0), V(0, 0, 1), 360)


def prism(pts, z0, z1):
    """Plan polygon (x, y) extruded z0 to z1."""
    import Part
    v = [V(x, y, z0) for x, y in pts]
    return Part.Face(Part.makePolygon(v + [v[0]])).extrude(V(0, 0, z1 - z0))


def radial_box(theta, r0, r1, half_w, z0, z1):
    b = box(r0, r1, -half_w, half_w, z0, z1)
    b.rotate(V(0, 0, 0), V(0, 0, 1), theta)
    return b


def fuse(shapes):
    s = shapes[0].multiFuse(shapes[1:]) if len(shapes) > 1 else shapes[0]
    return s.removeSplitter()


def cut(base, tools):
    t = tools[0].multiFuse(tools[1:]) if len(tools) > 1 else tools[0]
    return base.cut(t).removeSplitter()


def one_solid(sh):
    sols = sh.Solids
    if len(sols) != 1:
        raise RuntimeError("expected one solid, got %d" % len(sols))
    return sols[0]


def line_ivals(sh, p0, p1, n=None):
    """Material intervals along the segment p0 -> p1 (distance from p0)."""
    import Part
    d = p1.sub(p0)
    L = d.Length
    e = Part.makeLine(p0, p1)
    com = sh.common(e)
    out = []
    for ed in com.Edges:
        a, b = (ed.Vertexes[0].Point.sub(p0)).Length, (ed.Vertexes[-1].Point.sub(p0)).Length
        out.append((min(a, b), max(a, b)))
    return sorted(out)


# ------------------------------------------------------------------ export
def export_part(part_id, instances, meta):
    """instances: [(instance id, solid)]. One STEP per part design, every instance a named Part::Feature in one file.
    meta: per-part record (make, material, features list, print placement) saved to parts_cache/step8/<part>.json."""
    import FreeCAD as App
    import Import
    STEP_DIR.mkdir(parents=True, exist_ok=True)
    META_DIR.mkdir(parents=True, exist_ok=True)
    doc = App.newDocument("s8_" + part_id)
    objs = []
    rec = []
    for iid, sol in instances:
        if not sol.Placement.isIdentity():          # bake a shape location into the geometry (STEP export drops it)
            m = sol.Placement.toMatrix()
            sol = sol.copy()
            sol.Placement = App.Placement()
            sol.transformShape(m, True)
        o = doc.addObject("Part::Feature", iid)
        o.Label = iid
        o.Shape = sol
        objs.append(o)
        bb = sol.optimalBoundingBox(False, False)      # tight: the plain BoundBox of a BSpline (thread) face includes its control points, up to 4.2 mm wide
        rec.append({"id": iid, "valid": bool(sol.isValid()), "solids": len(sol.Solids), "volume_mm3": round(sol.Volume, 3),
                    "bbox": [round(v, 3) for v in (bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax)]})
    doc.recompute()
    out = STEP_DIR / f"{part_id}.step"
    Import.export(objs, str(out))
    App.closeDocument(doc.Name)
    m = dict(meta)
    m.update({"part": part_id, "step": "output/step8/%s.step" % part_id, "instances": rec})
    (META_DIR / f"{part_id}.json").write_text(json.dumps(m, indent=1), encoding="utf-8")
    print("EXPORTED %s %d instances %s" % (part_id, len(instances), [r["valid"] for r in rec]), flush=True)
    return m
