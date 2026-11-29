"""Step 12.1b item 5 loads and coaxiality, configuration (A) (The Engineer, 2026-11-29).
Rulings R2a, R4, R6-R9, R10-R14. Frame z_F = 0 at back cap aft face, +Z up, tip z_F -928.5.
Importable structures for the check run: MEMBERS, CASES, TERMS, TORQUE_LOOP, ALLOW.
run() writes loads.json next to this file. Last stdout line: SENTINEL loads.py done.
"""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FITDIR = os.path.join(HERE, "..", "step12.1a_fit_r6")
sys.path.insert(0, FITDIR)
import fit_r6 as F  # noqa: E402  geometry source (SUP, REC, Z_AX_D, Z_AX_I, ring_bodies)

FIT = json.load(open(os.path.join(FITDIR, "fit_r6.json")))
REC, SUP = F.REC, F.SUP
g = 9.81
a20 = math.radians(20.0)
GAM, gam = math.radians(REC["Gamma"]), math.radians(REC["gamma"])
R_P = REC["dp"] / 2 * (REC["R"] - REC["b"] / 2) / REC["R"] / 1000      # pinion mean pitch r, m (25.53 mm)
X_MEAN = (REC["R"] - REC["b"] / 2) * math.cos(gam)                     # 153.2 mm, mesh point radius
C_IN = sum(SUP["in_plate"]) / 2                                        # 183.83
C_OUT = sum(SUP["out_plate"]) / 2                                      # 213.83
C_M = sum(SUP["m_plate"]) / 2                                          # 254.83
OVH, SPAN = C_IN - X_MEAN, C_OUT - C_IN                                # 30.63, 30.0
Z_TIP, Z_MESH = F.TIP_F, F.Z_AX_D                                      # -928.5, -32
LEVER = Z_MESH - Z_TIP                                                 # 896.5
R3 = 1.5 * X_MEAN                                                      # three-point tilt base 229.8

# ---------------- allowables (value, tag, source) ----------------
ALLOW = {
    "al_yield": (276.0, "ASSUMED", "6061-T6 Sy; ASM Handbook vol 2 / MatWeb, not on disk"),
    "al_E": (68900.0, "ASSUMED", "6061-T6 E; same source"),
    "st_yield": (530.0, "ASSUMED", "1045 cold drawn Sy, ASTM A108; not on disk"),
    "st_E": (200000.0, "ASSUMED", "steel E"),
    "pin_shear_yield": (378.0, "ASSUMED", "hardened dowel, 0.577 x 655 (4140 Sy, Loftsman r6 rod basis)"),
    "bush_p": (14.0, "ASSUMED", "sintered bronze catalog class, fit r6 l.187; bushing catalog would settle"),
    "bush_PV": (1.75, "ASSUMED", "fit r6 l.187"),
    "bush_p_static": (14.0, "ASSUMED", "dynamic limit used as static floor; bushing catalog static rating would settle"),
    "flange_p": (14.0, "ASSUMED", "same as bush_p"),
    "m5_proof": (8236.0, "ASSUMED", "M5 class 8.8 proof 580 MPa x 14.2 mm2, ISO 898-1, not on disk"),
    "coupling_T": (3.0, "ASSUMED", "jaw coupling Ø25 class (Lovejoy L-050 rating), catalog not on disk"),
    "n23_hold_cap": (0.556, "DERIVED", "R4 cap: 10 N m / (3 x 6); recheck r6 H11"),
    "n17_hold": (0.59, "DERIVED", "12.1a bound: rod 10.62 = 3 x 0.59 x 6 (R12)"),
    "tooth_cfpc": (50.0, "ASSUMED", "CF-PC tensile, worst gear material pending item 7 (3d); datasheet would settle"),
}
SF = 2.0  # DECLARED (test plan T12b-4); fault case F uses SF 1.0

# ---------------- masses (kg), from fit r6 lift items (densities ASSUMED there) ----------------
LI = FIT["A"]["lift_items"]
M_BOX = LI["columns_3"] / 3          # plates of one box
M_N23, M_N17, M_PIN, M_CPL = 1.0, 0.35, 0.5, 0.05
M_STUB = LI["stub_shafts_6"] / 6
W_ST, W_CF = FIT["A"]["loads_steel"]["W_N"], FIT["A"]["loads_cfpc"]["W_N"]   # 330.5 / 245.6

# ---------------- cases ----------------
T_CAP = ALLOW["n23_hold_cap"][0]               # N m per NEMA 23
FT_D_CAP = T_CAP / R_P                         # 21.8 N, ceiling on drill pinion tangential (holding cap)
T17 = ALLOW["n17_hold"][0]
FT_I = T17 / R_P                               # 23.1 N iris pinion tangential at the 10.62 bound
L_TIP = 100.0                                  # N, Detail 2 item 3(a), ASSUMED
F_STALL = FIT["lift_stall_per_screw_N"] * 3    # 933 N
CASES = {
    "W": dict(W=W_ST, T=False, I=False, L=0.0, F=False, note="drill weight, steel PSRU gears"),
    "W_cf": dict(W=W_CF, T=False, I=False, L=0.0, F=False, note="drill weight, CF-PC PSRU gears"),
    "WT": dict(W=W_ST, T=True, I=False, L=0.0, F=False, note="weight + drive at the R4 cap"),
    "WTI": dict(W=W_ST, T=True, I=True, L=0.0, F=False, note="+ iris hold, rod 10.62 N m bound"),
    "WTIL": dict(W=W_ST, T=True, I=True, L=L_TIP, F=False, note="+ 100 N lateral at the tip, as drawn (no stabilizer)"),
    "F": dict(W=0.0, T=False, I=True, L=0.0, F=True, note="lift stall 933 N through the iris pinions, drill weight on the obstruction"),
}

# ---------------- member set ----------------
def _ring_stems():
    rb = F.ring_bodies(F.configs()["A"])
    keep = {"drill_pinion", "iris_pinion", "drill_hub", "iris_hub", "column", "bplate_out", "mplate",
            "coupling_d", "coupling_i", "nema23", "nema17", "ring"}
    return sorted({F.stem(k) for k in rb} & keep)

MEMBERS = [dict(id=s, origin="fit_r6.ring_bodies (A)") for s in _ring_stems()] + [
    dict(id=s, origin="fit_r6.SUP") for s in
    ("stub_d", "stub_i", "bush_d_in", "bush_d_out", "bush_i_in", "bush_i_out",
     "side_plate_a", "side_plate_b", "box_bolts", "lobe")]
MEMBER_IDS = [m["id"] for m in MEMBERS]

# ---------------- stiffness ----------------
def stiff():
    E_s, E_a = ALLOW["st_E"][0], ALLOW["al_E"][0]
    I_sh = math.pi * SUP["shaft_d"] ** 4 / 64
    c_stub = OVH ** 2 * (SPAN + OVH) / (3 * E_s * I_sh)                  # mm/N at pinion
    I_lobe = 60 * 12 ** 3 / 12
    arm_lobe = C_M - 200.0
    c_lobe_tip = arm_lobe ** 3 / (3 * E_a * I_lobe)
    lev = (C_IN - X_MEAN) / (C_M - C_IN)                                # outer support force per unit pinion force
    c_lobe = c_lobe_tip * lev ** 2                                     # reflected to the pinion
    chord = 2 * F.R_S * math.sin(math.radians(60))                     # screw-to-screw chord 355.1
    I_ring = 70 * 12 ** 3 / 12
    c_ring = chord ** 3 / (48 * E_a * I_ring)                          # SS straight-beam approximation, ASSUMED model
    c_v = c_stub + c_lobe + c_ring
    k_t23 = T_CAP * 50 / R_P ** 2 / 1000                              # N/mm tangential at pinion (50 rotor teeth)
    k_t17 = T17 * 50 / R_P ** 2 / 1000
    return dict(c_stub=c_stub, c_lobe=c_lobe, c_lobe_tip=c_lobe_tip, c_ring=c_ring, c_v=c_v, k_v=1 / c_v,
                k_theta=1.5 * X_MEAN ** 2 / c_v, k_t23=k_t23, k_t17=k_t17,
                k_lat=1.5 * (k_t23 + k_t17), chord=chord, I_ring=I_ring, I_lobe=I_lobe, arm_lobe=arm_lobe)

ST = stiff()

# ---------------- member loads ----------------
def stub(V, Ft):
    P = math.hypot(V, Ft)
    R1, R2 = P * (1 + OVH / SPAN), P * OVH / SPAN
    M = P * OVH / 1000
    sig = M * 1000 / (math.pi * SUP["shaft_d"] ** 3 / 32)
    return dict(P=P, R_in=R1, R_out=R2, M=M, sigma=sig, defl=P * ST["c_stub"])

def case_forces(cn):
    c = CASES[cn]
    V0 = c["W"] / 3
    dV = c["L"] * LEVER / 1000 / (R3 / 1000) if c["L"] else 0.0     # three-point couple, max pinion
    if c["F"]:
        Vd, Vi = 0.0, F_STALL / 3
        Ftd = 0.0
    else:
        Vd = V0 + dV                                                  # compressive azimuth
        Vi = max(0.0, dV - V0)                                        # clamp: drill side lifts, iris pinion takes it
        Ftd = FT_D_CAP if (c["T"] or c["I"]) else 0.0                 # holding cap bounds the tangential
    Fti = FT_I if c["I"] else 0.0
    Vi_sep = Fti * math.tan(a20) * math.cos(gam)                      # iris single-flank separating force, +Z on pinion
    Vi_tot = Vi + Vi_sep
    return dict(Vd=Vd, Ftd=Ftd, Vi=Vi_tot, Fti=Fti, dV=dV,
                thrust_d=Vd * math.tan(gam) + Ftd * math.tan(a20) * math.sin(gam),
                thrust_i=Vi * math.tan(gam) + Fti * math.tan(a20) * math.sin(gam))

def box_supports(f, cn):
    """Box as a beam on inner support (r C_IN, ring hub) and outer support (r C_M, lobe). +up on box."""
    c = CASES[cn]
    loads = []  # (force +down on box, r)
    for V, Ft, sgn in ((f["Vd"], f["Ftd"], +1), (f["Vi"], f["Fti"], -1)):
        s = stub(V, Ft)
        # drill: pinion pushed down -> inner plate pushed down, outer up; iris: reversed
        loads += [(sgn * s["R_in"] * (V / s["P"] if s["P"] else 0), C_IN),
                  (-sgn * s["R_out"] * (V / s["P"] if s["P"] else 0), C_OUT)]
    wts = [(M_BOX * g, (SUP["in_plate"][0] + SUP["m_plate"][1]) / 2), (M_N23 * g, SUP["m_plate"][1] + 38),
           (M_N17 * g, SUP["m_plate"][1] + 24), (2 * M_CPL * g, sum(SUP["cpl"]) / 2),
           (2 * (M_PIN + M_STUB) * g, X_MEAN + 20)]
    loads += wts
    span = C_M - C_IN
    R_out = sum(Fd * (r - C_IN) for Fd, r in loads) / span           # +: outer support pushes up (lobe loaded down)
    R_in = sum(Fd for Fd, _ in loads) - R_out
    return dict(R_in=R_in, R_out=R_out, net_down=R_in + R_out)

def members_case(cn):
    c, f = CASES[cn], case_forces(cn)
    sd, si = stub(f["Vd"], f["Ftd"]), stub(f["Vi"], f["Fti"])
    bs = box_supports(f, cn)
    v = SUP["shaft_d"] / 1000 * math.pi * 180 / 60                   # 0.113 m/s at 180 rpm pinion
    Aflange = math.pi / 4 * (20 ** 2 - 12 ** 2)                       # flange OD 20 ASSUMED
    ys, ys_tag = (ALLOW["al_yield"][0], ALLOW["st_yield"][0]), None
    sf = 1.0 if c["F"] else SF
    al, st = ALLOW["al_yield"][0] / sf, ALLOW["st_yield"][0] / sf
    rows = {}
    def row(mid, q, val, allow, akey, unit):
        rows.setdefault(mid, []).append(dict(quantity=q, value=round(val, 3), unit=unit, allowable=round(allow, 3),
                                             ratio=round(val / allow, 3) if allow else None,
                                             allow_tag=ALLOW[akey][1], allow_src=ALLOW[akey][2]))
    Y, b, m = 0.296, REC["b"], REC["m"]
    for mid, V, Ft in (("drill_pinion", f["Vd"], f["Ftd"]), ("iris_pinion", f["Vi"], f["Fti"])):
        Fn = V / (2 * math.sin(a20) * math.sin(GAM)) + Ft / math.cos(a20) / 2 if V else Ft / math.cos(a20)
        row(mid, "mesh: vertical / tangential / pinion axial (N)", V, 0, "tooth_cfpc", "N")
        rows[mid][-1].update(tangential=round(Ft, 2), axial=round(f["thrust_d" if mid[0] == "d" else "thrust_i"], 2),
                             Fn_flank=round(Fn, 1), ratio=None, allowable=None)
        sig = Fn * math.cos(a20) / (b * m * Y)
        row(mid, "Lewis root stress (Y 0.296)", sig, ALLOW["tooth_cfpc"][0] / sf, "tooth_cfpc", "MPa")
    for mid, s in (("stub_d", sd), ("stub_i", si)):
        row(mid, "bending at inner bushing", s["sigma"], st, "st_yield", "MPa")
        rows[mid][-1].update(defl_at_pinion_mm=round(s["defl"], 4), M_Nm=round(s["M"], 3), P_N=round(s["P"], 1))
    for mid, s, key in (("bush_d_in", sd, "R_in"), ("bush_d_out", sd, "R_out"), ("bush_i_in", si, "R_in"),
                        ("bush_i_out", si, "R_out")):
        p = s[key] / (SUP["shaft_d"] * SUP["bush_l"])
        row(mid, "pressure", p, ALLOW["bush_p_static" if c["F"] else "bush_p"][0], "bush_p", "MPa")
        rows[mid][-1].update(load_N=round(s[key], 1), PV=round(p * v, 3), PV_allow=ALLOW["bush_PV"][0],
                             PV_gated=not c["F"])
    for mid, th in (("drill_hub", f["thrust_d"]), ("iris_hub", f["thrust_i"])):
        row(mid, "hub face on bushing flange (Ø12-20)", th / Aflange, ALLOW["flange_p"][0], "flange_p", "MPa")
        T = (f["Ftd"] if mid[0] == "d" else f["Fti"]) * R_P
        tau = T / (SUP["shaft_d"] / 1000) / (2 * math.pi / 4 * 9)
        row(mid, "Ø3 cross pin shear, hub to stub", tau, ALLOW["pin_shear_yield"][0] / sf, "pin_shear_yield", "MPa")
    Zout = 60 * 10 ** 2 / 6
    m_col = (f["thrust_d"] * (F.Z_AX_D - (-76)) + f["thrust_i"] * (F.Z_AX_I - (-76))) / 1000
    row("column", "out-of-plane bending at ring top (thrust)", m_col * 1000 / Zout, al, "al_yield", "MPa")
    comp = (sd["R_in"] + si["R_in"]) / (60 * 10)
    row("column", "in-plane direct (bushing loads)", comp, al, "al_yield", "MPa")
    row("bplate_out", "in-plane direct (bushing loads)", (sd["R_out"] + si["R_out"]) / 600, al, "al_yield", "MPa")
    m_mp = (M_N23 * g * 38 + M_N17 * g * 24) / 1000
    Zmp = 60 * 6 ** 2 / 6
    row("mplate", "out-of-plane bending, motor weight", m_mp * 1000 / Zmp, al, "al_yield", "MPa")
    for sid in ("side_plate_a", "side_plate_b"):
        tau = (f["thrust_d"] + f["thrust_i"] + f["Ftd"] + f["Fti"]) / 2 / (6 * (SUP["m_plate"][1] - SUP["in_plate"][0]))
        row(sid, "in-plane shear tying plates", tau, al * 0.577, "al_yield", "MPa")
    for cid, T, k in (("coupling_d", f["Ftd"] * R_P, "coupling_T"), ("coupling_i", f["Fti"] * R_P, "coupling_T")):
        row(cid, "torque", T, ALLOW[k][0] / sf, k, "N m")
    # motors: torque demand against holding (SF 1, the cap defines the limit)
    dem23 = f["Ftd"] * R_P
    if c["L"]:
        H = c["L"]  # lateral at the top end, no stabilizer
        share23 = ST["k_t23"] / (ST["k_t23"] + ST["k_t17"])
        dem23 = (T_CAP if c["T"] else 0) + 2 / 3 * H * share23 * R_P
    row("nema23", "shaft torque demand vs holding at R4 cap", dem23, T_CAP, "n23_hold_cap", "N m")
    row("nema17", "shaft torque vs 12.1a hold bound", f["Fti"] * R_P, T17, "n17_hold", "N m")
    # bolts: 2 at inner support (hub), 2 at outer (lobe), M5 8.8 DECLARED here
    ten = max(0.0, -bs["R_in"]) / 2, max(0.0, -bs["R_out"]) / 2       # support pulling up -> bolts in tension
    shear = (f["Ftd"] + f["Fti"] + f["thrust_d"] + f["thrust_i"]) / 4
    row("box_bolts", "tension per bolt (worst support)", max(ten), ALLOW["m5_proof"][0] / sf, "m5_proof", "N")
    rows["box_bolts"][-1].update(shear_per_bolt_N=round(shear, 1), R_in=round(bs["R_in"], 1), R_out=round(bs["R_out"], 1))
    Pl = abs(bs["R_out"])
    row("lobe", "cantilever r 200 to 254.83 bending", Pl * ST["arm_lobe"] / (60 * 144 / 6), al, "al_yield", "MPa")
    rows["lobe"][-1].update(tip_load_N=round(Pl, 1), defl_mm=round(Pl * ST["c_lobe_tip"], 4))
    Pr = abs(bs["net_down"])
    row("ring", "plate between screws, SS beam chord 355.1", Pr * ST["chord"] / 4 / (70 * 144 / 6), al, "al_yield", "MPa")
    rows["ring"][-1].update(box_load_N=round(Pr, 1), defl_mm=round(Pr * ST["c_ring"], 4))
    return dict(forces={k: round(v, 2) for k, v in f.items()}, members=rows, sf=sf)

# ---------------- coaxiality ----------------
# frame: 'drill' (orbits with the drill), 'ring_cyc' (ring-fixed, cyclic), 'ring' (ring-fixed static at seating)
# Each: input value, tag, source, multiplier to tip (DERIVED), basis membership.
K3 = LEVER / R3                                                         # 3.901 tip mm per mm single-pinion dz
TERMS = [
    dict(id="bevel_axial_runout", frame="drill", inp=0.050, unit="mm Fr", tag="ASSUMED",
         src="ISO 17485 grade 8 class for m 3.5, d 336; not on disk", mult=LEVER / X_MEAN / 2,
         how="wobble amplitude Fr/2 over r 153.2, x 896.5"),
    dict(id="bevel_radial_ecc", frame="drill", inp=0.050, unit="mm Fr", tag="ASSUMED", src="same", mult=0.5,
         how="eccentricity Fr/2, 1:1 at tip"),
    dict(id="pinion_angle_error", frame="ring_cyc", inp=0.05 * 1.8 * math.pi / 180 * R_P * 1000, unit="mm tangential",
         tag="ASSUMED", src="hybrid stepper step accuracy 5 percent (R5 placeholder class), catalog not on disk",
         mult=2 / 3, how="one pinion off: ring translation 2/3 e"),
    dict(id="bushing_clearance_diff", frame="ring", inp=(0.052 - 0.016) * (0.5 + OVH / SPAN), unit="mm dz",
         tag="ASSUMED", src="Ø12 F7 bore / h7 shaft, clearance 0.016 to 0.052, ISO 286; bushing catalog would settle",
         mult=K3, how="dz/(1.5 r) x 896.5"),
    dict(id="tooth_thickness_diff", frame="ring", inp=0.05 * 1.39, unit="mm dz", tag="ASSUMED",
         src="tooth thickness tolerance 0.05 per pinion, ISO 23509 class; 1.39 axial per unit (fit r6)", mult=K3,
         how="dz/(1.5 r) x 896.5"),
    dict(id="pinion_axis_height", frame="ring", inp=0.04, unit="mm dz", tag="ASSUMED",
         src="bushing bore position +/-0.02 in each box, box seat on ring", mult=K3, how="dz/(1.5 r) x 896.5"),
    dict(id="pinion_axial_position", frame="ring", inp=0.10 * math.tan(gam), unit="mm dz", tag="ASSUMED",
         src="hub face / flange 1.5 +/-0.05; dz = d_e_r tan gamma", mult=K3, how="dz/(1.5 r) x 896.5"),
    dict(id="wear_diff", frame="ring", inp=0.01 * 1.39, unit="mm dz", tag="DECLARED",
         src="B1 case 0.01 wear difference (test plan T12b-8)", mult=K3, how="dz/(1.5 r) x 896.5"),
]

def term_values():
    return {t["id"]: dict(frame=t["frame"], tip=round(t["inp"] * t["mult"], 4), inp=round(t["inp"], 4),
                          tag=t["tag"], src=t["src"], how=t["how"]) for t in TERMS}

def lateral_solve(L, z_s=None, k_s=0.0, T_drive=0.0):
    """Rigid drill, lateral spring k_m at the mesh plane (motor holding through the meshes),
    rotational spring k_theta (three-point vertical), optional stabilizer k_s at z_s. Returns tip mm etc."""
    k_m = 1.5 * (ST["k_t23"] * math.sqrt(max(0.0, 1 - (T_drive / T_CAP) ** 2)) + ST["k_t17"])
    kth = ST["k_theta"]                                                 # N mm / rad
    zr = z_s if z_s is not None else Z_MESH
    d = Z_MESH - zr
    # x(z) = u + th (z - zr); eqs: force, moment about zr
    A = [[k_s + k_m, k_m * d], [k_m * d, kth + k_m * d * d]]
    bvec = [L, L * (Z_TIP - zr)]
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    u = (bvec[0] * A[1][1] - A[0][1] * bvec[1]) / det
    th = (A[0][0] * bvec[1] - A[1][0] * bvec[0]) / det
    tip = u + th * (Z_TIP - zr)
    H_mesh = k_m * (u + th * d)
    dV = kth * abs(th) / R3                                             # max pinion vertical change
    E, Ib = ALLOW["al_E"][0], math.pi / 64 * (152.4 ** 4 - 146.05 ** 4)
    cant = (zr - Z_TIP)
    bend = L * cant ** 3 / (3 * E * Ib)
    return dict(k_m=round(k_m, 2), u=u, theta=th, tip_rigid=tip, bend=bend, tip=abs(tip) + bend, H_mesh=H_mesh,
                R_stab=L - H_mesh, dV=dV, n23_demand=2 / 3 * abs(H_mesh) * ST["k_t23"] / (ST["k_t23"] + ST["k_t17"]) * R_P + T_drive)

def coax():
    tv = term_values()
    e_rot = sum(v["tip"] for v in tv.values() if v["frame"] == "drill")
    e_cyc = sum(v["tip"] for v in tv.values() if v["frame"] == "ring_cyc")
    e_stat = sum(v["tip"] for v in tv.values() if v["frame"] == "ring")
    T_run = 3.15 / 18                                                    # cut torque left at 0.5 (recheck r6), per motor
    # as drawn: no stabilizer
    asis = lateral_solve(L_TIP, T_drive=T_run)
    V0 = W_ST / 3
    liftoff_L = V0 * R3 / LEVER                                         # tip load at which one pinion unloads
    liftoff_L_cf = (W_CF / 3) * R3 / LEVER
    skip_L = (T_CAP - T_run) / (2 / 3 * R_P) * (ST["k_t23"] + ST["k_t17"]) / ST["k_t23"]
    skip_L_idle = T_CAP / (2 / 3 * R_P) * (ST["k_t23"] + ST["k_t17"]) / ST["k_t23"]
    clamp_play = 0.10 / (2 * math.sin(a20) * math.sin(GAM)) + 0.10 + 0.052 * (1 + 2 * OVH / SPAN) / 2
    asis_tilt_play = clamp_play * K3
    asis_dyn = asis["tip"] + asis_tilt_play
    a_asis = e_stat + e_rot + e_cyc + asis_dyn
    b_asis = 0.50 + 2 * (e_rot + e_cyc) + asis_dyn
    # stabilizer ring on the outer barrel: rollers adjusted to put the barrel on the ring axis at z_s
    stab = {}
    for z_s in (-540.0, -740.0, -840.0):
        for k_s in (5000.0, 20000.0, 50000.0):
            s = lateral_solve(L_TIP, z_s=z_s, k_s=k_s, T_drive=T_run)
            red = (z_s - Z_TIP) / LEVER                                 # tilt terms scale to the stabilizer lever
            adj = 0.010                                                  # roller set residual, ASSUMED
            band = 0.010                                                 # band roundness under rollers, ASSUMED, drill-fixed
            e_rot_s = tv["bevel_axial_runout"]["tip"] * red + band
            e_cyc_s = 0.0                                                # translation of the top no longer reaches the tip
            e_stat_s = e_stat * red + adj
            dyn = s["tip"]
            stab[f"z{int(z_s)}_k{int(k_s / 1000)}"] = dict(
                z_s=z_s, k_s_N_per_um=k_s / 1000, lever_ratio=round(red, 4), e_rot=round(e_rot_s, 4),
                e_static=round(e_stat_s, 4), de_L=round(dyn, 4), roller_load_N=round(s["R_stab"], 1),
                mesh_lateral_N=round(s["H_mesh"], 2), dV_pinion_N=round(s["dV"], 1),
                n23_demand_Nm=round(s["n23_demand"], 3), bend=round(s["bend"], 4),
                e_a_WT=round(e_stat_s + e_rot_s, 4), e_a_WTIL=round(e_stat_s + e_rot_s + dyn, 4),
                e_b=round(0.50 + 2 * e_rot_s + dyn, 4), e_b_chain=round(0.953 + 2 * e_rot_s + dyn, 4),
                e_a_tipset_WT=round(adj + e_rot_s, 4), e_a_tipset_WTIL=round(adj + e_rot_s + dyn, 4))
    # required stabilizer stiffness at z -840 for e_a (tip-indicated set) <= 0.047
    req = None
    for kk in range(1000, 200001, 500):
        s = lateral_solve(L_TIP, z_s=-840.0, k_s=float(kk), T_drive=T_run)
        e = 0.010 + tv["bevel_axial_runout"]["tip"] * (-840.0 - Z_TIP) / LEVER + 0.010 + s["tip"]
        if e <= 0.047:
            req = kk / 1000; break
    return dict(k_s_req_840_N_per_um=req, terms=tv, e_rot=round(e_rot, 4), e_cyc=round(e_cyc, 4), e_static=round(e_stat, 4),
                asis=dict(lateral=dict((k, round(v, 4)) for k, v in asis.items()), clamp_play_mm=round(clamp_play, 4),
                          tilt_play_tip=round(asis_tilt_play, 3), de_L=round(asis_dyn, 3),
                          e_a_WT=round(e_stat + e_rot + e_cyc, 4), e_a_WTIL=round(a_asis, 3),
                          e_b_WT=round(0.50 + 2 * (e_rot + e_cyc), 4), e_b_WTIL=round(b_asis, 3),
                          e_b_chain_WTIL=round(0.953 + 2 * (e_rot + e_cyc) + asis_dyn, 3),
                          liftoff_L_steel=round(liftoff_L, 1), liftoff_L_cfpc=round(liftoff_L_cf, 1),
                          skip_L_running=round(skip_L, 1), skip_L_idle=round(skip_L_idle, 1),
                          barrel_bend_800=round(L_TIP * 800 ** 3 / (3 * ALLOW["al_E"][0] * math.pi / 64 * (152.4 ** 4 - 146.05 ** 4)), 4)),
                stabilizer=stab, stiffness={k: (round(v, 6) if isinstance(v, float) else v) for k, v in ST.items()})

# ---------------- drive torque loop (T12b-6) ----------------
# (member_from, member_to, class, named face). Class C = contact carrying the torque.
TORQUE_LOOP = {
    "drive": [
        ("nema23_rotor", "coupling_d", "C", "motor shaft Ø8 flat / coupling hub set screw"),
        ("coupling_d", "stub_d", "C", "jaw spider / hub bore Ø12 with set screw on flat"),
        ("stub_d", "drill_pinion", "C", "Ø3 cross pin through pinion hub and stub"),
        ("drill_pinion", "drill_bevel_flange", "C", "drill mesh, drive flanks (both flanks seated)"),
        ("drill_bevel_flange", "back_cap", "C", "flange underside / cap aft face z_F 0, 12 x M6 clamp friction, pilot Ø236 H7"),
        ("back_cap", "outer_barrel", "C", "barrel-to-cap joint, bond and 6 x Ø4 dowels z_F -123.5"),
        ("outer_barrel", "cutter", "C", "cutter to barrel tip joint (cutter drawing)"),
        ("cutter", "core", "C", "kerf contact, cutter teeth on core"),
        ("core", "collet", "C", "collet bore on core OD, clamped"),
        ("collet", "holder", "C", "collet cone / holder cone"),
        ("holder", "receiver", "C", "holder pilot in receiver register bore, nut clamp"),
        ("receiver", "base_plate", "C", "receiver spigot in plate hole, bolts"),
        ("base_plate", "frame", "C", "plate keys in rail slot line C, bolts"),
        ("frame", "screw_anchors", "C", "anchor blocks on frame members, bolts"),
        ("screw_anchors", "jack_screws", "C", "anchor bearings, lateral"),
        ("jack_screws", "nuts", "C", "Tr12 thread flanks, lateral at r 205"),
        ("nuts", "ring", "C", "nut housings Ø50 on ring lobes, r 205"),
        ("ring", "lobe", "C", "integral, lobe root r 200"),
        ("lobe", "support_box", "C", "box base on lobe top face z_F -76, 4 x M5"),
        ("support_box", "motor_plate", "C", "motor plate to side plates, bolts"),
        ("motor_plate", "nema23_stator", "C", "NEMA 23 face pilot and 4 x M5 on motor plate face r 257.83"),
    ],
    "iris_to_spider": [
        ("nema17_rotor", "coupling_i", "C", "motor shaft Ø5 flat / coupling hub set screw"),
        ("coupling_i", "stub_i", "C", "jaw spider / hub bore Ø12"),
        ("stub_i", "iris_pinion", "C", "Ø3 cross pin"),
        ("iris_pinion", "iris_bevel", "C", "iris mesh, drive flank"),
        ("iris_bevel", "iris_flange", "C", "iris flange disc on iris bevel, z_F 23.91 to 31.91"),
        ("iris_flange", "rod", "C", "Ø3 dowel through flange hub and rod"),
        ("rod", "sun_shaft", "C", "hex 8 A/F x 15 in sun-shaft socket, flats"),
        ("sun_shaft", "psru_input_stage", "C", "input sun teeth / 5 planets; free input carrier"),
        ("psru_input_stage", "psru_output_stage", "C", "sun shaft output sun / 3 planets on spider pins"),
        ("psru_output_stage", "output_spider", "C", "planet pins in output spider plate"),
        ("output_spider", "INTERFACE_other_developer", "C", "spider plate underside z_F -114.30: interface, other developer (R14)"),
    ],
    "reaction_to_cap": [
        ("psru_ring_gears", "back_cap", "C", "ring gears fixed in cap bore Ø220, anti-rotation"),
        ("back_cap", "drill_bevel_flange", "C", "12 x M6 clamp, z_F 0"),
        ("drill_bevel_flange", "drill_pinion", "C", "drill mesh"),
        ("drill_pinion", "support_box", "C", "stub, bushings, plates"),
        ("support_box", "nema17_stator", "C", "NEMA 17 face on motor plate"),
    ],
}

def run():
    out = dict(inputs=dict(W_steel=W_ST, W_cfpc=W_CF, T_cap_Nm=T_CAP, Ft_drill_cap=round(FT_D_CAP, 2), T17=T17,
                           Ft_iris=round(FT_I, 2), L_tip=L_TIP, F_stall=F_STALL, r_p_mm=round(R_P * 1000, 3),
                           x_mean=round(X_MEAN, 2), overhang=round(OVH, 2), span=SPAN, lever=LEVER),
               member_ids=MEMBER_IDS, cases={k: members_case(k) for k in CASES})
    # T12b-4 reproduction: W+T inner bushing (fit r6 227.0)
    out["fit_check_WT_bush_d_in_N"] = out["cases"]["WT"]["members"]["bush_d_in"][0]["load_N"]
    out["fit_check_W_bush_d_in_N"] = out["cases"]["W"]["members"]["bush_d_in"][0]["load_N"]
    out["coax"] = coax()
    # worst ratio per case
    worst = {}
    for cn, cd in out["cases"].items():
        best = max(((r["ratio"], mid, r["quantity"]) for mid, rs in cd["members"].items() for r in rs if r["ratio"] is not None))
        worst[cn] = best
    out["worst"] = worst
    out["torque_loop"] = TORQUE_LOOP
    # ring-to-frame lateral (outside the R12 term set; Sean S2 guide rods), record only
    Ir = math.pi * 20 ** 4 / 64; Lr = 1910.5
    kff, kpp = 192 * 2e5 * Ir / Lr ** 3, 48 * 2e5 * Ir / Lr ** 3
    out["ring_to_frame_record"] = dict(rods=2, d=20, L=Lr, k_fixed_N_mm=round(2 * kff, 1), k_pinned_N_mm=round(2 * kpp, 1),
                                       u_fixed_mm=round(L_TIP / (2 * kff), 2), u_pinned_mm=round(L_TIP / (2 * kpp), 2))
    json.dump(out, open(os.path.join(HERE, "loads.json"), "w"), indent=1)
    return out

if __name__ == "__main__":
    o = run()
    print("members", len(o["member_ids"]), o["member_ids"])
    print("fit check W+T bush_d_in", o["fit_check_WT_bush_d_in_N"], "W", o["fit_check_W_bush_d_in_N"])
    for k, v in o["worst"].items():
        print("worst", k, v)
    c = o["coax"]
    print("terms", json.dumps(c["terms"], indent=0)[:2000])
    print("e_rot", c["e_rot"], "e_cyc", c["e_cyc"], "e_static", c["e_static"])
    print("asis", json.dumps(c["asis"]))
    for k, v in c["stabilizer"].items():
        print(k, v)
    print("stiff", c["stiffness"])
    print("SENTINEL loads.py done")
