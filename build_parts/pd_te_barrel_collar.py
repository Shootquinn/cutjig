"""te_barrel_collar: printed PLA V-groove collar on the outer barrel at the stabilizer ring (Detail 12.7 lane 5), two halves te_barrel_collar_a (+y, screw
heads) and te_barrel_collar_b (-y, nuts), split on the z_F XZ plane with a 1.0 gap, clamped on the barrel by 4 x ISO 4762 M5 x 35 + ISO 4032 M5 nuts
(tangential, axis along y, at x +-85, z_F -810 / -794; heads seat at y +14, nuts at y -14).
Half section (te_barrel.collar): bore r 76.2 on the tube OD, rim r 97.95 from z_F -829.0 to -806.0 with the 90 deg V groove (bottom r 95.95, flat 0.6, 2.0
deep) centred on the V-wheel mid-plane z_F -818.885, 45 deg step to the clamp hub r 92 up to z_F -786.0; r 5 junction fillet rim to hub, r 1 edge breaks.
Three Creality-pattern POM V-wheels on the stabilizer ring (build_parts/pd_vwheel.py) ride the groove: radial and axial location of the barrel to the ring.
Print each half standing, bottom face (z_F -829) on the bed. One Body per half, z_F, identity placement.
Run: freecadcmd build_parts/pd_te_barrel_collar.py from the repo root (STEP8_PD_REBUILD=1 to replace). Sentinels TE6A_STAGE, STEP8_PD_OK, TE_B2_RECORD_OK."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_6a_common as C  # noqa: E402

B, pd, common = C.B, C.pd, C.common
PART = "te_barrel_collar"
IDS = ("te_barrel_collar_a", "te_barrel_collar_b")


def profile(c):
    zb, zt = c["z"]
    gz, gd, gf = c["groove_z"], c["groove_depth"], c["groove_flat"] / 2
    ro, rg, rh = c["rim_r"], c["rim_r"] - c["groove_depth"], c["hub_r"]
    rt = c["rim_top_z"]
    pts = [(c["bore_r"], zb), (ro, zb), (ro, gz - gf - gd), (rg, gz - gf), (rg, gz + gf), (ro, gz + gf + gd), (ro, rt), (rh, rt + (ro - rh)), (rh, zt), (c["bore_r"], zt)]
    rad = [1.0, 1.0, 0, 0, 0, 0, 1.0, 5.0, 1.0, 1.0]
    return pts, rad


def hexagon_y(af, x, z, y0, y1):
    """Hex prism along +y from y0 to y1, corners up and down (z), across flats af along x."""
    import Part
    rc = af / math.sqrt(3.0)
    pts = [C.V(x + rc * math.cos(math.radians(90 + 60 * k)), 0, z + rc * math.sin(math.radians(90 + 60 * k))) for k in range(6)]
    w = Part.makePolygon(pts + [pts[0]])
    f = Part.Face(w)
    f.translate(C.V(0, y0, 0))
    return f.extrude(C.V(0, y1 - y0, 0))


def cyl_y(d, x, z, y0, y1):
    import Part
    return Part.makeCylinder(d / 2.0, y1 - y0, C.V(x, y0, z), C.V(0, 1, 0))


def main():
    import FreeCAD as App
    import Part
    p = B.params()
    c = B.g(p, "te_barrel.collar")
    pts, rad = profile(c)
    half_gap = c["split_gap"] / 2
    sy, cb, cl, af = c["screw_seat_y"], c["cbore_d"], c["clr_d"], c["nut_af"]
    xs = (c["screw_r"], -c["screw_r"])
    feats0 = {i: ["collar body"] for i in IDS}
    pb = pd.PartBuild(PART, feats0)
    if pb.path.is_file() and not pd.REBUILD:
        raise RuntimeError(f"{pb.path} exists; STEP8_PD_REBUILD=1 to replace")
    pb.doc = App.newDocument(PART)
    builds = {}
    for iid, sg in zip(IDS, (1, -1)):
        b = pb.body(iid)
        bd = C.Build(pb, b)
        bd.revolve("collar body", "CollarProfile", Part.Face(C.fillet_wire_xy(pts, rad)), 90.0 * sg,
                   "Collar half section (r, z_F): bore r 76.2, rim r 97.95 with the V groove (bottom r 95.95) on z_F -818.885, hub r 92, r 5 junction, r 1 breaks.")
        y0, y1 = (-200.0, half_gap) if sg > 0 else (-half_gap, 200.0)
        bd.boolean("split", [Part.makeBox(400.0, y1 - y0, 60.0, C.V(-200.0, y0, c["z"][0] - 5.0))])
        tools, grp = [], []
        for x in xs:
            for z in c["screw_z"]:
                if sg > 0:
                    t = [cyl_y(cl, x, z, 0.0, sy + 0.5), cyl_y(cb, x, z, sy, 120.0)]
                else:
                    t = [cyl_y(cl, x, z, -sy - 0.5, 0.0), hexagon_y(af, x, z, -120.0, -sy)]
                grp.append([len(tools), len(tools) + 1])
                tools += t
        bd.boolean("clamp screw holes" if sg > 0 else "clamp nut pockets", tools, groups=grp)
        builds[iid] = bd
    for iid, bd in builds.items():
        pb.features[iid] = list(bd.feats)
        pb.refs[iid] = bd.ref
    pb.save()
    C.write_log(PART)
    B.write_record(PART, {
        "ids": list(IDS), "module": "build_parts/pd_te_barrel_collar.py", "make": "print", "material": C.material(PART), "rotates": True, "print_round": True,
        "features": builds[IDS[0]].feats + [f for f in builds[IDS[1]].feats if f not in builds[IDS[0]].feats],
        "mounts_on": "te_barrel_out OD at z_F -829.0 to -786.0 (stabilizer ring top z_F -830.0 at start)",
        "purchase": "4 x ISO 4762 M5 x 35 8.8, 4 x ISO 4032 M5 nut",
        "record": {"profile_rz": [list(q) for q in pts], "profile_fillets": rad, "collar": c,
                   "screws": {"axis": "y (tangential)", "x": list(xs), "z": c["screw_z"], "head_seat_y": sy, "nut_seat_y": -sy, "screw": "ISO 4762 M5 x 35", "nut": "ISO 4032 M5"},
                   "print_orientation": "each half standing, bottom face z_F -829.0 on the bed; groove flanks 45 deg print unsupported",
                   "clamp": "halves span 179.4 deg each (1.0 split gap); screws pull the halves onto the tube, the gap stays open"}})


pd.run(main)
