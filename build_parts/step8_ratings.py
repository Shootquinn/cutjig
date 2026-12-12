"""Step 8.5 strength ratings (W9 stand_path_n5, node_wedge_n5, core_axial_n5) and the collet length load cases, written to
results/step8_ratings.json. Pure python (venv):  python build_parts/step8_ratings.py
Load N5 = stop.rated_load (1832.41 N: 3 x liftload.f_stall_up + w.moving_mass x 9.81; Step 8.75 item 3). Capacity = the load at which the governing element reaches its allowable;
W9 needs capacity >= rating.sf_min x load. Material allowables are params values (printed_pla.yield_xy, printed_pla.yield_z) or ASSUMED values named in
each basis. Geometry is the 8.5 build (step8lib.derived; output/step8)."""
import json
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step8lib as L  # noqa: E402
POST_QUINN = [(170.99, 105.65), (184.47, 112.23), (202.01, 76.27), (188.53, 69.7)]   # copy of lift_stack.POST_QUINN (MEASURED; lift_stack needs FreeCAD, this module does not)
from print_plan import PLAN, LINE_W  # noqa: E402

CORE_SIGMA_C = 10.0          # MPa, ASSUMED placeholder for the core's prescribed compressive strength (Quinn receiver note item 5); no value on file
TNUT_PULL = None             # N: pull-out of the PZRT 3030 roll-in spring M6 T-nut (hardware.tnut_sku); no vendor figure found (listing and web search
                             # 2026-12-07); OPEN: pull test or vendor figure, needs >= sf_min x worst bolt tension
AL_YIELD = 110.0             # MPa, ASSUMED 6063-T5 class for the 30-6060 top wall under the pad
MU_GRIP = 0.25               # mu_k,min (cone.alpha source)


# ------------------------------------------------------------------ Step 8.6 (rings, columns, rail hardware)
STEEL_YIELD = 235.0          # MPa, ASSUMED S235 for the column tube, flats, plates and pads
WELD_TAU = 94.0              # MPa, ASSUMED fillet-weld throat allowable 0.4 x 235
AL6061_YIELD = 240.0         # MPa, ASSUMED 6061-T6 (ring.material_grade)
M8_AS, M8_AD, M4_AS = 36.6, 50.3, 8.78
BLOCK_T0_, BLOCK_T1_ = 30.0, 62.5   # cleat block |t| from the column side face to the outboard face (lift_stack.BLOCK_T0, BLOCK_T1)   # mm2 tensile-stress and shank areas (ISO 898-1)
BOLT88_FY = 640.0            # MPa, 8.8 yield (ISO 898-1)
HGH15_M = {"MR": 120.0, "MP": 100.0, "MY": 100.0}   # N m static moment ratings HGH15CA, ASSUMED: confirm on the HIWIN catalogue at the 8.6 gate


def _gov(el):
    k = min(el, key=el.get)
    return k, el[k]


def _put(out, rid, load, unit, el, basis, closes, keep_elements=False):
    k, c = _gov(el)
    out[rid] = {"load": load, "capacity": round(c, 1), "unit": unit, "sf": round(c / load, 3),
                "basis": basis + "; governing: %s; elements (%s): %s" % (k, unit, {a: round(b, 1) for a, b in el.items()}), "closes": closes}
    if keep_elements:
        out[rid]["elements"] = {a: round(b, 1) for a, b in el.items()}


def ratings_86(p, g, out):
    """Step 8.6.3 W9 ratings on the accepted design (Design Note 63). Column frame: s radial, t tangential. Every capacity is arithmetic on the built geometry."""
    N5 = g("stop.rated_load")
    R = g("frame_upper.radius")
    yxy, yz, cr = g("printed_pla.yield_xy"), g("printed_pla.yield_z"), g("printed_pla.creep_factor")
    pxy, pz = yxy * cr, yz * cr                                   # printed allowables after creep
    M10_AS, M10_AD, M6_AS = 58.0, 78.5, 20.1
    pad_s = R - 143.94                                            # lever of record descent.cleat_moment = 266.7 N m / N5
    pad_t = 90.96
    # ---- descent arm plate 20 thick (z) x 40 (t) bar, post 40 x 15 sawn flat bolted to the plate, pad 40 x 15 (Step 8.7, Design Note 63 (l))
    z_arm = 40.0 * 20.0 ** 2 / 6.0
    lev = 240.0 - pad_s                                           # bar ends where the tie widens (s 240)
    pw_, pt_, ph_ = g("descent.post_stock")                       # post 40 x 15 x 96.86
    nb, _, _, pitch_b, _ = g("descent.post_bolts")
    a_post = pw_ * pt_
    h_lev = ph_ + 12.0                                            # pad contact face above the plate top: post + 12 pad
    mu_ = 0.15                                                    # mu of the N5 derivation (stop.rated_load), ASSUMED at the pad contact face
    z_post = pw_ * pt_ ** 2 / 6.0                                 # section modulus about the short (15) axis
    lam = 2.0 * ph_ / (pt_ / math.sqrt(12.0))                     # slenderness, K 2 (free top, fixed base), weak axis
    sig_e = math.pi ** 2 * 210000.0 / lam ** 2
    sig_cr = STEEL_YIELD * (1.0 - STEEL_YIELD / (4.0 * sig_e)) if sig_e > STEEL_YIELD / 2.0 else sig_e     # Johnson parabola
    # (a) post: axial N plus the bending of H = mu N at the lever h_lev, stress sum at the post root = critical stress
    cap_post = sig_cr / (1.0 / a_post + mu_ * h_lev / z_post)
    # (b) joint: H tips the post about the bottom long edge; the bolts (on the 15 wide centreline, lever pt_ / 2 from the edge) take the whole tipping moment (N5 at the edge: no restoring moment)
    m_tip = mu_ * N5 * h_lev                                      # N mm; params descent.post_tip_moment 30.3 N m
    t_tot = m_tip / (pt_ / 2.0)                                   # N over the nb bolts
    t_bolt = t_tot / nb
    FY88, AS6 = 640.0, 20.1                                       # ISO 898-1 class 8.8 yield, M6 stress area
    k_bolt = 0.9 * FY88 * AS6 / t_bolt
    k_thread = (0.5 * math.pi * 6.0 * (g("descent.post_bolts")[4] - 1.0) * 0.6 * 360.0) / t_bolt   # tapped thread strip in S235 (Rm 360), engaged length tap depth - 1, As = 0.5 pi d Le
    # (c) bearing of the post bottom on the plate: pure N5 over the footprint; tipped, the edge reaction N5 + T over a contact band 0.2 x 15 x 40 (ASSUMED)
    poly = [tuple(q) for q in POST_QUINN]                      # post footprint (column a frame); the plate bar covers s >= 173.76, t 70.96 to 110.96, so the post corners overhang a little
    for axis, lo, sgn in ((0, 173.76, 1), (1, 70.96, 1), (1, 110.96, -1)):
        clipped = []
        for i_, a_ in enumerate(poly):
            b_ = poly[(i_ + 1) % len(poly)]
            ina, inb = sgn * (a_[axis] - lo) >= 0, sgn * (b_[axis] - lo) >= 0
            if ina:
                clipped.append(a_)
            if ina != inb:
                f_ = (lo - a_[axis]) / (b_[axis] - a_[axis])
                clipped.append((a_[0] + f_ * (b_[0] - a_[0]), a_[1] + f_ * (b_[1] - a_[1])))
        poly = clipped
    a_bear = 0.5 * abs(sum(poly[i_][0] * poly[(i_ + 1) % len(poly)][1] - poly[(i_ + 1) % len(poly)][0] * poly[i_][1] for i_ in range(len(poly))))   # footprint on the plate top
    k_brg0 = STEEL_YIELD * a_bear / N5
    k_brg = STEEL_YIELD * (0.2 * pt_ * pw_ * a_bear / a_post) / (N5 + t_tot)
    el = {"arm bar bending at s 240 (40 x 20, lever %.1f, S235 ASSUMED %.0f MPa)" % (lev, STEEL_YIELD): STEEL_YIELD * z_arm / lev,
          "post compression (40 x 15 x %.2f, K 2 Johnson %.0f MPa, plus bending of H = 0.15 N at lever %.2f)" % (ph_, sig_cr, h_lev): cap_post,
          "post bearing on the plate (tipped edge reaction %.0f N on a 3 x 40 band; square-on %.0f N over the %.0f mm2 that lies on the bar)" % (N5 + t_tot, STEEL_YIELD * a_bear, a_bear): min(k_brg, k_brg0) * N5,
          "joint bolt tension (2 x M6 8.8, T %.0f N each at N5, lever %.1f from the tipping edge, 0.9 Fy As)" % (t_bolt, pt_ / 2.0): k_bolt * N5,
          "joint thread strip in the post (M6 tapped, %.0f engaged)" % (g("descent.post_bolts")[4] - 1.0): k_thread * N5,
          "pad 40 x 15 bearing on the post": STEEL_YIELD * a_post}
    _put(out, "descent_pad_post_arm", N5, "N", el,
         "N5 on one pad at s %.2f, t %.2f; plate 20 with a bolted post, no weld; tipping lever: H = %.2f x N5 = %.1f N at %.2f above the plate top about the post bottom edge, bolts %.1f from that edge "
         "(M %.1f N m, params descent.post_tip_moment), N5 at the compression edge; joint bolts pitch %.0f" % (pad_s, pad_t, mu_, mu_ * N5, h_lev, pt_ / 2.0, m_tip / 1000.0, pitch_b),
         "R2-10, R2-16a, R2-16d", keep_elements=True)
    # ---- cleat (Step 8.6.5, B3, Design Note 63 (i)): 110 tall steel cleat block on the arm plate, 4 x M8 10.9 (D9) along t through the hollow 30-6060, one line
    # (s 311, z_S 1106 / 1146 / 1176 / 1196). The arm plate tongue sits in the block pocket; N5 reaches the block by bearing on the pocket faces, the block reaches the column by the 4 bolts.
    AS_C, FY_C, D_C = 36.6, 900.0, g("descent.cleat_bolts")[2]                  # ISO 898-1 class 10.9 yield 900 MPa, M8 stress area 36.6
    mc = g("descent.cleat_moment")
    bs, bz = g("descent.cleat_bolt_s"), g("descent.cleat_bolt_z")
    ch, pw, pdp, s_blk, keeper = g("descent.cleat_block")
    sc, zc_ = sum(bs) / len(bs), sum(bz) / len(bz)
    rel = [(s_ - sc, z_ - zc_) for s_, z_ in zip(bs, bz)]                       # bolt group about its centroid in the s-z plane
    sr2 = sum(a * a + b * b for a, b in rel)
    m_t = N5 * (sc - pad_s)                                                       # N mm about t: N5 at the pad s, group centre at sc
    m_s = N5 * (pad_t - 30.0)                                                     # N mm about s: prying about the lower block edge, lever from the column face to the pad
    v_i = []
    for a, b in rel:                                                              # force on a bolt: direct N5 / n in z + rigid rotation (F = M r / sum r2, perpendicular to r)
        fs_ = -m_t * b / sr2
        fz_ = N5 / len(rel) + m_t * a / sr2
        v_i.append(math.hypot(fs_, fz_))
    v = max(v_i)
    lev = [(z_ - (min(bz) - (ch - (max(bz) - min(bz))) / 2.0)) for z_ in bz]                                  # block centred on the bolt group                                  # lever of each bolt above the pivot
    k_t = m_s / sum(l_ * l_ for l_ in lev)                                        # N per mm of lever (rigid block rotating about the lower edge)
    tt = max(k_t * l_ for l_ in lev)                                              # worst bolt tension (upper row)
    def util(k):
        return math.hypot(k * v / (0.6 * FY_C * AS_C), k * tt / (0.9 * FY_C * AS_C))
    k_b = 1.0 / util(1.0)
    k_brg = ((BLOCK_T1_ - BLOCK_T0_) * D_C * STEEL_YIELD * 1.5) / v               # bearing in the 32.5 thick block (S235 x 1.5)
    # the 30-6060 is hollow (MEASURED slice, Step 8.6.4 close): the bolt bears on the near and the far 2.26 mm skin only; no spacer tube fits (section scan: no cylinder of
    # OD 2 or more lies along t between the skins at any s), so there is no sleeve to carry the clamp load or the bearing
    SKIN, AL_BRG = 2.26, 1.5 * AL_YIELD
    k_skin = (2.0 * SKIN * D_C * AL_BRG) / v
    k_pull = math.pi * 16.0 * SKIN * 0.6 * AL_YIELD / tt                          # D16 washer pull-through on the far skin, shear 0.6 x 110
    # skin bending under the nut clamp (Designer FIX 2): the 2.26 mm skin spans 13.5 mm between the T-slot cavity walls (ASSUMED fixed-fixed strip, yield AL_YIELD, plastic Mp = sy t^2 / 4 per mm).
    # Clamp force on the skin = snug preload (2 N m, K 0.2: 1250 N) on every bolt plus the prying tension (the skin is far softer than the bolt, so the bolt carries the whole external tension).
    SPAN, PRE = 13.5, 2000.0 / (0.2 * 8.0)
    mp = AL_YIELD * SKIN ** 2 / 4.0
    strip_t, strip_w, strip_l = g("descent.cleat_strip")
    f_strip = 16.0 * mp / SPAN * strip_l                                          # uniform line load over the strip length: collapse force 16 Mp / L per mm
    ext = k_t * sum(lev)                                                          # N, total external tension at N5
    k_bend = (f_strip - len(lev) * PRE) / ext
    k_wash = (8.0 * mp * 16.0 / SPAN - PRE) / tt                                  # plain D16 washer on the skin (point load across 16 mm), worst bolt: not used
    # pocket bearing: the tongue (cantilever from the pocket mouth) reacts N5 as a couple on the pocket faces over the block s length
    s_mouth, s_out = s_blk, g("frame_upper.radius") + 19.0
    f2 = N5 * (s_mouth - pad_s) / (s_out - s_mouth)                               # downward force on the tongue top at the outer end
    f1 = N5 + f2                                                                  # upward force on the tongue underside at the mouth
    a_pk = 0.2 * (s_out - s_mouth) * pdp                                          # contact band 0.2 of the block length x pocket depth (ASSUMED)
    k_pocket = a_pk * STEEL_YIELD * 1.5 / f1
    el = {"M8 10.9 shear + tension interaction (worst bolt V %.0f N, T %.0f N)" % (v, tt): k_b * N5,
          "block bearing %.1f x D%.0f (worst bolt)" % (BLOCK_T1_ - BLOCK_T0_, D_C): k_brg * N5,
          "bolt bearing on the two 2.26 mm skins of the hollow 30-6060 (2 x 2.26 x D%.0f x %.0f MPa = %.0f N against the worst bolt %.0f N)" % (D_C, AL_BRG, 2.0 * SKIN * D_C * AL_BRG, v): k_skin * N5,
          "D16 washer pull-through on the far 2.26 mm skin (worst bolt tension %.0f N)" % tt: k_pull * N5,
          "skin bending under the %.0f x %.0f x %.0f strip (snug 2 N m preload %.0f N on each of 4 bolts + external tension %.0f N; collapse %.0f N)" % (strip_t, strip_w, strip_l, PRE, ext, f_strip): k_bend * N5,
          "arm tongue bearing on the pocket faces (%.0f N at the mouth, band %.1f x %.1f)" % (f1, 0.2 * (s_out - s_mouth), pdp): k_pocket * N5}
    k = min(k_b, k_brg, k_skin, k_pull, k_pocket, k_bend)
    out["descent_cleat_joint"] = {"load": mc, "capacity": round(mc * k, 1), "unit": "N m", "sf": round(k, 3),
                                  "basis": "cleat block (%.0f tall steel, 4 x M8 10.9 through the hollow 30-6060, one line at s %s, z spread %.0f): N5 on the pad: %.1f N m in the s-z plane "
                                           "(bolt group rotation, sum r2 %.0f mm2) and %.1f N m out of plane (prying about the lower block edge, block tall, lever to the upper row %.0f); worst bolt shear %.0f N "
                                           "(direct %.0f), tension %.0f N; M8 10.9 As %.1f mm2; governing: %s; elements (N): %s; friction grip alone (mu 0.2 ASSUMED) is not credited; skin bending: strip k %.2f, a plain D16 washer would give k %.2f (below 1: collapse at snug torque)"
                                           % (ch, bs[:1], abs(bz[0] - bz[-1]), m_t / 1000.0, sr2, m_s / 1000.0, max(lev), v, N5 / len(rel), tt, AS_C,
                                              min(el, key=el.get), {a: round(b, 0) for a, b in el.items()}, k_bend, k_wash),
                                  "closes": "R2-16a, I-7"}
    # ---- foot saddle (column_foot): ribbed socket printed on its across-bar side, N5 axial credit (Step 8.6.4)
    M = g("icd.column_foot_moment")
    pl, pw, pt, hs, wall, frt, frd, brt, brh = g("base.t_foot_saddle")
    skin = PLAN["foot_saddle"]["walls"] * LINE_W                  # printed skin per face (infill gives no credit)
    w_in = g("profile.width") + 0.6
    ro = w_in + 2.0 * wall
    # (1) socket root section in the layer plane (sigma_zz along the layers whatever the moment direction): outer and inner skin of the box, four skinned face ribs
    def sq(a):
        return (-a / 2.0, a / 2.0, -a / 2.0, a / 2.0)
    rects = [(sq(ro), 1), (sq(ro - 2 * skin), -1), (sq(w_in + 2 * skin), 1), (sq(w_in), -1)]
    def rot90(r):
        return (-r[3], -r[2], r[0], r[1])
    for k in range(4):
        for r, sgn in (((ro / 2.0 - 0.5, ro / 2.0 + frd, -frt / 2.0, frt / 2.0), 1),
                       ((ro / 2.0 - 0.5, ro / 2.0 + frd - skin, -frt / 2.0 + skin, frt / 2.0 - skin), -1)):
            rr = r
            for _ in range(k):
                rr = rot90(rr)
            rects.append((rr, sgn))
    Ixx = sum(sgn * ((r[1] - r[0]) * (r[3] - r[2]) ** 3 / 12.0 + (r[1] - r[0]) * (r[3] - r[2]) * ((r[2] + r[3]) / 2.0) ** 2) for r, sgn in rects)
    zmin = min(Ixx / max(abs(x * math.sin(ph) - y * math.cos(ph)) for r, sgn in rects if sgn > 0 for x in (r[0], r[1]) for y in (r[2], r[3]))
               for ph in [math.radians(a) for a in range(0, 91, 5)])
    c_box = pxy * zmin / 1000.0
    # (2) wall panel between the face rib and the side wall, strip bending across the layers (yield_z, worst case), contact bands 20 mm at the socket top and bottom
    z_pan = (wall ** 3 - (wall - 2.0 * skin) ** 3) / (6.0 * wall)             # mm3 per mm of height, skins only
    l_cl = (w_in - frt) / 2.0
    p_cap = 12.0 * pz * z_pan / l_cl ** 2                                     # MPa contact pressure at skin yield, fixed-fixed strip
    lev_f = hs - 20.0                                                         # lever between the two contact bands
    c_pan = p_cap * w_in * 20.0 * lev_f / 1000.0
    # (3) plate wing and bar rib in bending at the wing root u = pw / 2 (bolt couple of the far rows), skins only
    rows = g("base.t_foot_bolt_rows")
    up = pw / 2.0
    d_i = [r_ + up for r_ in rows]
    k_b = M * 1000.0 / (2.0 * sum(d ** 2 for d in d_i))                       # N per mm of lever, 2 bolt lines per row
    m_pl_per_Nm = 2.0 * k_b * sum(d * (r_ - up) for d, r_ in zip(d_i, rows)) / 1000.0 / M     # N m in the wing per N m on the foot
    hr = brh * (135.0 - up) / (135.0 - 60.0)                                   # bar rib height at the wing root (taper from 60 to 135)
    wing = [((-30.0, 30.0, 0.0, pt), 1), ((-30.0 + skin, 30.0 - skin, skin, pt - skin), -1),
            ((-brt / 2.0, brt / 2.0, pt, pt + hr), 1), ((-brt / 2.0 + skin, brt / 2.0 - skin, pt, pt + hr - skin), -1)]
    a_w = sum(sgn * (r[1] - r[0]) * (r[3] - r[2]) for r, sgn in wing)
    yc = sum(sgn * (r[1] - r[0]) * (r[3] - r[2]) * (r[2] + r[3]) / 2.0 for r, sgn in wing) / a_w
    i_w = sum(sgn * ((r[1] - r[0]) * (r[3] - r[2]) ** 3 / 12.0 + (r[1] - r[0]) * (r[3] - r[2]) * ((r[2] + r[3]) / 2.0 - yc) ** 2) for r, sgn in wing)
    c_pl_Nm = pxy * i_w / (pt + hr - yc) / 1000.0                              # N m, rib tip in tension
    # (4) bolts and washers: pivot on the bar edge across the bar (|t| 30), 12 bolts, 6 at 45 and 6 at 15
    d2 = 6 * 45.0 ** 2 + 6 * 15.0 ** 2
    t_per_Nm = 45.0 * 1000.0 / d2                                 # N tension per N m on the far bolt
    m_net = M - N5 * 30.0 / 1000.0                                # N5 acts at the column axis, 30 from the pivot: restoring
    t_bolt = m_net * t_per_Nm
    bolt_nm = 0.9 * 580.0 * M6_AS / t_per_Nm
    cred = N5 * 0.03
    el_m = {"socket root section, skins only, in the layer plane (%.1f outside, wall %.0f, 4 ribs %.0f x %.0f; Z %.0f mm3, yield_xy x creep %.1f MPa)" % (ro, wall, frt, frd, zmin, pxy): c_box,
            "wall panel strip, skins only, across the layers (span %.1f, yield_z x creep %.1f MPa, contact %.2f MPa at skin yield)" % (l_cl, pz, p_cap): c_pan,
            "plate wing + bar rib at the wing root (skins only, rib %.0f x %.1f, bolt-row couple %.3f N m per N m)" % (brt, hr, m_pl_per_Nm): c_pl_Nm / m_pl_per_Nm * (M / m_net) if m_pl_per_Nm else 1e9,
            "M6 8.8 bolt tension 0.9 proof (far bolt %.0f N at %.1f N m net of N5; credit +%.1f N m)" % (t_bolt, m_net, cred): bolt_nm + cred,
            "M6 fender washer 18 OD bearing on the printed plate (yield_z x creep)": pz * math.pi / 4.0 * (18.0 ** 2 - 6.6 ** 2) / t_per_Nm + cred}
    gk = min(el_m, key=el_m.get)
    cap = min(el_m.values())
    out["column_foot"] = {"load": M, "capacity": round(cap, 1), "unit": "N m", "sf": round(cap / M, 3),
                          "basis": "one-pad N5 %.2f N at pad s %.2f t %.2f: foot moment %.1f N m; ribbed saddle (%d perimeters x %.2f = %.2f skin per face, infill not credited); N5 axial credit: N5 x 30 mm = %.1f N m "
                                   "(bolt SF on moment alone: %.2f, with N5: %.2f); governing: %s; elements (N m): %s; T-nut pull-out (PZRT 3030): no vendor figure, worst bolt %.0f N, needs %.0f N"
                                   % (N5, pad_s, pad_t, M, PLAN["foot_saddle"]["walls"], LINE_W, skin, cred, bolt_nm / M, (bolt_nm + cred) / M, gk,
                                      {a: round(b, 1) for a, b in el_m.items()}, t_bolt, g("rating.sf_min") * t_bolt),
                          "closes": "R2-16g, T-001"}
    out["foot_saddle_a"] = {"load": M, "capacity": round(cap, 1), "unit": "N m", "sf": round(cap / M, 3), "basis": "same case as column_foot; see column_foot", "closes": "DN 63 (f)"}
    # ---- top guide stall-up on the tower cap: 402.61 N up at r_j; 4 x M6 into D8 heat-set inserts in the tower head, pivot on the cap outer end s 281
    fs = g("liftload.f_stall_up")
    rj = g("jackscrew.pitch_radius")
    cb = g("tower.cap_bolts")
    levp = 281.0 - rj
    d_in, d_out = 281.0 - 255.0, 281.0 - 276.0
    t_in = fs * levp * d_in / (2 * (d_in ** 2 + d_out ** 2))                 # 2 bolts per s row, force proportional to the lever
    ins = math.pi * 8.0 * 12.0 * 0.5 * pz                                     # insert knurl shear, 12 deep, across layers
    root = 60.0 * 47.16 ** 2 / 6.0
    el = {"heat-set insert pull-out (D8 x 12, shear 0.5 x yield_z x creep; worst %.0f N)" % t_in: fs * ins / t_in,
          "M6 8.8 bolt tension (0.9 proof)": fs * 0.9 * 580.0 * M6_AS / t_in,
          "cap root bending at s 281 (60 x 47.16, yield_xy x creep, lever %.1f)" % levp: pxy * root / levp}
    _put(out, "top_guide_stall_up", fs, "N", el, "liftload.f_stall_up up on the stop face at r %.1f; lever %.1f to the pivot s 281; 4 x M6 into D8 inserts at s 255 / 276" % (rj, levp), "G-7, R2-1")
    # ---- tower: M8 rod from the column bore holds the tower down at the stall-up; T-nut bolts hold the outer wall
    rod_t = fs * 3.0                                                          # worst: a jam lifts one tower with the three screws' stall (3 x 402.61 shared on one link position)
    # two M8 rods in the outboard cell bores of the column (s 326, t +-15; the 30-6060 has no centre bore, Step 8.6.4 close); worst case one rod takes the whole stall-up
    thr = 0.5 * math.pi * 8.0 * 20.0 * 0.6 * AL_YIELD                        # M8 thread tapped 20 deep in the cell bore, shear 0.6 x 110 on 0.5 x pi x d x Le
    el = {"M8 rod 4.8 tension (0.9 x 310 MPa proof, ASSUMED class 4.8, As 36.6), one rod": 0.9 * 310.0 * 36.6,
          "M8 washer bearing on the pocket floor (D16, printed yield_z x creep), one rod": pz * math.pi / 4.0 * (16.0 ** 2 - 9.0 ** 2),
          "M8 thread tapped 20 deep in the column cell bore (0.5 pi d Le x 0.6 x %.0f MPa ASSUMED 6063-T5), one rod" % AL_YIELD: thr,
          "T-nut bolts 2 x M6 at the skirt are not credited": 1e9}
    el.pop("T-nut bolts 2 x M6 at the skirt are not credited")
    _put(out, "tower_stall_up", fs, "N", el, "402.61 N stall-up reaction down the tower on one of two M8 rods (cell bores s 326, t +-15; stall moment %.1f N m at the stop boss)" % g("tower.stall_moment"), "DN 63 tower")
    # ---- load-cell seat clamp: 2 x M8 across the hollow 30-6060 at s 311, z pitch 60 (clamp from the far flank into the tapped steel leg); load = stall-up reaction at the screw r 205, lever to s 311
    lev_s = 311.0 - rj
    t_seat = fs * lev_s / 60.0 / 1000.0 * 1000.0                              # N tension per bolt, pivot on the lower bolt row, couple on the 60 pitch (conservative: one bolt)
    el = {"M8 8.8 tension (0.9 x 640 x 36.6)": BOLT88_FY * 0.9 * M8_AS,
          "washer pull-through on the 2.26 mm skin (D24 washer, shear 0.6 x %.0f MPa)" % AL_YIELD: math.pi * 24.0 * 2.26 * 0.6 * AL_YIELD,
          "bolt bearing on the two 2.26 mm skins (shear %.0f N per bolt)" % (fs / 2.0): 2 * 2.26 * 9.0 * 1.5 * AL_YIELD * 1.0}
    # skin bending (Designer FIX 2): clamp snug 2 N m (K 0.2, 1250 N) on both bolts under a 25 x 3 x 90 strip; the 2.26 mm skin spans 13.5 mm between the cavity walls (ASSUMED fixed-fixed, plastic Mp = sy t^2 / 4)
    PRE_S, SPAN_S, MP_S = 2000.0 / (0.2 * 8.0), 13.5, AL_YIELD * 2.26 ** 2 / 4.0
    ts_, ws_, ls_ = g("loadcell.clamp_strip")
    f_ss = 16.0 * MP_S / SPAN_S * ls_
    el["skin bending under the %.0f x %.0f x %.0f strip (2 x snug %.0f N preload, collapse %.0f N, left for the stall tension)" % (ts_, ws_, ls_, PRE_S, f_ss)] = f_ss - 2.0 * PRE_S
    f_w24 = 8.0 * MP_S * 24.0 / SPAN_S                                          # plain D24 washer, one bolt: reference only
    sf_w24 = (f_w24 - PRE_S) / t_seat
    kk = min(el.values())
    out["loadcell_seat_clamp"] = {"load": round(t_seat, 1), "capacity": round(kk, 1), "unit": "N", "sf": round(kk / t_seat, 3),
                                  "basis": "stall-up %.2f N at the screw r %.0f, lever %.0f to the clamp at s 311: bolt tension %.0f N on the 60 pitch, shear %.0f N per bolt; clamp torque snug, 2 N m (K 0.2, 1250 N preload, ASSUMED; the hollow section sets the preload limit); a plain D24 washer alone would give a skin-bending SF %.2f; elements (N): %s"
                                           % (fs, rj, lev_s, t_seat, fs / 2.0, sf_w24, {a: round(b, 0) for a, b in el.items()}), "closes": "Topologist F3 (Step 8.6.4 close)"}
    # ---- bottom bracket one block
    lat = g("stabilizer.lateral_tip_load")
    arm = 195.0
    m_b = lat * arm / 1000.0
    t_m4 = m_b * 1000.0 / 26.0 / 2.0
    t_m5 = m_b * 1000.0 / (2 * 49.0) / 3.0                                     # 6 M5 inserts (3 rows x 2 t), arm couple lever 49 across
    ins5 = math.pi * 6.4 * 8.0 * 0.5 * pz
    el = {"HGH15CA static moment (MP/MY 100 N m, ASSUMED catalogue)": 100.0 / m_b * lat,
          "M4 8.8 bolt tension (2 bolts, 26 spacing)": lat * (BOLT88_FY * M4_AS) / t_m4,
          "printed flange pull-through under the 40 x 40 x 3 plate (yield_z x creep)": lat * (40.0 * 40.0 - 4 * math.pi * 2.25 ** 2) * pz / (2 * t_m4),
          "arm M5 insert pull-out (D6.4 x 8 deep, 3 inserts per side at lever 49)": lat * 3 * ins5 / (m_b * 1000.0 / 49.0)}
    _put(out, "bottom_bracket_one_block", lat, "N", el, "stabilizer.lateral_tip_load at the ring mid-plane, lever %.0f to the block centre (%.2f N m)" % (arm, m_b), "G-3, N18")
    # ---- PVC links: two pipes per position, fault load
    fl_ = g("link.fault_load")
    pvc = g("link.pvc")
    Ep, sig = pvc[0] * g("link.pvc_derate"), pvc[1] * g("link.pvc_derate")
    od, _, idd = g("link.pipe")
    I = math.pi / 64.0 * (od ** 4 - idd ** 4)
    A = math.pi / 4.0 * (od ** 2 - idd ** 2)
    Lp = g("link.pipe_cut_length")
    pcr = math.pi ** 2 * Ep * I / Lp ** 2
    el = {"two pipes Euler buckling, pinned-pinned L %.0f (E %.0f MPa derated, I %.0f mm4), each carries half" % (Lp, Ep, I): 2 * pcr,
          "one pipe alone (the other slack) Euler": pcr,
          "pipe crush on A %.0f mm2 at %.1f MPa derated, two pipes" % (A, sig): 2 * A * sig,
          "socket M5 cross bolts printed bearing (4 x 5.5 x 6 x yield_xy x creep)": 4 * 5.5 * 6.0 * pxy}
    el.pop("one pipe alone (the other slack) Euler")
    _put(out, "link_pvc_buckling", fl_, "N", el, "link.fault_load per position on two 3/4 in Sch 40 pipes; one pipe alone: Euler %.0f N, sf %.2f" % (pcr, pcr / fl_), "DN 63 (d)")
    # ---- tie segments: bound tie force at the loaded column top
    Hh = 1621.05 - 81.05
    a_c = 1125.53 - 81.05
    Ft = M * 1000.0 / (Hh - a_c)                                               # top restraint if the foot were pinned: upper bound
    per = Ft / 2.0
    el = {"M5 lap bearing in the 6 thick tongue (D5.5 x 6, yield_xy x creep)": 5.5 * 6.0 * pxy,
          "tongue net tension (30 - 5.5) x 6": (30.0 - 5.5) * 6.0 * pxy,
          "M5 8.8 shear 0.6 x 640 x 14.2": 0.6 * BOLT88_FY * 14.2}
    # DN 63 (aa): the solid zone of a tie segment (print_plan PLAN tie_seg, cm3 per segment, half per lap) is a strip of the full lap width (57, tie_lap 30 long) centred on the M5 bolt, thickness
    # tie_lap[1]; the sparse material beyond the strip is not counted. Shear-out of the tongue toward the strip end: two planes, edge distance e = half the strip length along the arc, 0.6 x allowable.
    lap_len, lap_t = g("frame_upper.tie_lap")[0], g("frame_upper.tie_lap")[1]
    strip = min(lap_len, PLAN["tie_seg"]["zone"] / 2.0 * 1000.0 / lap_t / 57.0)
    el["tongue shear-out toward the solid strip end (2 planes, e %.1f, 6 thick, 0.6 x yield_xy x creep)" % (strip / 2.0)] = 2.0 * (strip / 2.0) * lap_t * 0.6 * pxy
    _put(out, "tie_segment_lap", per, "N", el, "tie force bound %.0f N (foot moment %.1f N m over the %.0f from the cleat to the column top, foot taken pinned), shared by two arcs" % (Ft, M, Hh - a_c), "DN 63 tie")
    # ---- T frame tipping on the loose plywood (carry-over of the 8.6.1 figure: base 108 kg, tip edge 387.2)
    tip = g("base.footprint_tip_edge")
    m_over = g("loads.lateral") * 1.059
    out["t_frame_tipping"] = {"load": round(m_over, 2), "capacity": round(108.0 * 9.81 * tip / 1000.0, 1), "unit": "N m", "sf": round(108.0 * 9.81 * tip / 1000.0 / m_over, 3),
                              "basis": "100 N lateral at the core top 1.059 m; base weight 108 kg ASSUMED (8.6.1 figure; T frame, columns, rings carried over); plywood bolted to the T; nearest edge %.1f mm" % tip, "closes": "DN 63 (c)"}
    _stack_L112(p, g, out)


def _stack_L112(p, g, out):
    """Collet stack at L 112: lateral couple on the grip band, torque key, N5 on the ledge (rating entries read the 8.5 case table written by main)."""
    q = L.derived(p)
    Lo = q["L"]
    c = out["_cases_8_5"]["collet_length"]
    lat, tq = c["lateral_100N"], c["torque_10Nm"]
    sf = g("rating.sf_min")
    el = {"lateral 100 N: grip contact band L/3 x d on printed yield_xy (%.3f MPa)" % lat["contact_MPa_Lbuilt"]: lat["contact_sf_Lbuilt_on_yield_xy"],
          "10 N m torque: collet key bearing (%.2f MPa)" % tq["collet_key_bearing_MPa"]: tq["collet_key_sf_on_yield_xy"]}
    k = min(el, key=el.get)
    ld = lat["couple_N_Lbuilt"]
    out["collet_stack_L112"] = {"load": ld, "capacity": round(el[k] * ld, 1), "unit": "N", "sf": round(el[k], 3),
                                "basis": "collet L %.0f built; core top z %.1f, collet top %.1f; moment %.2f N m; couple %.0f N over 2/3 of L; governing: %s; elements (sf on yield_xy): %s; N5 on the ledge: core_axial_n5 and stand_path_n5"
                                         % (Lo, lat["core_top_z"], lat["collet_top_z"], lat["moment_Nm"], lat["couple_N_Lbuilt"], k, {a_: round(b_, 2) for a_, b_ in el.items()}),
                                "closes": "DN 63 (b)"}


def ratings_capture_lift(p, g, out):
    """Step 8.75.6b item 2: capture-lift motor torque, a NAMED EXCEPTION to rating.sf_min (Sean, Design Note 62 (d)), not a pass.
    Demand per screw: (w.moving_mass + liftload.core_mass_capture) x 9.81 / jackscrew.count at liftload.capture_mu on the Tr14x3 thread:
    T = F lead / (2 pi eta), eta = tan(lam) / tan(lam + atan(mu / cos(half angle))), lam = atan(lead / (pi d2)). Capacity liftmotor.pullout_150rpm.
    The figures stated in the liftload.capture_mu source text (0.355 N m, 0.42 N m) are re-read and compared with the recomputed ones."""
    import re
    mu = g("liftload.capture_mu")
    lead, d2, half, n = g("jackscrew.lead"), g("jackscrew.mean_diameter"), g("jackscrew.thread_half_angle"), g("jackscrew.count")
    W_kg, core_kg = g("w.moving_mass"), g("liftload.core_mass_capture")
    lam = math.atan(lead / (math.pi * d2))
    eta = math.tan(lam) / math.tan(lam + math.atan(mu / math.cos(math.radians(half))))
    f_screw = (W_kg + core_kg) * 9.81 / n
    t_dem = f_screw * lead / (2.0 * math.pi * eta) / 1000.0                    # N m
    cap = g("liftmotor.pullout_150rpm")
    txt = str(L.common.leaf(p, "liftload.capture_mu").get("source", ""))
    m = re.search(r"demand ([0-9.]+) N m against pull-out ([0-9.]+) at 150 rpm", txt)
    stated = (float(m.group(1)), float(m.group(2))) if m else None
    rapid_rpm, rapid_cap = g("liftmotor.rapid_rpm_max"), g("liftmotor.pullout_450rpm")
    lube = str(g("jackscrew.lube_rule"))
    cycles = re.search(r"every (\d+) lift cycles", lube)
    out["capture_lift_motor"] = {
        "load": round(t_dem, 4), "capacity": cap, "unit": "N m", "sf": round(cap / t_dem, 3),
        "status": "NAMED_EXCEPTION", "meets_sf_min": cap >= g("rating.sf_min") * t_dem, "sf_min": g("rating.sf_min"),
        "acceptance": "Sean, DN 62 (d)",
        "basis": "17HS19-2004S1 pull-out at 150 rpm (liftmotor.pullout_150rpm %.2f N m) against the capture lift at mu %.2f: per screw (W %.3f + core %.1f kg) x 9.81 / %d = %.2f N, "
                 "lead %g, d2 %g, eta %.5f: %.4f N m. SF %.3f is under rating.sf_min %.1f; accepted by Sean as a named exception, not a pass. "
                 "Source-text figures: demand %s, pull-out %s. Conditions: %s; unloaded rapid capped at %d rpm (pull-out %.2f N m at %d rpm against the empty-ring rapid threshold)"
                 % (cap, mu, W_kg, core_kg, n, f_screw, lead, d2, eta, t_dem, cap / t_dem, g("rating.sf_min"),
                    stated[0] if stated else "ABSENT", stated[1] if stated else "ABSENT",
                    "grease KP2K-30 to DIN 51502, relubricate every %s lift cycles (jackscrew.lube_rule)" % (cycles.group(1) if cycles else "ABSENT"), rapid_rpm, rapid_cap, rapid_rpm),
        "grease_rule": {"grease": "KP2K-30", "standard": "DIN 51502", "relube_cycles": int(cycles.group(1)) if cycles else None, "key": "jackscrew.lube_rule"},
        "rapid_cap_rpm": rapid_rpm,
        "source_text_figures": {"demand_N_m": stated[0] if stated else None, "pullout_N_m": stated[1] if stated else None},
        "closes": "DN 62 (d), liftload.capture_mu"}


BAR_D3, BAR_E, BAR_RHO, BAR_K, BAR_LAMBDA, BAR_WORK = 10.5, 210000.0, 7850.0, 0.7, 3.9266, 0.8


def ratings_jackscrew_bar(p, g, out):
    """[Step 8.75 S-4, Design Note 63 (o), plan R-16] Tr14x3 bar at bar_length 841.72, free span jackscrew.length 830.72 (anchor bearing to guide bearing side): Euler buckling
    against the stall-up screw force and rotating critical speed against the unloaded rapid cap. Root diameter d3 10.5 (DIN 103, DECLARED; text not on disk, plan U-3), steel E 210 GPa
    and rho 7850 kg/m3 (ASSUMED), fixed (anchor bearing pair) - pinned (guide bearing): K 0.7, first-mode constant 3.9266, working speed at most 0.8 of critical (ASSUMED)."""
    span, bar = g("jackscrew.length"), g("jackscrew.bar_length")
    f_up, rapid, sf = g("liftload.f_stall_up"), g("liftmotor.rapid_rpm_max"), g("rating.sf_min")
    I, A = math.pi / 64.0 * BAR_D3 ** 4, math.pi / 4.0 * BAR_D3 ** 2
    pcr = math.pi ** 2 * BAR_E * I / (BAR_K * span) ** 2
    crit = BAR_LAMBDA ** 2 / (span / 1000.0) ** 2 * math.sqrt(BAR_E * 1e6 * I * 1e-12 / (BAR_RHO * A * 1e-6)) * 60.0 / (2.0 * math.pi)
    sf3 = g("jackscrew.buckling_sf") if _has(g, "jackscrew.buckling_sf") else None
    out["jackscrew_bar_buckling"] = {
        "load": f_up, "capacity": round(pcr, 1), "unit": "N", "sf": round(pcr / f_up, 3),
        "basis": "DERIVED: Euler Pcr = pi^2 E I / (K L)^2 with E %.0f MPa (ASSUMED steel), I %.1f mm4 (d3 %.1f DECLARED, DIN 103 Tr14x3), K %.1f (fixed-pinned, ASSUMED), L %.2f = jackscrew.length "
                 "(bar %.2f); load liftload.f_stall_up %.2f N; SF %.2f against rating.sf_min %.1f%s" % (
                     BAR_E, I, BAR_D3, BAR_K, span, bar, f_up, pcr / f_up, sf, ("; against jackscrew.buckling_sf %g: %s" % (sf3, "holds" if pcr >= sf3 * f_up else "short")) if sf3 else ""),
        "closes": "DN 63 (o), plan R-16"}
    out["jackscrew_bar_critical_speed"] = {
        "load": rapid, "capacity": round(BAR_WORK * crit, 1), "unit": "rpm", "sf": round(BAR_WORK * crit / rapid, 3),
        "basis": "DERIVED: critical speed n = (lambda^2 / L^2) sqrt(E I / (rho A)) 60 / 2 pi with lambda %.4f (fixed-pinned), L %.2f, E %.0f MPa, rho %.0f kg/m3 (ASSUMED), d3 %.1f: critical %.0f rpm; "
                 "capacity = %.1f x critical (ASSUMED working ratio); load = liftmotor.rapid_rpm_max %d rpm (unloaded rapid; the loaded capture lift runs at 150 rpm, ratio %.1f)" % (
                     BAR_LAMBDA, span, BAR_E, BAR_RHO, BAR_D3, crit, BAR_WORK, rapid, BAR_WORK * crit / 150.0),
        "critical_rpm": round(crit, 1), "closes": "DN 63 (o), plan R-16"}


def _has(g, k):
    try:
        g(k)
        return True
    except KeyError:
        return False


def ratings_saddle(p, g, out, m_pad):
    """DN 63 (aa), research/sean/cr_scratch/step8.75_designer_saddle2.md (method of the scratch sf2.py). The 100 N lateral at the core top (stabilizer.lateral_tip_load, moment m_pad N m
    about the stand base) is held by the two hand-slid bars bearing on the flange top and by the 3 + 3 cheek bolts. Rigid-body split: x axis (across the stem, pivot on the stem edge, bars at
    +-contact_x) the far bar takes M l / sum l^2 (levers 30 + contact_x and contact_x - 30); y axis (along the stem, pivot on the plinth rim, both bars at y 0) each bar M / (2 r).
    Allowables are the printed_pla.yield_xy and printed_pla.yield_z values as written (the 100 N lateral is a transient load, as in the scratch sf2.py; the printed_pla.creep_factor 1.0 (no creep knock-down, DN 63 (aa)) is a modulus factor
    at <= 10 % of yield and is not applied here). Capacity of an element = the bar force at which it reaches its allowable."""
    yxy, yz = g("printed_pla.yield_xy"), g("printed_pla.yield_z")
    mm = m_pad * 1000.0
    xc, lc = g("saddle.contact_x"), g("saddle.contact_len")
    tip, back, hy, z0, z1, _ch = g("saddle.bar")
    bw, bt = 2.0 * hy, z1 - z0
    xg0, xg1 = g("saddle.arc_r"), g("saddle.tower")[1]
    wy0, wy1 = g("saddle.wall_y")
    wall_t = wy1 - wy0
    x_load = 100.0                                                   # x of the bar reaction on the tower (scratch sf2.py)
    cheek_x1 = g("saddle.cheek")[1]
    stem_half = g("profile.width") / 2.0
    n_b = int(g("saddle.bolts_per_half"))
    tn = g("saddle.tnut_pullout")
    vsh = 6.0 * g("tnut.neck")[2] * g("saddle.tnut_lip_bearing")      # M6 shank bearing on the slot lip, N
    z_top = g("saddle.cheek")[5]
    lever_b = z_top - g("saddle.bolt_z")                              # bolt line to the cheek top (the prying lever of the bolts)
    z_bar = bw * bt ** 2 / 6.0
    z_rib = 2.0 * wall_t * 34.0 ** 2 / 6.0                           # two ribs 6 thick, 34 deep at the root (scratch sf2.py)
    k_t = (x_load - stem_half) / lever_b / n_b                       # bolt tension per N of bar force
    k_v = 1.0 / n_b
    el = {"flange top bearing (bar contact %.0f x %.0f, yield_z)" % (bw, lc): yz * bw * lc,
          "bar bending (13.4 x 7.6 section, arm contact_x to the guide, yield_xy)": yxy * z_bar / (xg0 - xc),
          "bar shear (yield_xy / sqrt 3)": yxy / math.sqrt(3.0) * bw * bt,
          "guide roof bearing (yield_xy)": yxy * bw * wall_t / ((xg1 - xc) / (xg1 - xg0)),
          "tower walls tension (2 x 6 x 21, yield_xy)": yxy * 2.0 * wall_t * 21.0,
          "rib root bending (2 ribs 6 x 34, lever 100 - 37, yield_xy)": yxy * z_rib / (x_load - cheek_x1),
          "cheek bolt T-nut pull-out (%d bolts, ASSUMED %.0f N)" % (n_b, tn): tn / k_t,
          "cheek bolt tension and shear interaction (T-nut pull-out and slot lip shank bearing %.0f N)" % vsh: 1.0 / (k_t / tn + k_v / vsh)}
    ax, ay = stem_half + xc, xc - stem_half
    t_far, t_near = mm * ax / (ax * ax + ay * ay), mm * ay / (ax * ax + ay * ay)
    t_y = mm / (2.0 * g("saddle.plinth_r"))
    common = ("moment %.2f N m (stabilizer.lateral_tip_load 100 N at the core top, lever %.1f mm from the stand base z_S 81.05), rating.sf_min %.1f; printed_pla.yield_xy %.0f, yield_z %.0f MPa without the creep factor "
              "(transient lateral load, as the scratch sf2.py); the T-nut pull-out is ASSUMED (DN 61 (b), no vendor figure, pull test after the design closes)" % (m_pad, m_pad * 1000.0 / 100.0, g("rating.sf_min"), yxy, yz))
    _put(out, "saddle_hold_x", t_far, "N", el, "x axis: pivot on the stem edge x %.0f, bars at +-%.0f, far bar %.1f N (near bar %.1f N); %s" % (stem_half, xc, t_far, t_near, common), "DN 63 (aa), plan R-18")
    _put(out, "saddle_hold_y", t_y, "N", el, "y axis: pivot on the plinth rim y %.0f, the two bars at y 0 share the moment, %.1f N each; %s" % (g("saddle.plinth_r"), t_y, common), "DN 63 (aa), plan R-18")
    f_t = g("loads.torque_design") * 1000.0 / (2.0 * xc)
    _put(out, "saddle_torque", f_t, "N", {"bar side bearing on the pocket wall (%.1f x %.0f, yield_xy)" % (bt, lc): yxy * bt * lc},
         "collet torque loads.torque_design (10 N m) about z as a couple on the two bars at +-%.0f: %.1f N per bar on the pocket wall; the key peg is a backup, not counted" % (xc, f_t), "DN 63 (aa), plan R-18")


def main():
    p = L.params()
    g = lambda k: L.G(p, k)
    q = L.derived(p)
    N5 = g("stop.rated_load")
    sf = g("rating.sf_min")
    yxy, yz = g("printed_pla.yield_xy"), g("printed_pla.yield_z")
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
    elems = {"collet ledge shear, d %.1f (root cylinder %.1f mm2 at 0.5 x printed_pla.yield_z)" % (d0, a_ledge): c_ledge,
             "collet base bearing on the stand floor, d %.1f (%.0f mm2 at printed_pla.yield_z)" % (d1, a_base): c_base,
             "plinth wall at the drain pockets (%.0f mm2 at printed_pla.yield_z)" % a_wall: c_wall,
             "pad on the C top wall (%.0f mm2 at %.0f MPa, ASSUMED 6063-T5)" % (a_pad, AL_YIELD): c_pad}
    gov = min(elems, key=elems.get)
    out["stand_path_n5"] = {"load": N5, "capacity": round(elems[gov], 1), "unit": "N", "sf": round(elems[gov] / N5, 3),
                            "basis": "N5 down the stand path in compression; governing: %s; elements (N): %s; the 4 x M6 pad joint carries no N5 "
                                     "(bearing joint), see case pad_joint_lateral" % (gov, {k: round(v, 0) for k, v in elems.items()}),
                            "closes": "R2-13, G-1, T-030, T-038"}

    # node_wedge_n5: the wedges retired with the T frame (Design Note 63 (c)); no rating written (suite RATINGS_DUE still lists it)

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
        "torque_10Nm": {"grip_pressure_MPa_L96": round(p_t(Lb), 4), "grip_pressure_MPa_Lbuilt": round(p_t(Lo), 4), "mu": MU_GRIP, "d": min(ds),
                        "collet_key_force_N": round(f_key, 1), "collet_key_bearing_MPa": round(f_key / key_area, 2),
                        "collet_key_sf_on_yield_xy": round(yxy / (f_key / key_area), 2)},
        "lateral_100N": {"core_top_z": round(core_top, 2), "collet_top_z": round(top, 2), "moment_Nm": round(M_lat, 2),
                         "couple_N_L96": round(couple(Lb), 1), "couple_N_Lbuilt": round(couple(Lo), 1),
                         "contact_MPa_L96": round(couple(Lb) / (Lb / 3.0 * min(ds)), 3), "contact_MPa_Lbuilt": round(couple(Lo) / (Lo / 3.0 * min(ds)), 3),
                         "contact_sf_Lbuilt_on_yield_xy": round(yxy / (couple(Lo) / (Lo / 3.0 * min(ds))), 2),
                         "note": "1000 mm core, tip load at the core top; couple over 2/3 of the grip length; contact on a band L/3 x d; built L 112, L 96 for reference"}}
    # pad joint under the same lateral case: pivot on C's top-wall edge x +-30
    M_pad = lat * (core_top - q["pad_top"]) / 1000.0
    k = M_pad * 1000.0 / (2 * (45.0 ** 2 + 15.0 ** 2))
    t_bolt = k * 45.0
    cases["pad_joint_lateral"] = {"moment_Nm": round(M_pad, 2), "worst_bolt_tension_N": round(t_bolt, 1), "tnut_pull_N": TNUT_PULL,
                                  "required_pull_N": round(sf * t_bolt, 1), "sf": None if TNUT_PULL is None else round(TNUT_PULL / t_bolt, 3),
                                  "status": "ASSUMED to meet >= %.0f N: PZRT 3030 M6 roll-in T-nut, Sean 2026-12-08 at the 8.5 gate (Design Note 61); pull test after the design closes" % (sf * t_bolt),
                                  "basis": "100 N at the 1000 mm core top, lever to the pad top; pad tips on C's top-wall edge x +-30, bolts at x +-15 "
                                           "(levers 45, 15); prying not counted"}
    # DN 63 (aa): the stand floor bolts and their named exception stand_bolt_tipping (DN 63 (w)) are gone; the saddle halves and bars carry the same moment (ratings_saddle)
    ratings_saddle(p, g, out, M_pad)
    out["_cases_8_5"] = cases
    ratings_86(p, g, out)
    ratings_capture_lift(p, g, out)
    ratings_jackscrew_bar(p, g, out)
    (L.ROOT / "results" / "step8_ratings.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for k_, v in out.items():
        if not k_.startswith("_"):
            print(k_, v["load"], v["capacity"], v["sf"])
    print(json.dumps(cases, indent=1))


if __name__ == "__main__":
    main()
