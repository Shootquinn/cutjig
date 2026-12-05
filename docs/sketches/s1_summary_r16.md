# S1 checks, revision r16

2026-12-05T00:20:30. Spec s1_spec.yaml (1.5 (c) red-first by The Engineer, 2026-11-30 (research/sean/cr_scratch/step1.5_engineer_redfirst.md: box tie ring rows top_tie_plate and tie_post_x (Designer P2f2 R5), screw shape text (Systems Engineer P2f2 N7)); 1.5 (b) edits for S1 r11, sign-off due (Designer part list, Loftsman placement): upper assembly under Quinn 12.1 configuration (A) (Design Note 37); history: signed (Designer, Loftsman; pose table confirmed by Sean 2026-11-25); r8 edits at 1.3 P6 under the orchestrator-named exceptions (a) to (f)); script s1_side_poses.py. Frame z_S = z_A + jig.datum_a_above_floor.

| Check | Result | Measured | Threshold | Z | B | Reason |
|---|---|---|---|---|---|---|
| K1 | pass | 0 | 0 | clean 3/3 | fired 5/5 | no literal outside [-1, 0, 0.5, 1, 2], no soft-key comparison, no figure setting (s1_side_poses.py) |
| K2 | pass | 0 | 0 | clean 3/3 | fired 11/11 | 853 spec keys resolve; 609 overlay leaves sourced, legal status, no shadow; 91 expr leaves agree within 0.05 |
| K3 | pass | 0 | 0 | clean 4/4 | fired 11/11 | 4 figure(s): one Axes, title, (mm) labels, equal aspect, grids, figsize, dpi 150; every text inside the saved image |
| K4 | pass | 0 | 0 | clean 37/37 | fired 105/105 | 40 label(s) carry their key value, each leader ends on its part, no two leaders cross; figure note names every not_drawn part |
| K5 | pass | 0 | 0 | clean 9/9 | fired 76/76 | 883 tagged artist(s) projected per kind, axis and spec projection (view normal Y) |
| K6 | pass | 0.0 | 0.05 | clean 6/6 | fired 12/12 | 431 z_rule(s) match drawn extents within 0.05 mm; check_stack imports and anchors clean |
| K7 | pass | 0 | 0 | clean 19/19 | fired 40/40 | 2067 pair test(s) clean; states ['C', 'F', 'G', 'N', 'depth-separated', 'plan-contact', 'plan-separated', 'swept:C', 'swept:F', 'swept:G', 'swept:depth-separate |
| K8 | pass | 0 | 0 | clean 24/24 | fired 131/131 | 666 predicate(s) hold, axes not inverted |
| K9 | pass | 0 | 0 | clean 6/6 | fired 9/9 | every spec row drawn, every tagged artist in the spec (108 rows) |
| S1-1 | pass | 650.0 | [534.93, 650] | clean 1/1 | fired 2/2 | drawn start tip minus end-of-capture tip 650.00 mm against [534.93, 650] |
| S1-2 | pass | 125.0 | > 0 | clean 1/1 | fired 2/2 | park tip above the highest class start by 125.00 mm |
| S1-3 | pass | {'core.length_capture': 367.34, 'core.length_install': 117.34} | >= 0 | clean 1/1 | fired 1/1 | margins over core_stop {'core.length_capture': 367.34, 'core.length_install': 117.34} |
| S1-4 | pass | 0.84 | >= 0 | clean 1/1 | fired 2/2 | nut inside travel at every pose, least margin 0.84 mm |
| S1-5a | pass | 192.34 | 25 | clean 1/1 | fired 1/1 | bore ceiling minus capture-core (core_750) top at end of capture 192.34 mm, need 25 |
| S1-5b | pass | 10.21 | 10 | clean 1/1 | fired 1/1 | 147 pairs, least certified clearance 10.21 mm |
| S1-6 | pass | 0 | 0 | clean 1/1 | fired 1/1 | 8 screw projections at r cos(theta), depth r sin(theta) |
| S1-7 | pass | 607.66 | 534.93 | clean 1/1 | fired 1/1 | capture-core (core_750) top at start minus end-of-capture tip 607.66 mm, need 534.93 (spare 72.73) |
| S1-8 | pass | 0.0 | 0.05 | not run at 1.0 (Z fixture from the signed spec, 1.1) | not run at 1.0 (B fixture from the signed spec, 1.1) | 3 pad tops in capture_end, drawn spread 0.000 mm within descent.pad_coplanar_tol 0.05 |
| X1 | pass | 0 | 0 | clean 2/2 | fired 6/6 | 137 shared row(s) compared on place, z_rule, plan_poly; skipped 5: base_frame plan_poly (only in s2, s3), base_plate plan_poly (only in s2, s3, s4), foot_plate_ |
| RPT | pass | 0 | 0 | clean 3/3 | fired 6/6 | 8 reported item(s) declared, every one has a value |

| Check | Cause of red |
|---|---|

Reported (no threshold):
- Park tip 959.84 z_A (entry plane collar_top); highest class start 834.84 z_A; lift stroke 775.00 mm; S1-3 load plane core_stop
- Q9 0.5 m only: park 959.84 z_A, stroke 775.00 mm, L L_min 885.00, at anchor_z 885.84
  - 0.5 m only, park: 959.84 for 0 <= c <= 117.34; 842.50 + c for c >= 117.34
  - 0.5 m only, lowest stop: 184.84 for 0 <= c <= 292.34; c - 107.50 for c >= 292.34
  - 0.5 m only, lift stroke: 775.00 for 0 <= c <= 117.34; 657.66 + c for 117.34 <= c <= 292.34; 950.00 for c >= 292.34
  - 0.5 m only, L L_min: 885.00 for 0 <= c <= 117.34; 767.66 + c for 117.34 <= c <= 292.34; 1060.00 for c >= 292.34
  - 0.5 m only, L at anchor_z: 885.84 for 0 <= c <= 117.34; 768.50 + c for c >= 117.34
  - 0.5 m only, stop core.length_capture: 184.84 for 0 <= c <= 292.34; c - 107.50 for c >= 292.34
  - 0.5 m only, stop core.length_install: 184.84 for 0 <= c <= 42.34; 142.50 + c for c >= 42.34
  - 0.5 m only, start core.length_capture: 834.84 for 0 <= c <= 292.34; 542.50 + c for c >= 292.34
  - 0.5 m only, start core.length_install: 834.84 for 0 <= c <= 42.34; 792.50 + c for c >= 42.34
  - 0.5 m only, start_minus_core_top core.length_capture: 292.34 for 0 <= c <= 292.34; c for c >= 292.34
  - 0.5 m only, start_minus_core_top core.length_install: 42.34 for 0 <= c <= 42.34; c for c >= 42.34
- Q9 0.5 and 0.75 m: park 959.84 z_A, stroke 775.00 mm, L L_min 885.00, at anchor_z 885.84
  - 0.5 and 0.75 m, park: 959.84 for 0 <= c <= 117.34; 842.50 + c for c >= 117.34
  - 0.5 and 0.75 m, lowest stop: 184.84 for 0 <= c <= 292.34; c - 107.50 for c >= 292.34
  - 0.5 and 0.75 m, lift stroke: 775.00 for 0 <= c <= 117.34; 657.66 + c for 117.34 <= c <= 292.34; 950.00 for c >= 292.34
  - 0.5 and 0.75 m, L L_min: 885.00 for 0 <= c <= 117.34; 767.66 + c for 117.34 <= c <= 292.34; 1060.00 for c >= 292.34
  - 0.5 and 0.75 m, L at anchor_z: 885.84 for 0 <= c <= 117.34; 768.50 + c for c >= 117.34
  - 0.5 and 0.75 m, stop core.length_capture: 184.84 for 0 <= c <= 292.34; c - 107.50 for c >= 292.34
  - 0.5 and 0.75 m, stop core.length_install: 184.84 for 0 <= c <= 42.34; 142.50 + c for c >= 42.34
  - 0.5 and 0.75 m, start core.length_capture: 834.84 for 0 <= c <= 292.34; 542.50 + c for c >= 292.34
  - 0.5 and 0.75 m, start core.length_install: 834.84 for 0 <= c <= 42.34; 792.50 + c for c >= 42.34
  - 0.5 and 0.75 m, start_minus_core_top core.length_capture: 292.34 for 0 <= c <= 292.34; c for c >= 292.34
  - 0.5 and 0.75 m, start_minus_core_top core.length_install: 42.34 for 0 <= c <= 42.34; c for c >= 42.34
- Q9 plus 1 m: park 1209.84 z_A, stroke 1025.00 mm, L L_min 1135.00, at anchor_z 1135.84
  - plus 1 m, park: 1209.84 for 0 <= c <= 117.34; 1092.50 + c for c >= 117.34
  - plus 1 m, lowest stop: 184.84 for 0 <= c <= 292.34; c - 107.50 for c >= 292.34
  - plus 1 m, lift stroke: 1025.00 for 0 <= c <= 117.34; 907.66 + c for 117.34 <= c <= 292.34; 1200.00 for c >= 292.34
  - plus 1 m, L L_min: 1135.00 for 0 <= c <= 117.34; 1017.66 + c for 117.34 <= c <= 292.34; 1310.00 for c >= 292.34
  - plus 1 m, L at anchor_z: 1135.84 for 0 <= c <= 117.34; 1018.50 + c for c >= 117.34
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

## Reported values, drawn (s1_side_poses.py r16; no threshold, never asserted)

| Quantity | Value | Basis |
|---|---|---|
| highest_point | load 2097.40 z_S (top_tie_plate), margin -97.40; start 2097.40 z_S (top_tie_plate), margin -97.40; capture_end 2097.40 z_S (top_tie_plate), margin -97.40; park 2097.40 z_S (top_tie_plate), margin -97.40 | drawn extents over parts per pose, reference rows out; soft target jig.height_target 2000 |
| ring_position | ring underside 840.5 above the tip, thickness 12; load 1800.34 to 1812.34 z_A; start 1675.34 to 1687.34 z_A; capture_end 1025.34 to 1037.34 z_A; park 1800.34 to 1812.34 z_A | ring.position_above_tip, ring.thickness; check_stack pose vars ring_bottom, ring_top |
| anchor_guide_heights | anchor block 975.5 to 1005.5 z_A, top-guide block 1845.5 to 1875.5 z_A, bearing lines 990.5 and 1860.5 z_A, L_t 870.00; S1-4 least margin 0.84 | jackscrew.anchor_z, anchor_allowance, top_guide_z, guide_allowance, anchor_bearing_z, guide_bearing_z; S1-4 on the drawing |
| park_rule | upper.park_z = max(max_k (max(stop.height_z, collet.core_stop_z + L_k + stop.g_stop - drill.bore_ceiling_above_tip, collet.core_stop_z + L_k + c - upper.travel_max) + upper.travel_max), stop.collar_top_z + max_k L_k) + upper.load_clearance; c = start clearance above the core top (Sean, N11); park 959.84 z_A; by plane and core length {'core_stop': {'core.length_capture': 884.84, 'core.length_install': 884.84, 'core.length_optional': '1092.50 + c for c >= 0'}, 'collar_top': {'core.length_capture': 959.84, 'core.length_install': 959.84, 'core.length_optional': 1209.84}}; c validity {'lowest stop': 292.34000000000003, 'park': 117.34000000000003, 'start max': 42.34} | spec park_rule; check_stack.reported |
| lift_stroke_q9 | 0.5 m only: 775.0 (775.00 for 0 <= c <= 117.34; 657.66 + c for 117.34 <= c <= 292.34; 950.00 for c >= 292.34); 0.5 and 0.75 m: 775.0 (775.00 for 0 <= c <= 117.34; 657.66 + c for 117.34 <= c <= 292.34; 950.00 for c >= 292.34); plus 1 m: 1025.0 (1025.00 for 0 <= c <= 117.34; 907.66 + c for 117.34 <= c <= 292.34; 1200.00 for c >= 292.34) | check_stack.reported q9_options lift_stroke, symbol_terms |
| screw_length_q9 | 0.5 m only: L_min 885.0, at anchor_z 885.8400000000001; 0.5 and 0.75 m: L_min 885.0, at anchor_z 885.8400000000001; plus 1 m: L_min 1135.0, at anchor_z 1135.8400000000001; drawn jackscrew.length 900; DN23 800 to 900 | check_stack.reported q9_options L (spec screw_length) |
| com_height | load 1190.0 z_S (mass 195.29 kg, W 82.51 kg); start 1132.5 z_S (mass 195.29 kg, W 82.51 kg); capture_end 857.9 z_S (mass 195.29 kg, W 82.51 kg); park 1246.8 z_S (mass 179.69 kg, W 82.51 kg) | s1_mass_report.pose_data: overlay masses ASSUMED, structure DERIVED |
| tip_force | load 278 N at the frame top 2097.40 z_S, 489 N at the CoM; start 278 N at the frame top 2097.40 z_S, 514 N at the CoM; capture_end 278 N at the frame top 2097.40 z_S, 679 N at the CoM; park 256 N at the frame top 2097.40 z_S, 430 N at the CoM | s1_mass_report.pose_data: lever 304 (min footprint / 2), g 9.81; icd.tipover_statement is the old reference |

## Reported items (spec reported_items; RPT)

| ID | Item | Value | Basis | Tag |
|---|---|---|---|---|
| highest_point | Highest point at each pose and its margin to the 2000 mm soft target (jig.height_target), parts only, reference rows excluded (LF1.2-5) | load 2097.40 z_S (top_tie_plate), margin -97.40; start 2097.40 z_S (top_tie_plate), margin -97.40; capture_end 2097.40 z_S (top_tie_plate), margin -97.40; park 2097.40 z_S (top_tie_plate), margin -97.40 | drawn extents over parts per pose, reference rows out; soft target jig.height_target 2000 | MEASURED |
| ring_position | Ring position along the drill (N1): ring underside above the cutter tip, and ring underside and top per pose | ring underside 840.5 above the tip, thickness 12; load 1800.34 to 1812.34 z_A; start 1675.34 to 1687.34 z_A; capture_end 1025.34 to 1037.34 z_A; park 1800.34 to 1812.34 z_A | ring.position_above_tip, ring.thickness; check_stack pose vars ring_bottom, ring_top | DERIVED |
| anchor_guide_heights | Anchor and top-guide heights the ring position sets: anchor block, top-guide block, bearing lines and span L_t, with the S1-4 least margin | anchor block 975.5 to 1005.5 z_A, top-guide block 1845.5 to 1875.5 z_A, bearing lines 990.5 and 1860.5 z_A, L_t 870.00; S1-4 least margin 0.84 | jackscrew.anchor_z, anchor_allowance, top_guide_z, guide_allowance, anchor_bearing_z, guide_bearing_z; S1-4 on the drawing | DERIVED / MEASURED |
| park_rule | Re-derived park rule as an expression for Step 4, with the park tip by plane and core length and the symbol c validity ranges (N11) | upper.park_z = max(max_k (max(stop.height_z, collet.core_stop_z + L_k + stop.g_stop - drill.bore_ceiling_above_tip, collet.core_stop_z + L_k + c - upper.travel_max) + upper.travel_max), stop.collar_top_z + max_k L_k) + upper.load_clearance; c = start clearance above the core top (Sean, N11); park 959.84 z_A; by plane and core length {'core_stop': {'core.length_capture': 884.84, 'core.length_install': 884.84, 'core.length_optional': '1092.50 + c for c >= 0'}, 'collar_top': {'core.length_capture': 959.84, 'core.length_install': 959.84, 'core.length_optional': 1209.84}}; c validity {'lowest stop': 292.34000000000003, 'park': 117.34000000000003, 'start max': 42.34} | spec park_rule; check_stack.reported | DERIVED |
| lift_stroke_q9 | Lift stroke per Q9 option (0.5 m only; 0.5 and 0.75 m; plus 1 m), with the c terms | 0.5 m only: 775.0 (775.00 for 0 <= c <= 117.34; 657.66 + c for 117.34 <= c <= 292.34; 950.00 for c >= 292.34); 0.5 and 0.75 m: 775.0 (775.00 for 0 <= c <= 117.34; 657.66 + c for 117.34 <= c <= 292.34; 950.00 for c >= 292.34); plus 1 m: 1025.0 (1025.00 for 0 <= c <= 117.34; 907.66 + c for 117.34 <= c <= 292.34; 1200.00 for c >= 292.34) | check_stack.reported q9_options lift_stroke, symbol_terms | DERIVED |
| screw_length_q9 | Screw length L_min and L at the drawn anchor per Q9 option (detail 1.3 expression), against the drawn jackscrew.length 900 and DN23 800 to 900 | 0.5 m only: L_min 885.0, at anchor_z 885.8400000000001; 0.5 and 0.75 m: L_min 885.0, at anchor_z 885.8400000000001; plus 1 m: L_min 1135.0, at anchor_z 1135.8400000000001; drawn jackscrew.length 900; DN23 800 to 900 | check_stack.reported q9_options L (spec screw_length) | DERIVED |
| com_height | Centre-of-mass height per pose (overlay masses, ASSUMED) | load 1190.0 z_S (mass 195.29 kg, W 82.51 kg); start 1132.5 z_S (mass 195.29 kg, W 82.51 kg); capture_end 857.9 z_S (mass 195.29 kg, W 82.51 kg); park 1246.8 z_S (mass 179.69 kg, W 82.51 kg) | s1_mass_report.pose_data: overlay masses ASSUMED, structure DERIVED | DERIVED |
| tip_force | Unbolted tip force at the frame top and at the CoM height per pose (icd.tipover_statement is the old-design reference) | load 278 N at the frame top 2097.40 z_S, 489 N at the CoM; start 278 N at the frame top 2097.40 z_S, 514 N at the CoM; capture_end 278 N at the frame top 2097.40 z_S, 679 N at the CoM; park 256 N at the frame top 2097.40 z_S, 430 N at the CoM | s1_mass_report.pose_data: lever 304 (min footprint / 2), g 9.81; icd.tipover_statement is the old reference | DERIVED |

Files: params.yaml 9469288a75c2, proposed_params.yaml 557fdc7c3c24
