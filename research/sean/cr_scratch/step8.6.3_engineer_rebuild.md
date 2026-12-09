## Corrections to the brief

1. Params heights are z_A; jig frame z_S = z_A + 81.05 (DERIVED, jig.datum_a_above_floor). All ratings and renders use z_S.
2. The brief's "98 red" baseline is the 448 / 350 / 98 collected / pass / fail run on tests/test_step8_parts.py plus tests/test_params_bom.py (MEASURED, collect_before.txt, fail_before.txt).
3. The probe takes about 18 minutes on this build (MEASURED, 1106 s), not 10, because 242 instances at 5 poses grew.
4. The suite lists node_wedge_n5 in RATINGS_DUE. The wedges retired with the T frame (Design Note 63 (c)). No rating is written for it; the row is classed a test defect (section 4).
5. The two foot-saddle walls at 14 mm rated 46 N m against 571 N m needed (DERIVED, SF 0.16). The saddle was changed to 30 mm walls, 165 wide plate, printed on its side (section 1). The brief's "DN 63 (f) SF 2.40 with N5 credit" is not reproduced: the build gives SF 2.28 with the N5 credit (DERIVED).
6. Cleat bolt pitch 20 in s rated SF 1.62 (DERIVED). The pitch was changed to 32 (s 295.5 / 327.5) and the arm block lengthened to s 340. This moves the second bolt outside Quinn's old arm zone used by the column hole check (section 4).

## 1 Params

All keys tagged "[Step 8.6.3, Design Note 63]" in params.yaml (write script: _scratch/cutjig/open4/e863/write863.py, 24 keys).

- frame_upper.tie_segments 9; tie_form (nine arcs); tie_lap [30, 6, 5.5] (ASSUMED).
- tower.skirt [23.66, 14]; height_total 300; wing [44, 80]; insert_hole 5.6; cap_bolts [4, 6.6, 8.0]; rod [8, 9]; head [240, 30]; skirt_bolts [2, 6.6] (ASSUMED, height_total DERIVED).
- link.socket_bolts [4, 5.5, 6.4]; link.socket_bore 26.97 (ASSUMED).
- descent.cleat_bolts [2, 11.0, 11.0]; cleat_bolt_z [1044.48, 1044.48]; cleat_bolt_s [295.5, 327.5]; cleat_plate [20, 43, 50] (ASSUMED).
- loadcell.seat_leg_s [288, 309]; seat_shelf_s [288, 320]; clamp_bolt_s 298.5 (DERIVED).
- top_guide.switch_tab [22, 25] (ASSUMED).
- base.t_foot_saddle [290, 165, 14, 120, 30]; base.t_foot_bolt_rows [95, 115, 135] (ASSUMED).

Stale wording remains in a few source texts of frame_upper.tie_form, tower and link keys (not edited a third time; list in section 7).

## 2 Parts built

STEP8_BUILD_OK 82 s. All instances valid, one solid (MEASURED, parts_cache/step8/*.json).

- frame_t.py: t_crossbar 952, t_stem 644 (whole 30-6060, no cut); foot_saddle x3 (plate 290 x 165 x 14, socket 120.6 outside, wall 30, 12 x D6.6, rows 95/115/135, printed on its across-bar side); t_joint x2 (Qmod v2 legs 136.4 x 14, M6 at 42.6 / 82.3 / 122). Suite: W-rows pass for all but stand_receiver (below).
- frame_upper.py: column x3 (whole 1540; D11 cleat holes s 295.5 / 327.5 along t at z_S 1125.53; D14.2 seat clamp holes); rail x6 (uncut 1200 HGR15, two per column, 20 x D4.5). Suite: column-2 and column-6 red (section 4).
- tower.py: tower x3 (300 tall, printed; M8 rod bore, 8 rail inserts D5.6, 4 cap inserts D8, 2 T-nut bolt holes, wing laps). Suite: pass.
- tie_ring.py: tie_seg_1..9 (arcs r 290 to 347, 12 thick, half-laps 30 with D5.5). Suite: tie_seg_7 red from the probe loop (test defect).
- link.py: link_pipe x6 (3/4 in Sch 40, cut 722), link_socket x6 (two D26.97 bores 35 deep, 4 x D6.4 inserts). Suite: pass.
- ring.py, stabilizer.py (patched): drill_ring and stabilizer_ring with 4 x D5.5 link-socket holes per azimuth; link rods retired. Suite: ring link-hole count and stabilizer foot-hole rows red.
- ring_brackets.py: top_bracket x3 (FACE_S 253, block t -15); bottom_bracket x3 (flipped, 230.7 tall, arm on the ring top, 8 inserts). Suite: bottom_bracket-1 red.
- lift_stack.py: top_guide x3 (cap on the tower, stop face z_S 1897.39); descent_arm x3 (one 20 mm plate, bar + tie + block, 2 x D11); loadcell_seat (leg s 288 to 309); coupling_sleeve removed. Suite: W2 / W3 red.
- stand.py: stand_node_pad export removed; load-cell box unchanged. step8_heads.py rewritten (cleat, topguide, tower, linksocket groups).

Retired modules and STEPs (moved to _scratch/cutjig/open4/e863/retired/): star.py, base_print.py; coupling_sleeve, foot_gusset, link_rod, node_wedge_acute/obtuse, star_member_ab/c, stand_node_pad, tie_ring (old). foot.py, frame.py, frame_profiles.py, bracket.py stay in the tree unused.

## 3 Ratings

results/step8_ratings.json, build_parts/step8_ratings.py. Load N5 = 1852.90 N (DERIVED); sf_min 2.0 (ASSUMED).

| Rating | Load | Capacity | SF | Governing |
|---|---|---|---|---|
| descent_pad_post_arm | 1852.9 N | 8591 N | 4.64 | arm bar bending, S235 (ASSUMED) |
| descent_cleat_joint | 266.7 N m | 644 N m | 2.42 | 2 x M10 8.8 shear + prying, couple on pitch 32 |
| column_foot (saddle, N5 credit) | 285.7 N m | 651 N m | 2.28 | socket wall root, in-layer yield_xy x creep 36 MPa |
| top_guide_stall_up | 402.61 N | 1712 N | 4.25 | heat-set insert pull-out in the tower head (ASSUMED shear 0.5 yield_z x creep) |
| tower_stall_up (M8 rod) | 402.61 N | 2199 N | 5.46 | washer bearing on the pocket floor |
| bottom_bracket_one_block | 100 N | 513 N | 5.13 | arm insert pull-out |
| link_pvc_buckling (two pipes) | 402.61 N | 1304 N | 3.24 | Euler, E 2482 x 0.9, L 722 |
| tie_segment_lap | 288 N | 1188 N | 4.12 | M5 bearing in the 6 mm tongue |
| t_frame_tipping | 105.9 N m | 410 N m | 3.87 | base 108 kg (ASSUMED, carried from 8.6.1) x 387.2 mm |
| collet_stack_L112 | 1193 N | 7764 N | 6.51 | key bearing 6.91 MPa |
| stand_path_n5 / core_axial_n5 | 1852.9 N | 7001 / 8412 N | 3.78 / 4.54 | unchanged from 8.5 |

Below SF 2 or not demonstrated:
- None below 2.0 on the arithmetic above.
- Open inputs: M6 PZRT T-nut pull-out has no vendor figure (needs 1534 N at the saddle bolt, worst bolt 767 N). Cleat friction grip alone covers 62 percent of the shear; the bolts carry the rest in bearing.
- Cleat M10 shear uses the 8364 N couple on pitch 32; at pitch 20 SF was 1.62.
- Saddle SF 2.28 holds only with walls printed in the layer plane (yield_xy). Across the layers (yield_z 16 MPa) it is 1.0.
- Bottom-bracket lever 195 mm and the HGH15CA 100 N m catalogue moment are ASSUMED.

## 4 Runs

Probe: PROBE_OK 242 instances, 1106 s (MEASURED). Build: STEP8_BUILD_OK 82 s.

| | collected | pass | fail |
|---|---|---|---|
| baseline (8.6.2 suite on the 8.6 build) | 448 | 350 | 98 |
| this rebuild | 448 | 414 | 34 |

Collect diff against the baseline list: empty (identical 448 ids, MEASURED). 75 baseline reds now pass; 23 baseline reds remain; 11 new reds (rows below marked new).

Remaining 34, classed:

Part defects (fix in the next pass):
1. W2/W1 descent_arm_c vs bottom_bracket_c 8.55 < 10 (new): arm tie at |t| 62 beside bracket c; move the tie to s >= 275 or flip bracket c arm side.
2. W3 descent_arm_a x -349.93 vs envelope -342.14: bar/tie |t| 110.96 too wide; narrow to about 103.
3. W3 top_guide_a y 68.35 vs 77.50 (cap width on the switch side; width change to 20.8 did not move the minimum, so it is the tower-side block, not the switch face).
4. W3 roller_carrier z 1014.39 vs 1012.39 (baseline red; carrier 2 mm too tall).
5. W4 column-2 seat holes D14.2 near wall 0 of 2 and column-6 cleat 1 of 2 (new for -2): holes exist (D14.2 at z 984.99 / 1044.99, D11 at z 1125.53) but the zone filter uses Quinn's old seat and arm solids; hole s 327.5 falls outside Quinn's arm zone.
6. W4 bottom_bracket-1 and stabilizer_ring-1/-2: bracket insert holes use ARM_SIDE (a: -t), stabilizer.py puts the ring holes on +t for all columns. Fix: one sign table in step8col.
7. W1 stand_receiver pocket_floor 14.0 vs params stand.floor_thickness 6: the receiver flange is now 14 (pad retired) and the probe measures the flange as the pocket floor; params and build disagree.
8. W4 drill_ring-5 and stabilizer_ring-2 link-socket hole count 24 and 36 against 12: extra D5.5 holes land in the socket zone (bracket and ring holes share the diameter); needs a zone check.
9. M8 head overlaps (new): head_cleat 2010 mm3 with descent_arm (head sits in the D18 pocket, solid overlap with the plate edge at |t| 80..90), head_topguide_2 and head_tower_2 with frame_upper (471 / 1104 mm3), head_stand_4 with receiver (471), head_topbracket_2 with carriage (108). Heads need re-seating on the new faces.

Test defects (no edits made; evidence):
1. W9 node_wedge_n5: MISSING entry. Wedges retired (params base.node_bracket_* VOID, Design Note 63 (c)). RATINGS_DUE still lists it.
2. W1/W4 tie_segment: probe loops tie_seg 1..6; segments 7..9 report ABSENT FEATURE datum r_out (+8 more).
3. M7 top_bracket_heads_clear_the_jackscrew a/b/c (new): MISSING min_dist. The probe skips head pairs with box gap > 12 mm unless the pair is named in CLEAR; the heads are now farther than 12 from the jackscrew (bracket moved to t -15, heads at s 243).
4. W5 anchor_block, loadcell_carrier, loadcell_seat, top_guide: ABSENT FEATURE print_bbox. These parts are machined aluminium or steel (meta material), the PARTS table still marks them printed (baseline red).
5. params_bom: P10 height / working stroke, P22 banned language (params.yaml 874, 876 crush, sketch finger hits), P7 rows: 8 reds, all in baseline, not touched by this step.

## 5 Renders

docs/renders/step8.6/ (13 PNGs; each title states view direction and up axis; old V-series moved to scratch):
- R1_t_frame_plan.png: view -z, up +y. T frame bars and joint at z_S 60, saddles and columns at z_S 150.
- R1b_column_foot_section.png: view -t of column c, up +z. Saddle on the stem.
- R2_rail_carriage_bracket_plan.png: view -z, up +t of column a.
- R2b_stack_start.png and R2c_stack_capture_end.png: view -t, up +z. Rail line section, column a.
- R2d_bracket_to_ring_section.png: view -t, up +z. Bracket bar to the ring, start.
- R3_tower_stop_section.png: view -t, up +z. Tower, tie arc, stop face z_S 1897.39 at top_stop.
- R3b_tie_arcs_plan.png: view -z, up +y. Nine arcs between towers.
- R4_pvc_link_section.png and R4b_link_socket_plan.png: PVC link 90 and sockets.
- R5_collet_stack_L112.png: view -y, up +z.
- R6_drill_ring_plan.png and R6b_stabilizer_plan.png: view -z, up +y.

R1b, R2b to R2d, R4b and R6 were not re-inspected by eye after the last arm and cap change; R1, R2b, R3, R4, R6b were.

## 6 Basement build table

Printed share: 39 of 90 instances by count (43 percent, MEASURED from meta; 32 of 83 without the 7 collet sizes). Welds: none (DERIVED; all joints bolted).

| Part (count) | Process | Stock | Tools | Hours (ASSUMED) |
|---|---|---|---|---|
| t_crossbar, t_stem (2) | none (whole) | 30-6060 952, 644 | none | 0 |
| column (3) | drill, notch | 30-6060 1540 | drill press, files | 3 |
| rail (6) | none | HGR15 1200 uncut | none | 0 |
| foot_saddle (3) | print, 5.3 L each | CF-PC | printer | 3 x 45 machine + 1 hands |
| tower (3) | print, 3.6 L each | CF-PC | printer, insert iron | 3 x 40 machine + 2 |
| tie_segment (9), t_joint (2), link_socket (6), brackets (6) | print | CF-PC | printer, insert iron | 90 machine + 5 |
| stand_receiver, holder, wingnut, collets | print | CF-PC | printer | 70 machine + 2 (one collet size) |
| link_pipe (6) | hacksaw | PVC 3/4 in | hacksaw | 1 |
| descent_arm (3) | saw, drill, file | steel plate 20 | drill press, files | 6 |
| descent_pad, roller_carrier, loadcell_seat, loadcell_carrier, jackscrew (15) | mill / lathe | steel | mill, lathe | 25 |
| anchor_block (6), top_guide (3) | mill | 6061 | mill | 15 |
| drill_ring, stabilizer_ring (2) | cut, drill, tap | 6061 plate | jigsaw, drill press | 12 |
| assembly and check | | | hand tools | 25 |

Hands-on about 97 h (ASSUMED) against about 110 h of evenings and weekends in four weeks. Printing: about 15.6 L of solid CAD volume excluding collets (MEASURED) at 0.45 extruded fraction and 20 cm3 per hour (both ASSUMED) is about 350 machine hours plus about 120 for collets; this exceeds a single printer's 4 weeks of continuous time unless two printers run or the saddle walls are thinned. Flagged for the cross-review.

## 7 Findings for the cross-review

1. Foot saddle volume (1.8 L each, 5.3 L for three) drives the print time; ribs instead of 30 mm walls would cut it. SF 2.28 depends on printing the saddle on its side.
2. Cleat pitch 32 is bounded by the column section (s 281 to 341); a third bolt or a steel strap is the only way past SF 2.4.
3. Stand receiver flange 14 against params stand.floor_thickness 6: decide which value the probe should read.
4. Suite: node_wedge_n5 row, tie_seg 1..6 probe loop, head pair cutoff of 12 mm, machined parts marked printed in W5.
5. Column c has the arm on +t and the load cell carrier on -t, so the bottom bracket must sit on +t beside the arm; clearance 8.55 against 10.
6. Stale source wording in params for frame_upper.tie_form, tower.*, link.* needs one pass.
7. Probe takes 18 min; the full suite 200 s.

## 8 Gameplan lines to change

none
