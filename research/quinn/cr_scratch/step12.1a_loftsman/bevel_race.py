"""Step 12.1a Loftsman: straight-bevel pairs (90 deg shaft), Gleason addenda, axial V/arc race, senses.
Frame: global Z = drill axis, +Z up; z_F = 0 at the N42 brim top face (N42 z 27.686). Plain Python."""
import math, json
d2r = math.radians
TIP_LIM = 144.0          # R1, screw z band
OUT = {}

def bevel(Zp, Zg, m, alpha=20.0, b=None, back=14.0):
    G = math.atan(Zg / Zp); g = math.pi / 2 - G
    dg, dp = m * Zg, m * Zp
    R = dg / (2 * math.sin(G))
    bmax = min(R / 3, 10 * m)
    b = b if b is not None else min(30.0, math.floor(bmax))
    i = Zg / Zp
    aG = m * (0.54 + 0.46 / i**2)          # Gleason straight bevel, 90 deg shaft
    aP = 2 * m - aG
    h = 2.188 * m + 0.05
    bG, bP = h - aG, h - aP
    od_eq = dg + 2 * m * math.cos(G)        # T12a-3 basis (equal addendum)
    od_g = dg + 2 * aG * math.cos(G)
    od_p = dp + 2 * aP * math.cos(g)
    zv_p = Zp / math.cos(g)
    zmin = 2 / math.sin(d2r(alpha))**2
    x_need = max(0.0, 1 - zv_p * math.sin(d2r(alpha))**2 / 2)
    x_have = aP / m - 1
    rp = dp / 2
    # heel pitch point relative to the apex (r, dz) along the gear axis toward the gear
    k = (R - b) / R
    r = dict(i=i, Zp=Zp, Zg=Zg, m=m, alpha=alpha, Gamma=math.degrees(G), gamma=math.degrees(g),
             dg=dg, dp=dp, R=R, b=b, bmax=bmax, aG=aG, aP=aP, h=h, bG=bG,
             od_eq=od_eq, tip_r_eq=od_eq / 2, od_g=od_g, tip_r=od_g / 2, od_p=od_p,
             margin_eq=TIP_LIM - od_eq / 2, zv_p=zv_p, zv_g=Zg / math.cos(G), zmin=zmin,
             x_need=x_need, x_have=x_have,
             back_cone_g=dg / 2 / math.cos(G), back_cone_p=rp / math.cos(g),
             r_toe_pitch=dg / 2 - b * math.sin(G), apex_to_heel_pitch_dz=rp,
             heel_tip=(dg / 2 + aG * math.cos(G), -aG * math.sin(G)),       # rel. heel pitch, + = away from apex axially
             toe_tip=(dg / 2 - b * math.sin(G) + k * aG * math.cos(G), -b * math.cos(G) - k * aG * math.sin(G)),
             heel_root=(dg / 2 - bG * math.cos(G), bG * math.sin(G)),
             toe_root=(dg / 2 - b * math.sin(G) - k * bG * math.cos(G), -b * math.cos(G) + k * bG * math.sin(G)),
             pinion_heel_crown_r=R * math.cos(g) + aP * math.sin(g),
             pinion_toe_r=(R - b) * math.cos(g),
             tanG_err=abs(math.tan(G) - Zg / Zp) / (Zg / Zp),
             back=back)
    # root under the race at r_race (mid face)
    return r

sets = {"rec_i5": (16, 80, 3.5), "alt_i3": (18, 54, 5.0), "alt_i8": (14, 112, 2.5, 25.0),
        "alt_i4": (20, 80, 3.5), "alt_i6": (15, 90, 3.0)}
for k, v in sets.items():
    OUT[k] = bevel(*v)

# ---- recommended stack, z_F frame ----
B = OUT["rec_i5"]
G = d2r(B["Gamma"])
zB = 0.0                       # drill bevel back face = N42 brim top plane (DECLARED datum)
zh_d = zB - B["back"]          # drill heel pitch z (teeth down, apex below)
zpd = zh_d - B["dp"] / 2       # drill pinion axis = drill apex z
# race
rb = 12.7 / 2; R_arc = 6.40; dV = 7.5; arc_depth = 3.92; r_pc = 125.0
c = zB - dV + rb * math.sqrt(2)                 # ball centre z
contV = (r_pc - rb / math.sqrt(2), r_pc + rb / math.sqrt(2), c - rb / math.sqrt(2))
z_arc_crown = c + rb
zI = z_arc_crown - arc_depth                   # iris bevel underside (race face)
z_arc_c = z_arc_crown - R_arc
arc_half_w = math.sqrt(R_arc**2 - (zI - z_arc_c)**2)
ball_half_at_zI = math.sqrt(rb**2 - (zI - c)**2)
ball_half_at_zB = math.sqrt(rb**2 - (c - zB)**2)
zh_i = zI + B["back"]; zpi = zh_i + B["dp"] / 2
n = 61
gap = 2 * r_pc * math.sin(math.pi / n) - 12.7
gap_n1 = 2 * r_pc * math.sin(math.pi / (n + 1)) - 12.7
nmax = int(math.pi / math.asin(rb / r_pc))
# root z under the V apex (drill bevel), at r_pc
s = (B["dg"] / 2 - r_pc) / math.sin(G)          # distance from heel along generator
zp_at = zh_d - s * math.cos(G)
ded = B["bG"] * (B["R"] - s) / B["R"]
root_z_at_pc = zp_at + ded * math.sin(G)
stack = dict(zB=zB, zh_drill=zh_d, z_apex_drill=zpd, ball_centre_z=c, V_apex_z=zB - dV, V_width=2 * dV,
             V_contacts=contV, arc_centre_z=z_arc_c, arc_crown_z=z_arc_crown, zI=zI, face_gap=zI - zB,
             arc_width=2 * arc_half_w, ball_half_at_zI=ball_half_at_zI, ball_half_at_zB=ball_half_at_zB,
             zh_iris=zh_i, z_apex_iris=zpi, r_pc=r_pc, n=n, gap_per_pitch=gap, gap_total=n * gap,
             gap_n_plus_1=gap_n1, nmax=nmax, conformity=R_arc / rb,
             root_z_at_pc=root_z_at_pc, web_V_to_root=(zB - dV) - root_z_at_pc,
             drill_heel_tip=(B["heel_tip"][0], zh_d + B["heel_tip"][1]),
             drill_toe_tip=(B["toe_tip"][0], zh_d + B["toe_tip"][1]),
             drill_heel_root=(B["heel_root"][0], zh_d + B["heel_root"][1]),
             drill_toe_root=(B["toe_root"][0], zh_d + B["toe_root"][1]),
             iris_heel_tip=(B["heel_tip"][0], zh_i - B["heel_tip"][1]),
             iris_toe_tip=(B["toe_tip"][0], zh_i - B["toe_tip"][1]),
             iris_toe_root=(B["toe_root"][0], zh_i - B["toe_root"][1]),
             drill_pinion_z=(zpd - B["od_p"] / 2, zpd + B["od_p"] / 2),
             iris_pinion_z=(zpi - B["od_p"] / 2, zpi + B["od_p"] / 2),
             heel_pitch_drill=(B["dg"] / 2, zh_d), pinion_heel_pitch_drill=(B["R"] * math.cos(d2r(B["gamma"])), zpd + B["dp"] / 2))
OUT["stack"] = stack

# ---- senses: pinion at theta, axis a = -e_r, omega_p = +w a ----
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def dot(a, b): return sum(x*y for x, y in zip(a, b))
sense = {}
for th in (90, 210, 330, 0, 45):
    t = d2r(th); er = (math.cos(t), math.sin(t), 0); et = (-math.sin(t), math.cos(t), 0)
    a = tuple(-x for x in er); w = 1.0
    om = tuple(w * x for x in a)
    for name, side in (("drill", +1), ("iris", -1)):   # contact on top (+Z) of drill pinion, bottom of iris pinion
        v = cross(om, (0, 0, side * B["dp"] / 2))
        sense.setdefault(name, []).append(math.copysign(1, dot(v, et)))
OUT["sense"] = {k: sorted(set(v)) for k, v in sense.items()}
# thrust: straight bevel, away from own apex; drill apex below -> +Z, iris apex above -> -Z
OUT["thrust"] = {"drill": +1, "iris": -1, "product": -1}
# half-space: ball centre vs faces (n_B = +Z at zB, n_I = -Z at zI)
OUT["halfspace"] = {"drill_face": (c - zB) * 1, "iris_face": (c - zI) * -1, "nB_dot_nI": -1}
# control: iris pinion below its bevel gives +1 (fails T12a-9 sign table)
OUT["control_iris_below"] = math.copysign(1, dot(cross((-1, 0, 0), (0, 0, +1)), (0, 1, 0)))

# ---- load note (R2a): drill weight through the drill mesh; lift stall through the iris mesh and race ----
alpha = d2r(20)
def mesh(W):
    per = W / 3
    return dict(W=W, per_pinion=per, flank_normal_wedge=per / (2 * math.sin(alpha) * math.sin(G)),
                single_flank_Ft=per / (math.tan(alpha) * math.sin(G)),
                pinion_torque_single_flank_Nm=per / (math.tan(alpha) * math.sin(G)) * B["dp"] / 2000)
W_drill = 8 * 9.81                      # drill.mass 8 kg (ASSUMED, overlay)
F_stall = 1029.54                       # S3 r9 f_stall total, mu 0.15 (DERIVED there)
OUT["load_weight"] = mesh(W_drill)
OUT["load_stall"] = mesh(F_stall)
OUT["race_stall"] = dict(per_ball_uniform=F_stall / n, V_flank_normal_uniform=F_stall / n / (2 * math.cos(d2r(45))),
                         per_ball_if_20_carry=F_stall / 20)

def fmt(o):
    if isinstance(o, float): return round(o, 4)
    if isinstance(o, (list, tuple)): return [fmt(x) for x in o]
    if isinstance(o, dict): return {k: fmt(v) for k, v in o.items()}
    return o
json.dump(fmt(OUT), open(__file__.replace("bevel_race.py", "bevel_race.json"), "w"), indent=1)
print(json.dumps(fmt(OUT), indent=1))
print("SENTINEL bevel_race done")
