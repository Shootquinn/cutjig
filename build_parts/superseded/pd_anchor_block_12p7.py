"""Anchor blocks and covers a, b, c (12.7 lane 2): one printed CF-PC body per column under the jackscrew on the +t side face, floating on the load cell.
Column frame, screw axis s 311 t 70. Block z_S 438.39 to 461.39 with the arm over the load-cell free end (t to 127, s to 318: clear of the cell's gauge span);
two legs (s 283 to 290 and 332 to 339) down to the motor plate z_S 402.39 to 408.39 (the old M3 standoffs, printed in); the cage is open along t for the
coupling set screws. Cover z_S 461.39 to 468.39 clamps the upper 7000 outer race.
Block tree: Block, Legs, Motor plate (Pads), Bearing seat (D26 x 16, 7000 back-to-back pair), Shoulder bore (D20 x 7, locknut M10x0.75), Pilot bore (D22.5 in the
plate), Holes (Boolean: 4 x D3.4 motor M3 on the 31 square, 4 x D3.3 x 10 cover M4, 2 x D6.6 + D11 x 6.5 counterbore for the M6 into the cell free end), r 5
junction fillets legs to block, r 3 legs to plate (the M3 heads sit 3.75 from the leg), r 1 top break. Cover tree: Cover, Bore D16, Bolt holes 4 x D4.5, r 1 top break.
Run: STEP8_PD_REBUILD=1 freecadcmd build_parts/pd_anchor_block.py. Sentinels STEP8_PD_OK, DRIVE2_RECORD_OK."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import drive2 as D  # noqa: E402

pd = D.pd
IDS = [f"anchor_block_{x}" for x in "abc"] + [f"anchor_cover_{x}" for x in "abc"]
S0, S1, T0, T1 = 283.0, 339.0, 49.0, 91.0
ARM = [(S0, T0), (S1, T0), (S1, 90.0), (318.0, 95.0), (318.0, 127.0), (S0, 127.0)]
LEG_W = 7.0


def rect(s0, s1, t0, t1, r):
    return D.face([(s0, t0), (s1, t0), (s1, t1), (s0, t1)], [r] * 4)


def main():
    p = D.params()
    sa, ta = D.g(p, "jig2.drive.screw_axis_st")
    z = D.g(p, "jig2.drive.lift_stack_z")
    lc = D.g(p, "jig2.drive.loadcell_st")
    m3 = D.g(p, "liftmotor.bolt_pattern")
    bod, bw = D.g(p, "jackscrew.anchor_bearing_od"), D.g(p, "jackscrew.anchor_bearing_width")
    zb0, zb1 = z["anchor_block"]
    zc0, zc1 = z["anchor_cover"]
    zp0, zp1 = z["motor_plate"]
    seat_floor = zb1 - 2 * bw
    tc = sum(lc["t"]) / 2.0
    pb = D.new_build("anchor_block", IDS)
    insts, covers = {}, {}
    with D.B.dup_labels():
        for x in "abc":
            ins = D.Inst(pb, f"anchor_block_{x}")
            bd = ins.bd
            bd.pad("Block", "BlockOutline", "XY", D.xy(zb0), D.face(ARM, [3.0, 3.0, 3.0, 5.0, 3.0, 3.0]), zb1 - zb0,
                   "Bearing block with the arm over the load-cell free end; r 5 concave arc at the arm root.")
            import Part
            legs = Part.makeCompound([rect(S0, S0 + LEG_W, T0 + 3.0, T1 - 3.0, 0.0), rect(S1 - LEG_W, S1, T0 + 3.0, T1 - 3.0, 0.0)])
            bd.pad("Legs", "LegOutline", "XY", D.xy(zp1), legs, zb0 - zp1, "Two legs on the s faces; the cage is open along t for the coupling set screws.")
            bd.pad("Motor plate", "PlateOutline", "XY", D.xy(zp0), rect(S0, S1, T0, T1, 3.0), zp1 - zp0, "Motor plate: the NEMA 17 face bolts under it with 4 x M3 from above.")
            bd.pocket("Bearing seat", "SeatCircle", "XY", D.xy(zb1), D.circles([(sa, ta, bod)]), zb1 - seat_floor, "D26 x 16 for the 7000 back-to-back pair.")
            bd.pocket("Shoulder bore", "ShoulderCircle", "XY", D.xy(seat_floor), D.circles([(sa, ta, D.g(p, "jackscrew.anchor_shoulder_bore"))]), seat_floor - zb0,
                      "D20 outer-race shoulder bore through the block floor; the M10x0.75 locknut sits in it.")
            bd.pocket("Pilot bore", "PilotCircle", "XY", D.xy(zp1), D.circles([(sa, ta, 22.5)]), zp1 - zp0, "D22.5 for the D22 motor pilot.")
            tools, grp = [], []
            for ds in (-1, 1):
                for dt in (-1, 1):
                    tools.append(D.zcyl(sa + ds * m3 / 2, ta + dt * m3 / 2, 3.4, zp0 - 1.0, zp1 + 0.01))
            for ds in (-1, 1):
                for dt in (-1, 1):
                    tools.append(D.zcyl(sa + ds * 15.0, ta + dt * 14.0, 3.3, zb1 - 10.0, zb1 + 1.0))
            grp = [[i] for i in range(len(tools))]
            for s in lc["free_holes_s"]:
                grp.append([len(tools), len(tools) + 1])
                tools += [D.zcyl(s, tc, 6.6, zb0 - 1.0, zb1 + 1.0), D.zcyl(s, tc, 11.0, zb1 - 6.5, zb1 + 1.0)]
            bd.boolean("Holes", tools, groups=grp)
            inner = (S0 + LEG_W, S1 - LEG_W)

            def junction(zz):
                def pred(e):
                    bb = e.BoundBox
                    return (bb.XMax - bb.XMin) < 1e-4 and (bb.ZMax - bb.ZMin) < 1e-4 and bb.YMax - bb.YMin > 25.0 and \
                        any(abs(bb.XMin - s) < 1e-4 for s in inner) and abs(bb.ZMin - zz) < 1e-4
                return pred
            bd.fillet("Leg root fillets", D.JUNC, junction(zb0))
            bd.fillet("Leg foot fillets", 3.0, junction(zp1))
            ins.edge_z("Top break", zb1, outline=True)
            insts[x] = ins
            cv = D.Inst(pb, f"anchor_cover_{x}")
            cv.bd.pad("Cover", "CoverOutline", "XY", D.xy(zc0), rect(S0, S1, T0, T1, 3.0), zc1 - zc0, "Cover over the bearing pair.")
            cv.bd.pocket("Bore", "BoreCircle", "XY", D.xy(zc1), D.circles([(sa, ta, D.g(p, "jackscrew.anchor_cover_bore"))]), zc1 - zc0, "D16 on the upper outer race.")
            cv.bd.pocket("Bolt holes", "BoltCircles", "XY", D.xy(zc1), D.circles([(sa + ds * 15.0, ta + dt * 14.0, 4.5) for ds in (-1, 1) for dt in (-1, 1)]), zc1 - zc0,
                         "4 x D4.5 for M4 x 16 into the block.")
            cv.edge_z("Top break", zc1)
            covers[x] = cv
        allins = {**{x: insts[x] for x in "abc"}}
        for x in "abc":
            pb.features[covers[x].iid] = list(covers[x].bd.feats)
            covers[x].b.Placement = pd.azimuth(D.COL[x])
        D.finish(pb, allins, D.COL)
    D.write_record("anchor_block", {
        "module": "build_parts/pd_anchor_block.py", "make": "printed, CF-PC (screw thrust bearing support)", "material": "CF-PC",
        "print": "block: top face (z 461.39) on the bed, legs and motor plate up; cover flat",
        "features": ["block s 283 to 339, t 49 to 91, z_S %.2f to %.2f; arm to t 127 over the load-cell free end (s 286 to 318), 2 x M6 x 30 into the cell, D11 counterbores" % (zb0, zb1),
                     "D26 x 16 seat for the 7000 back-to-back pair (mid-plane z_S 453.39), D20 shoulder bore with the M10x0.75 locknut",
                     "legs s 283 to 290 / 332 to 339 down to the motor plate z_S %.2f to %.2f: NEMA 17 on 4 x M3 x 10 from above, D22.5 pilot bore; cage open along t for the coupling" % (zp0, zp1),
                     "cover 56 x 42 x 7, D16 bore, 4 x M4 x 16 self-tapped into D3.3 x 10 in the block",
                     "floats on the load cell: the only load path to the column is screw -> 7000 pair -> block arm -> cell -> seat"]}, IDS)


pd.run(main)
