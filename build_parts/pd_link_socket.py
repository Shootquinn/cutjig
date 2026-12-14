"""Printed PLA double sockets for the 3/4 in PVC link pipes (Detail 12.7 lane 6): six instances, top (on the drill ring underside) and bot (on the stabilizer
ring top) at each link azimuth 90 / 210 / 330. Built in the link frame (s radial = x, t = y, z_S at the start pose), Body.Placement = link azimuth at the end.
Keys jig2.stand.link_socket and link.*; bolt pattern step8col.LINK_BOLT_ST unchanged (the ring holes stay).
Tree: Flange (Pad, 12 on the ring face: barrel stadium + 6 united with the r 8 lug plate s 127..155, |t| 52; Lug fillets r 5 at the concave corners), Barrel (Pad, stadium r 19 round the two bores, full socket height),
Bores (Pocket 2 x D26.97 x 35 from the open face), InsertHoles (Pocket 4 x D6.4 x 8 from the ring face, M5 heat-set), Junction (Fillet r 4, barrel on the
flange), Open face breaks / Flange breaks (Fillet r 1; the bore rims get the r 1 as a pipe lead-in).
Print: ring face on the bed, bores vertical (top sockets flipped). Run: STEP8_PD_REBUILD=1 freecadcmd build_parts/pd_link_socket.py (sentinels STEP8_PD_OK, DRIVE2_RECORD_OK)."""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import drive2 as D  # noqa: E402

pd, C6 = D.pd, D.C6
AZ = (90, 210, 330)
IDS = [f"link_socket_{a}_{e}" for a in AZ for e in ("top", "bot")]
INSERT_DEPTH = 8.0


def stadium(s_c, t_c, r):
    """Two half circles r about (s_c, +-t_c) joined by lines at s_c +- r."""
    import Part
    V = pd.V
    e = [Part.Arc(V(s_c - r, t_c, 0), V(s_c, t_c + r, 0), V(s_c + r, t_c, 0)).toShape(), Part.LineSegment(V(s_c + r, t_c, 0), V(s_c + r, -t_c, 0)).toShape(),
         Part.Arc(V(s_c + r, -t_c, 0), V(s_c, -t_c - r, 0), V(s_c - r, -t_c, 0)).toShape(), Part.LineSegment(V(s_c - r, -t_c, 0), V(s_c - r, t_c, 0)).toShape()]
    return Part.Face(Part.Wire(e))


def build(pb, iid, a, e, d, ls):
    import Part
    import step8col as COLS
    ins = D.Inst(pb, iid)
    bd = ins.bd
    s0, s1 = ls["flange_s"]
    tw, fh, fr, br = ls["flange_t"], ls["flange_h"], ls["flange_r"], ls["barrel_r"]
    h, depth, bore, r, pitch = d["h"], d["depth"], d["bore"], d["r"], d["pitch"]
    if e == "bot":
        z0, z1 = d["z_stab"], d["z_stab"] + h
        zf0, zring, zopen, zj = z0, z0, z1, z0 + fh
    else:
        z1, z0 = d["z_ring"], d["z_ring"] - h
        zf0, zring, zopen, zj = z1 - fh, z1, z0, z1 - fh
    lug = Part.Face(C6.fillet_wire_xy([(s0, -tw), (s1, -tw), (s1, tw), (s0, tw)], [fr] * 4))
    blk = lug.extrude(pd.V(0, 0, 1)).fuse(stadium(r, pitch / 2.0, br + ls["flange_margin"]).extrude(pd.V(0, 0, 1))).removeSplitter()
    plate = [f for f in blk.Faces if f.BoundBox.ZLength < 1e-6 and f.BoundBox.ZMax < 1e-6][0]
    bd.pad("Flange", "FlangeOutline", "XY", D.xy(zf0), plate, fh, "Flange on the ring face (s, t): barrel stadium + 6 with the r 8 lug plate, carries the 4 heat-set inserts.")
    bd.pad("Barrel", "BarrelOutline", "XY", D.xy(z0), stadium(r, pitch / 2.0, br), h, "Barrel: stadium r 19 round the two bores (5.5 wall).")
    bores = D.circles([(r, -pitch / 2.0, bore), (r, pitch / 2.0, bore)])
    if e == "bot":
        bd.pocket("Bores", "BoreCircles", "XY", D.xy(z1), bores, depth, "2 x D26.97 bores 35 deep from the open face (slip fit on the 26.67 pipe).")
        bd.pocket("InsertHoles", "InsertCentres", "XY", D.xy(z0 + INSERT_DEPTH), D.circles([(s, t, d["bolts"][2]) for s, t in COLS.LINK_BOLT_ST]), INSERT_DEPTH,
                  "4 x D6.4 M5 heat-set insert bores, 8 deep from the ring face.")
    else:
        bd.pocket("Bores", "BoreCircles", "XY", D.xy(z0 + depth), bores, depth, "2 x D26.97 bores 35 deep from the open face (slip fit on the 26.67 pipe).")
        bd.pocket("InsertHoles", "InsertCentres", "XY", D.xy(z1), D.circles([(s, t, d["bolts"][2]) for s, t in COLS.LINK_BOLT_ST]), INSERT_DEPTH,
                  "4 x D6.4 M5 heat-set insert bores, 8 deep from the ring face.")
    zl = lambda ed, z: ed.BoundBox.ZLength < 1e-3 and abs(ed.BoundBox.ZMin - z) < 1e-3

    def on_barrel(ed):
        m = ed.valueAt((ed.FirstParameter + ed.LastParameter) / 2.0)
        tc = max(-pitch / 2.0, min(pitch / 2.0, m.y))
        return abs(math.hypot(m.x - r, m.y - tc) - br) < 1e-3
    rr = br + ls["flange_margin"]
    vert = lambda ed: (ed.BoundBox.XLength < 1e-3 and ed.BoundBox.YLength < 1e-3 and abs(ed.BoundBox.YMin) > 40.0
                       and abs(math.hypot(ed.BoundBox.XMin - r, abs(ed.BoundBox.YMin) - pitch / 2.0) - rr) < 1e-3)
    bd.fillet("Lug fillets", 5.0, vert)
    bd.fillet("Junction", 4.0, lambda ed: zl(ed, zj) and on_barrel(ed))
    bd.fillet("Open face breaks", 1.0, lambda ed: zl(ed, zopen))
    bd.ref = pd._baked(bd.b.Tip.Shape).copy()           # reference = the checked tip (the fused OCCT reference refuses the r 1 group the Body takes)
    bd.fillet("Flange breaks", 1.0, lambda ed: zl(ed, zj) and not on_barrel(ed) and ed.BoundBox.XMin > s0 - 1e-3 - 1.0 and not ed.isClosed())
    return ins


def main():
    p = D.params()
    LK = pd.load_module("link")
    d = LK.dims(p)
    ls = D.g(p, "jig2.stand.link_socket")
    pb = D.new_build("link_socket", IDS)
    insts = {}
    with D.B.dup_labels():
        for a in AZ:
            for e in ("top", "bot"):
                iid = f"link_socket_{a}_{e}"
                insts[iid] = build(pb, iid, a, e, d, ls)
        D.finish(pb, insts, {f"link_socket_{a}_{e}": float(a) for a in AZ for e in ("top", "bot")})
    old = json.loads((pd.PART_DIR / "link_socket.json").read_text(encoding="utf-8"))
    D.write_record("link_socket", {
        "module": "build_parts/pd_link_socket.py", "make": "printed PLA double socket, one per position per end (DN 63 (d)); 6 off", "material": "printed", "moves": True,
        "print": "ring face on the bed, bores vertical (top sockets flipped), 50 x 104 x 45",
        "print_placement": old.get("print_placement", {}),
        "features": ["barrel: stadium r 19 round two D%.2f bores 35 deep (10 floor), 45 tall; flange 12 on the ring face: barrel stadium + 6 with lugs s 127..155, |t| 52, r 8 corners" % d["bore"],
                     "4 x D%.1f M5 heat-set insert holes 8 deep from the ring face at the unchanged ring bolt pattern (s 137.5 / 146.5, t +-44)" % d["bolts"][2],
                     "r 4 barrel-flange junction, r 5 lug fillets, r 1 edge breaks (open face, bore rims, flange top)", "M5 cross pin through socket and pipe at fit-up"]}, IDS)


pd.run(main)
