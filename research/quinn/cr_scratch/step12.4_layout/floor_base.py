"""Step 12.4 Rerun: floor contact (orchestrator ruling 2026-12-07 on sub-step 4).

The free_base.py model held the jig at one point (the stand node): the whole jig cantilevered off the hub, so the
overturning couple F*H had to cross the hub in arm bending and torsion. The jig sits on the floor under its own weight:
here each column foot bears on the floor (compression-only, preloaded by its share of the jig weight), laterally by
friction (mu 0.3, ASSUMED). The stand node stays a node of member C. The side load is applied as a pair: +F on the ring
(stabilizer) body, -F at the stand node (the core reacts the cutter there). Path stiffness = F / relative displacement
of the body and the stand node along F, worst direction (largest eigenvalue of the 2 x 2 compliance), worst pose.

Base: the R2-7 30-6060 star with the printed node wedges (K_JPR, base_layout.py), the column foot plates bolted to the
arm tops (member x10 over the plate, R2-7), printed gussets at the column feet (not counted). Bands as base_layout.py
BAND (lo: node joints x0.3, J x0.5) with the bracket chain low (3b) and the floor contact x0.3.

Uplift: self-weight preload (DERIVED masses below) plus the design side load 100 N (Detail 2, ASSUMED) at every pose,
worst direction swept in 5 deg steps: no foot contact point may go below zero compression; friction |H| <= mu N per foot.

Writes floor_base.json and floor_base.log. Run from this folder: python floor_base.py
"""
import io, json, math, contextlib, pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
LOG = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); LOG.append(s)

# ---------------------------------------------------------------- FE, jig model and STAR plan from free_base.py (R1 solids from out_r1/)
_fb = (HERE / "free_base.py").read_text(encoding="utf-8")
_fb = _fb[:_fb.index("# ---------------------------------------------------------------- 1. why")]
_fb = _fb.replace("_src[:_cut]", "_src[:_cut].replace('S3D / \"out\" / f\"solids_', 'S3D / \"out_r1\" / f\"solids_')")
# jig_k: floor supports in place of the one-point clamp, and return the assembled model for the load-pair solves
_fb = _fb.replace("""        cm, cs = base['clamp']
        fe.ground(mnodes[cm][round(cs, 4)])""", """        cm, cs = base['clamp']
        SN = mnodes[cm][round(cs, 4)]
        SUP = []
        if base.get('floor'):
            FLR = base['floor']
            for k_, f_ in base['feet'].items():
                for d_ in (-90.0, 0.0, 90.0):
                    n_ = mnodes[f_[1]][round(f_[2] + d_, 4)]
                    fe.ground(n_, dofs=(2,), k=FLR['kv'] * band.get('floor', 1.0)); SUP.append((k_, n_, 'v', d_))
                n_ = mnodes[f_[1]][round(f_[2], 4)]
                fe.ground(n_, dofs=(0, 1), k=FLR['kh']); SUP.append((k_, n_, 'h', 0.0))
        else:
            fe.ground(SN)""")
_fb = _fb.replace("""    K = fe.assemble()
    out = []""", """    K = fe.assemble()
    if base is not None and base.get('floor'):
        return fe, K, Bn, SN, SUP, cols
    out = []""")
G = {"__name__": "floor_base", "__file__": str(HERE / "free_base.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(_fb, "free_base.py", "exec"), G)
g, KB, star, section, jig_k, FEc = G["g"], G["KB"], G["star"], G["section"], G["jig_k"], G["FE"]
R, BACK, S_AX, MEND = G["R"], G["BACK"], G["S_AX"], G["MEND"]
from base_layout import K_JPR, BAND  # noqa: E402

MU = 0.3                       # floor friction, ASSUMED (orchestrator ruling)
KV = 1.0e6                     # N/mm per floor contact point under the arm (60 wide 6060 bottom face on concrete), ASSUMED; band x0.3
KH = 1.0e6                     # N/mm lateral (friction, stick) at each foot centre, ASSUMED
F_SIDE = 100.0                 # N, design side load (Detail 2, ASSUMED; the 0.143 requirement basis)
GRAV = 9.81e-3                 # N per gram -> N per kg x 1e-3: loads in N with masses in kg x 9.81

# ---------------------------------------------------------------- jig mass (DERIVED, lower bound: core, printed parts, fasteners left out)
import sys  # noqa: E402
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "research/quinn/sketch3d"))
import s3d_plan as SP  # noqa: E402
P = SP.params13()
L_COL = g["Z_TIE"] - g["Z_BASE"]
M_AXIS = {k: P.get(k) for k in ("drill.mass", "ring.mass", "stabilizer.mass", "gear.mass", "bearing.mass", "frame_upper.tie_box_mass")}
M_AXIS["pinion motors 3 x pinion.motor_mass"] = 3 * P.get("pinion.motor_mass")
M_COL_EACH = {"column tube (A 896 x L x 7850)": 896.0 * L_COL * 7.85e-6, "HGR15 rails (two runs, 1.47 kg/m, ASSUMED catalogue)": 1.47 * 1.4,
              "lift motor liftmotor.mass": P.get("liftmotor.mass"), "foot plate frame_upper.foot_plate_mass": P.get("frame_upper.foot_plate_mass")}
M_HUB = {"base arms 30-6060 (profile.mass_per_m_catalog x 1.315 m)": P.get("profile.mass_per_m_catalog") * (0.55996 + 2 * 0.37768),
         "load cell fixed set loadcell.fixed_mass_total": P.get("loadcell.fixed_mass_total")}
W_AXIS, W_COL, W_HUB = sum(M_AXIS.values()), sum(M_COL_EACH.values()), sum(M_HUB.values())
M_TOT = W_AXIS + 3 * W_COL + W_HUB
say(f"mass (DERIVED, lower bound): axis {W_AXIS:.1f} kg {json.dumps({k: round(v, 2) for k, v in M_AXIS.items()})}")
say(f"  per column {W_COL:.1f} kg {json.dumps({k: round(v, 2) for k, v in M_COL_EACH.items()})}; hub {W_HUB:.1f} kg; total {M_TOT:.1f} kg ({M_TOT * 9.81:.0f} N)")

# ---------------------------------------------------------------- model and solves
section("6060")

def base_floor():
    b = star(K_JPR, 10 * K_JPR)
    b["floor"] = {"kv": KV, "kh": KH}
    return b

def build(kind, pose, band_name):
    bf = dict(BAND[band_name]); bf["floor"] = 0.3 if band_name == "lo" else 1.0
    kb = KB[kind][1 if band_name == "lo" else 0]
    fe, K, Bn, SN, SUP, cols = jig_k(g, base_floor(), kind, pose, kb, band=bf)
    return {"fe": fe, "K": K, "Bn": Bn, "SN": SN, "SUP": SUP, "cols": cols, "kv": KV * bf["floor"]}

def gravity(m, ballast=0.0):
    F = np.zeros(m["K"].shape[0])
    for c in m["cols"].values():
        zs = sorted(c[4])
        F[6 * c[4][zs[-1]] + 2] -= W_AXIS / 3 * 9.81          # axis masses: tie, drill, rings, gear into the column tops (3-fold)
        F[6 * c[4][zs[len(zs) // 2]] + 2] -= W_COL * 9.81     # column, rails, motor, foot plate at mid height
    F[6 * m["SN"] + 2] -= (W_HUB + ballast) * 9.81             # base arms, load-cell set, ballast at the stand node
    return F

def pair(m, th):
    F = np.zeros(m["K"].shape[0]); c, s_ = math.cos(math.radians(th)), math.sin(math.radians(th))
    F[6 * m["Bn"]], F[6 * m["Bn"] + 1] = c, s_
    F[6 * m["SN"]], F[6 * m["SN"] + 1] = -c, -s_
    return F

def contact_solve(m, F):
    """compression-only vertical floor points and Coulomb friction at the foot centres, by active set:
    a point leaves when its reaction goes tensile and returns when it would penetrate; a foot slips when its lateral
    reaction exceeds mu N and then carries mu N against its slip direction. Returns u, active flags, vertical reactions
    per point (N, compression +), vertical support list, slipping feet."""
    K0 = m["K"]; vs = [(k_, n_, d_) for k_, n_, t_, d_ in m["SUP"] if t_ == "v"]
    hs = {k_: n_ for k_, n_, t_, d_ in m["SUP"] if t_ == "h"}
    act = [True] * len(vs); slip = {}
    for _ in range(60):
        K = K0.copy(); Fx = F.copy()
        for a, (k_, n_, d_) in zip(act, vs):
            if not a:
                K[6 * n_ + 2, 6 * n_ + 2] -= m["kv"]
        for k_, dirv in slip.items():
            n_ = hs[k_]
            for j in (0, 1):
                K[6 * n_ + j, 6 * n_ + j] -= KH - 1.0          # slipping: stick spring off (1 N/mm left, numerical)
                Fx[6 * n_ + j] -= dirv[2] * dirv[j]            # friction mu N against the slip
        u = np.linalg.solve(K, Fx)
        r = [-m["kv"] * u[6 * n_ + 2] for (k_, n_, d_) in vs]
        new = [(a and rr >= 0) or (not a and u[6 * n_ + 2] < 0) for a, rr, (k_, n_, d_) in zip(act, r, vs)]
        Nf = {}
        for a, rr, (k_, n_, d_) in zip(new, r, vs):
            Nf[k_] = Nf.get(k_, 0.0) + (rr if a else 0.0)
        nslip = {}
        for k_, n_ in hs.items():
            ux, uy = u[6 * n_], u[6 * n_ + 1]
            cap = MU * max(Nf[k_], 0.0)
            if k_ in slip:
                d = math.hypot(ux, uy)
                if d > 1e-9:
                    nslip[k_] = (ux / d, uy / d, cap)
            elif KH * math.hypot(ux, uy) > cap:
                d = math.hypot(ux, uy)
                nslip[k_] = (ux / d, uy / d, cap)
        same = new == act and set(nslip) == set(slip) and all(abs(nslip[k][0] - slip[k][0]) + abs(nslip[k][1] - slip[k][1]) < 1e-3 for k in slip)
        act, slip = new, nslip
        if same:
            break
    return u, act, [rr if a else 0.0 for a, rr in zip(act, r)], vs, sorted(slip)

def rel(m, u, th):
    c, s_ = math.cos(math.radians(th)), math.sin(math.radians(th))
    return c * (u[6 * m["Bn"]] - u[6 * m["SN"]]) + s_ * (u[6 * m["Bn"] + 1] - u[6 * m["SN"] + 1])

def sweep(m, ballast=0.0, thetas=range(0, 360, 5)):
    """secant stiffness at the design side load (N/um), worst direction, plus the contact state there and the least foot total."""
    Fg = gravity(m, ballast)
    ug, actg, rg, vs, _ = contact_solve(m, Fg)
    worst = None; least_foot = None; slips = set()
    lin = []
    for th in thetas:
        u, act, r, _, sl = contact_solve(m, Fg + F_SIDE * pair(m, th))
        slips |= set(sl)
        k = F_SIDE / rel(m, u - ug, th) / 1000
        ul = np.linalg.solve(m["K"], pair(m, th)); lin.append(1 / rel(m, ul, th) / 1000)
        feet = {}
        for (k_, n_, d_), rr in zip(vs, r):
            feet[k_] = feet.get(k_, 0.0) + rr
        fmin = min(feet.items(), key=lambda kv: kv[1])
        off = [f"{k_}{int(d_):+d}" for (k_, n_, d_), a in zip(vs, act) if not a]
        if worst is None or k < worst[0]:
            worst = (k, th, off, sl)
        if least_foot is None or fmin[1] < least_foot[0]:
            least_foot = (fmin[1], fmin[0], th, all(not a for (k_, n_, d_), a in zip(vs, act) if k_ == fmin[0]))
    return {"k": worst[0], "theta": worst[1], "points_off": worst[2], "slipping": worst[3], "any_slip": sorted(slips),
            "k_linear_full_contact": min(lin),
            "preload_foot_N": {k_: round(sum(rr for (kk, n_, d_), rr in zip(vs, rg) if kk == k_), 1) for k_ in "abc"},
            "preload_points_N": [round(x, 1) for x in rg],
            "least_foot_N": least_foot[0], "least_foot": least_foot[1], "least_foot_theta": least_foot[2], "foot_lifts": least_foot[3]}

# ---------------------------------------------------------------- 1. the R2-7 star on the floor, every pose, both paths, both bands
REQ = 0.143
res, det = {}, {}
for kind in ("ring", "stab"):
    for band_name in ("nom", "lo"):
        ks, ms = {}, {}
        for pose in g["POSES"]:
            ms[pose] = build(kind, pose, band_name)
            d = sweep(ms[pose], thetas=range(0, 360, 30))          # coarse over every pose
            det[(kind, band_name, pose)] = d
            ks[pose] = d["k"]
        w = min(ks, key=ks.get)
        th0 = det[(kind, band_name, w)]["theta"]
        d = sweep(ms[w], thetas=range(0, 360, 5))                 # full 5 deg sweep at the worst pose (k and the least foot load)
        det[(kind, band_name, w)] = d; ks[w] = min(ks[w], d["k"])
        del ms
        res[(kind, band_name)] = (round(ks[w], 4), w, {p: round(v, 4) for p, v in ks.items()})
        dw = det[(kind, band_name, w)]
        say(f"STAR 30-6060 on the floor, {kind} {band_name}: secant at 100 N {res[(kind, band_name)]}; worst dir {dw['theta']} deg, contact points off "
            f"{dw['points_off']}, slipping {dw['slipping']}; full-contact linear {dw['k_linear_full_contact']:.4f}; least foot total {dw['least_foot_N']:.1f} N "
            f"(foot {dw['least_foot']}, lifts {dw['foot_lifts']})")
ok = all(res[(k, "lo")][0] >= REQ for k in ("ring", "stab"))
lifts = [k for k, d in det.items() if d["foot_lifts"]]
say("low band >= 0.143 on both paths:", ok, "; any foot fully lifted:", lifts)
d0 = det[("ring", "nom", "load")]
say("preload per foot (N):", d0["preload_foot_N"], "points (a, b, c at s -90, 0, +90):", d0["preload_points_N"])
BALLAST = 0.0

def clean(o):
    if isinstance(o, dict):
        return {str(k): clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if isinstance(o, (np.generic,)):
        return o.item()
    return o
wk = min(((k, d) for k, d in det.items() if k[1] == "nom"), key=lambda kd: kd[1]["least_foot_N"])
OUT = {"paths": {f"{k}_{b}": v for (k, b), v in res.items()}, "ok": ok, "requirement": REQ, "F_side_N": F_SIDE,
       "detail": {"_".join(k): v for k, v in det.items()}, "least_foot": {"case": list(wk[0]), **{k: wk[1][k] for k in ("least_foot_N", "least_foot", "least_foot_theta", "foot_lifts")}},
       "ballast_kg": BALLAST, "slipping_feet": sorted({f for d in det.values() for f in d["any_slip"]}),
       "mass_kg": {"axis": M_AXIS, "per_column": M_COL_EACH, "hub": M_HUB, "total": M_TOT},
       "supports": f"feet on the floor: 3 vertical compression-only points per foot under the arm (s -90, 0, +90 about the column), "
                   f"k {KV:g} N/mm each (x0.3 lo), active set; lateral friction stick k {KH:g} N/mm at the foot centre, mu {MU}; stand node a node "
                   f"of member C; load pair +F body / -F stand node; stiffness = secant at F {F_SIDE:g} N from the weight-only state, worst direction (5 deg)"}
(HERE / "floor_base.json").write_text(json.dumps(clean(OUT), indent=1), encoding="utf-8")
(HERE / "floor_base.log").write_text("\n".join(LOG) + "\n", encoding="utf-8")
