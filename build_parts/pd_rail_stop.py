"""Rail stops a, b, c (12.7 E lane 4): printed PLA U block low on each column (jig2.stop), replacing descent_arm / descent_post / descent_pad / cleat_block.
Column frame (s radial, t tangential, z_S). The inboard block s 232 to 281 sits on the column inside face and wraps the HGR15 rail end (pocket s 265.5 to 281,
t -23 to -7, open toward +s so the stop slides on over the rail); side legs t 30..40 and -40..-30 run along both side faces to s 341 with 4 x M6 x 16 per leg
into roll-in T-nuts (slots s 296 / 326, z 229 / 249). Landing boss s 233 to 252 up to z_S 267.19: the lower hanging cage bracket flange lands on it at
capture_end (dz -500); the HGH15CA above the rail pocket keeps 8 of clearance (grease nipple).
Tree: Body (Pad of the U outline, r 10 inboard lobes, r 5 outboard, r 1 face corners), Boss (Pad, r 3 corners), RailPocket (Pocket through), Bolt holes (Boolean
8 x D6.6 along t), r 3 boss root fillet, r 1 edge breaks on the boss top, body top and bottom. FBD: bracket load on the boss 30 to 50 inboard of the column face; the block bears on
the inside face, the two bolt rows per leg take the couple; no print-added arm beyond the bracket offset.
Run: STEP8_PD_REBUILD=1 freecadcmd build_parts/pd_rail_stop.py. Sentinels STEP8_PD_OK, DRIVE2_RECORD_OK."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import drive2 as D  # noqa: E402

pd = D.pd
IDS = [f"rail_stop_{x}" for x in "abc"]


def main():
    p = D.params()
    z0, z1 = D.g(p, "jig2.stop.z")
    zl = D.g(p, "jig2.stop.land_z")
    plan = [tuple(map(float, q)) for q in D.g(p, "jig2.stop.plan_st")]
    boss = D.g(p, "jig2.stop.boss")
    rp = D.g(p, "jig2.stop.rail_pocket")
    bolts = D.g(p, "jig2.stop.bolts")
    assert z0 >= D.g(p, "jig2.drive.side_face_min_z")
    rad = [10.0, 5.0, D.EDGE, 0.0, 0.0, D.EDGE, 5.0, 10.0]
    (bs0, bs1), (bt0, bt1) = boss["s"], boss["t"]
    (ps0, ps1), (pt0, pt1) = rp["s"], rp["t"]
    pb = D.new_build("rail_stop", IDS)
    insts = {}
    with D.B.dup_labels():
        for x in "abc":
            ins = D.Inst(pb, f"rail_stop_{x}")
            bd = ins.bd
            bd.pad("Body", "BodyOutline", "XY", D.xy(z0), D.face(plan, rad), z1 - z0, "U outline (s, t): inboard block on the inside face, legs on both side faces.")
            ins.edge_z("Body top break", z1)
            bd.pad("Boss", "BossOutline", "XY", D.xy(z1), D.face([(bs0, bt0), (bs1, bt0), (bs1, bt1), (bs0, bt1)], [9.0, 3.0, 3.0, 9.0]), zl - z1,
                   "Landing boss under the hanging-bracket flange.")
            bd.pocket("RailPocket", "RailPocketOutline", "XY", D.xy(zl), D.face([(ps0, pt0), (ps1 + 1.0, pt0), (ps1 + 1.0, pt1), (ps0, pt1)], [0.0] * 4),
                      zl - z0, "HGR15 end pocket, open toward +s.")
            tools = []
            for s in bolts["s"]:
                for z in bolts["z"]:
                    tools += [D.tcyl(s, z, bolts["d"], 29.0, 41.0), D.tcyl(s, z, bolts["d"], -41.0, -29.0)]
            bd.boolean("Bolt holes", tools)

            def boss_root(e):
                bb = e.BoundBox
                return abs(bb.ZMin - z1) < 1e-4 and abs(bb.ZMax - z1) < 1e-4 and bb.ZLength < 1e-4 and bb.YLength > 50.0 and abs(bb.XMin - bs1) < 1e-4 and bb.XLength < 1e-4
            bd.fillet("Boss root fillet", 3.0, boss_root)
            ins.edge_z("Top break", zl)
            ins.edge_z("Bottom break", z0, outline=True)
            insts[x] = ins
        D.finish(pb, insts, D.COL)
    D.write_record("rail_stop", {
        "module": "build_parts/pd_rail_stop.py", "make": "printed PLA", "material": "PLA",
        "print": "bottom face (z_S %.2f) on the bed, rail pocket vertical; plan 109 x 80, height %.2f" % (z0, zl - z0),
        "features": ["U block z_S %.2f to %.2f: inboard block s 232 to 281 on the column inside face, legs t 30..40 and -40..-30 on both side faces to s 341" % (z0, z1),
                     "wraps the HGR15 rail end (rail from 221.05): pocket s 265.5 to 281, t -23 to -7, open toward +s",
                     "landing boss s 233 to 252, t -39 to 39, top z_S %.2f = lower hanging-bracket flange bottom at capture_end (dz -500)" % zl,
                     "8 x M6 x 16 ISO 4762 into roll-in T-nuts, side-face slots s 296 / 326 at z_S 229 / 249, heads on the leg outer faces",
                     "r 10 / 5 lobe arcs, r 3 boss corners and root, r 1 edge breaks; replaces descent_arm, descent_post, descent_pad and cleat_block"]}, IDS)


pd.run(main)
