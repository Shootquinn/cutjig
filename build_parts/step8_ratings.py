"""Step 8.5 strength ratings (W9 stand_path_n5, node_wedge_n5, core_axial_n5) and the collet length load cases, written to
results/step8_ratings.json. Pure python (venv):  python build_parts/step8_ratings.py
Load N5 = stop.rated_load 1852.90 N (one-pad bound, W 63.67 kg). Capacity = the load at which the governing element reaches its allowable;
W9 needs capacity >= rating.sf_min x load. Material allowables are params values (printed.yield_xy, printed.yield_z) or ASSUMED values named in
each basis. Geometry is the 8.5 build (step8lib.derived; output/step8)."""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step8lib as L  # noqa: E402

CORE_SIGMA_C = 10.0          # MPa, ASSUMED placeholder for the core's prescribed compressive strength (Quinn receiver note item 5); no value on file
TNUT_PULL = None             # N: pull-out of the PZRT 3030 roll-in spring M6 T-nut (hardware.tnut_sku); no vendor figure found (listing and web search
                             # 2026-12-07); OPEN: pull test or vendor figure, needs >= sf_min x worst bolt tension
AL_YIELD = 110.0             # MPa, ASSUMED 6063-T5 class for the 30-6060 top wall under the pad
MU_GRIP = 0.25               # mu_k,min (cone.alpha source)


# ------------------------------------------------------------------ Step 8.6 (rings, columns, rail hardware)
STEEL_YIELD = 235.0          # MPa, ASSUMED S235 for the column tube, flats, plates and pads
WELD_TAU = 94.0              # MPa, ASSUMED fillet-weld throat allowable 0.4 x 235
AL6061_YIELD = 240.0         # MPa, ASSUMED 6061-T6 (ring.material_grade)
M8_AS, M8_AD, M4_AS = 36.6, 50.3, 8.78   # mm2 tensile-stress and shank areas (ISO 898-1)
BOLT88_FY = 640.0            # MPa, 8.8 yield (ISO 898-1)
HGH15_M = {"MR": 120.0, "MP": 100.0, "MY": 100.0}   # N m static moment ratings HGH15CA, ASSUMED: confirm on the HIWIN catalogue at the 8.6 gate


def ratings_86(p, g, out):
    """Step 8.6 W9 ratings. Geometry: column frame (s radial, t tangential) of build_parts/lift_stack.py, frame_upper.py, ring_brackets.py."""
    N5 = g("stop.rated_load")
    # pad centre and column axis, column frame (MEASURED from the 8.6 build: lift_stack.POST_QUINN centroid, frame_upper tube s 260 to 320)
    pad_s, pad_t = 186.5, 90.96
    col_s, cleat_t = 290.0, 30.0
    cp = g("descent.cleat_plate")                    # vertical cleat plate 12 x 40 x 80 (O1)
    bolt_z = [z + g("jig.datum_a_above_floor") for z in g("descent.cleat_bolt_z")]
    plate_z0 = (bolt_z[0] + bolt_z[1]) / 2 - cp[2] / 2
    # ---- descent_pad_post_arm (one pad at N5)
    lev_arm = 270.0 - pad_s                         # arm cantilever from the cleat inboard end to the post centre
    z_arm = 40.0 * 20.0 ** 2 / 6.0                  # flat 40 (t) x 20 (z), bending in the vertical plane
    c_arm = STEEL_YIELD * z_arm / lev_arm
    c_post = STEEL_YIELD * 40.0 * 15.0              # post 40 x 15 in compression (buckling load 621 kN at K 2, L 96.86: not governing)
    c_pad = STEEL_YIELD * 40.0 * 15.0               # pad bearing on the post top
    # arm-to-cleat weld: a6 all round the 40 (s) x 20 (z) interface, centroid s 290, t face 70.96
    a, b, d = 6.0, 40.0, 20.0
    j = a * (b + d) ** 3 / 6.0
    lev_w = 290.0 - pad_s
    lev_o = pad_t - 70.96
    def weld_tau(P):
        mt = P * lev_w
        th = mt * (d / 2) / j
        tv = mt * (b / 2) / j + P / (a * 2 * (b + d))
        to = P * lev_o / (a * (b * d + d * d / 3.0))
        return math.sqrt(th ** 2 + tv ** 2 + to ** 2)
    c_weld = WELD_TAU / weld_tau(1.0)
    el = {"arm bending at the cleat end (flat 40 x 20, lever %.1f, %.0f MPa ASSUMED S235)" % (lev_arm, STEEL_YIELD): c_arm,
          "arm-to-cleat weld a6 all round 40 x 20 (in-plane lever %.1f, out-of-plane %.1f, %.0f MPa ASSUMED)" % (lev_w, lev_o, WELD_TAU): c_weld,
          "post 40 x 15 compression": c_post, "pad 40 x 15 bearing on the post": c_pad}
    gov = min(el, key=el.get)
    out["descent_pad_post_arm"] = {"load": N5, "capacity": round(el[gov], 1), "unit": "N", "sf": round(el[gov] / N5, 3),
                                   "basis": "N5 on one pad at (s %.1f, t %.2f); governing: %s; elements (N): %s; pad bolts and shims carry no N5 (bearing)"
                                            % (pad_s, pad_t, gov, {k: round(v, 0) for k, v in el.items()}),
                                   "closes": "R2-10, R2-16a, R2-16d"}
    # ---- descent_cleat_joint (2 x M8 8.8 through the column along t at s 290, z pitch 50, vertical plate 12 x 40 x 80; O1, Designer gate 3(a))
    mc = g("descent.cleat_moment")
    m_t = N5 * (col_s - pad_s) / 1000.0              # in the plate plane (bolt-group twist about t)
    m_s = N5 * (pad_t - cleat_t) / 1000.0            # out of plane (plate prying about its lower edge)
    pitch = abs(bolt_z[1] - bolt_z[0])
    lev_top = bolt_z[1] - plate_z0                   # 65: plate lower edge to the top bolt
    def bolt_util(scale):
        v = scale * math.hypot(N5 / 2.0, m_t * 1000.0 / pitch)   # direct shear along z, twist couple along s
        tt = scale * (m_s * 1000.0 / lev_top)                  # top bolt in tension about the lower plate edge (prying not counted)
        return math.hypot(v / (0.6 * BOLT88_FY * M8_AD), tt / (BOLT88_FY * M8_AS))
    k_b = 1.0 / bolt_util(1.0)
    # web-to-plate weld a6 all round the 40 x 20 web on the plate face (|t| 42): same group as the arm-to-web weld, out-of-plane lever to |t| 42
    lev_o2 = pad_t - (cleat_t + cp[0])
    def weld_tau2(P):
        mt = P * (col_s - pad_s)
        th = mt * (d / 2) / j
        tv = mt * (b / 2) / j + P / (a * 2 * (b + d))
        to = P * lev_o2 / (a * (b * d + d * d / 3.0))
        return math.sqrt(th ** 2 + tv ** 2 + to ** 2)
    k_w2 = WELD_TAU / weld_tau2(1.0) / N5
    slip = 2 * 15000.0 * 0.2                                  # preload 15 kN ASSUMED, mu 0.2 ASSUMED
    v_dem = math.hypot(N5 / 2.0, m_t * 1000.0 / pitch)
    mres = math.hypot(m_t, m_s)
    k_j = min(k_b, k_w2)
    out["descent_cleat_joint"] = {"load": mc, "capacity": round(mc * k_j, 1), "unit": "N m", "sf": round(k_j, 3),
                                  "basis": "vertical cleat plate 12 x 40 x 80, 2 x M8 8.8 at s 290, z_S %.1f / %.1f (pitch %.0f in z). N5 at the pad: %.1f N m in the plate "
                                           "plane and %.1f N m out of plane (resultant %.1f, load of record %.1f); worst bolt shear %.0f N (direct %.0f, twist %.0f), "
                                           "top-bolt tension %.0f N about the plate lower edge (lever %.0f, prying not counted); M8 8.8 shank shear 0.6 x %.0f MPa on "
                                           "%.1f mm2, tension %.0f MPa on %.1f mm2, interaction (V/Vy)^2 + (T/Ty)^2: bolts sf %.2f; web-to-plate weld a6 all round "
                                           "40 x 20 (out-of-plane lever %.2f, %.0f MPa ASSUMED): sf %.2f; friction grip %.0f N (2 x 15 kN preload x mu 0.2, ASSUMED) "
                                           "slips at %.0f percent of N5"
                                           % (bolt_z[0], bolt_z[1], pitch, m_t, m_s, mres, mc, v_dem, N5 / 2.0, m_t * 1000.0 / pitch, m_s * 1000.0 / lev_top,
                                              lev_top, BOLT88_FY, M8_AD, BOLT88_FY, M8_AS, k_b, lev_o2, WELD_TAU, k_w2, slip, 100.0 * slip / (2 * v_dem)),
                                  "closes": "R2-16a, I-7"}
    # ---- column_foot (one-pad foot moment, cantilever bound without the anchor's opposing F)
    mf_t = N5 * (col_s - pad_s) / 1000.0
    mf_s = N5 * pad_t / 1000.0
    mf = math.hypot(mf_t, mf_s)
    zt = (60.0 ** 4 - 52.0 ** 4) / 12.0 / 30.0
    c_tube = STEEL_YIELD * zt / 1000.0 / ((mf_t + mf_s) / mf)
    zw = 4.0 * (60.0 * 60.0 + 60.0 ** 2 / 3.0)
    c_weldf = WELD_TAU * zw / 1000.0 / ((mf_t + mf_s) / mf)
    # bolt tension: tipping across about the member edge |t| 30, 4 bolts per slot line at 15 and 45 from the edge
    t_b = mf_s * 1000.0 * 45.0 / (4 * 45.0 ** 2 + 4 * 15.0 ** 2)
    c_bolt = mf * (0.9 * 580.0 * M8_AS) / t_b
    elf = {"tube 60 x 60 x 4 bending at the plate (%.0f MPa ASSUMED, components summed)" % STEEL_YIELD: c_tube,
           "foot weld a4 all round (%.0f MPa ASSUMED)" % WELD_TAU: c_weldf,
           "M8 8.8 foot bolt tension at 0.9 x proof (worst %.0f N at N5)" % t_b: c_bolt}
    govf = min(elf, key=elf.get)
    out["column_foot"] = {"load": round(mf, 1), "capacity": round(elf[govf], 1), "unit": "N m", "sf": round(elf[govf] / mf, 3),
                          "basis": "one-pad N5 %.2f N at the pad (s %.1f, t %.2f) about the column axis (s %.0f): %.1f N m radial and %.1f N m tangential, "
                                   "resultant %.1f; cantilever bound (no credit for the tie ring or the anchor's F up); governing: %s; elements (N m): %s; "
                                   "the 30-series M8 T-nut pull-out (%.0f N worst) has no vendor figure: case column_foot_tnut"
                                   % (N5, pad_s, pad_t, col_s, mf_t, mf_s, mf, govf, {k: round(v, 1) for k, v in elf.items()}, t_b),
                          "closes": "R2-16g, T-001"}
    # ---- top_guide_stall_up (stall up per screw on the stop boss, carried by 2 x M8 from the column outer face, tapped in the bracket, crush sleeve; O2)
    fs = g("liftload.f_stall_up")
    rj = g("jackscrew.pitch_radius")
    lev = 260.0 - rj
    t_bolt = fs * lev / 15.0 / 2.0                   # pivot on the block top edge at the column face, bolts 15 below
    le = 260.0 - 225.0 - 2.0                         # engaged M8 thread in the 6061 bracket (blind s 225 to 260, 2 lead)
    c_strip = fs * (math.pi * 8.0 * le * 0.5 * 0.6 * AL6061_YIELD) / t_bolt     # internal thread strip, shear area pi d Le 0.5, tau 0.6 fy
    sl = g("top_guide.crush_sleeve")
    c_slv = fs * (STEEL_YIELD * math.pi / 4.0 * (sl[0] ** 2 - sl[1] ** 2)) / t_bolt
    c_blt = fs * (BOLT88_FY * M8_AS) / t_bolt
    c_blk = AL6061_YIELD * (60.0 * 30.0 ** 2 / 6.0) / (226.0 - rj)
    elt = {"M8 thread strip in the 6061 bracket, %.0f engaged (6061-T6 %.0f MPa ASSUMED, tau 0.6 fy)" % (le, AL6061_YIELD): c_strip,
           "crush sleeve 14 / 9 compression (%.0f MPa ASSUMED)" % STEEL_YIELD: c_slv,
           "M8 8.8 tension": c_blt, "guide block 60 x 30 at the bracket root (6061-T6 %.0f MPa ASSUMED)" % AL6061_YIELD: c_blk}
    govt = min(elt, key=elt.get)
    out["top_guide_stall_up"] = {"load": fs, "capacity": round(elt[govt], 1), "unit": "N", "sf": round(elt[govt] / fs, 3),
                                 "basis": "liftload.f_stall_up up on the stop boss at r %.1f; lever %.1f to the column face; bolt tension %.0f N (pivot 15 above); "
                                          "governing: %s; elements (N): %s; three screws 3 x %.2f = %.2f N on three guides; heads on the column outer face, "
                                          "preload through the 14 OD crush sleeve (O2)" % (rj, lev, t_bolt, govt,
                                                                                                    {k: round(v, 0) for k, v in elt.items()}, fs, 3 * fs),
                                 "closes": "G-7, R2-1"}
    # ---- bottom_bracket_one_block (lateral tip load through one HGH15CA)
    lat = g("stabilizer.lateral_tip_load")
    zc, z_st = 788.09, 992.39                        # block centre, stabilizer mid-plane (8.6 build)
    m_b = lat * (z_st - zc) / 1000.0
    c_hiwin = min(HGH15_M["MP"], HGH15_M["MY"]) / m_b * lat
    t_m4 = m_b * 1000.0 / 26.0 / 2.0
    c_m4 = lat * (BOLT88_FY * M4_AS) / t_m4
    # printed flange under the 40 x 40 x 3 washer plate: pull-through on a 40 x 40 bearing patch at yield_z
    c_flange = lat * (40.0 * 40.0 - 4 * math.pi * 2.25 ** 2) * g("printed.yield_z") * g("printed.creep_factor") / (2 * t_m4) if _has(g, "printed.creep_factor") else \
        lat * (40.0 * 40.0) * g("printed.yield_z") / (2 * t_m4)
    # feet blades: radial load on two blades 5 x 34.7, 32 tall, bending across the blade (stress in the layer plane, yield_xy)
    c_blade = 2 * g("printed.yield_xy") * (34.7 * 5.0 ** 2 / 6.0) / 32.0
    elb = {"HGH15CA static moment (MP / MY %.0f N m, ASSUMED catalogue)" % min(HGH15_M["MP"], HGH15_M["MY"]): c_hiwin,
           "M4 8.8 bolt tension (2 bolts on 26)": c_m4, "printed flange under the washer plate (yield_z)": c_flange,
           "two feet blades 5 x 34.7 x 32, radial (yield_xy)": c_blade}
    govb = min(elb, key=elb.get)
    out["bottom_bracket_one_block"] = {"load": lat, "capacity": round(elb[govb], 1), "unit": "N", "sf": round(elb[govb] / lat, 3),
                                       "basis": "stabilizer.lateral_tip_load at the stabilizer mid-plane z_S %.2f into one bracket, lever %.1f to the block centre "
                                                "z_S %.2f (moment %.2f N m); governing: %s; elements (N): %s" % (z_st, z_st - zc, zc, m_b, govb,
                                                                                                             {k: round(v, 0) for k, v in elb.items()}),
                                       "closes": "G-3, N18"}
    out["_cases_8_6"] = {"column_foot_tnut": {"worst_tension_N": round(t_b, 1), "required_pull_N": round(g("rating.sf_min") * t_b, 1),
                                              "status": "ASSUMED: 30-series M8 T-nut pull-out, no vendor figure on file; pull test with the 8.5 T-nut test"},
                         "cleat_slip": {"friction_grip_N": slip, "shear_demand_N": round(2 * v_dem, 1),
                                        "note": "the 2-bolt cleat plate (pitch 50 in z) slips into bearing below N5; re-shim the pads after any full-stall stop (8.7 inspection list)"}}
    tie_ring_86(p, g, out)


def tie_ring_86(p, g, out):
    """Sean S3: flat bolted tie ring (12 S355 on 12 cap plates, 4 x M8 per column) rated against the M-8 welded box (flanges 5, webs 3, 126 x 50).
    Loaded column: one-pad N5 moment icd.column_foot_moment at the cleat height, tube fixed at the foot; the ring restrains the top in translation
    (the other two columns, ring in-plane taken rigid: chord EA / L about 6.6e5 N/mm against 37 N/mm per column) and in rotation (ring torsion,
    two arcs to the other columns, taken fixed at the far end). E 200 GPa, G 77 GPa (ASSUMED steel)."""
    E, Gs = 200000.0, 77000.0
    D = g("jig.datum_a_above_floor")
    z_tube0 = D + g("frame_upper.foot_plate_thickness")
    H = g("frame_upper.top_tie_z") + D - g("frame_upper.cap_plate_thickness") - z_tube0
    a = sum(z + D for z in g("descent.cleat_bolt_z")) / 2.0 - z_tube0
    I = (60.0 ** 4 - 52.0 ** 4) / 12.0
    EI = E * I
    M = g("icd.column_foot_moment") * 1000.0
    rm = (g("frame_upper.tie_plate_r_in") + g("frame_upper.tie_plate_r_out")) / 2.0
    w = g("frame_upper.tie_plate_r_out") - g("frame_upper.tie_plate_r_in")
    La = 2.0 * math.pi * rm / 3.0
    tt = g("frame_upper.tie_ring_thickness")
    J_flat = w * tt ** 3 / 3.0 * (1.0 - 0.63 * tt / w)
    A_b = (w - 3.0) * (50.0 - 5.0)
    J_box = 4.0 * A_b ** 2 / (2 * (w - 3.0) / 5.0 + 2 * 45.0 / 3.0)
    kr = {"none": 0.0, "flat": 2 * Gs * J_flat / La, "box": 2 * Gs * J_box / La}
    f11, f12, f22 = H ** 3 / (3 * EI), H ** 2 / (2 * EI), H / EI
    dM, tM = M * a * (H - a / 2.0) / EI, M * a / EI
    def kcol(k):
        return 1.0 / (f11 - f12 ** 2 / (f22 + (1.0 / k if k else 1e30)))
    res = {}
    for name, k in kr.items():
        kt = 0.0 if name == "none" else 2.0 * kcol(k)
        # [1 + f11 kt, f12 k; f12 kt, 1 + f22 k] [delta, theta] = [dM, tM]
        A11, A12, A21, A22 = 1 + f11 * kt, f12 * k, f12 * kt, 1 + f22 * k
        det = A11 * A22 - A12 * A21
        de = (dM * A22 - A12 * tM) / det
        th = (A11 * tM - A21 * dM) / det
        R, Mt = kt * de, k * th
        res[name] = {"top_deflection_mm": round(de, 3), "top_rotation_mrad": round(th * 1000, 3), "top_force_N": round(R, 1),
                     "top_moment_Nm": round(Mt / 1000.0, 2), "foot_moment_Nm": round((M - R * H - Mt) / 1000.0, 1),
                     "rail_tilt_over_701_mm": round(abs(th) * 701.4, 3), "ring_kr_Nmm_per_rad": round(k, 0)}
    out["_cases_8_6"]["tie_ring_compare"] = dict(res, basis="column H %.1f (foot plate top to cap), one-pad moment %.1f N m at a %.1f; ring r %.0f, arcs %.1f; "
                                                 "J flat %.0f mm4, J box %.0f mm4 (closed section 126 x 50, t 5 / 3)" % (H, M / 1000.0, a, rm, La, J_flat, J_box))
    # bolted joint on the cap: 4 x M8 8.8 on a 36 x 36 square, top force R plus top moment Mt of the flat case
    rf = res["flat"]
    F_d = abs(rf["top_force_N"]) / 4.0
    F_m = abs(rf["top_moment_Nm"]) * 1000.0 / (4 * math.hypot(18.0, 18.0))
    F_b = F_d + F_m
    cap_b = 0.6 * BOLT88_FY * M8_AS
    zw = 4.0 * (60.0 * 60.0 + 60.0 ** 2 / 3.0) * 0.7071                 # a4 fillet all round the 60 x 60 cap (throat)
    cap_w = WELD_TAU * zw / max(abs(rf["top_moment_Nm"]) * 1000.0, 1.0) * F_b
    el = {"M8 8.8 thread shear 0.6 x %.0f MPa on %.1f mm2 (worst bolt)" % (BOLT88_FY, M8_AS): cap_b,
          "cap fillet a4 all round 60 x 60 (%.0f MPa ASSUMED), scaled to the worst-bolt load" % WELD_TAU: cap_w}
    gov = min(el, key=el.get)
    out["tie_ring_flat"] = {"load": round(F_b, 1), "capacity": round(el[gov], 1), "unit": "N", "sf": round(el[gov] / F_b, 3),
                            "basis": "flat ring joint on the loaded column cap under the one-pad N5 moment: top force %.1f N, top moment %.2f N m (tie_ring_compare.flat); "
                                     "worst bolt %.1f N (direct %.1f + moment %.1f); governing: %s; elements (N): %s; ring against box: top deflection %.3f / %.3f mm, "
                                     "foot moment %.1f / %.1f N m (cantilever %.1f, the icd value of record)"
                                     % (rf["top_force_N"], rf["top_moment_Nm"], F_b, F_d, F_m, gov, {k_: round(v, 0) for k_, v in el.items()},
                                        rf["top_deflection_mm"], res["box"]["top_deflection_mm"], rf["foot_moment_Nm"], res["box"]["foot_moment_Nm"],
                                        res["none"]["foot_moment_Nm"]),
                            "closes": "S3 (Sean 2026-12-08), M-8 retired"}


def _has(g, k):
    try:
        g(k)
        return True
    except KeyError:
        return False


def main():
    p = L.params()
    g = lambda k: L.G(p, k)
    q = L.derived(p)
    N5 = g("stop.rated_load")
    sf = g("rating.sf_min")
    yxy, yz = g("printed.yield_xy"), g("printed.yield_z")
    ds = g("core.diameters")
    w_s, nseg = g("collet.slit_width_seed"), g("collet.segment_count")
    seat_h, seat_w = g("collet.core_seat_height"), g("collet.core_seat_width")
    out, cases = {}, {}

    # ---------------- stand path (collet ledge, collet base on the floor, plinth wall at the drain pockets, pad on C)
    d0 = min(ds)
    r_b0 = (d0 + g("core.tol") + g("collet.c_i")) / 2.0
    a_ledge = 2 * math.pi * r_b0 * seat_h - (nseg / 2) * w_s * seat_h      # ledge root cylinder, less the bottom-open slits
    c_ledge = a_ledge * 0.5 * yz                                             # interlayer shear: 0.5 x yield_z
    d1 = max(ds)
    r_b1 = (d1 + g("core.tol") + g("collet.c_i")) / 2.0
    a_base = math.pi * (q["r_base"] ** 2 - (r_b1 - seat_w) ** 2) - (nseg / 2) * w_s * (q["r_base"] - r_b1 + seat_w)
    c_base = a_base * yz
    n, pw, ph = g("stand.drain_pocket")
    a_wall = math.pi * (q["plinth_r"] ** 2 - q["cavity_r"] ** 2) - n * pw * (q["plinth_r"] - q["cavity_r"])
    c_wall = a_wall * yz
    slot_open = 8.2                                                           # 30-series slot opening (profile.slot_opening)
    try:
        slot_open = g("profile.slot_opening")
    except KeyError:
        pass
    a_pad = g("profile.width") * g("base.stand_node_size")[1] - 2 * slot_open * g("base.stand_node_size")[1]
    c_pad = a_pad * AL_YIELD
    elems = {"collet ledge shear, d %.1f (root cylinder %.1f mm2 at 0.5 x printed.yield_z)" % (d0, a_ledge): c_ledge,
             "collet base bearing on the stand floor, d %.1f (%.0f mm2 at printed.yield_z)" % (d1, a_base): c_base,
             "plinth wall at the drain pockets (%.0f mm2 at printed.yield_z)" % a_wall: c_wall,
             "pad on the C top wall (%.0f mm2 at %.0f MPa, ASSUMED 6063-T5)" % (a_pad, AL_YIELD): c_pad}
    gov = min(elems, key=elems.get)
    out["stand_path_n5"] = {"load": N5, "capacity": round(elems[gov], 1), "unit": "N", "sf": round(elems[gov] / N5, 3),
                            "basis": "N5 down the stand path in compression; governing: %s; elements (N): %s; the 4 x M6 pad joint carries no N5 "
                                     "(bearing joint), see case pad_joint_lateral" % (gov, {k: round(v, 0) for k, v in elems.items()}),
                            "closes": "R2-13, G-1, T-030, T-038"}

    # ---------------- node wedges: arm moment at the node face carried by the 8 leg bolts on the A (B) side, bearing in the 8 mm printed leg wall
    w2 = g("profile.width") / 2.0
    s_ob, s_ac = w2 / math.tan(math.radians(60.0)), w2 / math.tan(math.radians(30.0))
    hs = {"acute": (35.0, 85.0), "obtuse": (30.0, 80.0)}                    # = base_print.HOLE_S (hole s from the corner per wedge)
    pts = [(s_ac + s, z) for s in hs["acute"] for z in (-15.0, 15.0)] + [(s_ob + s, z) for s in hs["obtuse"] for z in (-15.0, 15.0)]
    sc = sum(s for s, _ in pts) / len(pts)
    J = sum((s - sc) ** 2 + z ** 2 for s, z in pts)
    lever = 260.0                                                            # node face to the foot load point (R2-13, Systems Engineer 1.4)
    V = N5 / 3.0
    M = V * lever
    worst = 0.0
    for s, z in pts:
        fs = -M * z / J
        fz = M * (s - sc) / J - V / len(pts)
        worst = max(worst, math.hypot(fs, fz))
    m6 = g("foot.m6_hole")
    bolt_d = 6.0
    leg_wall = 8.0
    sig = worst / (bolt_d * leg_wall)
    cap = N5 * yxy / sig
    out["node_wedge_n5"] = {"load": N5, "capacity": round(cap, 1), "unit": "N", "sf": round(cap / N5, 3),
                            "basis": "N5 / 3 = %.2f N per foot on a %.0f lever: %.1f N m at the node face, carried by the 8 leg bolts on the arm "
                                     "(acute and obtuse wedge legs, slot lines z +-15) as a bolt group, J %.0f mm2; worst bolt %.1f N; bearing "
                                     "%.2f MPa on M6 x %.0f printed leg wall against printed.yield_xy %.0f (compressive bearing); T-nut friction "
                                     "not credited; hub shims to the plywood not credited; wedge body section check at the production pass"
                                     % (V, lever, M / 1000.0, J, worst, sig, leg_wall, yxy),
                            "closes": "R2-13, G-1"}

    # ---------------- core axial at N5 on the collet seat ledge (K-max core, smallest collet), grip friction not credited
    rows = {}
    for d in ds:
        r_b = (d + g("core.tol") + g("collet.c_i")) / 2.0
        r_core = (d + g("collet.grip_window_lo")) / 2.0
        a = math.pi * (r_core ** 2 - (r_b - seat_w) ** 2) - (nseg / 2) * w_s * (r_core - r_b + seat_w)
        rows[d] = a
    dmin = min(rows, key=rows.get)
    a = rows[dmin]
    r_b_min = (dmin + g("core.tol") + g("collet.c_i")) / 2.0
    sig_c = N5 / a
    cap = CORE_SIGMA_C * a
    need = sf * sig_c
    out["core_axial_n5"] = {"load": N5, "capacity": round(cap, 1), "unit": "N", "sf": round(cap / N5, 3),
                            "basis": "K-max core (d %.1f - 1.5) on the collet core seat ledge (collet.core_seat_width %.1f): bearing annulus "
                                     "%.1f mm2, %.2f MPa at N5; capacity at an ASSUMED core compressive strength %.1f MPa (no value on file); "
                                     "SF 2 holds for any core compressive strength >= %.2f MPa (= sf_min x N5 / annulus); the core strength stays off file; "
                                     "grip friction over the 32 cone not credited"
                                     % (dmin, seat_w, a, sig_c, CORE_SIGMA_C, need),
                            "closes": "G-2, N5", "required_sigma_c_MPa": round(need, 2), "bearing_land_mm": round((dmin + g("collet.grip_window_lo")) / 2.0 - (r_b_min - seat_w), 3)}

    # ---------------- collet length load cases on the S1 short collet (L 32, Sean 2026-12-08) against the D5 B collet (L 96, reference)
    Lb, Lo = 96.0, q["L"]   # Lb: D5 B reference length; Lo: built
    zf = q["floor_top"]
    top = zf + Lo
    lat = g("stabilizer.lateral_tip_load")
    core_top = zf + seat_h + max(g("core.length_capture"), g("core.length_optional"))
    M_lat = lat * (core_top - top) / 1000.0
    def couple(Lx):
        return M_lat * 1000.0 / (2.0 * Lx / 3.0)
    torque = g("loads.torque_design")
    rc = min(ds) / 2.0
    p_t = lambda Lx: torque * 1000.0 / (MU_GRIP * 2 * math.pi * rc ** 2 * Lx)
    key_area = (q["r_reg"] + g("receiver.key_slot_depth") - 0.4 - q["r_reg"]) * 6.0
    r_key = q["r_reg"] + (g("receiver.key_slot_depth") - 0.4) / 2.0
    f_key = torque * 1000.0 / r_key
    cases["collet_length"] = {
        "N5_axial": "core_axial_n5 and stand_path_n5 (seat ledge carries N5; grip friction not credited)",
        "torque_10Nm": {"grip_pressure_MPa_L96": round(p_t(Lb), 4), "grip_pressure_MPa_L32": round(p_t(Lo), 4), "mu": MU_GRIP, "d": min(ds),
                        "collet_key_force_N": round(f_key, 1), "collet_key_bearing_MPa": round(f_key / key_area, 2),
                        "collet_key_sf_on_yield_xy": round(yxy / (f_key / key_area), 2)},
        "lateral_100N": {"core_top_z": round(core_top, 2), "collet_top_z": round(top, 2), "moment_Nm": round(M_lat, 2),
                         "couple_N_L96": round(couple(Lb), 1), "couple_N_L32": round(couple(Lo), 1),
                         "contact_MPa_L96": round(couple(Lb) / (Lb / 3.0 * min(ds)), 3), "contact_MPa_L32": round(couple(Lo) / (Lo / 3.0 * min(ds)), 3),
                         "contact_sf_L32_on_yield_xy": round(yxy / (couple(Lo) / (Lo / 3.0 * min(ds))), 2),
                         "note": "1000 mm core, tip load at the core top; couple over 2/3 of the grip length; contact on a band L/3 x d; built L 32 (S1), L 96 for reference"}}
    # pad joint under the same lateral case: pivot on C's top-wall edge x +-30
    M_pad = lat * (core_top - q["pad_top"]) / 1000.0
    k = M_pad * 1000.0 / (2 * (45.0 ** 2 + 15.0 ** 2))
    t_bolt = k * 45.0
    cases["pad_joint_lateral"] = {"moment_Nm": round(M_pad, 2), "worst_bolt_tension_N": round(t_bolt, 1), "tnut_pull_N": TNUT_PULL,
                                  "required_pull_N": round(sf * t_bolt, 1), "sf": None if TNUT_PULL is None else round(TNUT_PULL / t_bolt, 3),
                                  "status": "ASSUMED to meet >= %.0f N: PZRT 3030 M6 roll-in T-nut, Sean 2026-12-08 at the 8.5 gate (Design Note 61); pull test after the design closes" % (sf * t_bolt),
                                  "basis": "100 N at the 1000 mm core top, lever to the pad top; pad tips on C's top-wall edge x +-30, bolts at x +-15 "
                                           "(levers 45, 15); prying not counted"}
    out["_cases_8_5"] = cases
    ratings_86(p, g, out)
    (L.ROOT / "results" / "step8_ratings.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for k_, v in out.items():
        if not k_.startswith("_"):
            print(k_, v["load"], v["capacity"], v["sf"])
    print(json.dumps(cases, indent=1))


if __name__ == "__main__":
    main()
