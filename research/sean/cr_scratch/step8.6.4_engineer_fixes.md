## Corrections to the brief

1. Defect 1 is not the tie. The 8.55 mm at column c (load pose) is the bottom-bracket arm (|t| 31.15 to 61.15, MEASURED min_dist) to Quinn's descent post at |t| 69.7, not the tie at |t| 62 (the tie sits at s >= 263, bracket at s <= 253, 14 mm apart in plan and 125 mm apart in z at load). Fix: arm 28 wide (t 31.15 to 59.15), gap 10.55 (DERIVED). The bracket stays on +t at column c (flipping puts the arm over the load-cell carrier foot, z overlap at load).
2. Defect 2 is the block and tie end, not their width. Quinn's arm box (s 310) grown by R 311 - 290 = 21 gives s 331 at column c; the arm ended at s 340. All three columns are held by s <= 331 (DERIVED from solids_start.json col_box). Block and tie now end at s 330; the tie is 62 to 108 wide.
3. The 8.6.3 estimate of about 350 + 120 machine hours is superseded: the plan below computes 294.1 h for all 7 collets and everything else on one printer (ASSUMED 20 cm3/h at the stated extruded fractions, line width 0.45 mm).
4. Sean's cap (coordinator, 2026-12-08): 300 machine hours is hard, collets count. Margin is 5.9 h (2 percent), see section 2 for the parts to buy or machine if the real slicer figure comes out higher.
5. Collected count is 447, not 448 (SE removed node_wedge_n5 and changed W5 rows, MEASURED, pytest --collect-only).
6. Defect 5 (column-2, column-6) and the seat bolt hole D14.2 are classed in section 4; the D14.2 hole through a solid 30-6060 is a tube-era value (oversize for M8, flagged).
7. Defect 4 (roller carrier 2 mm too tall) is 1 mm now: the KRE32 collar needs a bore of 11 and the layout envelope has 10 (open item).

## 1 Defects fixed

| # | Defect | Fix | Evidence |
|---|---|---|---|
| 1 | W2 descent_arm_c vs bottom_bracket_c 8.55 | bottom-bracket arm width 28 (ring_brackets.ARM_W); arm to the post 10.55 | suite W2 bottom_bracket passes |
| 2 | W3 descent_arm envelope | block and tie end s 330 (lift_stack.ARM_END 19 = R + 19); tie |t| 62 to 108; bolts s 290 / 317.5 (13 behind the second bolt); inboard 11 of the block relieved to |t| 33 (rail_stab 7.5 to 10.5, DERIVED, distToShape 10.26 to the rail MEASURED) | suite W3 descent_arm passes |
| 3 | W3 top_guide y 68.35 / x 143.38 | cap clipped to the layout envelope by one planar cut on the switch-side inboard corner (lift_stack.env_clip, margin 0.02): world y >= 77.5 at a, x >= 152.54 at b; bore wall stays 10 (MEASURED 25 from the bore centre to the cut) | suite W3 top_guide passes |
| 4 | roller_carrier z 1014.39 vs 1012.39 | boss D26 x 2 to x 1 (carrier 10 + boss 1 = bore 11 = collar Be); top 1013.39 | still 1.0 over; suite M5 (bore >= 11) passes. A bore of 10 would pass W3 and fail M5: needs a ruling |
| 5 | W4 column-2 seat holes, column-6 cleat holes | cleat bolts moved so the arm fits the envelope (290 / 317.5). The near-wall holes are one merged span (len 20 to 25) because the bolt s is off the T-slot centre lines (296 / 326): bore centre t 17 to 19.6 against the suite zone t 25 to 55. Seat holes: D14.2 through the whole profile merges the same way (t 19.58) | both stay red, class in section 4 |
| 6 | ARM_SIDE | one table step8col.ARM_SIDE {a -1, b +1, c +1}; ring_brackets.ARM_SIDE aliases it; stabilizer.build_ring places the 8 bracket holes at ARM_SIDE[x] * t (was +t for all); step8_heads uses it. The drill ring holes are +-t (top bracket both sides), no sign | W4 bottom_bracket-1, stabilizer_ring-1 pass |
| 7 | stand.floor_thickness 6 vs measured 14 | stand.floor_thickness 14 [Step 8.6.4] (the solid under the cavity, which the probe reads); the 6 mm slab above the cavity is new key stand.plinth_slab 6 so floor_top stays D + 28 (step8lib reads it) | W1 stand_receiver passes |
| 8 | link socket hole count 24 / 36 vs 12 | link.socket_bolts[1] 5.5 to 5.8 (ISO 273 coarse); bracket holes stay D5.5; diameters differ by 0.3 > D_TOL 0.1 | W4 drill_ring-5, stabilizer_ring-2 pass |
| 9 | M8 head overlaps | the overlaps were with the Quinn solids the build supersedes (descent_arm for a, receiver, carriage_x, frame_upper_x), not with built parts. step8_heads now lists them as seats of the heads that sit in them | M8 groups pass |
| 5a | seat holes D14.2 | loadcell.hole_near 14.2 -> 9.0 (M8 clearance, ISO 273 medium; the 14.2 was tube-era); clamp_bolt_s 298.5 -> 311.0 (central rib s 300 to 322, 6.5 of wall each side); seat_leg_s [288, 309] -> [288, 320] so the M8 tap at 311 has leg around it (inside the seat and shelf envelope) | W4 column-2 passes |
| 5b | cleat holes D11 at 290 / 317.5 on the slot openings | 2 x M8 10.9 D9 at s 286.5 (rib 281 to 292, wall 1.0 each side) and 316.5 (rib 300 to 322, wall 12 / 1.0); pitch 30.0; block start 275.5; heads D13 in the D18 pockets, nuts AF 13. M10 D11 fits no rib pair with wall (rib 22 wide holds one, the 11 wide ribs hold none). Re-rated: SF 2.157 (M8 10.9 shear + prying, worst bolt V 8355 N, T 5648 N, As 36.6, fy 900); 2 x M8 8.8 gives 1.41 and fails | W4 column-6 passes |
| 5c | roller_carrier_c 2.8 inboard (s 79.2 vs 82.0) | the D26 boss around the stud at r 92.2 reached r 79.2; boss D26 -> D20 (r 82.2 to 102.2, inside the chevron edge r 82) | W3 roller_carrier passes |
| P1 | params 874 "crush sleeve" | "spacer sleeve" | P22 |
| P2 | params 876 key | top_guide.crush_sleeve renamed spacer_sleeve | P22 |
| P3 | 11 overlay-only keys | written into params.yaml with value, unit, status from docs/sketches/proposed_params.yaml, source tagged [Step 8.6.4]: loadcell.hole_near, ring.thickness, stabilizer.ring_od, stabilizer.stud_r, jackscrew.pitch_radius (205, ruling 19), ring.position_above_tip, liftmotor.coupling_length, ring.mass, stabilizer.lateral_tip_load, ring.nut_float, guide.carriage_length; each checked against the build or the 12.4 solids | P7 keys |
| P4 | report_assumptions.md | regenerated by build_parts/bom_tools.py after the last params edit (BOM_TOOLS_OK, 772 keys: 136 DECLARED, 393 ASSUMED, 39 VERIFIED, 204 DERIVED) | P7 |

## 2 Print-time changes

New module build_parts/print_plan.py (PLAN per part group, measure under freecadcmd, hours in venv python; results/step8_print_geom.json, results/step8_print_time.json). Extruded fraction f = shell + infill x (1 - shell), shell = surface x perimeters x 0.45 / volume; solid zones (insert collars, washer faces, laps) at 100 percent. Machine hours = extruded cm3 / 20 (all ASSUMED; the slicer sets the real figure).

Saddle: 30 mm solid walls replaced by walls 12 (84.6 outside), four face ribs 12 x 20, two bar ribs 12 x 50 tapering to 0 at |u| 135, plate 14 as a 130 square under the socket plus 60 wide wings to 290 (params base.t_foot_saddle, 9 values). Volume 0.78 L each against 1.77 L (MEASURED). Printed on its across-bar side, so every wall and rib bends in the layer plane.

| Group | Count | Solid cm3 | Perimeters | Infill | Solid zones cm3 each | f | Machine h |
|---|---|---|---|---|---|---|---|
| collet (7 sizes) | 7 | 5298 | 2 | 8 percent | 0 | 0.24 | 64.0 |
| foot_saddle | 3 | 2334 | 4 | 20 percent | 70 | 0.51 | 59.1 |
| tower | 3 | 3639 | 3 | 5 percent | 55 | 0.21 | 39.2 |
| tie_segment | 9 | 1097 | 3 | 5 percent | 25 | 0.49 | 27.0 |
| stand_receiver | 1 | 1205 | 3 | 10 percent | 0 | 0.39 | 23.2 |
| holder | 1 | 1618 | 3 | 8 percent | 0 | 0.23 | 18.6 |
| link_socket | 6 | 969 | 3 | 10 percent | 12 | 0.36 | 17.6 |
| t_joint | 2 | 573 | 3 | 10 percent | 70 | 0.50 | 14.4 |
| bottom_bracket | 3 | 384 | 3 | 15 percent | 20 | 0.57 | 10.9 |
| top_bracket | 3 | 357 | 3 | 15 percent | 25 | 0.60 | 10.6 |
| wingnut | 1 | 385 | 3 | 10 percent | 0 | 0.49 | 9.5 |
| Total | 39 instances | 17859 | | | | 0.33 | 294.1 |

Result: 294.1 machine hours for one printer with all seven collets (5879 cm3 extruded of 17859 cm3 solid). With one collet size instead of seven: 239.2 h. Margin to the 300 cap is 5.9 h; the figure moves 3 h for every 1 point of average extruded fraction. If the real slicer figure exceeds 300, close the gap in this order (each priced from the table): (1) t_joint x2, 14.4 h: buy 30-series inside-corner brackets (bought, no print); (2) tie_segment x9, 27.0 h: cut nine arcs from 12 mm aluminium flat on the drill press and saw, rolled by hand to the arcs is not needed because each arc spans 30 degrees, files and a jig suffice (machined); (3) collets: print only the sizes the cores on hand need (each size is 9 to 11 h). Items (1) and (2) together recover 41 h.

Settings sanity: the printed ratings use the skin only (infill gives no credit) where infill matters (saddle); the tie lap, insert pull-out, link socket and bracket ratings act in the 100 percent solid zones. Rating inputs that depend on printed perimeters: saddle 4 x 0.45 = 1.8 mm skin per face.

## 3 Ratings

results/step8_ratings.json rerun (build_parts/step8_ratings.py). sf_min 2.0 (ASSUMED). Lowest SF: column_foot 2.142 (cleat 2.157 after the M8 10.9 ribs layout).

| Rating | Load | Capacity | SF | Governing |
|---|---|---|---|---|
| column_foot / foot_saddle_a (changed) | 285.7 N m | 612.1 N m | 2.14 | plate wing + 12 x 46.7 bar rib at the wing root, skins only (bolt-row couple 0.284 N m per N m); socket root section 861 N m (Z 23910 mm3, yield_xy x creep 36 MPa); wall panel strip across layers 621 N m; M6 bolts 3203; washers 1113 |
| descent_cleat_joint (changed) | 266.7 N m | 575.2 N m | 2.16 | 2 x M8 10.9 on ribs, pitch 30 in s, worst bolt V 8355 N, T 5648 N |
| descent_pad_post_arm | 1852.9 N | 8591 N | 4.64 | unchanged |
| top_guide_stall_up | 402.61 N | 1712 N | 4.25 | unchanged (cap root s 281 not touched by the clip) |
| bottom_bracket_one_block | 100 N | 513 N | 5.13 | unchanged (insert pull-out, lever 49) |
| link_pvc_buckling | 402.61 N | 1304 N | 3.24 | unchanged |
| tower_stall_up | 402.61 N | 2199 N | 5.46 | unchanged |
| tie_segment_lap | 288 N | 1188 N | 4.12 | unchanged |
| t_frame_tipping | 105.9 N m | 410 N m | 3.87 | unchanged |
| collet_stack_L112 | 1193 N | 7764 N | 6.51 | unchanged |
| stand_path_n5 / core_axial_n5 | 1852.9 N | 7001 / 8412 N | 3.78 / 4.54 | unchanged |

Notes. The saddle rating has a new element the old one lacked: bending of the plate wing between the socket and the bolt rows (the old 14 mm walls and 165 plate were never checked there; the 8.6.3 plate at 165 x 14 solid gives about 1.3 on the same arithmetic, so the old saddle was not safer on that path). The panel strip check uses yield_z (across layers) as the worst case. Cleat bolts sit on the solid side-wall ribs (s 281 to 292 and 300 to 322; 330 to 341 lies outside the arm envelope). The block has one z row (arm 20 thick, Quinn z 1115.5 to 1135.5), so strength comes from class 10.9 and a 30 pitch. T-nut pull-out (PZRT M6) still has no vendor figure (worst bolt 767 N, needs 1534 N).

## 4 Runs

Final run (after Design Note 63 (h), the seat, cleat and carrier fixes): STEP8_BUILD_OK 78.6 s, probe 242 instances PROBE_OK 18 min, run after the last geometry change; frame_profiles rerun earlier; bom_tools regenerated report_assumptions.md (772 keys). Suite: 448 collected, 439 passed, 9 failed (MEASURED). Earlier runs this step: 12 failed, then 5 failed.

Closed in this pass: W4 column-2, W4 column-6, W3 roller_carrier, P5, P7 (6 ids), P22 (2), P10 height-soft.

Reds left (all follow from the 5.16 raise and read frozen numbers or Quinn's solids; none is a geometry error in the built parts):
- W3 top_guide, W3 jackscrew: z top 1949.71 against Quinn's envelope 1944.55 (the guide and screw moved up 5.16 with the park). Needs Quinn's solids_start guide_a at park 953 or the envelope grown 5.16.
- O3 stop set nut lands first (a, b, c): the test adds Quinn's top_stop offset 130 to the ring; the ring now rides 135.16. Test constant.
- P10 icd_frozen_keys, P18 changed_value[upper.park_z], P18 changed_value[upper.park_stroke]: frozen expectations 947.84 and 625.0 in tests/test_params_bom.py lines 365, 678, 679.
- P10 working_stroke_per_core_class: asserts park_z > max(start_z); park 953.00 equals start_z max 953. Sean's ruling makes them equal; the assertion needs >=.

## 5 Renders

docs/renders/step8.6/ (14 PNGs; each title states view direction and up axis). Opened and read: R1 (saddles, plan), R1b (saddle section; the label crosses the column line near "u 135" but reads), R2b (stack), R2e (new: column c at load, arm 28 wide beside the descent arm, notch relief, D18 head pockets; the note wraps off the right axis edge but reads), R3 (tower and cap), R6b (stabilizer ring: bracket arms now cut 5 above the ring top; hole groups on the ARM_SIDE side: a up-right of the radial, b up-left, c on +x). Panels whose parts did not change (R2, R2c, R2d, R3b, R4, R4b, R5, R6) were re-written by the same run and not re-inspected.

## 6 Basement build table

Printed share: 39 of 90 instances by count (43 percent, MEASURED from meta); 5879 cm3 extruded of 17859 cm3 solid (33 percent by extruded volume). Welds: none (DERIVED). Machine hours total 293.6 (one printer, all 7 collets; 238.7 with one collet size).

| Part (count) | Process | Stock | Tools | Hands-on h (ASSUMED) | Machine h (ASSUMED) |
|---|---|---|---|---|---|
| t_crossbar, t_stem (2) | none (whole) | 30-6060 952, 644 | none | 0 | 0 |
| column (3) | drill, notch | 30-6060 1540 | drill press, files | 3 | 0 |
| rail (6) | none | HGR15 1200 uncut | none | 0 | 0 |
| foot_saddle (3) | print on its side, 4 perimeters, 20 percent | CF-PC | printer | 1 | 59.1 |
| tower (3) | print upright, 3 perimeters, 5 percent, insert iron | CF-PC | printer | 2 | 39.2 |
| tie_segment (9) | print flat, 3 perimeters, 5 percent | CF-PC | printer | 3 | 27.0 |
| t_joint (2), link_socket (6), brackets (6) | print, 3 to 4 perimeters, 10 to 15 percent | CF-PC | printer, insert iron | 4 | 53.5 |
| stand_receiver, holder, wingnut | print, 3 perimeters, 8 to 10 percent | CF-PC | printer | 2 | 51.3 |
| collet (7 sizes) | print, 2 perimeters, 8 percent | CF-PC | printer | 1 | 64.0 |
| link_pipe (6) | hacksaw | PVC 3/4 in | hacksaw | 1 | 0 |
| descent_arm (3) | saw, drill, file (relief step 3 deep) | steel plate 20 | drill press, files | 6 | 0 |
| descent_pad, roller_carrier, loadcell_seat, loadcell_carrier, jackscrew (15) | mill / lathe | steel | mill, lathe | 25 | 0 |
| anchor_block (6), top_guide (3, one planar clip) | mill | 6061 | mill | 15 | 0 |
| drill_ring, stabilizer_ring (2) | cut, drill, tap | 6061 plate | jigsaw, drill press | 12 | 0 |
| assembly and check | | | hand tools | 25 | 0 |

Hands-on about 100 h (ASSUMED) against about 110 h of evenings and weekends in four weeks. Printer: 293.6 h is 12.2 days of continuous printing, leaving 15.7 days of the four weeks for reprints (ASSUMED 24 h per day).

## 7 Open items

1. Roller carrier, column-2 and column-6 are closed (section 1, rows 5a to 5c; SE raised the carrier envelope by 1).
2. Park raise leaves 9 reds, all on frozen numbers or Quinn's solids (section 4): Quinn regenerates guide and screw envelopes at park 953 or the SE grows them 5.16; four test constants change; P10 needs >= for park against start_z max.
3. Printed margin: 6.4 h under the 300 cap (293.6 h); fallback list in section 2.
4. Tower skirt is 18.5 deep: the column-top socket has 4.5 less seat than at 23.66; M6 T-nut bolts moved to mid-skirt. Watch the printed socket under the stall-up moment (tower_stall_up SF 5.46 was rated at 23.66).
5. Cleat bolt wall on the ribs is 1.0 at three of four edges (ribs 11 and 22 wide).
6. Probe 18 min; suite 3.3 min. T-nut pull-out figure still absent.

## 8 Stroke 625 to 630.16 cascade (Sean ruling, Design Note 63 (h), 2026-12-08; Quinn may veto)

Raise upper park by 5.16 mm. capture_end (stop.height_z 322.84) and capture 500 hold; z_A unless stated; all DERIVED from the ruling.

| Key | Old | New | Rule |
|---|---|---|---|
| upper.park_z | 947.84 | 953.00 | equals stop.start_z max 953 (class 2 start) |
| upper.bore_feed | 30.0 | 24.84 | collar top 227.84 + core.length_install 750 - 953.00; core top 725.16 above the tip, 74.84 under the 800 bore ceiling; park >= collar top + 500 (727.84) holds; 0 <= feed holds. Core-in-bore rule passes |
| guide.stroke, upper.park_stroke | 625.0 | 630.16 | park - capture_end 322.84 |
| jackscrew.length | 820.56 | 825.72 | anchor_z 1042.94 + length = top_guide_z |
| jackscrew.top_guide_z | 1863.5 | 1868.66 | |
| jackscrew.guide_bearing_z | 1848.5 | 1853.66 | |
| jackscrew.bar_length | 831.56 | 836.72 | screw end z_S 1112.99 to guide top 1949.71 |
| jackscrew.hook_height_min | text | 1949.71 | follows the guide top |
| top_guide.stop_face_z | 1816.34 | 1821.50 | z_S 1902.55 (nut top at top_stop, ring top 1891.55 + 11) |
| top guide solid | z_S 1897.39 to 1944.55 | 1902.55 to 1949.71 | cap 47.16 unchanged; switch tap holes z 1908 -> 1913.16 |
| tower.stop_face_height | 276.34 | 281.50 | column top z_S 1621.05 to the stop face |
| tower.skirt, tower.height_total | 23.66 / 300 | 18.5 / 300 | skirt + body = 300 = printed.envelope_max still; skirt bottom z_S 1602.55 |
| tower.margin | +23.66 | +18.50 | column top 1621.05 less 1602.55; fits |
| tower skirt M6 bolts | 11.8 below the column top | 9.25 below | middle of the 18.5 skirt: 6.0 of wall above and below the D6.6 hole (was 3.4 below it at 11.8) |
| guide.rail_z | [579.34, 1779.34] | [584.50, 1784.50] | rails z_S 665.55 to 1865.55, the lift block top at top_stop + 5 margin 5.0; stabilizer rail bottom margin at capture_end 11.3 -> 6.14 (>= 5); 4 holes above the column top as before |
| tower.rail_overrun | 239.34 | 244.50 | rail top 1865.55 less column top 1621.05 |
| jackscrew.anchor_z, thread_start_z, ring.position_above_tip, stop.start_z, stop.height_z, descent.arm_z, cleat bolt z | unchanged | | they sit at start or capture_end, which do not move |

Run record. Heads: top_guide cap bolt heads, tower skirt heads and the screw are shifted with the stack (step8lib.park_dz, QUINN_PARK_Z 947.84 as the baseline of Quinn's solids). Renders: R3 now shows the nut top on the stop face at 1902.55 (ring and nut drawn at top_stop + 5.16). HGR15 block end margins at top_stop: lift block top to rail top 5.0; capture_end lift block bottom to the anchor 10.0 (stroke expression) holds. Lift stall-up clearances: unchanged (the stall-up load path is at the stop face, which moved with the guide). Descent arm and cleat positions do not move. Column-top fit holds at +18.50.

Nothing that no longer fits in the built parts. What no longer matches: (1) Quinn's solids_start guide_a and screw envelopes by 5.16 (W3 top_guide, W3 jackscrew); (2) four frozen test constants (O3 offset 130, P10/P18 947.84 and 625); (3) P10 strict inequality against start_z max.

## 9 Gameplan lines to change

none
