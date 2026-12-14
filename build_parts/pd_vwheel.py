"""V-wheel stacks on the stabilizer ring, Detail 12.7 lane 5, bought proxies (Part::Feature, no Body; step8pd.proxy_part), `moves: true`, jig frame, start pose.
vwheel_a, vwheel_b, vwheel_c at the column azimuths 150 / 30 / 270 (jig2.vwheel.mount), axis parallel to the drill axis at r 108.0; each one solid:
  Creality-pattern POM V-wheel (OD 23.9, width 10.23, 2 x 625ZZ; V ridge profile jig2.vwheel.profile ASSUMED) on z_S 1008.39 .. 1018.62,
  eccentric spacer (hex 10 x 6 on the ring top, shank D7.12 x 2.5 in the ring D7.2 hole centred at t +0.75, bore 0.75 off: wheel axis on the column radial),
  ISO 4762 M5 x 45 (head on an ISO 7089 washer on the wheel top), ISO 7089 washer and ISO 10511 M5 nylock under the ring bottom.
The wheels ride the V groove of te_barrel_collar (build_parts/pd_te_barrel_collar.py): tip 0.1 off the groove bottom at mid throw; turn the spacer to preload.
Run: freecadcmd build_parts/pd_vwheel.py from the repo root. Sentinels STEP8_PD_OK, CAGE_RECORD_OK."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import cage_common as K  # noqa: E402

pd, L, C = K.pd, K.L, K.C


def wheel_solid(w, pr, z0):
    """Solid of revolution about the local z axis: hub r hub_r at the faces, 45 deg flanks to the tip r tip_r, tip flat; z0 = bottom face."""
    import Part
    h = w["width"] / 2
    zc = z0 + h
    tf = pr["tip_flat"] / 2
    zf = tf + pr["flank_depth"]
    pts = [(0, z0), (pr["hub_r"], z0), (pr["hub_r"], zc - zf), (pr["tip_r"], zc - tf), (pr["tip_r"], zc + tf), (pr["hub_r"], zc + zf), (pr["hub_r"], zc + h), (0, zc + h)]
    wire = Part.makePolygon([pd.V(r, 0, z) for r, z in pts] + [pd.V(0, 0, z0)])
    return Part.Face(wire).revolve(pd.V(), pd.V(0, 0, 1), 360.0)


def hex_z(af, z0, z1, rot=0.0):
    import Part
    rc = af / math.sqrt(3.0)
    pts = [pd.V(rc * math.cos(math.radians(rot + 60 * k)), rc * math.sin(math.radians(rot + 60 * k)), z0) for k in range(6)]
    return Part.Face(Part.makePolygon(pts + [pts[0]])).extrude(pd.V(0, 0, z1 - z0))


def stack(p, H):
    """One wheel stack in the column frame (s along x, t along y), wheel axis at (axis_r, 0)."""
    import Part
    w, pr, es = K.J(p, "vwheel.wheel"), K.J(p, "vwheel.profile"), K.J(p, "vwheel.ecc_spacer")
    m, bt = K.J(p, "vwheel.mount"), K.J(p, "vwheel.bolt")
    zb, zt = H["zb"], H["zt"]
    r = m["axis_r"]
    wz0, wz1 = m["wheel_z"]
    assert abs(wz0 - (zt + es["height"])) < 1e-6 and abs(wz1 - (wz0 + w["width"])) < 1e-6
    hd, hk = bt["head"]
    wd, wt = bt["washer"]
    naf, nh = bt["nut_hex"]
    parts = [wheel_solid(w, pr, wz0)]
    sp = hex_z(es["hex_af"], zt, wz0, 30.0).fuse(Part.makeCylinder(es["shank_d"] / 2, es["shank_l"], pd.V(0, 0, zt - es["shank_l"])))
    sp.translate(pd.V(0, es["e"], 0))
    parts.append(sp)
    parts.append(Part.makeCylinder(wd / 2, wt, pd.V(0, 0, wz1)))
    parts.append(Part.makeCylinder(hd / 2, hk, pd.V(0, 0, wz1 + wt)))
    z_end = zb - wt - nh - 1.77
    parts.append(Part.makeCylinder(2.5, zt - es["shank_l"] - z_end, pd.V(0, 0, z_end)))
    parts.append(Part.makeCylinder(wd / 2, wt, pd.V(0, 0, zb - wt)))
    parts.append(hex_z(naf, zb - wt - nh, zb - wt))
    sh = parts[0].fuse(parts[1:]).removeSplitter()
    sh.translate(pd.V(r, 0, 0))
    return sh


def main():
    p = L.params()
    H = K.heights(p)
    m = K.J(p, "vwheel.mount")
    az = dict(zip("abc", m["azimuths"]))
    assert all(abs(az[x] - C.COL[x]) < 1e-9 for x in "abc")
    st = stack(p, H)
    if len(st.Solids) != 1:
        raise RuntimeError(f"wheel stack solids {len(st.Solids)}")
    items = [(f"vwheel_{x}", K.rot(st, C.COL[x])) for x in "abc"]
    pd.proxy_part("vwheel", items, "OpenBuilds Solid V Wheel listing (OD 23.90, W 10.23, 2 x 625ZZ); profile and eccentric spacer ASSUMED; jig2.vwheel")
    K.write_record("vwheel", [i for i, _ in items], {
        "module": "build_parts/pd_vwheel.py", "make": "bought", "material": "POM", "moves": True,
        "features": ["Creality-pattern solid POM V-wheel OD 23.9 x 10.23 with 2 x 625ZZ, z_S 1008.39..1018.62 at start, axis r 108.0 at the column azimuth",
                     "eccentric spacer hex 10 x 6 on the ring top, shank D7.12 in the ring D7.2 hole (centre t +0.75), throw +-0.75 radial",
                     "ISO 4762 M5 x 45 + 2 x ISO 7089 5 + ISO 10511 M5 nylock under the ring",
                     "rides the te_barrel_collar V groove (bottom r 95.95, z_F -818.885 = z_S 1013.505 at start), tip gap 0.1 at mid throw"],
        "purchase": "3 x V-wheel kit (POM solid V-wheel, 2 x 625ZZ, precision shim) + 3 x eccentric spacer 6 mm + 3 x M5 x 45 SHCS + 6 x M5 washer + 3 x M5 nylock"})


pd.run(main)
