"""Step 12.3 R1: rail-guided stabilizer. Layout, travel, clearance, frame-path stiffness, masses; writes the candidate
design rows (design_rows_R1.yaml) and overlay keys (overlay_keys_R1.yaml) for the sub-step 4 build, and runs the signed
suite's R1 failure functions on them with emulated solids. Output r1_layout.json; last log line SENTINEL r1_layout.py done.

Coordinates: run-7 model z_S (z_A + 60), before the option-B 12 mm drop (the drop moves every row alike).
Column-local frame per screw index i: s along the column radial, t toward the rail side (guide.rail_side[i]).
"""
import copy, json, math, os, sys
import numpy as np
import yaml
from shapely.geometry import Polygon, Point, box

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "docs", "sketches"))
sys.path.insert(0, os.path.join(ROOT, "research", "quinn", "sketch3d"))
import check_stack as C      # noqa: E402
import sketch_loader as SL   # noqa: E402

OUT7 = os.path.join(ROOT, "research", "quinn", "sketch3d", "out")
DES = "research/quinn/cr_scratch/step12.3_hanger_design.md"
POSES = ("load", "start", "capture_end", "park", "top_stop")
COL = {"a": 1, "b": 0, "c": 2}            # column letter -> jackscrew.angle index (a 150, b 30, c 270)
LINK_ANG = (90.0, 210.0, 330.0)          # pinion.angle azimuths: clear of the rollers and brackets at 30/150/270
SMIN_PLACEHOLDER = 0.10
log = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    log.append(s)


P0 = SL.Params()
g = P0.get
ANG, SIDE = g("jackscrew.angle"), g("guide.rail_side")
R, PW = g("frame_upper.radius"), g("profile.width")
CL, CW, CH, CH1 = g("guide.carriage_length"), g("guide.carriage_width"), g("guide.carriage_height"), g("guide.carriage_h1")
RW, RH, MG, OT = g("guide.rail_width"), g("guide.rail_height"), g("guide.rail_end_margin"), g("jackscrew.top_stop_overtravel")
RING_PAT, RING_TH = g("ring.position_above_tip"), g("ring.thickness")
STAB_PAT, STAB_TH, STAB_OD = g("stabilizer.position_above_tip"), g("stabilizer.ring_thickness"), g("stabilizer.ring_od")
E_ST = g("frame_upper.member_E")
ARM_GAP, ARM_TH = g("frame_upper.descent_arm_gap"), g("frame_upper.descent_arm_thickness")
PAD_TH = g("stop.pad_thickness")

# ---------------------------------------------------------------- decisions (this design)
STROKE = 600.0                      # human ruling 2026-12-06 (orchestrator message)
A_OFF = 0.0                         # lift ring carriage offset below the ring mid-plane (on the run-7 ear)
B_OFF = 600.0                       # stabilizer carriage offset above the stabilizer mid-plane
RAIL_LEN = 850.0                    # cut from the 1200 kit: 35 + 13 x 60 + 35 hole ends
TUBE, WALL = 50.0, 3.0              # post and top member: steel SHS 50 x 50 x 3
EAR_TH = 15.0                       # ear plate (horizontal, on the stabilizer top), steel
PLATE_TH = 10.0                     # carriage plate (on the carriage top face), steel
LINK_D, LINK_R = 8.0, 150.0         # three M8 rods at r 150

# local (s, t) rectangles of the bracket parts: (s0, s1, t0, t1); z bands above tip
T_FACE = PW / 2                                   # rail base on the column side face, t 30
CAR_T = (T_FACE + CH1, T_FACE + CH)               # carriage body t 34.3 .. 58
CAR_S = (R - CW / 2, R + CW / 2)                  # s 257 .. 291
S_C = R                                           # bracket centre plane s 274 (the rail line)
PARTS_LOCAL = {
    "stab_plate": [(S_C - 26, S_C + 24, CAR_T[1], CAR_T[1] + PLATE_TH)],                  # s 248..298, t 58..68
    "stab_top": [(S_C - 25, S_C + 25, CAR_T[1] + PLATE_TH, 175.0)],                       # 50 x 50 tube along t, t 68..175
    "stab_post": [(S_C - 25, S_C + 25, 175.0 - TUBE, 175.0)],                             # 50 x 50 tube, t 125..175
    "stab_ear": [(90.0, 130.0, 40.0, 135.0), (130.0, S_C + 25, 125.0, 175.0)],          # plate pieces, root on the ring
}
ZC_STAB = STAB_PAT + B_OFF                        # stabilizer carriage centre above tip, 688.5
STAB_TOP = STAB_PAT + STAB_TH / 2                 # 98.5
Z_LOCAL = {                                       # above tip
    "stab_carriage": (ZC_STAB - CL / 2, ZC_STAB + CL / 2),
    "stab_plate": (ZC_STAB - CL / 2, ZC_STAB + CL / 2),
    "stab_top": (ZC_STAB - TUBE / 2, ZC_STAB + TUBE / 2),
    "stab_post": (STAB_TOP + EAR_TH, ZC_STAB - TUBE / 2),
    "stab_ear": (STAB_TOP, STAB_TOP + EAR_TH),
}


def to_world(i, s, t):
    th, sd = math.radians(ANG[i]), SIDE[i]
    return (s * math.cos(th) - sd * t * math.sin(th), s * math.sin(th) + sd * t * math.cos(th))


def rect_world(i, r4):
    s0, s1, t0, t1 = r4
    return Polygon([to_world(i, s0, t0), to_world(i, s1, t0), to_world(i, s1, t1), to_world(i, s0, t1)])


def rect_expr(i, r4):
    """Corner expression pairs of a local rectangle for plan_poly."""
    def pt(s, t):
        return [f"({s:g}) * cosd(jackscrew.angle[{i}]) - guide.rail_side[{i}] * ({t:g}) * sind(jackscrew.angle[{i}])",
                f"({s:g}) * sind(jackscrew.angle[{i}]) + guide.rail_side[{i}] * ({t:g}) * cosd(jackscrew.angle[{i}])"]
    s0, s1, t0, t1 = r4
    return [pt(s0, t0), pt(s1, t0), pt(s1, t1), pt(s0, t1)]


# ---------------------------------------------------------------- run-7 solids and poses
S7 = {p: {s["id"]: s for s in json.load(open(os.path.join(OUT7, f"solids_{p}.json")))["solids"]} for p in POSES}
TIP7 = {p: S7[p]["drill_head"]["bbox"][2] for p in POSES}          # z_S, MEASURED (drill head bottom = tip)
CE_UP = (TIP7["park"] - TIP7["capture_end"]) - STROKE              # 175.0
TIP = dict(TIP7, capture_end=TIP7["capture_end"] + CE_UP)
moving = {i for i in S7["load"] if len({round(S7[p][i]["bbox"][2], 6) for p in POSES if i in S7[p]}) > 1 or S7["load"][i].get("moves")}
DROP = {i for i in S7["load"] if i.startswith(("hanger_", "gear_guard_")) or i == "base_plate"}
say("run7 tips z_S", {p: round(v, 2) for p, v in TIP7.items()}, "| capture_end raised", round(CE_UP, 2), "-> tips", {p: round(v, 2) for p, v in TIP.items()})
ring7 = {p: S7[p]["ring"]["bbox"][2] for p in POSES}
say("run7 ring stroke ce->park", round(ring7["park"] - ring7["capture_end"], 2), "ce->top_stop", round(ring7["top_stop"] - ring7["capture_end"], 2),
    "| lift carriage swept span", round(S7["top_stop"]["carriage_c"]["bbox"][5] - S7["capture_end"]["carriage_c"]["bbox"][2], 2))
S_SEP = (RING_PAT + RING_TH / 2) - STAB_PAT
S_SEP_M = (S7["load"]["ring"]["bbox"][2] + RING_TH / 2) - (S7["load"]["stabilizer_ring"]["bbox"][2] + STAB_TH / 2)
say("S ring mid to stabilizer mid: keys", S_SEP, "| run-7 solids", round(S_SEP_M, 3))

# rail: top as Sean's rule (park + top stop + half block + margin), bottom = top - RAIL_LEN
RAIL_TOP = TIP["park"] + RING_PAT + RING_TH / 2 + CL / 2 + OT + MG
RAIL_BOT = RAIL_TOP - RAIL_LEN
ARM_TOP7 = S7["load"]["descent_arm_c"]["bbox"][5]
say("rail z_S", round(RAIL_BOT, 2), round(RAIL_TOP, 2), "| run-7 rail", [round(x, 2) for x in (S7["load"]["rail_c"]["bbox"][2], S7["load"]["rail_c"]["bbox"][5])],
    "| run-7 descent arm top", round(ARM_TOP7, 2), "-> arm top kept at rail bottom - gap:", round(RAIL_BOT - ARM_GAP, 2))
FREE_TOP = S7["load"]["frame_upper_c"]["bbox"][5]
USABLE = FREE_TOP - (ARM_TOP7 + ARM_GAP)
say("usable face length (descent arm top + gap to column top)", round(USABLE, 2))

# travel
stab_bot_ce = TIP["capture_end"] + ZC_STAB - CL / 2
lift_top_ts = TIP["top_stop"] + RING_PAT + RING_TH / 2 - A_OFF + CL / 2
spare_bot = stab_bot_ce - MG - RAIL_BOT
spare_top = RAIL_TOP - MG - lift_top_ts
max_stroke_b = STROKE + spare_bot
centre_gap = (RING_PAT + RING_TH / 2 - A_OFF) - ZC_STAB
formula_2blk = USABLE - (S_SEP - (A_OFF + B_OFF)) - 2 * CL - 2 * MG
formula_1blk = USABLE - (S_SEP - (A_OFF + B_OFF)) - CL - 2 * MG - OT
say(f"carriage centres {centre_gap:.2f} apart, clear gap {centre_gap - CL:.2f}; stab carriage bottom at capture_end {stab_bot_ce:.2f}; "
    f"spare below {spare_bot:.2f}, above {spare_top:.2f}; max stroke with park fixed {max_stroke_b:.2f}")
say(f"travel formula on usable {USABLE:.2f}: two blocks {formula_2blk:.2f}; centre-to-centre S (one block, top stop) {formula_1blk:.2f}")


def stroke_max(a, b, rail_bot=ARM_TOP7 + ARM_GAP, rail_top=FREE_TOP):
    """Max stroke with park fixed: stab carriage stays above rail_bot + margin at capture_end, lift carriage below the top."""
    lo = (TIP["park"] - TIP7["capture_end"])                      # mechanical limit (run-7 collar stop): 775
    s1 = TIP["park"] + STAB_PAT + b - CL / 2 - MG - rail_bot      # stab carriage bottom at capture_end
    ok_top = TIP["top_stop"] + RING_PAT + RING_TH / 2 - a + CL / 2 + MG <= rail_top
    gap = abs((RING_PAT + RING_TH / 2 - a) - (STAB_PAT + b)) - CL
    return min(lo, s1) if (ok_top and gap >= 0) else None, gap


TRADE = []
for a, b in ((300, 300), (0, 300), (0, 450), (0, 600), (0, 690)):
    sm, gp = stroke_max(a, b)
    TRADE.append({"a": a, "b": b, "stroke_max": None if sm is None else round(sm, 2), "block_gap": round(gp, 2)})
say("split trade (park fixed, rail above the descent arm):", TRADE)
# a = b = 300 at stroke 600: where the rail would have to start
rail_bot_300 = TIP["capture_end"] + STAB_PAT + 300 - CL / 2 - MG
say(f"a = b = 300 at stroke 600: rail bottom needed {rail_bot_300:.2f} z_S, {ARM_TOP7 + ARM_GAP - rail_bot_300:.2f} below the run-7 rail bottom")

# ---------------------------------------------------------------- new and changed solids per pose
def zb(p, lo, hi):
    return (TIP[p] + lo, TIP[p] + hi)


NEW = {p: {} for p in POSES}       # id -> (polygon, (z0, z1), role)
for k, i in COL.items():
    rail_poly = rect_world(i, (R - RW / 2, R + RW / 2, T_FACE, T_FACE + RH))
    car_poly = rect_world(i, (CAR_S[0], CAR_S[1], CAR_T[0], CAR_T[1]))
    for p in POSES:
        NEW[p][f"rail_{k}"] = (rail_poly, (RAIL_BOT, RAIL_TOP), "rail")
        NEW[p][f"stab_carriage_{k}"] = (car_poly, zb(p, *Z_LOCAL["stab_carriage"]), "stab_carriage")
        for nm, rects in PARTS_LOCAL.items():
            for j, r4 in enumerate(rects):
                NEW[p][f"{nm}_{k}" + (f"#{j}" if len(rects) > 1 else "")] = (rect_world(i, r4), zb(p, *Z_LOCAL[nm]), "bracket")
for p in POSES:
    for a in LINK_ANG:
        c = (LINK_R * math.cos(math.radians(a)), LINK_R * math.sin(math.radians(a)))
        NEW[p][f"link_{int(a)}"] = (Point(c).buffer(LINK_D / 2, 32), zb(p, STAB_TOP, RING_PAT), "link")

# changed Sean rows: descent arm kept at the run-7 height under the rail; post from the arm to the raised pad
RING_LOW = TIP["capture_end"] + RING_PAT
CHG = {}


def dsid(n, k):
    """Run-7 / spec id of a descent-stop part: member a carries no suffix."""
    return n if k == "a" else f"{n}_{k}"

for k in COL:
    arm, post, pad = (S7["load"][dsid(n, k)]["bbox"] for n in ("descent_arm", "descent_stop_post", "descent_stop"))
    CHG[dsid("descent_arm", k)] = (box(arm[0], arm[1], arm[3], arm[4]), (RAIL_BOT - ARM_GAP - ARM_TH, RAIL_BOT - ARM_GAP))
    CHG[dsid("descent_stop_post", k)] = (box(post[0], post[1], post[3], post[4]), (RAIL_BOT - ARM_GAP, RING_LOW - PAD_TH))
    CHG[dsid("descent_stop", k)] = (box(pad[0], pad[1], pad[3], pad[4]), (RING_LOW - PAD_TH, RING_LOW))
say("descent post length", round(RING_LOW - PAD_TH - (RAIL_BOT - ARM_GAP), 2), "(run 7",
    round(S7["load"]["descent_stop_post_c"]["bbox"][5] - S7["load"]["descent_stop_post_c"]["bbox"][2], 2), ")")


PLAN7 = json.load(open(os.path.join(OUT7, "plan.json")))["poses"]


def rot(pt, deg):
    c_, s_ = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return (pt[0] * c_ - pt[1] * s_, pt[0] * s_ + pt[1] * c_)


def prim_shapes(sol):
    """Exact run-7 prims as (shapely plan geometry, z band); revolve_radial and base parts by their bbox."""
    out, rz = [], sol.get("rotate_z", 0.0)
    for pr in sol.get("prims") or []:
        t_ = pr["type"]
        if t_ == "prism":
            for poly in pr["polys"]:
                out.append((Polygon([rot(q, rz) for q in poly]).buffer(0), tuple(pr["z"])))
        elif t_ == "cyl":
            out.append((Point(rot(pr["c"], rz)).buffer(pr["r"], 64), tuple(pr["z"])))
        elif t_ == "revolve_z":
            for poly in pr["polys"]:
                rs, zs_ = [q[0] for q in poly], [q[1] for q in poly]
                out.append((Point(0, 0).buffer(max(rs), 128), (min(zs_), max(zs_))))
        else:
            out = []
            break
    if not out:
        b = S7_BOX[sol["id"]]
        out = [(box(b[0], b[1], b[3], b[4]), (b[2], b[5]))]
    return out


S7_BOX = {i: s["bbox"] for i, s in S7["load"].items()}


def others(p):
    """Run-7 solids at pose p (exact prims) under the 600 stroke: moving parts shifted with the tip, deleted and replaced ids dropped."""
    out = {}
    for sol in PLAN7[p]["solids"]:
        i = sol["id"]
        if i in DROP or i in CHG or i.startswith("rail_") or i not in S7[p]:
            continue
        dz = TIP[p] - TIP7[p] if (i in moving and i != "core_750") else 0.0
        shp = prim_shapes(sol)
        out[i] = [(g_, (z[0] + dz, z[1] + dz)) for g_, z in shp]
    for n, (g_, z) in CHG.items():
        out[n] = [(g_, z)]
    return out


def exact_changed():
    """Changed descent rows: exact run-7 plan prims, new z bands."""
    for sol in PLAN7["load"]["solids"]:
        if sol["id"] in CHG:
            CHG[sol["id"]] = (unary(prim_shapes(sol)), CHG[sol["id"]][1])


def unary(shps):
    from shapely.ops import unary_union
    return unary_union([g_ for g_, z in shps])


exact_changed()


def base(n):
    return n.split("#")[0]


def letter(n):
    b = base(n)
    if b in ("descent_arm", "descent_stop_post", "descent_stop"):
        return "a"
    return b[-1] if b[-2] == "_" and b[-1] in "abc" else None


def designed(a, b):
    """Designed contacts (joints, seats, rail mounting) skipped by the clearance check."""
    A, B = base(a), base(b)
    if A == B:
        return True
    pair = {A.rsplit("_", 1)[0] if letter(A) else A, B.rsplit("_", 1)[0] if letter(B) else B}
    same = letter(A) is not None and letter(A) == letter(B)
    chain = [{"stab_carriage", "rail"}, {"carriage", "rail"}, {"stab_plate", "stab_carriage"}, {"stab_plate", "stab_top"},
             {"stab_top", "stab_post"}, {"stab_post", "stab_ear"}, {"rail", "frame_upper"},
             {"stab_carriage", "frame_upper"}, {"carriage", "frame_upper"}, {"stab_carriage", "stab_top"}]   # block 4.3 over the face as carriage_*; pad landing
    if {A, B} & {"ring"} and ({A, B} - {"ring"}).pop().startswith("descent_stop") and "post" not in A + B:
        return True     # pad landing under the ring at capture_end (S1 class C)
    if same and pair in chain:
        return True
    if (A.startswith("stab_ear") and B == "stabilizer_ring") or (B.startswith("stab_ear") and A == "stabilizer_ring"):
        return True
    if (A.startswith("link_") and B in ("stabilizer_ring", "ring")) or (B.startswith("link_") and A in ("stabilizer_ring", "ring")):
        return True
    return False


def dist1(pa, za, pb, zb_):
    dxy = pa.distance(pb)
    dz = max(0.0, max(za[0], zb_[0]) - min(za[1], zb_[1]))
    return math.hypot(dxy, dz)


def dist(pa, za, other):
    """new part (pa, za) to a run-7 entry (list of (geom, z)) or a (geom, z) tuple."""
    if isinstance(other, list):
        return min(dist1(pa, za, g_, z) for g_, z in other)
    return dist1(pa, za, other[0], other[1])


CLR = {}
SKIP_OLD_RAIL = True      # rails sit inside the run-7 rail envelope (same xy, z 1057.04..1907.04 inside 1055.64..1907.04)


def note(key, d, m, p):
    if key not in CLR or d < CLR[key]["d"]:
        CLR[key] = {"d": round(d, 2), "to": m, "pose": p}


for p in POSES:
    oth = others(p)
    new = NEW[p]
    for n, (pa, za, role) in new.items():
        if role == "rail":
            continue
        for m, ent in oth.items():
            if designed(n, m):
                continue
            note(base(n), dist(pa, za, ent), m, p)
    names = list(new)
    for x in range(len(names)):
        for y in range(x + 1, len(names)):
            a_, b_ = names[x], names[y]
            if designed(a_, b_) or new[a_][2] == "rail" and new[b_][2] == "rail":
                continue
            note(base(a_) + " (new-new)", dist(new[a_][0], new[a_][1], new[b_][:2]), base(b_), p)
    stem = lambda x: x if x in ("descent_arm", "descent_stop_post", "descent_stop") else x.rsplit("_", 1)[0]  # noqa: E731
    for n, (pa, za) in CHG.items():
        for m, ent in {**{x: y for x, y in oth.items() if x not in CHG}, **{x: v[:2] for x, v in new.items()}}.items():
            if designed(n, m) or ({stem(n), stem(base(m))} in ({"descent_arm", "descent_stop_post"}, {"descent_stop_post", "descent_stop"}, {"descent_arm", "frame_upper"}) and letter(n) == letter(base(m))):
                continue
            note(n, dist(pa, za, ent), base(m), p)
least_new = min(((v["d"], k, v["to"], v["pose"]) for k, v in CLR.items() if not k.startswith("descent")), key=lambda x: x[0])
say("least clearance, new parts:", least_new)
for k in sorted(CLR):
    say(f"  {k:44s} {CLR[k]['d']:8.2f} to {CLR[k]['to']} at {CLR[k]['pose']}")

# ---------------------------------------------------------------- stiffness
# per-bracket terms (N/mm). Basis noted per term; bands as factors (lo, hi) on stiffness.
I_SHS = (TUBE ** 4 - (TUBE - 2 * WALL) ** 4) / 12
J_SHS = 4 * ((TUBE - WALL) ** 2) ** 2 * WALL / (4 * (TUBE - WALL))
LEVER = B_OFF                                                     # carriage centre to the stabilizer mid-plane
L_POST = Z_LOCAL["stab_post"][1] - Z_LOCAL["stab_post"][0]
L_TOP = PARTS_LOCAL["stab_top"][0][3] - PARTS_LOCAL["stab_top"][0][2]
KTH = g("guide.carriage_ktheta") * 1000.0                         # N mm/rad
K_RAD = 200.0e3                                                   # carriage radial, N/mm (key source: about 200 N/um)
K_FLEX = 100.0e3                                                  # blade flexure in its plane, N/mm
K_RAILMNT = 40.0e3                                                # rail M4 into the 4 mm wall, two bolts at the block
JOINT_KROT = 3.0e8                                                # bolted SHS joint (4 x M6 on 50), N mm/rad
PLATE_KROT = 4.1e8                                                # plate on the block, 4 x M4 preloaded, N mm/rad
EAR_L = PARTS_LOCAL["stab_ear"][1][1] - 110.0                      # root (s 110) to the post centre (s 274): 189
EAR_W = PARTS_LOCAL["stab_ear"][1][3] - PARTS_LOCAL["stab_ear"][1][2]
I_EAR = EAR_TH * EAR_W ** 3 / 12
RING_EAR_I = RING_TH * g("ring.ear_thickness") ** 3 / 12
RING_EAR_L = R - g("ring.ear_s_in")
terms_stab = {
    "post bending (cantilever)": (3 * E_ST * I_SHS / L_POST ** 3, (0.9, 4.0)),
    "carriage pitch (k_theta / b^2)": (KTH / LEVER ** 2, (0.7, 1.3)),
    "post-top and top-plate joints (2)": (JOINT_KROT / 2 / LEVER ** 2, (0.33, 2.0)),
    "plate on block (4 x M4)": (PLATE_KROT / LEVER ** 2, (0.5, 1.5)),
    "top member bending (moment b F)": (E_ST * I_SHS / (L_TOP * LEVER ** 2), (0.9, 1.1)),
    "ear in-plane bending": (3 * E_ST * I_EAR / EAR_L ** 3, (0.7, 1.3)),
    "flexure blades": (K_FLEX, (0.5, 2.0)),
    "carriage radial": (K_RAD, (0.7, 1.3)),
    "rail mounting (M4 in 4 mm wall)": (K_RAILMNT, (0.5, 2.0)),
}
terms_ring = {
    "ring ear plate (12 x 12, t load)": (3 * E_ST * RING_EAR_I / RING_EAR_L ** 3, (0.7, 1.5)),
    "flexure blades": (K_FLEX, (0.5, 2.0)),
    "carriage radial": (K_RAD, (0.7, 1.3)),
    "rail mounting (M4 in 4 mm wall)": (K_RAILMNT, (0.5, 2.0)),
}


def series(terms, which=None):
    f = 0.0
    for nm, (k, band) in terms.items():
        m = 1.0 if which is None else band[which]
        f += 1.0 / (k * m)
    return 1.0 / f


kb = {"stab": [series(terms_stab, w) for w in (None, 0, 1)], "ring": [series(terms_ring, w) for w in (None, 0, 1)]}
say("bracket I, J (SHS 50x3):", round(I_SHS), round(J_SHS), "| post L", L_POST, "| top L", L_TOP, "| ear L", EAR_L)
for nm, (k, b) in terms_stab.items():
    say(f"  stab  {nm:36s} {k:12.1f} N/mm  share {kb['stab'][0] / k * 100:5.1f} %")
for nm, (k, b) in terms_ring.items():
    say(f"  ring  {nm:36s} {k:12.1f} N/mm  share {kb['ring'][0] / k * 100:5.1f} %")
say("per-bracket k (N/mm) nominal, lo, hi: stab", [round(x, 1) for x in kb["stab"]], "ring", [round(x, 1) for x in kb["ring"]])


# frame FE: three 60x60x4 columns fixed at the base, tops on a rigid tie ring (in-plane rigid body, no tilt) with the
# column-top rotational restraint per plane; brackets as springs from a rigid ring or stabilizer to a column node.
Z_BASE = S7["load"]["frame_upper_c"]["bbox"][2]
Z_TIE = S7["load"]["top_tie_plate"]["bbox"][2]
I_COL = g("frame_upper.member_I")
K_TOPROT = g("frame_upper.top_restraint_plate")


def frame_k(heights, lever, kb_n, foot_krot=None, npts=60):
    """Lateral stiffness (N/mm) of a rigid body tied to the three columns at heights[i] by tangential springs kb_n
    with a rigid arm `lever` below the column node; min over load directions. Returns (k_min, k_x, k_y)."""
    zs = sorted(set([Z_BASE, Z_TIE] + list(np.linspace(Z_BASE, Z_TIE, npts)) + list(heights.values())))
    nn = len(zs)
    cols = list(COL.items())
    # dof: per column, per plane (0 radial, 1 tangential), per node (w, th); then tie U, V, PHI; body X, Y, PSI
    nd = 3 * 2 * nn * 2
    iT, iB = nd, nd + 3
    N = nd + 6
    K = np.zeros((N, N))

    def d(ci, pl, n, q):
        return ((ci * 2 + pl) * nn + n) * 2 + q
    EI = E_ST * I_COL
    for ci in range(3):
        for pl in range(2):
            for n in range(nn - 1):
                L = zs[n + 1] - zs[n]
                ke = EI / L ** 3 * np.array([[12, 6 * L, -12, 6 * L], [6 * L, 4 * L * L, -6 * L, 2 * L * L],
                                             [-12, -6 * L, 12, -6 * L], [6 * L, 2 * L * L, -6 * L, 4 * L * L]])
                ix = [d(ci, pl, n, 0), d(ci, pl, n, 1), d(ci, pl, n + 1, 0), d(ci, pl, n + 1, 1)]
                K[np.ix_(ix, ix)] += ke
            # base
            K[d(ci, pl, 0, 0), d(ci, pl, 0, 0)] += 1e15
            K[d(ci, pl, 0, 1), d(ci, pl, 0, 1)] += 1e15 if foot_krot is None else foot_krot
            # top rotation restraint
            K[d(ci, pl, nn - 1, 1), d(ci, pl, nn - 1, 1)] += K_TOPROT
    PEN = 1e13
    for ci, (k, i) in enumerate(cols):
        th = math.radians(ANG[i])
        er = np.array([math.cos(th), math.sin(th)])
        et = SIDE[i] * np.array([-math.sin(th), math.cos(th)])
        p = R * er
        for pl, e in ((0, er), (1, et)):
            # w_top - (e . (U, V) + PHI * (p x e)) = 0  (penalty)
            v = np.zeros(N)
            v[d(ci, pl, nn - 1, 0)] = 1.0
            v[iT:iT + 2] = -e
            v[iT + 2] = -(p[0] * e[1] - p[1] * e[0])
            K += PEN * np.outer(v, v)
        # bracket spring: body point displacement along et minus (w_t(h) - lever * th_t(h))
        n = zs.index(heights[k])
        v = np.zeros(N)
        q = R * er + 40.0 * et
        v[iB:iB + 2] = et
        v[iB + 2] = q[0] * et[1] - q[1] * et[0]
        v[d(ci, 1, n, 0)] = -1.0
        v[d(ci, 1, n, 1)] = lever
        K += kb_n * np.outer(v, v)
    out = []
    for f in (np.array([1.0, 0, 0]), np.array([0, 1.0, 0])):
        F = np.zeros(N)
        F[iB:iB + 3] = f
        u = np.linalg.solve(K, F)
        out.append(1.0 / float(np.dot(f, u[iB:iB + 3])))
    return min(out), out[0], out[1]


def path_k(kind, foot_krot=None, kb_override=None):
    res = {}
    for p in POSES:
        if kind == "stab":
            h = TIP[p] + ZC_STAB
            lever = LEVER
        else:
            h = TIP[p] + RING_PAT + RING_TH / 2 - A_OFF
            lever = A_OFF
        heights = {k: h for k in COL}
        res[p] = frame_k(heights, lever, kb_override if kb_override is not None else kb[kind][0], foot_krot)[0]
    worst = min(res, key=res.get)
    return res, worst


STIFF = {}
for kind in ("stab", "ring"):
    res, worst = path_k(kind)
    rigid, _ = path_k(kind, kb_override=1e12)
    k_frame = rigid[worst]
    kfac = 1.5 * kb[kind][0]
    k_eff_frame = 1.0 / (1.0 / res[worst] - 1.0 / kfac)
    lo = path_k(kind, foot_krot=5e8, kb_override=kb[kind][1])[0][worst]
    hi = path_k(kind, kb_override=kb[kind][2])[0][worst]
    STIFF[kind] = {"by_pose_N_per_mm": {p: round(v, 1) for p, v in res.items()}, "worst_pose": worst,
                   "k_N_per_um": round(res[worst] / 1000, 4), "lo": round(lo / 1000, 4), "hi": round(hi / 1000, 4),
                   "bracket_N_per_mm": round(kb[kind][0], 1), "three_brackets_N_per_mm": round(kfac, 1),
                   "frame_rigid_brackets_N_per_mm": round(k_frame, 1), "frame_equiv_N_per_mm": round(k_eff_frame, 1),
                   "drift_um_100N": round(100.0 / res[worst] * 1000, 1), "drift_lo_hi_um": [round(100.0 / hi * 1000, 1), round(100.0 / lo * 1000, 1)]}
    say(kind, json.dumps(STIFF[kind]))

# a = b = 300 comparison (stroke 317 max): stabilizer path at lever 300, post shorter by 300
terms300 = copy.deepcopy(terms_stab)
L300 = L_POST - 300
terms300["post bending (cantilever)"] = (3 * E_ST * I_SHS / L300 ** 3, (0.9, 4.0))
for nm, lev in (("carriage pitch (k_theta / b^2)", KTH), ("post-top and top-plate joints (2)", JOINT_KROT / 2), ("plate on block (4 x M4)", PLATE_KROT)):
    terms300[nm] = (lev / 300.0 ** 2, terms300[nm][1])
terms300["top member bending (moment b F)"] = (E_ST * I_SHS / (L_TOP * 300.0 ** 2), (0.9, 1.1))
kb300 = series(terms300)
ZC300 = STAB_PAT + 300
res300 = {p: frame_k({k: TIP7[p] + ZC300 for k in COL}, 300.0, kb300)[0] for p in POSES}
STIFF["stab_b300"] = {"k_N_per_um": round(min(res300.values()) / 1000, 4), "bracket_N_per_mm": round(kb300, 1)}
say("stab path at b = 300:", STIFF["stab_b300"])

# ---------------------------------------------------------------- masses (kg)
RHO = 7.85e-6
A_SHS = TUBE ** 2 - (TUBE - 2 * WALL) ** 2
m_post = A_SHS * L_POST * RHO
m_top = A_SHS * L_TOP * RHO
ear_area = sum((r4[1] - r4[0]) * (r4[3] - r4[2]) for r4 in PARTS_LOCAL["stab_ear"]) - (130 - 90) * 0  # pieces abut at s 130
m_ear = ear_area * EAR_TH * RHO
pl = PARTS_LOCAL["stab_plate"][0]
m_plate = (pl[1] - pl[0]) * CL * PLATE_TH * RHO
m_fast = 0.15     # 4 M4, 8 M6, flexure blades and clamp bars per bracket, ASSUMED
m_bracket = m_post + m_top + m_ear + m_plate + m_fast
m_car = g("guide.carriage_mass")
link_len = RING_PAT - STAB_TOP
m_link = 3 * (math.pi / 4 * 6.8 ** 2 * (link_len + 40) * RHO + 0.03)   # M8 stress area dia approx, 2 nuts + 2 spherical washer pairs per end
W_stab_hung = g("stabilizer.mass") - 0.30 + 3 * (m_bracket + m_car)
MASS = {"post": round(m_post, 3), "top": round(m_top, 3), "ear": round(m_ear, 3), "plate": round(m_plate, 3), "fasteners": m_fast,
        "bracket_each": round(m_bracket, 3), "brackets_3": round(3 * m_bracket, 3), "stab_carriages_3": round(3 * m_car, 3),
        "links_3": round(m_link, 3), "stabilizer_hung_kg": round(W_stab_hung, 3),
        "R1_set_in_W": round(3 * (m_bracket + m_car) + m_link, 3), "steel_hanger_set_run7": 26.39,
        "dW_vs_run7_kg": round(3 * (m_bracket + m_car) + m_link - 26.39 - 0.0, 3)}
say("mass", MASS)
link_force = W_stab_hung * 9.81 / 3
say(f"link: W hung {W_stab_hung:.2f} kg, {link_force:.1f} N per rod, M8 stress {link_force / 36.6:.2f} MPa; length {link_len:.1f}")

# ---------------------------------------------------------------- candidate overlay leaves
def leaf(value, unit, source, status, expr=None):
    d = {"value": value, "unit": unit, "source": source, "status": status}
    if expr:
        d["expr"] = expr
    return d


def rr(x, n=4):
    return float(round(x, n))


SRC = f"{DES} R1"
st, rg = STIFF["stab"], STIFF["ring"]
K_STAB_EXPR = ("1 / (1 / (guide.path_factor * 1 / (1 / guide.k_stab_post + 1 / (guide.carriage_ktheta * 1000 / (guide.stab_bracket_offset * guide.stab_bracket_offset)) "
               "+ 2 * guide.stab_bracket_offset * guide.stab_bracket_offset / guide.stab_joint_krot + guide.stab_bracket_offset * guide.stab_bracket_offset / guide.stab_plate_krot "
               "+ guide.stab_top_length * guide.stab_bracket_offset * guide.stab_bracket_offset / (frame_upper.member_E * guide.stab_section_inertia) "
               "+ 1 / guide.k_stab_ear + 1 / guide.k_flexure + 1 / guide.k_carriage_radial + 1 / guide.k_rail_mount)) + 1 / guide.k_frame_stab) / 1000")
K_RING_EXPR = ("1 / (1 / (guide.path_factor * 1 / (1 / guide.k_ring_ear + 1 / guide.k_flexure + 1 / guide.k_carriage_radial + 1 / guide.k_rail_mount)) "
               "+ 1 / guide.k_frame_ring) / 1000")
keys = {
    "guide.rail_length": leaf(RAIL_LEN, "mm", f"HGR15 cut from the 1200 kit rail (DECLARED kit), hole ends 35 + 13 x 60 + 35; top at park + top stop + half block + margin, bottom 10 above the run-7 descent-arm top ({SRC} 1)", "DECLARED"),
    "guide.kit_rail_length": leaf(1200.0, "mm", "iMetrx kit, 2 x HGR15 1200 + 4 x HGH15CA per kit, two kits bought (Detail 12.3 item 3 R1); measure on arrival", "DECLARED"),
    "guide.block_length_listing": leaf(41.4, "mm", "kit listing block length; the model keeps guide.carriage_length 61.4 (HGH15CA catalogue overall length with end seals); confirm on arrival", "DECLARED"),
    "guide.ring_bracket_offset": leaf(A_OFF, "mm", f"lift ring carriage centre below the ring mid-plane: 0, the carriage stays on the run-7 ear (S6 carriage_*, ring_ear_*) ({SRC} 1; ruling item: the human set a = b = 300)", "DECLARED"),
    "guide.stab_bracket_offset": leaf(B_OFF, "mm", f"stabilizer carriage centre above the stabilizer mid-plane; a + b = 600 kept, split 0 / 600 so the rail stays above the descent arms ({SRC} 1; ruling item)", "DECLARED"),
    "guide.carriage_separation": leaf(S_SEP, "mm", "S: ring mid-plane to stabilizer mid-plane (run-7 solids 758.000, MEASURED)", "DERIVED",
                                      "ring.position_above_tip + ring.thickness / 2 - stabilizer.position_above_tip"),
    "guide.stroke": leaf(STROKE, "mm", "design stroke capture_end to park, human ruling 2026-12-06 ('just pick a number and lets go with it'); geometric max 615.6 with park fixed, limited by the rail bottom over descent_arm_*", "DECLARED"),
    "guide.path_factor": leaf(1.5, "", "three tangential constraints at 120 deg: sum of cos^2 = 3/2 in any lateral direction", "DERIVED"),
    "guide.stab_section_inertia": leaf(rr(I_SHS, 1), "mm4", "steel SHS 50 x 50 x 3 (EN 10219), square corners", "DERIVED"),
    "guide.k_stab_post": leaf(rr(terms_stab["post bending (cantilever)"][0], 2), "N/mm", f"post as a cantilever from the top member, free length {L_POST:.1f}, load at the ear (flexure at the ear root: no moment)", "DERIVED",
                              f"3 * frame_upper.member_E * guide.stab_section_inertia / ({L_POST:g} * {L_POST:g} * {L_POST:g})"),
    "guide.stab_joint_krot": leaf(JOINT_KROT, "N mm/rad", "bolted SHS joint, 4 x M6 8.8 on a 50 pattern through 8 mm end plates, preloaded; band 1e8 to 6e8", "ASSUMED"),
    "guide.stab_plate_krot": leaf(PLATE_KROT, "N mm/rad", "10 mm plate on the HGH15CA top face, 4 x M4 12.9 at 26 x 26, joint closed at 40 N m (preload 4 x 4.0 kN); band x0.5 to x1.5", "ASSUMED"),
    "guide.stab_top_length": leaf(L_TOP, "mm", "top member SHS 50 x 50 x 3 along t from the plate (t 68) to the post outer face (t 175)", "DECLARED"),
    "guide.k_stab_ear": leaf(rr(terms_stab["ear in-plane bending"][0], 1), "N/mm", f"ear plate {EAR_TH:g} thick, {EAR_W:g} wide, in-plane cantilever {EAR_L:g} from the root", "DERIVED",
                             f"3 * frame_upper.member_E * {EAR_TH:g} * {EAR_W:g} * {EAR_W:g} * {EAR_W:g} / 12 / ({EAR_L:g} * {EAR_L:g} * {EAR_L:g})"),
    "guide.k_flexure": leaf(K_FLEX, "N/mm", "two spring-steel blades 0.5 x 20, 20 free, loaded in their plane (radial freedom only), as the run-7 ring ear flexure; band x0.5 to x2", "ASSUMED"),
    "guide.k_carriage_radial": leaf(K_RAD, "N/mm", "HGH15CA class radial rigidity about 200 N/um (guide.carriage_ktheta source); band x0.7 to x1.3", "ASSUMED"),
    "guide.k_rail_mount": leaf(K_RAILMNT, "N/mm", "HGR15 on the 60 x 60 x 4 column face, M4 at 60 pitch tapped in the 4 mm wall (blind rivet nut alternative); two bolts under the block, wall bending and thread; band x0.5 to x2", "ASSUMED"),
    "guide.k_ring_ear": leaf(rr(terms_ring["ring ear plate (12 x 12, t load)"][0], 1), "N/mm", f"S6 ring ear 12 (t) x 12 (z), tangential load, cantilever {RING_EAR_L:g} from s ring.ear_s_in to the carriage centre", "DERIVED",
                             f"3 * frame_upper.member_E * ring.thickness * ring.ear_thickness * ring.ear_thickness * ring.ear_thickness / 12 / ((frame_upper.radius - ring.ear_s_in) * (frame_upper.radius - ring.ear_s_in) * (frame_upper.radius - ring.ear_s_in))"),
    "guide.k_frame_stab": leaf(rr(st["frame_equiv_N_per_mm"], 2), "N/mm", f"frame FE ({SRC} 4): three 60 x 60 x 4 columns, fixed feet, tie-ring tops (frame_upper.top_restraint_plate), lateral load on the stabilizer at its worst pose ({st['worst_pose']}); series-equivalent of the frame given the bracket springs", "DERIVED"),
    "guide.k_frame_ring": leaf(rr(rg["frame_equiv_N_per_mm"], 2), "N/mm", f"as k_frame_stab, ring carriages at the ring mid-plane, worst pose {rg['worst_pose']}", "DERIVED"),
    "guide.stiffness_stabilizer_frame": leaf(st["k_N_per_um"], "N/um", f"stabilizer-to-frame lateral stiffness at the roller plane, worst pose {st['worst_pose']}, band {st['lo']} to {st['hi']} ({SRC} 4)", "DERIVED", K_STAB_EXPR),
    "guide.stiffness_ring_frame": leaf(rg["k_N_per_um"], "N/um", f"ring-to-frame lateral stiffness at the ring mid-plane, worst pose {rg['worst_pose']}, band {rg['lo']} to {rg['hi']} ({SRC} 4)", "DERIVED", K_RING_EXPR),
    "link.form": leaf("three M8 steel threaded rods (class 4.6, zinc), vertical at r 150 under the ring at 90 / 210 / 330 (pinion.angle), ring underside to stabilizer top; spherical washer pairs (DIN 6319 C/D) and two nuts each end; tension only, no lateral role; length set by the nuts to level the stabilizer", "", f"{SRC} 5; Detail 12.3 item 3 R1 (the Engineer picks the form)", "DECLARED"),
    "link.count": leaf(3, "", "one per pinion azimuth", "DECLARED"),
    "link.rod_d": leaf(LINK_D, "mm", "M8", "DECLARED"),
    "link.radius": leaf(LINK_R, "mm", "inside the stabilizer ring (r 100 to 165) and the ring (bore r 130); D9 hole in each", "DECLARED"),
    "link.angle": leaf(list(LINK_ANG), "deg", "pinion.angle", "DECLARED"),
    "link.length": leaf(rr(link_len, 2), "mm", "ring underside to stabilizer top", "DERIVED",
                        "ring.position_above_tip - stabilizer.position_above_tip - stabilizer.ring_thickness / 2"),
    "link.mass": leaf(rr(m_link, 3), "kg", "three rods + 12 nuts + 6 spherical washer pairs; in W", "DERIVED"),
    "stab_bracket.mass": leaf(rr(3 * m_bracket, 3), "kg", f"three brackets: post {m_post:.3f}, top {m_top:.3f}, ear {m_ear:.3f}, plate {m_plate:.3f}, fasteners and flexure {m_fast} each; in W (hung on the link)", "DERIVED"),
    "stab_bracket.form": leaf("per rail: 10 mm plate on the stabilizer carriage top face (4 x M4), SHS 50 x 50 x 3 top member along t, SHS 50 x 50 x 3 post down to a 15 mm ear plate on the stabilizer top; ear bolted to the stabilizer through a two-blade radial flexure; all joints bolted (M6 8.8 through 8 mm end plates welded-free: end plates bolted through tube-wall crush sleeves), no welding", "", f"{SRC} 2, 4", "DECLARED"),
    "stabilizer.stiffness_min": leaf(SMIN_PLACEHOLDER, "N/um", "PLACEHOLDER: the orchestrator replaces it with the Systems Engineer's k_min (step12.3_systems_engineer.md); applies to both frame paths", "ASSUMED"),
    "hanger.residual_stiffness_min": leaf("NO ROLE: retired with the triangle hanger (Detail 12.3 item 3 R1)", "", "orchestrator, 2026-12-06; the R1 paths gate on stabilizer.stiffness_min directly", "DECLARED"),
}
PENDING = {
    "_note": "stroke-ruling keys (human, 2026-12-06: stroke 600). Not leaves: the orchestrator confirms before the build applies them. capture_end rises 175.00; load, start, park, top_stop stay.",
    "stop.height_z": leaf(rr(g("stop.height_z") + CE_UP, 2), "mm", f"capture_end tip raised {CE_UP:.2f} so park - capture_end = guide.stroke 600 (was 184.84 = collar top + g_stop)", "DERIVED"),
    "upper.travel_max": leaf(rr(g("upper.travel_max") - CE_UP, 2), "mm", "start - capture_end with start unchanged (was 650, human 2026-11-24)", "DERIVED"),
    "stop.height_range": leaf([rr(x + CE_UP, 2) for x in g("stop.height_range")], "mm", "both ends raised with stop.height_z; stop.start_z = height_range + travel_max unchanged", "DERIVED"),
}


# check every expr evaluates to its value under the layered params
Pl = SL.Params()
Pl.leaves = {**Pl.leaves, **keys}
for k, lf in keys.items():
    if lf.get("expr"):
        v = C.eval_expr(lf["expr"], Pl, {})
        say(f"expr {k}: value {lf['value']} eval {v:.6g} {'OK' if abs(v - lf['value']) <= 0.005 * abs(lf['value']) + 1e-9 else 'MISMATCH'}")

# ---------------------------------------------------------------- candidate design rows
NB = []


def row(id_, role, sketch, kind, name, shape, keys_, z_rule, plan=None, place=None, extra=None):
    r = {"id": id_, "sketch": sketch, "role": role, "name": name, "shape": shape, "kind": kind, "axis": None if kind != "cylinder" else "Z",
         "projection": "rectangle", "keys": keys_, "z_rule": z_rule, "moves": role not in ("rail",) and not id_.startswith("descent"),
         "chain": ["lateral"] if role != "link" else ["weight"], "label": None, "sense": [], "revision": "12.3",
         "source": f"{SRC}", "status": "DECLARED"}
    if plan is not None:
        r["plan_poly"] = plan
    if place is not None:
        r["place"] = place
    if extra:
        r.update(extra)
    return r


s6r, HOST = {}, {}
for sk in ("s4", "s3", "s6", "s2", "s1"):
    for r_ in yaml.safe_load(open(os.path.join(ROOT, "docs", "sketches", f"{sk}_spec.yaml"), encoding="utf-8"))["features"]:
        if r_["id"] not in s6r:
            s6r[r_["id"]], HOST[r_["id"]] = r_, sk
RAIL_ZMAX = "park_tip + ring.position_above_tip + ring.thickness / 2 + guide.carriage_length / 2 + jackscrew.top_stop_overtravel + guide.rail_end_margin"
ZSTAB = "tip + stabilizer.position_above_tip + guide.stab_bracket_offset"
ROWS = []
GK = ["guide.stab_bracket_offset", "guide.carriage_length", "stabilizer.position_above_tip", "jackscrew.angle", "guide.rail_side"]
for k, i in COL.items():
    rs = copy.deepcopy(s6r[f"rail_{k}"])
    ROWS.append(row(f"rail_{k}", "rail", HOST[f"rail_{k}"], "prism", "guide rail",
                    f"HGR15 rail from the kit, cut to guide.rail_length 850 (hole ends 35 / 35 on the 60 pitch), on the column {k} rail-side face as run 7; top at park + top stop + half block + margin (unchanged), bottom 10 above descent_arm_{k}; carries the lift ring carriage carriage_{k} and the stabilizer carriage stab_carriage_{k}",
                    rs["keys"] + ["guide.rail_length"], {"z_min": f"{RAIL_ZMAX} - guide.rail_length", "z_max": RAIL_ZMAX}, place=rs["place"]))
    cs = copy.deepcopy(s6r[f"carriage_{k}"])
    ROWS.append(row(f"stab_carriage_{k}", "stab_carriage", "s6", "prism", "stabilizer carriage",
                    f"HGH15CA block on rail_{k}, centre guide.stab_bracket_offset 600 above the stabilizer mid-plane (158 below the lift ring carriage centre, 96.6 clear); carries stab_plate_{k}; moves with the stabilizer",
                    cs["keys"] + GK, {"z_min": f"{ZSTAB} - guide.carriage_length / 2", "z_max": f"{ZSTAB} + guide.carriage_length / 2"}, place=cs["place"], extra={"rail": f"rail_{k}"}))
    defs = {
        "stab_plate": ("plate", "stabilizer carriage plate", "steel plate 10 x 50 x 61.4 on the block top face, 4 x M4 12.9 (26 x 26), two M6 to the top member", Z_LOCAL["stab_plate"]),
        "stab_top": ("prism", "stabilizer bracket top member", "SHS 50 x 50 x 3 along t from the plate (t 68) to over the post (t 175), at the carriage height; bolted end plates", Z_LOCAL["stab_top"]),
        "stab_post": ("prism", "stabilizer bracket post", f"SHS 50 x 50 x 3 vertical, t 125 to 175, s 249 to 299 in column {k} coordinates, ear top to the top member ({L_POST:.0f} long); bolted end plates", Z_LOCAL["stab_post"]),
        "stab_ear": ("plate", "stabilizer ear", "steel plate 15 thick in two pieces: root s 90 to 130, t 40 to 135 on the stabilizer top (radial flexure under the root, not drawn); arm t 125 to 175 out to s 299 under the post; clear of the rollers, node blocks, descent stop and lift train", Z_LOCAL["stab_ear"]),
    }
    for nm, (kind, name, shape, (z0, z1)) in defs.items():
        lo = f"tip + {z0:g}".replace("+ -", "- ")
        hi = f"tip + {z1:g}"
        zr = {"z_min": f"tip + stabilizer.position_above_tip + guide.stab_bracket_offset - {ZC_STAB - z0:g}" if nm != "stab_ear" and nm != "stab_post" else
              f"tip + stabilizer.position_above_tip + stabilizer.ring_thickness / 2" + (f" + {EAR_TH:g}" if nm == "stab_post" else ""),
              "z_max": f"tip + stabilizer.position_above_tip + guide.stab_bracket_offset + {z1 - ZC_STAB:g}" if nm != "stab_ear" else
              f"tip + stabilizer.position_above_tip + stabilizer.ring_thickness / 2 + {EAR_TH:g}"}
        ROWS.append(row(f"{nm}_{k}", "bracket", "s6", kind, name, shape, GK + ["stabilizer.ring_thickness"], zr,
                        plan=[rect_expr(i, r4) for r4 in PARTS_LOCAL[nm]]))
    # changed Sean rows: z only, plan from the S6 row
    arm = copy.deepcopy(s6r[dsid("descent_arm", k)])
    ROWS.append(row(dsid("descent_arm", k), "other", HOST[dsid("descent_arm", k)], arm["kind"], arm["name"], arm["shape"] + " | 12.3 R1: z held 10 under the cut rail bottom (run-7 height + 1.40), not tied to the raised capture_end",
                    arm["keys"] + ["guide.rail_length"], {"z_min": f"{RAIL_ZMAX} - guide.rail_length - frame_upper.descent_arm_gap - frame_upper.descent_arm_thickness",
                                                          "z_max": f"{RAIL_ZMAX} - guide.rail_length - frame_upper.descent_arm_gap"},
                    plan=arm.get("plan_poly"), place=arm.get("place")))
    post = copy.deepcopy(s6r[dsid("descent_stop_post", k)])
    ROWS.append(row(dsid("descent_stop_post", k), "other", HOST[dsid("descent_stop_post", k)], post["kind"], post["name"], post["shape"] + " | 12.3 R1: post from the arm top up to the pad raised with capture_end (+175.00)",
                    post["keys"] + ["guide.rail_length"], {"z_min": f"{RAIL_ZMAX} - guide.rail_length - frame_upper.descent_arm_gap", "z_max": "ring_bottom_low - stop.pad_thickness"},
                    plan=post.get("plan_poly"), place=post.get("place")))
for j, a in enumerate(LINK_ANG):
    ROWS.append(row(f"link_{int(a)}", "link", "s6", "cylinder", "stabilizer link rod",
                    f"M8 steel threaded rod at r 150, theta {a:g}, ring underside to stabilizer top, spherical washers and double nuts each end; vertical load only",
                    ["link.radius", "link.angle", "link.rod_d", "ring.position_above_tip", "stabilizer.position_above_tip", "stabilizer.ring_thickness"],
                    {"z_min": "tip + stabilizer.position_above_tip + stabilizer.ring_thickness / 2", "z_max": "ring_bottom"},
                    place={"r_in": "link.radius", "r_out": "link.radius", "theta": f"link.angle[{j}]", "half_width": "link.rod_d / 2", "footprint": "round"}))
for r_ in ROWS:
    r_["neighbours"] = []

# verify the row plan expressions against the numeric polygons
for r_ in ROWS:
    if r_.get("plan_poly") and r_["role"] == "bracket":
        nm, k = r_["id"].rsplit("_", 1)
        for j, pc in enumerate(r_["plan_poly"]):
            pts = [tuple(C.eval_expr(e, Pl, {}) for e in pt) for pt in pc]
            ref = rect_world(COL[k], PARTS_LOCAL[nm][j])
            if Polygon(pts).symmetric_difference(ref).area > 1e-6:
                say("PLAN MISMATCH", r_["id"], j)

with open(os.path.join(HERE, "design_rows_R1.yaml"), "w", encoding="utf-8") as fh:
    fh.write("# Step 12.3 R1 candidate design rows (The Engineer, 2026-12-06). Input for sub-step 4 (design_12.3.yaml rows:).\n"
             "# Spec-row schema; plan corners in column-local (s, t) through jackscrew.angle[i] and guide.rail_side[i].\n"
             "# Requires the overlay leaves in overlay_keys_R1.yaml and the stroke keys under pending_stroke_keys.\n")
    yaml.safe_dump({"rows": ROWS}, fh, sort_keys=False, width=200, allow_unicode=True)
with open(os.path.join(HERE, "overlay_keys_R1.yaml"), "w", encoding="utf-8") as fh:
    fh.write("# Step 12.3 R1 candidate overlay keys (The Engineer, 2026-12-06). The build assembles proposed_overlay_12.3.yaml from leaves:.\n")
    yaml.safe_dump({"_note": "R1 rail-guided stabilizer; stabilizer.stiffness_min is a placeholder", "leaves": keys, "pending_stroke_keys": PENDING},
                   fh, sort_keys=False, width=200, allow_unicode=True)

# ---------------------------------------------------------------- run the signed suite's R1 failure functions on the candidates
import importlib  # noqa: E402
T = importlib.import_module("test_sketch3d")
ovl_all = {**keys, **{k: v for k, v in PENDING.items() if not k.startswith("_")}}
T.overlay13 = lambda: ovl_all
T.params13 = lambda: T.layered(ovl_all)
T.design = lambda: {"rows": ROWS}
CHECKS = {}


def emulate_present():
    pres = {}
    for p in POSES:
        d = {}
        for n, (poly, (z0, z1), role) in NEW[p].items():
            b = base(n)
            x0, y0, x1, y1 = poly.bounds
            if b in d:
                bb = d[b]["bbox"]
                x0, y0, z0_, x1, y1, z1_ = min(x0, bb[0]), min(y0, bb[1]), min(z0, bb[2]), max(x1, bb[3]), max(y1, bb[4]), max(z1, bb[5])
                d[b]["bbox"] = [x0, y0, z0_, x1, y1, z1_]
                continue
            vol = RW * RH * (z1 - z0) if role == "rail" else poly.area * (z1 - z0)
            d[b] = {"id": b, "bbox": [x0, y0, z0, x1, y1, z1], "volume": vol, "is_valid": True}
        for k in COL:
            s = copy.deepcopy(S7[p][f"carriage_{k}"])
            dz = TIP[p] - TIP7[p]
            s["bbox"][2] += dz
            s["bbox"][5] += dz
            d[f"carriage_{k}"] = s
        pres[p] = d
    return pres


pres = emulate_present()
CHECKS["t1234_rail_failures"] = T.t1234_rail_failures(pres)
CHECKS["t1234_new_failures"] = T.t1234_new_failures(pres)
# control carriage_off_rail, in-test logic on the emulated solids
c = T.stab_carriages()["rail_a"][0]
bp = copy.deepcopy(pres)
s = bp[T.CONTROL_POSE][c]
z0 = pres[T.CONTROL_POSE]["rail_a"]["bbox"][2]
dz = s["bbox"][5] - (z0 - 1.0)
s["bbox"] = s["bbox"][:2] + [s["bbox"][2] - dz] + s["bbox"][3:5] + [s["bbox"][5] - dz]
got = [b for b in T.t1234_rail_failures(bp) if b not in CHECKS["t1234_rail_failures"]]
CHECKS["control_carriage_off_rail_fires"] = any(b.startswith(f"{c} {T.CONTROL_POSE}: off rail_a") for b in got) and not [b for b in got if not b.startswith(c)]
hd_path = os.path.join(ROOT, DES)
hd = open(hd_path, encoding="utf-8").read() if os.path.isfile(hd_path) else ""
CHECKS["t1233_failures"] = T.t1233_failures(keys, hd)
k_ = T.K_PATHS["stabilizer-to-frame"]
kk = T.expr_keys(keys[k_]["expr"], T.layered(keys))
lf = copy.deepcopy(keys.get(kk[0]) or T.params().leaves[kk[0]])
lf["value"] = T.layered(keys).get(kk[0]) * 2
got = [b for b in T.t1233_failures({**keys, kk[0]: lf}, hd) if b not in CHECKS["t1233_failures"]]
CHECKS["control_overlay_stale_fires"] = any(b.startswith(k_) for b in got)
CHECKS["control_overlay_stale_key"] = kk[0]
# stale keys downstream of the pending stroke keys (what the build must re-set if it applies them)
stale = []
Pp = T.layered(ovl_all)
for kname, lf2 in T.params().leaves.items():
    if kname in ovl_all or not isinstance(lf2, dict) or not lf2.get("expr"):
        continue
    if any(T._refs_key(lf2["expr"], o) for o in PENDING if not o.startswith("_")):
        try:
            v = C.eval_expr(lf2["expr"], Pp, {})
            if T.num(Pp.get(kname)) and not T.close(v, Pp.get(kname)):
                stale.append((kname, Pp.get(kname), round(v, 3)))
        except Exception as e:  # noqa: BLE001
            stale.append((kname, "expr error", str(e)[:60]))
CHECKS["stale_under_pending_stroke_keys"] = stale
for k, v in CHECKS.items():
    say("CHECK", k, json.dumps(v, default=str)[:600])

json.dump({"travel": {"stroke": STROKE, "ce_up": CE_UP, "tips_z_S": TIP, "tips_run7_z_S": TIP7, "rail_z_S": [RAIL_BOT, RAIL_TOP],
                      "usable_face": USABLE, "S": S_SEP, "S_measured": S_SEP_M, "spare_bottom": spare_bot, "spare_top": spare_top,
                      "max_stroke": max_stroke_b, "formula_two_blocks": formula_2blk, "formula_one_block": formula_1blk,
                      "trade": TRADE, "rail_bottom_needed_a300_b300": rail_bot_300, "centre_gap": centre_gap},
           "clearance": CLR, "least_new": least_new, "stiffness": STIFF,
           "terms_stab": {k: v[0] for k, v in terms_stab.items()}, "terms_ring": {k: v[0] for k, v in terms_ring.items()},
           "mass": MASS, "checks": CHECKS}, open(os.path.join(HERE, "r1_layout.json"), "w"), indent=1, default=str)
say("SENTINEL r1_layout.py done")
open(os.path.join(HERE, "r1_layout.log"), "w", encoding="utf-8").write("\n".join(log) + "\n")
