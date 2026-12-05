"""S1 reported values not produced by check_stack.reported (gameplan detail 1.1 Reported; no threshold, never asserted).

Appends a section to wip/s1_summary_r<rev>.md (writes wip/s1_mass_report_r<rev>.json; output rule in sketch_loader): drawn highest point per pose, ring position (N1) with anchor and guide
heights, park rule for Step 4, centre-of-mass height per pose and unbolted tip force at the frame top.
Masses: overlay leaves (ASSUMED); fixed structure from geometry with the WORKING densities below (ASSUMED, this file
only, not design values). Run after check_sketch.py s1 --rev k. checks_s1.reported (RPT items com_height, tip_force)
reads pose_data, so the record and this report carry the same numbers (1.3 P6).
r8 (1.3 P6, Designer 1.3 (b) sign-off section 8): the moving items are the s3_spec.yaml load_cases.W_kg items (ring,
drill, gear, three NEMA 23, nuts, drill-to-ring bearing, three pinions, gear hub, two guide bushings with housings;
W 24.25 kg at the overlay values); the top-end block and the capture core are listed apart from W; Tr12x3 screws at
jackscrew.nominal; NEMA 17 from liftmotor.mass.
"""
import argparse
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import check_stack  # noqa: E402
import sketch_common as sc  # noqa: E402
from sketch_loader import Params, find_output, load_spec, output_path  # noqa: E402

G = 9.81
WORKING = {  # ASSUMED working values for the mass report only
    "rho_al_kg_m3": 2700, "rho_steel_kg_m3": 7850,
    "column_wall_mm": 4,   # 1.5 (d): steel tube 60 x 60 x 4 (frame_upper.member_material text; no wall key)
}
W_TAG = "W"   # status prefix of the items summed into W (s3_spec.yaml load_cases.W_kg)


def mid(f):
    return (f["z_min"] + f["z_max"]) / 2


def masses(P, feats):
    """(name, kg, z_S, status) per item. Moving masses from the overlay (status starts with W for the W_kg items of
    s3_spec.yaml load_cases, 1.5 (b): drill, ring, support boxes, NEMA 23 and NEMA 17, both pinion sets, nuts, rail
    carriages, stub shafts, bushings, couplings, stabilizer ring, hanger), fixed structure from geometry."""
    g = P.get
    out = []
    n_scr, n_pin = g("jackscrew.count"), g("pinion.count")
    zd, zi = mid(feats["pinion_a"]), mid(feats["iris_pinion_a"])
    # moving: the W_kg items (s3_spec.yaml load_cases.W_kg, 1.5 (b))
    dz = (feats["drill_head"]["z_min"] + feats["back_cap"]["z_max"]) / 2
    out.append(("drill (steel PSRU)", g("drill.mass"), dz, "W, overlay ASSUMED"))
    out.append(("ring", g("ring.mass"), mid(feats["ring"]), "W, overlay ASSUMED"))
    out.append((f"support boxes x{g('supportbox.count')}", g("supportbox.count") * g("supportbox.mass"), mid(feats["support_box_a"]), "W, overlay ASSUMED"))
    out.append((f"NEMA 23 x{n_pin}", n_pin * g("pinion.motor_mass"), mid(feats["motor23_a"]), "W, overlay ASSUMED"))
    out.append((f"NEMA 17 (iris) x{n_pin}", n_pin * g("pinion.iris_motor_mass"), mid(feats["motor17_a"]), "W, overlay ASSUMED"))
    out.append((f"drill pinions x{n_pin}", n_pin * g("pinion.mass"), zd, "W, overlay ASSUMED"))
    out.append((f"iris pinions x{n_pin}", n_pin * g("pinion.mass"), zi, "W, overlay ASSUMED"))
    out.append((f"nuts x{n_scr}", n_scr * g("jackscrew.nut_mass"), mid(feats["nut_a"]), "W, overlay ASSUMED"))
    out.append((f"rail carriages x{g('guide.count')}", g("guide.count") * g("guide.carriage_mass"), mid(feats["carriage_a"]), "W, overlay ASSUMED"))
    for nm, k, per in (("stub shafts", "pinion.stub_shaft_mass", 1), ("bronze bushings", "pinion.bushing_mass", 2), ("jaw couplings", "pinion.coupling_mass", 1)):
        out.append((f"{nm} x{2 * per * n_pin}", per * n_pin * g(k), zd, "W, overlay ASSUMED (drill set)"))
        out.append((f"{nm} (iris set)", per * n_pin * g(k), zi, "W, overlay ASSUMED (iris set)"))
    out.append(("stabilizer ring", g("stabilizer.mass"), mid(feats["stabilizer_ring"]), "W, overlay ASSUMED"))
    zh = mid(feats["hanger_90_30"])   # 2.R R4 (Loftsman LF2RX-1): the strut row z band, node-block top to ring underside
    out.append(("hanger (hexapod, six struts 48.3 x 4)", g("hanger.mass"), zh, "W, overlay DERIVED (Design Note 46 D9 B)"))
    # 2.R R1b (Design Note 46 addendum (d), Design Note 47): the D6 C pin, D10 A guards and camera, the hanger end fittings
    def _mz(fid, alt):
        f = feats.get(fid)
        return mid(f) if f and "z_min" in f and "z_max" in f else alt
    out.append(("hanger end fittings (six struts, 12 friction-grip ends)", g("hanger.end_fitting_mass"), zh, "W, overlay DERIVED (Designer 2.R R1j)"))
    out.append(("hanger top-node blocks and clevis cheeks", g("hanger.top_node_mass"), feats["ring"]["z_min"] - g("hanger.node_block_height") / 2, "W, overlay DERIVED (Designer 2.R R1j)"))   # 2.R R4 (LF2RX-1)
    out.append(("park pin lug", g("park_pin.lug_mass"), _mz("park_pin_lug", mid(feats["ring"])), "W, overlay ASSUMED (Designer 2.R R0 1.4)"))
    out.append(("gear guard band and lid", g("guard.mass"), _mz("gear_guard_1", mid(feats["ring"])), "W, overlay ASSUMED (Designer 2.R R0)"))
    out.append(("NEMA 23 strike hood", g("hood.mass"), _mz("hood_23c", mid(feats["motor23_a"])), "W, overlay ASSUMED (Designer 2.R R0 1.6)"))
    out.append(("end-of-cut camera", g("camera.mass"), _mz("camera", mid(feats["stabilizer_ring"])), "W, overlay ASSUMED (Designer 2.R R0 1.9)"))
    if "core_750" in feats and "z_min" in feats["core_750"]:
        out.append(("0.75 m core", g("core.mass_kg_d105")[1], mid(feats["core_750"]), "params DERIVED (d 105)"))
    # fixed
    frame_len = sum(m["cut_mm"] * m["qty"] for m in g("frame.members")) / 1000
    out.append(("base frame 30-6060", frame_len * g("profile.mass_per_m_catalog"), mid(feats["base_frame"]), "DERIVED (frame.members, catalog kg/m)"))
    plate = g("icd.footprint_x") * g("icd.footprint_y") * g("base.plate_thickness") * 1e-9 * WORKING["rho_al_kg_m3"]
    out.append(("base plate", plate, mid(feats["base_plate"]), "DERIVED, aluminium ASSUMED"))
    w, t = g("profile.width"), WORKING["column_wall_mm"]
    col = (w * w - (w - 2 * t) ** 2) * 1e-6 * WORKING["rho_steel_kg_m3"]   # kg/m of the steel tube column
    # 2.R R1s fix pass: all three tubes stand on foot plates (Design Note 47 addendum (a), addendum 3 (i)): z base.plate_thickness + foot_plate_thickness up
    out.append((f"steel-tube columns x{n_scr}", 3 * (g("frame_upper.top_tie_z") - g("base.plate_thickness") - g("frame_upper.foot_plate_thickness")) / 1000 * col,
                (feats["frame_upper_a"]["z_min"] + feats["tie_post_a"]["z_max"]) / 2, "DERIVED (60 x 60 tube, wall and steel ASSUMED)"))
    out.append(("box tie ring", g("frame_upper.tie_box_mass"), mid(feats["top_tie_plate"]), "overlay (Designer, DERIVED)"))
    scr = math.pi * (g("jackscrew.nominal") / 2000) ** 2 * g("jackscrew.length") / 1000 * WORKING["rho_steel_kg_m3"]
    out.append((f"Tr{g('jackscrew.nominal'):g}x{g('jackscrew.lead'):g} screws x{n_scr}", n_scr * scr, mid(feats["screw_a"]), "DERIVED (d jackscrew.nominal), steel ASSUMED"))
    out.append((f"NEMA 17 (lift) x{g('liftmotor.count')}", g("liftmotor.count") * g("liftmotor.mass"), mid(feats["liftmotor_a"]), "overlay ASSUMED"))
    zb = mid(feats["base_plate"])
    out.append((f"descent pad sets x{g('frame_upper.stop_pad_count'):g}", g("frame_upper.stop_pad_count") * g("descent.pad_set_mass"), _mz("descent_stop_post", zb), "fixed, overlay ASSUMED (Designer 2.R R0)"))
    out.append(("foot plates x2 (members a, b)", 2 * g("frame_upper.foot_plate_mass"), _mz("foot_plate_a", zb), "fixed, overlay DERIVED (Design Note 47 addendum (a))"))
    out.append(("foot plate c (member c, bridging the notch)", g("frame_upper.foot_c_plate_mass"), _mz("foot_plate_c", mid(feats["foot_plate_a"])), "fixed, overlay DERIVED (Design Note 47 addendum 3 (i))"))   # 2.R R4 (LF2RX-1): plate c on the plate top, as plate a
    out.append(("park pin block, pin, plunger, switch", g("park_pin.fixed_mass"), _mz("park_pin_block", zb), "fixed, overlay ASSUMED (Designer 2.R R0 1.4)"))
    out.append((f"coupling sleeves x{g('liftmotor.count')}", g("liftmotor.count") * g("liftmotor.coupling_sleeve_mass"), _mz("coupling_sleeve_a", mid(feats["liftmotor_a"])), "fixed, overlay ASSUMED (Designer 2.R R0 1.7)"))
    # 2.L L1 (Design Note 48; Designer 2.L L0 3.1, L0b 1.8): load-cell provision, three sets, fixed, outside W; the
    # transmitter box (2.L L3, Designer L2d 4.2: loadcell.box_mass) at its centre on the base-plate top
    out.append((f"load-cell carriers x{n_scr}", n_scr * g("loadcell.carrier_mass"), _mz("bracket_anchor_a", zb), "fixed, overlay DERIVED (Designer 2.L L0 3.1; 10 web, L2d 4.2; 56 long, L6d 3.1)"))
    out.append((f"cells or fillers with end spacers x{n_scr}", n_scr * (g("loadcell.filler_mass") + g("loadcell.spacer_mass")), _mz("loadcell_a", zb), "fixed, overlay DERIVED (Designer 2.L L0 3.1; cell taken at the filler mass, L0b 1.8)"))
    zs = (feats["loadcell_seat_leg_a"]["z_min"] + feats["loadcell_seat_a"]["z_max"]) / 2 if "loadcell_seat_a" in feats else zb
    out.append((f"load-cell seats (machined L) x{n_scr}", n_scr * g("loadcell.seat_mass"), zs, "fixed, overlay DERIVED (Designer 2.L L0b 1.8)"))
    out.append((f"seat clamp sets (2 x M8, sleeves, washers) x{n_scr}", n_scr * g("loadcell.clamp_mass"), zs, "fixed, overlay DERIVED (Designer 2.L L0b 1.8)"))
    out.append(("load-cell transmitter box", g("loadcell.box_mass"), check_stack.to_shop_floor(g("base.plate_thickness") + g("loadcell.box")[1] / 2, P), "fixed, overlay ASSUMED (Designer 2.L L2d 4.2)"))
    return out


def drawn_highest(fig, spec):
    ref = {r["id"] for r in spec["features"] if r.get("reference")}
    best = None
    for gid, arts in sc.tagged(fig.axes[0]).items():
        if gid in ref:
            continue
        for a in arts:
            for poly in sc.artist_polys(a):
                for _, zz in poly:
                    if best is None or zz > best[0]:
                        best = (zz, gid)
    return best


def pose_data(P, spec, stack, figs):
    """{pose: values} for the report and for checks_s1.reported (RPT items highest_point, com_height, tip_force)."""
    g = P.get
    target = g("jig.height_target")
    half_a = min(g("icd.footprint_x"), g("icd.footprint_y")) / 2
    data = {}
    for pid, pr in stack["poses"].items():
        feats = pr["features"]
        hz, hid = drawn_highest(figs[pid], spec)
        ms = masses(P, feats)
        M = sum(m for _, m, _, _ in ms)
        W = sum(m for _, m, _, s in ms if s.startswith(W_TAG + ","))
        zc = sum(m * z for _, m, z, _ in ms) / M
        h_top = feats["top_tie_plate"]["z_max"] if "top_tie_plate" in feats else feats["frame_upper_a"]["z_max"]   # 1.5 (h) r2 (Loftsman 1.5 (e) FIX 1): the frame top is the box-ring top
        data[pid] = {"highest_drawn_z_S": hz, "highest_part": hid, "margin": target - hz, "mass_kg": M, "W_kg": W, "com_z_S": zc,
                     "frame_top_z_S": h_top, "tip_force_frame_top_N": M * G * half_a / h_top, "tip_force_at_com_N": M * G * half_a / zc,
                     "ring_bottom_z_S": feats["ring"]["z_min"], "ring_top_z_S": feats["ring"]["z_max"],
                     "items": [(n, round(m, 3), round(z, 2), s) for n, m, z, s in ms]}
    return data, half_a


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--rev", type=int, default=1)
    a = ap.parse_args(argv)
    P = Params()
    spec = load_spec(HERE / "s1_spec.yaml")
    stack = check_stack.evaluate_spec(P, spec)
    import importlib.util
    mspec = importlib.util.spec_from_file_location("s1_script", HERE / spec["script"])
    mod = importlib.util.module_from_spec(mspec)
    mspec.loader.exec_module(mod)
    figs = mod.build(P, spec, stack)
    g = P.get
    target = g("jig.height_target")
    data, half_a = pose_data(P, spec, stack, figs)
    rows = []
    for pid, d in data.items():
        rows.append(f"| {pid} | {d['highest_drawn_z_S']:.2f} ({d['highest_part']}) | {target - d['highest_drawn_z_S']:.2f} | "
                    f"{d['ring_bottom_z_S']:.2f} to {d['ring_top_z_S']:.2f} | {d['mass_kg']:.2f} | {d['W_kg']:.2f} | {d['com_z_S']:.1f} | "
                    f"{d['tip_force_at_com_N']:.0f} | {d['tip_force_frame_top_N']:.0f} |")
    f0 = stack["poses"]["load"]["features"]
    lines = ["", "## Reported values, drawn (s1_mass_report.py; no threshold, never asserted)", "",
             "| Pose | Highest drawn point z_S (part) | Margin to 2000 soft target | Ring z_S | Mass kg | W kg (moving, W_kg items) | COM z_S | Tip force at COM N | Tip force at frame top N |",
             "|---|---|---|---|---|---|---|---|---|"] + rows + [
             "",
             f"- Ring (N1): ring.position_above_tip {g('ring.position_above_tip')} mm, bottom of ring plate above the tip; ring thickness {g('ring.thickness')}.",
             f"- Anchors: jackscrew.anchor_z {g('jackscrew.anchor_z')} z_A, drawn {f0['anchor_a']['z_min']:.2f} to {f0['anchor_a']['z_max']:.2f} z_S; "
             f"top guides: jackscrew.top_guide_z {g('jackscrew.top_guide_z')} z_A, drawn {f0['guide_a']['z_min']:.2f} to {f0['guide_a']['z_max']:.2f} z_S; "
             f"screw length jackscrew.length {g('jackscrew.length')}.",
             f"- Park rule for Step 4: {spec['park_rule']['for_step4']}",
             f"- Moving mass W (s3_spec.yaml load_cases.W_kg items, 1.5 (b)): {data['load']['W_kg']:.2f} kg (steel PSRU drill {g('drill.mass')} kg; CF-PC {g('drill.mass_cfpc')} kg not summed).",
             f"- Tip force: horizontal force that tips the unbolted jig about the nearest base edge, lever {half_a:.0f} mm "
             f"(min footprint / 2, COM on the drill axis by three-fold symmetry), g {G}. Masses: overlay ASSUMED; structure DERIVED; "
             f"working densities {WORKING} ASSUMED. Receiver, collet, holder, wing nut, anchor and guide blocks omitted.",
             f"- Old reference icd.tipover_statement: {g('icd.tipover_statement')}"]
    out = output_path(f"s1_summary_r{a.rev}.md")   # wip/ (sketch_loader output rule); check_sketch.py s1 writes it first
    src = find_output(f"s1_summary_r{a.rev}.md")
    txt = src.read_text(encoding="utf-8")
    marker = "\n## Reported values, drawn"
    if marker in txt:
        txt = txt[:txt.index(marker)]
    out.write_text(txt.rstrip("\n") + "\n" + "\n".join(lines) + "\n", encoding="utf-8")
    output_path(f"s1_mass_report_r{a.rev}.json").write_text(json.dumps(data, indent=1), encoding="utf-8")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
