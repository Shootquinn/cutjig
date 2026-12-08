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
                                     "grip friction over the 96 cone not credited"
                                     % (dmin, seat_w, a, sig_c, CORE_SIGMA_C, need),
                            "closes": "G-2, N5", "required_sigma_c_MPa": round(need, 2), "bearing_land_mm": round((dmin + g("collet.grip_window_lo")) / 2.0 - (r_b_min - seat_w), 3)}

    # ---------------- collet length load cases on the B collet (L 96) against the 32 Step 5 collet
    Lb, Lo = q["L"], q["L_old"]
    zf = q["floor_top"]
    top = zf + Lb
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
                         "note": "1000 mm core, tip load at the core top; couple over 2/3 of the grip length; contact on a band L/3 x d"}}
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
    (L.ROOT / "results" / "step8_ratings.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for k_, v in out.items():
        if not k_.startswith("_"):
            print(k_, v["load"], v["capacity"], v["sf"])
    print(json.dumps(cases, indent=1))


if __name__ == "__main__":
    main()
