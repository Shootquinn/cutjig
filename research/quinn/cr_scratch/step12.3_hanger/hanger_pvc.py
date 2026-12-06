"""Step 12.3 sub-step 2b: PVC hexapod hanger with printed PLA Y ends (The Engineer, 2026-12-06).
Reads geometry from params + proposed_params (sketch_loader), loads from step12.1b_loads/loads.py, run-7 clearances
from research/quinn/sketch3d/out/clash_*.json. Writes hanger_pvc.json. Last line: SENTINEL hanger_pvc.py done.
Frame: z up, x radial at theta 0, mm, N.
"""
import glob, json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "docs", "sketches"))
sys.path.insert(0, os.path.join(ROOT, "research", "quinn", "cr_scratch", "step12.1b_loads"))
import sketch_loader as SL  # noqa: E402
import loads as LO          # noqa: E402

P = SL.Params()
g = 9.81
R_T, R_B = P.get("hanger.top_node_r"), P.get("hanger.bottom_node_r")
DROP, H, LEN = P.get("hanger.drop"), P.get("hanger.strut_horizontal"), P.get("hanger.strut_length")
TOP_A, BOT_A = P.get("pinion.angle"), P.get("stabilizer.roller_angle")
NB_H, STAB_T = P.get("hanger.node_block_height"), P.get("stabilizer.ring_thickness")
OD_OLD = P.get("hanger.strut_od")

# ---------------- materials (value, tag, source) ----------------
M = {
    "pvc_od": (33.40, "DECLARED", "ASTM D1785 1 in Sch 80, OD 1.315 in; confirmed: engineeringtoolbox D1785 table, PS-21-70 sheet"),
    "pvc_wall": (4.55, "DECLARED", "ASTM D1785 min wall 0.179 in; confirmed as above"),
    "pvc_od_tol": (0.10, "DECLARED", "ASTM D1785 OD tolerance +-0.004 in, 1 in size"),
    "pvc_E": (2758.0, "DECLARED", "ASTM D1784 cell class 12454 min tensile modulus 400,000 psi (PVC 1120); NOT CONFIRMED online"),
    "pvc_E_hi": (3300.0, "ASSUMED", "typical PVC 1120 modulus upper band"),
    "pvc_E_hot": (2480.0, "ASSUMED", "about -10 % at 35 C"),
    "pvc_rho": (1.40e-6, "DECLARED", "PVC 1120 density 1.40 g/cm3 (D1784 class); kg/mm3"),
    "pvc_sy": (48.3, "DECLARED", "D1784 12454 min tensile strength 7000 psi"),
    "pvc_hdt": (70.0, "DECLARED", "D1784 12454 deflection temperature 70 C at 1.82 MPa"),
    "pvc_bear": (40.0, "ASSUMED", "PVC pin bearing allowable, short term"),
    "pla_E": (2800.0, "ASSUMED", "printed PLA 100 % infill, along rasters (bulk 3.5 GPa)"),
    "pla_E_lo": (2000.0, "ASSUMED", "printed PLA lower band"),
    "pla_E_hi": (3500.0, "ASSUMED", "bulk PLA"),
    "pla_rho": (1.24e-6, "DECLARED", "PLA 1.24 g/cm3; kg/mm3"),
    "pla_s_xy": (40.0, "ASSUMED", "printed PLA tensile along rasters"),
    "pla_s_z": (15.0, "ASSUMED", "printed PLA across layers (about 40 % of XY)"),
    "pla_sustained": (3.0, "ASSUMED", "PLA sustained-stress limit for creep at 20-35 C"),
    "pla_hdt": (55.0, "ASSUMED", "PLA HDT at 0.45 MPa 52-58 C; Tg 55-60 C"),
    "epoxy_tau": (2.0, "ASSUMED", "design lap shear, 2-part structural epoxy on abraded PVC and PLA (catalogue 7-15 MPa, derated)"),
    "epoxy_G": (1000.0, "ASSUMED", "epoxy shear modulus"),
    "m8_As": (36.6, "DECLARED", "ISO 898-1 M8 stress area"),
    "m8_proof": (580.0, "DECLARED", "ISO 898-1 class 8.8 proof"),
    "m5_As": (14.2, "DECLARED", "ISO 898-1 M5 stress area"),
    "env": ((5.0, 35.0), "DECLARED", "test environment: indoor shop, 5 to 35 C, no direct sun"),
    "print_rate": (20.0, "ASSUMED", "cm3/h, 0.4 nozzle, 100 % infill, 0.2 layer, PLA"),
}
V = {k: v[0] for k, v in M.items()}

OD, WALL = V["pvc_od"], V["pvc_wall"]
A_P = math.pi * (OD - WALL) * WALL
I_P = math.pi / 64 * (OD ** 4 - (OD - 2 * WALL) ** 4)

# ---------------- Y end geometry (DECLARED here) ----------------
Y = dict(bore=OD + 0.40, socket_depth=45.0, socket_wall=6.0, web=3.0, nut_plate_t=5.0, clamp_layer=8.0,
         hub_h=20.0, adjust=3.0, bolt="2 x M8 8.8 per node", cross_pin="M5 8.8 cross bolt per socket, match-drilled")
Y["socket_od"] = Y["bore"] + 2 * Y["socket_wall"]                      # 46.2


def nodes():
    top = [np.array([R_T * math.cos(math.radians(a)), R_T * math.sin(math.radians(a)), DROP]) for a in TOP_A]
    bot = [np.array([R_B * math.cos(math.radians(a)), R_B * math.sin(math.radians(a)), 0.0]) for a in BOT_A]
    return top, bot


TOP, BOT = nodes()
STRUTS = []          # (name, top index, bottom index)
for i, a in enumerate(TOP_A):
    for j, b in enumerate(BOT_A):
        if abs(((a - b + 180) % 360) - 180) == 60:
            STRUTS.append((f"hanger_{a}_{b}", i, j))
assert len(STRUTS) == 6


def unit(v):
    return v / np.linalg.norm(v)


def included(at_top, k):
    """included angle between the two struts at node k"""
    vs = [unit((BOT[j] - TOP[i]) if at_top else (TOP[i] - BOT[j])) for n, i, j in STRUTS if (i if at_top else j) == k]
    return math.degrees(math.acos(float(np.dot(vs[0], vs[1]))))


ANG_T, ANG_B = included(True, 0), included(False, 0)
# socket bottom: where bore centres sit bore + web apart
D_SB_T = math.ceil((Y["bore"] + Y["web"]) / (2 * math.sin(math.radians(ANG_T / 2))))
D_SB_B = math.ceil((Y["bore"] + Y["web"]) / (2 * math.sin(math.radians(ANG_B / 2))))
PIPE_NOM = LEN - D_SB_T - D_SB_B                                       # pipe end to pipe end at nominal seat
PIPE_CUT = PIPE_NOM - 2 * Y["adjust"]                                  # cut short: +-3 per end, +-6 per strut
ALPHA = math.degrees(math.atan2(H, DROP))


# ---------------- end compliance (mm/N) ----------------
def end_compliance(d_sb, E_pla, E_pvc, f=1.0):
    s = Y["socket_depth"]
    A_sleeve = math.pi / 4 * (Y["socket_od"] ** 2 - Y["bore"] ** 2)
    socket = s / (2 * E_pvc * A_P) + s / (2 * E_pla * A_sleeve)        # linear transfer over the bond
    adhesive = 0.2 / (V["epoxy_G"] * math.pi * OD * s)                 # 0.2 bond line
    A_arm = math.pi / 4 * Y["socket_od"] ** 2
    A_hub = math.pi / 4 * Y["socket_od"] ** 2 / 2                      # hub shared by two struts
    arm = (d_sb - Y["hub_h"]) / (E_pla * A_arm) + Y["hub_h"] / (E_pla * A_hub)
    A_clamp = math.pi / 4 * Y["socket_od"] ** 2 - 2 * math.pi / 4 * 9 ** 2
    clamp = Y["clamp_layer"] / (E_pla * A_clamp)                       # PLA between nut plate and node face
    bolts = 30.0 / (2 * 200000 * V["m8_As"])
    parts = dict(socket=socket, adhesive=adhesive, arm=arm, clamp=clamp, bolts=bolts)
    return f * sum(parts.values()), parts


def k_lat_formula(c_end_sum, E_pvc, L_pipe):
    """3 k (h/L)^2, 1/k = L_pipe/(E A) + C_top + C_bot (pinned ideal nodes); N/mm"""
    ks = 1 / (L_pipe / (E_pvc * A_P) + c_end_sum)
    return 3 * ks * (H / LEN) ** 2, ks


# ---------------- six-DOF hexapod and frame model ----------------
Z_ROLL = -(STAB_T / 2 + NB_H)          # roller plane below the bottom-node plane


def hexapod_drift(ks, F=np.array([1.0, 0, 0])):
    """stabilizer as a rigid body, six axial springs ks; force at the roller-plane centre; returns roller-plane drift"""
    K = np.zeros((6, 6))
    ref = np.array([0, 0, Z_ROLL])
    for n, i, j in STRUTS:
        e = unit(TOP[i] - BOT[j]); r = BOT[j] - ref
        jv = np.concatenate([e, np.cross(r, e)])
        K += ks * np.outer(jv, jv)
    x = np.linalg.solve(K, np.concatenate([F, [0, 0, 0]]))
    return x[:3]


def strut_tension(F_ext):
    """F_ext applied to the stabilizer at the roller-plane centre; struts pull the stabilizer along e (toward top)."""
    ref = np.array([0, 0, Z_ROLL])
    J = np.array([np.concatenate([unit(TOP[i] - BOT[j]), np.cross(BOT[j] - ref, unit(TOP[i] - BOT[j]))])
                  for n, i, j in STRUTS]).T
    t = np.linalg.solve(J, -np.concatenate([F_ext, [0, 0, 0]]))
    return t


def frame(c_strut, E, ring=None, hinge=True, nseg=8):
    """3D frame: struts as beams, nseg elements, end segments carry the Y axial compliance; rotational hinge at nodes
    if hinge; optional ring chords at mid height (dict A, I). Stabilizer rigid via stiff links to the roller-plane
    centre. Returns roller-plane drift per N lateral (mm/N)."""
    pts, el = [], []

    def add(p):
        pts.append(np.array(p, float)); return len(pts) - 1
    top = [add(p) for p in TOP]
    c = add([0, 0, Z_ROLL])
    bot = [add(p) for p in BOT]
    big = dict(A=1e6, I=1e9, J=1e9, E=200000)
    for b in bot:
        el.append((c, b, big))
    mids = []
    for n, i, j in STRUTS:
        a, b = BOT[j], TOP[i]
        ids = [bot[j]]
        for s in range(1, nseg):
            ids.append(add(a + (b - a) * s / nseg))
        ids.append(top[i])
        mids.append(ids[nseg // 2])
        Lseg = LEN / nseg
        for s in range(nseg):
            sec = dict(A=A_P, I=I_P, J=2 * I_P, E=E)
            if s in (0, nseg - 1):
                # end segment: series of pipe segment and Y end compliance (axial); hinge -> tiny bending I
                c_seg = Lseg / (E * A_P) + (c_strut - LEN / (E * A_P)) / 2   # strut total = series model
                sec = dict(A=Lseg / (c_seg * E), I=(I_P * 1e-6 if hinge else I_P), J=2 * I_P, E=E)
            el.append((ids[s], ids[s + 1], sec))
    if ring:
        order = []
        # ring chords between mid nodes of struts sharing a node (hexagon)
        for a_ in range(6):
            for b_ in range(a_ + 1, 6):
                na, nb = STRUTS[a_], STRUTS[b_]
                if na[1] == nb[1] or na[2] == nb[2]:
                    el.append((mids[a_], mids[b_], ring))
    n = len(pts)
    K = np.zeros((6 * n, 6 * n))
    for a, b, s in el:
        K_e = beam(pts[a], pts[b], s)
        idx = list(range(6 * a, 6 * a + 6)) + list(range(6 * b, 6 * b + 6))
        K[np.ix_(idx, idx)] += K_e
    fixed = set()
    for t in top:
        fixed.update(range(6 * t, 6 * t + 6))
    free = [d for d in range(6 * n) if d not in fixed]
    Fv = np.zeros(6 * n); Fv[6 * c] = 1.0
    u = np.zeros(6 * n)
    u[free] = np.linalg.solve(K[np.ix_(free, free)], Fv[free])
    return u[6 * c]


def beam(p1, p2, s):
    L = np.linalg.norm(p2 - p1); ex = (p2 - p1) / L
    tmp = np.array([0, 0, 1.0]) if abs(ex[2]) < 0.9 else np.array([1.0, 0, 0])
    ey = unit(np.cross(tmp, ex)); ez = np.cross(ex, ey)
    T3 = np.array([ex, ey, ez]); T = np.zeros((12, 12))
    for k in range(4):
        T[3 * k:3 * k + 3, 3 * k:3 * k + 3] = T3
    E, A, I, J = s["E"], s["A"], s["I"], s["J"]; G = E / 2.6
    k = np.zeros((12, 12))
    k[0, 0] = k[6, 6] = E * A / L; k[0, 6] = k[6, 0] = -E * A / L
    k[3, 3] = k[9, 9] = G * J / L; k[3, 9] = k[9, 3] = -G * J / L
    for (v, r, sg) in ((1, 5, 1), (2, 4, -1)):
        a = 12 * E * I / L ** 3; b = 6 * E * I / L ** 2; c4 = 4 * E * I / L; c2 = 2 * E * I / L
        k[v, v] = k[v + 6, v + 6] = a; k[v, v + 6] = k[v + 6, v] = -a
        k[v, r] = k[r, v] = sg * b; k[v, r + 6] = k[r + 6, v] = sg * b
        k[v + 6, r] = k[r, v + 6] = -sg * b; k[v + 6, r + 6] = k[r + 6, v + 6] = -sg * b
        k[r, r] = k[r + 6, r + 6] = c4; k[r, r + 6] = k[r + 6, r] = c2
    return T.T @ k @ T


# ---------------- PLA volume of one Y (Monte Carlo) ----------------
def y_volume(at_top, k, n=400000, seed=1):
    P0 = TOP[k] if at_top else BOT[k]
    d_sb = D_SB_T if at_top else D_SB_B
    reach = d_sb + Y["socket_depth"]
    axes = [unit((BOT[j] - TOP[i]) if at_top else (TOP[i] - BOT[j])) for nm, i, j in STRUTS if (i if at_top else j) == k]
    R = Y["socket_od"] / 2
    lo = P0 - reach - R; hi = P0 + reach + R
    rng = np.random.default_rng(seed)
    X = lo + (hi - lo) * rng.random((n, 3))
    inside = np.zeros(n, bool); bore = np.zeros(n, bool)
    for e in axes:
        d = (X - P0) @ e
        rr = np.linalg.norm((X - P0) - np.outer(d, e), axis=1)
        inside |= (d >= 0) & (d <= reach) & (rr <= R)
        bore |= (d >= d_sb) & (d <= reach) & (rr <= Y["bore"] / 2)
    side = (X[:, 2] <= P0[2]) if at_top else (X[:, 2] >= P0[2])      # Y lies on the strut side of the node face
    solid = inside & ~bore & side
    vol = float(np.prod(hi - lo) * solid.mean())
    # envelope test: every Y point within the run-7 D48.3 cylinder of one of its struts (cut at the face)
    Rold = OD_OLD / 2
    out = 0
    for e in axes:
        pass
    pts = X[solid]
    okm = np.zeros(len(pts), bool)
    for e in axes:
        d = (pts - P0) @ e
        rr = np.linalg.norm((pts - P0) - np.outer(d, e), axis=1)
        okm |= rr <= Rold + 1e-9
    return vol, float(1 - okm.mean())


def run():
    out = dict(materials={k: dict(value=v[0], tag=v[1], source=v[2]) for k, v in M.items()})
    geo = dict(alpha_deg=ALPHA, included_top_deg=ANG_T, included_bottom_deg=ANG_B, d_sb_top=D_SB_T, d_sb_bottom=D_SB_B,
               mouth_top=D_SB_T + Y["socket_depth"], mouth_bottom=D_SB_B + Y["socket_depth"], pipe_nominal=PIPE_NOM,
               pipe_cut=PIPE_CUT, A_pipe=A_P, I_pipe=I_P, strut_length=LEN, h=H, drop=DROP, y=Y)
    out["geometry"] = geo

    # stiffness
    def case(E_pla, E_pvc, f=1.0):
        ct, pt = end_compliance(D_SB_T, E_pla, E_pvc, f)
        cb, pb = end_compliance(D_SB_B, E_pla, E_pvc, f)
        k, ks = k_lat_formula(ct + cb, E_pvc, PIPE_NOM)
        return dict(c_top=ct, c_bot=cb, parts_top=pt, parts_bot=pb, k_lat=k, k_strut=ks)
    nom = case(V["pla_E"], V["pvc_E"])
    lo = case(V["pla_E_lo"], V["pvc_E_hot"], 2.0)
    hi = case(V["pla_E_hi"], V["pvc_E_hi"], 0.5)
    # stiffness_joints in the params-formula form 1/k = L/(EA) + 2/kj, L = hanger.pipe_length (nominal pipe)
    kj = 2 / (nom["c_top"] + nom["c_bot"])
    six = hexapod_drift(nom["k_strut"])
    k6 = 1 / six[0]
    # frame: ring gain (pinned and fixed nodes); ring = 3/4 in Sch 80 PVC chords, rigid joints (upper bound)
    c_strut = 1 / nom["k_strut"]
    od_r, w_r = 26.67, 3.91
    ring = dict(A=math.pi * (od_r - w_r) * w_r, I=math.pi / 64 * (od_r ** 4 - (od_r - 2 * w_r) ** 4), E=V["pvc_E"])
    ring["J"] = 2 * ring["I"]
    fr = {}
    for hinge in (True, False):
        u0 = frame(c_strut, V["pvc_E"], None, hinge)
        u1 = frame(c_strut, V["pvc_E"], ring, hinge)
        fr["pinned" if hinge else "fixed"] = dict(k_no_ring=1 / u0, k_ring=1 / u1, gain=u0 / u1)
    gain = fr["pinned"]["gain"]
    global RPF
    RPF = k6 / nom["k_lat"]                       # roller-plane factor: six-DOF (ring tilt) over the 3 k (h/L)^2 form
    out["stiffness"] = dict(nominal=nom, low=lo, high=hi, stiffness_joints_N_per_um=kj / 1000,
                            k_formula=nom["k_lat"] / 1000, k_sixdof=k6 / 1000, k_low=lo["k_lat"] * RPF / 1000,
                            k_high=hi["k_lat"] * RPF / 1000, roller_plane_factor=RPF, frame=fr, ring_gain=gain, ring_section="3/4 in Sch 80 PVC")

    # loads
    m_pvc = 6 * A_P * PIPE_CUT * V["pvc_rho"]
    vols = dict(top=y_volume(True, 0), bottom=y_volume(False, 0))
    m_y = 3 * (vols["top"][0] + vols["bottom"][0]) * V["pla_rho"]
    m_bolts = 12 * 0.030 + 6 * 0.04 + 12 * 0.008       # M8 x 30/60 sets, nut plates 5 x 24 x 46, M5 cross bolts (ASSUMED)
    m_stab = P.get("stabilizer.mass") - 0.30           # bottom clevis cheeks deleted
    W_stab = (m_stab + m_pvc / 2 + 3 * vols["bottom"][0] * V["pla_rho"] + m_bolts / 2) * g
    t_W = strut_tension(np.array([0, 0, -W_stab]))
    k_use = k6
    T_run = 3.15 / 18
    s = LO.lateral_solve(100.0, z_s=-840.0, k_s=k_use, T_drive=T_run)
    s_ring = LO.lateral_solve(100.0, z_s=-840.0, k_s=k_use * gain, T_drive=T_run)
    cases = {}
    for nm, Fl in (("100N", 100.0), ("WT", 0.0), ("WTIL", s["R_stab"])):
        worst_c, worst_t = 0.0, 0.0
        for az in range(0, 360, 5):
            F = np.array([Fl * math.cos(math.radians(az)), Fl * math.sin(math.radians(az)), -W_stab])
            t = strut_tension(F)
            worst_c, worst_t = min(worst_c, t.min()), max(worst_t, t.max())
        cases[nm] = dict(F_roller=Fl, drift_um=Fl / k_use * 1000, drift_ring_um=Fl / (k_use * gain) * 1000,
                         drift_um_low=Fl / (lo["k_lat"] * RPF) * 1000, drift_um_high=Fl / (hi["k_lat"] * RPF) * 1000,
                         max_compression=-worst_c, max_tension=worst_t)
    out["loads"] = dict(W_stab_N=W_stab, m_stab=m_stab, strut_tension_W=t_W.tolist(), cases=cases,
                        lateral_solve_WTIL=dict((k, float(v)) for k, v in s.items()),
                        lateral_solve_WTIL_ring=dict((k, float(v)) for k, v in s_ring.items()))
    # buckling
    Pcr = math.pi ** 2 * V["pvc_E"] * I_P / LEN ** 2
    Pcr_hot = math.pi ** 2 * V["pvc_E_hot"] * I_P / LEN ** 2
    Pcr_ring = 4 * Pcr
    Cmax = max(c["max_compression"] for c in cases.values())
    # joints
    bond = math.pi * OD * Y["socket_depth"] * V["epoxy_tau"]
    pin_pvc = 2 * 5.0 * WALL * V["pvc_bear"]
    pin_pla = 2 * 5.0 * Y["socket_wall"] * 20.0
    pin_shear = 2 * V["m5_As"] * 0.6 * 640
    Tmax = max(c["max_tension"] for c in cases.values())
    Fnode = 2 * max(Tmax, Cmax)
    bolt_cap = 2 * V["m8_As"] * V["m8_proof"]
    plate_bear = Fnode / (2 * 5.0 * 24.0)       # nut plate edge on its PLA pocket, worst-case all horizontal
    nut_plate_p = Fnode / (24 * 46 - 2 * math.pi / 4 * 9 ** 2)
    out["checks"] = dict(
        buckling=dict(Pcr=Pcr, Pcr_hot=Pcr_hot, Pcr_ring=Pcr_ring, Cmax=Cmax, margin=Pcr_hot / Cmax,
                      margin_ring=4 * Pcr_hot / Cmax, sigma_c=Cmax / A_P),
        joints=dict(bond_cap=bond, bond_margin=bond / max(Tmax, Cmax), pin_cap=min(pin_pvc, pin_pla, pin_shear),
                    pin_margin=min(pin_pvc, pin_pla, pin_shear) / max(Tmax, Cmax), bolt_cap=bolt_cap,
                    bolt_margin=bolt_cap / Fnode, plate_bearing_MPa=plate_bear, nut_plate_p_MPa=nut_plate_p,
                    bond_tau_sustained=max(t_W) / (math.pi * OD * Y["socket_depth"])),
        creep=dict(pvc_sustained_MPa=max(t_W) / A_P, pla_arm_sustained_MPa=max(t_W) / (math.pi / 4 * Y["socket_od"] ** 2),
                   pla_hub_sustained_MPa=2 * max(t_W) / (math.pi / 4 * Y["socket_od"] ** 2)))
    # clearances: run-7 minimum per partner, strut radius change, Y inside the run-7 cylinder
    env_out = {"top": vols["top"][1], "bottom": vols["bottom"][1]}
    out["clearance"] = clearances(env_out)
    # mass, cost, print
    out["mass"] = dict(pvc=m_pvc, y_pla=m_y, y_top_cm3=vols["top"][0] / 1000, y_bottom_cm3=vols["bottom"][0] / 1000,
                       bolts=m_bolts, total=m_pvc + m_y + m_bolts,
                       y_outside_run7_envelope_frac=env_out)
    cm3 = 3 * (vols["top"][0] + vols["bottom"][0]) / 1000
    out["print"] = dict(cm3=cm3, hours=cm3 / V["print_rate"], hours_top=vols["top"][0] / 1000 / V["print_rate"],
                        hours_bottom=vols["bottom"][0] / 1000 / V["print_rate"])
    json.dump(out, open(os.path.join(HERE, "hanger_pvc.json"), "w"), indent=1, default=float)
    return out


def clearances(env_out):
    r_old, r_new, r_y = OD_OLD / 2, OD / 2, Y["socket_od"] / 2
    sol = {}
    best = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "research", "quinn", "sketch3d", "out", "clash_*.json"))):
        pose = os.path.basename(f)[6:-5]
        S = {s["id"]: s for s in json.load(open(os.path.join(os.path.dirname(f), f"solids_{pose}.json")))["solids"]}
        for r in json.load(open(f))["rows"]:
            a, b = r["pair"]
            if ("hanger" in a) == ("hanger" in b):
                continue
            h, o = (a, b) if "hanger" in a else (b, a)
            if r["class"] not in ("G", "F") or o.startswith(("node_block", "ring", "stabilizer")):
                continue
            ta, tb = int(h.split("_")[1]), int(h.split("_")[2])
            z0, z1 = S[h]["bbox"][2], S[h]["bbox"][5]
            pb = np.array([R_B * math.cos(math.radians(tb)), R_B * math.sin(math.radians(tb)), z0])
            pt = np.array([R_T * math.cos(math.radians(ta)), R_T * math.sin(math.radians(ta)), z1])
            e = unit(pt - pb); loc = np.array(r["location"])
            d = float((loc - pb) @ e)
            if d <= D_SB_B + Y["socket_depth"]:
                where, gain = "bottom Y", r_old - r_y
            elif d >= LEN - D_SB_T - Y["socket_depth"]:
                where, gain = "top Y", r_old - r_y
            else:
                where, gain = "pipe", r_old - r_new
            new = r["dist"] + gain
            if o not in best or new < best[o]["new"]:
                best[o] = dict(pose=pose, strut=h, cls=r["class"], g_min=r["g_min"], run7=r["dist"], d_along=d,
                               where=where, new=new)
    return best


if __name__ == "__main__":
    o = run()
    st = o["stiffness"]
    print(json.dumps(dict(geometry=o["geometry"], k=dict((k, st[k]) for k in ("k_formula", "k_sixdof", "roller_plane_factor", "k_low", "k_high",
          "stiffness_joints_N_per_um", "ring_gain", "frame")), loads=o["loads"]["cases"], W=o["loads"]["W_stab_N"],
          checks=o["checks"], mass=o["mass"], print=o["print"],
          parts_top=st["nominal"]["parts_top"], parts_bot=st["nominal"]["parts_bot"]), indent=1, default=float))
    for k, v in sorted(o["clearance"].items(), key=lambda x: x[1]["new"])[:14]:
        print(k, v)
    print("SENTINEL hanger_pvc.py done")
