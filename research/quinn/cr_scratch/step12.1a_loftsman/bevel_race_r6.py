"""Step 12.1a Loftsman, R6/R7 re-size. Straight bevels (90 deg shaft, Gleason addenda), axial V/arc race,
senses, stack, rod. Frame: z_F = 0 at the back cap aft face, +Z aft (up), drill axis Z.
Back cap r <= 118, z_F -128..0 (DECLARED brief). Plain Python."""
import math, json
d2r = math.radians
CAP_R = 118.0
OD_MAX, G_MIN = 340.0, 10.0
N23 = dict(sq=57.2, L=76.0)      # 23HS30-3004S, DECLARED placeholder
N17 = dict(sq=42.3, L=48.0)      # 17HS19-2004S1, DECLARED placeholder
HUB_GAP = 12.0                   # pinion heel crown to motor front face, DECLARED (hub 10 + 2)
OUT = {}


def bevel(Zp, Zg, m, alpha=20.0, b=30.0):
    G = math.atan(Zg / Zp); g = math.pi / 2 - G; i = Zg / Zp
    dg, dp = m * Zg, m * Zp
    R = dg / (2 * math.sin(G)); bmax = min(R / 3, 10 * m)
    if b > bmax + 1e-9:
        raise ValueError("face")
    aG = m * (0.54 + 0.46 / i**2); aP = 2 * m - aG
    h = 2.188 * m + 0.05; bG, bP = h - aG, h - aP
    k = (R - b) / R
    zv_p = Zp / math.cos(g)
    r = dict(i=i, Zp=Zp, Zg=Zg, m=m, alpha=alpha, b=b, bmax=bmax,
             Gamma=math.degrees(G), gamma=math.degrees(g), dg=dg, dp=dp, R=R,
             aG=aG, aP=aP, h=h, bG=bG, bP=bP,
             od_t3=dg + 2 * m * math.cos(G),             # T12a-3 basis
             od_g=dg + 2 * aG * math.cos(G),              # Gleason
             od_p=dp + 2 * aP * math.cos(g),
             back_cone_g=dg / 2 / math.cos(G), back_cone_p=dp / 2 / math.cos(g),
             zv_p=zv_p, zv_g=Zg / math.cos(G),
             x_need=max(0, 1 - zv_p * math.sin(d2r(alpha))**2 / 2), x_have=aP / m - 1,
             r_toe_pitch=(R - b) * math.sin(G),
             pin_toe_x=(R - b) * math.cos(g) - k * aP * math.sin(g),       # least radial reach (toe tip)
             pin_heel_crown_x=R * math.cos(g) + aP * math.sin(g),
             pin_half_height=dp / 2 + aP * math.cos(g),                    # heel tip radius about own axis
             heel_tip_r=dg / 2 + aG * math.cos(G),
             tanG_err=abs(math.tan(G) - Zg / Zp) / (Zg / Zp))
    r["toe_clear_cap"] = r["pin_toe_x"] - CAP_R
    r["motor_face_x"] = r["pin_heel_crown_x"] + HUB_GAP
    r["motor_rim_gap"] = r["motor_face_x"] - r["heel_tip_r"]
    r["ok"] = (r["od_t3"] <= OD_MAX and r["toe_clear_cap"] >= G_MIN and r["motor_rim_gap"] >= G_MIN)
    return r


# Gleason straight-bevel minimum pinion teeth at 20 deg: 13 (mate >= 30), 14 (>= 20), 15 (>= 17), 16 (>= 16)
def gleason_ok(Zp, Zg):
    lim = {13: 30, 14: 20, 15: 17}.get(Zp, 16 if Zp >= 16 else 999)
    return lim <= Zg


sets = {"REC_i6": (16, 96, 3.5), "ALT_i3": (18, 54, 6.0), "ALT_i8": (14, 112, 3.0),
        "ctrl_i5_16_80_m35": (16, 80, 3.5), "ctrl_i6_15_90": (15, 90, 3.5)}
for kname, v in sets.items():
    OUT[kname] = bevel(*v); OUT[kname]["gleason_min_ok"] = gleason_ok(v[0], v[1])

# search: every set i 3..8 that passes, to show the span
cands = []
for m in (3.0, 3.25, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0):
    for Zp in range(13, 25):
        for Zg in range(3 * Zp, 8 * Zp + 1):
            if m * Zg > OD_MAX or not gleason_ok(Zp, Zg):
                continue
            try:
                Bc = bevel(Zp, Zg, m)
            except ValueError:
                continue
            if Bc["ok"]:
                cands.append((round(Bc["i"], 3), Zp, Zg, m))
OUT["n_passing_sets"] = len(cands)
OUT["passing_i_range"] = (min(c[0] for c in cands), max(c[0] for c in cands))
OUT["passing_integer_i"] = sorted({c[0] for c in cands if abs(c[0] - round(c[0])) < 1e-9})


def stack(B, zB=12.0, back=16.0, r_pc=151.0, n=74):
    G = d2r(B["Gamma"])
    S = {"flange_underside": 0.0, "drill_back_face": zB}
    zh = zB - back; za = zh - B["dp"] / 2
    S["drill_heel_pitch"] = (B["dg"] / 2, zh); S["drill_apex"] = za
    S["drill_heel_tip"] = (B["heel_tip_r"], zh - B["aG"] * math.sin(G))
    k = (B["R"] - B["b"]) / B["R"]
    S["drill_toe_tip"] = (B["r_toe_pitch"] + k * B["aG"] * math.cos(G),
                          zh - B["b"] * math.cos(G) - k * B["aG"] * math.sin(G))
    S["drill_heel_root_z"] = zh + B["bG"] * math.sin(G)
    S["drill_pinion_z"] = (za - B["pin_half_height"], za + B["pin_half_height"])
    S["n23_z"] = (za - N23["sq"] / 2, za + N23["sq"] / 2)
    S["n23_r"] = (B["motor_face_x"], B["motor_face_x"] + N23["L"])
    rb = 6.35; Rarc = 6.40; dV = 7.5; arc_d = 3.92
    s = r_pc / math.sin(G); zp_at = za + s * math.cos(G)
    root_at = zp_at + B["bG"] * (s / B["R"]) * math.sin(G)
    c = zB - dV + rb * math.sqrt(2)
    zI = c + rb - arc_d
    S["race"] = dict(r_pc=r_pc, d_pc=2 * r_pc, V_apex_z=zB - dV, web_V_to_root=(zB - dV) - root_at,
                     ball_centre_z=c,
                     V_contact=(r_pc - rb / math.sqrt(2), r_pc + rb / math.sqrt(2), c - rb / math.sqrt(2)),
                     arc_crown_z=c + rb, arc_centre_z=c + rb - Rarc, iris_underside=zI, face_gap=zI - zB,
                     arc_width=2 * math.sqrt(Rarc**2 - (zI - (c + rb - Rarc))**2), V_width=2 * dV,
                     n=n, gap_pitch=2 * r_pc * math.sin(math.pi / n) - 12.7,
                     gap_total=n * (2 * r_pc * math.sin(math.pi / n) - 12.7),
                     ctrl_n_plus_1=2 * r_pc * math.sin(math.pi / (n + 1)) - 12.7,
                     nmax=int(math.pi / math.asin(rb / r_pc)), conformity=Rarc / rb,
                     band=(B["r_toe_pitch"], B["dg"] / 2))
    zhi = zI + back; zai = zhi + B["dp"] / 2
    S["iris_heel_pitch"] = (B["dg"] / 2, zhi); S["iris_apex"] = zai
    S["iris_heel_tip_z"] = zhi + B["aG"] * math.sin(G)
    S["iris_toe_tip_z"] = zhi + B["b"] * math.cos(G) + k * B["aG"] * math.sin(G)
    S["iris_pinion_z"] = (zai - B["pin_half_height"], zai + B["pin_half_height"])
    S["n17_z"] = (zai - N17["sq"] / 2, zai + N17["sq"] / 2)
    S["n17_r"] = (B["motor_face_x"], B["motor_face_x"] + N17["L"])
    S["clear_drill_pinion_cap"] = B["pin_toe_x"] - CAP_R
    S["drill_pinion_in_cap_band"] = S["drill_pinion_z"][0] < 0
    S["clear_n23_cap"] = B["motor_face_x"] - CAP_R
    S["clear_n23_rim"] = max(B["motor_face_x"] - B["heel_tip_r"], S["drill_heel_tip"][1] - S["n23_z"][1])
    S["clear_n17_rim"] = max(B["motor_face_x"] - B["heel_tip_r"], S["n17_z"][0] - S["iris_heel_tip_z"])
    S["clear_iris_pinion_cap_z"] = S["iris_pinion_z"][0]
    S["z_gap_pinions"] = S["iris_pinion_z"][0] - S["drill_pinion_z"][1]
    S["z_gap_motors"] = S["n17_z"][0] - S["n23_z"][1]
    S["clear_pinion_skirt"] = B["pin_toe_x"] - 124.0          # pilot skirt r 118..124 to z -4 (DECLARED)
    S["iris_flange_z"] = (zI + 8, zI + 16)                     # ledge zI..zI+8 r 114..137; disc r 0..126
    S["clear_iris_flange_pinion"] = max(B["pin_toe_x"] - 126.0, S["iris_pinion_z"][0] - (zI + 16))
    return S


B = OUT["REC_i6"]; S = stack(B); OUT["stack_REC"] = S
OUT["stack_ALT_i3"] = {k: v for k, v in stack(OUT["ALT_i3"], back=20.0).items() if k != "race"}
OUT["stack_ALT_i8"] = {k: v for k, v in stack(OUT["ALT_i8"]).items() if k != "race"}

# back cap internal map: 128 = 12 + 2 + 99.7 + 2 + 12 (fit, walls DECLARED there); output stage low
off = (-128 + 14) - (-13.6)          # z_F = z_intake + off
OUT["cap_map_offset"] = off
OUT["cap_map"] = {k: (a + off, b + off) for k, (a, b) in dict(
    out_spider_plate=(-13.6, -1.77), out_gears=(-0.77, 28.24), in_sun_toothed=(44.34, 60.34),
    in_gears=(44.34, 73.34), in_spider_plate=(74.34, 86.1), sun_shaft=(-12.72, 81.34)).items()}
cm = OUT["cap_map"]

engage = 15.0                                    # into sun shaft, DECLARED
rod_top = S["iris_flange_z"][1]; rod_bot = cm["sun_shaft"][1] - engage
OUT["rod"] = dict(top=rod_top, bottom=rod_bot, length=rod_top - rod_bot,
                  free_span=S["iris_flange_z"][0] - cm["sun_shaft"][1])
T17, d = 0.59, 8.0
T = 3 * T17 * B["i"]; tau = 16 * T * 1e3 / (math.pi * d**3); tau_y = 0.577 * 655
OUT["rod"].update(T=T, tau=tau, SF=tau_y / tau, ctrl_d4_SF=tau_y / (16 * T * 1e3 / (math.pi * 4**3)))

kt = 0.448
OUT["motor"] = {kn: dict(i=OUT[kn]["i"], n23_rpm_at_30=30 * OUT[kn]["i"],
                         I_hold_cap=10 / (3 * OUT[kn]["i"] * kt),
                         I_dyn_cap=10 / (3 * OUT[kn]["i"] * 0.7 * kt),
                         rod_T=3 * T17 * OUT[kn]["i"])
                for kn in ("REC_i6", "ALT_i3", "ALT_i8")}


def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def dot(a, b): return sum(x*y for x, y in zip(a, b))


sense = {"drill": set(), "iris": set()}
for th in (0, 45, 90, 210, 330):
    t = d2r(th); er = (math.cos(t), math.sin(t), 0); et = (-math.sin(t), math.cos(t), 0)
    om = tuple(-x for x in er)
    for nm, side in (("drill", 1), ("iris", -1)):
        sense[nm].add(math.copysign(1, dot(cross(om, (0, 0, side * B["dp"] / 2)), et)))
OUT["sense"] = {k: sorted(v) for k, v in sense.items()}
OUT["ctrl_iris_below"] = math.copysign(1, dot(cross((-1, 0, 0), (0, 0, 1)), (0, 1, 0)))
G = d2r(B["Gamma"])
OUT["face_normal_z"] = dict(drill=-math.sin(G), iris=math.sin(G))
OUT["thrust_z"] = dict(drill=+1, iris=-1, product=-1)
OUT["halfspace"] = dict(drill=S["race"]["ball_centre_z"] - S["drill_back_face"],
                        iris=-(S["race"]["ball_centre_z"] - S["race"]["iris_underside"]))

# Output-sun helical thrust (cross-review item 3). Input carrier free: output sun carries all rod T.
# LH tooth line t = cos(b) Z - sin(b) e_theta; flank normal n = cos(b) e_theta + sin(b) Z;
# planet force on sun opposes driving +T: F = -(Ft/cos b) n -> axial -Ft tan(b) Z.
r_sun = 2.0 * 20 / 2  # m_t 2, Z 20
r_mean_g = (168.00 + 138.41) / 2
Fa_iris = T / (r_mean_g * 1e-3) * math.tan(d2r(20)) * math.sin(G)
sun = {}
for lab, b in (("meas_21.2", 21.2), ("decl_21.5", 21.5)):
    Ft = T / (r_sun * 1e-3); bb = d2r(b)
    n = (math.cos(bb), math.sin(bb))  # (e_theta, Z) components
    k = Ft / n[0]
    sun[lab] = dict(Ft=Ft, Fa=Ft * math.tan(bb), Fz_on_sun_Tpos=-k * n[1], Fz_on_sun_Tneg=+k * n[1],
                    per_Nm=math.tan(bb) / (r_sun * 1e-3),
                    net_lift_per_Nm=math.tan(bb) / (r_sun * 1e-3) - Fa_iris / T)
OUT["sun_thrust"] = dict(T=T, Fa_iris=Fa_iris, iris_per_Nm=Fa_iris / T, cases=sun,
                         planet_each=sun["meas_21.2"]["Fa"] / 3,
                         hex8_Zt_lower=math.pi * 8**3 / 16, hex8_tau=16 * T * 1e3 / (math.pi * 8**3),
                         hex8_corner=8 / math.cos(d2r(30)), hex8_socket_wall=(24.8 - 8 / math.cos(d2r(30))) / 2,
                         washer_up_float=(-12.00) - (-14.30) - 2.0,
                         washer_dn_gap=(-101.17) - (-102.17))


def fmt(o):
    if isinstance(o, bool): return o
    if isinstance(o, float): return round(o, 3)
    if isinstance(o, (list, tuple)): return [fmt(x) for x in o]
    if isinstance(o, dict): return {k: fmt(v) for k, v in o.items()}
    return o


json.dump(fmt(OUT), open(__file__.replace(".py", ".json"), "w"), indent=1)
print(json.dumps(fmt(OUT), indent=1))
print("SENTINEL bevel_race_r6 done")
