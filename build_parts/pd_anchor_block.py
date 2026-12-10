"""Anchor blocks a, b, c and anchor covers a, b, c as PartDesign Bodies (Step 8.75, batch B2b): machined 6061, 56 x 42, block z_S 1118.99 to 1141.99, cover to 1148.99.
anchor_block_<x>: Block (Pad of the s, t rectangle from the underside z0), SeatPocket (D26 bearing seat 16 deep from the block top), ShoulderBore (D20 through the floor of the seat),
CoverTaps (4 x D3.3 10 deep from the block top), MotorTaps (4 x D2.5 8 deep from the underside, sketch turned over), CarrierTaps (4 x D3.3 13 deep in the carrier flank).
anchor_cover_<x>: Cover (Pad), CoverBore (D16 through), CoverHoles (4 x D4.5 through).
Body.Placement = column azimuth; sketches in the column frame (s, t, z), absolute s. No OCCT tool shapes: every feature is a sketch feature.
Run: freecadcmd build_parts/pd_anchor_block.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402
import step8pd_ext_b2b as ext  # noqa: E402

FEATS = {}
for _x in "abc":
    FEATS[f"anchor_block_{_x}"] = ["Block", "SeatPocket", "ShoulderBore", "CoverTaps", "MotorTaps", "CarrierTaps"]
    FEATS[f"anchor_cover_{_x}"] = ["Cover", "CoverBore", "CoverHoles"]


def main():
    p = L.params()
    LS = pd.load_module("lift_stack")
    C = LS.C
    d = LS.dims(p)
    rj = d["rj"]
    z0, z1 = d["an_z"]
    zc = z1 - 7.0
    zb = zc - 2 * d["brg_w"]
    s0, s1, hw = rj - d["al"] / 2, rj + d["al"] / 2, d["aw"] / 2
    cb = LS.COVER_BOLT
    h = d["m3"] / 2
    pb = pd.PartBuild("anchor_block", FEATS)
    refs = {}
    for x in "abc":
        blk, cov = LS.build_anchor(p, x)
        refs[f"anchor_block_{x}"], refs[f"anchor_cover_{x}"] = blk, cov
    pb.preflight(refs)
    for x in "abc":
        sg = C.SIDE_CARRIER[x]
        b = pb.body(f"anchor_block_{x}", pd.azimuth(C.COL[x]))
        sk = pb.sketch(b, "BlockOutline", "XY", pd.off(0, 0, z0))
        pb.poly(sk, [(s0, -hw), (s1, -hw), (s1, hw), (s0, hw)], "p", ("s", "t"))
        pb.pad(b, sk, zc - z0, "Block")
        sk = pb.sketch(b, "SeatCentre", "XY", pd.off(0, 0, zc))
        pb.circle(sk, rj, 0.0, d["brg_od"], "seat")
        pb.pocket(b, sk, zc - zb, "SeatPocket")
        sk = pb.sketch(b, "ShoulderCentre", "XY", pd.off(0, 0, zb))
        pb.circle(sk, rj, 0.0, d["sh_bore"], "sh")
        pb.hole(b, sk, d["sh_bore"], "ShoulderBore")
        sk = pb.sketch(b, "CoverTapCentres", "XY", pd.off(0, 0, zc))
        for i, (ds, dt) in enumerate((a, c) for a in (-1, 1) for c in (-1, 1)):
            pb.circle(sk, rj + ds * cb[0], dt * cb[1], 3.3, f"c{i}")
        pb.hole(b, sk, 3.3, "CoverTaps", depth=10.0)
        sk = pb.sketch(b, "MotorTapCentres", "XY", ext.off_flip_x(0, 0, z0))                  # normal down; sketch y = -t (pattern symmetric)
        for i, (ds, dt) in enumerate((a, c) for a in (-1, 1) for c in (-1, 1)):
            pb.circle(sk, rj + ds * h, dt * h, 2.5, f"m{i}")
        pb.hole(b, sk, 2.5, "MotorTaps", depth=8.0)
        t_start = sg * (hw + 1.0) if sg < 0 else sg * (hw - d["cb_drill"][1])                # lower-t end of the tool; XZ sketch normal is -t, so n = -t_start
        sk = pb.sketch(b, "CarrierTapCentres", "XZ", pd.off(0, 0, -t_start))
        i = 0
        for ds in (-1, 1):
            for z in d["cb_z"]:
                pb.circle(sk, rj + ds * d["cb_s"], z, d["cb_drill"][0], f"k{i}")
                i += 1
        pb.hole(b, sk, d["cb_drill"][0], "CarrierTaps", depth=d["cb_drill"][1] + 1.0)
        b = pb.body(f"anchor_cover_{x}", pd.azimuth(C.COL[x]))
        sk = pb.sketch(b, "CoverOutline", "XY", pd.off(0, 0, zc))
        pb.poly(sk, [(s0, -hw), (s1, -hw), (s1, hw), (s0, hw)], "p", ("s", "t"))
        pb.pad(b, sk, z1 - zc, "Cover")
        sk = pb.sketch(b, "CoverBoreCentre", "XY", pd.off(0, 0, z1))
        pb.circle(sk, rj, 0.0, d["cv_bore"], "bore")
        pb.hole(b, sk, d["cv_bore"], "CoverBore")
        sk = pb.sketch(b, "CoverHoleCentres", "XY", pd.off(0, 0, z1))
        for i, (ds, dt) in enumerate((a, c) for a in (-1, 1) for c in (-1, 1)):
            pb.circle(sk, rj + ds * cb[0], dt * cb[1], 4.5, f"h{i}")
        pb.hole(b, sk, 4.5, "CoverHoles")
    pb.save()


pd.run(main)
