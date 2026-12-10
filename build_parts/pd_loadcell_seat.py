"""Load-cell seats a, b, c as PartDesign Bodies (Step 8.75, batch B2a): machined steel L, s 288 to 320.
Tree: Seat (Pad of the 6-vertex (t, z) L profile on the YZ plane, along s: leg |t| 30 to 50, shelf to |t| 105), ClampBolts (2 x D6.8 tap drill along t at s 311,
drilled from the sketch on the XZ plane, 22 deep), CellBolts (2 x D6.6 through the shelf from the top face). Body.Placement = column azimuth; SIDE_SEAT sign per column
(a +1, b -1, c -1) and the cell shift per column. The second clamp bolt (z 1044.99) sits in the shelf, above the leg top: a blind hole ending 1 mm inside the shelf, as the primitive tool.
Run: freecadcmd build_parts/pd_loadcell_seat.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8pd_ext_b2a as ext  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {f"loadcell_seat_{x}": ["Seat", "ClampBolts", "CellBolts"] for x in "abc"}


def main():
    ext.install()
    p = L.params()
    g = lambda k: L.G(p, k)
    LS = pd.load_module("lift_stack")
    C = LS.C
    D = LS.dims(p)["D"]
    ls, lz, ss, sz = g("loadcell.seat_leg_s"), g("loadcell.seat_leg_z"), g("loadcell.seat_shelf_s"), g("loadcell.seat_shelf_z")
    lt, st = g("loadcell.seat_leg_t"), g("loadcell.seat_shelf_t")
    assert abs(ls[0] - ss[0]) < 1e-9 and abs(ls[1] - ss[1]) < 1e-9, "leg and shelf s ranges differ: one Pad along s no longer covers them"
    zl0, zs0, zs1 = lz[0] + D, sz[0] + D, sz[1] + D
    bs = g("loadcell.clamp_bolt_s")
    bz = [z + D for z in g("loadcell.clamp_bolt_z")]
    pb = pd.PartBuild("loadcell_seat", FEATS)
    pb.preflight({f"loadcell_seat_{x}": LS.build_seat(p, x) for x in "abc"})
    for x in "abc":
        sg = C.SIDE_SEAT[x]
        sh = g("loadcell.cell_shift")["abc".index(x)]
        tb = st[1] + sh                                                                   # shelf outboard edge |t|
        b = pb.body(f"loadcell_seat_{x}", pd.azimuth(C.COL[x]))
        sk = pb.sketch(b, "LProfile", "YZ", pd.off(0, 0, ls[0]))                           # sketch (t, z), normal +s
        pb.poly(sk, [(sg * lt[0], zl0), (sg * lt[1], zl0), (sg * lt[1], zs0), (sg * tb, zs0), (sg * tb, zs1), (sg * lt[0], zs1)], "p", ("t", "z"))
        pb.pad(b, sk, ls[1] - ls[0], "Seat")
        t_start = sg * (lt[0] - 1.0) if sg > 0 else sg * (lt[1] + 1.0)                    # primitive tool t from sg*29 to sg*51; XZ sketch normal is -t, so n = -t_start
        sk = pb.sketch(b, "ClampBoltCentres", "XZ", pd.off(0, 0, -t_start))
        for i, z in enumerate(bz):
            pb.circle(sk, bs, z, 6.8, f"c{i}")
        pb.hole(b, sk, 6.8, "ClampBolts", depth=(lt[1] + 1.0) - (lt[0] - 1.0))
        sk = pb.sketch(b, "CellBoltCentres", "XY", pd.off(0, 0, zs1))
        for i, s in enumerate((ss[1] - 12.0, ss[1] - 25.0)):
            pb.circle(sk, s, sg * (47.0 + sh), 6.6, f"e{i}")
        pb.hole(b, sk, 6.6, "CellBolts")
    pb.save()


pd.run(main)
