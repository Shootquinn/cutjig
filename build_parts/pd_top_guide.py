"""Top guides a, b, c (12.7 lane 2; re-cut 12.7 lane 7 for the plain Tr10x8 rod): printed CF-PC block on the column +t side face, z_S 1377.25 to 1414.25
(jig2.drive.top_guide_z). Plan (jig2.drive.guide_block.plan_st): 60 wide on the face (s 281 to 341), lobed out round the screw axis s 311 t 70 with r 12 / 10
sketch arcs, r 1 breaks on the face corners. The underside is the stop face: the stabilizer-ring top lands on it at top_stop (1002.39 + 374.85 = 1377.24).
The screw hangs here in tension: 6000-2RS in the top seat, upper collar on a shim on its inner race (jig2.drive.axial_retention).
Tree: Block (Pad), ScrewBore (Pocket D12 through), BearingSeat (Pocket D26 x 8 from the top face, 1406.25 to 1414.25), BearingRelief (Pocket D18 x 2 under the seat:
inner race clear, outer race on the D18..D26 shoulder), Bolt holes (Boolean: 4 x D6.6 along t through the t 30 to 40 floor at s 296 / 326, z 1385.83 / 1397.83,
D11 counterbores from the outer face down to t 40; M6 x 16 into roll-in T-nuts), edge breaks r 1 on the top and bottom outlines.
Run: STEP8_PD_REBUILD=1 freecadcmd build_parts/pd_top_guide.py. Sentinels STEP8_PD_OK, DRIVE2_RECORD_OK."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import drive2 as D  # noqa: E402

pd = D.pd
IDS = [f"top_guide_{x}" for x in "abc"]


def main():
    p = D.params()
    s_ax, t_ax = D.g(p, "jig2.drive.screw_axis_st")
    z0, z1 = D.g(p, "jig2.drive.top_guide_z")
    gb = D.g(p, "jig2.drive.guide_block")
    sd, sz0, sz1 = gb["seat"]
    rd, rz0, rz1 = gb["relief"]
    assert abs(sz1 - z1) < 1e-6 and abs(rz1 - sz0) < 1e-6
    plan = [tuple(map(float, q)) for q in gb["plan_st"]]
    rad = [D.EDGE, D.EDGE, 12.0, 10.0, 10.0, 12.0]
    pb = D.new_build("top_guide", IDS)
    insts = {}
    with D.B.dup_labels():
        for x in "abc":
            ins = D.Inst(pb, f"top_guide_{x}")
            bd = ins.bd
            bd.pad("Block", "BlockOutline", "XY", D.xy(z0), D.face(plan, rad), z1 - z0, "Plan outline (s, t), sketch arcs r 12 / 10 round the screw boss, r 1 face corners.")
            bd.pocket("ScrewBore", "ScrewBoreCircle", "XY", D.xy(z1), D.circles([(s_ax, t_ax, gb["bore_d"])]), z1 - z0, "D12 through: Tr10 rod clearance.")
            bd.pocket("BearingSeat", "SeatCircle", "XY", D.xy(sz1), D.circles([(s_ax, t_ax, sd)]), sz1 - sz0, "6000-2RS seat D26 x 8 from the top face (bearing goes in from the top).")
            bd.pocket("BearingRelief", "ReliefCircle", "XY", D.xy(rz1), D.circles([(s_ax, t_ax, rd)]), rz1 - rz0, "D18 x 2 under the seat: inner race clear, outer race on the D18..D26 shoulder.")
            tools, grp = [], []
            for s in gb["bolt_s"]:
                for z in gb["bolt_z"]:
                    grp.append([len(tools), len(tools) + 1])
                    tools += [D.tcyl(s, z, 6.6, 29.0, gb["flange_t"] + 0.01), D.tcyl(s, z, gb["cbore_d"], gb["flange_t"], 100.0)]
            bd.boolean("Bolt holes", tools, groups=grp)
            ins.edge_z("Top break", z1)
            ins.edge_z("Bottom break", z0)
            insts[x] = ins
        D.finish(pb, insts, D.COL)
    ar = D.g(p, "jig2.drive.axial_retention")
    D.write_record("top_guide", {
        "module": "build_parts/pd_top_guide.py", "make": "printed, CF-PC (screw shaft support block; carries the hanging screw and the stall thrust at top_stop)", "material": "CF-PC",
        "print": "underside (stop face) on the bed, bore vertical",
        "features": ["block on the column +t face, s 281 to 341, t 30 to 92, z_S %.2f to %.2f" % (z0, z1),
                     "underside = stop face: the stabilizer-ring top lands on it at top_stop (1002.39 + 374.85 = 1377.24); the Tr10x8 nut sits 1 under the ring top",
                     "6000-2RS seat D26 x 8 from the top face, z_S %.2f to %.2f; D18 x 2 inner-race relief under it; D12 screw bore" % (sz0, sz1),
                     "screw hangs in tension: %s on a %s shim on the inner race, z_S %.2f to %.2f" % (ar["collar"], ar["shim"], *ar["top_collar_z"]),
                     "4 x M6 x 16 ISO 4762 into roll-in T-nuts, side-face slots s 296 / 326 at z_S %.2f / %.2f; D6.6 through the t 30 to 40 floor, D11 counterbores from the outer face" % tuple(gb["bolt_z"]),
                     "r 12 / 10 lobe arcs round the screw boss, r 1 edge breaks top and bottom"]}, IDS)


pd.run(main)
