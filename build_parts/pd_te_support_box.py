"""te_support_box (3, CF-PC, printed on a side wall) as PartDesign Bodies, Step 12.6.4 lane B1. Lobe frame (x = r, y = t, z = z_F), Body.Placement = lobe azimuth.
Tree per instance (all sketch features, no Boolean):
  Base pad        r 178.83 to te_box.pad_r_out 262, t +-36, z_F -76 to -63 (te_box.pad_t 13), on the four existing ring holes (LR2 F2 (ii))
  Side walls      t +-30 to +-36, r 178.83 to 257.83, pad top to te_box.z top 84.06
  Bulkhead        r 178.83 to 188.83 wall to wall, pad top to box top (free-body row B1-1)
  Motor mount n23 motor wall r 251.83 to 257.83 (te_box.motor_wall_t), pad top to the split between the motors
  Motor mount n17 motor wall from the split to the box top
  N23 nut bosses  4 bosses on the motor wall inner face at the NEMA 23 bolt pattern (t +-16.57 to +-30, z_hole +-7, r 244.83 to 251.83), fused to the
                  side wall; the lower pair runs down to the pad top (Designer completeness fix 3)
  Bushing tubes   r 178.83 to 218.83 (te_box.bushing_tube, LR2 F3): drill OD 28 on z_F apex_z_drill -32.00, iris OD 22 on apex_z_iris 59.91
                  (bushing OD + 2 x te_box.tube_wall; iris 12.7 lane 10, Quinn ruling 2026-12-13)
  Stub ribs       z_stub +-5, wall to wall over the tube length (LR2 F3)
  Tube bores      drill D16 (te_box.bushing_od) through the drill tube: both bushings in one bore
  Iris tube bore  D10 (te_box.bushing_od_iris, Quinn's 8 x 10 x 12 bushings) through the iris tube, same lead-in and line-to-line fit (12.7 lane 10)
  Pilot bore n23  D38.1 (te_box.n23_pilot) through the motor wall;  N23 bolt pattern 4 x D5.5 on the 47.14 square
  N23 nut pockets 4 x M5 hex 8.2 x 4.9, floor on the motor wall inner face r 251.83 (nut pulled +r onto it), corners on z, entry slot up (+z) through
                  the boss top: the nut drops in from above and is held against turning; the screw goes in from the motor side, no tool in the box
  Tube bores      (12.6.5) lead-in countersink te_box.lead_in 0.5 x 90 deg at the outer end; bushing seat line to line (te_box.bushing_fit 0.0, net shape)
  Bore lead-ins   (12.6.5) the same lead-in at the inner end (Hole from a flipped sketch, depth 1, countersink); Iris bore lead-in the same on D10
  Bore roofs      (12.6.5) print roof on both tube bores: 45 deg flanks from the bore tangent points to a flat bridge at the bore top, toward +t (the box
                  prints with the t = -36 side wall on the bed, te_box.print_bed_face); bridge 0.828 R
  Pilot bore n17  D22 (te_box.n17_pilot);  N17 bolt pattern 4 x D3.4 on the 31.0 square
  Pilot bores     (12.6.5) lead-in countersink 0.5 x 90 deg at the motor face; Pilot roofs: the same 45 deg roof form on both pilots
  Coupling windows  both side walls, r 222.83 to 247.83, z_stub +-15 (set-screw access)
  Bolt holes      4 x D6.6 (te_box.bolt_hole_d) at ring.support_box_holes, through the pad
  Nut pockets     4 x M6 hex (te_box.nut_pockets 10.2 x 5.4) on te_box.nut_floor 4, entry slot along t to the pad side face
Run: freecadcmd build_parts/pd_te_support_box.py from the repo root. Sentinel STEP8_PD_OK, then TE_B1_RECORD_OK."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_b1_common as C  # noqa: E402  (sets STEP8_PD_DIR before step8pd)
import step8pd as pd  # noqa: E402

PART = "te_support_box"
FEATS = ["Base pad", "Side walls", "Bulkhead", "Motor mount n23", "Motor mount n17", "N23 nut bosses", "Bushing tubes", "Stub ribs", "Tube bores",
         "Iris tube bore", "Bore lead-ins", "Iris bore lead-in", "Bore roofs", "Pilot bore n23", "N23 bolt pattern", "N23 nut pockets", "Pilot bore n17", "N17 bolt pattern", "Pilot roofs",
         "Coupling windows", "Bolt holes", "Nut pockets"]


def ids(d):
    return [f"{PART}_{int(a)}" for a in d["lobes"]]


def bolt_pts(sq, zc):
    h = sq / 2.0
    return [(-h, zc - h), (h, zc - h), (h, zc + h), (-h, zc + h)]


def roof_pts(R, zc):
    """Print roof on a horizontal bore of radius R about the r axis at (t 0, z zc), sketch (t, z): 45 deg flanks from the tangent points (0.7071 R, +-0.7071 R)
    to a flat bridge at t = R (the bore top in print, +t), closed through the bore. Adds void only outside the circle on the +t side."""
    c, b = R * math.sqrt(0.5), R * (math.sqrt(2.0) - 1.0)
    return [(0.0, zc - c), (c, zc - c), (R, zc - b), (R, zc + b), (c, zc + c), (0.0, zc + c)]


def csk_hole(pb, body, sk, dia, label, lead, depth=None):
    """PartDesign::Hole with a lead-in countersink (12.6.5): cut diameter dia + 2 x lead[0] at the sketch plane, included angle lead[1].
    Same settings as step8pd.PartBuild.hole, with the countersink set before the first recompute and check (a lead-in Hole inside an existing bore
    removes material only through its countersink)."""
    f = body.newObject("PartDesign::Hole", label)
    f.Profile = sk
    f.Threaded = False
    f.Reversed = False
    f.Diameter = dia
    f.DrillPoint = "Flat"
    if depth is None:
        f.DepthType = "ThroughAll"
    else:
        f.DepthType, f.Depth = "Dimension", depth
    f.HoleCutType = "Countersink"
    f.HoleCutDiameter = dia + 2.0 * lead[0]
    f.HoleCutCountersinkAngle = lead[1]
    f.Refine = True
    return pb._done(f)


def roof_prism(R, zc, r0, r1):
    import Part
    pts = roof_pts(R, zc)
    w = Part.makePolygon([C.V(r0, t, z) for t, z in pts] + [C.V(r0, pts[0][0], pts[0][1])])
    return Part.Face(w).extrude(C.V(r1 - r0, 0, 0))


def lead_cone(R, lead, r_face, zc, inward):
    """Countersink cone at a bore end face r_face: radius R + lead at the face to R at depth lead (90 deg included), into the material (inward = +r)."""
    import Part
    import math as _m
    h = lead[0] / _m.tan(_m.radians(lead[1] / 2.0))
    return Part.makeCone(R + lead[0], R, h, C.V(r_face, 0, zc), C.V(1 if inward else -1, 0, 0))


def n23_nuts(d):
    """NEMA 23 M5 nut provision in the lobe frame: per hole (t, z) the boss rectangle (t0, t1, z0, z1), the pocket outline in (t, z) and the r values."""
    z = d["z_stub"]["drill"]
    a = d["n23_nut_pocket"][0] / 2.0
    c = a / math.cos(math.radians(30))
    hz, dep = d["n23_boss"]
    out = []
    for t, zc in bolt_pts(d["n23"]["bolt_sq"], z):
        sgn = 1.0 if t > 0 else -1.0
        tb = sorted((t - sgn * hz, sgn * d["wall_in"]))
        zb0 = zc - hz if zc - hz - d["pad_top"] > d["boss_snap"] else d["pad_top"]
        top = zc + hz
        poly = [(t - a, zc - c / 2), (t, zc - c), (t + a, zc - c / 2), (t + a, top + 1.0), (t - a, top + 1.0)]
        out.append({"t": t, "z": zc, "boss": (tb[0], tb[1], zb0, top), "poly": poly})
    r_floor = d["n23_nut_seat_r"]
    return out, {"boss_r": (d["mw_r0"] - dep, d["mw_r0"]), "pocket_r": (r_floor - d["n23_nut_pocket"][1], r_floor),
                 "hole_depth": d["mf_r"] - (d["mw_r0"] - dep) + d["hole_overrun"]}


def reference(d):
    """OCCT reference solid in the lobe frame (same numbers, primitive construction)."""
    zs, wi, hw = d["z_stub"], d["wall_in"], d["half_w"]
    z0, zt, zp = d["z_bot"], d["z_top"], d["pad_top"]
    add = [C.box(d["r_in"], d["pad_r_out"], -d["pad_half_w"], d["pad_half_w"], z0, zp),
           C.box(d["r_in"], d["r_face"], wi, hw, zp, zt), C.box(d["r_in"], d["r_face"], -hw, -wi, zp, zt),
           C.box(d["r_in"], d["r_in"] + d["bulkhead_t"], -wi, wi, zp, zt),
           C.box(d["mw_r0"], d["mf_r"], -wi, wi, zp, d["mm_split"]), C.box(d["mw_r0"], d["mf_r"], -wi, wi, d["mm_split"], zt)]
    nuts, nr = n23_nuts(d)
    add += [C.box(nr["boss_r"][0], nr["boss_r"][1], n["boss"][0], n["boss"][1], n["boss"][2], n["boss"][3]) for n in nuts]
    for s in ("drill", "iris"):
        add.append(C.cyl_x(d["tube_od_s"][s], d["tube_r"][0], d["tube_r"][1], 0.0, zs[s]))
        add.append(C.box(d["tube_r"][0], d["tube_r"][1], -wi, wi, zs[s] - d["rib_t"] / 2, zs[s] + d["rib_t"] / 2))
    sol = C.fuse_all(add)
    cut = []
    for s in ("drill", "iris"):
        cut.append(C.cyl_x(d["bush_s"][s]["od"], d["r_in"] - 1.0, d["tube_r"][1] + 0.0, 0.0, zs[s]))
        m = d[d["motor_of"][s]]
        hd = d["n23_hole_d"] if s == "drill" else d["n17_hole_d"]
        x0 = d["mw_r0"] - d["hole_overrun"]
        cut.append(C.cyl_x(m["pilot"][0], x0, d["mf_r"], 0.0, zs[s]))
        xb = d["mf_r"] - nr["hole_depth"] if s == "drill" else x0
        cut += [C.cyl_x(hd, xb, d["mf_r"], t, z) for t, z in bolt_pts(m["bolt_sq"], zs[s])]
        wr0, wr1 = d["tube_r"][1] + d["window_r_margin"], d["mw_r0"] - d["window_r_margin"]
        cut.append(C.box(wr0, wr1, -hw - 1, hw + 1, zs[s] - d["window_half_h"], zs[s] + d["window_half_h"]))
    for s in ("drill", "iris"):
        R = d["bush_s"][s]["od"] / 2
        cut += [lead_cone(R, d["lead_in"], d["tube_r"][1], zs[s], False), lead_cone(R, d["lead_in"], d["tube_r"][0], zs[s], True),
                roof_prism(R, zs[s], d["tube_r"][0] - 1.0, d["tube_r"][1] + 1.0)]
        Rp = d[d["motor_of"][s]]["pilot"][0] / 2
        cut += [lead_cone(Rp, d["lead_in"], d["mf_r"], zs[s], False),
                roof_prism(Rp, zs[s], d["mw_r0"] - d["hole_overrun"], d["mf_r"] + 1.0)]
    import Part
    for n in nuts:
        w = Part.makePolygon([C.V(nr["pocket_r"][0], t, z) for t, z in n["poly"]] + [C.V(nr["pocket_r"][0], n["poly"][0][0], n["poly"][0][1])])
        cut.append(Part.Face(w).extrude(C.V(nr["pocket_r"][1] - nr["pocket_r"][0], 0, 0)))
    for r, t in d["holes"]:
        cut.append(C.cyl_z(d["bolt_hole_d"], z0 - 1.0, zp, r, t))
        zn = z0 + d["nut_floor"]
        cut.append(C.prism_z(C.nut_slot_pts(d, r, t), zn, zn + d["nut_h"]))
    for c in cut:
        sol = sol.cut(c)
    sol = sol.removeSplitter()
    return sol.Solids[0] if len(sol.Solids) == 1 else sol


def build_body(pb, d, iid, lobe):
    zs, wi, hw = d["z_stub"], d["wall_in"], d["half_w"]
    z0, zt, zp = d["z_bot"], d["z_top"], d["pad_top"]
    b = pb.body(iid, pd.azimuth(lobe))

    def rect(sk, x0, x1, y0, y1, pre, axes=("r", "t")):
        pb.poly(sk, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], pre, axes)

    sk = pb.sketch(b, "PadOutline", "XY", pd.off(0, 0, z0))
    rect(sk, d["r_in"], d["pad_r_out"], -d["pad_half_w"], d["pad_half_w"], "p")
    C.lab(pb.pad(b, sk, d["pad_t"], "BasePad"), "Base pad")

    sk = pb.sketch(b, "WallOutline", "XY", pd.off(0, 0, zp))
    rect(sk, d["r_in"], d["r_face"], wi, hw, "wl")
    rect(sk, d["r_in"], d["r_face"], -hw, -wi, "wr")
    C.lab(pb.pad(b, sk, zt - zp, "SideWalls"), "Side walls")

    sk = pb.sketch(b, "BulkheadOutline", "XY", pd.off(0, 0, zp))
    rect(sk, d["r_in"], d["r_in"] + d["bulkhead_t"], -wi, wi, "bh")
    C.lab(pb.pad(b, sk, zt - zp, "Bulkhead"), "Bulkhead")

    sk = pb.sketch(b, "MountN23Outline", "XY", pd.off(0, 0, zp))
    rect(sk, d["mw_r0"], d["mf_r"], -wi, wi, "m")
    C.lab(pb.pad(b, sk, d["mm_split"] - zp, "MotorMountN"), "Motor mount n23")

    sk = pb.sketch(b, "MountN17Outline", "XY", pd.off(0, 0, d["mm_split"]))
    rect(sk, d["mw_r0"], d["mf_r"], -wi, wi, "m")
    C.lab(pb.pad(b, sk, zt - d["mm_split"], "MotorMountN"), "Motor mount n17")

    nuts, nr = n23_nuts(d)
    sk = pb.sketch(b, "N23BossOutlines", "YZ", pd.off(0, 0, nr["boss_r"][0]))
    for k, n in enumerate(nuts):
        t0, t1, za, zb = n["boss"]
        rect(sk, t0, t1, za, zb, f"nb{k}_", ("t", "z"))
    C.lab(pb.pad(b, sk, nr["boss_r"][1] - nr["boss_r"][0], "N23NutBosses"), "N23 nut bosses")

    # YZ sketches: sketch x = t, sketch y = z_F, normal +r; offset n = r of the sketch plane
    sk = pb.sketch(b, "TubeCircles", "YZ", pd.off(0, 0, d["tube_r"][0]))
    pb.circle(sk, 0.0, zs["drill"], d["tube_od_s"]["drill"], "tube_drill")
    pb.circle(sk, 0.0, zs["iris"], d["tube_od_s"]["iris"], "tube_iris")
    C.lab(pb.pad(b, sk, d["tube_r"][1] - d["tube_r"][0], "BushingTubes"), "Bushing tubes")

    sk = pb.sketch(b, "RibOutlines", "YZ", pd.off(0, 0, d["tube_r"][0]))
    for s in ("drill", "iris"):
        rect(sk, -wi, wi, zs[s] - d["rib_t"] / 2, zs[s] + d["rib_t"] / 2, "rb" + s[0], ("t", "z"))
    C.lab(pb.pad(b, sk, d["tube_r"][1] - d["tube_r"][0], "StubRibs"), "Stub ribs")

    bod = {s: d["bush_s"][s]["od"] for s in ("drill", "iris")}                                 # drill 16, iris 10 (12.7 lane 10)
    for s, nm, lb in (("drill", "TubeBores", "Tube bores"), ("iris", "IrisTubeBore", "Iris tube bore")):
        sk = pb.sketch(b, nm + "Centre", "YZ", pd.off(0, 0, d["tube_r"][1]))
        pb.circle(sk, 0.0, zs[s], bod[s], "bore_" + s)
        C.lab(csk_hole(pb, b, sk, bod[s], nm, d["lead_in"]), lb)

    for s, nm, lb in (("drill", "BoreLeadIns", "Bore lead-ins"), ("iris", "IrisBoreLeadIn", "Iris bore lead-in")):
        sk = pb.sketch(b, nm + "Centre", "YZ", pd.off(0, 0, d["tube_r"][0], flip=True))      # flipped: normal -r, the hole cuts toward +r
        pb.circle(sk, 0.0, zs[s], bod[s], "lead_" + s)                                       # flip reverses sketch x; t = 0 is unchanged
        C.lab(csk_hole(pb, b, sk, bod[s], nm, d["lead_in"], depth=2 * d["lead_in"][0]), lb)

    sk = pb.sketch(b, "BoreRoofOutlines", "YZ", pd.off(0, 0, d["tube_r"][1] + 1.0))
    for s in ("drill", "iris"):
        pb.poly(sk, roof_pts(bod[s] / 2, zs[s]), "rf" + s[0], ("t", "z"))
    C.lab(pb.pocket(b, sk, d["tube_r"][1] - d["tube_r"][0] + 2.0, "BoreRoofs"), "Bore roofs")

    for s, mk, hd in (("drill", "n23", d["n23_hole_d"]), ("iris", "n17", d["n17_hole_d"])):
        m = d[mk]
        dep = nr["hole_depth"] if mk == "n23" else d["mw_t"] + d["hole_overrun"]
        pdep = d["mw_t"] + d["hole_overrun"]
        sk = pb.sketch(b, f"Pilot{mk.upper()}Centre", "YZ", pd.off(0, 0, d["mf_r"]))
        pb.circle(sk, 0.0, zs[s], m["pilot"][0], "pilot_" + mk)
        C.lab(csk_hole(pb, b, sk, m["pilot"][0], "PilotBore", d["lead_in"], depth=pdep), f"Pilot bore {mk}")
        sk = pb.sketch(b, f"Bolts{mk.upper()}Centres", "YZ", pd.off(0, 0, d["mf_r"]))
        for k, (t, z) in enumerate(bolt_pts(m["bolt_sq"], zs[s])):
            pb.circle(sk, t, z, hd, f"{mk}_bolt{k}")
        C.lab(pb.hole(b, sk, hd, "BoltPattern", depth=dep), f"{mk.upper()} bolt pattern")
        if mk == "n23":
            sk = pb.sketch(b, "N23NutPocketOutlines", "YZ", pd.off(0, 0, nr["pocket_r"][1]))
            for k, n in enumerate(nuts):
                pb.poly(sk, n["poly"], f"np{k}_", ("t", "z"))
            C.lab(pb.pocket(b, sk, nr["pocket_r"][1] - nr["pocket_r"][0], "N23NutPockets"), "N23 nut pockets")

    sk = pb.sketch(b, "PilotRoofOutlines", "YZ", pd.off(0, 0, d["mf_r"] + 1.0))
    for s, mk in (("drill", "n23"), ("iris", "n17")):
        pb.poly(sk, roof_pts(d[mk]["pilot"][0] / 2, zs[s]), "pr" + mk[1:], ("t", "z"))
    C.lab(pb.pocket(b, sk, d["mw_t"] + d["hole_overrun"] + 1.0, "PilotRoofs"), "Pilot roofs")

    # XZ sketch: sketch x = r, sketch y = z_F, normal -t; offset n puts the plane at t = -n; pocket cuts toward +t
    sk = pb.sketch(b, "WindowOutlines", "XZ", pd.off(0, 0, hw + 1.0))
    wr0, wr1 = d["tube_r"][1] + d["window_r_margin"], d["mw_r0"] - d["window_r_margin"]
    for s in ("drill", "iris"):
        rect(sk, wr0, wr1, zs[s] - d["window_half_h"], zs[s] + d["window_half_h"], "w" + s[0], ("r", "z"))
    C.lab(pb.pocket(b, sk, 2 * hw + 2.0, "CouplingWindows"), "Coupling windows")

    sk = pb.sketch(b, "BoltCentres", "XY", pd.off(0, 0, zp))
    for k, (r, t) in enumerate(d["holes"]):
        pb.circle(sk, r, t, d["bolt_hole_d"], f"box_bolt{k}")
    C.lab(pb.hole(b, sk, d["bolt_hole_d"], "BoltHoles"), "Bolt holes")

    zn = z0 + d["nut_floor"]
    sk = pb.sketch(b, "NutPocketOutlines", "XY", pd.off(0, 0, zn + d["nut_h"]))
    for k, (r, t) in enumerate(d["holes"]):
        pb.poly(sk, C.nut_slot_pts(d, r, t), f"n{k}_", ("r", "t"))
    C.lab(pb.pocket(b, sk, d["nut_h"], "NutPockets"), "Nut pockets")
    return b


def new_doc(pb):
    import FreeCAD as App
    pb.doc = App.newDocument(pb.part)
    return pb.doc


def main():
    p = C.params()
    d = C.dims(p)
    pb = pd.PartBuild(PART, {i: FEATS for i in ids(d)})
    ref = reference(d)
    refs = {iid: C.rotated(ref, lobe) for iid, lobe in zip(ids(d), d["lobes"])}
    C.preflight_check(pb, refs, FEATS)
    with C.dup_labels():
        new_doc(pb)
        for iid, lobe in zip(ids(d), d["lobes"]):
            build_body(pb, d, iid, lobe)
        pb.save()
    C.write_record(PART, {
        "module": "build_parts/pd_te_support_box.py", "make": "print", "material": "CF-PC", "density_key": "CF-PC", "rotates": False, "print_round": False,
        "features": FEATS, "ids": ids(d), "mounts_on": ["drill_ring"],
        "print_orientation": "on the t = -36 side wall (te_box.print_orientation, te_box.print_bed_face): build Z = +t; layers are r-z planes; bore and pilot roofs toward +t",
        "instance_extra": {iid: {"lobe_deg": lobe} for iid, lobe in zip(ids(d), d["lobes"])},
        "note": "lobe frame x = r, y = t; Body.Placement = lobe azimuth; tubes on the stub axes z_F apex_z_drill (OD 28, bore D16) / apex_z_iris (OD 22, bore D10, 12.7 lane 10)"})


pd.run(main)
