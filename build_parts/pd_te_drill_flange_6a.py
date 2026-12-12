"""te_drill_flange 12.6.6a additive pass (B2 option A): the back cap's aft wall moves into the flange as a lid plug, the pilot skirt runs down to z_F -24
with 12 radial M6 clearance holes for the flange-to-cup joint, and the 12 axial M6 holes on PCD 221 are filled (the cup wall left by the D220 bore
cannot carry them). Clipped additive edits on the production FCStd only: teeth and race groove untouched (keep region r >= 133 checked to 1e-3 mm3).
Features added on the tip: bolt hole fill, lid plug, skirt extension, flange joint holes.
Called from build_parts/pd_te_drill_flange.py main() (after a full build, or on the saved production FCStd); runs alone too:
    freecadcmd build_parts/pd_te_drill_flange_6a.py
Sentinels TE6A_STAGE, STEP8_PD_OK (additive 12.6.6a), TE6A_RECORD_OK."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_6a_common as C  # noqa: E402

B, pd = C.B, C.pd
PART = "te_drill_flange"
FEATS_6A = ["bolt hole fill", "lid plug", "skirt extension", "flange joint holes"]

# ---- keys (PARAMS-PENDING)
OLD_BOLT = dict(n=12, theta0=0.0, pcd=221.0, fill_d=11.2, z=(0.0, 12.0))   # te_backcap.bolt_pcd / te_flange.bolt_cbore (params): filled
PLUG = (10.25, 109.0, -12.0, 0.0)       # PARAMS-PENDING te_flange.plug [r_in = te_rod.clear_bore_d / 2, r_out, z0, z1]
SKIRT = (118.0, 126.5, -24.0)           # PARAMS-PENDING te_flange.skirt [r_in = cup OD / 2, r_out, foot z]
SKIRT_F = (1.0, 5.0)                    # PARAMS-PENDING te_flange.skirt_fillets [edge break, junction]
FJ = dict(n=12, theta0=15.0, z=-14.0, clr_d=6.6, spot_d=11.5, bear_r=125.5)  # PARAMS-PENDING te_flange.joint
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


def apply():
    import Part
    if C.has_feats(PART, PART, FEATS_6A):
        print(f"{pd.SENTINEL} {PART} 12.6.6a features present, nothing to do", flush=True)
        return None
    keep = Part.makeCylinder(220.0, 80.0, C.V(0, 0, -40.0)).cut(Part.makeCylinder(KEEP_R, 82.0, C.V(0, 0, -41.0)))
    pre, post, feats = C.additive_pass(PART, PART, ops, keep)
    C.write_log(PART)
    return C.merge_record(PART, PART, "CF-PC", feats, {
        "b2": "option A (Quinn 2026-12-11): aft wall in the flange as a lid plug, radial flange-to-cup joint",
        "bolt_hole_fill": OLD_BOLT, "lid_plug": list(PLUG), "skirt": list(SKIRT), "skirt_fillets": list(SKIRT_F), "joint": FJ,
        "screw": "ISO 7380 M6 x 16, tip r 109.5 (0.5 off the plug)", "keep_region_r_min": KEEP_R,
        "volume_pre_mm3": round(pre.Volume, 3), "volume_post_mm3": round(post.Volume, 3)})


if __name__ in ("pd_te_drill_flange_6a", "__main__"):
    pd.run(apply)
