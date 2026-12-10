"""te_fastener_heads: top-end fastener heads and nuts as Part::Feature proxies, no Body (Sean's pd_fastener_heads.py pattern; supplements/llm_plm_cad.md
2.5 case 1; TE A4). Material none. Placed from the te_ keys, z_F: ISO 4762 heads as dk x k cylinders, ISO 10642 heads as 90 deg cones, ISO 4032 nuts as
hex prisms (corners radial, the pocket clocking of te_backcap and te_spider_out). Box-to-ring heads hang under the lobes and do not rotate (instance
field rotates false); every other instance rides the drill flange or a carrier. Nuts in te_support_box pads and the motor screws are added by lane B1 at merge.
Run: freecadcmd build_parts/pd_te_fastener_heads.py from the repo root. Sentinels STEP8_PD_OK, TE_B2_RECORD_OK."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_b2_common as B  # noqa: E402

pd, common = B.pd, B.common
PART = "te_fastener_heads"
M4_HEAD = (7.0, 4.0)        # ISO 4762 M4 dk, k (DECLARED, ISO 4762)
M5_CSK_HEAD = 10.0          # ISO 10642 M5 head diameter at the flush face (DECLARED, ISO 10642 dk actual), 90 deg


def spec(p):
    import Part
    out = []        # (iid, shape, seats, rotates)
    dk, k = B.g(p, "te_fast.m6_head")
    s6, m6 = B.g(p, "te_fast.m6_nut")
    r = B.g(p, "te_backcap.bolt_pcd") / 2.0
    z_head = B.g(p, "te_flange.z_top") - B.g(p, "te_flange.bolt_cbore")[1]
    z_nut = B.g(p, "te_backcap.nut_z")
    n, t0 = B.g(p, "te_backcap.bolt_n"), B.g(p, "te_backcap.bolt_theta0")
    for i in range(n):
        t = t0 + 360.0 * i / n
        x, y = B.polar(r, t)
        out.append((f"te_head_flange_{i:02d}", B.cyl_z(dk / 2.0, z_head, z_head + k, x, y), ["te_drill_flange"], True))
        out.append((f"te_nut_flange_{i:02d}", B.hex_prism(s6, z_nut - m6, z_nut, t, x, y), ["te_backcap_cup"], True))
    zu = B.g(p, "te_join.ring_underside_zF")
    hk = B.g(p, "te_fast.box_bolt_head_h")
    for lobe in B.g(p, "te_join.lobes"):
        a = math.radians(lobe)
        for rr, tv in B.g(p, "ring.support_box_holes"):      # lobe frame [r, t]
            x, y = rr * math.cos(a) - tv * math.sin(a), rr * math.sin(a) + tv * math.cos(a)
            out.append((f"te_head_box_{int(lobe):03d}_{int(rr)}_{'p' if tv > 0 else 'm'}", B.cyl_z(dk / 2.0, zu - hk, zu, x, y), ["drill_ring"], False))
    z1 = B.g(p, "te_psru.carrier_z")[1]
    s5, m5 = B.g(p, "te_fast.m5_nut")
    zc = B.g(p, "te_psru.carrier_nut_z")
    for t in B.g(p, "te_psru.post_theta"):
        x, y = B.polar(B.g(p, "te_psru.post_r"), t)
        h = (M5_CSK_HEAD - 5.0) / 2.0
        out.append((f"te_head_carrier_{int(t):03d}", Part.makeCone(2.5, M5_CSK_HEAD / 2.0, h, B.V(x, y, z1 - h), B.V(0, 0, 1)), ["te_carrier_out_top"], True))
        out.append((f"te_nut_carrier_{int(t):03d}", B.hex_prism(s5, zc - m5 / 2.0, zc + m5 / 2.0, t, x, y), ["te_spider_out"], True))
    zb = B.g(p, "te_psru.pin_in_bottom_z") - 2.0       # retainer underside (te_retainer_in T 2.0)
    for i, t in enumerate(B.g(p, "te_psru.planet_theta_in")):
        x, y = B.polar(B.g(p, "te_psru.centre_in"), t)
        out.append((f"te_head_retainer_in_{'abcde'[i]}", B.cyl_z(M4_HEAD[0] / 2.0, zb - M4_HEAD[1], zb, x, y), ["te_retainer_in"], True))
    return out


def main():
    p = B.params()
    lst = spec(p)
    pd.proxy_part(PART, [(i, B.solid(s)) for i, s, _, _ in lst], "build_parts/pd_te_fastener_heads.py spec()")
    B.write_record(PART, {"ids": [i for i, _, _, _ in lst], "module": "build_parts/pd_te_fastener_heads.py", "make": "bought", "material": "none",
                          "mass_material": "steel", "rotates": True, "mounts_on": ["drill_ring"], "features": [
                              "ISO 4762 M6 heads dk x k (flange, box-to-ring), ISO 4032 M6 and M5 nuts as hex prisms, ISO 10642 M5 heads as 90 deg cones, "
                              f"ISO 4762 M4 heads; {len(lst)} instances"],
                          "seats": {i: s for i, _, s, _ in lst}, "instance_extra": {i: {"rotates": rot} for i, _, _, rot in lst},
                          "note": "mass_kg is the steel mass of the proxied heads and nuts; the BOM counts fasteners by line"})


pd.run(main)
