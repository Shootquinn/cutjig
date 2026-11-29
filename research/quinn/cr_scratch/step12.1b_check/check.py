"""Step 12.1b sub-step 4: single check pass (The Software Engineer, 2026-11-29).
Plan: step12.1b_test_plan.md (T12b-1 to -17, 31 controls). Rulings R10 to R14.
Reads the Wave 1 JSONs and imports the Wave 1 modules for structures (loads.TERMS, loads.ST,
loads.TORQUE_LOOP, back_cap_section.build_figure / member_table / c1_retention).
Each check runs its controls in the same function with one input changed.
Writes check.json and check.log next to this file; last log line is the SENTINEL.
"""
import json, math, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CR = os.path.dirname(HERE)
LOG = []


def log(*a):
    s = " ".join(str(x) for x in a)
    LOG.append(s)
    print(s)


def J(p):
    return json.load(open(os.path.join(CR, p), encoding="utf-8"))


KIN = J("step12.1b_motor/kinematics.json")
LDS = J("step12.1b_loads/loads.json")
BC = J("step12.1b_back_cap/back_cap_section.json")
MAT = J("step12.1b_loftsman/materials.json")

sys.path.insert(0, os.path.join(CR, "step12.1b_loads"))
import loads as LM  # noqa: E402

R = {}   # results
C = {}   # controls: name -> fired (bool)


def ctrl(name, passes_when_bad):
    """A control fires when the check returns FAIL on the known-bad input."""
    C[name] = not passes_when_bad
    log(f"  control {name}: fired={C[name]}")


# ------------------------------------------------------------------ T12b-1
def t1(Zs1, Zr1, Zs2, Zr2, iris_sense=-1, rod_on_carrier=False):
    coef = 1 / (1 + Zr2 / Zs2)
    if rod_on_carrier:
        coef = (1 + Zr1 / Zs1) / (1 + Zr2 / Zs2)
    c1 = Zs1 / (Zs1 + Zr1)
    # equal motor speeds: drill +1, iris sense; NEMA 17 DIR inverted
    S = 1000                                   # equal 1/8-step counts on the common clock
    th_d = +0.225 * S / 6                      # drill sense +1
    th_m17 = -0.225 * S                        # NEMA 17 DIR inverted
    th_i = iris_sense * th_m17 / 6             # iris sense -1 (T12a-9)
    sp = (th_i - th_d) * coef
    ok = abs(coef - 1 / 6) < 1e-9 and abs(sp) < 1e-9 and abs(c1 - 0.375) < 1e-9 \
        and abs(0.300 * coef - 0.05) < 1e-9
    return ok, coef, c1, sp


T = KIN["teeth"]
ok, coef, c1, sp = t1(T["Zs1"], T["Zr1"], T["Zs2"], T["Zr2"])
ok &= abs(KIN["kin"]["coef_ib_per_rod"] - coef) < 1e-9 and KIN["kin"]["idle_one_min"]["ib_ob"] == 0.0
R["T12b-1"] = dict(ok=ok, coef=coef, c1=c1, idle_spider=sp, per_full_step=0.3 * coef)
log("T12b-1", R["T12b-1"])
ctrl("T12b-1 (a) rod on input carrier", t1(T["Zs1"], T["Zr1"], T["Zs2"], T["Zr2"], rod_on_carrier=True)[0])
ctrl("T12b-1 (b) iris sense +1", t1(T["Zs1"], T["Zr1"], T["Zs2"], T["Zr2"], iris_sense=+1)[0])


# ------------------------------------------------------------------ T12b-2 (INFO)
def t2(a, scale=1.0):
    eta = 0.9
    ib_hold = 3 * a["T_hold"] * 36 * eta
    ib_run = 3 * 0.5 * a["T_po_180_48V"] * 36 * eta
    ib_brake = 3 * a["T_hold"] * 36
    rep = [a["ib_hold"] * scale, a["ib_run"], a["ib_brake"]]
    return all(abs(x - y) / y <= 0.01 for x, y in zip(rep, (ib_hold, ib_run, ib_brake))), (ib_hold, ib_run, ib_brake)


A = KIN["actuator"][0]
ok, v = t2(A)
R["T12b-2"] = dict(ok=ok, ib_hold=v[0], ib_run=v[1], ib_brake=v[2])
log("T12b-2", R["T12b-2"])
ctrl("T12b-2 (a) one value x 1.01", t2(A, 1.0101)[0])


# ------------------------------------------------------------------ T12b-3 (INFO)
def t3(c2, race_abs=False):
    idle = dict(c2["idle"])
    if race_abs:   # race drag at absolute 30 rpm at idle
        idle["T_race_motor"] = c2["half"]["T_race_motor"] * 30 / 15
    zero = all(idle[k] == 0.0 for k in ("T_race_motor", "T_slip", "T_psru", "T_mesh_motor"))
    return zero, idle["T_run_motor"], c2["half"]["T_run_motor"]


ok, ti, th = t3(KIN["c2"])
R["T12b-3"] = dict(ok=ok, T_run_idle=ti, T_run_act=th, ratio_idle=ti / A["T_po_180_48V"], ratio_act=th / A["T_po_180_48V"])
log("T12b-3", R["T12b-3"])
ctrl("T12b-3 (a) race at absolute 30 rpm at idle", t3(KIN["c2"], race_abs=True)[0])

# ------------------------------------------------------------------ T12b-4
PLAN_RING = {"drill_pinion", "iris_pinion", "drill_hub", "iris_hub", "column", "bplate_out", "mplate",
             "coupling_d", "coupling_i", "nema23", "nema17", "ring"}
PLAN_SUP = {"stub_d", "stub_i", "bush_d_in", "bush_d_out", "bush_i_in", "bush_i_out",
            "side_plate_a", "side_plate_b", "box_bolts", "lobe"}
stems = {LM.F.stem(k) for k in LM.F.ring_bodies(LM.F.configs()["A"])}
NORMAL = ("W", "W_cf", "WT", "WTI")


def t4(ids, cases, scale_member=None):
    ok_set = PLAN_RING <= stems and (PLAN_RING | PLAN_SUP) <= set(ids)
    worst = (0, None)
    ok = ok_set
    for cn in NORMAL:
        for mid, rows in cases[cn]["members"].items():
            for r in rows:
                if r["ratio"] is None:
                    continue
                rat = r["ratio"] * (1.01 / r["ratio"] if mid == scale_member and r["ratio"] > 0 else 1)
                ok &= rat <= 1.0 + 1e-9 and r.get("allow_tag") in ("ASSUMED", "DERIVED", "DECLARED", "MEASURED")
                if r.get("PV_gated"):
                    ok &= r["PV"] <= r["PV_allow"]
                if rat > worst[0] and mid not in ("nema23", "nema17"):
                    worst = (rat, mid)
    ok &= abs(LDS["fit_check_WT_bush_d_in_N"] - 227.0) / 227.0 <= 0.01
    return ok, ok_set, worst


ok, ok_set, worst = t4(LDS["member_ids"], LDS["cases"])
# drill mass update (Loftsman correction 4): W x 35.16/33.69 bounds every normal row
kW = MAT["mass"]["AL6061_bevels_steel_inserts"][0] / MAT["mass"]["fit_r6"][0]
R["T12b-4"] = dict(ok=ok, set_ok=ok_set, worst_nonmotor=worst, W_bush_d_in=LDS["fit_check_W_bush_d_in_N"],
                   WT_bush_d_in=LDS["fit_check_WT_bush_d_in_N"], mass_scale=kW, worst_scaled=worst[0] * kW)
log("T12b-4", R["T12b-4"])
ctrl("T12b-4 (a) side plate removed", t4([m for m in LDS["member_ids"] if m != "side_plate_a"], LDS["cases"])[0])
fired = [not t4(LDS["member_ids"], LDS["cases"], scale_member=m)[0] for m in LDS["member_ids"]
         if any(r["ratio"] for cn in NORMAL for r in LDS["cases"][cn]["members"][m])]
C["T12b-4 (b) each member load x 1.01/ratio"] = all(fired)
log(f"  control T12b-4 (b): {sum(fired)} of {len(fired)} members fired")

# lateral 100 N (Detail 2 item 3(a)), top end as drawn and with the stabilizer: reported in T12b-7 row
WTIL = LDS["cases"]["WTIL"]["members"]
R["L100_asdrawn"] = dict(n23_ratio=WTIL["nema23"][0]["ratio"],
                         n23_fix=LDS["coax"]["stabilizer"]["z-840_k50"]["n23_demand_Nm"],
                         n23_cap=LM.T_CAP)
log("L100", R["L100_asdrawn"])


# ------------------------------------------------------------------ T12b-5
CHAIN_F = ["iris_pinion", "stub_i", "bush_i_in", "bush_i_out", "bplate_out", "column", "box_bolts", "lobe", "ring"]


def t5(cases, scale_worst=False, drop=None):
    F = cases["F"]["members"]
    chain = [m for m in CHAIN_F if m != drop]
    ok = all(m in F for m in CHAIN_F) and chain == CHAIN_F
    rows = [(r["ratio"], m) for m in chain for r in F[m] if r["ratio"] is not None and m not in ("nema17",)]
    w = max(rows)
    for rat, m in rows:
        rr = rat * (1.01 / w[0] if (scale_worst and m == w[1] and rat == w[0]) else 1)
        ok &= rr <= 1.0
    return ok, w


ok, w = t5(LDS["cases"])
R["T12b-5"] = dict(ok=ok, worst=w, F=LDS["inputs"]["F_stall"])
log("T12b-5", R["T12b-5"])
ctrl("T12b-5 (a) worst load x 1.01/ratio", t5(LDS["cases"], scale_worst=True)[0])
ctrl("T12b-5 (b) iris pinion removed", t5(LDS["cases"], drop="iris_pinion")[0])


# ------------------------------------------------------------------ T12b-6
def t6(loop):
    def chain_ok(br):
        return all(br[i][1] == br[i + 1][0] for i in range(len(br) - 1)) and \
            all(p[2] == "C" and p[3].strip() for p in br)
    d, i, r = loop["drive"], loop["iris_to_spider"], loop["reaction_to_cap"]
    ok = chain_ok(d) and d[0][0] == "nema23_rotor" and d[-1][1] == "nema23_stator"
    ok &= any("bond" in p[3] and "dowel" in p[3] for p in d)
    ok &= chain_ok(i) and i[0][0] == "nema17_rotor" and i[-1][1] == "INTERFACE_other_developer"
    ok &= chain_ok(r) and r[-1][1] == "nema17_stator"
    return ok


TL = {k: [list(p) for p in v] for k, v in LM.TORQUE_LOOP.items()}
R["T12b-6"] = dict(ok=t6(TL))
log("T12b-6", R["T12b-6"])
bad = {k: [list(p) for p in v] for k, v in TL.items()}
bad["drive"] = [p for p in bad["drive"] if not (p[0] == "back_cap" and p[1] == "outer_barrel")]
ctrl("T12b-6 (a) socket bond and dowels removed", t6(bad))
bad = {k: [list(p) for p in v] for k, v in TL.items()}
bad["drive"][4][2] = "G"
ctrl("T12b-6 (b) one pair class G", t6(bad))

# ------------------------------------------------------------------ T12b-7 / T12b-8
CO = LDS["coax"]
CATS = {"meshes": {"bevel_axial_runout", "bevel_radial_ecc", "pinion_angle_error"},
        "pinion supports": {"bushing_clearance_diff", "pinion_axis_height", "pinion_axial_position"},
        "wear and tolerance differences": {"wear_diff", "tooth_thickness_diff"}}


def termset(term_ids, stiff_keys, has_bend):
    ok = all(s & set(term_ids) for s in CATS.values())
    ok &= "c_lobe" in stiff_keys          # lobe deflection enters through k_theta (loads.stiff)
    ok &= has_bend                         # barrel bending under L (loads.lateral_solve)
    return ok


TERM_IDS = [t["id"] for t in LM.TERMS]
ts_ok = termset(TERM_IDS, LM.ST.keys(), "bend" in LM.lateral_solve(100.0))
tv = CO["terms"]
e_rot = sum(v["tip"] for v in tv.values() if v["frame"] == "drill")
e_cyc = sum(v["tip"] for v in tv.values() if v["frame"] == "ring_cyc")
e_st = sum(v["tip"] for v in tv.values() if v["frame"] == "ring")
arith = abs(e_rot - CO["e_rot"]) < 1e-3 and abs(e_cyc - CO["e_cyc"]) < 1e-3 and abs(e_st - CO["e_static"]) < 1e-3
eb_WT = 0.50 + 2 * (e_rot + e_cyc)
eb_WTIL = eb_WT + CO["asis"]["de_L"]
S = CO["stabilizer"]["z-840_k50"]
z_s, z_tip, z_m = -840.0, LM.Z_TIP, LM.Z_MESH
red_t = (z_s - z_tip) / LM.LEVER                    # tilt terms
red_u = (z_s - z_tip) / (z_m - z_s)                 # translation at the mesh plane, pivot at the rollers
extra_rot = tv["bevel_radial_ecc"]["tip"] * red_u   # drill-fixed, orbits
extra_cyc = tv["pinion_angle_error"]["tip"] * red_u
eb_fix_eng = 0.50 + 2 * S["e_rot"] + S["de_L"]
eb_fix = 0.50 + 2 * (S["e_rot"] + extra_rot + extra_cyc) + S["de_L"]
eb_fix_chain = 0.953 + 2 * (S["e_rot"] + extra_rot + extra_cyc) + S["de_L"]
ea_fix_eng = S["e_a_tipset_WTIL"]
ea_fix = ea_fix_eng + extra_rot + extra_cyc
s_rigid = LM.lateral_solve(100.0, z_s=-840.0, k_s=1e7, T_drive=3.15 / 18)
ea_rigid = 0.020 + tv["bevel_axial_runout"]["tip"] * red_t + s_rigid["tip"] + extra_rot + extra_cyc
resid_budget = 0.047 - (ea_fix - 0.020)


def t7(r_lead, term_ok, dyn):
    return term_ok and (r_lead + 2 * (e_rot + e_cyc) + dyn) <= 1.29


R["T12b-7"] = dict(termset=ts_ok, arith=arith, e_rot=e_rot, e_cyc=e_cyc, e_static=e_st, eb_WT=eb_WT,
                   eb_WTIL_asdrawn=eb_WTIL, eb_fix_engineer=eb_fix_eng, eb_fix=eb_fix, eb_fix_chain=eb_fix_chain,
                   ok_asdrawn=t7(0.50, ts_ok, CO["asis"]["de_L"]), ok_fix=ts_ok and eb_fix <= 1.29,
                   extra_rot=extra_rot, extra_cyc=extra_cyc, k_req_engineer=CO["k_s_req_840_N_per_um"])
log("T12b-7", R["T12b-7"])
ctrl("T12b-7 (a) lobe deflection deleted", termset(TERM_IDS, [k for k in LM.ST if k != "c_lobe"], True)
     and eb_WT <= 1.29)
ctrl("T12b-7 (b) r_lead -> 0.953 + 0.805", t7(0.953 + 0.805, ts_ok, 0.0))


def t8(e_a, fix_kind=None, fix_e=None):
    if e_a <= 0.047:
        return True
    return fix_kind == "stabilizer ring, adjustable rollers" and fix_e is not None and fix_e <= 0.047


R["T12b-8"] = dict(ea_WT_asdrawn=CO["asis"]["e_a_WT"], ea_WTIL_asdrawn=CO["asis"]["e_a_WTIL"],
                   ea_fix_engineer=ea_fix_eng, ea_fix=ea_fix, ea_rigid=ea_rigid, resid_budget=resid_budget,
                   ok=t8(CO["asis"]["e_a_WT"], "stabilizer ring, adjustable rollers", ea_fix))
log("T12b-8", R["T12b-8"])
ctrl("T12b-8 (a) wear 0.01 alone, no fix row", t8(tv["wear_diff"]["tip"]))
ctrl("T12b-8 (b) fix of another kind", t8(CO["asis"]["e_a_WT"], "lower radial guide", 0.03))

# ------------------------------------------------------------------ T12b-9, -10, -11 (back cap module)
import matplotlib  # noqa: E402
matplotlib.use("Agg")
sys.path.insert(0, os.path.join(CR, "step12.1b_back_cap"))
import back_cap_section as BS  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

bc = BS.run_checks()
t9 = bc["T12b-9"]
R["T12b-9"] = dict(ok=bool(t9["passed"]), missing=t9["missing"], overlaps=t9["overlaps_unnamed"])
C["T12b-9 (a) planet retention deleted"] = not bc["T12b-9 ctrl (a) planet retention deleted"]
C["T12b-9 (b) one empty face"] = not bc["T12b-9 ctrl (b) empty face"]
t10 = bc["T12b-10"]
R["T12b-10"] = dict(ok=all(bool(v) for v in t10.values()), parts={k: bool(v) for k, v in t10.items()})
C["T12b-10 (a) cylinder as Circle"] = not bc["T12b-10 ctrl (a) cylinder as Circle, (i)"]
C["T12b-10 (b) z negated"] = not any(bc["T12b-10 ctrl (b) z negated, (iii), (iv)"])
C["T12b-10 (c) label removed"] = not bc["T12b-10 ctrl (c) one label removed, (v)"]
plt.close("all")
log("T12b-9", R["T12b-9"]); log("T12b-10", R["T12b-10"])

# T12b-11 at the Loftsman's 10 MPa (C1 allowable conflict: Engineer used 30)
P_ALLOW = MAT["c1"]["p_allow"]
rows10, _ = BS.c1_retention(allow=P_ALLOW)
ok11 = BS.check_T12b_11(rows=rows10)
Fa = MAT["psru"]["a_rod_hold_10.62"]
Fa10, Fa15 = Fa["Kg1.0"]["Fa_per_mesh"], Fa["Kg1.5"]["Fa_per_mesh"]
pmax_axial = max(r["p"] for r in rows10)
p_axial_15 = Fa15 / rows10[0]["A"]
# couple on the output planet: Engineer 68.7 (beta 21.2) vs Loftsman 69.72 (beta 21.5)
couple_eng = 68.7 * 0.080
couple_loft = Fa10 * 0.080
fa_212 = Fa["Kg1.0"]["Ft_per_planet"] * math.tan(math.radians(21.2))
M15 = Fa["Kg1.5"]["planet_tilt_couple_Nm"] * 1000
ro, ri = (28.0 - 0.13) / 2, (19.8 + 0.13) / 2      # Engineer's +Z washer, minimum material
p_tilt = M15 * ro / (math.pi / 4 * (ro ** 4 - ri ** 4))
p_pin = Fa["Kg1.5"]["pin_force"] / (19.6 * 29.0) + 6 * M15 / (19.6 * 29.0 ** 2)   # pin reacts the couple
ok11 &= p_tilt <= P_ALLOW and p_pin <= P_ALLOW and p_axial_15 <= P_ALLOW
R["T12b-11"] = dict(ok=ok11, allow=P_ALLOW, p_eng=0.2305, p_axial_K15=p_axial_15, couple_eng=couple_eng,
                    couple_loft=couple_loft, fa_212=fa_212, M_K15=M15 / 1000, p_tilt_face=p_tilt, p_pin=p_pin)
log("T12b-11", R["T12b-11"])
C["T12b-11 (a) +Z face removed"] = not BS.check_T12b_11(rows=rows10, drop=("output", "+Z"))
C["T12b-11 (b) A = 0.99 F/p_allow"] = not BS.check_T12b_11(rows=rows10, area_scale=0.99)


# ------------------------------------------------------------------ T12b-12
def t12(Ft, Y, b=16.0, beta=21.2, allow=27.5, sig_ref=None):
    sig = Ft / (b * 2 * math.cos(math.radians(beta)) * Y)
    ok = sig <= allow
    if sig_ref is not None:
        ok &= abs(sig - sig_ref) / sig_ref < 1e-3
    return ok, sig


sun = Fa["Kg1.5"]["sun"]
ok, sig = t12(Fa["Kg1.5"]["Ft_per_planet"], sun["Y"], sig_ref=sun["sigma"])
okb, sigb = t12(MAT["psru"]["b_spider_brake_63.7"]["Kg1.5"]["Ft_per_planet"], sun["Y"])
R["T12b-12"] = dict(ok=ok and okb, sigma=sig, ratio=sig / 27.5, sigma_b=sigb)
log("T12b-12", R["T12b-12"])
ctrl("T12b-12 (a) allow 0.9 sigma", t12(Fa["Kg1.5"]["Ft_per_planet"], sun["Y"], allow=0.9 * sig)[0])
ctrl("T12b-12 (b) face 29", t12(Fa["Kg1.5"]["Ft_per_planet"], sun["Y"], b=29.0, sig_ref=sun["sigma"])[0])


# ------------------------------------------------------------------ T12b-13
def t13(br, scale=1.0):
    return all(v * scale <= 1.0 for mat in br.values() for v in mat.values())


R["T12b-13"] = dict(ok=t13(MAT["bevel_ratio"]), worst=max(v for m in MAT["bevel_ratio"].values() for v in m.values()),
                    mass=MAT["mass"])
log("T12b-13", R["T12b-13"])
ctrl("T12b-13 allow 0.9 sigma", t13({m: {k: 1 / 0.9 for k in v} for m, v in MAT["bevel_ratio"].items()}))

# ------------------------------------------------------------------ T12b-14
RC = MAT["race"]["cases"]


def t14(sides=("arc", "V_inner", "V_outer"), allow_scale=None):
    ok = {"arc", "V_inner"} <= set(sides)
    worst = 0
    for case in ("n74_fault_ST52100", "n3_fault_ST52100", "n74_weight_ST52100", "n3_weight_ST52100"):
        for s in sides:
            d = RC[case][s]
            lim = RC[case]["limit"] if allow_scale is None else allow_scale * d["p0"]
            ok &= d["p0"] <= lim
            worst = max(worst, d["p0"] / RC[case]["limit"])
    fa = MAT["race"]["W_iris"] + MAT["race"]["Fa_mesh_hold"] + 933.0
    ok &= abs(fa - MAT["race"]["F_fault"]) < 0.01
    return ok, worst


ok, w = t14()
R["T12b-14"] = dict(ok=ok, worst_steel=w, al6061_n74_fault=RC["n74_fault_AL6061"]["V_inner"]["ratio"],
                    F_fault=MAT["race"]["F_fault"])
log("T12b-14", R["T12b-14"])
ctrl("T12b-14 (a) V side omitted", t14(sides=("arc",))[0])
ctrl("T12b-14 (b) allow 0.9 p_max", t14(allow_scale=0.9)[0])


# ------------------------------------------------------------------ added: hex socket in the sun shaft
def hex_socket(T=10.62, s=8.0, r_out=7.40, L_e=15.0, L_t=8.0, share="uniform", allow=27.5, p_allow=10.0):
    """Hex-in-socket wedging. Contact resultant at 0.75 of the half-flat from the flat midpoint
    (ASSUMED, slip-fit clearance +0.05/+0.10). Per-flat force F = T / (6 x). The socket wall over
    L_t is a ring under 6 equal radial loads P (Roark, thin ring, n loads): N = P / (2 tan a) at a load,
    P / (2 sin a) midway; M = P R (1/a - cot a) / 2 at a load, P R (1/sin a - 1/a) / 2 midway, a = pi/6.
    Wall t = r_out - corner radius (minimum, at the corners), R = mean radius."""
    rc = s / math.sqrt(3)
    h = s / (2 * math.sqrt(3))
    x = 0.75 * h
    F = T * 1000 / (6 * x)
    P = F * (L_t / L_e if share == "uniform" else 1.0)
    t = r_out - rc
    Rm = (r_out + rc) / 2
    a = math.pi / 6
    s_load = P / (2 * math.tan(a)) / (t * L_t) + 6 * (P * Rm * (1 / a - 1 / math.tan(a)) / 2) / (L_t * t ** 2)
    s_mid = P / (2 * math.sin(a)) / (t * L_t) + 6 * (P * Rm * (1 / math.sin(a) - 1 / a) / 2) / (L_t * t ** 2)
    sig = max(s_load, s_mid)
    p_flat = F / (2 * h * L_e)
    return dict(F_flat=F, t=t, sigma=sig, ratio=sig / allow, p_flat=p_flat, p_ratio=p_flat / p_allow,
                ok=sig <= allow)


HX = hex_socket()
HX_all = hex_socket(share="all")
HX_fix = hex_socket(r_out=12.4, L_t=15.0)                 # whole 15 engagement in the Ø24.8 section
Lb = HX["F_flat"] / (2 * (8.0 / (2 * math.sqrt(3))) * 10.0)   # engagement for flat bearing <= 10 MPa
HX_fix2 = hex_socket(r_out=12.4, L_e=Lb, L_t=Lb)
HX_st = hex_socket(allow=655.0 / 2)                       # member-table material, 4140 (ASSUMED)
R["hex"] = dict(cfpc=HX, cfpc_all_in_thin=HX_all, fix_shift8=HX_fix, L_bearing=Lb, fix_bearing=HX_fix2,
                steel=HX_st, rod_fix_shift8=66.11 + 8.0, rod_fix_bearing=66.11 + 8.0 + (Lb - 15.0))
log("hex", R["hex"])
C["hex (added) fix case, allow 0.9 sigma"] = not hex_socket(r_out=12.4, L_t=15.0, allow=0.9 * HX_fix["sigma"])["ok"]


# ------------------------------------------------------------------ T12a rows re-run
def t12a13(core=100.10):
    return BS.check_T12a_13(core=core)


r13 = t12a13()
R["T12a-13"] = dict(ok=r13["dia_pass"] and r13["len_pass"], **r13)
C["T12a-13 core 100.60"] = not t12a13(100.60)["len_pass"]


def t12a22(rod_top=31.91, hex_bot=-34.20, model=66.11, eng=15.0, sock=17.0, bore=12.0, rod_d=8.0):
    L = rod_top - hex_bot
    wall = (bore - rod_d) / 2
    return abs(L - model) <= 0.5 and eng >= 15.0 and sock >= eng and wall >= 2.0, L, wall


ok22, L22, w22 = t12a22()
R["T12a-22"] = dict(ok=ok22, L=L22, wall=w22)
C["T12a-22 rod OD = bore - 2"] = not t12a22(rod_d=10.0)[0]

# T12a-3 to -11: bevel body sections with the Loftsman's insert recesses
ins = MAT["race"]["inserts"]
tab = {r["member"]: r for r in BC["table"]}
fl, ib, balls = tab["Drill flange + drill bevel 96T (teeth down)"], tab["Iris bevel 96T (teeth up)"], tab["Race balls 74 x 12.7"]


def inside(a, b):
    return b[0] - 1e-9 <= a[0] and a[1] <= b[1] + 1e-9


def t12a_bev(web_V=MAT["race"]["web_V"], web_arc=MAT["race"]["web_arc"]):
    ok = inside(ins["V_insert"]["z"], fl["z_band"]) and inside(ins["V_insert"]["r"], fl["r_band"])
    ok &= inside(ins["arc_insert"]["z"], ib["z_band"]) and inside(ins["arc_insert"]["r"], ib["r_band"])
    ok &= inside(balls["r_band"], ins["V_insert"]["r"]) and inside(balls["r_band"], ins["arc_insert"]["r"])
    ok &= web_V > 0 and web_arc > 0
    return ok


git = subprocess.run(["git", "status", "--porcelain", "--", "step12.1a_loftsman", "step12.1a_fit_r6",
                      "step12.1a_intake", "step12.1a_values.yaml"], cwd=CR, capture_output=True, text=True)
unchanged = git.returncode == 0 and git.stdout.strip() == ""
R["T12a-3..11"] = dict(ok=t12a_bev() and unchanged, inputs_unchanged=unchanged, web_V=MAT["race"]["web_V"],
                       web_arc=MAT["race"]["web_arc"])
C["T12a-3..11 web 0"] = not t12a_bev(web_V=0.0)
# T12a-18 chain (ii) faces moved in 3c: spider -> shim -> PTFE -> bottom plate -> dowels -> cup; z contact match
CH2 = ["Output spider", "Bottom shim", "Bottom PTFE thrust washer", "Bottom plate (socket plate)"]


def t12a18(chain=CH2):
    ok = all(m in tab for m in chain)
    for a, b in zip(chain, chain[1:]):
        ok &= abs(tab[a]["z_band"][0] - tab[b]["z_band"][1]) <= 0.01      # lower face of a on upper face of b
    d = tab["Socket dowels 6 x Ø4"]["face"]
    ok &= "bottom plate" in d and "cup wall" in d
    return ok


R["T12a-18 (ii)"] = dict(ok=t12a18())
C["T12a-18 shim removed"] = not t12a18([m for m in CH2 if m != "Bottom shim"])
R["T12a-16"] = dict(info=True, ratio_idle=R["T12b-3"]["ratio_idle"], ratio_act=R["T12b-3"]["ratio_act"])
log("T12a", {k: R[k] for k in ("T12a-13", "T12a-22", "T12a-3..11", "T12a-18 (ii)", "T12a-16")})

# ------------------------------------------------------------------ summary
plan_controls = [k for k in C if k.startswith("T12b")]
R["controls_plan_run"] = len(plan_controls)
R["controls_plan_fired"] = sum(C[k] for k in plan_controls)
R["controls_all_fired"] = sum(C.values())
R["controls_all"] = len(C)
json.dump(dict(run="2026-11-29", results=R, controls=C), open(os.path.join(HERE, "check.json"), "w"),
          indent=1, default=str)
log(f"controls (plan) fired {R['controls_plan_fired']} of {R['controls_plan_run']}; "
    f"all {R['controls_all_fired']} of {R['controls_all']}")
log("SENTINEL check.py done")
open(os.path.join(HERE, "check.log"), "w", encoding="utf-8").write("\n".join(LOG) + "\n")
