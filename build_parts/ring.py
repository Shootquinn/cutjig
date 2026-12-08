"""Step 8.6 drill ring (M-3: one flat 6061-T6 plate, profile-cut, drilled and tapped; nut housings VOID, the brass flange nut floats under the
plate on its three shoulder screws through ring.screw_pass_hole) and the three M8 link rods. Work order rows 17 and 31 (1.2, 6.2).
Placement from Quinn's 12.4 solids (ring z_S 1744.39 to 1756.39 at the start pose); jig frame, start pose. Run through step8_build.py."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8lib as L  # noqa: E402
import step8col as C  # noqa: E402

TOP_FOOT_ST = C.TOP_FOOT_ST
LOBE_THETA = (90.0, 210.0, 330.0)                 # pinion azimuths (link.angle)


def dims(p):
    g = lambda k: L.G(p, k)
    q = L.quinn("start")
    z0 = q["ring"]["bbox"][2]
    return {"z0": z0, "t": g("ring.thickness"), "r_base": g("ring.r_base"), "r_lobe": g("ring.lobe_r_out"), "lobe_hw": g("ring.lobe_half_width"),
            "bore": g("ring.clearance_bore") / 2.0, "rj": g("jackscrew.pitch_radius"), "pass": g("ring.screw_pass_hole"),
            "pcd": g("ring.nut_screw_pcd"), "tap5": g("ring.nut_screw_tap_drill"), "m5": g("ring.bracket_bolt_hole"),
            "link_r": g("link.radius"), "link_d": g("link.ring_hole_drill"), "link_th": g("link.angle"), "link_L": g("link.length"),
            "rod_d": g("link.rod_d"), "box_pts": g("ring.support_box_holes"), "box_d": g("ring.support_box_hole_d"),
            "cut_L": g("link.cut_length"), "nut": (g("jackscrew.nut_flange_od"), g("jackscrew.nut_flange_thickness"), g("jackscrew.nut_length"),
                                                   g("jackscrew.nut_body_od"))}


def nut_screw_points(d, x):
    """3 ISO 7379 d 5 / M4 shoulder screws on the Dold EBFM14x3 PCD 38 about the screw axis: one on the inboard radial, two at +-60 deg from the
    outboard radial (3 of the 6 flange holes; ring.nut_screw_pcd, O3)."""
    r = d["pcd"] / 2.0
    return [(d["rj"] + r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in (180.0, 60.0, -60.0)]


def build_ring(p):
    import Part
    d = dims(p)
    z0, z1 = d["z0"], d["z0"] + d["t"]
    plate = Part.makeCylinder(d["r_base"], d["t"], C.V(0, 0, z0))
    lobes = []
    for th in LOBE_THETA:
        b = C.box(d["r_base"] - 5.0, d["r_lobe"], -d["lobe_hw"], d["lobe_hw"], z0, z1)
        b.rotate(C.V(0, 0, 0), C.V(0, 0, 1), th)
        lobes.append(b)
    ring = C.fuse([plate] + lobes)
    tools = [Part.makeCylinder(d["bore"], d["t"] + 2, C.V(0, 0, z0 - 1))]
    holes = []
    for th in d["link_th"]:                                  # link M8 helical-coil insert, drilled through the 12 plate
        c = (d["link_r"] * math.cos(math.radians(th)), d["link_r"] * math.sin(math.radians(th)))
        tools.append(Part.makeCylinder(d["link_d"] / 2, d["t"] + 2, C.V(c[0], c[1], z0 - 1)))
    for x in "abc":
        loc = [C.zcyl(d["rj"], 0.0, d["pass"] / 2, z0 - 1, z1 + 1)]
        for s, t in nut_screw_points(d, x):
            loc.append(C.zcyl(s, t, d["tap5"] / 2, z0 - 1, z1 + 1))
        for s, t in TOP_FOOT_ST:
            for sg in (-1, 1):
                loc.append(C.zcyl(s, sg * t, d["m5"] / 2, z0 - 1, z1 + 1))
        for sh in loc:
            tools.append(C.place(sh, x))
    for th in LOBE_THETA:                                    # drive support box flange holes per lobe (ring.support_box_holes, lobe frame)
        for r, t in d["box_pts"]:
            sh = C.zcyl(r, t, d["box_d"] / 2, z0 - 1, z1 + 1)
            sh.rotate(C.V(0, 0, 0), C.V(0, 0, 1), th)
            tools.append(sh)
    return C.solid(C.cut(ring, tools))


def build_links(p):
    import Part
    d = dims(p)
    out = []
    for th in d["link_th"]:
        c = (d["link_r"] * math.cos(math.radians(th)), d["link_r"] * math.sin(math.radians(th)))
        z_top = d["z0"] + d["t"]                                   # rod top flush with the ring top (insert through the 12 plate)
        rod = Part.makeCylinder(d["rod_d"] / 2, d["cut_L"], C.V(c[0], c[1], z_top - d["cut_L"]))   # full stack, link.cut_length 791.5 (O4)
        out.append(("link_rod_%d" % int(round(th)), rod))
    return out


def export(p=None):
    p = p or L.params()
    d = dims(p)
    L.export_part("drill_ring", [("drill_ring", build_ring(p))], {
        "module": "build_parts/ring.py", "make": "flat 6061-T6 plate, profile-cut, drilled and tapped", "material": "aluminium", "moves": True,
        "features": ["plate 12, base r %.0f (r <= 235 at the rail azimuths 30 / 150 / 270), bore D%.0f, lobes at 90 / 210 / 330 to r %.0f, 80 wide"
                     % (d["r_base"], 2 * d["bore"], d["r_lobe"]),
                     "3 x link M8 helical-coil insert, drill D8.3 at r 150 (link.angle), insert from the underside",
                     "3 x jack-screw pass hole D29 at r 205 (30 / 150 / 270): the Dold EBFM14x3 flange nut (D48 x 12, body D28, L 35) floats under the plate on 3 shoulder screws",
                     "3 x 3 nut-flange M4 tapped (D3.3) through, PCD 38: inboard radial and +-60 from the outboard radial; ligament 2.5 to the pass hole",
                     "3 x 4 top-bracket M5 clearance D5.5 at s 198 / 214, |t| 47.35; washer plates on top",
                     "3 x 4 drive support-box M6 clearance D6.6 per lobe at ring.support_box_holes (working values, Design Note 60 D2)"]})
    L.export_part("link_rod", build_links(p), {
        "module": "build_parts/ring.py", "make": "bought M8 rod, cut", "material": "steel", "moves": True,
        "features": ["M8 class 4.6 zinc, drawn as D8 x 791.5 (link.cut_length: 12 in the ring + 742 span + 20 stabilizer + 17.5 below), r 150 at 90 / 210 / 330", "top: helical-coil insert in the ring underside, lock nut under the ring",
                     "bottom: through the stabilizer D9, spherical washer pair DIN 6319 C/D, nut and jam nut"]})



def build_nut(p, x, dz=0.0):
    """Declared Dold EBFM14x3 flange nut (not exported; renders and the stop-set check): flange under the ring, body up through the pass hole."""
    import Part
    d = dims(p)
    fo, ft, ln, bo = d["nut"]
    zf = d["z0"] - ft + dz
    nut = C.fuse([C.zcyl(d["rj"], 0.0, fo / 2, zf, zf + ft), C.zcyl(d["rj"], 0.0, bo / 2, zf + ft - 0.01, zf + ln)])
    nut = C.cut(nut, [C.zcyl(d["rj"], 0.0, 7.0, zf - 1, zf + ln + 1)])
    return C.place(nut, x)


if __name__ in ("__main__", "ring"):
    export()
