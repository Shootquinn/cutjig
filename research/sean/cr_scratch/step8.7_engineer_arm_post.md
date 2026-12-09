# Step 8.7 Engineer: descent arm plate and bolted post (Design Note 63 (l))

## Corrections to the brief
1. `frame_upper.descent_arm_thickness` (20) is in docs/sketches/proposed_params.yaml, not params.yaml; tests_params_bom P7 rejects it in a test. The suite row reads `descent.cleat_plate[0]` = 20 (DECLARED); the builder still reads the frame_upper key.
2. Post length 96.86 mm (DERIVED: top z_S 1232.39 MEASURED, Quinn descent_stop_post, less plate top z_S 1135.53). The old fused post started 0.5 below the plate top (97.36 tall); the new bar stands on the plate top.
3. The Quinn footprint overhangs the 40 wide bar: corner at s 170.99 is 2.77 short of the bar end s 173.76, and t 69.7 / 112.23 is 1.26 outside the bar edges 70.96 / 110.96 (MEASURED). Footprint on the plate 586 of 600 mm2 (DERIVED).
4. The sweep needed no counterbore. Bolt heads under the plate hold at least 54.9 mm to the brackets (MEASURED); the plate underside stays flat.
5. step86_render.py renders every PNG and has no per-image switch. Added env STEP86_OUT (render into scratch); copied only R2e and R2f col a, col c to docs/renders/step8.6/.
6. Print plan not rerun: no printed part changed (arm, post, pad, heads are steel).
7. tests/test_release_check.py controls hard-coded the old totals (37 of 70 = 52.9 %, grand total 119.88); updated to 37 of 73 = 50.7 % and 110.40.

## Geometry (column c frame; all MEASURED from output/step8 via the probe unless tagged)
| Item | Value |
|---|---|
| Plate descent_arm | 20 thick, z_S 1115.53 to 1135.53, outline s 173.76 to 330, t 45 to 110.96; bar, tie, tongue, keeper D6.6 unchanged; 1.144 kg |
| Plate new holes | 2 x D6.6 through at (s 182.12, t 99.95) and (s 190.88, t 81.98), the pad bolt points, plain (no counterbore) |
| Post descent_post | S235 flat 40 x 15 (EN 10058 size, ASSUMED stocked), x 96.86, Quinn POST_QUINN footprint kept (40 x 15 at the pad azimuth), square-cut ends, z_S 1135.53 to 1232.39; 0.448 kg |
| Post stock cut | saw 99, face both ends to 96.86 on the mill (top z_S must hold 1232.39 and the pad shim set 0.1 / 0.2 / 0.5 covers the rest) |
| Post taps | 4 x D5.0 (M6): 2 in the bottom 14 deep (joint), 2 in the top 12 deep (pad, as before), same plan points, 70 mm between tap floors |
| Joint | post bottom bears on plate top; 2 x M6 x 30 8.8 ISO 4762 from under the plate (head under the plate, 10 engaged in the 14 deep tap), snug 8 N m (ASSUMED) |
| Overlap | post / plate common volume 0.0 mm3, min_dist 0.0 (bearing contact) |
| Pad | unchanged: bottom 1232.39, face 1244.39, pad plan = post plan |
New params under descent.*: `post_stock` [40, 15, 96.86] ASSUMED, `post_bolts` [2, 5.0, 6.6, 20.0, 14.0] ASSUMED, `post_tip_moment` 30.3 N m DERIVED (all tagged [Step 8.7, Design Note 63 (l)]). Counts now DECLARED 138, ASSUMED 397, VERIFIED 39, DERIVED 206, total 780; report_assumptions.md regenerated.

## Rating descent_pad_post_arm (N5 = 1852.90 N, results/step8_ratings.json "elements")
Tipping lever (ASSUMED, stated in the basis): friction H = 0.15 N5 = 277.9 N (mu of the N5 derivation) acts at the pad face 108.86 above the plate top (post 96.86 + pad 12): M = 30.3 N m about the post bottom long edge. The 2 bolts sit on the 15 wide centreline, lever 7.5 from that edge; N5 taken at the compression edge (no restoring moment). A vertical load anywhere on the footprint adds no bolt tension.
| Element | Capacity N | SF |
|---|---|---|
| Arm bar bending at s 240 (as before, lever 72.9) | 8591.5 | 4.64 (lowest of the rating) |
| Post compression (K 2 Johnson 222 MPa + bending of H) | 17659.0 | 9.53 |
| Post bearing on the plate (tipped edge reaction 5887 N on a 3 x 40 band; square-on 137757 N) | 8671.6 | 4.68 |
| Joint bolt tension (2 x M6 8.8, 2017 N each, 0.9 Fy As) | 10635.3 | 5.74 |
| Joint thread strip in the post (M6 tapped, 13 engaged) | 24310.8 | 13.1 |
| Pad bearing on the post | 141000.0 | 76.1 |
Rating SF 4.637 (was 4.05 in the params text, R 290). Lowest SF of the build is still 2.049 (column_foot, foot_saddle_a); descent_cleat_joint 2.286.

## Sweep least gaps that changed (dz -500 to top_stop, step 10 coarse / 1 fine; 165 pairs, was 138)
| Pair | Before | After |
|---|---|---|
| descent_arm_c / top_bracket_c | 10.109 at dz -500 | 34.711 (the 10.109 was the fused post) |
| descent_post_c / top_bracket_c (new) | - | 10.109 at dz -500 |
| descent_post_c / bottom_bracket_c (new) | - | 10.550 at dz 130 |
| descent_arm_c / bottom_bracket_c | 10.398 at dz 110 | 10.398 |
| head_post_c_0, _1 (new) / brackets | - | 54.93 or more |
Overall least sweep gap 10.0 (tie_seg_2 / hood_23c), unchanged.

## Suite counts
- Red on the current build (before geometry): 24 failed of 41 selected (descent rows, P87_1..5, head_post, S3, W9 absent elements); log `_scratch/cutjig/open4/e872/red.log`.
- Green: tests/test_step8_parts.py + tests/test_params_bom.py 489 / 489 (was 468; +21: 14 P87 rows incl. 1 control, W0 / W1 / W2 / W3 / W4 for descent_post, W4 post-bolt holes on the plate, M8 head_post). tests/test_release_check.py 40 / 40; release_check.py 0 failures in 7 families.

## Release (release/gen_release.py, regenerated; hours ASSUMED rates)
| | Before | After |
|---|---|---|
| Arm shop hours, 3 plates | 19.6 h (3 one-piece arms: mill 330 min each) | plate 6.2 h + post 3.2 h = 9.4 h (plate mill 90 min each) |
| Hand-hours total | 119.88 h | 110.40 h (incl. new bench step, 3 x 15 min) |
| Hands finish (critical path) | day 28 | day 25 |
| Printer | 297.1 h, day 15 | unchanged |
| Stock | S235 block 120 x 70, 520 mm, 33 kg for 4.8 kg of arms | S235 flat 70 x 20, 500 mm (3 x 160) plus S235 flat 40 x 15, 320 mm (3 x 99) |
Tables: bom (descent_post row, M6 x 30 x 6), cut_list (plate 160, post 99), drilling_templates (arm A1 to A3 plate-only, descent_post P1 to P4, template PNG redrawn plate-only), assembly_order (new step 16 post bolted on the bench; pad is now step 20; steps 17 to 23 renumbered), weld_list text (bolted, no weld), basement_hours.

## Files changed
params.yaml, build_parts/lift_stack.py, step8_heads.py (head_post), step8_ratings.py, step86_render.py; tests/test_step8_parts.py, test_release_check.py, probes/probe_step8_parts.py, probe_step8_sweep.py; release/gen_release.py, extract_outlines.py and the generated release/*.md, templates; report_assumptions.md; output/step8/descent_arm.step, descent_post.step (new), fastener_heads.step; results/probes, step8_ratings.json.
Viewer: `_scratch/cutjig/open4/e872/out/arm_c.step`, names and colours in `arm_c_solids.txt` (18 solids).

## Gameplan lines to change
1. Design Note 63 (l), line 246:
Old
```
- [63 (l), Sean 2026-12-09] 8.7 shop release (research/sean/cr_scratch/step8.7_engineer_release.md): descent arm becomes a 20 plate with a separate bolted post (was one piece with a 96.86 tall post milled from a 120 x 70 x 165 blank, about 6.5 h each); redraw, rerate, rebuild, and the release tables follow.
```
New
```
- [63 (l), Sean 2026-12-09] 8.7 shop release (research/sean/cr_scratch/step8.7_engineer_arm_post.md): descent arm is a 20 plate with a separate post, saw-cut 40 x 15 S235 flat x 96.86 bolted by 2 x M6 x 30 from under the plate (was one piece milled from a 120 x 70 x 165 blank). Built and rated: descent_pad_post_arm SF 4.64 (post bearing 4.68, joint bolt 5.74); suite 489 / 489; release arm hours 19.6 to 9.4, hands 119.88 to 110.40 h, finish day 28 to 25.
```
