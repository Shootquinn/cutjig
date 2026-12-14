"""te_sun_shaft: PETG one-piece sun shaft (Step 12.6.4 lane C3; LR2 F6, R15), z_F -104.80 to -19.20, revolve seam theta 0 (Topologist PSRU 3).
  revolve (te_geo_psru sun_shaft profile): male seat cone 45 deg semi r 10.0 at -104.80 to r 13.5 at -101.30, hub D32 with R1.0 blend to the
     output teeth, D32 neck -72.30 to -72.00, D52 waist to the input teeth, R1.5 blend, input hub D65, top face -27.20 (+Z stop), journal D25 to -19.20,
     clearance bore D19.5 from -27.20 up
  teeth: output sun 20T (hand L) z_F -88.30 to -72.30 and input sun 60T (hand L) -56.20 to -40.20, both integral, one PartDesign::Boolean fuse
  hex socket 16 A/F, first corner at te_rod.corner_theta0, z_F -51.33 to -27.20
  tie screw hole D5.5 from the nose -104.80 to -57.80 (M5 x 50 from below the te_spider_out throat; te_sun.tie_*)
  tie nut pocket at theta 180 for a DIN 985 M5 (te_sun.tie_nut s 8, h 5.0): 8.2 wide, floor at the nut bottom te_sun.tie_nut_z - h / 2, height h + 0.2,
     from the waist OD through the axis to x +4.7 (te_geo_psru tie r_from)
  12.6.5 journal fit: journal D25 (te_sun.journal_top_d, on the bushing bore) turned to D25 - te_sun.journal_clear from the hub top face -27.20 to the
     journal top -19.20, with a te_sun.journal_lead_in x 45 lead-in at the top: running fit in the bronze bushing (te_spider_in idles at 0.375 of the sun).
     The hex socket stays line-to-line on the rod (TE-M7, DN 32 (e)). Additive on the existing FCStd (c3lib additive), Refine off on the gear Body.
  12.6.5 B6 (R-B6-1): the journal top drops te_sun.journal_top_gap below the te_spider_in counterbore roof (te_sun.clear_z_top -19.20) to -19.70:
     the sun's axial stop stays on the upper PTFE washer at the hub (-27.20) and the journal touches nothing turning above it. Same Groove, its profile
     also takes the top te_sun.journal_top_gap of the journal down to the D19.5 clearance bore; made again on the B3 FCStd by replacing "journal fit".
  12.7 (NEXT 2b, SpinCo 1 x 1-1/4 x 1 in bushing through the spider): "journal fit" is an additive Revolution (Refine off): journal printed
     D(te_sun.bushing_upper_id - te_sun.journal_clear) = D25.25 from inside the hub below -27.20 up to te_sun.journal_roof_z - te_sun.journal_top_gap
     = -14.70 (0.5 under the aft PTFE washer), bore D19.5 carried up, journal_lead_in x 45 at the top outer edge. Full rebuild only (STEP8_PD_REBUILD=1).
Builder library: build_parts/pd_te_planet_out.py ("c3lib"). Run: freecadcmd build_parts/pd_te_sun_shaft.py from the repo root.
Sentinels STEP8_PD_OK, TE_C3_RECORD_OK."""
import importlib.util
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
_spec = importlib.util.spec_from_file_location("c3lib", os.path.join(HERE, "pd_te_planet_out.py"))
L = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(L)
pd, common, B = L.pd, L.common, L.B
PART = "te_sun_shaft"
FEATS_OLD = ["shaft and journal", "teeth", "hex socket", "tie screw hole", "tie nut pocket"]
FEATS = list(FEATS_OLD)      # 12.7 lane 10: the journal fit is in the base revolution profile (the additive Revolution on the toothed body ran > 56 min)


def dims(p):
    g = L.g
    ps = L.geo(p)
    sh = ps["sun_shaft"]
    pr = {e["name"]: (tuple(e["a"]), tuple(e["b"])) for e in sh["profile"]}
    so, si = ps["members"]["out sun 20"], ps["members"]["in sun 60"]
    nose0, nose1 = pr["nose face"]
    cone = pr["seat cone (male)"]
    hubf = pr["hub bottom face"]
    ch1 = pr["hub chamfer 0.5 x 45"]
    hub = pr["output hub cylinder"]
    bl1 = pr["hub-to-tooth blend R1.0"]
    neck = pr["neck D32"]
    step = pr["waist step face (0.30 over the planet tops)"]
    waist = pr["waist cylinder"]
    bl2 = pr["input tooth top face to hub, blend R1.5"]
    ihub = pr["input hub cylinder"]
    ch2 = pr["hub top chamfer 1.0 x 45"]
    top = pr["hub top face (+Z stop)"]
    jr = pr["top journal"]
    jt = pr["journal top face"]
    r1 = bl1[1][0] - bl1[0][0]                             # 1.0
    r2 = bl2[1][1] - bl2[0][1]                             # 1.5
    c1 = (bl1[0][0] + r1, bl1[0][1])                       # blend centres (DERIVED from the profile end points)
    a2 = (bl2[1][0] + r2, bl2[0][1])                       # blend R1.5 start on the tooth top face
    c2 = (a2[0], bl2[1][1])
    if abs(bl1[1][1] - so["band_z"][0]) > 1e-9 or abs(bl2[0][1] - si["band_z"][1]) > 1e-9 or abs(neck[0][1] - so["band_z"][1]) > 1e-9:
        raise RuntimeError("profile and tooth bands do not meet")
    segs = [("line", nose0, nose1), ("line", cone[0], cone[1]), ("line", hubf[0], hubf[1]), ("line", ch1[0], ch1[1]), ("line", hub[0], hub[1]),
            ("arc", bl1[0], bl1[1], c1), ("line", bl1[1], (hub[0][0], bl1[1][1])), ("line", (hub[0][0], bl1[1][1]), step[0]),
            ("line", step[0], step[1]), ("line", waist[0], (waist[0][0], si["band_z"][1])), ("line", (waist[0][0], si["band_z"][1]), a2),
            ("arc", a2, bl2[1], c2), ("line", ihub[0], ihub[1]), ("line", ch2[0], ch2[1])]
    # 12.7 journal fit in the base profile (lane 10): hub top face out to the printed journal r1, journal up to zn - lead-in, lead-in, top face in to the
    # D19.5 clearance bore, bore down to the hub top plane, in to the axis (same section as the former additive "journal fit" Revolution)
    jf = journal_fit(p, jr)
    _r0, jr1, jz0, jz1, jch, jgap = jf
    zn = jz1 - jgap
    rc = jt[1][0]
    if abs(top[1][0] - jr[0][0]) > 1e-9 or abs(top[1][1] - jz0) > 1e-9 or jr1 - jch <= rc:
        raise RuntimeError(f"journal fit vs profile: top {top}, journal {jr}, r1 {jr1}")
    segs += [("line", top[0], (jr1, jz0)), ("line", (jr1, jz0), (jr1, zn - jch)), ("line", (jr1, zn - jch), (jr1 - jch, zn)),
             ("line", (jr1 - jch, zn), (rc, zn)), ("line", (rc, zn), (rc, top[0][1])), ("line", (rc, top[0][1]), (0.0, top[0][1])),
             ("line", (0.0, top[0][1]), nose0)]
    for a, b in zip(segs, segs[1:] + segs[:1]):
        if math.hypot(a[2][0] - b[1][0], a[2][1] - b[1][1]) > 1e-9:
            raise RuntimeError(f"profile joint {a} -> {b}")
    tie = ps["seat"]["tie"]
    nut_s, nut_h = g(p, "te_sun.tie_nut")
    nz = g(p, "te_sun.tie_nut_z")
    pw, ph, x_end = g(p, "te_sun.tie_nut_pocket")
    pk = [nz - nut_h / 2.0, nz - nut_h / 2.0 + ph]
    gp = tie["nut_pocket"]
    if abs(gp["w"] - pw) > 1e-9 or max(abs(a - b) for a, b in zip(gp["z"], pk)) > 1e-9 or abs(-gp["r_from"] - x_end) > 1e-9:
        raise RuntimeError(f"tie nut pocket keys {pw, pk, x_end} vs te_geo_psru tie {gp}")
    hole_d = g(p, "te_sun.tie_hole_d")
    wr = g(p, "te_sun.waist_d") / 2.0
    sock = sh["socket"]
    return {"ps": ps, "segs": segs, "so": so, "si": si, "socket": (sock["af"], sock["z"][0], sock["z"][1], g(p, "te_rod.corner_theta0")),
            "tie_hole": (hole_d, tie["hole_z"][0], tie["hole_z"][1]), "nut_pocket": (pw, pk, -x_end, wr), "tie": tie,
            "nut": (nut_s, nut_h, nz), "clear_r": jt[1][0], "journal_fit": journal_fit(p, jr)}


def journal_fit(p, jr):
    """(r0, r1, z0, z1, lead-in, top gap): te_geo journal radius, printed journal radius (bushing bore - clearance), hub top face, face over the
    journal (te_sun.journal_roof_z, aft PTFE washer underside), lead-in, drop of the journal top below z1 (12.7)."""
    r0 = L.g(p, "te_sun.journal_top_d") / 2.0
    if abs(jr[0][0] - r0) > 1e-9 or abs(jr[1][0] - r0) > 1e-9:
        raise RuntimeError(f"te_geo journal {jr} vs te_sun.journal_top_d")
    z0, z1 = sorted((jr[0][1], jr[1][1]))
    if abs(z1 - L.g(p, "te_sun.clear_z_top")) > 1e-9:
        raise RuntimeError(f"journal top {z1} vs te_sun.clear_z_top")
    r1 = (L.g(p, "te_sun.bushing_upper_id") - L.g(p, "te_sun.journal_clear")) / 2.0
    return r0, r1, z0, L.g(p, "te_sun.journal_roof_z"), L.g(p, "te_sun.journal_lead_in"), L.g(p, "te_sun.journal_top_gap")


def journal_pts(d):
    """Journal fit section (added material, 12.7): r 'clear_r' to r1 from EDGE_RUN inside the hub below z0 up to the journal top z1 - gap, with
    the lead-in at the top outer edge; the te_geo journal (r0 <= r1, top -19.20) lies inside it."""
    r0, r1, z0, z1, ch, gap = d["journal_fit"]
    e = L.EDGE_RUN
    rc = d["clear_r"]
    zn = z1 - gap
    if r1 < r0 or r1 - ch <= rc:
        raise RuntimeError(f"journal fit r1 {r1} vs te_geo r0 {r0} / lead-in vs clearance bore r {rc}")
    return [(rc, z0 - e), (r1, z0 - e), (r1, zn - ch), (r1 - ch, zn), (rc, zn)]


def nut_pts(d):
    pw, pk, r_from, wr = d["nut_pocket"]
    x_end = -r_from                                        # closed end at x +4.7 (past the axis); open toward theta 180
    x_out = -(wr + L.OVERRUN)
    return [(x_out, -pw / 2.0), (x_end, -pw / 2.0), (x_end, pw / 2.0), (x_out, pw / 2.0)]


def reference(d, teeth):
    import Part
    ref = L.rz_reference(d["segs"], 0.0).fuse(teeth).removeSplitter()
    af, z0, z1, th0 = d["socket"]
    ref = L.solid1(ref).cut(B.hex_prism(af, z0, z1 + L.OVERRUN, th0))
    hd, h0, h1 = d["tie_hole"]
    ref = L.solid1(ref).cut(B.cyl_z(hd / 2.0, h0 - L.OVERRUN, h1))
    pk = d["nut_pocket"][1]
    w = Part.makePolygon([L.V(x, y, pk[0]) for x, y in nut_pts(d)] + [L.V(*nut_pts(d)[0], pk[0])])
    ref = L.solid1(ref).cut(Part.Face(w).extrude(L.V(0, 0, pk[1] - pk[0])))
    return L.solid1(ref.removeSplitter())


def tooth_tool(d, f):
    import Part
    to, io = L.tooth_set(d["so"], f)
    ti, ii = L.tooth_set(d["si"], f)
    return Part.makeCompound([to, ti]), {"out": io, "in": ii}


def new_doc(pb):
    import FreeCAD as App
    pb.doc = App.newDocument(pb.part)
    return pb.doc


def journal_record(d):
    r0, r1, z0, z1, ch, gap = d["journal_fit"]
    return {"d": 2 * r1, "geo_d": 2 * r0, "clear_in_bushing_min": round(L.g(L.params(), "te_sun.bushing_upper_id") - 2 * r1, 4), "z": [z0, z1 - gap], "lead_in_top": ch, "top_gap": gap,
            "gap_to": "aft PTFE washer underside z_F " + f"{z1:.2f}",
            "note": "printed D25.25 running fit in the SpinCo 25.45..25.48 bronze bore (12.7); top 0.5 under the aft PTFE washer (R-B6-1); axial stop on "
                    "the upper PTFE at the hub; hex socket line-to-line on the rod (TE-M7)"}


def journal_feature(pb, b, d):
    """Additive Revolution of journal_pts about the Body Z axis, Refine off (gear Body)."""
    sk = pb.sketch(b, "JournalFitSketch", "XZ")
    L.rz_profile(pb, sk, L.poly_segs(journal_pts(d)), "f")
    pb.doc.recompute()
    L.check_xz_axis(sk)
    f = b.newObject("PartDesign::Revolution", "journal_fit")
    f.Profile = sk
    f.ReferenceAxis = (sk, ["V_Axis"])
    f.Angle = 360.0
    f.Refine = False
    return L.lab(pb._done(f), "journal fit")


def additive_journal(replace=None):
    raise RuntimeError("12.7 journal fit adds material: rebuild with STEP8_PD_REBUILD=1 (c3lib additive is subtractive only)")
    d = dims(L.params())

    def add(pb, b, iid):
        L.rz_groove(pb, b, journal_pts(d), "JournalFitSketch", "journal fit", refine=False)
        return [L.rz_tool(journal_pts(d))]
    return L.additive(PART, [PART], FEATS, add, {"journal_fit": journal_record(d)}, replace=replace)


def main():
    t0 = time.time()
    path = pd.PART_DIR / f"{PART}.FCStd"

    def check(want):
        common.preflight_check(path, expected_features=want, body=PART, params_lookup=pd.params_now)
    state = L.production_state(PART, [PART], FEATS_OLD, FEATS, check)
    print(f"C3 {PART}: FCStd state {state}", flush=True)
    if state == "production":
        rev = L.revision_of(PART, [PART])
        if all(v == L.REVISION for v in rev.values()):
            print(f"{pd.SENTINEL} {PART} production features at {L.REVISION}, nothing to do", flush=True)
            return
        print(f"C3 {PART}: revision {rev} -> {L.REVISION}: journal fit made again with the top gap (R-B6-1)", flush=True)
        additive_journal(replace="journal fit")
        print(f"C3 {PART} revision done {time.time() - t0:.1f} s", flush=True)
        return
    if state == "exploratory":
        additive_journal()
        print(f"C3 {PART} additive done {time.time() - t0:.1f} s", flush=True)
        return
    p = L.params()
    d = dims(p)
    teeth, info = tooth_tool(d, L.g(p, "te_psru.root_fillet"))
    print(f"C3 {PART}: tooth sets {[round(s.Volume, 3) for s in teeth.Solids]} mm3, {info}", flush=True)
    refs = {PART: reference(d, teeth)}
    pb = pd.PartBuild(PART, {PART: FEATS})
    pb.refs = refs
    new_doc(pb)
    af, z0, z1, th0 = d["socket"]
    hd, h0, h1 = d["tie_hole"]
    pk = d["nut_pocket"][1]
    with B.dup_labels():
        b = pb.body(PART)
        sk = pb.sketch(b, "ShaftSketch", "XZ")
        L.rz_profile(pb, sk, d["segs"])
        pb.doc.recompute()
        L.check_xz_axis(sk)
        L.lab(pb.revolve(b, sk, "shaft_and_journal"), "shaft and journal")
        L.lab(pb.tool(b, teeth, "teeth", fuse=True), "teeth")
        # hex socket: sketch in the D19.5 clearance bore (void above z1), pocket down to the floor
        sk = pb.sketch(b, "HexSocketSketch", "XY", pd.off(n=z1 + L.OVERRUN))
        pb.poly(sk, B.hex_pts(af, th0), "h")
        L.lab(pb.pocket(b, sk, z1 + L.OVERRUN - z0, "hex_socket"), "hex socket")
        # tie screw hole from the nose face, sketch turned over (normal -Z): the pocket runs +Z
        sk = pb.sketch(b, "TieHoleSketch", "XY", pd.off(n=h0, flip=True))
        pb.circle(sk, 0.0, 0.0, hd, "tiehole")
        L.lab(pb.pocket(b, sk, h1 - h0, "tie_screw_hole"), "tie screw hole")
        sk = pb.sketch(b, "TieNutPocketSketch", "XY", pd.off(n=pk[1]))
        pb.poly(sk, nut_pts(d), "n")
        L.lab(pb.pocket(b, sk, pk[1] - pk[0], "tie_nut_pocket"), "tie nut pocket")
        print(f"C3 {PART}: Body volume {b.Shape.Volume:.3f} (ref {refs[PART].Volume:.3f})", flush=True)
        pb.save()
    ps, so, si = d["ps"], d["so"], d["si"]
    planets = [m["instance"] for m in ps["members"].values() if m["role"] == "planet"]
    teeth_rec = [L.teeth_entry(so, "sun_out"), L.teeth_entry(si, "sun_in")]
    L.write_record(PART, {
        "ids": [PART], "module": "build_parts/pd_te_sun_shaft.py", "features": FEATS, "rotates": True, "rotation_axis": "z_F axis (driven by the rod)",
        "print_round": True, "teeth": teeth_rec, "seat_on": "te_spider_out", "tooth_band_z": {"sun_out": so["band_z"], "sun_in": si["band_z"]},
        "record": {"profile_rz": [[s[0], list(s[1]), list(s[2])] + ([list(s[3])] if s[0] == "arc" else []) for s in d["segs"]], "seam_deg": 0.0,
                   "sun_out": {"z": so["z"], "hand": so["hand"], "lead": so["lead"], "phase_deg": so["phase_deg"], "band_z": so["band_z"], "segments": so["segments"],
                               "loft": info["out"]},
                   "sun_in": {"z": si["z"], "hand": si["hand"], "lead": si["lead"], "phase_deg": si["phase_deg"], "band_z": si["band_z"], "segments": si["segments"],
                              "loft": info["in"]},
                   "hex_socket": {"af": af, "z": [z0, z1], "corner_theta0": th0}, "tie_hole": {"d": hd, "z": [h0, h1]},
                   "tie_nut_pocket": {"w": d["nut_pocket"][0], "z": pk, "x": [nut_pts(d)[0][0], nut_pts(d)[1][0]], "theta_deg": 180.0,
                                      "nut": {"type": "DIN 985 M5", "s": d["nut"][0], "h": d["nut"][1], "centre_z": d["nut"][2]}},
                   "journal_fit": journal_record(d), "tie_screw": d["tie"]["screw"], "tie_tip_z": d["tie"]["tip_z"],
                   "print_orientation": "axis vertical, nose (z_F -104.80) on the bed; the male cone widens upward at 45 deg"},
        "instance_extra": {PART: {"meshes_with": planets, "teeth": teeth_rec}}})
    print(f"C3 {PART} done {time.time() - t0:.1f} s", flush=True)


if __name__ in ("pd_te_sun_shaft", "__main__"):
    pd.run(main)
