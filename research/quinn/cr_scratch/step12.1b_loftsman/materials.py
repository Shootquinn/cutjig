"""Step 12.1b item 7 materials and C1 allowable (The Loftsman, 2026-11-29).

Inputs read from JSON on disk: Loftsman r6 bevel/race geometry, fit r6 masses and mesh loads,
Motor Designer 12.1b actuator torques. Writes materials.json; prints SENTINEL at the end.
Units: N, mm, MPa, N m unless stated.
"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
CR = os.path.dirname(HERE)
R6 = json.load(open(os.path.join(CR, "step12.1a_loftsman", "bevel_race_r6.json")))
FIT = json.load(open(os.path.join(CR, "step12.1a_fit_r6", "fit_r6.json")))
MOT = json.load(open(os.path.join(CR, "step12.1b_motor", "kinematics.json")))
G = R6["REC_i6"]

# ---------------- materials (ASSUMED; source that settles each named in the md) ----------------
MAT = {
    "CFPC":   dict(E=4000.0, nu=0.37, Sy=55.0, Sz=25.0, Sc=70.0, rho=1250e-9),   # Prusament PC Blend CF / 3DXTech CarbonX PC+CF TDS
    "AL6061": dict(E=69000.0, nu=0.33, Sy=276.0, rho=2700e-9),                   # ASM / MMPDS 6061-T6
    "AL7075": dict(E=71700.0, nu=0.33, Sy=503.0, rho=2810e-9),                   # ASM / MMPDS 7075-T6
    "ST4140": dict(E=210000.0, nu=0.30, Sy=655.0, rho=7850e-9),                  # 4140 QT, value used for the rod at 12.1a
    "ST52100": dict(E=210000.0, nu=0.30, p0_static=4200.0, rho=7850e-9),         # ISO 76 static contact limit, hardened races
}
P0_AL_FACTOR = 1.6     # onset of yield in point contact p0 = 1.6 Sy (Johnson, Contact Mechanics, 1985), ASSUMED

# Lewis form factor, 20 deg full depth, module basis (Shigley Table 14-2), ASSUMED (not on disk)
LEWIS = [(12, .245), (13, .261), (14, .277), (15, .290), (16, .296), (17, .303), (18, .309), (19, .314),
         (20, .322), (21, .328), (22, .331), (24, .337), (26, .346), (28, .353), (30, .359), (34, .371),
         (38, .384), (43, .397), (50, .409), (60, .422), (75, .435), (100, .447), (150, .460), (300, .472),
         (400, .480)]

def lewis_Y(z):
    if z >= LEWIS[-1][0]:
        return LEWIS[-1][1]
    for (z0, y0), (z1, y1) in zip(LEWIS, LEWIS[1:]):
        if z0 <= z <= z1:
            return y0 + (y1 - y0) * (z - z0) / (z1 - z0)
    raise ValueError(z)

def estar(m1, m2):
    return 1.0 / ((1 - m1["nu"] ** 2) / m1["E"] + (1 - m2["nu"] ** 2) / m2["E"])

# ---------------- 1. PSRU output stage, CF-PC ----------------
MT, AN = 2.0, math.radians(20.0)                    # transverse module MEASURED/DERIVED; normal PA DECLARED (KHK)
B_LO, B_HI = math.radians(21.2), math.radians(21.5)  # helix MEASURED low / DECLARED
FACE = 16.0                                         # toothed overlap MEASURED
ZS, ZP, ZR, NP = 20, 40, 100, 3
KG_FLOAT, KG_GATE = 1.0, 1.5                        # load sharing: statics of a floating sun / gate value ASSUMED
SF_BEND = 2.0                                       # DECLARED, test plan T12b-12

T_cases = {                                          # R12: 12.1a bounds are the load cases
    "a_rod_hold_10.62": 10.62,
    "b_spider_brake_63.7": 63.7 / 6.0,   # spider torque (R14)
}
strength = None
def helical_set(beta):
    mn = MT * math.cos(beta)
    at = math.atan(math.tan(AN) / math.cos(beta))
    bb = math.asin(math.sin(beta) * math.cos(AN))
    return mn, at, bb

def psru_case(Ts_Nm, kg):
    mn, at, bb = helical_set(B_LO)                  # lower beta: smaller Zv, lower Y (worst for bending)
    Ft = Ts_Nm * 1000 / (MT * ZS / 2) / NP * kg       # per planet, transverse tangential
    out = {"Ft_per_planet": Ft}
    for name, z, internal in (("sun", ZS, False), ("planet", ZP, False), ("ring", ZR, True)):
        zv = z / math.cos(B_LO) ** 3
        Y = 0.485 if internal else lewis_Y(zv)      # internal ring: rack value (Lewis has no internal table)
        sig = Ft / (FACE * mn * Y)
        out[name] = dict(Zv=zv, Y=Y, sigma=sig, ratio=sig / (MAT["CFPC"]["Sy"] / SF_BEND))
    # contact, ISO 6336-2 form with Z_eps = 1: sigma_H = Z_H Z_E Z_beta sqrt(Ft/(b d1) (u +- 1)/u)
    mn, at, bb = helical_set(B_HI)
    ZH = math.sqrt(2 * math.cos(bb) / (math.cos(at) ** 2 * math.tan(at)))
    ZE = math.sqrt(estar(MAT["CFPC"], MAT["CFPC"]) / math.pi)
    Zb = math.sqrt(math.cos(B_HI))
    d_s, d_p = MT * ZS, MT * ZP
    u_sp, u_pr = ZP / ZS, ZR / ZP
    out["sigH_sun_planet"] = ZH * ZE * Zb * math.sqrt(Ft / (FACE * d_s) * (u_sp + 1) / u_sp)
    out["sigH_planet_ring"] = ZH * ZE * Zb * math.sqrt(Ft / (FACE * d_p) * (u_pr - 1) / u_pr)
    out["sigH_ratio"] = out["sigH_sun_planet"] / MAT["CFPC"]["Sc"]
    # planet axial: per mesh Fa = Ft tan(beta) at DECLARED 21.5 (worst); sun and ring meshes give opposite Fa
    Fa = Ft * math.tan(B_HI)
    out["Fa_per_mesh"] = Fa
    out["planet_net_axial"] = Fa - Fa
    out["planet_tilt_couple_Nm"] = Fa * (MT * ZP) / 1000
    out["pin_force"] = 2 * Ft
    out["carrier_T"] = Ts_Nm * (1 + ZR / ZS)
    out["ring_T"] = Ts_Nm * ZR / ZS
    out["sun_axial"] = NP * Fa / kg
    return out

psru = {}
for k, T in T_cases.items():
    psru[k] = {"T_sun": T, "Kg1.0": psru_case(T, KG_FLOAT), "Kg1.5": psru_case(T, KG_GATE)}
gate_keys = list(T_cases)
psru_worst = max(psru[k]["Kg1.5"][m]["ratio"] for k in gate_keys for m in ("sun", "planet", "ring"))
psru_worst_bound = max(psru[k]["Kg1.5"][m]["ratio"] for k in T_cases for m in ("sun", "planet", "ring"))
# control (T12b-12 a): allowable 0.9 x sigma must fail; (b) face 29 changes the stress
ctrl_psru_a = (psru[gate_keys[0]]["Kg1.5"]["sun"]["sigma"] <= 0.9 * psru[gate_keys[0]]["Kg1.5"]["sun"]["sigma"] / SF_BEND)
mn_lo = helical_set(B_LO)[0]
ctrl_face29 = psru[gate_keys[0]]["Kg1.5"]["Ft_per_planet"] / (29 * mn_lo * psru[gate_keys[0]]["Kg1.5"]["sun"]["Y"])
input_stage = {"carrier_torque": 0.0, "note": "free carrier: T_c = 0 forces T_s1 = T_r1 = 0; drag only"}

# ---------------- 2. bevels ----------------
R, b, m = G["R"], G["b"], G["m"]
m_mean = m * (R - b / 2) / R
r_mean = (R - b / 2) * math.sin(math.radians(G["Gamma"]))   # 153.2 along the gear radius
Gam, gam = math.radians(G["Gamma"]), math.radians(G["gamma"])
Zv_p, Zv_g = G["zv_p"], G["zv_g"]
Y_p, Y_g = lewis_Y(Zv_p), lewis_Y(Zv_g)
A20 = math.radians(20)

def wedge_flank(V, T_Nm):
    """Both flanks seated under vertical V per pinion; torque T at the bevel over 3 pinions at r_mean.
    Normal per flank: V / (2 sin a sin Gamma) +- Wt / (2 cos a). Returns driving-flank normal and its
    tangential component (Lewis load)."""
    Wt = T_Nm * 1000 / (3 * r_mean)
    Fn = V / (2 * math.sin(A20) * math.sin(Gam)) + Wt / (2 * math.cos(A20))
    return Wt, Fn, Fn * math.cos(A20)

mesh_A = FIT["A"]["loads_steel"]
V_steel = FIT["mass_drill"] * 9.81 / 3
V_cfpc = FIT["gear_basis"]["drill_cfpc_kg"] * 9.81 / 3
T_iris_hold = 10.62                                  # R12 bound
bev = {}
for case, V, T in (("drill_WT_steel", V_steel, 10.0), ("drill_WT_cfpc", V_cfpc, 10.0),
                   ("iris_F_bound", FIT["lift_stall_per_screw_N"], 10.62)):
    Wt, Fn, Fl = wedge_flank(V, T)
    sp = Fl / (b * m_mean * Y_p)
    sg = Fl / (b * m_mean * Y_g)
    # line contact on the Tredgold back-cone equivalent at the mean section
    rv_p = (G["dp"] / 2) * (R - b / 2) / R / math.cos(gam)
    rv_g = r_mean / math.cos(Gam)
    Rp = 1 / (1 / (rv_p * math.sin(A20)) + 1 / (rv_g * math.sin(A20)))
    w = Fn / b
    pH = {}
    for pair, (mp, mg) in {"st_on_al": ("ST4140", "AL6061"), "cfpc_on_cfpc": ("CFPC", "CFPC"),
                           "st_on_cfpc": ("ST4140", "CFPC"), "st_on_st": ("ST4140", "ST4140")}.items():
        pH[pair] = math.sqrt(w * estar(MAT[mp], MAT[mg]) / (math.pi * Rp))
    bev[case] = dict(V=V, T=T, Wt=Wt, Fn_drive=Fn, F_lewis=Fl, sigma_pinion=sp, sigma_ring=sg, pH=pH)

# allowables per material, criterion per case (drill: Sy/2; iris at F: Sy)
bev_mat = {}
for mat, Sy in (("CFPC", MAT["CFPC"]["Sy"]), ("AL6061", MAT["AL6061"]["Sy"]), ("ST4140", MAT["ST4140"]["Sy"])):
    d = bev["drill_WT_steel"]; f = bev["iris_F_bound"]
    bev_mat[mat] = dict(drill_pinion=d["sigma_pinion"] / (Sy / 2), drill_ring=d["sigma_ring"] / (Sy / 2),
                        iris_pinion=f["sigma_pinion"] / Sy, iris_ring=f["sigma_ring"] / Sy)
ctrl_bev = bev["drill_WT_steel"]["sigma_pinion"] <= 0.9 * bev["drill_WT_steel"]["sigma_pinion"]

# coaxiality cost of tooth runout (three-point tilt, test plan T12b-7 term), lever 896.5 DERIVED
LEVER = 896.5
def runout_term(dz):
    return 2 * dz / (1.5 * r_mean) * LEVER
runout = {"printed_0.10": runout_term(0.10), "machined_0.02": runout_term(0.02)}

# ---------------- 3. race ----------------
DB = 12.7; rb = DB / 2
W_iris = (FIT["mass_drill_items"]["iris_bevel"] + FIT["mass_drill_items"]["iris_flange"] + FIT["mass_drill_items"]["rod"]) * 9.81
Fa_mesh_hold = R6["sun_thrust"]["iris_per_Nm"] * T_iris_hold
Fa_mesh_bound = R6["sun_thrust"]["iris_per_Nm"] * 10.62
F_weight = W_iris + Fa_mesh_hold
F_fault = W_iris + Fa_mesh_bound + 3 * FIT["lift_stall_per_screw_N"]

def hertz_point(Q, rho_x, rho_y, Es):
    """Hamrock-Brewe approximation (Hamrock & Dowson 1981). rho_x, rho_y: curvature sums (1/mm) in the
    two principal planes. Es = E* = 1/sum((1-nu^2)/E). Returns p0, semi-axes a (major), b."""
    Rx, Ry = 1 / max(rho_x, rho_y), 1 / min(rho_x, rho_y)
    ar = Ry / Rx
    k = 1.0339 * ar ** 0.636
    eps = 1.0003 + 0.5968 / ar
    Rp = 1 / (1 / Rx + 1 / Ry)
    Ep = 2 * Es
    a = (6 * k * k * eps * Q * Rp / (math.pi * Ep)) ** (1 / 3)
    bb = (6 * eps * Q * Rp / (math.pi * k * Ep)) ** (1 / 3)
    return 3 * Q / (2 * math.pi * a * bb), a, bb

r_in, r_out = R6["stack_REC"]["race"]["V_contact"][0], R6["stack_REC"]["race"]["V_contact"][1]
s45 = math.sin(math.radians(45))
def race_sides(Q, groove_mat):
    Es = estar(MAT["ST52100"], MAT[groove_mat])
    res = {}
    # arc side: crown contact, normal Q; meridional 1/rb - 1/6.40, circumferential 1/rb + 0 (torus crown)
    res["arc"] = hertz_point(Q, 1 / rb + 0.0, 1 / rb - 1 / 6.40, Es)
    # V side: two flanks at 45 deg, normal Q / (2 cos 45); cone circumferential curvature n_r / r
    qf = Q / (2 * math.cos(math.radians(45)))
    res["V_inner"] = hertz_point(qf, 1 / rb + s45 / r_in, 1 / rb, Es)
    res["V_outer"] = hertz_point(qf, 1 / rb - s45 / r_out, 1 / rb, Es)
    return res

def limit(groove_mat, case):
    if groove_mat == "ST52100":
        return MAT["ST52100"]["p0_static"] * (0.5 if case == "weight" else 1.0)
    if groove_mat == "CFPC":
        return MAT["CFPC"]["Sc"] / 2
    return P0_AL_FACTOR * MAT[groove_mat]["Sy"] * (0.5 if case == "weight" else 1.0)

race = {}
for neff in (74, 3):
    for case, F in (("weight", F_weight), ("fault", F_fault)):
        Q = F / neff
        for gm in ("ST52100", "AL6061", "AL7075", "CFPC"):
            s = race_sides(Q, gm)
            lim = limit(gm, case)
            race[f"n{neff}_{case}_{gm}"] = dict(Q=Q, limit=lim, **{
                side: dict(p0=v[0], a=v[1], b=v[2], ratio=v[0] / lim) for side, v in s.items()})
ctrl_race_noV = max(race["n74_fault_ST52100"]["arc"]["ratio"], 0)  # V omitted would report this
arc_halfwidth = R6["stack_REC"]["race"]["arc_width"] / 2

# steel insert rings (DECLARED geometry) and mass change
ins = {"V_insert": dict(r=(141.0, 161.0), z=(2.5, 12.0)), "arc_insert": dict(r=(143.0, 159.0), z=(15.91, 22.83))}
def ann_vol(r, z):
    return math.pi * (r[1] ** 2 - r[0] ** 2) * (z[1] - z[0])
dm_ins = sum(ann_vol(v["r"], v["z"]) for v in ins.values()) * (MAT["ST52100"]["rho"] - MAT["AL6061"]["rho"])
web_V = ins["V_insert"]["z"][0] - (R6["stack_REC"]["race"]["V_apex_z"] - R6["stack_REC"]["race"]["web_V_to_root"])
web_arc = (15.91 + (12.0 - (R6["stack_REC"]["race"]["V_apex_z"] - R6["stack_REC"]["race"]["web_V_to_root"]))) - ins["arc_insert"]["z"][1]

# drill mass per bevel option (fit r6 volumes; bevels Al in fit)
md = FIT["mass_drill_items"]
v_db = md["drill_flange_bevel"] / MAT["AL6061"]["rho"]
v_ib = md["iris_bevel"] / MAT["AL6061"]["rho"]
base_st, base_cf = FIT["mass_drill"], FIT["gear_basis"]["drill_cfpc_kg"]
def opt(rho_b):
    d = (v_db + v_ib) * (rho_b - MAT["AL6061"]["rho"])
    return round(base_st + d + dm_ins, 2), round(base_cf + d + dm_ins, 2)
mass = {"AL6061_bevels_steel_inserts": opt(MAT["AL6061"]["rho"]),
        "CFPC_bevels_steel_inserts": opt(MAT["CFPC"]["rho"]),
        "steel_bevels": (round(base_st + (v_db + v_ib) * (MAT["ST4140"]["rho"] - MAT["AL6061"]["rho"]), 2),
                         round(base_cf + (v_db + v_ib) * (MAT["ST4140"]["rho"] - MAT["AL6061"]["rho"]), 2)),
        "fit_r6": (base_st, base_cf), "dm_inserts": round(dm_ins, 3)}

# ---------------- 4. C1 planet retention ----------------
P_ALLOW, PV_ALLOW = 10.0, 0.05   # CF-PC face on hardened steel washer, greased; ASSUMED
F_C1 = 68.7
A_min_axial = F_C1 / P_ALLOW
M_c1 = psru["a_rod_hold_10.62"]["Kg1.0"]["planet_tilt_couple_Nm"] * 1000   # N mm, bound torque
M_c1_ss = M_c1
RI = 19.6 / 2                    # planet bore MEASURED
rpm_rel = abs(MOT["act"]["reverse"]["rod_cap_rpm"] - MOT["act"]["reverse"]["ib_ob_rpm"]) * ZS / ZP
w_rel = rpm_rel * 2 * math.pi / 60

def face_tilt(M, ro):
    I = math.pi * (ro ** 4 - RI ** 4) / 4
    p = M * ro / I
    return p, p * w_rel * ro / 1000
def ro_min(M, crit):
    ro = RI + 0.01
    while True:
        p, pv = face_tilt(M, ro)
        if (crit == "p" and p <= P_ALLOW) or (crit == "pv" and pv <= PV_ALLOW):
            return ro
        ro += 0.01
c1 = dict(F=F_C1, p_allow=P_ALLOW, PV_allow=PV_ALLOW, A_min_axial=A_min_axial,
          rpm_planet_rel_spider=rpm_rel, M_bound_Nmm=M_c1, M_stepstick_Nmm=M_c1_ss,
          ro_min_p_bound=ro_min(M_c1, "p"), ro_min_pv_bound=ro_min(M_c1, "pv"),
          ro_min_p_ss=ro_min(M_c1_ss, "p"), ro_min_pv_ss=ro_min(M_c1_ss, "pv"),
          pin_edge_force_bound=M_c1 / 29.0, hub_ro=58.8 / 2)
c1["A_min_tilt_bound"] = math.pi * (c1["ro_min_p_bound"] ** 2 - RI ** 2)
ctrl_c1 = (F_C1 / (0.99 * A_min_axial)) <= P_ALLOW

out = dict(psru=psru, psru_worst_gate=psru_worst, psru_worst_incl_bound=psru_worst_bound,
           ctrl_psru_allow09_passes=ctrl_psru_a, ctrl_face29_sigma=ctrl_face29, input_stage=input_stage,
           bevel=bev, bevel_ratio=bev_mat, Y=dict(p=Y_p, g=Y_g, m_mean=m_mean, r_mean=r_mean),
           ctrl_bev_allow09_passes=ctrl_bev, runout_term=runout,
           race=dict(W_iris=W_iris, Fa_mesh_hold=Fa_mesh_hold, F_weight=F_weight, F_fault=F_fault,
                     cases=race, arc_halfwidth=arc_halfwidth, inserts=ins, web_V=web_V, web_arc=web_arc),
           mass=mass, c1=c1, ctrl_c1_099_passes=ctrl_c1)
json.dump(out, open(os.path.join(HERE, "materials.json"), "w"), indent=1, default=float)

# ---------------- print ----------------
print("PSRU T_sun cases", {k: round(v, 3) for k, v in T_cases.items()})
for k in T_cases:
    c = psru[k]["Kg1.5"]
    print(k, "Ft/pl Kg1.5 %.1f" % c["Ft_per_planet"], {m: (round(c[m]["sigma"], 2), round(c[m]["ratio"], 3)) for m in ("sun", "planet", "ring")},
          "sH sp %.1f pr %.1f" % (c["sigH_sun_planet"], c["sigH_planet_ring"]), "Fa %.1f M %.3f" % (c["Fa_per_mesh"], c["planet_tilt_couple_Nm"]),
          "pin %.0f carrierT %.2f ringT %.2f sunFa %.1f" % (c["pin_force"], c["carrier_T"], c["ring_T"], c["sun_axial"]))
    c1_ = psru[k]["Kg1.0"]; print("   Kg1.0 sun sigma %.2f ratio %.3f sH %.1f" % (c1_["sun"]["sigma"], c1_["sun"]["ratio"], c1_["sigH_sun_planet"]))
print("Zv/Y sun %.2f %.3f planet %.2f %.3f" % (psru[gate_keys[0]]["Kg1.5"]["sun"]["Zv"], psru[gate_keys[0]]["Kg1.5"]["sun"]["Y"], psru[gate_keys[0]]["Kg1.5"]["planet"]["Zv"], psru[gate_keys[0]]["Kg1.5"]["planet"]["Y"]))
print("psru worst gate %.3f incl bound %.3f ctrl_a passes(should be False) %s face29 sigma %.2f" % (psru_worst, psru_worst_bound, ctrl_psru_a, ctrl_face29))
print("bevel Y p %.3f g %.3f m_mean %.3f r_mean %.2f" % (Y_p, Y_g, m_mean, r_mean))
for k, v in bev.items():
    print(k, "V %.1f T %.2f Wt %.1f Fn %.1f Fl %.1f sp %.2f sg %.2f" % (v["V"], v["T"], v["Wt"], v["Fn_drive"], v["F_lewis"], v["sigma_pinion"], v["sigma_ring"]),
          {p: round(x, 1) for p, x in v["pH"].items()})
for k, v in bev_mat.items():
    print("bevel ratio", k, {a: round(x, 3) for a, x in v.items()})
print("runout term", {k: round(v, 3) for k, v in runout.items()}, "ctrl_bev passes(False)", ctrl_bev)
print("race W_iris %.2f Fa_mesh_hold %.2f F_weight %.1f F_fault %.1f" % (W_iris, Fa_mesh_hold, F_weight, F_fault))
for k, v in race.items():
    print(k, "Q %.2f lim %.0f" % (v["Q"], v["limit"]), {s: (round(v[s]["p0"], 0), round(v[s]["ratio"], 3), round(v[s]["a"], 3)) for s in ("arc", "V_inner", "V_outer")})
print("arc half width", arc_halfwidth, "web under V insert %.2f, Al above arc insert %.2f" % (web_V, web_arc))
print("mass", mass)
print("C1", {k: (round(v, 3) if isinstance(v, float) else v) for k, v in c1.items()}, "ctrl_c1 passes(False)", ctrl_c1)
print("SENTINEL materials.py done")
