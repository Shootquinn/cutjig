"""Lower screw supports a, b, c (12.7 E lane 4; re-cut 12.7 lane 7 for the plain Tr10x8 rod): printed CF-PC block on the column +t side face, the top guide's
design language (pd_top_guide.py), +t-face form only, no reach-around (jig2.drive.support_block). Column frame, screw axis s 311 t 70.
Housing z_S 449.39 to 468.39, lobed plan as the top guide (t 30 to 94, r 12 / 10 arcs, r 1 face corners); face flange s 281 to 341, t 30 to 44, down to z_S 370.0
beside the lift motor. Radial guide plus up-thrust: 6000-2RS in a D26 x 8 seat from the underside (449.39 to 457.39), outer race up against the D18..D26 shoulder;
the bottom collar on a shim under the inner race takes a stall at capture_end (screw -> collar -> inner race -> outer race -> shoulder -> block -> 4 x M6 -> T-nuts).
The screw hangs from the top guide; this bearing carries no down load. Nothing touches another column face.
Tree: Housing (Pad), Flange (Pad), ScrewBore (Pocket D18 through), Seat (Pocket D26 x 8 from the underside), Holes (Boolean: 2 x D6.6 + D11
counterbore to a t 37 floor at z 385; 2 x D6.6 through at z 420, clamping the steel motor-bracket base leg; 3 x D3.3 x 10 from below at r 16.5 for M4 low-head
retainers under the outer race), r 5 junction fillet flange to housing underside, r 1 breaks.
Run: STEP8_PD_REBUILD=1 freecadcmd build_parts/pd_screw_support.py. Sentinels STEP8_PD_OK, DRIVE2_RECORD_OK."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import drive2 as D  # noqa: E402

pd = D.pd
IDS = [f"screw_support_{x}" for x in "abc"]


def main():
    import Part
    p = D.params()
    sa, ta = D.g(p, "jig2.drive.screw_axis_st")
    sb = D.g(p, "jig2.drive.support_block")
    z0, z1 = sb["z"]
    ft0, ft1 = sb["flange_t"]
    fz0, fz1 = sb["flange_z"]
    sd, sz0, sz1 = sb["seat"]
    n_r, r_r, d_r, dep_r = sb["retainer"]
    plan = [tuple(map(float, q)) for q in sb["plan_st"]]
    rad = [D.EDGE, D.EDGE, 12.0, 10.0, 10.0, 12.0]
    assert abs(fz1 - z0) < 1e-6 and abs(sz0 - z0) < 1e-6 and z1 <= 482.39 - 6.0      # nut / ring bottom at capture_end 482.39 (982.39 - 500)
    pb = D.new_build("screw_support", IDS)
    insts = {}
    with D.B.dup_labels():
        for x in "abc":
            ins = D.Inst(pb, f"screw_support_{x}")
            bd = ins.bd
            bd.pad("Housing", "HousingOutline", "XY", D.xy(z0), D.face(plan, rad), z1 - z0, "Plan outline (s, t) as the top guide: r 12 / 10 lobe arcs, r 1 face corners.")
            bd.pad("Flange", "FlangeOutline", "XY", D.xy(fz0), D.face([(281.0, ft0), (341.0, ft0), (341.0, ft1), (281.0, ft1)], [D.EDGE] * 4), fz1 - fz0,
                   "Face flange down beside the motor: carries both bolt rows and the motor bracket.")
            bd.pocket("ScrewBore", "ScrewBoreCircle", "XY", D.xy(z1), D.circles([(sa, ta, sb["bore_d"])]), z1 - z0, "D18 through: Tr10 rod and 6000-2RS inner race clear.")
            bd.pocket("Seat", "SeatCircle", "XY", D.xy_down(sz0), D.circles([(-sa, ta, sd)]), sz1 - sz0, "6000-2RS seat D26 x 8 from the underside, outer race on the D18..D26 shoulder above.")
            tools, grp = [], []
            zlo, zhi = sb["bolt_z"]
            for s in sb["bolt_s"]:
                grp.append([len(tools), len(tools) + 1])
                tools += [D.tcyl(s, zlo, 6.6, ft0 - 1.0, sb["cbore_floor_t"] + 0.01), D.tcyl(s, zlo, sb["cbore_d"], sb["cbore_floor_t"], ft1 + 1.0)]
                grp.append([len(tools)])
                tools.append(D.tcyl(s, zhi, 6.6, ft0 - 1.0, ft1 + 1.0))
            for k in range(int(n_r)):
                a = math.radians(60.0 + 120.0 * k)
                grp.append([len(tools)])
                tools.append(D.zcyl(sa + r_r * math.cos(a), ta + r_r * math.sin(a), d_r, z0 - 1.0, z0 + dep_r))
            bd.boolean("Holes", tools, groups=grp)

            def junction(e):
                bb = e.BoundBox
                return bb.ZLength < 1e-4 and abs(bb.ZMin - z0) < 1e-4 and bb.YLength < 1e-4 and abs(bb.YMin - ft1) < 1e-4 and bb.XLength > 50.0
            bd.fillet("Flange root fillet", D.JUNC, junction)
            ins.edge_z("Top break", z1)
            ins.edge_z("Flange bottom break", fz0)
            insts[x] = ins
        D.finish(pb, insts, D.COL)
    ar = D.g(p, "jig2.drive.axial_retention")
    D.write_record("screw_support", {
        "module": "build_parts/pd_screw_support.py", "make": "printed, CF-PC (screw shaft support block, lower bearing seat)", "material": "CF-PC",
        "print": "column-face side (t 30, flat) on the bed, bore horizontal; 60 x 64 x %.1f" % (z1 - fz0),
        "features": ["housing on the column +t face, s 281 to 341, t 30 to 94, z_S %.2f to %.2f (top 14 under the ring and nut bottom at capture_end)" % (z0, z1),
                     "6000-2RS seat D26 x 8 from the underside, z_S %.2f to %.2f, D18 through above it (outer race on the D18..D26 shoulder, inner race clear)" % (sz0, sz1),
                     "radial guide plus up-thrust: %s on a %s shim under the inner race, z_S %.2f to %.2f, set %.2f below it" % (ar["collar"], ar["shim"], *ar["bottom_collar_z"], ar["bottom_gap"]),
                     "face flange t 30 to 44 down to z_S %.2f: 2 x M6 x 16 at z 385 in D11 counterbores (t 37 floor), 2 x M6 x 25 at z 420 (grip 17 = flange 14 + bracket leg 3) through the steel motor-bracket base leg, roll-in T-nuts in slots s 296 / 326" % fz0,
                     "3 x M4 x 8 DIN 7984 + washer retainers at r 16.5 from below (D3.3 x 10 self-tap) keep the bearing in the seat",
                     "r 5 flange-to-housing fillet, r 12 / 10 lobe arcs, r 1 edge breaks"]}, IDS)


pd.run(main)
