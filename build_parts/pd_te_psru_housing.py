"""te_psru_housing: CF-PC PSRU housing, one print (12.6.6a B1; replaces te_ring_spacer_lower, te_ring_out, te_ring_spacer_mid, te_ring_in).
Revolve blank z_F -116.5 to -40.2, OD 220: lower band r 103 to 110 (-116.5 to -88.3), output ring band (-88.3 to -72.3), mid band r 103 to 110 with an inner
thickening r 97 (z_F -71.0 to -58.2) for the anti-rotation threads, input ring band (-56.2 to -40.2). The ring bands are cut by the full-outline
cutters of the existing ring builders, unchanged (gear rule): the teethTool shapes stored in parts_cache/topend/te_ring_out.FCStd and te_ring_in.FCStd
(build_parts/pd_te_planet_out.py ring_build / ring_make). The two rings are co-registered in the one print, so the ring-pin dowels and holes go away.
Anti-rotation to the cup: 6 radial C0 printed M6 threads at z_F -64.9, theta 0 + 60n, THROUGH from the r 97 thickening bore to the OD (human ruling
12.6.6a: no blind bottom); ISO 7380 M6 x 16 from the cup counterbores (bearing r 114.2), tip r 98.2, 0.7 outside the bore.
Edge breaks (Designer Wave 2 HS-1): 1.0 x 45 on the OD at the bed face, r 1 on the OD at the top, 0.5 x 45 on the bottom bore edge (r 103).
Install: output stage enters the open bottom end (the housing goes down over it), input stage enters the open top end.
One Body, z_F, identity placement. Prints bottom face (z_F -116.5) on the bed.
Run: freecadcmd build_parts/pd_te_psru_housing.py from the repo root (STEP8_PD_REBUILD=1 to replace). Sentinels TE6A_STAGE, TE6A_GEAR_RULE_OK, STEP8_PD_OK, TE_B2_RECORD_OK."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_6a_common as C  # noqa: E402

B, pd, common = C.B, C.pd, C.common
PART = "te_psru_housing"

# ---- keys (PARAMS-PENDING)
H_Z = (-116.5, -40.2)               # PARAMS-PENDING te_psru.housing_z
OD_R = 110.0                        # te_psru.ring_od / 2 (params)
BAND_R = 103.0                      # PARAMS-PENDING te_psru.housing_band_r (= te_backcap.spacer_r[0])
RING_OUT_Z = (-88.3, -72.3)         # te_psru.ring_out_z (params)
RING_IN_Z = (-56.2, -40.2)          # te_psru.ring_in_z (params)
BLANK_IN_R = 90.0                   # PARAMS-PENDING te_psru.housing_blank_r (inside the ring cutters, removed by them)
THICK = (97.0, -71.0, -58.2)        # PARAMS-PENDING te_psru.housing_thick [r, z0, z1]
HS = dict(n=6, theta0=0.0, z=-64.9, r=(97.0, 110.0))   # PARAMS-PENDING te_psru.housing_screw r: through hole, thread from the r 97 bore (tool from r 96) to the OD (was r 99.0, blind)
HS_SCREW = ("ISO 7380 M6 x 16", 16.0, 114.2)            # PARAMS-PENDING te_psru.housing_screw screw [name, length, bearing r]: tip r 98.2 (>= 97.5 rule)
EDGE = (1.0, 1.0, 0.5)                                  # PARAMS-PENDING te_psru.housing_edges [OD bed-face chamfer, OD top r, bottom bore chamfer] (HS-1)
SEAM = 0.0                          # te_psru.seam_theta (params)


def ring_teeth():
    """Record teeth entries for the two ring bands. TE-B7 shells for probe_topend.count_teeth (r, axis, band) by the rule of
    pd_te_planet_out.teeth_entry (mid radius between tip and root, band 1.5 inside each face); tooth_band_z is the full band."""
    import te_b2_common as B
    import te_geo_psru as GP
    ps = GP.psru(B.params())
    out = []
    for nm, st, band in (("ring_out", "out", RING_OUT_Z), ("ring_in", "in", RING_IN_Z)):
        m = next(x for x in ps["members"].values() if x["role"] == "ring" and x["stage"] == st)
        assert [round(v, 6) for v in m["band_z"]] == [round(v, 6) for v in band], (nm, m["band_z"], band)
        out.append({"name": nm, "z": m["z"], "r": round((m["tip_r"] + m["root_r"]) / 2, 4), "axis": [[0.0, 0.0, 0.0], [0.0, 0.0, 1.0]],
                    "band": [band[0] + 1.5, band[1] - 1.5], "tooth_band_z": list(band), "source": f"parts_cache/topend/te_{nm}.FCStd teethTool"})
    return out


def cutter(part):
    import FreeCAD as App
    d = App.openDocument(str(pd.PART_DIR / f"{part}.FCStd"))
    try:
        return d.getObject("teethTool").Shape.copy(), d.getObject("teeth").Shape.copy()
    finally:
        App.closeDocument(d.Name)


def main():
    import FreeCAD as App
    import Part
    z0, z1 = H_Z
    ch, rt, cb = EDGE
    pts = [(OD_R - ch, z0), (OD_R, z0 + ch), (OD_R, z1), (BLANK_IN_R, z1), (BLANK_IN_R, RING_IN_Z[0]), (BAND_R, RING_IN_Z[0]), (BAND_R, THICK[2]), (THICK[0], THICK[2]),
           (THICK[0], THICK[1]), (BAND_R, THICK[1]), (BAND_R, RING_OUT_Z[1]), (BLANK_IN_R, RING_OUT_Z[1]), (BLANK_IN_R, RING_OUT_Z[0]),
           (BAND_R, RING_OUT_Z[0]), (BAND_R, z0 + cb), (BAND_R + cb, z0)]
    rad = [0] * len(pts)
    rad[2] = rt
    pb = pd.PartBuild(PART, {PART: ["housing blank"]})
    if pb.path.is_file():      # LLM-PLM 5.2.1 / F-14: preflight the saved FCStd before any document is made
        try:
            rep = common.preflight_check(pb.path, **C.saved_expect(PART))
        except common.PreflightDivergence:
            if not pd.REBUILD:
                raise
        else:
            if not pd.REBUILD:
                print(f"PREFLIGHT {PART}: {C.preflight_line(rep)}; nothing to build (STEP8_PD_REBUILD=1 to replace)", flush=True)
                return
    cut_out, teeth_out = cutter("te_ring_out")
    cut_in, teeth_in = cutter("te_ring_in")
    pb.doc = App.newDocument(PART)
    b = pb.body(PART)
    bd = C.Build(pb, b)
    face = Part.Face(C.fillet_wire_xy(pts, rad))
    bd.revolve("housing blank", "HousingProfile", face, SEAM, "Housing half section (r, z_F): bands r 103 to 110, ring blanks, mid-band thickening r 97; 1 x 45 bed OD chamfer, r 1 top OD, 0.5 x 45 bottom bore.")
    bd.boolean("output ring teeth", [cut_out])
    bd.boolean("input ring teeth", [cut_in])
    th = [HS["theta0"] + 360.0 / HS["n"] * k for k in range(HS["n"])]
    bd.boolean("anti-rotation threads", C.radial_threads(HS["r"][0], HS["r"][1] + 1.0, HS["z"], th), groups=[[2 * k, 2 * k + 1] for k in range(HS["n"])])

    # gear rule (R-6A-1): (1) cutter identity: the Boolean tool shapes in this Body are the ring builders' teethTool shapes (volume, centre of mass,
    # bbox to 1e-6); (2) per tooth band (inside r 103, over the ring z span) housing volume and centre of mass match the ring 'teeth' feature to 0.01 %
    def com(x):                       # compounds (Boolean tool, common results) carry no CenterOfMass: volume-weighted over the solids
        sol = x.Solids
        v = sum(q.Volume for q in sol)
        return sum((q.CenterOfMass * q.Volume for q in sol), C.V()) * (1.0 / v)

    def props(x):
        bbx = x.BoundBox
        return [x.Volume, *com(x), bbx.XMin, bbx.YMin, bbx.ZMin, bbx.XMax, bbx.YMax, bbx.ZMax]
    feats_by = {o.Label.rstrip("0123456789"): o for o in b.Group if o.isDerivedFrom("PartDesign::Feature")}
    gr = {}
    ok = True
    for nm, lab_, cut_ref in (("out", "output ring teeth", cut_out), ("in", "input ring teeth", cut_in)):
        tool = feats_by[lab_].Group[0].Shape
        d = max(abs(u - v) for u, v in zip(props(tool), props(cut_ref)))
        gr[nm] = {"cutter_max_diff": d}
        ok &= d <= 1e-6
        C.stage(f"gear_rule_cutter_{nm}", d <= 1e-6, max_diff=d)
    sh = b.Shape
    for nm, band, ref in (("out", RING_OUT_Z, teeth_out), ("in", RING_IN_Z, teeth_in)):
        reg = Part.makeCylinder(BAND_R, band[1] - band[0], C.V(0, 0, band[0]))
        a = sh.common(reg)
        r = ref.common(reg)
        dv = abs(a.Volume - r.Volume) / r.Volume
        dc = (com(a) - com(r)).Length
        good = dv <= 1e-4 and dc <= 1e-4 * BAND_R
        gr[nm].update(band_vol=round(a.Volume, 3), ring_vol=round(r.Volume, 3), dv_rel=dv, dcom_mm=dc)
        ok &= good
        C.stage(f"gear_rule_band_{nm}", good, vol=round(a.Volume, 3), ring=round(r.Volume, 3), dv_rel=dv, dcom=dc)
    print(f"{'TE6A_GEAR_RULE_OK' if ok else 'TE6A_GEAR_RULE_FAIL'} {gr}", flush=True)
    if not ok:
        raise RuntimeError(f"gear rule: housing teeth differ from the ring builders {gr}")

    C.finish(pb, PART, bd)
    C.write_log(PART)
    B.write_record(PART, {
        "ids": [PART], "module": "build_parts/pd_te_psru_housing.py", "make": "print", "material": C.material(PART), "rotates": True, "print_round": True,
        "features": bd.feats,
        "teeth": ring_teeth(),
        "record": {"pass": "production 12.6.6a", "replaces": ["te_ring_spacer_lower", "te_ring_out", "te_ring_spacer_mid", "te_ring_in"],
                   "profile_rz": [list(p) for p in pts], "seam_deg": SEAM, "gear_rule": gr,
                   "threads_c0": {"rmin": C.THR["rmin"], "rmaj": C.THR["rmaj"], "pitch": C.THR["pitch"], "rows": {"anti_rotation": [HS["n"], HS["z"], th[0], [THICK[0], OD_R]]},
                                  "through": "r 97 bore to r 110 OD (human ruling 12.6.6a)"},
                   "screw": {"name": HS_SCREW[0], "bear_r": HS_SCREW[2], "tip_r": HS_SCREW[2] - HS_SCREW[1], "bore_r": THICK[0],
                             "tip_outside_bore": round(HS_SCREW[2] - HS_SCREW[1] - THICK[0], 3)},
                   "edges": {"od_bed_chamfer": EDGE[0], "od_top_r": EDGE[1], "bore_bottom_chamfer": EDGE[2],
                             "note": "top bore edge is the input-ring tooth tips (gear geometry, not broken)"},
                   "install": {"output_stage": "enters the open bottom end: housing lowered over the output carrier sub-assembly, planet reach r 101.16 vs band r 103",
                               "input_stage": "enters the open top end: planets screw into ring_in, retainers r 91 pass the tips r 97.5"},
                   "print_orientation": "bottom face (z_F -116.5) on the bed"}})


pd.run(main)
