"""Load cells a, b, c (12.7 E lane 4, bought proxy): thru-hole compression load washer (jig2.drive.loadcell_washer, envelope ID 19 / OD 26 / H 10 ASSUMED) on the
floor of the screw-support seat, under the lower 7000 outer race, axis s 311 t 70, z_S 442.39 to 452.39. Replaces the 130 x 30 x 22 bending beam. Placement = column azimuth.
Run: STEP8_PD_REBUILD=1 freecadcmd build_parts/pd_loadcell.py. Sentinels STEP8_PD_OK, DRIVE2_RECORD_OK."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import drive2 as D  # noqa: E402

pd = D.pd
IDS = [f"loadcell_{x}" for x in "abc"]


def main():
    p = D.params()
    sa, ta = D.g(p, "jig2.drive.screw_axis_st")
    lw = D.g(p, "jig2.drive.loadcell_washer")
    z0, z1 = lw["z"]
    assert abs((z1 - z0) - lw["h"]) < 1e-6
    pb = D.new_build("loadcell", IDS)
    insts = {}
    with D.B.dup_labels():
        for x in "abc":
            c = D.Inst(pb, f"loadcell_{x}")
            c.bd.pad("Washer", "WasherOutline", "XY", D.xy(z0), D.circles([(sa, ta, lw["od"])]), z1 - z0, "Load washer OD.")
            c.bd.pocket("Bore", "BoreCircle", "XY", D.xy(z1), D.circles([(sa, ta, lw["id"])]), z1 - z0, "Through bore: the M10x0.75 locknut sits inside it.")
            insts[x] = c
        D.finish(pb, insts, D.COL)
    D.write_record("loadcell", {"module": "build_parts/pd_loadcell.py", "make": "bought thru-hole compression load washer, 2 kN class, full bridge (envelope ASSUMED)", "material": "bought",
                                "features": ["load washer ID %.1f / OD %.1f / H %.1f on the screw-support seat floor, z_S %.2f to %.2f, under the lower 7000 outer race; cable out the support's +s slot" % (lw["id"], lw["od"], lw["h"], z0, z1)]}, IDS)


pd.run(main)
