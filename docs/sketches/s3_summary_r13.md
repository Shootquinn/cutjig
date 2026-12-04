# S3 checks, revision r13

2026-12-04T02:46:47. Spec s3_spec.yaml (1.5 (c) red-first by The Engineer, 2026-11-30 (research/sean/cr_scratch/step1.5_engineer_redfirst.md: hold callout and F_stall header text, Systems Engineer P2f2 N7); 1.5 P2f2 residual pass by The Engineer, 2026-11-30 (research/sean/cr_scratch/step1.5_engineer_spec_fixes2.md: W 71.32 kg on the Designer R1 hanger and stabilizer, Tr14x3 nut D24, KM 0 locknut, home switches at screw angle - 11 deg, S3-2 cap-key check, lift_pullout, Tr12x3 and cut-case text replaced); 1.5 (b) edits for S3 r10, sign-off due (Designer part list, Loftsman, Systems Engineer load table and chains): load table without the cut case, S3-1 on stall_down, S3-3 local segment (Design Note 37 A3, A4, A8, A9, B1, C2); history: accepted at S3 r7 (Sean M2 2026-11-26, 'Apply fixes as r7, accept'; Design Notes 13; --accept s3 --rev 7 at 1.3 ORCH-B); signed by The Designer (part list) and The Loftsman at 1.3 (b) P2f2. History: 1.3 (b), The Engineer, 2026-11-26; P2f fix pass (Designer FIX 1 to 6, Loftsman FIX 1 to 6, orchestrator rulings); P2f2 (Designer re-sign FIX A to D, Loftsman FIX 8; nut shoulder screws per the revised orchestrator ruling), research/sean/cr_scratch/step1.3_engineer_spec_fixes.md; 1.3 P6 edits (a), (e), (f), step1.3_engineer_draw_r1.md; 1.3 (h) r2 edits for Designer re-sign (chain link kinds and the base-route reroute TP1.3-10, not_drawn omit fields TP1.3-12, plan_axes arc TP1.3-13, screw_c root lines TP1.3-15, lever u expressions TP1.3-19), step1.3_engineer_revision_r2.md; 1.3 (h) r6 edits (labels print computed loads; nut station labels with z_S from the stack; load_comp_c leader on the arrow shaft); 1.3 (h) r5 edits (load_comp_c cases label M1 S3 r4 F1, hold label lead angle from stall.lead_angle N5, label anchors DR4-1); 1.3 (h) r4 edits (span_lt label text M1 S3 r3 F1, hatch_alt '||'); 1.3 (h) r3 edits (Designer r2 values picks 2, 3 (offset per orchestrator ruling u -110), 4 ('--' per orchestrator ruling), 5, 7, 8, 9; Loftsman LF1.3-10; Topologist R2-5), step1.3_engineer_revision_r3.md); script s3_jackscrew_section.py. Frame z_S = z_A + jig.datum_a_above_floor.

| Check | Result | Measured | Threshold | Z | B | Reason |
|---|---|---|---|---|---|---|
| K1 | pass | 0 | 0 | clean 3/3 | fired 5/5 | no literal outside [-1, 0, 0.5, 1, 2], no soft-key comparison, no figure setting (s3_jackscrew_section.py) |
| K2 | pass | 0 | 0 | clean 3/3 | fired 11/11 | 621 spec keys resolve; 523 overlay leaves sourced, legal status, no shadow; 79 expr leaves agree within 0.05 |
| K3 | pass | 0 | 0 | clean 4/4 | fired 11/11 | [section] 1 figure(s): one Axes, title, (mm) labels, equal aspect, grids, figsize, dpi 150; every text inside the saved image / [inset_plan] 1 figure(s): one Ax |
| K4 | pass | 0 | 0 | clean 37/37 | fired 105/105 | [section] 18 label(s) carry their key value, each leader ends on its part, no two leaders cross; figure note names every not_drawn part / [inset_plan] 3 label(s |
| K5 | pass | 0 | 0 | clean 9/9 | fired 76/76 | [section] 189 tagged artist(s) projected per kind, axis and spec projection (view normal X) / [inset_plan] 60 tagged artist(s) projected per kind, axis and spec |
| K6 | pass | 0.0 | 0.05 | clean 6/6 | fired 12/12 | [section] 58 z_rule(s) match drawn extents within 0.05 mm; check_stack imports and anchors clean / [inset_plan] 26 plan centre(s) on the spec within 0.05 mm (z  |
| K7 | pass | 0 | 0 | clean 19/19 | fired 40/40 | [section] 363 pair test(s) clean; states ['C', 'F', 'G', 'N', 'depth-separated', 'undeclared:C', 'undeclared:F', 'undeclared:depth-separated'] / [inset_plan] 57 |
| K8 | pass | 0 | 0 | clean 24/24 | fired 131/131 | [section] 317 predicate(s) hold, axes not inverted / [inset_plan] 100 predicate(s) hold, axes not inverted |
| K9 | pass | 0 | 0 | clean 6/6 | fired 9/9 | [section] every spec row drawn, every tagged artist in the spec (60 rows) / [inset_plan] every spec row drawn, every tagged artist in the spec (27 rows) |
| S3-1 | pass | 25.84 | 0 | clean 1/1 | fired 6/6 | tension segment least 25.84 mm (nut bottom above the anchor line in every pose; stall-down arrow +Z; case flags set) |
| S3-2 | pass | 5.826 | 3 | clean 2/2 | fired 5/5 | P_cr 3175.6 N (K 0.7, L_t 870.00); least margin 5.83 (static_lateral) against SF 3 |
| S3-3 | pass | 0 | 0 | clean 1/1 | fired 15/15 | 41 chain link(s) closed in the stall_down case (local segment); listed: c drill_head/core_750 declared; c core_seat/collet declared; c base_plate/base_frame dec |
| X1 | pass | 0 | 0 | clean 2/2 | fired 6/6 | 121 shared row(s) compared on place, z_rule, plan_poly; skipped 5: base_frame plan_poly (only in s2, s3), base_plate plan_poly (only in s2, s3, s4), foot_plate_ |
| SYM | pass | 0 | 0 | clean 1/1 | fired 3/3 | 24 row pair(s) compared on z_rule, place in 5 spec(s) |
| RPT | pass | 0 | 0 | clean 3/3 | fired 6/6 | 12 reported item(s) declared, every one has a value |
| SYM-P | pass | 0 | 0 | clean 1/1 | fired 1/1 | keys_read covers every key read by place and z_rule of the SYM rows |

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
- load: highest point 2041.25 z_S, margin to the 2000 mm soft target -41.25 mm (spec values, not drawn)
- start: highest point 1995.50 z_S, margin to the 2000 mm soft target 4.50 mm (spec values, not drawn)
- capture_end: highest point 1995.50 z_S, margin to the 2000 mm soft target 4.50 mm (spec values, not drawn)
- park: highest point 2041.25 z_S, margin to the 2000 mm soft target -41.25 mm (spec values, not drawn)

## Reported values, drawn (s3_jackscrew_section.py r13; no threshold, never asserted)

| Quantity | Value | Basis |
|---|---|---|
| L_min | 0.5 m only: L_min 885.00, at anchor_z 885.84; 0.5 and 0.75 m: L_min 885.00, at anchor_z 885.84; plus 1 m: L_min 1135.00, at anchor_z 1135.84 (DN23 800 to 900); drawn bar 911.00 (screw_end_c bottom to guide_c top); with the shoulder-screw head 4.55 above the housing top: 0.5 m only: L_min 889.55, at anchor_z 890.39; 0.5 and 0.75 m: L_min 889.55, at anchor_z 890.39; plus 1 m: L_min 1139.55, at anchor_z 1140.39 | check_stack.reported q9_options, spec screw_length (S1 expressions); drawn pieces screw_end_c, guide_c, nut_screws_c, nut_housing_c (section Axes, MEASURED) |
| n_crit | pinned-pinned 1650 rpm (3.30 x), fixed-pinned 2577 rpm (5.15 x) against 500 rpm at 25 mm/s | L_t 870.00, d_r 10.5, E, density; fixed-pinned is the drawn end condition (K 0.7) |
| pcr_margin | floating (K 0.7, L 870.00, P_cr 3175.6 N): per screw static 11.77, capture_lift 10.45, retract_bind 8.59, static_lateral 5.83, stall_up 7.76; two-screw static 7.85, capture_lift 6.97, retract_bind 5.72, static_lateral 3.88 | floating K 1.0 (K 1.0, L 870.00, P_cr 1556.0 N): per screw static 5.77, capture_lift 5.12, retract_bind 4.21, static_lateral 2.85, stall_up 3.80; two-screw static 3.84, capture_lift 3.41, retract_bind 2.81, static_lateral 1.90 | rigid (K 0.5, L 815.84, P_cr 7077.9 N): per screw static 26.23, capture_lift 23.30, retract_bind 19.14, static_lateral 12.98, stall_up 17.29; two-screw static 17.49, capture_lift 15.53, retract_bind 12.76, static_lateral 8.66 | rigid K 1.0 (K 1.0, L 815.84, P_cr 1769.5 N): per screw static 6.56, capture_lift 5.82, retract_bind 4.78, static_lateral 3.25, stall_up 4.32; two-screw static 4.37, capture_lift 3.88, retract_bind 3.19, static_lateral 2.16 | Euler, I = pi d_r^4 / 64; per-screw forces from load_cases |
| f_stall | mu 0.15: 409.44 per screw, 1228.32 total, both directions; mu 0.2: 333.33 per screw, 999.98 total, both directions | 2 pi T eta / lead, eta over jackscrew.thread_mu |
| wob_max | mu 0.15: 2037.72 N; mu 0.2: 1809.39 N (stall-down obstruction force 3 F_stall + W); stall-up band 999.98 to 1228.32 N at T 0.6, stall-down band 999.98 to 1228.32 N at T 0.6; Quinn 933 N -295.32 against the stall-up band top | F_stall total + W (82.51 kg, 809.41 N); loads.axial_design not read (Design Note 37 A3) |
| lift_torque | mu 0.15: static 0.395, capture lift 0.445 N m; mu 0.2: static 0.486, capture lift 0.547 N m against 0.6 N m | T = F lead / (2 pi eta), per screw |
| kept_axial | mu 0.15: 2037.72 N at 3 F_stall + W; mu 0.2: 1809.39 N at 3 F_stall + W in the stall-down fault (collet with its core seat, receiver, base plate, compression; the holder is outside the route, Topologist TP1.3-10 (a)); the 1000 N cut is retired (Design Note 37 A3) | 3 F_stall + W (N5); loads.axial_design not read |
| lift_pullout | loaded lift 7.5 mm/s (150 rpm): mu 0.15 0.445, mu 0.2 0.547 N m per screw; required pull-out 0.547 N m (91.1 percent of 0.6); curve not read (Step 2 row); empty-ring rapid 25 mm/s: mu 0.15 0.395 N m (66 percent), mu 0.2 0.486 N m (81 percent) | T = F lead / (2 pi eta), capture lift and static per screw; liftload.lift_speed_loaded, rapid_speed |
| retract_limit | retract with bind, no core: per screw (W + 300) / 3 = 369.80 N; torque to free it mu 0.15 0.542, mu 0.2 0.666 N m; limit band 0.542 to 0.6 N m per screw at mu 0.15; full current frees 300 N up to mu 0.174; mu 0.15: bind freed 418.91 N, mu 0.2: bind freed 190.58 N | T = F lead / (2 pi eta), F = (W g + liftload.f_bind) / 3; mu limit where T equals liftmotor.holding_torque; freed bind 3 F_stall - W; liftload.retract_limit_mu |
| backdrive | lambda 4.37 deg; mu 0.15: phi_n 8.83 deg, back-drive efficiency -1.021 (self-locking); mu 0.2: phi_n 11.70 deg, back-drive efficiency -1.684 (self-locking) | lambda = atan(lead / (pi d2)), phi_n = atan(mu / cos 15) |
| screw_share | static 269.80 / 404.70; capture_lift 303.81 / 455.71; retract_bind 369.80 / 554.70; static_lateral 545.09 / 817.63; stall_down 409.44; stall_up 409.44 | per screw (load / 3) / two-screw (load / 2), N |
| tension_segment | load 815.84; start 690.84; capture_end 40.84; park 815.84 | nut centre per pose (check_stack) - drawn anchor bearing line anchor_bearing_c:line |

## Reported items (spec reported_items; RPT)

| ID | Item | Value | Basis | Tag |
|---|---|---|---|---|
| L_min | screw length L_min per Q9 option and at the drawn anchor, against DN23 800 to 900 (885.00 / 885.84 / 1135.00 unchanged) | 0.5 m only: L_min 885.00, at anchor_z 885.84; 0.5 and 0.75 m: L_min 885.00, at anchor_z 885.84; plus 1 m: L_min 1135.00, at anchor_z 1135.84 (DN23 800 to 900); drawn bar 911.00 (screw_end_c bottom to guide_c top); with the shoulder-screw head 4.55 above the housing top: 0.5 m only: L_min 889.55, at anchor_z 890.39; 0.5 and 0.75 m: L_min 889.55, at anchor_z 890.39; plus 1 m: L_min 1139.55, at anchor_z 1140.39 | check_stack.reported q9_options, spec screw_length (S1 expressions); drawn pieces screw_end_c, guide_c, nut_screws_c, nut_housing_c (section Axes, MEASURED) | DERIVED |
| n_crit | critical speed over L_t with the end factor stated, against the rapid traverse | pinned-pinned 1650 rpm (3.30 x), fixed-pinned 2577 rpm (5.15 x) against 500 rpm at 25 mm/s | L_t 870.00, d_r 10.5, E, density; fixed-pinned is the drawn end condition (K 0.7) | DERIVED |
| pcr_margin | P_cr / F per compression case (static, capture lift, retract with bind, stall up), per mounting and K, per screw and two-screw | floating (K 0.7, L 870.00, P_cr 3175.6 N): per screw static 11.77, capture_lift 10.45, retract_bind 8.59, static_lateral 5.83, stall_up 7.76; two-screw static 7.85, capture_lift 6.97, retract_bind 5.72, static_lateral 3.88 / floating K 1.0 (K 1.0, L 870.00, P_cr 1556.0 N): per screw static 5.77, capture_lift 5.12, retract_bind 4.21, static_lateral 2.85, stall_up 3.80; two-screw static 3.84, capture_lift 3.41, retract_bind 2.81, static_lateral 1.90 / rigid (K 0.5, L 815.84, P_cr 7077.9 N): per screw static 26.23, capture_lift 23.30, retract_bind 19.14, static_lateral 12.98, stall_up 17.29; two-screw static 17.49, capture_lift 15.53, retract_bind 12.76, static_lateral 8.66 / rigid K 1.0 (K 1.0, L 815.84, P_cr 1769.5 N): per screw static 6.56, capture_lift 5.82, retract_bind 4.78, static_lateral 3.25, stall_up 4.32; two-screw static 4.37, capture_lift 3.88, retract_bind 3.19, static_lateral 2.16 | Euler, I = pi d_r^4 / 64; per-screw forces from load_cases | DERIVED |
| f_stall | F_stall total and per screw, both directions, mu range | mu 0.15: 409.44 per screw, 1228.32 total, both directions; mu 0.2: 333.33 per screw, 999.98 total, both directions | 2 pi T eta / lead, eta over jackscrew.thread_mu | DERIVED |
| wob_max | stall-down obstruction force 3 F_stall + W per mu, with Quinn's 933 N (3 x 311 at eta 0.33, mu 0.147 on Tr14x3) below the stall-up band, equal to the stall-down band since homing runs at full current (999.98 to 1228.32; D13 (ii)); was 11.76 N above the stall-up band at the 0.45 cap (749.99 to 921.24) (Design Note 37 A9; Systems Engineer P2 re-check N1); id kept for RPT continuity, loads.axial_design not read (A3) | mu 0.15: 2037.72 N; mu 0.2: 1809.39 N (stall-down obstruction force 3 F_stall + W); stall-up band 999.98 to 1228.32 N at T 0.6, stall-down band 999.98 to 1228.32 N at T 0.6; Quinn 933 N -295.32 against the stall-up band top | F_stall total + W (82.51 kg, 809.41 N); loads.axial_design not read (Design Note 37 A3) | DERIVED |
| lift_torque | motor torque per screw for static W and for capture lift, against liftmotor.holding_torque (NEMA 17 about 0.6 N m, Design Note 37 C2); the speed basis is lift_pullout | mu 0.15: static 0.395, capture lift 0.445 N m; mu 0.2: static 0.486, capture lift 0.547 N m against 0.6 N m | T = F lead / (2 pi eta), per screw | DERIVED |
| lift_pullout | loaded lift at liftload.lift_speed_loaded (liftload.lift_rpm_loaded rpm): torque per screw, capture lift, at each end of thread_mu, at W; required pull-out = the larger, as N m and as percent of liftmotor.holding_torque; liftmotor.pullout_torque_loaded and margin (pull-out / required) when the curve is read, else 'curve not read (Step 2 row)'; empty-ring rapid at liftload.rapid_speed: static torque per screw and percent of holding (at W 82.51, 2.R R1s fix pass: 0.547 N m, 91.1 percent at mu 0.20, 0.445 at mu 0.15; rapid 0.395 / 0.486, 66 / 81 percent, the rapid threshold 0.486 N m ruled at Design Note 47 addendum 4 (n); DERIVED; was 0.509 / 84.8 and threshold 0.448 at W 76.08, 0.481 / 80.2 at W 71.32) | loaded lift 7.5 mm/s (150 rpm): mu 0.15 0.445, mu 0.2 0.547 N m per screw; required pull-out 0.547 N m (91.1 percent of 0.6); curve not read (Step 2 row); empty-ring rapid 25 mm/s: mu 0.15 0.395 N m (66 percent), mu 0.2 0.486 N m (81 percent) | T = F lead / (2 pi eta), capture lift and static per screw; liftload.lift_speed_loaded, rapid_speed | DERIVED |
| kept_axial | axial force in collet (core seat), receiver, base plate in the stall-down fault, 3 F_stall + W per mu (N5); the holder is outside the route (Topologist TP1.3-10 (a)); the 1000 N cut is retired (Design Note 37 A3) | mu 0.15: 2037.72 N at 3 F_stall + W; mu 0.2: 1809.39 N at 3 F_stall + W in the stall-down fault (collet with its core seat, receiver, base plate, compression; the holder is outside the route, Topologist TP1.3-10 (a)); the 1000 N cut is retired (Design Note 37 A3) | 3 F_stall + W (N5); loads.axial_design not read | DERIVED |
| retract_limit | retract with bind, no core aboard (Design Note 46 addendum 2 (f)): per-screw force (W + liftload.f_bind) / 3, torque to free it at each end of thread_mu, the retract current limit band at liftload.retract_limit_mu (from that torque to liftmotor.holding_torque), the mu up to which full current frees F_bind, and the bind freed at full current per mu (Step 2 R2-16i; ruled at W 82.51: band 0.542 to 0.6 N m, mu limit 0.174, model read against 0.666 N m, Design Note 47 addendum 4 (n); was 0.511, 0.188, 0.628 at W 76.08, addendum (c)) | retract with bind, no core: per screw (W + 300) / 3 = 369.80 N; torque to free it mu 0.15 0.542, mu 0.2 0.666 N m; limit band 0.542 to 0.6 N m per screw at mu 0.15; full current frees 300 N up to mu 0.174; mu 0.15: bind freed 418.91 N, mu 0.2: bind freed 190.58 N | T = F lead / (2 pi eta), F = (W g + liftload.f_bind) / 3; mu limit where T equals liftmotor.holding_torque; freed bind 3 F_stall - W; liftload.retract_limit_mu | DERIVED |
| backdrive | lead angle against friction angle, back-drive efficiency | lambda 4.37 deg; mu 0.15: phi_n 8.83 deg, back-drive efficiency -1.021 (self-locking); mu 0.2: phi_n 11.70 deg, back-drive efficiency -1.684 (self-locking) | lambda = atan(lead / (pi d2)), phi_n = atan(mu / cos 15) | DERIVED |
| screw_share | per-screw (load / 3) and two-screw (load / 2) force per case | static 269.80 / 404.70; capture_lift 303.81 / 455.71; retract_bind 369.80 / 554.70; static_lateral 545.09 / 817.63; stall_down 409.44; stall_up 409.44 | per screw (load / 3) / two-screw (load / 2), N | DERIVED |
| tension_segment | screw length in tension below the nut per S1 pose in the stall-down fault | load 815.84; start 690.84; capture_end 40.84; park 815.84 | nut centre per pose (check_stack) - drawn anchor bearing line anchor_bearing_c:line | MEASURED |

Files: params.yaml 9469288a75c2, proposed_params.yaml 2462bf7c8ebe
