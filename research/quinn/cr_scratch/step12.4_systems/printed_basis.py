"""Step 12.4 sub-step 3b: printed-bracket stiffness basis (The Systems Engineer, 2026-12-06).
Materials, creep, joint rotational stiffness, sustained loads, ring-path requirement re-check.
Writes printed_keys.yaml and printed_basis.log next to this file. Last log line: SENTINEL printed_basis.py done.
Run: python research/quinn/cr_scratch/step12.4_systems/printed_basis.py
"""
import math, os, yaml

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LOG.append(s)


# ---------------------------------------------------------------- sources
SRC = {
    "PETG": "Prusament PETG TDS, Prusa Polymers, PDF '5_PETG_DataSheet' 2020-01-24 (https://cdn.shopify.com/s/files/1/1745/6181/files/PETG_TechSheet_ENG.pdf): "
            "printed specimens ISO 527-1, E horizontal 1.5 +- 0.1 GPa, vertical Z 1.4 +- 0.1 GPa; yield 47 +- 2 (horizontal), 30 +- 5 MPa (Z); HDT 68 C (ISO 75, 0.45 MPa). "
            "Moisture 0.07 % 24 h, 0.10 % 7 d: TDS v1.1 16-02-2022 (https://storage.googleapis.com/prusa3d-content-prod-14e8-wordpress-prusament-prod/2023/10/c34f5f47-tds_prusament-petg_n_de.pdf)",
    "ASA": "Prusament ASA TDS v1.1, 20-05-2024 (https://storage.googleapis.com/prusa3d-content-prod-14e8-wordpress-prusament-prod/2024/05/86987011-tds_prusament-asa_2024_de.pdf): "
           "E horizontal 1.6 +- 0.1 GPa, vertical xz 1.7 +- 0.1; tensile strength 42 / 45 MPa; interlayer adhesion 11 +- 1 MPa; HDT 93 C (0.45 MPa), 86 C (1.80 MPa); moisture 0.16 % 24 h, 0.17 % 7 d",
    "PLA": "Prusament PLA TDS v1.1, 2022-07 (MatterHackers copy, https://www.matterhackers.com/r/xFvGl8): E horizontal 2.3 +- 0.1 GPa, vertical xz 2.4 +- 0.1; yield 51 +- 3 / 59 +- 2 MPa; "
           "HDT not read (55 C ASSUMED, PLA class)",
    "PCCF": "Prusament PC Blend Carbon Fiber TDS v2.0, 19-04-2023 (Czech copy https://materialpro3d.cz/user/related_files/technicky-list-4.pdf; text is an image, values from the search index: "
            "E 2.6 +- 0.1 and 3.2 +- 0.1 GPa, column labels not read, lower taken); HDT 114 C as printed, 130 C annealed (Prusa blog, https://blog.prusa3d.com/pccf_51028)",
    "CFZ": "Z knock-down for short-fibre filaments: Bambu PAHT-CF TDS v2 E 3860 (XY) / 2180 MPa (Z), ratio 0.565 "
           "(https://uwaterloo.ca/rapid-prototyping-centre/sites/default/files/uploads/documents/bambu_paht-cf_technical_data_sheet_v2.pdf)",
}

# ---------------------------------------------------------------- materials (MPa); creep factor = E(1000 h)/E(1 min) at 30 C, sigma <= 0.1 yield (ASSUMED)
MAT = {
    "PETG": dict(name="Prusament PETG", E_xy=1500.0, E_z=1400.0, E_z_tag="TDS", Sy_xy=47.0, Sy_z=30.0, Sy_z_tag="TDS", HDT=68.0, HDT_tag="TDS 0.45 MPa",
                 f1000=0.65, moist="low: 0.07 % 24 h, 0.10 % 7 d (TDS)", effort="easy: textured or satin sheet, no enclosure, 0.4 brass nozzle"),
    "ASA": dict(name="Prusament ASA", E_xy=1600.0, E_z=1360.0, E_z_tag="ASSUMED 0.85 E_xy", Sy_xy=42.0, Sy_z=11.0, Sy_z_tag="TDS interlayer adhesion", HDT=93.0, HDT_tag="TDS 0.45 MPa",
                f1000=0.70, moist="low: 0.16 % 24 h (TDS)", effort="medium: bed 110 C, enclosure, warping on 300 parts, brim"),
    "PLA": dict(name="Prusament PLA", E_xy=2300.0, E_z=1955.0, E_z_tag="ASSUMED 0.85 E_xy", Sy_xy=51.0, Sy_z=26.0, Sy_z_tag="ASSUMED 0.5 Sy_xy", HDT=55.0, HDT_tag="ASSUMED class",
                f1000=0.50, moist="low", effort="easy; creep and HDT margin poor at 30 C"),
    "PCCF": dict(name="Prusament PC Blend Carbon Fiber", E_xy=2600.0, E_z=1470.0, E_z_tag="ASSUMED 0.565 E_xy (CFZ)", Sy_xy=45.0, Sy_z=20.0, Sy_z_tag="ASSUMED", HDT=114.0, HDT_tag="Prusa blog, as printed",
                 f1000=0.80, moist="medium: dry before print", effort="hard: hardened nozzle, enclosure, bed 110 C, brittle"),
}
CREEP_SRC = ("ASSUMED: E(1000 h)/E(short-term) at 30 C, stress <= 10 % of yield, power law E(t) = E0 (t / 1 min)^-n fitted to the 1000 h factor; "
             "class values from memory (amorphous PETG / ASA, PLA near its aging range, CF-filled PC stiffer in creep); no coupon test")
T_DESIGN = 30.0   # C, ASSUMED shop maximum
NU = 0.35


def n_exp(f1000):
    return -math.log(f1000) / math.log(1000 * 60.0)


def f_t(f1000, hours):
    return (hours * 60.0) ** (-n_exp(f1000))


# ---------------------------------------------------------------- requirement re-check (r1_budget.py results, MEASURED by run 2026-12-06)
K_S_REQ = 0.1434          # N/um, k_r = 0 bound (r1_budget.py)
H_MAX = 10.67             # N, mesh share at k_r infinite (r1_budget.py)
H_134 = 8.91
NUT_FLOAT, E_ALIGN = 0.5, 0.2          # ring.nut_float, guide.e_align (proposed_params, ASSUMED there)
T_CAP, T_RUN, T_IRIS = 10000.0, 3150.0, 10620.0   # N mm: R4 cap, running, R12 iris rod hold
R_N = 205.0                            # jackscrew.pitch_radius
RAIL_H = 15.0


def ring_req(R, T):
    r_b = R - 30.0 - RAIL_H / 2       # tangential constraint line at the rail mid-height, inboard face
    F_tw = T * R_N / (2 * r_b ** 2)    # equivalent lateral load: K_phi = 3 k_b r_b^2 = 2 k_lat r_b^2
    return (H_MAX + F_tw) / (NUT_FLOAT - E_ALIGN), r_b, F_tw   # N/mm


say("== ring-path requirement (nut float residual 0.3 mm)")
RING = {}
for R in (274.0, 285.0, 298.0):
    for lab, T in (("T cap", T_CAP), ("T run", T_RUN), ("T cap + iris", T_CAP + T_IRIS)):
        k, r_b, F = ring_req(R, T)
        RING[(R, lab)] = k
        say(f"R {R:.0f} {lab:13s} r_b {r_b:.1f} F_tw {F:6.2f} N  k_r >= {k / 1000:.4f} N/um")


def kb_need(k_path, k_frame):     # per bracket, N/mm; k_path N/mm
    return 1.0 / (1.5 * (1.0 / k_path - 1.0 / k_frame))


say("== per-bracket need (R1 frame terms, R 274, top_stop)")
NEED = {"stab 0.143 / frame 534.9": kb_need(143.0, 534.87), "ring 0.143 / frame 391.5": kb_need(143.0, 391.45),
        "ring 0.0967 / frame 391.5": kb_need(RING[(274.0, 'T cap')], 391.45), "ring 0.169 / frame 391.5": kb_need(RING[(274.0, 'T cap + iris')], 391.45)}
for k, v in NEED.items():
    say(f"  {k:28s} k_bracket >= {v:7.1f} N/mm")

# ---------------------------------------------------------------- joints
BLK_W, BLK_L = 34.0, 39.4     # HGH15CA top face contact (carriage_width; body length without seals, ASSUMED)
T_F = 10.0                    # printed flange thickness, ASSUMED reference
PITCH = 61.4                  # two blocks end to end
I_min = min(BLK_W * BLK_L ** 3, BLK_L * BLK_W ** 3) / 12
J_c = (BLK_W * BLK_L ** 3 + BLK_L * BLK_W ** 3) / 12
A_c = BLK_W * BLK_L
SIG_B = 10.0                  # MPa sustained bearing under the washer, ASSUMED
A_W = math.pi / 4 * (12.0 ** 2 - 4.3 ** 2)    # DIN 9021 M4 washer
F_P = SIG_B * A_W
MU = 0.3
R_BOLT = 13.0 * math.sqrt(2)
F_LAT = 100.0 / 1.5           # worst bracket share of 100 N
FOOT = 60.0                   # ring-side printed foot, square, ASSUMED reference
I_foot = FOOT ** 4 / 12
L_INS = 10.0                  # M5 insert engagement / clamp depth, ASSUMED
INS_PULL = 1500.0             # N, M5 heat-set insert in PETG-class part, ASSUMED (CNC Kitchen class tests, from memory)

say(f"== joints: block face I_min {I_min:.0f} J_c {J_c:.0f} A_c {A_c:.0f}; preload/bolt {F_P:.0f} N at {SIG_B} MPa on A_w {A_W:.1f}")
JOINT = {}
for m, d in MAT.items():
    f1h = f_t(d["f1000"], 1.0)
    Ez, Exy = d["E_z"] * f1h, d["E_xy"] * f1h
    G = Ez / (2 * (1 + NU))
    k_oop = Ez * I_min / T_F                               # J1 prying about an in-face axis, full contact under preload
    k_ip1 = G * J_c / T_F                                  # J1 in-plane twist, one block, stuck
    k_ip2 = 2 * k_ip1 + (G * A_c / T_F) * PITCH ** 2 / 2   # J1 twist, two blocks end to end (couple)
    k_ins = Ez * I_foot / L_INS                            # J3 heat-set inserts, ring side, 60 x 60 foot
    k_thr = Ez * I_foot / (T_F)                            # J4 through-bolts, foot thickness T_F under washer plates
    day, month = f_t(d["f1000"], 24.0), f_t(d["f1000"], 720.0)
    slip1 = MU * 4 * F_P * R_BOLT / 1000                   # N m, one block
    slip2_force = MU * 4 * F_P                             # N per block in shear, two-block couple
    JOINT[m] = dict(f1h=f1h, k_oop=k_oop, k_ip1=k_ip1, k_ip2=k_ip2, k_ins=k_ins, k_thr=k_thr, day=day, month=month, slip1=slip1, slip2=slip2_force)
    say(f"{m:5s} f1h {f1h:.3f} day {day:.3f} month {month:.3f} f1000 {d['f1000']:.2f} | J1 oop {k_oop:.3e} ip1 {k_ip1:.3e} ip2 {k_ip2:.3e} | J3 {k_ins:.3e} J4 {k_thr:.3e} N mm/rad")
    for b in (150.0, 300.0):
        say(f"      b {b:.0f}: J1 twist one block k/b^2 {k_ip1 / b ** 2:8.1f} N/mm, two blocks {k_ip2 / b ** 2:8.1f}; demand M {F_LAT * b / 1000:.1f} N m vs slip one block "
            f"{slip1:.1f} (month {slip1 * month:.1f}); two-block shear {F_LAT * b / PITCH:.0f} N vs slip {slip2_force:.0f} (month {slip2_force * month:.0f})")
    say(f"      body EI need for k_body 260 N/mm at b 300: I >= {260 * 300 ** 3 / 3 / Exy:.3e} mm4 (E_xy x f1h {Exy:.0f})")

# ---------------------------------------------------------------- sustained loads
M_STAB = 3.501               # stabilizer.mass (12.3 overlay)
M_BLK = 0.20                 # per HGH15CA block (R1 0.60 for three)
M_BRK = 0.40                 # per printed bracket, ASSUMED
W_dropped = (M_STAB + 6 * M_BLK + 3 * M_BRK) * 9.81
Wb = W_dropped / 3
DS = 60.0                    # radial lever ring attachment to block face, ASSUMED
K_V = 500.0                  # N/mm bracket vertical, ASSUMED band 250 to 1000
say(f"== sustained: link dropped W {W_dropped:.1f} N, per bracket {Wb:.1f} N, moment {Wb * DS / 1000:.2f} N m; sigma at Z 5000 mm3 {Wb * DS / 5000:.2f} MPa")
for m, d in MAT.items():
    j = JOINT[m]
    d0 = Wb / K_V
    say(f"  {m:5s} drift link dropped: initial {d0 * 1000:.0f} um, +day {d0 * (1 / j['day'] - 1) * 1000:.0f} um, +month {d0 * (1 / j['month'] - 1) * 1000:.0f} um; "
        f"preload loss day {(1 - j['day']) * 100:.0f} %, month {(1 - j['month']) * 100:.0f} %")
say(f"  link kept: sustained lateral 0; transient 100 N case per bracket {F_LAT:.1f} N, root moment at b 300 {F_LAT * 0.3:.1f} N m")


# ---------------------------------------------------------------- YAML
def leaf(v, u, s, st, expr=None):
    o = {"value": v, "unit": u, "source": s, "status": st}
    if expr:
        o["expr"] = expr
    return o


SE = "research/quinn/cr_scratch/step12.4_systems_engineer_brackets.md"


def block(m):
    d, j = MAT[m], JOINT[m]
    src = SRC[m] if m != "PCCF" else SRC[m] + "; " + SRC["CFZ"]
    stat = "ASSUMED" if m in ("PLA", "PCCF") else "DECLARED"
    return {
        "material": leaf(d["name"], "", f"{SE} section 1; human picks at the 3g gate", "DECLARED"),
        "orientation": leaf("load plane in XY: bracket printed lying on its side face so the tangential load and the b lever lie in the layer plane; "
                            "block flange and ring foot faces print parallel to the bed (clamp loads through Z in compression only); no tension across layers",
                            "", f"{SE} section 2", "DECLARED"),
        "E_xy": leaf(d["E_xy"], "MPa", src, stat),
        "E_z": leaf(d["E_z"], "MPa", src if d["E_z_tag"] == "TDS" else src + f"; E_z {d['E_z_tag']}", stat if d["E_z_tag"] == "TDS" else "ASSUMED"),
        "yield_xy": leaf(d["Sy_xy"], "MPa", src, stat),
        "yield_z": leaf(d["Sy_z"], "MPa", src + f"; {d['Sy_z_tag']}", stat if "TDS" in d["Sy_z_tag"] else "ASSUMED"),
        "hdt": leaf(d["HDT"], "C", src + f"; {d['HDT_tag']}", stat if "TDS" in d["HDT_tag"] or "blog" in d["HDT_tag"] else "ASSUMED"),
        "creep_factor": leaf(d["f1000"], "", CREEP_SRC + "; 1000 h", "ASSUMED"),
        "load_duration_factor": leaf(round(j["f1h"], 4), "", "E(1 h)/E(short-term) from the same power law; multiply E_xy and E_z by it for the cut-duration stiffness", "DERIVED"),
        "k_rot_flange_oop": leaf(round(j["k_oop"], -4), "N mm/rad", "J1 printed flange on one HGH15CA face, moment about an in-face axis: E_z f1h I_min / t_f, "
                                 f"contact {BLK_W} x {BLK_L}, t_f {T_F}; band x0.5 to x1.5", "ASSUMED"),
        "k_rot_flange_twist": leaf(round(j["k_ip1"], -4), "N mm/rad", "J1 in-plane twist (tangential load on the inboard-face rail): G_zx f1h J_c / t_f, one block, stuck; "
                                   f"slip at mu n F_p r = {j['slip1']:.1f} N m (mu 0.3, F_p {F_P:.0f} N at 10 MPa under a DIN 9021 washer); band x0.5 to x1.5", "ASSUMED"),
        "k_rot_flange_twist_2blk": leaf(round(j["k_ip2"], -4), "N mm/rad", f"J1 twist, two blocks end to end: 2 k_twist + (G A_c / t_f) p^2 / 2, p {PITCH}; band x0.5 to x1.5", "ASSUMED"),
        "k_rot_insert": leaf(round(j["k_ins"], -4), "N mm/rad", f"J3 ring side, M5 heat-set inserts in a {FOOT:.0f} x {FOOT:.0f} printed foot: E_z f1h I_foot / L_ins, L_ins {L_INS}; "
                             f"preload <= pull-out {INS_PULL:.0f} N / 3 (pull-out ASSUMED); band x0.5 to x1.5", "ASSUMED"),
        "k_rot_through": leaf(round(j["k_thr"], -4), "N mm/rad", f"J4 ring side, through-bolts with washer plates, same foot: E_z f1h I_foot / t_f; band x0.5 to x1.5", "ASSUMED"),
        "preload_loss_day": leaf(round(1 - j["day"], 3), "", "bolt preload relaxation in a printed clamp, 24 h, same power law", "ASSUMED"),
        "preload_loss_month": leaf(round(1 - j["month"], 3), "", "bolt preload relaxation in a printed clamp, 720 h, same power law", "ASSUMED"),
    }


rec = block("PETG")
for v in rec.values():
    if v.get("expr") is None:
        v.pop("expr", None)
out = {"printed": dict(rec)}
out["printed"]["design_temperature"] = leaf(T_DESIGN, "C", "shop maximum, unheated shop in summer; moduli and creep factors are taken at it", "ASSUMED")
out["printed"]["flange_thickness"] = leaf(T_F, "mm", "reference printed flange on the block face for the k_rot values; the Engineer's section replaces it", "ASSUMED")
out["printed"]["candidates"] = {m.lower(): {k: v for k, v in block(m).items()} for m in ("PCCF", "ASA", "PLA")}
out["stabilizer"] = {"stiffness_min": leaf(0.143, "N/um", "step12.3_systems_engineer.md R1 (k_r = 0 bound, 100 N on the rollers, e_b 1.290); r1_budget.py re-run 2026-12-06: 0.1434; "
                                            "stabilizer-to-frame path only under the split", "DERIVED")}
out["stabilizer"]["stiffness_min_ring"] = leaf(round(RING[(274.0, 'T cap')] / 1000, 4), "N/um",
                                     f"{SE} section 4: ring-to-frame path; nut float residual ring.nut_float - guide.e_align = 0.3 mm holds the mesh share H 10.67 N plus the R4 cap torque "
                                     "10 N m as an equivalent lateral T r_n / (2 r_b^2), r_b = frame_upper.radius - 30 - guide.rail_height / 2; tip-budget need 0 (k_r = 0 bound). "
                                     "PROPOSED split, human decides; named under stabilizer. so T12.4-6 (ring./guide. prefixes = Sean-owned) does not read it; iris hold torque reacting at the ring raises it to 0.1615 at R 274", "DERIVED",
                                     "(10.67 + 10000 * jackscrew.pitch_radius / (2 * (frame_upper.radius - 30 - guide.rail_height / 2) * (frame_upper.radius - 30 - guide.rail_height / 2))) / (ring.nut_float - guide.e_align) / 1000")
for v in out["printed"].values():
    if isinstance(v, dict):
        v.pop("expr", None) if v.get("expr") is None else None
for c in out["printed"]["candidates"].values():
    for v in c.values():
        if v.get("expr") is None:
            v.pop("expr", None)

hdr = ("# Step 12.4 sub-step 3b printed-bracket keys (The Systems Engineer, 2026-12-06). Overlay leaves {value, unit, source, status}.\n"
       "# Key prefix `printed.` (test plan interface table not yet written at authoring). Recommended material at printed.*; alternates under printed.candidates.\n"
       "# Generated by research/quinn/cr_scratch/step12.4_systems/printed_basis.py; detail in research/quinn/cr_scratch/step12.4_systems_engineer_brackets.md\n")
with open(os.path.join(HERE, "printed_keys.yaml"), "w", encoding="utf-8") as fh:
    fh.write(hdr)
    yaml.safe_dump(out, fh, sort_keys=False, width=200, allow_unicode=True)
say("SENTINEL printed_basis.py done")
with open(os.path.join(HERE, "printed_basis.log"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(LOG) + "\n")
