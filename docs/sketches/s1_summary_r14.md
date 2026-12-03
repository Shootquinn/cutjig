# S1 checks, revision r14

2026-12-02T17:59:52. Spec s1_spec.yaml (1.5 (c) red-first by The Engineer, 2026-11-30 (research/sean/cr_scratch/step1.5_engineer_redfirst.md: box tie ring rows top_tie_plate and tie_post_x (Designer P2f2 R5), screw shape text (Systems Engineer P2f2 N7)); 1.5 (b) edits for S1 r11, sign-off due (Designer part list, Loftsman placement): upper assembly under Quinn 12.1 configuration (A) (Design Note 37); history: signed (Designer, Loftsman; pose table confirmed by Sean 2026-11-25); r8 edits at 1.3 P6 under the orchestrator-named exceptions (a) to (f)); script s1_side_poses.py. Frame z_S = z_A + jig.datum_a_above_floor.

| Check | Result | Measured | Threshold | Z | B | Reason |
|---|---|---|---|---|---|---|
| K1 | pass | 0 | 0 | clean 3/3 | fired 5/5 | no literal outside [-1, 0, 0.5, 1, 2], no soft-key comparison, no figure setting (s1_side_poses.py) |
| K2 | pass | 0 | 0 | clean 3/3 | fired 10/10 | 515 spec keys resolve; 410 overlay leaves sourced, legal status, no shadow; 70 expr leaves agree within 0.05 |
| K3 | pass | 0 | 0 | clean 4/4 | fired 11/11 | 4 figure(s): one Axes, title, (mm) labels, equal aspect, grids, figsize, dpi 150; every text inside the saved image |
| K4 | pass | 0 | 0 | clean 37/37 | fired 105/105 | 49 label(s) carry their key value, each leader ends on its part, no two leaders cross; figure note names every not_drawn part |
| K5 | pass | 0 | 0 | clean 9/9 | fired 76/76 | 625 tagged artist(s) projected per kind, axis and spec projection (view normal Y) |
| K6 | pass | 0.0 | 0.05 | clean 6/6 | fired 12/12 | 283 z_rule(s) match drawn extents within 0.05 mm; check_stack imports and anchors clean |
| K7 | pass | 0 | 0 | clean 19/19 | fired 40/40 | 1375 pair test(s) clean; states ['C', 'F', 'G', 'N', 'depth-separated', 'plan-contact', 'plan-separated', 'swept:C', 'swept:F', 'swept:G', 'swept:depth-separate |
| K8 | pass | 0 | 0 | clean 24/24 | fired 131/131 | 494 predicate(s) hold, axes not inverted |
| K9 | pass | 0 | 0 | clean 6/6 | fired 9/9 | every spec row drawn, every tagged artist in the spec (71 rows) |
| S1-1 | pass | 650.0 | [534.93, 650] | clean 1/1 | fired 2/2 | drawn start tip minus end-of-capture tip 650.00 mm against [534.93, 650] |
| S1-2 | pass | 125.0 | > 0 | clean 1/1 | fired 2/2 | park tip above the highest class start by 125.00 mm |
| S1-3 | pass | {'core.length_capture': 367.34, 'core.length_install': 117.34} | >= 0 | clean 1/1 | fired 1/1 | margins over core_stop {'core.length_capture': 367.34, 'core.length_install': 117.34} |
| S1-4 | pass | 0.84 | >= 0 | clean 1/1 | fired 2/2 | nut inside travel at every pose, least margin 0.84 mm |
| S1-5a | pass | 192.34 | 25 | clean 1/1 | fired 1/1 | bore ceiling minus capture-core (core_750) top at end of capture 192.34 mm, need 25 |
| S1-5b | pass | 10.21 | 10 | clean 1/1 | fired 1/1 | 147 pairs, least certified clearance 10.21 mm |
| S1-6 | pass | 0 | 0 | clean 1/1 | fired 1/1 | 8 screw projections at r cos(theta), depth r sin(theta) |
| S1-7 | pass | 607.66 | 534.93 | clean 1/1 | fired 1/1 | capture-core (core_750) top at start minus end-of-capture tip 607.66 mm, need 534.93 (spare 72.73) |
| X1 | pass | 0 | 0 | clean 2/2 | fired 6/6 | 95 shared row(s) compared on place, z_rule, plan_poly; skipped 4: base_frame plan_poly (only in s2, s3), base_plate plan_poly (only in s2, s3, s4), keepout plac |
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

## Reported values, drawn (s1_mass_report.py; no threshold, never asserted)

| Pose | Highest drawn point z_S (part) | Margin to 2000 soft target | Ring z_S | Mass kg | W kg (moving, W_kg items) | COM z_S | Tip force at COM N | Tip force at frame top N |
|---|---|---|---|---|---|---|---|---|
| load | 2097.40 (top_tie_plate) | -97.40 | 1860.34 to 1872.34 | 170.77 | 71.33 | 1203.6 | 423 | 243 |
| start | 2097.40 (top_tie_plate) | -97.40 | 1735.34 to 1747.34 | 170.77 | 71.33 | 1146.0 | 444 | 243 |
| capture_end | 2097.40 (top_tie_plate) | -97.40 | 1085.34 to 1097.34 | 170.77 | 71.33 | 874.5 | 582 | 243 |
| park | 2097.40 (top_tie_plate) | -97.40 | 1860.34 to 1872.34 | 155.17 | 71.33 | 1270.7 | 364 | 221 |

- Ring (N1): ring.position_above_tip 840.5 mm, bottom of ring plate above the tip; ring thickness 12.
- Anchors: jackscrew.anchor_z 975.5 z_A, drawn 1035.50 to 1065.50 z_S; top guides: jackscrew.top_guide_z 1875.5 z_A, drawn 1905.50 to 1935.50 z_S; screw length jackscrew.length 900.
- Park rule for Step 4: upper.park_z = max(max_k (max(stop.height_z, collet.core_stop_z + L_k + stop.g_stop - drill.bore_ceiling_above_tip, collet.core_stop_z + L_k + c - upper.travel_max) + upper.travel_max), stop.collar_top_z + max_k L_k) + upper.load_clearance; c = start clearance above the core top (Sean, N11)
- Moving mass W (s3_spec.yaml load_cases.W_kg items, 1.5 (b)): 71.33 kg (steel PSRU drill 35.16 kg; CF-PC 26.51 kg not summed).
- Tip force: horizontal force that tips the unbolted jig about the nearest base edge, lever 304 mm (min footprint / 2, COM on the drill axis by three-fold symmetry), g 9.81. Masses: overlay ASSUMED; structure DERIVED; working densities {'rho_al_kg_m3': 2700, 'rho_steel_kg_m3': 7850, 'column_wall_mm': 4} ASSUMED. Receiver, collet, holder, wing nut, anchor and guide blocks omitted.
- Old reference icd.tipover_statement: unbolted tip force 158 N at COM (0.69 m), 68 N at column top; bolt-down required with cutter above z = 400 mm
