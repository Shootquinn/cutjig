"""te_barrel_out, te_barrel_in, te_barrel_sleeve: the two drill tubes and the PTFE sleeve between them (Detail 12.7 lane 5), top-end parts in z_F.
  te_barrel_out    6061-T6 tube 6.000 in OD x 0.125 wall (drill.tube_od / tube_id), z_F -928.5 (te_barrel.tip_z, plain end over Quinn's BCTJ2 iris, te_bctj2) to -138.0
                   (top end on the back-cap lip te_backcap.tube_end_z); 12 x D6.4 radial at z_F -207.93, theta 0 + 30n for the C1 screws (te_backcap.c1).
                   Turns with the back cap and the ring gears.
  te_barrel_in     6061-T6 tube 5.500 in OD x 0.125 wall, z_F -851.91 to -119.5 (down end on the BCTJ2 spigot shoulder); bore r 66.675 over the te_spider_out spigot (r 66.575, z_F -133 to -114.3);
                   6 x D6.4 radial at z_F -124.0, theta 30 + 60n for the C2 screws (te_psru.spigot_screw, ports te_backcap.c2_port). Turns with the spider.
  te_barrel_sleeve PTFE sheet 3.0, etched side bonded to the outer barrel ID, r 70.025 to 73.025, z_F -820.0 to -216.0 (modelled closed; butt seam 1.0).
One Body per part, identity placement, keys te_barrel.*. Run: freecadcmd build_parts/pd_te_barrels.py from the repo root (STEP8_PD_REBUILD=1 to replace saved
parts). Sentinels TE6A_STAGE, STEP8_PD_OK (x3), TE_B2_RECORD_OK (x3)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_6a_common as C  # noqa: E402

B, pd, common = C.B, C.pd, C.common
MODULE = "build_parts/pd_te_barrels.py"


def ring_face(r0, r1, z0, z1):
    import Part
    return Part.Face(Part.makePolygon([C.V(r0, z0, 0), C.V(r1, z0, 0), C.V(r1, z1, 0), C.V(r0, z1, 0), C.V(r0, z0, 0)]))


def build_one(part, r0, r1, z, seam, holes, note):
    """holes: None or dict(n, theta0, z, d) radial through the wall. Returns the Build."""
    import FreeCAD as App
    pb = pd.PartBuild(part, {part: []})
    if pb.path.is_file():
        try:
            rep = common.preflight_check(pb.path, **C.saved_expect(part))
        except common.PreflightDivergence:
            if not pd.REBUILD:
                raise
        else:
            if not pd.REBUILD:
                print(f"PREFLIGHT {part}: {C.preflight_line(rep)}; nothing to build (STEP8_PD_REBUILD=1 to replace)", flush=True)
                return None
    C.LOG.clear()
    pb.doc = App.newDocument(part)
    b = pb.body(part)
    bd = C.Build(pb, b)
    bd.revolve("tube", "TubeSection", ring_face(r0, r1, z[0], z[1]), seam, note)
    if holes:
        th = [holes["theta0"] + 360.0 / holes["n"] * k for k in range(holes["n"])]
        bd.boolean("radial holes", [C.radial_cyl(holes["d"], r0 - 1.0, r1 + 1.0, holes["z"], t) for t in th])
    C.finish(pb, part, bd)
    C.write_log(part)
    return bd


def main():
    p = B.params()
    g = lambda k: B.g(p, k)
    stock = g("te_barrel.tube_stock")
    out, oh = g("te_barrel.out"), g("te_barrel.out_holes")
    inn, ih = g("te_barrel.in"), g("te_barrel.in_holes")
    sl = g("te_barrel.sleeve")
    tip = g("te_barrel.tip_z")

    part = "te_barrel_out"
    bd = build_one(part, out["id"] / 2, out["od"] / 2, out["z"], 15.0, oh,
                   "Outer barrel half section (r, z_F): 6.000 in OD x 0.125 wall, z_F -928.5 to -138.0.")
    if bd:
        B.write_record(part, {
            "ids": [part], "module": MODULE, "make": "cut", "material": "aluminium", "rotates": True, "features": bd.feats,
            "stock": "6061-T6 round tube 6.000 OD x 0.125 wall; saw 790.5, face both ends square, 12 x D6.4 radial (C1 row)",
            "make_detail": f"saw to {out['length']}, 12 x D6.4 radial holes {oh['from_top']} below the top end at 30 deg pitch (first at theta 0), deburr",
            "record": {"od": out["od"], "id": out["id"], "z": out["z"], "length": out["length"], "tip_z": tip, "holes": oh, "tube_stock": stock,
                       "joint_top": "top end on the te_backcap lip (z_F -138.0) inside the skirt bore D152.6; 12 x ISO 7380 M6 x 16 from the skirt lobes through the D6.4 holes, threads in the printed skirt",
                       "down_end": "plain tube end on the cutter tip plane, flush with the tip-side face of Quinn's BCTJ2 iris assembly (te_bctj2) inside the bore"}})

    part = "te_barrel_in"
    bd = build_one(part, inn["id"] / 2, inn["od"] / 2, inn["z"], 0.0, ih,
                   "Inner barrel half section (r, z_F): 5.500 in OD x 0.125 wall, z_F -851.91 to -119.5 (down end on the BCTJ2 spigot shoulder).")
    if bd:
        B.write_record(part, {
            "ids": [part], "module": MODULE, "make": "cut", "material": "aluminium", "rotates": True, "features": bd.feats,
            "stock": f"6061-T6 round tube 5.500 OD x 0.125 wall; saw {inn['length']}, face both ends square, 6 x D6.4 radial (C2 row)",
            "make_detail": f"saw to {inn['length']}, 6 x D6.4 radial holes {ih['from_top']} below the top end at 60 deg pitch (first at theta 30), deburr",
            "record": {"od": inn["od"], "id": inn["id"], "z": inn["z"], "length": inn["length"], "holes": ih, "tube_stock": stock,
                       "joint_top": "bore over the te_spider_out spigot (0.1 radial) from z_F -133.0 to -119.5; 6 x ISO 7380 M6 x 12 from the barrel OD into the spigot C0 threads",
                       "down_end": "plain tube end on the shoulder of Quinn's BCTJ2 spigot (te_bctj2, frozen; te_barrel.bctj2)"}})

    part = "te_barrel_sleeve"
    bd = build_one(part, sl["r"][0], sl["r"][1], sl["z"], 0.0, None,
                   "PTFE sleeve half section (r, z_F): 3.0 sheet bonded to the outer barrel ID, z_F -820.0 to -216.0.")
    if bd:
        B.write_record(part, {
            "ids": [part], "module": MODULE, "make": "cut", "material": "PTFE", "rotates": True, "features": bd.feats,
            "stock": "PTFE sheet 3.0 thick, etched (bondable) one side; cut 604.0 x 456.3, roll and bond inside the outer barrel with the seam butted (gap 1.0)",
            "make_detail": "cut the blank, abrade the barrel bore, slow epoxy on the etched face, roll in, hold with an inflated bag or a foam mandrel until cured",
            "record": {"t": sl["t"], "r": sl["r"], "z": sl["z"], "length": sl["length"], "wrap": sl["wrap"], "seam_gap": sl["seam_gap"],
                       "clearance_to_inner_barrel": round(sl["r"][0] - inn["od"] / 2, 3)}})


pd.run(main)
