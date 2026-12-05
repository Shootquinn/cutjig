# S2 checks, revision r16

2026-12-05T00:27:50. Spec s2_spec.yaml (1.5 (c) red-first by The Engineer, 2026-11-30 (research/sean/cr_scratch/step1.5_engineer_redfirst.md: box tie ring rows top_tie_plate and tie_post_x (Designer P2f2 R5)); 1.5 (b) edits for S2 r12, sign-off due (Designer part list, Loftsman placement): lobed ring, support boxes, both pinion sets, NEMA 17s, bevels, stabilizer ring, rails on tied members, descent pad at theta 176 (Design Note 37 addendum after P2r); history: signed (Designer, Loftsman 1.2 (b), with re-check sections; step1.2_designer_spec_signoff.md, step1.2_loftsman_spec_signoff.md); 1.2 (c) gear section field added for the plan annulus (signed at (c) by the Loftsman, Designer, Topologist and Software Engineer after P5f); 1.2 (h) r2 edits (gear ticks and shape text, label_theta, reference rows, F6 label text, pinion|gear_hub G 3, S2-5b over moves: true) re-checked by the Loftsman and the Topologist; r3 edits (tick toe pinion.r_toe 96.54 per Design Notes 29, plan_style: stand_in on the ties) signed by the Designer (sign-off r3); r4 edits (outline_matches on base_plate, stand_in_owner on the ties, label_side left on descent_stop) signed by the Designer (sign-off r4); r5 edit (label_theta 150 on descent_stop, Designer sign-off r4 FIX D4-1; step1.2_engineer_revision_r5.md); 1.3 P1Rf: reported_items (Designer P1Rd section 5) and label suffixes on drill_head and descent_stop (Designer P1Rd FIX D2)); script s2_plan.py. Frame z_S = z_A + jig.datum_a_above_floor.

| Check | Result | Measured | Threshold | Z | B | Reason |
|---|---|---|---|---|---|---|
| K1 | pass | 0 | 0 | clean 3/3 | fired 5/5 | no literal outside [-1, 0, 0.5, 1, 2], no soft-key comparison, no figure setting (s2_plan.py) |
| K2 | pass | 0 | 0 | clean 3/3 | fired 11/11 | 999 spec keys resolve; 609 overlay leaves sourced, legal status, no shadow; 91 expr leaves agree within 0.05 |
| K3 | pass | 0 | 0 | clean 4/4 | fired 11/11 | 1 figure(s): one Axes, title, (mm) labels, equal aspect, grids, figsize, dpi 150; every text inside the saved image |
| K4 | pass | 0 | 0 | clean 37/37 | fired 105/105 | 13 label(s) carry their key value, each leader ends on its part, no two leaders cross; figure note names every not_drawn part |
| K5 | pass | 0 | 0 | clean 9/9 | fired 76/76 | 288 tagged artist(s) projected per kind, axis and spec projection (view normal Z) |
| K6 | pass | 0.0 | 0.05 | clean 6/6 | fired 12/12 | 130 plan centre(s) on the spec within 0.05 mm (z not drawn in plan); check_stack imports and anchors clean |
| K7 | pass | 0 | 0 | clean 19/19 | fired 40/40 | 2748 plan pair test(s) clean over 4 pose(s); states ['G', 'N', 'plan-contact', 'swept:F', 'swept:G', 'swept:z-separated', 'swept:z-touch', 'undeclared:C', 'unde |
| K8 | pass | 0 | 0 | clean 24/24 | fired 131/131 | 439 predicate(s) hold, axes not inverted |
| K9 | pass | 0 | 0 | clean 6/6 | fired 9/9 | every spec row drawn, every tagged artist in the spec (131 rows) |
| S2-1 | pass | 0.0 | 0.1 | clean 1/1 | fired 1/1 | screws [30.0, 150.0, 270.0], pinions [90.0, 210.0, 330.0], phase 60 within 0.000 |
| S2-2 | pass | 97.8 | 10 | clean 1/1 | fired 1/1 | least margin 97.80 mm over g_min 10 |
| S2-3 | pass | 0.0005 | 0.05 | clean 1/1 | fired 2/2 | pitch points {'pinion_a': 168.0, 'pinion_b': 168.0, 'pinion_c': 168.0, 'iris_pinion_a': 168.0, 'iris_pinion_b': 168.0, 'iris_pinion_c': 168.0} at the gear pitch |
| S2-4 | pass | 0.0 | 0.05 | clean 1/1 | fired 1/1 | 4 centres within 0.000 mm |
| S2-5a | pass | 23.359 | F | clean 1/1 | fired 1/1 | 52 fixed parts clear of the sector, least 23.36 mm |
| S2-5b | pass | 19.84 | 10 | clean 1/1 | fired 3/3 | 21 moving parts in the sector, least 19.84 mm above the hand band (drill_head) |
| S2-6 | pass | 0 | 0 | clean 1/1 | fired 2/2 | 3 members seated |
| S2-7 | pass | None | 0.1 | not run at 1.0 (Z fixture from the signed spec, 1.1) | not run at 1.0 (B fixture from the signed spec, 1.1) | 3 pads at descent_stop_b 4, descent_stop 176, descent_stop_c 296 on the rule and drawn there; axis inside the pad triangle |
| S2-8 | pass | 0 | 0 | not run at 1.0 (Z fixture from the signed spec, 1.1) | not run at 1.0 (B fixture from the signed spec, 1.1) | 36 M6 access columns clear at load (fixed end below the shelf, free end above the foot; hole /t/ 39.5, 47, 54.5: centre line and the pair loadcell.hole_across a |
| S2-10 | pass | 10.0 | F | not run at 1.0 (Z fixture from the signed spec, 1.1) | not run at 1.0 (B fixture from the signed spec, 1.1) | loadcell_box on the plate, 20.00 mm from the nearest through feature, 10.00 mm from the tray outline; rows in the tray band clear of the outline less the hole |
| S2-11 | pass | 2.0 | F | not run at 1.0 (Z fixture from the signed spec, 1.1) | not run at 1.0 (B fixture from the signed spec, 1.1) | F1 to F13 hold: free end inner under the foot, fixed end outer on the shelf, flex gaps 6.00 / 6.00 (min 2), free length 66; flex box clear at every pose, least  |
| X1 | pass | 0 | 0 | clean 2/2 | fired 6/6 | 137 shared row(s) compared on place, z_rule, plan_poly; skipped 5: base_frame plan_poly (only in s2, s3), base_plate plan_poly (only in s2, s3, s4), foot_plate_ |
| RPT | pass | 0 | 0 | clean 3/3 | fired 6/6 | 12 reported item(s) declared, every one has a value |

| Check | Cause of red |
|---|---|

Reported (no threshold):
- Park tip 959.84 z_A (entry plane collar_top); highest class start 834.84 z_A; lift stroke 775.00 mm; S1-3 load plane core_stop
- Q9 0.5 m only: park 959.84 z_A, stroke 775.00 mm, L 
  - 0.5 m only, park: 959.84 for 0 <= c <= 117.34; 842.50 + c for c >= 117.34
  - 0.5 m only, lowest stop: 184.84 for 0 <= c <= 292.34; c - 107.50 for c >= 292.34
  - 0.5 m only, lift stroke: 775.00 for 0 <= c <= 117.34; 657.66 + c for 117.34 <= c <= 292.34; 950.00 for c >= 292.34
  - 0.5 m only, stop core.length_capture: 184.84 for 0 <= c <= 292.34; c - 107.50 for c >= 292.34
  - 0.5 m only, stop core.length_install: 184.84 for 0 <= c <= 42.34; 142.50 + c for c >= 42.34
  - 0.5 m only, start core.length_capture: 834.84 for 0 <= c <= 292.34; 542.50 + c for c >= 292.34
  - 0.5 m only, start core.length_install: 834.84 for 0 <= c <= 42.34; 792.50 + c for c >= 42.34
  - 0.5 m only, start_minus_core_top core.length_capture: 292.34 for 0 <= c <= 292.34; c for c >= 292.34
  - 0.5 m only, start_minus_core_top core.length_install: 42.34 for 0 <= c <= 42.34; c for c >= 42.34
- Q9 0.5 and 0.75 m: park 959.84 z_A, stroke 775.00 mm, L 
  - 0.5 and 0.75 m, park: 959.84 for 0 <= c <= 117.34; 842.50 + c for c >= 117.34
  - 0.5 and 0.75 m, lowest stop: 184.84 for 0 <= c <= 292.34; c - 107.50 for c >= 292.34
  - 0.5 and 0.75 m, lift stroke: 775.00 for 0 <= c <= 117.34; 657.66 + c for 117.34 <= c <= 292.34; 950.00 for c >= 292.34
  - 0.5 and 0.75 m, stop core.length_capture: 184.84 for 0 <= c <= 292.34; c - 107.50 for c >= 292.34
  - 0.5 and 0.75 m, stop core.length_install: 184.84 for 0 <= c <= 42.34; 142.50 + c for c >= 42.34
  - 0.5 and 0.75 m, start core.length_capture: 834.84 for 0 <= c <= 292.34; 542.50 + c for c >= 292.34
  - 0.5 and 0.75 m, start core.length_install: 834.84 for 0 <= c <= 42.34; 792.50 + c for c >= 42.34
  - 0.5 and 0.75 m, start_minus_core_top core.length_capture: 292.34 for 0 <= c <= 292.34; c for c >= 292.34
  - 0.5 and 0.75 m, start_minus_core_top core.length_install: 42.34 for 0 <= c <= 42.34; c for c >= 42.34
- Q9 plus 1 m: park 1209.84 z_A, stroke 1025.00 mm, L 
  - plus 1 m, park: 1209.84 for 0 <= c <= 117.34; 1092.50 + c for c >= 117.34
  - plus 1 m, lowest stop: 184.84 for 0 <= c <= 292.34; c - 107.50 for c >= 292.34
  - plus 1 m, lift stroke: 1025.00 for 0 <= c <= 117.34; 907.66 + c for 117.34 <= c <= 292.34; 1200.00 for c >= 292.34
  - plus 1 m, stop core.length_capture: 184.84 for 0 <= c <= 292.34; c - 107.50 for c >= 292.34
  - plus 1 m, stop core.length_install: 184.84 for 0 <= c <= 42.34; 142.50 + c for c >= 42.34
  - plus 1 m, stop core.length_optional: 392.50 + c for c >= 0
  - plus 1 m, start core.length_capture: 834.84 for 0 <= c <= 292.34; 542.50 + c for c >= 292.34
  - plus 1 m, start core.length_install: 834.84 for 0 <= c <= 42.34; 792.50 + c for c >= 42.34
  - plus 1 m, start core.length_optional: 1042.50 + c for c >= 0
  - plus 1 m, start_minus_core_top core.length_capture: 292.34 for 0 <= c <= 292.34; c for c >= 292.34
  - plus 1 m, start_minus_core_top core.length_install: 42.34 for 0 <= c <= 42.34; c for c >= 42.34
  - plus 1 m, start_minus_core_top core.length_optional: c for c >= 0
- Collar top recomputed 159.84 z_A against params stop.collar_top_z 159.84
- Park tip z_A by plane and core length: core_stop: length_capture 884.84, length_install 884.84, length_optional 1092.50 + c for c >= 0; collar_top: length_capture 959.84, length_install 959.84, length_optional 1209.84
- Start tip minus capture-core top (core.length_install) on the core stop: 42.34 mm (end tip + drill_advance_500core = 719.77 z_A; core top 792.50 z_A)
- load: highest point 2097.40 z_S, margin to the 2000 mm soft target -97.40 mm (spec values, not drawn)
- start: highest point 2097.40 z_S, margin to the 2000 mm soft target -97.40 mm (spec values, not drawn)
- capture_end: highest point 2097.40 z_S, margin to the 2000 mm soft target -97.40 mm (spec values, not drawn)
- park: highest point 2097.40 z_S, margin to the 2000 mm soft target -97.40 mm (spec values, not drawn)

## Reported values, drawn (s2_plan.py r16; no threshold, never asserted)

| Quantity | Value | Basis |
|---|---|---|
| Outline extents, every drawn part (reference rows excluded: keepout, collet_axis, operator_sector, sightline_f6) | x -322.00 to 322.00, y -310.00 to 348.33 | MEASURED (drawn pieces) |
| Outline extents, parts above the plate | x -310.09 to 310.09, y -310.00 to 348.33 | MEASURED (drawn pieces) |
| Highest point over parts, load | 2097.40 z_S (top_tie_plate) | MEASURED (check_stack) |
| Highest point over parts, start | 2097.40 z_S (top_tie_plate) | MEASURED (check_stack) |
| Highest point over parts, capture_end | 2097.40 z_S (top_tie_plate) | MEASURED (check_stack) |
| Highest point over parts, park | 2097.40 z_S (top_tie_plate) | MEASURED (check_stack) |
| Tight spot: drill pinion toe to the back cap OD; pinion to its support box (plan) | 19.72; 1.50 | MEASURED; circumscribed outline (pinion radial footprint) against the cap circle and the support-box footprint |
| Tight spot: lift motors to the sector edge | 23.36 (bound) / 27.34 (drawn square) | MEASURED: circumscribed outline (S2-5a) / drawn pieces |
| S2-5b strike list at load (z_S band; margin over the hand-band top 940 z_A) | drill_head 1019.84 to 1089.84 (19.84); drill_tube 1089.84 to 1819.84 (89.84); stabilizer_ring 1098.34 to 1118.34 (98.34); hanger_90_150 1138.34 to 1860.34 (138.34); hanger_90_30 1138.34 to 1860.34 (138.34); back_cap 1819.84 to 1948.34 (819.84); park_pin_lug 1820.34 to 1860.34 (820.34); ring 1860.34 to 1872.34 (860.34); ring_lobe_c 1860.34 to 1872.34 (860.34); gear_guard_1 1872.34 to 1992.34 (872.34); gear_guard_3 1872.34 to 1992.34 (872.34); support_box_c 1872.34 to 2032.40 (872.34); hood_23c 1883.24 to 1949.44 (883.24); pinion_c 1883.35 to 1949.34 (883.35); motor23_c 1887.74 to 1944.94 (887.74); motor_shaft_c 1912.34 to 1920.34 (912.34); drill_bevel 1937.84 to 1948.34 (937.84); drill_flange 1944.34 to 1960.34 (944.34); iris_bevel 1964.25 to 1986.75 (964.25); iris_pinion_c 1975.26 to 2041.25 (975.26); motor17_c 1987.10 to 2029.40 (987.10) | MEASURED (check_stack) |

## Reported items (spec reported_items; RPT)

| ID | Item | Value | Basis | Tag |
|---|---|---|---|---|
| outline_extents_all | Outline extents, every drawn part, reference rows excluded, against the 644 x 608 footprint (open, not asserted) | x -322.00 to 322.00, y -310.00 to 348.33 | MEASURED (drawn pieces) | MEASURED |
| outline_extents_above_plate | Outline extents, parts above the plate | x -310.09 to 310.09, y -310.00 to 348.33 | MEASURED (drawn pieces) | MEASURED |
| members_to_plate_edge | Members against the plate edge: members a, b x extent against 322; member c against the plate y edge 304 | a, b 43.73 inside the x edge 322; c 0.00 to the plate y edge -304 | drawn pieces of frame_upper_a/b/c against the plate edges (icd.footprint_x, icd.footprint_y) | MEASURED |
| tip_force_footprint | Footprint against the S1 unbolted tip force (bolt-down or footprint goes to the Step 2 row, R1) | 489 / 514 / 679 / 430 N (load, start, capture_end, park) over lever 304 | s1_mass_report_r16.json tip_force_at_com_N (latest accepted S1 report); lever icd.footprint_y / 2 | DERIVED |
| cutter_overhang | Cutter overhang of the keep-out: drill.head_od / 2 - icd.keepout_radius (S2-a; Step 4 ICD row icd.keepout_radius) | 2.70 | drill.head_od / 2 - icd.keepout_radius (drill.head_od ASSUMED, Q2) | DERIVED |
| f6_eye_limits | F6 eye limits at r 400: eye height below which the ring rim hides the cut at capture_end, to the axis and to the cutter rim | stabilizer ring: 0.44 m (axis), 0.57 m (cutter rim) z_S; ring rim: 1.71 m (axis), 2.10 m (cutter rim) z_S | line from the cut at capture_end (drill_head z_min; r 0 or drill.head_od / 2) through the stabilizer ring rim (stabilizer.ring_od / 2, its z_min) and the ring rim (ring.r_base, ring z_min) to r = operator.watch_r (check_stack, z_S); the lower limit governs (sightline_f6: the stabilizer ring) | DERIVED |
| s2_5b_strike_list | S2-5b overhead strike list in the sector at load, z_S bands, with margin over the hand-band top | drill_head 1019.84 to 1089.84 (19.84); drill_tube 1089.84 to 1819.84 (89.84); stabilizer_ring 1098.34 to 1118.34 (98.34); hanger_90_150 1138.34 to 1860.34 (138.34); hanger_90_30 1138.34 to 1860.34 (138.34); back_cap 1819.84 to 1948.34 (819.84); park_pin_lug 1820.34 to 1860.34 (820.34); ring 1860.34 to 1872.34 (860.34); ring_lobe_c 1860.34 to 1872.34 (860.34); gear_guard_1 1872.34 to 1992.34 (872.34); gear_guard_3 1872.34 to 1992.34 (872.34); support_box_c 1872.34 to 2032.40 (872.34); hood_23c 1883.24 to 1949.44 (883.24); pinion_c 1883.35 to 1949.34 (883.35); motor23_c 1887.74 to 1944.94 (887.74); motor_shaft_c 1912.34 to 1920.34 (912.34); drill_bevel 1937.84 to 1948.34 (937.84); drill_flange 1944.34 to 1960.34 (944.34); iris_bevel 1964.25 to 1986.75 (964.25); iris_pinion_c 1975.26 to 2041.25 (975.26); motor17_c 1987.10 to 2029.40 (987.10) | MEASURED (check_stack) | MEASURED |
| tight_rim_to_rod | Tight spot: ring ears and carriages to the rails and members (rails on tied members, Design Note 37 B2) | 4.30 | plan outlines ring_ear_a/_b/_c and carriage_a/_b/_c against rail and frame_upper of the same set (carriage on its rail excluded), the K7 plan measure | MEASURED |
| tight_rim_to_member | Tight spot: ring rim to member inner face | 14.00 | plan outlines ring and frame_upper_a/b/c, the K7 plan measure | MEASURED |
| tight_liftmotor_sector | Tight spot: lift motors to the sector edge, bound (circumscribed) and drawn square | 23.36 (bound) / 27.34 (drawn square) | circumscribed outline (S2-5a) / drawn pieces | MEASURED |
| tight_pinion_toe_hub | Tight spot: drill pinion toe to the back cap OD (19.72, handoff H3) and pinion hub to the inner bushing flange (thrust face) | toe to cap OD 19.72; pinion to support box 1.50 | circumscribed outline (pinion radial footprint) against back_cap and support_box_a/_b/_c (plan); the hub-to-bushing thrust face is an S6 section contact | MEASURED |
| highest_point_parts | Highest point over parts at each pose, reference rows excluded (LF1.2-5) | load 2097.40 z_S (top_tie_plate); start 2097.40 z_S (top_tie_plate); capture_end 2097.40 z_S (top_tie_plate); park 2097.40 z_S (top_tie_plate) | check_stack, reference rows excluded (LF1.2-5) | MEASURED |

Files: params.yaml 9469288a75c2, proposed_params.yaml 557fdc7c3c24
