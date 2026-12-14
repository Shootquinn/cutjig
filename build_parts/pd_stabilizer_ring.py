"""Stabilizer ring, final plate design (Step 12.7 lane 14; lobes from lane 3, nut seat lane 7, V-wheel holes lane 5). 6061-T6 plate 20, jigsaw-cut outline,
drilled and tapped. Column frame (s radial, t tangential, z_S at the start pose); keys jig2.plates.stabilizer, jig2.plates.shop, jig2.cage.ring_lobe, jig2.cage.bracket,
jig2.cage.nut_dims, jig2.drive.screw_axis_st, jig2.vwheel.mount, link.socket_bolts.
Outline: annulus OD 330 / ID 200; per column a lobe: tongue s <= 253 over t -60..+30 (both carriage-bracket feet s 150..253, t -60..30 land on it in full), neck at
t >= 40 (10 off the column +t face) to the nut end r 30 about the screw axis s 311, t +70, outer edge t 100 (covers the top-guide stop face s 281..341, t 40..92);
per link azimuth (90 / 210 / 330) a socket pad s 120..178, t +-58 under the printed socket flange (s 125..175, t +-52). Every concave corner r 10 (a D20 relief hole
drilled before the jigsaw cut), every convex corner r 10. One lightening window per lobe, s 135..245, t 42..82, r 10 corners, between the bracket feet and the outer
edge (webs 18 to the outer edge, 12 to the foot edge, 23 at the neck post).
Holes: Tr10x8 brass nut D33 x 4 recess from below + D17 pass + 4 x M3 (D2.5 tap drill) through on PCD 24 at 45 deg off the radial; 6 x D5.5 carriage-bracket bolts
per column; 1 x D7.2 V-wheel spacer hole per column; 4 x D5.8 link-socket bolts per link azimuth.
One Body, identity placement. Feature tree: Plate (Pad of the outline, corners rounded r 10 in the sketch: 2D offset close / open, which also fills the 6 mm notch between each socket pad and the next lobe edge), Windows, NutSeats, NutPass,
NutTaps, BracketBolts, VWheelHoles, LinkHoles (Pockets of sketch circles / rounded windows).
Run: STEP8_PD_REBUILD=1 freecadcmd build_parts/pd_stabilizer_ring.py from the repo root. Sentinels STEP8_PD_OK, CAGE_RECORD_OK."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import cage_common as K  # noqa: E402  (sets STEP8_PD_DIR before step8pd loads)
import te_6a_common as T  # noqa: E402

pd, L, C = K.pd, K.L, K.C
PART = "stabilizer_ring"


def outline(p, d, lb, sp, ax):
    """2D outline face (sharp corners) in the jig frame at z 0, and the bore radius."""
    import Part
    tt = sp["tongue_t"]
    r = lb["nut_r"]
    s_ax, t_ax = ax
    assert abs((t_ax - r) - lb["t_neck"]) < 1e-9 and abs((t_ax + r) - lb["t_hi"]) < 1e-9
    poly = [(140.0, lb["t_lo"]), (lb["s_tongue"], lb["t_lo"]), (lb["s_tongue"], tt), (268.0, lb["t_neck"]), (s_ax, lb["t_neck"]), (s_ax, lb["t_hi"]), (120.0, lb["t_hi"])]
    lobe = Part.Face(Part.makePolygon([pd.V(a, b, 0) for a, b in poly + poly[:1]])).fuse(Part.Face(Part.Wire(Part.makeCircle(r, pd.V(s_ax, t_ax, 0))))).removeSplitter()
    pad = sp["socket_pad"]
    padf = Part.Face(Part.makePolygon([pd.V(a, b, 0) for a, b in [(pad["s"][0], -pad["hw"]), (pad["s"][1], -pad["hw"]), (pad["s"][1], pad["hw"]), (pad["s"][0], pad["hw"]), (pad["s"][0], -pad["hw"])]]))
    disc = Part.Face(Part.Wire(Part.makeCircle(sp["od"] / 2)))
    parts = [K.rot(lobe, C.COL[x]) for x in "abc"] + [K.rot(padf, th) for th in d["link_th"]]
    return K.union_face([disc] + parts)


def main():
    import FreeCAD as App
    import Part
    p = L.params()
    H = K.heights(p)
    d = H["d"]
    zb, zt, th = H["zb"], H["zt"], d["t"]
    lb = K.J(p, "cage.ring_lobe")
    nd = K.J(p, "cage.nut_dims")
    bk = K.J(p, "cage.bracket")
    ax = K.J(p, "drive.screw_axis_st")
    sp = K.J(p, "plates.stabilizer")
    shop = K.J(p, "plates.shop")
    vm = K.J(p, "vwheel.mount")
    vt = K.J(p, "vwheel.ecc_spacer")["e"]
    pb = pd.PartBuild(PART, {PART: []})
    if pb.path.is_file() and not pd.REBUILD:
        raise RuntimeError(f"{pb.path} exists; STEP8_PD_REBUILD=1 to replace")
    pb.doc = App.newDocument(PART)
    b = pb.body(PART)
    bd = T.Build(pb, b)

    sharp = outline(p, d, lb, sp, ax)
    corners = K.sharp_corners(sharp)
    face = K.round_face(sharp, shop["r_convex"], shop["r_concave"])
    ring = face.cut(Part.Face(Part.Wire(Part.makeCircle(sp["id"] / 2)))).Faces[0]
    bd.pad("Plate", "PlateOutline", "XY", pd.off(0, 0, zb), ring, th,
           "Stabilizer ring outline: annulus OD 330 / ID 200, three column lobes (tongue s <= 253 over t -60..30, neck t >= 40, nut end r 30 about s 311 t 70, outer edge t 100), "
           "three socket pads s 120..178 t +-58 (jig2.plates.stabilizer); every corner r 10 in the sketch (2D offset rounding, jig2.plates.shop).")
    top = pd.off(0, 0, zt + 0.5)
    w = sp["window"]
    wins = Part.makeCompound([K.rot(K.rounded_rect(w["s"][0], w["s"][1], w["t"][0], w["t"][1], w["r"]), C.COL[x]) for x in "abc"])
    bd.pocket("Windows", "WindowOutlines", "XY", top, wins, th + 1.0,
              "Lightening windows, one per lobe, s 135..245 t 42..82, r 10 corners (D20 relief holes at the corners, jigsaw between).")
    circ = lambda pts, r: Part.makeCompound([Part.Face(Part.Wire(Part.makeCircle(r, pd.V(x_, y_, 0)))) for x_, y_ in pts])
    nut = [C.to_world(x, *ax) for x in "abc"]
    bd.pocket("NutSeats", "NutSeatOutlines", "XY", pd.off(0, 0, zb + lb["seat_depth"]), circ(nut, lb["seat_d"] / 2), lb["seat_depth"] + 1.0,
              "Tr10x8 brass nut flange recess D33 x 4 from below (flange D32 x 4).")
    bd.pocket("NutPass", "NutPassCircles", "XY", top, circ(nut, lb["pass_d"] / 2), th + 1.0, "Nut body pass D17 (body D16).")
    phi = math.atan2(ax[1], ax[0])
    taps = []
    for x in "abc":
        for a in [phi + math.pi / nd["holes"] + k * 2 * math.pi / nd["holes"] for k in range(nd["holes"])]:      # 45 deg off the radial, as the nut proxy
            taps.append(C.to_world(x, ax[0] + nd["d5"] / 2 * math.cos(a), ax[1] + nd["d5"] / 2 * math.sin(a)))
    bd.pocket("NutTaps", "NutTapCircles", "XY", top, circ(taps, lb["tap_d"] / 2), th + 1.0, "4 x M3 tap drill D2.5 through on PCD 24 per nut.")
    bolts = [C.to_world(x, s, t_) for x in "abc" for s in bk["bolts_s"] for t_ in bk["bolts_t"]]
    bd.pocket("BracketBolts", "BracketBoltCircles", "XY", top, circ(bolts, bk["bolt_d"] / 2), th + 1.0, "6 x D5.5 per column, M5 x 55 through both bracket feet.")
    vw = [C.to_world(x, vm["axis_r"], vt) for x in "abc"]
    bd.pocket("VWheelHoles", "VWheelCircles", "XY", top, circ(vw, vm["ring_hole_d"] / 2), th + 1.0, "D7.2 eccentric-spacer shank holes.")
    link = [C.to_world_xy(t_, s, tt) for t_ in d["link_th"] for s, tt in C.LINK_BOLT_ST]
    bd.pocket("LinkHoles", "LinkCircles", "XY", top, circ(link, d["sock_d"] / 2), th + 1.0, "4 x D5.8 link-socket bolts per link azimuth (M5 into the socket inserts).")

    T.finish(pb, PART, bd)
    stats = K.plate_cut_stats(bd.ref, shop["blank_margin"])
    K.write_record(PART, [PART], {
        "module": "build_parts/pd_stabilizer_ring.py", "make": "jigsaw-cut 6061-T6 plate 20, drilled and tapped (output/plates/stabilizer_ring_template)", "material": "aluminium", "moves": True,
        "features": [
            "annulus OD 330 / ID 200 x 20; per column a lobe (jig2.cage.ring_lobe, jig2.plates.stabilizer): tongue s <= 253 over t -60..+30 under both carriage-bracket feet, neck t >= 40, nut end r 30 about s 311 t +70, outer edge t 100",
            "socket pad s 120..178, t +-58 at 90 / 210 / 330 under each lower link-socket flange",
            "all concave corners r 10 (D20 relief holes), all convex corners r 10; one lightening window per lobe s 135..245, t 42..82, r 10",
            "Tr10x8 brass nut recess D33 x 4 from below, pass D17, 4 x M3 tapped (D2.5) through on PCD 24 at 45 deg off the radial; the ring top lands on the top guide at top_stop",
            "6 x D5.5 carriage-bracket bolts per column at s 170 / 200 / 230, t -40 / +10 (M5 x 55 through both feet)",
            "3 x D7.2 V-wheel spacer holes at r 108.0, t +0.75; 3 x 4 D5.8 link-socket bolts at the socket pattern r 150"],
        "record": {"lobe": lb, "nut": nd, "screw_axis_st": ax, "plate_z": [zb, zt], "vwheel_holes": {"d": vm["ring_hole_d"], "s": vm["axis_r"], "t": vt},
                   "plate": sp, "shop": shop, "sharp_corners": len(corners), "cut": stats}})


pd.run(main)
