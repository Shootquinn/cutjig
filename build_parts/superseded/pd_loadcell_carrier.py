"""Load-cell carriers a, b, c as PartDesign Bodies (Step 8.75, batch B2b): machined steel, 82 x 59 x 48 envelope, bottom on the cell top z_S 1093.99, top flush with the anchor block top 1141.99.
Tree: Web (Pad of the stepped (t, z) profile on the YZ plane along s 177 to 233: web |t| 23 to 33, pad |t| 21 to 23 on the block flank), Foot (Pad of the (t, z) rectangle, s 174 to 226,
|t| 23 to 62 + cell_shift, 10 thick), BoltHoles (4 x D4.5 along t through pad and web, sketch on the XZ plane), CellHoles (2 x D6.6 through the foot from the top).
Body.Placement = column azimuth; SIDE_CARRIER sign -1 on every column (DN 63 (z)) and the cell shift per column. No OCCT tool shapes.
Run: freecadcmd build_parts/pd_loadcell_carrier.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {f"loadcell_carrier_{x}": ["Web", "Foot", "BoltHoles", "CellHoles"] for x in "abc"}


def main():
    p = L.params()
    LS = pd.load_module("lift_stack")
    C = LS.C
    d = LS.dims(p)
    q = d["q"]
    ba, lf = q["bracket_anchor_c"]["bbox"], q["loadcell_foot_c"]["bbox"]
    zw0, zw1 = ba[2], ba[5] + d["adz"]
    zp0, zp1 = d["an_z"][0], d["an_z"][1] - 7.0
    hw, rj = d["aw"] / 2, d["rj"]
    pb = pd.PartBuild("loadcell_carrier", FEATS)
    pb.preflight({f"loadcell_carrier_{x}": LS.build_carrier(p, x) for x in "abc"})
    for x in "abc":
        sg = C.SIDE_CARRIER[x]
        sh = L.G(p, "loadcell.cell_shift")["abc".index(x)]
        b = pb.body(f"loadcell_carrier_{x}", pd.azimuth(C.COL[x]))
        sk = pb.sketch(b, "WebProfile", "YZ", pd.off(0, 0, 177.0))                          # sketch (t, z), normal +s
        pb.poly(sk, [(sg * hw, zp0), (sg * 23.0, zp0), (sg * 23.0, zw0), (sg * 33.0, zw0), (sg * 33.0, zw1), (sg * hw, zw1)], "p", ("t", "z"))
        pb.pad(b, sk, 233.0 - 177.0, "Web")
        sk = pb.sketch(b, "FootProfile", "YZ", pd.off(0, 0, 174.0))
        pb.poly(sk, [(sg * 23.0, lf[2]), (sg * (62.0 + sh), lf[2]), (sg * (62.0 + sh), lf[5]), (sg * 23.0, lf[5])], "f", ("t", "z"))
        pb.pad(b, sk, 226.0 - 174.0, "Foot")
        t_start = sg * (hw - 1.0) if sg > 0 else sg * 34.0                                   # lower-t end of the tool (sg*20 to sg*34); XZ sketch normal is -t, so n = -t_start
        sk = pb.sketch(b, "BoltCentres", "XZ", pd.off(0, 0, -t_start))
        i = 0
        for ds in (-1, 1):
            for z in d["cb_z"]:
                pb.circle(sk, rj + ds * d["cb_s"], z, 4.5, f"b{i}")
                i += 1
        pb.hole(b, sk, 4.5, "BoltHoles", depth=34.0 - (hw - 1.0))
        sk = pb.sketch(b, "CellHoleCentres", "XY", pd.off(0, 0, lf[5]))
        for i, s in enumerate((202.0, 215.0)):
            pb.circle(sk, s, sg * (47.0 + sh), 6.6, f"e{i}")
        pb.hole(b, sk, 6.6, "CellHoles")
    pb.save()


pd.run(main)
