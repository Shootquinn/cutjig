"""Step 8.6.3 tower (Design Note 63 (a), (e)): printed CF-PC socket and tower on each column top, 299.0 tall from the skirt bottom to the stop face (skirt 17.5 +
body 281.50, tower.height_total, under printed.envelope_max 300). U skirt on the column (side and outer walls, open inboard), body 60 x 60 with the inboard face flush with the column face so the
rails run on, head extending inboard to s 240 for the guide cap, ring-level wings for the tie arcs, two M8 tie-down rod bores (cell bores s 326, t +-15), 8 rail inserts, 4 cap inserts.
Column frame (step8col), z_S. Run through step8_build.py (STEP8_PARTS=tower)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8lib as L  # noqa: E402
import step8col as C  # noqa: E402

import tower_cfg as _TC
CAP_S = _TC.CAP_S
CAP_T = _TC.CAP_T
INSERT_DEPTH = 12.0
GAP = 0.2


def dims(p):
    g = lambda k: L.G(p, k)
    D = g("jig.datum_a_above_floor")
    R, hw = g("frame_upper.radius"), g("profile.width") / 2.0
    sk, sw = g("tower.skirt")
    ztop = g("frame_upper.column_top_z") + D
    return {"D": D, "R": R, "hw": hw, "s0": R - hw, "s1": R + hw, "sk": sk, "sw": sw, "zc": ztop, "zb": ztop - sk, "zt": g("top_guide.stop_face_z") + D,
            "head": g("tower.head"), "wing": g("tower.wing"), "ins": g("tower.insert_hole"), "cap": g("tower.cap_bolts"), "rod": g("tower.rod"),
            "lap": g("frame_upper.tie_lap"), "ring_t": g("frame_upper.tie_ring_thickness"), "pitch": g("guide.rail_bolt_pitch"), "end": g("guide.rail_bolt_end"),
            "rail_z0": g("guide.rail_z")[0] + D, "lift_z0": g("guide.lift_rail_z")[0] + D,       # per rail (Step 8.75 S-4, DN 63 (o))
            "rails_t": (g("guide.lift_rail_t"), g("guide.stab_rail_t")), "n": 20, "skb": g("tower.skirt_bolts"), "lapins": g("tower.lap_insert_hole"),
            "rail_top": max(g("guide.rail_z")[1], g("guide.lift_rail_z")[1]) + D}


def build_tower(p, x):
    d = dims(p)
    s0, s1, hw, zb, zc, zt = d["s0"], d["s1"], d["hw"], d["zb"], d["zc"], d["zt"]
    wo = hw + d["sw"]                                           # skirt outside half width 44
    s_head, h_head = d["head"]
    z_ch = d["rail_top"] + 0.6                                  # chamfer starts just above the rail top
    prof = [(s0, zc), (s1, zc), (s1, zt), (s_head, zt), (s0, z_ch)]
    import Part
    pts = [C.V(a, -hw, b) for a, b in prof]
    face = Part.Face(Part.makePolygon(pts + [pts[0]]))
    body = face.extrude(C.V(0, 2 * hw, 0))                      # (s, z) polygon swept along t
    base = C.box(s0, s1 + d["sw"], -wo, wo, zb, zc)
    cav = C.box(s0 - 1, s1, -hw - GAP, hw + GAP, zb - 1, zc)
    base = C.cut(base, [cav])
    buttress = C.box(s1, s1 + d["sw"], -wo, wo, zc - 0.5, zc + 40.0)
    parts = [body, base, buttress]
    w0, w1 = d["wing"]
    tl, tt, hd = d["lap"]
    for sg in (-1, 1):
        wing = C.tbox(s0, s1, sg, wo - 0.5, w1, zb, zc)
        relief = C.tbox(s0 - 1, s1 + 1, sg, w0 + (w1 - w0 - tl), w1 + 1, zc - tt, zc + 1)      # tongue relief: top half removed over the last 30
        parts.append(C.cut(wing, [relief]))
    sol = C.fuse(parts)
    tools = []
    sm = (s0 + s1) / 2.0
    for t in (-_TC.ROD_T, _TC.ROD_T):                                                             # two M8 tie-down rods in the outboard cell bores of the column
        tools.append(C.zcyl(_TC.ROD_S, t, d["rod"][1] / 2, zc - 1, zt + 1))                       # rod bore D9
        tools.append(C.zcyl(_TC.ROD_S, t, 16.0 / 2, zt - 10.0, zt + 1))                            # nut and washer pocket in the stop face, open above (s 326 is outboard of the cap)
    for t, rz0 in zip(d["rails_t"], (d["lift_z0"], d["rail_z0"])):                                  # rail inserts above the column top: lift rail, then stabilizer rail
        for k in range(d["n"]):
            z = rz0 + d["end"] + k * d["pitch"]
            if z > zc:
                tools.append(C.scyl(s0 - 1, s0 + INSERT_DEPTH, t, z, d["ins"] / 2))
    for s, dep in zip(CAP_S, _TC.CAP_DEPTH):
        for t in (-CAP_T, CAP_T):
            tools.append(C.zcyl(s, t, d["cap"][2] / 2, zt - dep, zt + 1))
    for t in (-CAP_T, CAP_T):                                                                       # T-nut bolts through the outer wall
        tools.append(C.scyl(s1 - 1, s1 + d["sw"] + 1, t, zb + d["sk"] / 2.0, d["skb"][1] / 2))
    for sg in (-1, 1):                                                                              # lap inserts in the wing tongues
        tools.append(C.zcyl(sm, sg * (w0 + (w1 - w0 - tl) + tl / 2.0), d["lapins"] / 2, zc - tt - 8.0, zc - tt + 1))
    return C.solid(C.place(C.cut(sol, tools), x))


def export(p=None):
    p = p or L.params()
    d = dims(p)
    ins = [(f"tower_{x}", build_tower(p, x)) for x in "abc"]
    L.export_part("tower", ins, {
        "module": "build_parts/tower.py", "make": "printed CF-PC, one per column (DN 63 (a), (e))", "material": "printed",
        "print_placement": {i: [] for i, _ in ins},
        "features": ["upright, skirt bottom z_S %.2f to the stop face %.2f = %.2f tall" % (d["zb"], d["zt"], d["zt"] - d["zb"]),
                     "U skirt %.1f deep, walls %.1f, open inboard; 2 x M6 through the outer wall into T-nuts in the outboard slots" % (d["sk"], d["sw"]),
                     "body 60 x 60, inboard face flush with the column face; %d x D%.1f M4 heat-set inserts for the two rails above the column top" % (
                         sum(1 for rz0 in (d['lift_z0'], d['rail_z0']) for k in range(d['n']) if rz0 + d['end'] + k * d['pitch'] > d['zc']), d["ins"]),
                     "head to s %.0f for the guide cap, 4 x D%.1f M6 inserts (s 255 bores 8.0 deep, s 276 bores 12.0 deep: the head underside slope leaves 8.42 at the s 255 inboard edge); two M8 tie-down rod bores D%.1f at s 326, t +-15 (the column outboard cell bores, M8 tapped 20 deep) to nut pockets D16 x 10 in the stop face" % (
                         d["head"][0], d["cap"][2], d["rod"][1]),
                     "tie-ring wings |t| 44 to 80, top half relieved over 30 for the arc tongues, one M5 insert per wing"]})


if __name__ in ("__main__", "tower"):
    export()
