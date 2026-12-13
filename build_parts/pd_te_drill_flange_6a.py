"""te_drill_flange 12.6.6a additive pass (B2 option A): the back cap's aft wall moves into the flange as a lid plug, the pilot skirt runs down to z_F -24
with 12 radial M6 clearance holes for the flange-to-cup joint, and the 12 axial M6 holes on PCD 221 are filled (the cup wall left by the D220 bore
cannot carry them). Clipped additive edits on the production FCStd only: teeth and race groove untouched (keep region r >= 133 checked to 1e-3 mm3).
Features added on the tip: bolt hole fill, lid plug, skirt extension, flange joint holes.
Style pass (Designer Wave 2 DF-1, a second additive pass on the same Body): lid plug pocket (24 cells r 32 to 103 from the plug underside z_F -12 up to
z_F +9, 3.0 race-face skin; 12 radial ribs 3.0 on theta 15 + 30n, ring rib r 65 to 68; r 5 cell corners in the sketch), pocket floor fillet r 3, pocket
mouth break r 1, skirt scallops (skirt cut up to z_F -8 between 22-wide pads on the 12 joint screws; U profile, r 8 inner corners, r 5 pad corners).
Run: freecadcmd build_parts/pd_te_drill_flange_6a.py from the repo root. main() preflights the saved production FCStd (LLM-PLM 5.2.1, F-14) before
it opens and edits it; with no saved FCStd it runs the parent builder's full build (pd_te_drill_flange.py) in a new document first.
Sentinels TE6A_STAGE, STEP8_PD_OK (additive 12.6.6a), TE6A_RECORD_OK."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_6a_common as C  # noqa: E402

B, pd, common = C.B, C.pd, C.common
PART = "te_drill_flange"
FEATS_6A = ["bolt hole fill", "lid plug", "skirt extension", "flange joint holes"]

# ---- keys (PARAMS-PENDING)
OLD_BOLT = dict(n=12, theta0=0.0, pcd=221.0, fill_d=11.2, z=(0.0, 12.0))   # te_backcap.bolt_pcd / te_flange.bolt_cbore (params): filled
PLUG = (10.25, 109.0, -12.0, 0.0)       # PARAMS-PENDING te_flange.plug [r_in = te_rod.clear_bore_d / 2, r_out, z0, z1]
SKIRT = (118.0, 126.5, -24.0)           # PARAMS-PENDING te_flange.skirt [r_in = cup OD / 2, r_out, foot z]
SKIRT_F = (1.0, 5.0)                    # PARAMS-PENDING te_flange.skirt_fillets [edge break, junction]
FJ = dict(n=12, theta0=15.0, z=-14.0, clr_d=6.6, spot_d=11.5, bear_r=125.5)  # PARAMS-PENDING te_flange.joint
POCKET = (32.0, 103.0, -12.0, 9.0)      # PARAMS-PENDING te_flange.plug_pocket [hub r, rim r, mouth z, floor z] (DF-1)
RIBS = (3.0, 65.0, 68.0)                # PARAMS-PENDING te_flange.plug_ribs [radial rib t (12 on te_flange.joint theta), ring rib r0, r1]
POCKET_F = (5.0, 3.0, 1.0)              # PARAMS-PENDING te_flange.plug_pocket_fillets [cell corner, floor, mouth]
SCALLOP = (22.0, -8.0, 8.0, 5.0)        # PARAMS-PENDING te_flange.skirt_scallop [pad width, cut top z, U corner r, pad corner r]
FEATS_6B = ["lid plug pocket", "pocket floor fillet", "pocket mouth break", "skirt scallops"]
KEEP_R = 133.0                          # keep region: r >= 133 (teeth from r 136.9, race groove at r 151) must not change


def ops(bd):
    import Part
    pts = [B.polar(OLD_BOLT["pcd"] / 2, OLD_BOLT["theta0"] + 360.0 / OLD_BOLT["n"] * k) for k in range(OLD_BOLT["n"])]
    fill = Part.Face(Part.Wire(Part.makeCircle(OLD_BOLT["fill_d"] / 2, C.V(*pts[0]))))
    for x, y in pts[1:]:
        fill = fill.fuse(Part.Face(Part.Wire(Part.makeCircle(OLD_BOLT["fill_d"] / 2, C.V(x, y)))))
    bd.pad("bolt hole fill", "BoltHoleFillSketch", "XY", pd.off(n=OLD_BOLT["z"][0]), fill, OLD_BOLT["z"][1] - OLD_BOLT["z"][0],
           "12 x D11.2 plugs over the old PCD 221 bolt holes and counterbores (B2 option A: the flange joint goes radial).")
    r0, r1, z0, z1 = PLUG
    ann = Part.Face(Part.Wire(Part.makeCircle(r1))).cut(Part.Face(Part.Wire(Part.makeCircle(r0))))
    bd.pad("lid plug", "LidPlugSketch", "XY", pd.off(n=z0), ann.Faces[0], z1 - z0 + 0.5,
           "Aft wall of the back cap, moved into the flange: r 10.25 to 109.0, z_F -12 to 0; aft PTFE washer seats on its underside.")
    sr0, sr1, sz = SKIRT
    eb, jf = SKIRT_F
    edges = [Part.LineSegment(C.V(sr0, 0.5), C.V(sr0, sz + eb)).toShape(),
             Part.Arc(C.V(sr0, sz + eb), C.V(sr0 + eb - eb * math.cos(math.radians(45)), sz + eb - eb * math.sin(math.radians(45))), C.V(sr0 + eb, sz)).toShape(),
             Part.LineSegment(C.V(sr0 + eb, sz), C.V(sr1 - eb, sz)).toShape(),
             Part.Arc(C.V(sr1 - eb, sz), C.V(sr1 - eb + eb * math.cos(math.radians(45)), sz + eb - eb * math.sin(math.radians(45))), C.V(sr1, sz + eb)).toShape(),
             Part.LineSegment(C.V(sr1, sz + eb), C.V(sr1, -jf)).toShape(),
             Part.Arc(C.V(sr1, -jf), C.V(sr1 + jf - jf * math.cos(math.radians(45)), -jf + jf * math.sin(math.radians(45))), C.V(sr1 + jf, 0.0)).toShape(),
             Part.LineSegment(C.V(sr1 + jf, 0.0), C.V(sr1 + jf, 0.5)).toShape(),
             Part.LineSegment(C.V(sr1 + jf, 0.5), C.V(sr0, 0.5)).toShape()]
    face = Part.Face(Part.Wire(Part.__sortEdges__(edges)))
    bd.revolve("skirt extension", "SkirtExtensionSketch", face, 0.0,
               "Pilot skirt run down to z_F -24: r 118 to 126.5, r 1 edge breaks at the foot, r 5 junction fillet into the flange underside.")
    th = [FJ["theta0"] + 360.0 / FJ["n"] * k for k in range(FJ["n"])]
    tools = [C.radial_cyl(FJ["clr_d"], sr0 - 1.0, sr1 + 1.0, FJ["z"], t) for t in th]
    tools += [C.radial_cyl(FJ["spot_d"], FJ["bear_r"], sr1 + 4.0, FJ["z"], t) for t in th]
    bd.boolean("flange joint holes", tools, groups=[[k, FJ["n"] + k] for k in range(FJ["n"])])


def cells_face():
    """Pocket outline in the plan: annulus r 32 to 103 less the ring rib and the 12 radial ribs, each cell's corners rounded r 5 (offset in, out)."""
    import Part
    h, rim = POCKET[0], POCKET[1]
    t, q0, q1 = RIBS
    disc = lambda r: Part.Face(Part.Wire(Part.makeCircle(r)))
    reg = disc(rim).cut(disc(h)).cut(disc(q1).cut(disc(q0)))
    for k in range(FJ["n"]):
        reg = reg.cut(_rib(t, rim, FJ["theta0"] + 360.0 / FJ["n"] * k))
    f = POCKET_F[0]
    cells = []
    for c in reg.Faces:
        o = c.makeOffset2D(-f, 0, False, False, False).makeOffset2D(f, 0, False, False, False)
        cells += o.Faces
    if len(cells) != 2 * FJ["n"]:
        raise RuntimeError(f"pocket cells {len(cells)}, want {2 * FJ['n']}")
    return Part.makeCompound(cells), cells


def _rib(t, rim, theta):
    import Part
    p = [C.V(0, -t / 2), C.V(rim + 10, -t / 2), C.V(rim + 10, t / 2), C.V(0, t / 2)]
    face = Part.Face(Part.makePolygon(p + [p[0]]))
    face.rotate(C.V(), C.V(0, 0, 1), theta)
    return face


def scallop_tools():
    """12 U cutters between the joint pads: planar U profile (tangential t, z) normal to the scallop's mid radius, swept radially r 112 to 130."""
    import Part
    pw, ztop, ru, rp = SCALLOP
    rm = (SKIRT[0] + SKIRT[1]) / 2.0
    gap = 360.0 / FJ["n"] / 2.0 - math.degrees(pw / 2.0 / rm)      # pad edge, degrees from the scallop mid azimuth at the skirt mid radius
    a = rm * math.sin(math.radians(gap))
    zf = SKIRT[2]
    pts = [(-a - 10.0, zf - 6.0), (a + 10.0, zf - 6.0), (a + 10.0, zf), (a, zf), (a, ztop), (-a, ztop), (-a, zf), (-a - 10.0, zf)]
    wire = C.fillet_wire_xy(pts, [0, 0, 0, rp, ru, ru, rp, 0])
    prof = Part.Face(wire)                                        # (x = t, y = z) in XY
    prof.rotate(C.V(), C.V(1, 0, 0), 90)                          # -> (t along x, z along z) in the XZ plane, normal -y
    prof.rotate(C.V(), C.V(0, 0, 1), 90)                          # t along +y, normal +x (radial)
    prof.translate(C.V(112.0, 0, 0))
    tool = prof.extrude(C.V(18.0, 0, 0))
    out = []
    for k in range(FJ["n"]):
        s = tool.copy()
        s.rotate(C.V(), C.V(0, 0, 1), FJ["theta0"] + 360.0 / FJ["n"] * (k + 0.5))
        out.append(s)
    return out, a


def ops_style(bd):
    comp, cells = cells_face()
    h, rim, zm, zf = POCKET
    # sketch flipped (normal -z) on the plug underside so the pocket runs up into the plug; the plan is mirror-symmetric (x -> -x)
    import Part
    bd_face = Part.makeCompound([c.mirror(C.V(), C.V(1, 0, 0)) for c in cells])
    bd.pocket("lid plug pocket", "LidPlugPocketSketch", "XY", pd.off(n=zm, flip=True), bd_face, zf - zm,
              "Lid plug pocket: 24 cells r 32 to 103 (12 radial ribs 3.0 on theta 15 + 30n, ring rib r 65 to 68), r 5 cell corners; 21 deep from z_F -12.")
    rr = lambda e: math.hypot(e.BoundBox.Center.x, e.BoundBox.Center.y)
    flat = lambda e, z: abs(e.BoundBox.ZMin - z) < 1e-3 and abs(e.BoundBox.ZMax - z) < 1e-3
    inside = lambda e: all(h - 0.05 <= math.hypot(v.X, v.Y) <= rim + 0.05 for v in e.Vertexes) and h - 0.05 <= rr(e) <= rim + 0.05
    bd.fillet("pocket floor fillet", POCKET_F[1], lambda e: flat(e, zf) and inside(e), sectors=4, phase=FJ["theta0"])   # sector bounds on rib centres: no cell straddles one
    bd.fillet("pocket mouth break", POCKET_F[2], lambda e: flat(e, zm) and inside(e), sectors=4, phase=FJ["theta0"])
    tools, a = scallop_tools()
    bd.boolean("skirt scallops", tools)
    return a


def apply():
    import Part
    keep = Part.makeCylinder(220.0, 80.0, C.V(0, 0, -40.0)).cut(Part.makeCylinder(KEEP_R, 82.0, C.V(0, 0, -41.0)))
    styled = C.has_label(PART, PART, FEATS_6B[0])
    if not styled and not C.has_feats(PART, PART, FEATS_6A):
        apply_6a(keep)
    if styled:
        print(f"{pd.SENTINEL} {PART} 12.6.6a style features present, nothing to do", flush=True)
        return None
    info = {}
    pre, post, feats = C.additive_pass(PART, PART, lambda bd: info.setdefault("a", ops_style(bd)), keep)
    C.write_log(PART)
    return C.merge_record(PART, PART, C.material(PART), feats, {
        "df1": "Designer Wave 2 DF-1: lid plug pocketed, skirt scalloped", "pocket": list(POCKET), "ribs": list(RIBS), "fillets": list(POCKET_F),
        "skirt_scallop": list(SCALLOP), "scallop_half_width_t": round(info["a"], 3),
        "volume_pre_mm3": round(pre.Volume, 3), "volume_post_mm3": round(post.Volume, 3)}, key="pass_12_6_6a_style")


def apply_6a(keep):
    pre, post, feats = C.additive_pass(PART, PART, ops, keep)
    C.write_log(PART)
    return C.merge_record(PART, PART, C.material(PART), feats, {
        "b2": "option A (Quinn 2026-12-11): aft wall in the flange as a lid plug, radial flange-to-cup joint",
        "bolt_hole_fill": OLD_BOLT, "lid_plug": list(PLUG), "skirt": list(SKIRT), "skirt_fillets": list(SKIRT_F), "joint": FJ,
        "screw": "ISO 7380 M6 x 16, tip r 109.5 (0.5 off the plug)", "keep_region_r_min": KEEP_R,
        "volume_pre_mm3": round(pre.Volume, 3), "volume_post_mm3": round(post.Volume, 3)})


def new_doc(ctx):
    import FreeCAD as App
    ctx["pb"].doc = App.newDocument(ctx["pb"].part)
    return ctx["pb"].doc


def main():
    """Preflight the saved production FCStd (features, volume, optimal bbox from its record; stored params slice and reference), then the passes.
    No saved FCStd: the parent builder's full build (prepare_gear, new document, make_gear), then the passes."""
    path = pd.PART_DIR / f"{PART}.FCStd"
    if path.is_file():
        print(f"PREFLIGHT {PART}: {C.preflight_line(common.preflight_check(path, **C.saved_expect(PART)))}", flush=True)
    else:
        P = C.load_parent("pd_te_drill_flange")
        ctx = P.prepare_gear("drill")
        new_doc(ctx)
        P.make_gear(ctx)
    return apply()


if __name__ in ("pd_te_drill_flange_6a", "__main__"):
    pd.run(main)
