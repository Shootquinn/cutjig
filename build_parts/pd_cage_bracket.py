"""Carriage brackets, Step 12.7 lane 3 (cage): per column a standing (upper) and a hanging (lower) printed PLA bracket on the stabilizer-ring tongue, each
carrying one HGH15CA on the rail line t -15 (jig2.cage). Column frame (s radial, t tangential, z_S at the start pose); keys jig2.cage.bracket.
  upper: foot 12 on the ring top, flange 10 on the block face s 243..253 up to the block top (1575.74 at top_stop), side webs t -60..-50 and +20..+30,
         centre rib t -19..-11 stopping 20 under the block (hex-key path to the 4 x M4 block bolts), 40 x 40 x 3 washer-plate pocket.
  lower: the same hung under the ring, block bottom 267.19 at capture_end (raised 40, 12.7 E lane 4); the flange bottom is the landing face on the rail stop (jig2.stop.land_z).
Both feet clamp the tongue with 6 x M5 x 55 through bolts (one bolt per hole carries both feet). r 5 junction fillets (foot-flange, web and rib roots; OCC carries them up the web-flange corners),
r 1 edge breaks on the outer t faces, r 10 arcs on the web tips. Build in the column frame, Body.Placement = column azimuth at the end.
Print: foot on the bed (lower flipped), at most 103 x 90 x 215.2. Run: STEP8_PD_REBUILD=1 freecadcmd build_parts/pd_cage_bracket.py."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import cage_common as K  # noqa: E402
import te_6a_common as T  # noqa: E402

pd, L, C = K.pd, K.L, K.C
PART = "cage_bracket"
S_FL = 243.0          # flange inner face; outer face = HGH15CA mounting face s 253 (rail s 266..281, block H 28)


def build(pb, iid, kind, H, bk, p):
    import Part
    b = pb.body(iid)
    bd = T.Build(pb, b)
    tlo, thi, ft, fl, wb = bk["t_lo"], bk["t_hi"], bk["foot"], bk["flange"], bk["web"]
    s_in, tip = bk["s_in"], bk["web_tip_s"]
    up = kind == "up"
    if up:
        zf0, zf1 = H["zt"], H["zt"] + ft           # foot
        zb0, zb1 = H["up"]                          # block
        zfl = (H["zt"], zb1)                        # flange z span
        face_z = zf1
        web = [(s_in, zf0), (S_FL + 0.5, zf0), (S_FL + 0.5, zb1), (tip, zb1), (s_in, zf1 + 40.0)]
        rib = [(160.0, zf0), (S_FL + 0.5, zf0), (S_FL + 0.5, zb0 - 20.0)]
    else:
        zf0, zf1 = H["zb"] - ft, H["zb"]
        zb0, zb1 = H["lo"]
        zfl = (zb0, H["zb"])
        face_z = zf0
        web = [(s_in, zf1), (s_in, zf0 - 40.0), (tip, zb0), (S_FL + 0.5, zb0), (S_FL + 0.5, zf1)]
        rib = [(160.0, zf1), (S_FL + 0.5, zb1 + 20.0), (S_FL + 0.5, zf1)]
    zc = (zb0 + zb1) / 2.0
    rect = lambda u0, u1, v0, v1: Part.Face(Part.makePolygon([pd.V(u0, v0, 0), pd.V(u1, v0, 0), pd.V(u1, v1, 0), pd.V(u0, v1, 0), pd.V(u0, v0, 0)]))
    bd.pad("Foot", "FootOutline", "XY", pd.off(0, 0, zf0), rect(s_in, S_FL + 10.0, tlo, thi), ft, "Foot on the ring tongue (s, t).")
    bd.pad("Flange", "FlangeOutline", "YZ", pd.off(0, 0, S_FL), rect(tlo, thi, zfl[0], zfl[1]), fl, "Flange on the HGH15CA face (t, z).")
    rw = [10.0 if (pt[0] == tip or (pt[0] == s_in and abs(pt[1] - (zf1 + 40.0 if up else zf0 - 40.0)) < 1e-6)) else 0.0 for pt in web]
    wf = Part.Face(T.fillet_wire_xy(web, rw))
    bd.pad("WebLow", "WebLowProfile", "XZ", pd.off(0, 0, -(tlo + wb)), wf, wb, "Side web (s, z), t -60..-50.")
    bd.pad("WebHigh", "WebHighProfile", "XZ", pd.off(0, 0, -thi), wf, wb, "Side web (s, z), t +20..+30.")
    r0, r1 = bk["rib"]
    bd.pad("Rib", "RibProfile", "XZ", pd.off(0, 0, -r1), Part.Face(Part.makePolygon([pd.V(u, v, 0) for u, v in rib + rib[:1]])), r1 - r0,
           "Centre rib (s, z), stops 20 short of the block (hex-key path).")
    tset = (tlo + wb, thi - wb, r0, r1)
    on_t = lambda y: any(abs(y - t_) < 1e-3 for t_ in tset)
    flat = lambda e, a: getattr(e.BoundBox, a) < 1e-3
    bd.fillet("FootFlangeFillet", 5.0, lambda e: flat(e, "XLength") and flat(e, "ZLength") and e.BoundBox.YLength > 1.0
              and abs(e.BoundBox.XMin - S_FL) < 1e-3 and abs(e.BoundBox.ZMin - face_z) < 1e-3)
    bd.fillet("WebFootFillets", 5.0, lambda e: flat(e, "YLength") and flat(e, "ZLength") and e.BoundBox.XLength > 1.0
              and abs(e.BoundBox.ZMin - face_z) < 1e-3 and on_t(e.BoundBox.YMin))
    bd.fillet("EdgeBreaks", 1.0, lambda e: flat(e, "YLength") and (abs(e.BoundBox.YMin - tlo) < 1e-3 or abs(e.BoundBox.YMin - thi) < 1e-3))
    wp = L.G(p, "bottom_bracket.washer_plate")
    tb = K.J(p, "cage.carriage_t")
    bd.pocket("WasherSlot", "WasherSlotOutline", "YZ", pd.off(0, 0, S_FL + wp[0]), rect(tb - wp[1] / 2, tb + wp[1] / 2, zc - wp[2] / 2, zc + wp[2] / 2), wp[0] + 1.0,
              "Steel washer plate 40 x 40 x 3 under the M4 heads.")
    bp = L.G(p, "guide.block_bolt_pattern")[0]
    hd = L.G(p, "guide.block_bolt_hole")
    bd.boolean("BlockHoles", [Part.makeCylinder(hd / 2, 16.0, pd.V(S_FL - 3.0, tb + a * bp / 2, zc + c * bp / 2), pd.V(1, 0, 0)) for a in (-1, 1) for c in (-1, 1)])
    bd.boolean("BoltHoles", [Part.makeCylinder(bk["bolt_d"] / 2, ft + 2.0, pd.V(s, t_, zf0 - 1.0)) for s in bk["bolts_s"] for t_ in bk["bolts_t"]])
    return b, bd


def main():
    import FreeCAD as App
    p = L.params()
    H = K.heights(p)
    bk = K.J(p, "cage.bracket")
    ids = {f"cage_bracket_{k}_{x}": (k, x) for k in ("up", "low") for x in "abc"}
    pb = pd.PartBuild(PART, {i: [] for i in ids})
    if pb.path.is_file() and not pd.REBUILD:
        raise RuntimeError(f"{pb.path} exists; STEP8_PD_REBUILD=1 to replace")
    pb.doc = App.newDocument(PART)
    for iid, (k, x) in ids.items():
        b, bd = build(pb, iid, k, H, bk, p)
        b.Placement = pd.azimuth(C.COL[x])
        pb.features[iid] = list(bd.feats)
        pb.refs[iid] = K.rot(bd.ref, C.COL[x])
    pb.doc.recompute()
    pb.save()
    pp = {i: [[[0, 0, 1], -C.COL[x]]] + ([[[1, 0, 0], 180.0]] if k == "low" else []) for i, (k, x) in ids.items()}
    K.write_record(PART, list(ids), {
        "module": "build_parts/pd_cage_bracket.py", "make": "printed PLA", "material": "printed", "moves": True, "print_placement": pp,
        "features": [
            "upper (standing) bracket per column: foot 12 on the ring tongue, flange 10 on the HGH15CA face s 243..253 up to the block top (z_S 1200.89 at start, 1575.74 at top_stop)",
            "lower (hanging) bracket per column: foot 12 under the tongue, flange down to the block bottom (z_S 767.19 at start, 267.19 at capture_end); flange bottom lands on the rail stop boss at capture_end",
            "two side webs 10 (t -60..-50, +20..+30) and a centre rib t -19..-11 that stops 20 short of the block; r 5 root fillets, r 10 web-tip arcs, r 1 edge breaks on the t faces",
            "4 x D4.5 on 26 x 26 for the M4 x 16 block bolts, 40 x 40 x 3 steel washer-plate pocket; 6 x D5.5 for M5 x 55 through bolts that clamp both feet on the tongue",
            "print: foot on the bed (lower flipped); upper 103 x 90 x 198.5, lower 103 x 90 x 215.2"],
        "record": {"bracket": bk, "upper_block_z_start": list(H["up"]), "lower_block_z_start": list(H["lo"])}})


pd.run(main)
