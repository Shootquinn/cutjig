"""Step 12.4 sub-step 3a2 (The Engineer): base re-layout (R2-7, human 2026-12-07; Design Notes 28).

Candidate 30-6060 base arrangements for three columns at frame_upper.radius R2 (a 150, b 30, c 270 deg); per candidate:
column feet on members and foot bolts in slots, identical feet, odd-angle joints, member cut list against stock.on_hand,
footprint and tip edge, and a grillage FE of the base (vertical w and two slopes per node; 30-6060 bending and torsion;
bolted joints as rotational springs; bolt-down pads as vertical springs) that returns the column-foot rotational
stiffness per column in the radial and tangential planes. r2_layout.py imports this module and feeds the foot stiffness
to its frame FE (column base fixity) for both stiffness paths.

Standalone: python research/quinn/cr_scratch/step12.4_layout/base_layout.py
Outputs: base_layout.json, base_layout.log (last line SENTINEL base_layout.py done).
Plan frame: drill axis at the origin, x, y as the build; column-local s along the column radial, t counter-clockwise.
"""
import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SK = ROOT / "docs" / "sketches"
sys.path.insert(0, str(SK))
import sketch_loader as L  # noqa: E402

SCRIPT = "research/quinn/cr_scratch/step12.4_layout/base_layout.py"
P0 = L.Params()
g = P0.get
LOG = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LOG.append(s)


# ---------------------------------------------------------------- inputs
ANG = {"a": g("jackscrew.angle")[1], "b": g("jackscrew.angle")[0], "c": g("jackscrew.angle")[2]}     # DECLARED (params)
W = g("profile.width")                                   # 60, VERIFIED
SLOT = g("profile.slot_offset")                          # 15, VERIFIED: top slot lines +-15 about the member centreline
E_AL = 69000.0                                           # frame_upper.member_E_6060 (ASSUMED, 6063-T5)
I_AL = 300000.0                                          # frame_upper.member_I_6060 (ASSUMED, Loftsman 1.5 (a))
J_AL = 100000.0                                          # 30-6060 torsion constant, ASSUMED (closed inner cells, slotted skin); band x0.5 to x2
G_AL = 26000.0                                           # 6063 shear modulus, ASSUMED
FOOT_X0, FOOT_Y = 90.0, 210.0                            # frame_upper.foot_plate_x / _y (ASSUMED, Design Note 47 addendum (a)): across, along the member
FOOT_X = 210.0                                           # R2-7 anchored foot: plate 210 across x 210 along x 10 steel (DECLARED, the Engineer)
ANCH_ALONG, ANCH_ACROSS = 90.0, 85.0                     # floor anchors at the plate corners: +-90 along (bolt row), +-85 across (DECLARED)
SPACER = 60.0                                            # spacer tube under each plate corner, floor to plate underside = member height (DERIVED, profile.height)
K_ANCHOR = 2.0e4                                         # N/mm, M8 floor anchor in concrete with the spacer tube (ASSUMED; band x0.3 to x3)
T_FOOT = 10.0                                            # frame_upper.foot_plate_thickness (ASSUMED, Sean)
FOOT_ROWS = [60.0, 90.0]                                 # frame_upper.foot_bolt_rows (ASSUMED): bolt rows along the member about the column centre
TNUT_END = 12.5                                          # T-nut centre at least 12.5 from a member end (R1 rule, Designer 2.R R1d)
FOOT_STIFF = 10.0                                        # member under the bolted 10 mm steel foot plate: EI, GJ x10 over the bolt span (ASSUMED)
PAD_L = 60.0                                             # bolt-down tab length along the member (bolt_down.method 100 x 60 x 8, ASSUMED)
PAD_HALF = 25.0                                          # pad anchor points +-25 across the member (ASSUMED)
K_PAD = 2.0e4                                            # N/mm per anchor point: M8 floor anchor + 8 mm steel tab (ASSUMED; band x0.3 to x3)
K_BOLT = 5000.0                                          # N/mm per M6 roll-in T-nut joint in shear (ASSUMED; slot-lip and printed bearing)
K_J90 = 2.0e7                                            # N mm/rad per 90 deg joint, two purchased 57 mm corner brackets (ASSUMED; band x0.3 to x3)
KERF = 3.0                                               # saw kerf per cut (ASSUMED)
STOCK = [(d["length"], d["qty"]) for d in g("stock.on_hand")]   # DECLARED (step0_human_stock_80-20.md)
LEG = 100.0                                              # printed node-bracket leg length along each member side face (DECLARED)
BAND = {"nom": {"pad": 1.0, "J": 1.0, "joint": 1.0}, "lo": {"pad": 0.3, "J": 0.5, "joint": 0.3}, "hi": {"pad": 3.0, "J": 2.0, "joint": 3.0}}


def unit(th):
    return np.array([math.cos(math.radians(th)), math.sin(math.radians(th))])


def perp(e):
    return np.array([-e[1], e[0]])


def col_xy(R):
    return {k: R * unit(a) for k, a in ANG.items()}


# printed node-bracket joint stiffness (STAR, TRI): two printed CF-PC wedge brackets per joint (acute and obtuse corner),
# each leg 4 x M6 in the two side slot lines (z 15, 45) at 30 and 80 from the corner; moment carried by the bolt group in
# shear about its centroid, two legs in series per bracket, two brackets in parallel per joint (DERIVED from ASSUMED K_BOLT)
_BOLTS_LEG = [(x, z) for x in (30.0, 80.0) for z in (15.0, 45.0)]
_cx, _cz = np.mean([b[0] for b in _BOLTS_LEG]), np.mean([b[1] for b in _BOLTS_LEG])
K_LEG = K_BOLT * sum((x - _cx) ** 2 + (z - _cz) ** 2 for x, z in _BOLTS_LEG)
K_JPR = 2 * (K_LEG / 2)
# anchored-foot corner: anchor in series with the plate overhang from the member edge to the spacer (cantilever, half plate width each)
_I_CORNER = (FOOT_Y / 2) * T_FOOT ** 3 / 12
K_CORNER = 3 * 200000.0 * _I_CORNER / (ANCH_ACROSS - W / 2) ** 3
K_PAD_FOOT = 1.0 / (1.0 / K_ANCHOR + 1.0 / K_CORNER)


def anchored(cd, R):
    """four floor anchors per foot at (+-ANCH_ALONG along, +-ANCH_ACROSS across) about the column centre on its member."""
    c = col_xy(R)
    out = []
    for k, mid in cd["feet"].items():
        s, d, e, Lm = project(cd["members"][mid], c[k])
        p0 = np.array(cd["members"][mid][0])
        for u in (-ANCH_ALONG, ANCH_ALONG):
            sp = min(max(s + u, 0.0), Lm)
            out.append((mid, tuple(p0 + sp * e), ANCH_ACROSS, K_PAD_FOOT))
    return out


# ---------------------------------------------------------------- candidates
def cand_r1(R):
    """R1 rectangle as built (params frame.*), columns at R: control."""
    fx, fy = 322.0, 274.0
    ex, sx = g("frame.end_x"), g("frame.support_x")
    m = {"rail_p": ((-fx, fy), (fx, fy)), "rail_n": ((-fx, -fy), (fx, -fy)),
         "end_p": ((ex, -fy), (ex, fy)), "end_n": ((-ex, -fy), (-ex, fy)),
         "sup_p": ((sx, -fy + 40), (sx, fy - 40)), "sup_n": ((-sx, -fy + 40), (-sx, fy - 40))}
    j = [(a, b, "j90") for a in ("end_p", "end_n", "sup_p", "sup_n") for b in ("rail_p", "rail_n")]
    feet = {"a": "end_n", "b": "end_p", "c": "rail_n"}
    pads = [(mm, pp, PAD_HALF, K_PAD) for mm, pp in (("rail_p", (-fx + 30, fy)), ("rail_p", (fx - 30, fy)), ("rail_n", (-fx + 30, -fy)), ("rail_n", (fx - 30, -fy)))]
    cuts = [("rail", 644.0, 2, "square"), ("end", 488.0, 2, "square"), ("plate_support", 468.0, 2, "square")]
    return {"name": "R1 rectangle (control)", "members": m, "joints": j, "feet": feet, "pads": pads, "cuts": cuts, "odd_joints": 0,
            "printed_brackets": 0, "stand": "none at the axis (seat plate deleted)"}


def cand_ortho(R):
    """front member under c along x, side members under a, b along y, cross member at y 0 under the axis; all 90 deg; anchored feet."""
    c = col_xy(R)
    xa = abs(c["a"][0])
    ya = c["a"][1]
    yb_end = ya + FOOT_Y / 2
    m = {"front": ((-(xa + W / 2), -R), (xa + W / 2, -R)), "side_p": ((xa, -R + W / 2), (xa, yb_end)),
         "side_n": ((-xa, -R + W / 2), (-xa, yb_end)), "cross": ((-(xa - W / 2), 0.0), (xa - W / 2, 0.0))}
    j = [("side_p", "front", "j90"), ("side_n", "front", "j90"), ("cross", "side_p", "j90"), ("cross", "side_n", "j90")]
    feet = {"a": "side_n", "b": "side_p", "c": "front"}
    cuts = [("front", 2 * xa + W, 1, "square"), ("side", yb_end + R - W / 2, 2, "square"), ("cross", 2 * xa - W, 1, "square")]
    cd = {"name": "orthogonal (front, two sides, cross)", "members": m, "joints": j, "feet": feet, "cuts": cuts, "odd_joints": 0,
          "printed_brackets": 0, "stand": "cross member at y 0, top slots y +-15"}
    cd["pads"] = anchored(cd, R)
    return cd


def mitre_s(th, t):
    """s along a member at angle th where its line at offset t meets the side face x = sign * W / 2 of the y-axis member."""
    sg = 1.0 if math.cos(math.radians(th)) > 0 else -1.0
    return (sg * W / 2 + t * math.sin(math.radians(th))) / math.cos(math.radians(th))


def cand_star(R, end_pads=False):
    """member C along column c's radial through the drill axis (continuous); members a, b on their radials, 30 deg mitre
    against C's side faces at the node; anchored feet (end_pads: bolt-down tabs at the member ends instead)."""
    r_end = R + FOOT_Y / 2 + (PAD_L if end_pads else 0.0)
    s_ax = {k: mitre_s(ANG[k], 0.0) for k in ("a", "b")}                      # axis point on the face, 34.64
    s_acute = max(mitre_s(ANG["a"], W / 2), mitre_s(ANG["a"], -W / 2))      # 51.96: acute corner along the member edge
    back = s_acute + LEG + 13.0                                             # C runs past the acute brackets (+ T-nut end distance)
    c = col_xy(R)
    m = {"C": (tuple(-back * unit(ANG["c"])), tuple(r_end * unit(ANG["c"]))),
         "A": (tuple(s_ax["a"] * unit(ANG["a"])), tuple(r_end * unit(ANG["a"]))),
         "B": (tuple(s_ax["b"] * unit(ANG["b"])), tuple(r_end * unit(ANG["b"])))}
    j = [("A", "C", "printed"), ("B", "C", "printed")]
    feet = {"a": "A", "b": "B", "c": "C"}
    s_lo = min(mitre_s(ANG["a"], W / 2), mitre_s(ANG["a"], -W / 2))
    cuts = [("C", back + r_end, 1, "square"), ("A/B", r_end - s_lo, 2, f"one end 30 deg mitre (long point {r_end - s_lo:.2f}, short {r_end - s_acute:.2f})")]
    cd = {"name": "star on the radials, C through the node" + (", end pads (no foot anchors)" if end_pads else ""), "members": m, "joints": j, "feet": feet,
          "cuts": cuts, "odd_joints": 2, "printed_brackets": 4, "stand": "member C top face at the axis, top slots x +-15", "r_end": r_end, "back": back,
          "s_mitre": [s_lo, s_acute], "s_axis": s_ax["a"]}
    cd["pads"] = ([(k, tuple((r_end - PAD_L / 2) * unit(ANG[f])), PAD_HALF, K_PAD) for k, f in (("A", "a"), ("B", "b"), ("C", "c"))]
                  if end_pads else anchored(cd, R))
    return cd


def cand_star_pads(R):
    return cand_star(R, end_pads=True)


def cand_tri(R):
    """triangle with a column at each corner (60 deg printed corner nodes) and a cross member at y 0 under the axis."""
    c = col_xy(R)
    m = {"ab": (tuple(c["a"]), tuple(c["b"])), "bc": (tuple(c["b"]), tuple(c["c"])), "ca": (tuple(c["c"]), tuple(c["a"]))}
    xb0 = c["b"][0] * (R / (R + c["b"][1]))
    m["cross"] = ((-xb0, 0.0), (xb0, 0.0))
    j = [("ab", "bc", "printed"), ("bc", "ca", "printed"), ("ca", "ab", "printed"), ("cross", "bc", "printed"), ("cross", "ca", "printed")]
    feet = {"a": "ab", "b": "bc", "c": "ca"}
    side = float(np.linalg.norm(c["a"] - c["b"]))
    cuts = [("edge", side + 2 * W / 2 / math.tan(math.radians(30)), 3, "both ends 30 deg mitre (long point)"),
            ("cross", 2 * xb0 + 2 * W / 2 / math.tan(math.radians(60)), 1, "both ends 30 deg mitre (long point)")]
    cd = {"name": "triangle, columns at the corners, cross at y 0", "members": m, "joints": j, "feet": feet, "cuts": cuts, "odd_joints": 5,
          "printed_brackets": 10, "stand": "cross member at y 0"}
    cd["pads"] = anchored(cd, R)
    return cd


CANDS = {"R1": cand_r1, "STAR_PADS": cand_star_pads, "ORTHO": cand_ortho, "STAR": cand_star, "TRI": cand_tri}


# ---------------------------------------------------------------- feet: bolts in slots, identical feet
def project(m, p):
    p0, p1 = np.array(m[0]), np.array(m[1])
    e = (p1 - p0) / np.linalg.norm(p1 - p0)
    s = float(np.dot(p - p0, e))
    d = float(np.dot(p - p0, perp(e)))
    return s, d, e, float(np.linalg.norm(p1 - p0))


def feet_check(cd, R):
    """8 x M8 per foot at rows +-60, +-90 along the member about the column centre, slot lines +-15 across: a bolt is in a slot
    if it lies on a top slot line (|d| = 15 +- 0.5) of the member and >= TNUT_END inside its ends. Foot plate 90 x 210 along the member."""
    c = col_xy(R)
    out = {}
    for k, mid in cd["feet"].items():
        m = cd["members"][mid]
        s, d, e, Lm = project(m, c[k])
        n_ok, n = 0, 0
        for u in (-FOOT_ROWS[1], -FOOT_ROWS[0], FOOT_ROWS[0], FOOT_ROWS[1]):
            for v in (-SLOT, SLOT):
                n += 1
                bs, bd = s + u, d + v
                if abs(abs(bd) - SLOT) <= 0.5 and TNUT_END <= bs <= Lm - TNUT_END:
                    n_ok += 1
        rel = (math.degrees(math.atan2(e[1], e[0])) - ANG[k]) % 90.0
        rel = min(rel, 90.0 - rel)
        out[k] = {"member": mid, "offset_from_centreline": round(d, 3), "bolts_in_slots": n_ok, "bolts": n, "column_to_member_deg": round(rel, 3)}
    return out


# ---------------------------------------------------------------- grillage FE
def grillage(cd, R, band="nom", foot_cols=None):
    """returns {col: (k_radial, k_tangential)} N mm/rad at each column foot (others free)."""
    bf = BAND[band]
    c = col_xy(R)
    pts = {mid: set() for mid in cd["members"]}
    for mid, (p0, p1) in cd["members"].items():
        Lm = float(np.linalg.norm(np.array(p1) - np.array(p0)))
        pts[mid].update(np.linspace(0.0, Lm, 25).tolist())
    foot_s = {}
    for k, mid in cd["feet"].items():
        s, d, e, Lm = project(cd["members"][mid], c[k])
        s = min(max(s, 0.0), Lm)
        foot_s[k] = s
        pts[mid].update([max(0.0, s - FOOT_ROWS[1]), s, min(Lm, s + FOOT_ROWS[1])])
    for mid, pp, _h, _k in cd["pads"]:
        s, d, e, Lm = project(cd["members"][mid], np.array(pp))
        pts[mid].add(min(max(s, 0.0), Lm))
    jpts = []
    for a, b, kind in cd["joints"]:
        ma, mb = cd["members"][a], cd["members"][b]
        pa0, pa1 = np.array(ma[0]), np.array(ma[1])
        # the end of a nearer member b's centreline
        sb0 = abs(project(mb, pa0)[1])
        sb1 = abs(project(mb, pa1)[1])
        pend = pa0 if sb0 <= sb1 else pa1
        sa = project(ma, pend)[0]
        sb = min(max(project(mb, pend)[0], 0.0), project(mb, pend)[3])
        pts[a].add(sa)
        pts[b].add(sb)
        jpts.append((a, sa, b, sb, kind))
    pts = {mid: set(round(float(s), 6) for s in pp) for mid, pp in pts.items()}
    jpts = [(a, round(sa, 6), b, round(sb, 6), kd) for a, sa, b, sb, kd in jpts]
    foot_s = {k: round(v, 6) for k, v in foot_s.items()}
    nodes, idx = [], {}
    for mid in cd["members"]:
        for s in sorted(pts[mid]):
            idx[(mid, round(s, 6))] = len(nodes)
            p0, p1 = np.array(cd["members"][mid][0]), np.array(cd["members"][mid][1])
            e = (p1 - p0) / np.linalg.norm(p1 - p0)
            nodes.append((mid, s, p0 + s * e, e))
    N = 3 * len(nodes)
    K = np.zeros((N, N))

    def nid(mid, s):
        return idx[(mid, round(s, 6))]
    for mid in cd["members"]:
        ss = sorted(pts[mid])
        for s0, s1 in zip(ss[:-1], ss[1:]):
            n0, n1 = nid(mid, s0), nid(mid, s1)
            e = nodes[n0][3]
            p = perp(e)
            Le = s1 - s0
            if Le < 1e-6:
                continue
            mult = 1.0
            for k, fm in cd["feet"].items():
                if fm == mid and foot_s[k] - FOOT_ROWS[1] - 1e-6 <= 0.5 * (s0 + s1) <= foot_s[k] + FOOT_ROWS[1] + 1e-6:
                    mult = FOOT_STIFF
            EI, GJ = E_AL * I_AL * mult, G_AL * J_AL * bf["J"] * mult
            kb = EI / Le ** 3 * np.array([[12, 6 * Le, -12, 6 * Le], [6 * Le, 4 * Le * Le, -6 * Le, 2 * Le * Le],
                                          [-12, -6 * Le, 12, -6 * Le], [6 * Le, 2 * Le * Le, -6 * Le, 4 * Le * Le]])
            # local (w1, phi1, w2, phi2), phi = s . e ; torsion on psi = s . p
            T = np.zeros((4, 2 * 3))
            T[0, 0] = 1
            T[1, 1:3] = e
            T[2, 3] = 1
            T[3, 4:6] = e
            Kg = T.T @ kb @ T
            Tt = np.zeros((2, 6))
            Tt[0, 1:3] = p
            Tt[1, 4:6] = p
            Kg += Tt.T @ (GJ / Le * np.array([[1, -1], [-1, 1]])) @ Tt
            dofs = [3 * n0, 3 * n0 + 1, 3 * n0 + 2, 3 * n1, 3 * n1 + 1, 3 * n1 + 2]
            K[np.ix_(dofs, dofs)] += Kg
    PEN = 1e9
    for a, sa, b, sb, kind in jpts:
        na, nb_ = nid(a, sa), nid(b, sb)
        o = nodes[na][2] - nodes[nb_][2]
        v = np.zeros(N)
        v[3 * na] = 1.0
        v[3 * nb_] = -1.0
        v[3 * nb_ + 1:3 * nb_ + 3] = -o
        K += PEN * np.outer(v, v)
        kj = (K_J90 if kind == "j90" else K_JPR) * bf["joint"]
        for q in (1, 2):
            v = np.zeros(N)
            v[3 * na + q] = 1.0
            v[3 * nb_ + q] = -1.0
            K += kj * np.outer(v, v)
    for mid, pp, half, kp in cd["pads"]:
        s = min(max(project(cd["members"][mid], np.array(pp))[0], 0.0), project(cd["members"][mid], np.array(pp))[3])
        n = nid(mid, round(s, 6))
        p = perp(nodes[n][3])
        for sg in (-1, 1):
            v = np.zeros(N)
            v[3 * n] = 1.0
            v[3 * n + 1:3 * n + 3] = sg * half * p
            K += kp * bf["pad"] * np.outer(v, v)
    out = {}
    for k in (foot_cols or cd["feet"]):
        n = nid(cd["feet"][k], foot_s[k])
        er = unit(ANG[k])
        et = perp(er)
        res = []
        for dvec in (er, et):
            F = np.zeros(N)
            F[3 * n + 1:3 * n + 3] = dvec
            u = np.linalg.solve(K, F)
            res.append(1.0 / float(np.dot(dvec, u[3 * n + 1:3 * n + 3])))
        out[k] = tuple(res)
    return out


# ---------------------------------------------------------------- stock, footprint, tip edge
def stock_fit(cuts):
    pieces = sorted([(L_, nm) for nm, L_, q, _ in cuts for _ in range(q)], reverse=True)
    bins = sorted([[float(Ls), float(Ls), []] for Ls, q in STOCK for _ in range(q)], key=lambda b: b[0])
    plan = []
    for L_, nm in pieces:
        for b in bins:
            if b[1] >= L_ + KERF - 1e-6 or abs(b[1] - L_) < 1e-6:
                b[1] -= L_ + (KERF if abs(b[1] - L_) > 1e-6 else 0.0)
                b[2].append(nm)
                plan.append((nm, round(L_, 2), b[0]))
                break
        else:
            plan.append((nm, round(L_, 2), None))
    return plan


def footprint(cd, R=None):
    """plan extents of the members and, with R, the foot plates (FOOT_X across x FOOT_Y along each foot's member)."""
    xs, ys = [], []
    if R is not None and cd["name"].startswith(("star", "orthogonal", "triangle")):
        c = col_xy(R)
        for k, mid in cd["feet"].items():
            e = project(cd["members"][mid], c[k])[2]
            for u in (-FOOT_Y / 2, FOOT_Y / 2):
                for v in (-FOOT_X / 2, FOOT_X / 2):
                    q = c[k] + u * e + v * perp(e)
                    xs.append(q[0])
                    ys.append(q[1])
    for p0, p1 in cd["members"].values():
        p0, p1 = np.array(p0), np.array(p1)
        e = (p1 - p0) / np.linalg.norm(p1 - p0)
        for q in (p0, p1):
            for sg in (-1, 1):
                v = q + sg * W / 2 * perp(e)
                xs.append(v[0])
                ys.append(v[1])
    return [round(float(max(xs) - min(xs)), 2), round(float(max(ys) - min(ys)), 2), [round(float(min(xs)), 2), round(float(max(xs)), 2)], [round(float(min(ys)), 2), round(float(max(ys)), 2)]]


def tip_edge(cd):
    """least distance from the drill axis to the edge of the convex hull of the floor anchor points."""
    pts = sorted({(round(float(q[0]), 6), round(float(q[1]), 6)) for q in
                  [np.array(pp) + sg * h * perp(project(cd["members"][mid], np.array(pp))[2]) for mid, pp, h, _k in cd["pads"] for sg in (-1, 1)]})

    def cr(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for q in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], q) <= 0:
            lo.pop()
        lo.append(q)
    for q in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], q) <= 0:
            up.pop()
        up.append(q)
    hull = lo[:-1] + up[:-1]
    d = []
    for i in range(len(hull)):
        a, b = np.array(hull[i]), np.array(hull[(i + 1) % len(hull)])
        e = (b - a) / np.linalg.norm(b - a)
        d.append(abs(float(e[0] * (-a[1]) - e[1] * (-a[0]))))
    return round(min(d), 2)


# ---------------------------------------------------------------- printed node brackets (STAR)
def node_brackets(cd):
    """two printed CF-PC wedge brackets per node joint, one in the acute (60 deg) and one in the obtuse (120 deg) corner between
    the side face of A (B) and the side face of C; legs LEG along each face, 60 tall (member height), flush top and bottom."""
    out = {}
    for k, mid in (("a", "A"), ("b", "B")):
        th = ANG[k]
        e = unit(th)
        sg = 1.0 if e[0] > 0 else -1.0
        for tsg in (1, -1):
            s0 = mitre_s(th, tsg * W / 2)
            p0 = s0 * e + tsg * W / 2 * perp(e)
            acute = s0 > cd["s_axis"]
            up = np.array([0.0, 1.0 if acute else -1.0])
            p1 = p0 + LEG * up
            p2 = p0 + LEG * e
            ang = math.degrees(math.acos(float(np.dot(up, e))))
            poly = [p0, p1, p2]
            xs, ys = [q[0] for q in poly], [q[1] for q in poly]
            chord = float(np.linalg.norm(p1 - p2))
            out[f"node_bracket_{'acute' if acute else 'obtuse'}_{k}"] = {
                "corner": [round(float(v), 3) for v in p0], "legs_to": [[round(float(v), 3) for v in p1], [round(float(v), 3) for v in p2]],
                "angle_deg": round(ang, 2), "bbox": sorted([round(max(xs) - min(xs), 2), round(max(ys) - min(ys), 2), W]),
                "chord": round(chord, 2), "bolts": 8, "s_on_member": [round(s0, 3), round(s0 + LEG, 3)]}
    return out


def base_parts(cd, R):
    """plan polygons (global x, y) and z_S bands of the picked base parts: members, node brackets, foot plates, anchors."""
    out = {}
    for mid, (p0, p1) in cd["members"].items():
        p0, p1 = np.array(p0), np.array(p1)
        e = (p1 - p0) / np.linalg.norm(p1 - p0)
        q = perp(e) * W / 2
        poly = [p0 + q, p1 + q, p1 - q, p0 - q]
        if mid in ("A", "B"):
            th = ANG[mid.lower()]
            ss = {+1: mitre_s(th, W / 2), -1: mitre_s(th, -W / 2)}
            poly = [ss[1] * e + q, p1 + q, p1 - q, ss[-1] * e - q]
        out[f"base_member_{mid.lower()}"] = (poly, (0.0, W))
    if "s_axis" in cd:
        for bid, bb in node_brackets(cd).items():
            out[bid] = ([np.array(bb["corner"]), np.array(bb["legs_to"][0]), np.array(bb["legs_to"][1])], (0.0, W))
    c = col_xy(R)
    for k, mid in cd["feet"].items():
        e = project(cd["members"][mid], c[k])[2]
        pl = [c[k] + u * e + v * perp(e) for u, v in ((-FOOT_Y / 2, -FOOT_X / 2), (FOOT_Y / 2, -FOOT_X / 2), (FOOT_Y / 2, FOOT_X / 2), (-FOOT_Y / 2, FOOT_X / 2))]
        out[f"foot_plate_{k}"] = (pl, (W, W + T_FOOT))
        for j, (u, v) in enumerate((u, v) for u in (-ANCH_ALONG, ANCH_ALONG) for v in (-ANCH_ACROSS, ANCH_ACROSS)):
            cc = c[k] + u * e + v * perp(e)
            out[f"foot_anchor_{k}:{j}"] = ([cc + np.array(d_) for d_ in ((-10, -10), (10, -10), (10, 10), (-10, 10))], (0.0, W))
    return out


def _seg_d(p, a, b):
    ab = b - a
    tt = min(max(float(np.dot(p - a, ab) / max(np.dot(ab, ab), 1e-12)), 0.0), 1.0)
    return float(np.linalg.norm(p - (a + tt * ab)))


def _inside(p, poly):
    s = None
    for i in range(len(poly)):
        a, b = poly[i], poly[(i + 1) % len(poly)]
        cr = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
        if abs(cr) < 1e-9:
            continue
        if s is None:
            s = cr > 0
        elif s != (cr > 0):
            return False
    return True


def poly_gap(pa, pb):
    """plan gap between two convex polygons (0 if they overlap)."""
    if any(_inside(p, pb) for p in pa) or any(_inside(p, pa) for p in pb):
        return 0.0
    d = min(_seg_d(p, pb[i], pb[(i + 1) % len(pb)]) for p in pa for i in range(len(pb)))
    d = min(d, min(_seg_d(p, pa[i], pa[(i + 1) % len(pa)]) for p in pb for i in range(len(pa))))
    return d


def low_clash(cd, R, solids, ids):
    """base parts against build solids (axis-symmetric ids as 32-gons of their bbox radius), z_S bands overlapping."""
    bp = base_parts(cd, R)
    res = []
    for sid in ids:
        if sid not in solids:
            continue
        b = solids[sid]
        if abs(b[0] + b[3]) < 1.0 and abs(b[1] + b[4]) < 1.0:
            r = max(b[3], b[4])
            poly = [np.array([r * math.cos(2 * math.pi * i / 32), r * math.sin(2 * math.pi * i / 32)]) for i in range(32)]
        else:
            poly = [np.array(q) for q in ((b[0], b[1]), (b[3], b[1]), (b[3], b[4]), (b[0], b[4]))]
        for pid, (pp, zz) in bp.items():
            zo = min(zz[1], b[5]) - max(zz[0], b[2])
            if zo <= 0:
                continue
            gp = poly_gap(pp, poly)
            if gp < 10.0:
                res.append((pid.split(":")[0], sid, round(gp, 2), round(zo, 2)))
    return sorted(set(res))


def evaluate(R):
    RES = {}
    for nm, fn in CANDS.items():
        cd = fn(R)
        feet = feet_check(cd, R)
        kr = {b: grillage(cd, R, b) for b in ("nom", "lo", "hi")}
        rel = sorted(set(v["column_to_member_deg"] for v in feet.values()))
        RES[nm] = {"cd": cd, "feet": feet, "krot": kr, "stock": stock_fit(cd["cuts"]), "footprint": footprint(cd, R), "tip_edge": tip_edge(cd),
                   "members": len(cd["members"]), "cut_total": round(sum(L_ * q for _, L_, q, _ in cd["cuts"]), 2),
                   "foot_variants": len(rel), "all_bolts_in_slots": all(v["bolts_in_slots"] == v["bolts"] for v in feet.values())}
    return RES


PICK = "STAR"      # DECLARED by the Engineer from the scoring in r2_layout.py (Base re-layout (R2-7))

if __name__ == "__main__":
    R_ = 290.0
    say(f"base_layout: R {R_}, 30-6060 E {E_AL} I {I_AL} J {J_AL} (ASSUMED), K_PAD {K_PAD}, K_J90 {K_J90:.3g}, printed node joint K_JPR {K_JPR:.4g} "
        f"(K_BOLT {K_BOLT}, leg group {K_LEG:.4g}) N mm/rad; anchored foot corner: anchor {K_ANCHOR:.3g} + plate overhang {K_CORNER:.4g} -> {K_PAD_FOOT:.4g} N/mm")
    RES = evaluate(R_)
    for nm, r in RES.items():
        say(f"{nm}: {r['cd']['name']}")
        say("  feet:", json.dumps(r["feet"]))
        say("  foot krot (N mm/rad, radial / tangential):", {b: {k: [f"{v[0]:.3g}", f"{v[1]:.3g}"] for k, v in kk.items()} for b, kk in r["krot"].items()})
        say(f"  members {r['members']}, cut total {r['cut_total']}, footprint {r['footprint']}, tip edge {r['tip_edge']}, odd joints {r['cd']['odd_joints']}, "
            f"printed brackets {r['cd']['printed_brackets']}, foot variants {r['foot_variants']}, all bolts in slots {r['all_bolts_in_slots']}")
        say("  cuts:", r["cd"]["cuts"], "| stock:", r["stock"])
    NB_ = node_brackets(RES["STAR"]["cd"])
    say("STAR node brackets:", json.dumps(NB_))
    SOL = {s["id"]: s["bbox"] for s in json.loads((ROOT / "research" / "quinn" / "sketch3d" / "out" / "solids_load.json").read_text(encoding="utf-8"))["solids"]}
    LOWIDS = ["receiver", "receiver_shoulder", "collet", "core_seat", "holder", "loadcell_box", "wingnut", "frame_upper_a", "frame_upper_b", "frame_upper_c"]
    say("STAR base parts against fixed low solids (plan gap < 10 with z overlap; R1 build bboxes, columns at R1 radius):", low_clash(RES["STAR"]["cd"], R_, SOL, LOWIDS))
    out = {nm: {k: v for k, v in r.items() if k != "cd"} | {"name": r["cd"]["name"], "cuts": r["cd"]["cuts"], "odd_joints": r["cd"]["odd_joints"],
                                                              "printed_brackets": r["cd"]["printed_brackets"], "stand": r["cd"]["stand"]} for nm, r in RES.items()}
    out["node_brackets"] = NB_
    out["K_JPR"] = K_JPR
    (HERE / "base_layout.json").write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")
    say("SENTINEL base_layout.py done")
    (HERE / "base_layout.log").write_text("\n".join(LOG) + "\n", encoding="utf-8")
