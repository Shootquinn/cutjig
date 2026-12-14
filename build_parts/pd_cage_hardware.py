"""Bought parts of the cage, Step 12.7 lane 3, as proxies (Part::Feature, no Body; step8pd.proxy_part), both `moves: true`:
  cage_block  6 x HIWIN HGH15CA on HGR15 at t -15 (catalogue H 28, H1 4.3, W 34, L 61.4; mounting face s 253, rail channel 15 wide), upper and lower per column;
  lift_nut    3 x ReliaBot RZ028 Tr10x8 brass flange nut (body D16, flange D32 x 4, L 19, 4 x D3.5 on PCD 24; 12.7 lane 7): flange in the D33 x 4 ring recess
              flush with the ring bottom, body up inside the ring to 1 under the ring top.
Start pose, jig frame. Run: freecadcmd build_parts/pd_cage_hardware.py. Sentinels STEP8_PD_OK (x2), CAGE_RECORD_OK (x2)."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import cage_common as K  # noqa: E402

pd, L, C = K.pd, K.L, K.C


def block(z0, tb):
    import Part
    W, H, H1, LL = 34.0, 28.0, 4.3, 61.4
    s0, s1 = 281.0 - H, 281.0 - H1
    b = Part.makeBox(s1 - s0, W, LL, pd.V(s0, tb - W / 2, z0))
    ch = Part.makeBox(s1 - 266.0 + 1.0, 15.6, LL + 2, pd.V(266.0, tb - 7.8, z0 - 1))
    return b.cut(ch).removeSplitter()


def nut(nd, ax, zb, x, seat_depth, bore_d):
    import Part
    s, t = ax
    phi = math.atan2(t, s)
    z0 = zb + seat_depth - nd["l2"]
    sh = Part.makeCylinder(nd["d4"] / 2, nd["l2"], pd.V(s, t, z0)).fuse(Part.makeCylinder(nd["d1"] / 2, nd["l1"], pd.V(s, t, z0)))
    sh = sh.cut(Part.makeCylinder(bore_d / 2, nd["l1"] + 2, pd.V(s, t, z0 - 1)))
    for k in range(nd["holes"]):
        a = phi + math.pi / nd["holes"] + k * 2 * math.pi / nd["holes"]       # 45 deg off the column radial (pd_stabilizer_ring taps on the same rule)
        sh = sh.cut(Part.makeCylinder(nd["d6"] / 2, nd["l2"] + 2, pd.V(s + nd["d5"] / 2 * math.cos(a), t + nd["d5"] / 2 * math.sin(a), z0 - 1)))
    return K.rot(sh.removeSplitter(), C.COL[x])


def main():
    p = L.params()
    H = K.heights(p)
    tb = K.J(p, "cage.carriage_t")
    blocks = [(f"cage_block_{k}_{x}", K.rot(block(H[k2][0], tb), C.COL[x])) for k, k2 in (("up", "up"), ("low", "lo")) for x in "abc"]
    pd.proxy_part("cage_block", blocks, "HIWIN HGH15CA catalogue envelope (H 28, H1 4.3, W 34, L 61.4), rail channel 15.6; jig2.cage")
    K.write_record("cage_block", [i for i, _ in blocks], {
        "module": "build_parts/pd_cage_hardware.py", "make": "bought", "material": "steel", "moves": True,
        "features": ["HIWIN HGH15CA block (on hand, 1 per carriage), envelope H 28 / H1 4.3 / W 34 / L 61.4, mounting face s 253, on HGR15 at t -15",
                     "upper: top z_S 1200.89 at start (1575.74 at top_stop); lower: bottom z_S 767.19 at start (267.19 at capture_end, raised 40 for the rail stop)"]})
    nd = K.J(p, "cage.nut_dims")
    ax = K.J(p, "drive.screw_axis_st")
    lb = K.J(p, "cage.ring_lobe")
    bd = K.J(p, "drive.screw_steps")[0][0]
    nuts = [(f"lift_nut_{x}", nut(nd, ax, H["zb"], x, lb["seat_depth"], bd)) for x in "abc"]
    pd.proxy_part("lift_nut", nuts, "ReliaBot RZ028 Tr10x8 brass flange nut, Quinn's listing drawing; jig2.cage.nut_dims")
    z0 = H["zb"] + lb["seat_depth"] - nd["l2"]
    K.write_record("lift_nut", [i for i, _ in nuts], {
        "module": "build_parts/pd_cage_hardware.py", "make": "bought: supplied with the RZ028-1000 screws (on hand)", "material": "brass", "moves": True,
        "features": ["ReliaBot RZ028 Tr10x8 brass flange nut: body D16, flange D32 x 4, L 19, 4 x D3.5 on PCD 24 (4 x M3 from below into the ring), bore drawn D10",
                     "flange in the ring recess z_S %.2f..%.2f at start (flush with the ring bottom), body top %.2f (1 under the ring top; the ring top lands on the top guide stop face 1377.25 at top_stop)" % (z0, z0 + nd["l2"], z0 + nd["l1"])]})


pd.run(main)
