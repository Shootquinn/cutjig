"""Step 12.6.4 lane B1 helpers for build_parts/pd_te_{support_box,stub_shaft,bushing,jaw_coupling,motor_envelope}.py. Runs under freecadcmd.
Imported by each script; sets STEP8_PD_DIR to parts_cache/topend before step8pd is imported, so PartBuild writes there.

Frame. Every part is drawn in the lobe frame at azimuth 0 (x = r radial, y = t tangential, z = z_F) and placed by Body.Placement = rotation about z_F by the
lobe azimuth (te_join.lobes 90 / 210 / 330 = te_pinion.azimuths_*). Body Shape and the record bbox are in z_F.

  dims(p)        every number the five parts read: params keys (te_box, te_pinion, te_fast, te_join, te_bevel apex) and the 12.6.4 lane constants (LANE, each
                 proposed as a key in research/quinn/cr_scratch/step12.6.4_key_proposals_b1.md)
  dup_labels()   context: FreeCAD DuplicateLabels on while building (identical feature labels in the three to twelve Bodies of one part; TE-B6 compares
                 the label set of every instance with the record), user preference restored after
  write_record   reopens the saved FCStd, writes parts_cache/topend/<part>.json from the stored shapes"""
import contextlib
import json
import math
import os
import pathlib
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
os.environ.setdefault("STEP8_PD_DIR", str(pathlib.Path(HERE).parent / "parts_cache" / "topend"))
import step8pd as pd  # noqa: E402
import common  # noqa: E402

DENSITY = {"PETG": 1.27, "CF-PC": 1.2, "steel": 7.85, "bronze": 8.8, "aluminium": 2.70}      # g/cm3, ASSUMED catalogue values (key proposal te_mass.*)

# 12.6.4 lane constants, mm unless stated. Tag in the comment; each is a key proposal (step12.6.4_key_proposals_b1.md).
LANE = {
    "side_wall_t": 6.0,          # DECLARED 12.6.4: box side walls t +-30 to +-36 (= te_box.motor_wall_t)
    "tube_wall": 6.0,            # DECLARED 12.6.4: bushing tube OD 16 + 2 x 6 = 28 ("tube wall set at 12.6.4", te_box.bushing_tube source)
    "rib_t": 10.0,               # DECLARED 12.6.4: horizontal rib on the stub axis, z_stub +-5, wall to wall, r over the tube (LR2 F3)
    "bulkhead_t": 10.0,          # DECLARED 12.6.4: inner bulkhead r 178.83 to 188.83, wall to wall, pad top to box top (free-body row B1-1)
    "window_r_margin": 4.0,      # DECLARED 12.6.4: coupling access window r from tube end + 4 to motor wall - 4
    "window_half_h": 15.0,       # DECLARED 12.6.4: coupling access window z_stub +-15 (coupling D25 + 2.5 each side)
    "n23_hole_d": 5.5,           # DECLARED 12.6.4: M5 clearance ISO 273 medium (te_fast.n23_screw M5 + nut)
    "n17_hole_d": 3.4,           # DECLARED 12.6.4: M3 clearance ISO 273 medium (te_fast.n17_screw M3 into the motor flange)
    "slot_overrun": 1.0,         # DECLARED 12.6.4: nut entry slot runs 1 past the pad side face
    "hole_overrun": 1.0,         # DECLARED 12.6.4: motor wall holes run 1 past the inner face into the box interior (no coplanar exit)
    "coupling_split": 15.0,      # ASSUMED: coupling stub-side bore depth (half of te_box.coupling_l 30); motor-side bore the other 15
    "n23_shaft_l": 21.0,         # ASSUMED: 23HS30-3004S front shaft length from the mounting face (maker drawing not on file)
    "n17_shaft_l": 24.0,         # ASSUMED: 17HS19-2004S1 front shaft length from the mounting face (maker drawing not on file)
    "n23_nut_pocket": [8.2, 4.9],  # DECLARED 12.6.4 (Designer fix 3): M5 hex pocket, ISO 4032 s 8.0 / m 4.7 + 0.2 (as te_psru.carrier_nut_pocket)
    "n23_boss": [7.0, 7.0],      # DECLARED 12.6.4: nut boss half height (z) and depth (r) on the motor wall inner face; boss runs to the side wall
    "boss_snap": 2.0,            # DECLARED 12.6.4: a boss edge within 2 of the pad top runs down to it (no sliver gap)
    "n23_flange_t": 5.0,         # ASSUMED: NEMA 23 flange thickness behind the mounting face (te_fast.n23_screw source: "flange 5 (not on file)")
    "n23_head_relief": [10.0, 10.0],  # ASSUMED: envelope relief behind the flange at each corner hole, D x depth (M5 ISO 4762 head dk 8.5, k 5)
    "n23_mass_kg": 1.15,         # ASSUMED: 23HS30-3004S catalogue mass
    "n17_mass_kg": 0.39,         # ASSUMED: 17HS19-2004S1 catalogue mass
}


def params():
    return common.load_params()


def g(p, k):
    return common.get(p, k)          # step8pd patches common.get: every key read lands in the Body ParamsSlice


def V(x=0.0, y=0.0, z=0.0):
    return pd.V(x, y, z)


def dims(p):
    """All box-side numbers in the lobe frame (x = r, y = t, z = z_F)."""
    d = dict(LANE)
    # merged keys (params merge 7) replace the lane constants of the same meaning; values equal to LANE at the merge
    d["side_wall_t"] = g(p, "te_box.side_wall_t")
    d["tube_wall"] = g(p, "te_box.tube_wall")
    d["rib_t"] = g(p, "te_box.rib_t")
    bh = g(p, "te_box.bulkhead")
    d["bulkhead_t"] = bh[1] - bh[0]
    d["window_r_margin"], d["window_half_h"] = g(p, "te_box.window")
    d["n23_hole_d"] = g(p, "te_box.n23_hole_d")
    d["n17_hole_d"] = g(p, "te_box.n17_hole_d")
    d["coupling_split"] = g(p, "te_box.coupling_split")
    d["n23_shaft_l"] = g(p, "te_box.n23_shaft")[1]
    d["n17_shaft_l"] = g(p, "te_box.n17_shaft")[1]
    d["n23_mass_kg"] = g(p, "te_box.n23_mass")
    d["n17_mass_kg"] = g(p, "te_box.n17_mass")
    d["n23_nut_pocket"] = list(g(p, "te_box.n23_nut_pocket"))
    d["n23_boss"] = list(g(p, "te_box.n23_boss"))
    d["boss_snap"] = g(p, "te_box.boss_snap")
    d["n23_flange_t"] = g(p, "te_box.n23_flange_t")
    d["n23_head_relief"] = list(g(p, "te_box.n23_head_relief"))
    d["n17_tap_relief_depth"] = g(p, "te_box.n17_tap_relief_depth")
    d["n23_nut_seat_r"] = g(p, "te_box.n23_nut_seat")[0]
    # 12.6.5 production keys (step12.6.5_key_proposals_b1.md; params merge 8)
    d["lead_in"] = list(g(p, "te_box.lead_in"))                 # [chamfer 0.5, included angle 90]
    d["bushing_fit"] = g(p, "te_box.bushing_fit")              # 0.0: tube bore = bushing OD (net shape)
    d["print_bed_face"] = g(p, "te_box.print_bed_face")        # "t = -36 side wall"; roofs toward +t
    assert d["bushing_fit"] == 0.0, "te_box.bushing_fit other than 0 needs the bore diameter term in pd_te_support_box"
    d["lobes"] = [float(a) for a in g(p, "te_join.lobes")]
    d["r_in"], d["r_face"] = g(p, "te_box.r")
    d["z_bot"], d["z_top"] = g(p, "te_box.z")
    d["half_w"] = g(p, "te_box.half_w")
    d["pad_r_out"] = g(p, "te_box.pad_r_out")
    d["pad_half_w"] = g(p, "te_box.pad_half_w")
    d["pad_t"] = g(p, "te_box.pad_t")
    d["pad_top"] = d["z_bot"] + d["pad_t"]
    d["bolt_hole_d"] = g(p, "te_box.bolt_hole_d")
    d["holes"] = [list(h) for h in g(p, "ring.support_box_holes")]
    d["nut_af"], d["nut_h"] = g(p, "te_box.nut_pockets")
    d["nut_floor"] = g(p, "te_box.nut_floor")
    d["tube_r"] = list(g(p, "te_box.bushing_tube"))
    d["bush_id"] = g(p, "te_box.bushing_id")
    d["bush_od"] = g(p, "te_box.bushing_od")
    d["bush_l"] = g(p, "te_box.bushing_l")
    d["bush_fl_d"], d["bush_fl_t"] = g(p, "te_box.bushing_flange")
    d["bush_r"] = list(g(p, "te_box.bushing_r"))
    d["cpl_d"] = g(p, "te_box.coupling_d")
    d["cpl_l"] = g(p, "te_box.coupling_l")
    d["cpl_r"] = list(g(p, "te_box.coupling_r"))
    d["cpl_bores"] = {"drill": list(g(p, "te_box.coupling_bores_drill")), "iris": list(g(p, "te_box.coupling_bores_iris"))}
    d["mf_r"] = g(p, "te_box.motor_face_r")
    d["mw_t"] = g(p, "te_box.motor_wall_t")
    d["n23"] = {"body": g(p, "te_box.n23_body"), "sq": g(p, "te_box.n23_sq"), "bolt_sq": g(p, "te_box.n23_bolt_square"),
                "pilot": list(g(p, "te_box.n23_pilot")), "rear": g(p, "te_box.n23_rear_keepout"), "lead": list(g(p, "te_box.n23_lead_box"))}
    d["n17"] = {"body": g(p, "te_box.n17_body"), "sq": g(p, "te_box.n17_sq"), "bolt_sq": g(p, "te_box.n17_bolt_square"),
                "pilot": list(g(p, "te_box.n17_pilot")), "rear": g(p, "te_box.n17_rear_keepout"), "lead": None}
    d["shaft_d"] = g(p, "te_pinion.shaft_d")
    d["shaft_r"] = list(g(p, "te_pinion.shaft_r"))
    d["xpin_d"] = g(p, "te_pinion.cross_pin_d")
    d["xpin_r"] = g(p, "te_pinion.cross_pin_r")
    d["flat_depth"] = g(p, "te_pinion.shaft_flat_depth")
    d["flat_r"] = list(g(p, "te_pinion.shaft_flat_r"))
    # stub axes: pinion axis through the bevel pitch apex (HO H1, H2); drill set drives the NEMA 23, iris set the NEMA 17 (te_box.coupling_bores_*)
    d["z_stub"] = {"drill": g(p, "te_bevel.apex_z_drill"), "iris": g(p, "te_bevel.apex_z_iris")}
    d["motor_of"] = {"drill": "n23", "iris": "n17"}
    d["motor_shaft_d"] = {"n23": d["cpl_bores"]["drill"][1], "n17": d["cpl_bores"]["iris"][1]}
    d["motor_shaft_l"] = {"n23": d["n23_shaft_l"], "n17": d["n17_shaft_l"]}
    # 12.7 lane 10 (Quinn ruling 2026-12-13): per-set stub, bushing and coupling numbers. Drill set = the D12 keys above; iris set = D8 hardened rod,
    # 8 x 10 x 12 flanged bushings, 5-to-8 flexible couplers D19 x 25; iris torque by the ground flat only (no cross hole).
    d["shaft_d_s"] = {"drill": d["shaft_d"], "iris": g(p, "te_pinion.shaft_d_iris")}
    d["flat_depth_s"] = {"drill": d["flat_depth"], "iris": g(p, "te_pinion.shaft_flat_depth_iris")}
    d["xpin_s"] = {"drill": True, "iris": False}
    d["iris_torque"] = g(p, "te_pinion.torque_iris")
    fl_i = g(p, "te_box.bushing_flange_iris")
    d["bush_s"] = {"drill": {"id": d["bush_id"], "od": d["bush_od"], "l": d["bush_l"], "fl_d": d["bush_fl_d"], "fl_t": d["bush_fl_t"], "r": d["bush_r"]},
                   "iris": {"id": g(p, "te_box.bushing_id_iris"), "od": g(p, "te_box.bushing_od_iris"), "l": g(p, "te_box.bushing_l_iris"),
                            "fl_d": fl_i[0], "fl_t": fl_i[1], "r": list(g(p, "te_box.bushing_r_iris"))}}
    d["cpl_s"] = {"drill": {"d": d["cpl_d"], "l": d["cpl_l"], "r": d["cpl_r"], "split": d["coupling_split"]},
                  "iris": {"d": g(p, "te_box.coupling_d_iris"), "l": g(p, "te_box.coupling_l_iris"), "r": list(g(p, "te_box.coupling_r_iris")),
                           "split": g(p, "te_box.coupling_split_iris")}}
    d["mw_r0"] = d["mf_r"] - d["mw_t"]
    d["m5_nut"] = list(g(p, "te_fast.m5_nut"))
    d["n23_screw"] = list(g(p, "te_fast.n23_screw"))
    d["n17_screw"] = list(g(p, "te_fast.n17_screw"))
    d["m6_head"] = list(g(p, "te_fast.m6_head"))                                       # motor wall inner face 251.83
    d["wall_in"] = d["half_w"] - d["side_wall_t"]                            # side wall inner face |t| 30
    d["tube_od"] = d["bush_od"] + 2 * d["tube_wall"]
    d["tube_od_s"] = {s: d["bush_s"][s]["od"] + 2 * d["tube_wall"] for s in ("drill", "iris")}     # drill 28, iris 22
    zs = d["z_stub"]
    d["mm_split"] = g(p, "te_box.mount_split_z")
    ms = 0.5 * ((zs["drill"] + d["n23"]["sq"] / 2) + (zs["iris"] - d["n17"]["sq"] / 2))
    assert abs(d["mm_split"] - ms) < 0.01, (d["mm_split"], ms)
    assert abs(d["n23_nut_seat_r"] - d["mf_r"] + d["mw_t"]) < 1e-6, d["n23_nut_seat_r"]     # nut seat = motor wall inner face
    return d


def spin_axis(a, z):
    """Own radial spin axis [[point], [dir]] in z_F at lobe azimuth a, height z (instance field spin_axis, amendment 12.6.4 P4a; record rotates true, no rotates_axis)."""
    import math
    return [[0.0, 0.0, z], [round(math.cos(math.radians(a)), 12), round(math.sin(math.radians(a)), 12), 0.0]]


def lobe_rot(deg):
    import FreeCAD as App
    return App.Placement(V(), App.Rotation(V(0, 0, 1), deg))


def rotated(shape, deg):
    s = shape.copy()
    s.Placement = lobe_rot(deg).multiply(s.Placement)
    return pd._baked(s)


def lab(f, label):
    f.Label = label
    return f


@contextlib.contextmanager
def dup_labels():
    import FreeCAD as App
    pg = App.ParamGet("User parameter:BaseApp/Preferences/Document")
    old = pg.GetBool("DuplicateLabels", False)
    pg.SetBool("DuplicateLabels", True)
    try:
        yield
    finally:
        pg.SetBool("DuplicateLabels", old)


def preflight_check(pb, refs, feats):
    """LLM-PLM 5.2.1 per Body (common.preflight_check) when the FCStd exists; STEP8_PD_REBUILD=1 authorizes an overwrite. Keeps refs for the save() check.
    Called from main() before the script's own new_doc() (F-14 / TE-B11 read that order in the script's AST)."""
    pb.refs = dict(refs)
    if not pb.path.is_file():
        print(f"PREFLIGHT {pb.part}: no FCStd at {pb.path}, build from params", flush=True)
        return
    for iid, r in refs.items():
        try:
            rep = common.preflight_check(pb.path, expected_features=feats if isinstance(feats, list) else feats[iid], body=iid, expected_shape=r,
                                         params_lookup=pd.params_now)
            print(f"PREFLIGHT {pb.part}/{iid}: match (volume {rep['volume']:.3f})", flush=True)
        except common.PreflightDivergence as e:
            if pd.REBUILD:
                print(f"PREFLIGHT {pb.part}/{iid}: DIVERGED {e.report['divergences']}; STEP8_PD_REBUILD=1 authorizes the overwrite", flush=True)
                continue
            raise


# ------------------------------------------------------------------ OCCT primitives for the reference solids (lobe frame)
def box(x0, x1, y0, y1, z0, z1):
    import Part
    return Part.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))


def cyl_x(d, x0, x1, y=0.0, z=0.0):
    import Part
    return Part.makeCylinder(d / 2.0, x1 - x0, V(x0, y, z), V(1, 0, 0))


def cyl_y(d, y0, y1, x, z):
    import Part
    return Part.makeCylinder(d / 2.0, y1 - y0, V(x, y0, z), V(0, 1, 0))


def cyl_z(d, z0, z1, x, y):
    import Part
    return Part.makeCylinder(d / 2.0, z1 - z0, V(x, y, z0), V(0, 0, 1))


def prism_z(pts, z0, z1):
    import Part
    w = Part.makePolygon([V(x, y, z0) for x, y in pts] + [V(pts[0][0], pts[0][1], z0)])
    return Part.Face(w).extrude(V(0, 0, z1 - z0))


def fuse_all(shapes):
    s = shapes[0]
    for t in shapes[1:]:
        s = s.fuse(t)
    s = s.removeSplitter()
    return s.Solids[0] if len(s.Solids) == 1 else s


def nut_slot_pts(d, r0, t0):
    """Nut pocket outline in the pad plan (x = r, y = t): hex across flats nut_af with corners on the t line, opened by an entry slot of width nut_af
    toward the nearer pad side face (t = +-pad_half_w), run slot_overrun past it. Flats parallel to t, so the nut slides in along t."""
    a = d["nut_af"] / 2.0
    c = a / math.cos(math.radians(30))                # corner distance
    s = 1.0 if t0 > 0 else -1.0
    edge = s * (d["pad_half_w"] + d["slot_overrun"])
    return [(r0 - a, t0 - s * c / 2), (r0, t0 - s * c), (r0 + a, t0 - s * c / 2), (r0 + a, edge), (r0 - a, edge)]


# ------------------------------------------------------------------ record
def write_record(part, meta):
    """meta: module, make, material, rotates, features, ids, print_round (printed only), mass_kg_each (optional {iid: kg}; else volume x density),
    plus optional keys copied as they are. Instance rows from the saved FCStd: id, valid, solids, volume_mm3, bbox (z_F), mass_kg."""
    import FreeCAD as App
    import Part
    path = pd.PART_DIR / f"{part}.FCStd"
    doc = App.openDocument(str(path))
    try:
        objs = {o.Label: o for o in doc.Objects if o.TypeId == "PartDesign::Body" or (o.TypeId == "Part::Feature" and not o.getParentGeoFeatureGroup())}
        insts = []
        for iid in meta["ids"]:
            sh = Part.getShape(objs[iid]).copy()
            b = sh.BoundBox
            m = (meta.get("mass_kg_each") or {}).get(iid)
            if m is None:
                m = sh.Volume * DENSITY[meta["density_key"]] * 1e-6
            row = {"id": iid, "valid": bool(sh.isValid()), "solids": len(sh.Solids), "volume_mm3": round(sh.Volume, 3),
                   "bbox": [round(v, 3) for v in (b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax)], "mass_kg": round(m, 4)}
            row.update((meta.get("instance_extra") or {}).get(iid, {}))
            insts.append(row)
    finally:
        App.closeDocument(doc.Name)
    rec = {"module": meta["module"], "part": part, "make": meta["make"], "material": meta["material"], "moves": True, "rotates": meta["rotates"],
           "frame": "z_F", "features": meta["features"], "mass_kg": round(sum(i["mass_kg"] for i in insts), 4),
           "mass_basis": meta.get("mass_basis", f"volume x {DENSITY.get(meta.get('density_key'))} g/cm3 (ASSUMED)"),
           "volume_mm3": round(sum(i["volume_mm3"] for i in insts), 3), "step": f"output/topend/{part}.step", "instances": insts}
    if meta["make"] == "print":
        rec["print_round"] = meta["print_round"]
    for k in ("mounts_on", "print_orientation", "note", "seats", "purchase", "record", "make_detail"):
        if k in meta:
            rec[k] = meta[k]
    out = path.with_suffix(".json")
    out.write_text(json.dumps(rec, indent=1), encoding="utf-8")
    print(f"TE_B1_RECORD_OK {part} {len(insts)} instances mass {rec['mass_kg']} kg -> {out}", flush=True)
    return rec
