"""Top guides a, b, c as PartDesign Bodies (Step 8.75 B3b): guide cap on the tower head, machined 6061. Column frame (s radial, t tangential), Body.Placement =
column azimuth; the screw axis is at s = jackscrew.pitch_radius, t = 0.
Tree: Pad Block (6-vertex plan outline s 180 to 281, t -20.8 to 25 / 30, from the stop face z_S 1902.55 to the guide top); Hole BearingBore (D18 = stop_plate_bore, through);
Pocket BearingSeat (D26 x 8 for the 6000-2RS, mid-plane jackscrew.guide_bearing_z); Pocket BearingRelief (D28 from the seat top to the cap top); Hole CapBolts (4 x D6.6 at
s 255 / 276, t +-15, through); Hole SwitchTaps (2 x D2.1 along t, 8 deep from the switch face t = -20.8, s 191 / 202); Pocket SawCut_<wall> (the layout-envelope clip of
lift_stack.env_clip: one Pocket per world wall that removes material, rotated rectangle about the screw axis; the walls are leg b's (xmin ymax at azimuth 30) in the column frame on all three legs, DN 63 (z)).
No Boolean tool shapes. Run: freecadcmd build_parts/pd_top_guide.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8pd_ext_b3b as ext  # noqa: E402
import step8lib as L  # noqa: E402

# literals of lift_stack.build_top_guide
S0, S1, S_STEP = 180.0, 281.0, 226.0        # cap s range; the wide part (t to 30) starts at s 226
T_SW, T_WIDE = 20.8, 30.0                   # switch-side |t| (suite W3 envelope); |t| over the head
TAP_S, TAP_D, TAP_DEPTH, TAP_Z = (191.0, 202.0), 2.1, 8.0, 1908.0
MARGIN = 0.0                                # env_clip margin inside Quinn's boxes (0.0 since Loftsman F-1)
OVER = 1.0                                  # sketch overshoot of the saw-cut pockets (mm)


def clip_box(LS, p, d, x):
    """World clip box of lift_stack.env_clip (same arithmetic): [xmin, ymin, zmin, xmax, ymax, zmax] with the margin (0.0) applied."""
    import math
    q, dr = d["q"], L.G(p, "frame_upper.radius") - 290.0
    ids = [f"guide_{x}", f"bracket_guide_{x}", f"stop_sleeve_{x}", f"home_switch_{x}"]
    bb = [min(q[i]["bbox"][k] for i in ids) for k in range(3)] + [max(q[i]["bbox"][k] for i in ids) for k in range(3, 6)]
    c, s_ = math.cos(math.radians(LS.C.COL[x])), math.sin(math.radians(LS.C.COL[x]))
    bb = [bb[0] - dr * max(-c, 0.0), bb[1] - dr * max(-s_, 0.0), bb[2], bb[3] + dr * max(c, 0.0), bb[4] + dr * max(s_, 0.0), bb[5]]
    return [bb[0] + MARGIN, bb[1] + MARGIN, bb[2], bb[3] - MARGIN, bb[4] - MARGIN, bb[5]]


def main():
    p = L.params()
    g = lambda k: L.G(p, k)
    LS = pd.load_module("lift_stack")
    d = LS.dims(p)
    rj = d["rj"]
    gz1 = d["q"]["guide_a"]["bbox"][5] + d["pdz"]
    sz0 = g("top_guide.stop_face_z") + d["D"]
    zb = g("jackscrew.guide_bearing_z") + d["D"]
    bw, bod = g("jackscrew.guide_bearing_width"), g("jackscrew.guide_bearing_od")
    hs = g("top_guide.switch_tab")[1]
    cb = g("tower.cap_bolts")
    import tower_cfg as TC
    assert all(LS.C.SIDE_SWITCH[x] < 0 for x in "abc"), "the switch tap sketch and the outline assume the switch face at t = -20.8 on every column"
    outline = [(S0, -T_SW), (S1, -T_SW), (S1, T_WIDE), (S_STEP, T_WIDE), (S_STEP, hs), (S0, hs)]
    walls = {x: ext.saw_walls(LS.C.COL["b"], (rj, 0.0), clip_box(LS, p, d, "b"), outline) for x in "abc"}      # DN 63 (z): every leg carries leg b's saw cuts
    feats = {f"top_guide_{x}": ["Block", "BearingBore", "BearingSeat", "BearingRelief", "CapBolts", "SwitchTaps"] + ["SawCut_" + w[0] for w in walls[x]] for x in "abc"}
    pb = pd.PartBuild("top_guide", feats)
    pb.preflight({f"top_guide_{x}": LS.build_top_guide(p, x) for x in "abc"})
    for x in "abc":
        b = pb.body(f"top_guide_{x}", pd.azimuth(LS.C.COL[x]))
        sk = pb.sketch(b, "BlockOutline", "XY", pd.off(0, 0, sz0))
        pb.poly(sk, outline, "p", ("s", "t"))
        pb.pad(b, sk, gz1 - sz0, "Block")
        sk = pb.sketch(b, "BoreCentre", "XY", pd.off(0, 0, gz1))
        pb.circle(sk, rj, 0.0, g("jackscrew.stop_plate_bore"), "bore")
        pb.hole(b, sk, g("jackscrew.stop_plate_bore"), "BearingBore")
        sk = pb.sketch(b, "SeatCircle", "XY", pd.off(0, 0, zb + bw / 2))
        pb.circle(sk, rj, 0.0, bod, "seat")
        pb.pocket(b, sk, bw, "BearingSeat")
        sk = pb.sketch(b, "ReliefCircle", "XY", pd.off(0, 0, gz1))
        pb.circle(sk, rj, 0.0, bod + 2.0, "relief")
        pb.pocket(b, sk, gz1 - (zb + bw / 2), "BearingRelief")
        sk = pb.sketch(b, "CapBoltCentres", "XY", pd.off(0, 0, gz1))
        for i, (s, t) in enumerate((s, t) for s in TC.CAP_S for t in (-TC.CAP_T, TC.CAP_T)):
            pb.circle(sk, s, t, cb[1], f"cap{i}")
        pb.hole(b, sk, cb[1], "CapBolts")
        sk = pb.sketch(b, "SwitchTapCentres", "XZ", pd.off(0, 0, T_SW))              # XZ sketch normal is -t: n = +20.8 is the plane t = -20.8, holes cut toward +t
        for i, s in enumerate(TAP_S):
            pb.circle(sk, s, TAP_Z + d["pdz"], TAP_D, f"tap{i}")
        pb.hole(b, sk, TAP_D, "SwitchTaps", depth=TAP_DEPTH)
        for name, spin, dist in walls[x]:
            ext.saw_cut(pb, pd, b, name, (rj, 0.0), spin, dist, gz1 + OVER, (gz1 - sz0) + 2 * OVER)
    pb.save()


pd.run(main)
