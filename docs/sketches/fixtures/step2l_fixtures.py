"""Controls registered at Step 2 block 2.L, L1 (The Engineer, research/sean/cr_scratch/step2_engineer_loadcell.md):
the load-cell provision gates of Design Note 48 (items (3), (4), addendum D3 A) as S2-8 (M6 tool access at both cell
ends), S2-9 (cable clear of the lift motor, coupling and anchor) and S2-10 (transmitter box on the base plate)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SK = HERE.parent
for p in (str(SK), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)


def _builders():
    import builders
    return builders


def s2_8_leg():
    """S2-8 B: seat leg widened outboard to s 248 to 285 (loadcell.seat_leg_s [248, 285]), drawn faithfully: the leg
    under the shelf covers the fixed-end M6 at s 279 (access column D10 below the shelf underside), every screw."""
    return _builders()._s2_ctx(values={"loadcell.seat_leg_s": [248, 285]})


def s2_9_drop():
    """S2-9 B: cable drop at s 205 (loadcell.cable_s 205), inboard of the cell outer end s 304: the route from the cell
    end runs back over the coupling sleeve and anchor block, every screw."""
    return _builders()._s2_ctx(values={"loadcell.cable_s": 205})


def s2_9_route():
    """S2-9 B2: the clearance branch. Cell planted inboard and near the screw (loadcell.s_out 220, loadcell.t_in 2,
    loadcell.t_out 32; drop line loadcell.cable_s 306 stays outboard of the cell end): the route from the cell end at
    mid-width t 17 runs over the coupling sleeve square, the lift motor and the anchor block, every screw."""
    return _builders()._s2_ctx(values={"loadcell.s_out": 220, "loadcell.t_in": 2, "loadcell.t_out": 32})


def s2_10_slot():
    """S2-10 B: box moved to x 70 to 150 (loadcell.box_xy [70, 150, -300, -270]), drawn faithfully: over the plate slot
    at (90, -289)."""
    return _builders()._s2_ctx(values={"loadcell.box_xy": [70, 150, -300, -270]})
