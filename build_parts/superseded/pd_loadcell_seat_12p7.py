"""Load-cell seats a, b, c (12.7 lane 2): printed PLA corner bracket on the column +t face and outboard (s 341) face, z_S 286 to 336 (jig2.drive.seat_mount),
carrying the fixed end of the load cell on a shelf outboard of the column. Column frame.
Tree: Corner (Pad of the L outline: face plate s 281 to 341 t 30 to 38, flange s 341 to 349 t -24 to 38), Shelf (Pad z_S 394.39 to 414.39, 2 under the cell, lobed
outline from the corner to the fixed end, r 5 / 8 sketch arcs), Cell pad (Pad 2 under the cell fixed end, s 380 to 418), Gusset (8 thick diagonal web under the shelf
from the corner toward the fixed end, r 5 sketch arcs), Holes (Boolean: 4 x D6.6 along t through the face plate at s 296 / 326, z 298 / 324; 2 x D6.6 along s
through the flange at t -15 / 15, z 311; 2 x D6.6 through shelf and pad at s 391 / 404 t 110 with D11 x 8 counterbores from below for the cell M6), r 1 breaks.
FBD: the cell fixed-end force and moment go into the shelf, the gusset carries them to the corner, the corner grips two column faces on 6 T-nuts.
Run: STEP8_PD_REBUILD=1 freecadcmd build_parts/pd_loadcell_seat.py. Sentinels STEP8_PD_OK, DRIVE2_RECORD_OK."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import drive2 as D  # noqa: E402

pd = D.pd
IDS = [f"loadcell_seat_{x}" for x in "abc"]
L_OUT = [(281.0, 30.0), (341.0, 30.0), (341.0, -24.0), (349.0, -24.0), (349.0, 38.0), (281.0, 38.0)]
L_RAD = [D.EDGE, 0.0, D.EDGE, D.EDGE, 3.0, D.EDGE]
SHELF = [(341.0, 30.0), (372.0, 30.0), (420.0, 90.0), (420.0, 128.0), (378.0, 128.0), (341.0, 62.0)]
SHELF_RAD = [0.0, 5.0, 8.0, 5.0, 8.0, 5.0]
G0, GTH = (345.0, 34.0), 8.0


def gusset_offset(theta, z0):
    """XY-supported sketch turned upright: sketch x along the plan direction theta, sketch y = +z, normal (sin, -cos, 0); base shifted half the thickness back."""
    import FreeCAD as App
    c, s = math.cos(theta), math.sin(theta)
    m = App.Matrix(c, 0, s, 0, s, 0, -c, 0, 0, 1, 0, 0, 0, 0, 0, 1)
    n = D.V(s, -c, 0)
    base = D.V(G0[0], G0[1], z0) - n * (GTH / 2.0)
    pl = App.Placement(m)
    pl.Base = base
    return pl


def main():
    p = D.params()
    sm = D.g(p, "jig2.drive.seat_mount")
    lc = D.g(p, "jig2.drive.loadcell_st")
    z0, z1 = sm["z"]
    cz0 = lc["z"][0]
    sh1 = cz0 - 2.0
    sh0 = sh1 - 20.0
    tc = sum(lc["t"]) / 2.0
    fx = lc["fixed_holes_s"]
    pc = (fx[0] + fx[1]) / 2.0
    theta = math.atan2(tc - G0[1], pc - G0[0])
    ug = 70.0
    pb = D.new_build("loadcell_seat", IDS)
    insts = {}
    with D.B.dup_labels():
        for x in "abc":
            ins = D.Inst(pb, f"loadcell_seat_{x}")
            bd = ins.bd
            bd.pad("Corner", "CornerOutline", "XY", D.xy(z0), D.face(L_OUT, L_RAD), z1 - z0, "Face plate on the +t face and flange on the outboard face.")
            bd.pad("Shelf", "ShelfOutline", "XY", D.xy(sh0), D.face(SHELF, SHELF_RAD), sh1 - sh0, "Shelf from the column corner to the cell fixed end, 2 under the cell.")
            bd.pad("Cell pad", "CellPadOutline", "XY", D.xy(sh1), D.face([(380.0, 93.0), (418.0, 93.0), (418.0, 127.0), (380.0, 127.0)], [3.0] * 4), cz0 - sh1,
                   "Seat under the cell fixed end only: the gauge span stays free.")
            tri = D.face([(0.0, 0.0), (ug, sh0 + 0.5 - z0), (0.0, sh0 + 0.5 - z0)], [5.0, 0.0, 0.0])
            bd.pad("Gusset", "GussetProfile", "XY", gusset_offset(theta, z0 + 0.5), tri, GTH, "Diagonal web under the shelf, corner to the fixed end; r 5 arc at the toe.")
            tools, grp = [], []
            for s, z in sm["face_bolts_sz"]:
                grp.append([len(tools)])
                tools.append(D.tcyl(s, z, 6.6, 29.0, 38.01))
            for t, z in sm["outboard_bolts_tz"]:
                grp.append([len(tools)])
                tools.append(D.scyl(t, z, 6.6, 340.0, 349.01))
            for s in fx:
                grp.append([len(tools), len(tools) + 1])
                tools += [D.zcyl(s, tc, 6.6, sh0 - 1.0, cz0 + 1.0), D.zcyl(s, tc, 11.0, sh0 - 1.0, sh0 + 8.0)]
            bd.boolean("Holes", tools, groups=grp)
            ins.edge_z("Top break", z1, outline=True)
            insts[x] = ins
        D.finish(pb, insts, D.COL)
    D.write_record("loadcell_seat", {
        "module": "build_parts/pd_loadcell_seat.py", "make": "printed PLA", "material": "PLA",
        "print": "flange outer face (s 349) on the bed",
        "features": ["corner bracket z_S %.0f to %.0f: face plate s 281 to 341 on the +t face (4 x M6 x 16 into roll-in T-nuts, slots s 296 / 326, z 298 / 324), flange s 341 to 349 on the outboard face (2 x M6 x 16, slots t -15 / 15, z 311)" % (z0, z1),
                     "shelf z_S %.2f to %.2f, outboard to s 420, t 128; 2 mm pad under the cell fixed end s 380 to 418; cell M6 x 30 from below at s 391 / 404, D11 x 8 counterbores" % (sh0, sh1),
                     "8 thick diagonal gusset under the shelf from the corner toward the fixed end, r 5 toe arc; r 1 breaks on the top outlines"]}, IDS)


pd.run(main)
