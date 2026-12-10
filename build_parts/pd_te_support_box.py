"""te_support_box (3, PETG, printed on a side wall) as PartDesign Bodies, Step 12.6.4 lane B1. Lobe frame (x = r, y = t, z = z_F), Body.Placement = lobe azimuth.
Tree per instance (all sketch features, no Boolean):
  Base pad        r 178.83 to te_box.pad_r_out 262, t +-36, z_F -76 to -63 (te_box.pad_t 13), on the four existing ring holes (LR2 F2 (ii))
  Side walls      t +-30 to +-36, r 178.83 to 257.83, pad top to te_box.z top 84.06
  Bulkhead        r 178.83 to 188.83 wall to wall, pad top to box top (free-body row B1-1)
  Motor mount n23 motor wall r 251.83 to 257.83 (te_box.motor_wall_t), pad top to the split between the motors
  Motor mount n17 motor wall from the split to the box top
  Bushing tubes   OD 28 on each stub axis (z_F apex_z_drill -32.00, apex_z_iris 59.91), r 178.83 to 218.83 (te_box.bushing_tube, LR2 F3)
  Stub ribs       z_stub +-5, wall to wall over the tube length (LR2 F3)
  Tube bores      D16 (te_box.bushing_od) through both tubes: both bushings in one bore
  Pilot bore n23  D38.1 (te_box.n23_pilot) through the motor wall;  N23 bolt pattern 4 x D5.5 on the 47.14 square
  Pilot bore n17  D22 (te_box.n17_pilot);  N17 bolt pattern 4 x D3.4 on the 31.0 square
  Coupling windows  both side walls, r 222.83 to 247.83, z_stub +-15 (set-screw access)
  Bolt holes      4 x D6.6 (te_box.bolt_hole_d) at ring.support_box_holes, through the pad
  Nut pockets     4 x M6 hex (te_box.nut_pockets 10.2 x 5.4) on te_box.nut_floor 4, entry slot along t to the pad side face
Run: freecadcmd build_parts/pd_te_support_box.py from the repo root. Sentinel STEP8_PD_OK, then TE_B1_RECORD_OK."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_b1_common as C  # noqa: E402  (sets STEP8_PD_DIR before step8pd)
import step8pd as pd  # noqa: E402

PART = "te_support_box"
FEATS = ["Base pad", "Side walls", "Bulkhead", "Motor mount n23", "Motor mount n17", "Bushing tubes", "Stub ribs", "Tube bores", "Pilot bore n23",
         "N23 bolt pattern", "Pilot bore n17", "N17 bolt pattern", "Coupling windows", "Bolt holes", "Nut pockets"]


def ids(d):
    return [f"{PART}_{int(a)}" for a in d["lobes"]]


def bolt_pts(sq, zc):
    h = sq / 2.0
    return [(-h, zc - h), (h, zc - h), (h, zc + h), (-h, zc + h)]


def reference(d):
    """OCCT reference solid in the lobe frame (same numbers, primitive construction)."""
    zs, wi, hw = d["z_stub"], d["wall_in"], d["half_w"]
    z0, zt, zp = d["z_bot"], d["z_top"], d["pad_top"]
    add = [C.box(d["r_in"], d["pad_r_out"], -d["pad_half_w"], d["pad_half_w"], z0, zp),
           C.box(d["r_in"], d["r_face"], wi, hw, zp, zt), C.box(d["r_in"], d["r_face"], -hw, -wi, zp, zt),
           C.box(d["r_in"], d["r_in"] + d["bulkhead_t"], -wi, wi, zp, zt),
           C.box(d["mw_r0"], d["mf_r"], -wi, wi, zp, d["mm_split"]), C.box(d["mw_r0"], d["mf_r"], -wi, wi, d["mm_split"], zt)]
    for s in ("drill", "iris"):
        add.append(C.cyl_x(d["tube_od"], d["tube_r"][0], d["tube_r"][1], 0.0, zs[s]))
        add.append(C.box(d["tube_r"][0], d["tube_r"][1], -wi, wi, zs[s] - d["rib_t"] / 2, zs[s] + d["rib_t"] / 2))
    sol = C.fuse_all(add)
    cut = []
    for s in ("drill", "iris"):
        cut.append(C.cyl_x(d["bush_od"], d["r_in"] - 1.0, d["tube_r"][1] + 0.0, 0.0, zs[s]))
        m = d[d["motor_of"][s]]
        hd = d["n23_hole_d"] if s == "drill" else d["n17_hole_d"]
        x0 = d["mw_r0"] - d["hole_overrun"]
        cut.append(C.cyl_x(m["pilot"][0], x0, d["mf_r"], 0.0, zs[s]))
        cut += [C.cyl_x(hd, x0, d["mf_r"], t, z) for t, z in bolt_pts(m["bolt_sq"], zs[s])]
        wr0, wr1 = d["tube_r"][1] + d["window_r_margin"], d["mw_r0"] - d["window_r_margin"]
        cut.append(C.box(wr0, wr1, -hw - 1, hw + 1, zs[s] - d["window_half_h"], zs[s] + d["window_half_h"]))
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

    # YZ sketches: sketch x = t, sketch y = z_F, normal +r; offset n = r of the sketch plane
    sk = pb.sketch(b, "TubeCircles", "YZ", pd.off(0, 0, d["tube_r"][0]))
    pb.circle(sk, 0.0, zs["drill"], d["tube_od"], "tube_drill")
    pb.circle(sk, 0.0, zs["iris"], d["tube_od"], "tube_iris")
    C.lab(pb.pad(b, sk, d["tube_r"][1] - d["tube_r"][0], "BushingTubes"), "Bushing tubes")

    sk = pb.sketch(b, "RibOutlines", "YZ", pd.off(0, 0, d["tube_r"][0]))
    for s in ("drill", "iris"):
        rect(sk, -wi, wi, zs[s] - d["rib_t"] / 2, zs[s] + d["rib_t"] / 2, "rb" + s[0], ("t", "z"))
    C.lab(pb.pad(b, sk, d["tube_r"][1] - d["tube_r"][0], "StubRibs"), "Stub ribs")

    sk = pb.sketch(b, "BoreCentres", "YZ", pd.off(0, 0, d["tube_r"][1]))
    pb.circle(sk, 0.0, zs["drill"], d["bush_od"], "bore_drill")
    pb.circle(sk, 0.0, zs["iris"], d["bush_od"], "bore_iris")
    C.lab(pb.hole(b, sk, d["bush_od"], "TubeBores"), "Tube bores")

    for s, mk, hd in (("drill", "n23", d["n23_hole_d"]), ("iris", "n17", d["n17_hole_d"])):
        m = d[mk]
        dep = d["mw_t"] + d["hole_overrun"]
        sk = pb.sketch(b, f"Pilot{mk.upper()}Centre", "YZ", pd.off(0, 0, d["mf_r"]))
        pb.circle(sk, 0.0, zs[s], m["pilot"][0], "pilot_" + mk)
        C.lab(pb.hole(b, sk, m["pilot"][0], "PilotBore", depth=dep), f"Pilot bore {mk}")
        sk = pb.sketch(b, f"Bolts{mk.upper()}Centres", "YZ", pd.off(0, 0, d["mf_r"]))
        for k, (t, z) in enumerate(bolt_pts(m["bolt_sq"], zs[s])):
            pb.circle(sk, t, z, hd, f"{mk}_bolt{k}")
        C.lab(pb.hole(b, sk, hd, "BoltPattern", depth=dep), f"{mk.upper()} bolt pattern")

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
        "module": "build_parts/pd_te_support_box.py", "make": "print", "material": "PETG", "density_key": "PETG", "rotates": False, "print_round": False,
        "features": FEATS, "ids": ids(d), "mounts_on": ["drill_ring"],
        "print_orientation": "on a side wall (te_box.print_orientation): build Z = tangential t; layers are r-z planes",
        "instance_extra": {iid: {"lobe_deg": lobe} for iid, lobe in zip(ids(d), d["lobes"])},
        "note": "lobe frame x = r, y = t; Body.Placement = lobe azimuth; tubes on the stub axes z_F apex_z_drill / apex_z_iris"})


pd.run(main)
