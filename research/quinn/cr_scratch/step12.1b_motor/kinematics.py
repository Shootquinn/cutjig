"""Step 12.1b Motor Designer: iris-drive kinematics (item 2), step-stick actuator capacity, C2 / T12a-16 running load.
Frame: z_F = 0 at the back cap aft face, +Z aft. Angles about +Z, CCW seen from +Z. Run: python kinematics.py out.json"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "step12.1a_motor"))
from pullout import pullout, MOTORS                        # 12.1a model (Steinmetz phasor form)

# ---- tooth counts (MEASURED, intake table l.28-33), cross-checked against psru_gears.json ----
TEETH = dict(Zs1=60, Zr1=100, Zp1=20, Zs2=20, Zr2=100, Zp2=40)
_txt = open(os.path.join(ROOT, "step12.1a_intake", "psru_gears.json")).read()
TEETH_JSON_HAS = {z: (f": {z}," in _txt or f": {z}\n" in _txt or f": {z}}}" in _txt) for z in (20, 40, 60, 100)}
I_B = 96 / 16                                               # bevel ratio, both sets (DECLARED R6/R7)
SENSE_D, SENSE_I = +1, -1                                   # T12a-9: omega_bevel.Z per +motor sense
DIR17 = -1                                                  # NEMA 17 DIR inverted at the driver
USTEP = 1.8 / 8                                             # deg motor per 1/8 microstep

def bevel_angles(S_d, S_i, sense_i=SENSE_I, dir17=DIR17):
    """Ground-frame bevel angles (deg) from step counts on the common clock."""
    th_m23, th_m17 = S_d * USTEP, dir17 * S_i * USTEP
    return SENSE_D * th_m23 / I_B, sense_i * th_m17 / I_B

def psru(th_d, th_i, rod_on="sun"):
    """Both rings fixed to the cap. Rod pinned to the iris flange, cap bolted to the drill flange."""
    rod = th_i - th_d
    k2 = TEETH["Zs2"] / (TEETH["Zs2"] + TEETH["Zr2"])     # sun -> carrier, ring fixed: 1/6
    k1 = TEETH["Zs1"] / (TEETH["Zs1"] + TEETH["Zr1"])     # input sun -> free input carrier: 0.375
    if rod_on == "sun":
        sun = rod; c1 = k1 * sun
    else:                                                 # control: rod drives the input carrier
        c1 = rod; sun = rod / k1
    ib = k2 * sun
    return dict(rod_cap=rod, sun_cap=sun, c1_cap=c1, ib_ob=ib, ib_ground=th_d + ib)

K = {}
r = psru(0.0, 1.0); K["coef_ib_per_rod"] = r["ib_ob"]; K["coef_c1_per_rod"] = r["c1_cap"]
assert abs(K["coef_ib_per_rod"] - 1 / 6) < 1e-9 and abs(K["coef_c1_per_rod"] - 0.375) < 1e-9
for D in (+1.0, -1.0, 0.0):
    r = psru(10.0, 10.0 + D); K[f"ib_at_delta_{D:+.0f}"] = r["ib_ob"]
    assert abs(r["ib_ob"] - D / 6) < 1e-9
td, ti = bevel_angles(4800 * 60, 4800 * 60)                # one minute at 4800 Hz, common clock
K["idle_one_min"] = dict(drill_deg=td, iris_deg=ti, ib_ob=psru(td, ti)["ib_ob"])
assert td == ti and psru(td, ti)["ib_ob"] == 0.0
td, ti = bevel_angles(1000, 999); r = psru(td, ti)         # NEMA 17 one microstep behind the clock
K["per_ustep_offset"] = dict(bevel_delta=ti - td, rod=r["rod_cap"], c1=r["c1_cap"], ib_ob=r["ib_ob"])
K["per_full_step_ib"] = 8 * abs(r["ib_ob"])
assert abs(K["per_ustep_offset"]["ib_ob"] + 0.00625) < 1e-12 and abs(K["per_full_step_ib"] - 0.05) < 1e-12
K["ustep_per_ib_deg"] = 1 / 0.00625
r = psru(0.0, 1.0, rod_on="carrier"); K["ctrl_rod_on_carrier_coef"] = r["ib_ob"]
K["ctrl_rod_on_carrier_fires"] = abs(r["ib_ob"] - 1 / 6) > 1e-9
td, ti = bevel_angles(1000, 1000, sense_i=+1); r = psru(td, ti)
K["ctrl_iris_sense_plus_ib"] = r["ib_ob"]; K["ctrl_iris_sense_plus_fires"] = r["ib_ob"] != 0.0
assert K["ctrl_rod_on_carrier_fires"] and K["ctrl_iris_sense_plus_fires"]

# ---- actuation speeds (n17 on the common-clock sense; 180 = sync) ----
def act(n17):
    d = (n17 - 180.0) / I_B
    return dict(n17=n17, bevel_delta_rpm=d, rod_cap_rpm=d, c1_cap_rpm=0.375 * d, ib_ob_rpm=d / 6, pinion_rpm=abs(n17))
ACT = {k: act(v) for k, v in dict(idle=180.0, half=90.0, stop=0.0, reverse=-180.0).items()}

# ---- iris inputs: conversion only, 1:1 barrel-to-leaf linkage UNVERIFIED ----
IRIS = {}
for name, ang in (("leaf_closed_62", 62.0), ("insitu2_test_90", 90.0)):
    IRIS[name] = dict(ib_deg=ang, ustep=ang * 160, full_step=ang * 20, bevel_delta_deg=6 * ang,
                      rod_turns=6 * ang / 360, s_at_half=ang / (abs(ACT["half"]["ib_ob_rpm"]) * 6),
                      s_at_stop=ang / (abs(ACT["stop"]["ib_ob_rpm"]) * 6))

# ---- actuator capacity at the R5 placeholder rated current (R12: information only) ----
m17 = MOTORS["17HS19-2004S1"]; KT = m17["Th"] / (math.sqrt(2) * m17["Ir"])   # 0.2086 N m/A pk
DERATE, ETA_B, MARGIN = 0.7, 0.90, 0.5
CASES = [("17HS19_rated_2.0A_rms", math.sqrt(2) * m17["Ir"])]
def t_po(I, rpm=180.0, Vs=48.0):
    Imod = pullout("17HS19-2004S1", rpm, Vs) / KT           # current the supply can force at this speed
    return DERATE * KT * min(I, Imod), Imod
ACTU = []
for name, I in CASES:
    Th = KT * I; Tpo, Imod48 = t_po(I); Tpo12, Imod12 = t_po(I, Vs=12.0)
    ACTU.append(dict(case=name, I_pk=I, T_hold=Th, T_po_180_48V=Tpo, I_model_48V=Imod48, T_po_180_12V=Tpo12, I_model_12V=Imod12,
                     rod_hold=3 * Th * I_B * ETA_B, rod_run=3 * MARGIN * Tpo * I_B * ETA_B, rod_brake=3 * Th * I_B,
                     ib_hold=3 * Th * 36 * ETA_B, ib_run=3 * MARGIN * Tpo * 36 * ETA_B, ib_brake=3 * Th * 36))
LOW = min(ACTU, key=lambda r: r["I_pk"]); HIGH = max(ACTU, key=lambda r: r["I_pk"])
REF_283 = dict(I_pk=2 * math.sqrt(2), rod_hold_eta1=3 * KT * 2 * math.sqrt(2) * 6)
ctrl_rated = 3 * KT * 2.0 * 36 * ETA_B                     # control: 2.0 A taken as peak must mismatch the 2.83 A pk row
assert abs(ctrl_rated - LOW["ib_hold"]) / LOW["ib_hold"] > 0.01
assert abs(LOW["rod_brake"] - 10.62) < 0.01 and abs(LOW["ib_brake"] - 63.7) < 0.05   # 12.1a bounds reproduce

# ---- C2 / T12a-16 running load per NEMA 17 ----
g0 = 9.81
MU_B, R_SH, R_FL = 0.15, 6.0e-3, 8.0e-3                     # bronze mu (ASSUMED); shaft r; thrust flange mean r (ASSUMED)
MU_ROLL, D_RACE = 0.0020, 0.302                             # rolling coefficient (ASSUMED, SKF simplified, angular contact)
ETA_M = 0.90                                                 # bevel mesh (DECLARED 12.1a basis)
R_MP, X_MEAN, C1, C2B, X_TOE, STUB_END = 25.53e-3, 153.2, 183.833, 213.833, 137.72, 230.833
ALPHA, GAM = math.radians(20.0), math.radians(9.462)
W_RACE = (2.943 + 1.093 + 0.026) * g0                       # iris bevel + iris flange + rod (fit r6 masses)
FA_PER_NM = 2.343                                            # iris mesh axial per N m rod torque (Loftsman r6)
m_pin, m_stub, m_cpl = 0.5, math.pi / 4 * 12**2 * (STUB_END - X_TOE) * 7850e-9, 0.05 / 2
def bush(Tp):
    """Bushing drag per pinion (N m at the motor) for pinion torque Tp (N m): weight plus mesh forces."""
    Ft = Tp / R_MP; Fr = Ft * math.tan(ALPHA) * math.cos(GAM); Fa = Ft * math.tan(ALPHA) * math.sin(GAM)
    L = C2B - C1
    def reac(P):
        R2 = sum(p * (x - C1) for p, x in P) / L; R1 = sum(p for p, _ in P) - R2
        return abs(R1) + abs(R2)
    sv = reac([(m_pin * g0 + Fr, X_MEAN), (m_stub * g0, (X_TOE + STUB_END) / 2), (m_cpl * g0, STUB_END - 3)])
    sh = reac([(Ft, X_MEAN)])
    return MU_B * (sv + sh) * R_SH + MU_B * Fa * R_FL, sv, sh
def c2(state, T_rod_iris=0.0, mu_roll=None):
    mu_roll = MU_ROLL if mu_roll is None else mu_roll
    a = ACT[state]; moving = a["bevel_delta_rpm"] != 0.0
    T_race = mu_roll * (W_RACE + FA_PER_NM * T_rod_iris) * D_RACE / 2 if moving else 0.0   # at the iris bevel
    T_slip = 0.0                                             # hex transmits torque; no rotation inside the joint
    T_psru = 0.0                                             # locked at idle; free-carrier no-load drag not on file
    T_bevel = T_race + T_rod_iris + T_psru
    T_mot = T_bevel / (3 * I_B)
    T_mesh = T_mot * (1 / ETA_M - 1)
    Tb, sv, sh = bush(T_mot) if a["pinion_rpm"] > 0 else (0.0, 0.0, 0.0)
    return dict(state=state, **a, T_race_bevel=T_race, T_race_motor=T_mot - T_rod_iris / (3 * I_B), T_slip=T_slip,
                T_psru=T_psru, T_mesh_motor=T_mesh, T_bush_motor=Tb, bush_sum_v_N=sv, bush_sum_h_N=sh,
                T_run_motor=T_mot - T_rod_iris / (3 * I_B) + T_mesh + Tb)
C2 = {s: c2(s) for s in ("idle", "half")}
C2["half_mu_roll_x10"] = c2("half", mu_roll=10 * MU_ROLL)
ctrl_race_abs = MU_ROLL * W_RACE * D_RACE / 2               # control (a): race drag at absolute 30 rpm at idle
assert ctrl_race_abs > 0 and C2["idle"]["T_race_bevel"] == 0.0
GATE = []
for row in ACTU:
    Tpo = row["T_po_180_48V"]; lim = MARGIN * Tpo
    for s in ("idle", "half", "half_mu_roll_x10"):
        Trun = C2[s]["T_run_motor"]; left = lim - Trun
        GATE.append(dict(case=row["case"], state=s, T_run=Trun, half_Tpo=lim, ratio=Trun / Tpo, passes=Trun <= lim,
                         left_motor=left, left_rod=3 * left * I_B * ETA_B, left_ib=3 * left * 36 * ETA_B))
ctrl_b = 1.01 * MARGIN * LOW["T_po_180_48V"] <= MARGIN * LOW["T_po_180_48V"]   # control (b) must FAIL
assert not ctrl_b

OUT = dict(teeth=TEETH, teeth_json_has=TEETH_JSON_HAS, kin=K, act=ACT, iris=IRIS, kt=KT, actuator=ACTU,
           gate_case=LOW["case"], strength_case=HIGH["case"],
           for_T12b_4=dict(case=HIGH["case"], I_pk=HIGH["I_pk"], rod_hold_eta1_Nm=3 * HIGH["T_hold"] * 6,
                           rod_hold_eta09_Nm=HIGH["rod_hold"], low_case_rod_hold_eta1_Nm=3 * LOW["T_hold"] * 6),
           for_T12b_12=dict(case=HIGH["case"], rod_hold_eta1_Nm=3 * HIGH["T_hold"] * 6, ib_brake_Nm=HIGH["ib_brake"],
                            low_case_ib_brake_Nm=LOW["ib_brake"], bound_12_1a=dict(rod=10.62, ib=63.7)),
           ref_283=REF_283, ctrl_rated_ib_hold=ctrl_rated, c2=C2, ctrl_race_abs_idle=ctrl_race_abs, gate=GATE,
           inputs=dict(MU_B=MU_B, MU_ROLL=MU_ROLL, ETA_M=ETA_M, W_RACE=W_RACE, m_pin=m_pin, m_stub=m_stub, m_cpl=m_cpl,
                       Vs=48.0, derate=DERATE, margin=MARGIN, R_FL=R_FL))
json.dump(OUT, open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "kinematics.json"), "w"), indent=1)
f = lambda d: {k: (round(v, 5) if isinstance(v, float) else v) for k, v in d.items()}
print("teeth_json_has", TEETH_JSON_HAS)
print("kin", f({k: v for k, v in K.items() if not isinstance(v, dict)})); print("per_ustep", f(K["per_ustep_offset"]))
for k, v in ACT.items(): print("act", k, f(v))
for k, v in IRIS.items(): print("iris", k, f(v))
for r_ in ACTU: print("actu", f(r_))
for k, v in C2.items(): print("c2", k, f(v))
for gg in GATE: print("gate", f(gg))
print("ref283", f(REF_283), "ctrl_rated", round(ctrl_rated, 3), "ctrl_race_abs", round(ctrl_race_abs, 5))
print("SENTINEL kinematics.py done")
