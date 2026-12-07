## Corrections to the brief

1. **One file, not two.** Task 1 names `research/sean/cr_scratch/step84_work_order.md`; the output line names `step8.4_engineer_work_order.md`. The work order is section 1 of this file. The suite's naming test (W7) reads this path.
2. **"G1 S3 flange pocket" is row G2.** In research/quinn/cr_scratch/step12.2_manager_close.md section 3, G1 is receiver / receiver_spigot (one body twice, model-source, no action; the spigot is deleted at 12.4). The flange pocket is G2, drill_flange / v_insert, sketch-source ("Sean: S3 section only"). G11 is G5 (washer 0.172 into the nut seat), G12 is G6 (holder / receiver 0.125 against 0.2). S3 is frozen (Design Note 55 (2)) and no 8.5 / 8.6 part is the drill flange, so G2 has no part here. Disposition: closes with the freeze unless Sean wants a drill-flange model (section 4, row G2).
3. **Stand cross members are already ruled out.** `base.spare_extrusion` (DECLARED, Quinn): "not used: the 30-6060 star on the floor meets 0.143 at the low band without triangulation". No cross-member row. The spare 30 x 30 stays in stock.
4. **The load-cell seat is already through-bolted, and the carrier is already bolted.** `loadcell.seat_attach` (Design Note 48 addendum D2 B): 2 x M8 through the column tube with sleeves. Quinn's `loadcell_clamp_*` and `loadcell_clamp_low_*` solids are those bolt and sleeve sets. They are not parts. The carrier is bolted to the anchor block flank (Design Note 50 addendum, "Bolted"). Merging carrier and anchor block would reverse that ruling, so it is not proposed.
5. **The drive top end has no step.** Drill bevel, iris bevel, drill and iris pinions, support boxes and the flange are placeholders owned by Sean ("detail CAD after the handoff", research/quinn/sketch3d/placeholders.md). They are not in the replan section 2 list or the 8.5 / 8.6 rows. This work order does not cover them. Sean needs to give them a step or class them as Quinn's 12.1 top-end parts carried as bought (section 6.3, decision D2).
6. **Tray and drain plug lost their seat.** `tray.*` and `plug.*` sat on the deleted base plate. Section 2 does not list them. They are held for Sean at 8.7 and are not in this work order.
7. **The stand and the node wedges stack through the pad.** The 120 x 120 x 8 stand node pad covers the acute wedges' top faces in plan, from about x 30 to 60 and y 51.96 to 60 (DERIVED from solids_start.json bboxes, MEASURED by Quinn's build). Anything on the pad sits 8 above the wedges (`base.stand_node_size[2]` 8 DECLARED). A stand|wedge g_min 10 pair would test a bolted stack, so no such pair is set. The stand is held to the pad top by placement (W1).
8. **No `green_at_85` marker.** conftest.py allows green_at 4, 5, 6, 7, 8, 10, 12. The suite uses `green_at_8` for every discriminator and `green_at_4` for the invariants and controls (label rule). conftest.py is untouched.
9. **The probe that measures the STEP files is not written at 8.4.** Its contract (JSON keys per instance) is in the suite docstring. `tests/probes/probe_step8_parts.py` is the first 8.5 deliverable. The probe and the STEP files are absent, and that is the stub state.
10. **Frames.** Quinn's solids JSON is z_S (floor 0). Params heights are z_A. z_S = z_A + `jig.datum_a_above_floor` 81.05 (DERIVED). Every placement rule in the suite adds it.
11. **Coupling sleeve against the 42.3 face.** `liftmotor.coupling_sleeve_side` 42 (ASSUMED) wraps the standoffs in the 36 gap above the motor face. It does not wrap the 42.3 faceplate (DECLARED). No conflict. Noted on the coupling_sleeve row.
12. **Bottom-bracket print margin is 4.3 mm.** Quinn's two-block box is 295.7 tall (DECLARED, step12.4_engineer_layout.md Brackets) against 300 (`printed.envelope_max`, NEW, ASSUMED). The one-block redesign has to stay inside it.
13. **Lift motor brief superseded twice.** Brief item 2 and the first coordinator message carried a NEMA 17 envelope ASSUMED with a body length. Sean's correction governs: frame geometry DECLARED to NEMA ICS 16, body length unconstrained, a rear keep-out tested as clearance. The due text "envelope ASSUMED at 8.4" from the first message would now be wrong. Section 5 writes "Step 8.6 (Sean, motor model: holding torque, pull-out curve; frame DECLARED at 8.4)".
14. **The rear keep-out does not fit Quinn's bottom bracket.** Quinn's clash rows put `bottom_bracket_<x>` 10.00 below the 48-long motor placeholder at top_stop and 15.00 at load and park (MEASURED, out/clash_top_stop.json, clash_load.json, clash_park.json, pair bottom_bracket_a | liftmotor_a). A 95 keep-out from the mounting face runs 47 below that placeholder's back face (DERIVED). If the bracket's nearest face lies under the motor footprint, it sits 37.0 inside the keep-out at top_stop and 32.0 inside at load and park (DERIVED). The torsion box spans the footprint: box s 125 to 232, t +-59.7 against motor s 183.85 to 226.15, t +-21.15 (DERIVED). No other layout solid enters the keep-out (DERIVED, plan check against the solids_<pose>.json boxes; the stabilizer-ring hit in that check is its bounding box, ring r 165 against motor r 183.85 and up). Section 2 has the pick.

## 1 Work order summary

### 1.1 Parts by step and make method

The suite has 30 part rows: 12 at 8.5, 18 at 8.6 (DERIVED, `PARTS` in tests/test_step8_parts.py). They cover 80 instances: 26 at 8.5, 54 at 8.6 (DERIVED). The carrier is one more 8.5 row. It is a stock cut with an arithmetic deliverable and has no solid. The park pin (Design Note 55 (7)) and gear guard (Design Note 55 (8)) are not parts, and test_Z asserts that.

| Make method | 8.5 | 8.6 |
|---|---|---|
| Printed CF-PC (`printed.material_grade`) | node_wedge_acute, node_wedge_obtuse, foot_gusset, stand_receiver | top_bracket, bottom_bracket |
| Printed (Step 5 / 6 parts, extended) | collet (7 sizes), holder, wingnut | |
| Cut 8020 30-6060 | star_member_c, star_member_ab | |
| Steel tube / weldment | | column (x3), tie_ring, descent_arm (x3) |
| Machined | stand_node_pad (steel) | drill_ring (plate), stabilizer_ring (6061), roller_carrier, anchor_block and anchor_cover (6061), loadcell_carrier, loadcell_seat (steel L), top_guide (6061), descent_pad, coupling_sleeve (bent sheet) |
| Bought (cut or as-is) | washer (PTFE sheet), loadcell_box (enclosure), carrier (PA6 rod) | rail (HGR15 x6), jackscrew (Tr14x3 bar, ends turned), liftmotor (NEMA 17, frame DECLARED, body length open), link_rod (M8 x3) |

### 1.2 Work order

Keys are existing unless marked NEW (values in 1.4). "Quinn" means a Quinn-fixed key or solid (do not reopen). Build location is the module the suite checks for. "Closes" lists Step 2 record section 6 rows, Open Questions, gaps G-1 to G-7 and change-list rows (section 4).

| # | Part (qty) | Step | Make, stock | Params keys read | Interfaces to Quinn's fixed items | Build location | Closes |
|---|---|---|---|---|---|---|---|
| 1 | star_member_c (1) | 8.5 | 30-6060, from a 644, cut 559.96 square (C 560 saw, K-3) | `frame.members`, `profile.*`, `jig.datum_a_above_floor` | `base_member_c` (Quinn envelope), `stand_node`, `foot_plate_c`, `plywood_base`, `floor_pad_c` | new `build_parts/star.py` (frame.py builds the retired Step 6 rails) | T-041, T-042, T-018 (frame_profiles rebuild), T-039 / T-047 / T-050 (retire) |
| 2 | star_member_ab (2) | 8.5 | 30-6060, from the 468s, 377.68 long point, 30 deg mitre | `frame.members`, `base.layout` | `base_member_a/b` | `star.py` | as row 1 |
| 3 | node_wedge_acute (2) | 8.5 | printed CF-PC, hollow 5 mm walls, mid web | `base.node_brackets`, `base.node_bracket_leg` 100, `base.node_bracket_print_orientation`, `foot.m6_hole`, `hardware.tnut_*`, NEW `printed.envelope_max` | `node_bracket_acute_a/b` envelopes 100 x 86.6 x 60 (Quinn); member side slots z 15, 45 | new `build_parts/base_print.py` | T-044, G-1 (wedge rating), R2-13 |
| 4 | node_wedge_obtuse (2) | 8.5 | printed CF-PC | as row 3 | `node_bracket_obtuse_a/b` envelopes 173.2 x 50 x 60 | `base_print.py` | as row 3 |
| 5 | foot_gusset (6, one design, l and r merged) | 8.5 | printed CF-PC | `base.foot_gusset`, `base.foot_gusset_height` 100, `base.foot_gusset_s`, `base.foot_gusset_t`, `base.foot_gusset_print_orientation`, `foot.m8_hole` | `foot_gusset_l/r_<x>` envelopes 130 x 50 x 100; column side faces, foot plate overhang (2 x M8 each leg) | `base_print.py` | T-030 (envelope, with G-1 rating) |
| 6 | stand_node_pad (1) | 8.5 | steel plate 8, from the released blank (block-out r2 row 10), drilled 4 x 6.6 clearance (section 7, R-1) | `base.stand_node`, `base.stand_node_size`, `base.stand_node_tol`, NEW `base.stand_node_bolts` | `stand_node` (Quinn), C top slots x +-15, y +-25 | new `build_parts/stand.py` | R2-13, G-1, T-036 / T-049 (entry [0] fit), R2-16h [0] |
| 7 | stand_receiver (1) (**merge M-1**) | 8.5 | printed CF-PC | `receiver.*` (thread, register, key slot), `thread.*`, NEW `stand.form`, NEW `stand.envelope_r`, NEW `stand.height_max`, NEW `stand.print_orientation`, `stop.height_z`, `stop.g_stop` | `stand_node` pad top z_A 8; drill axis; receiver placeholder r 80 (Problem 3) | extend `build_parts/receiver.py` | R2-18a (key slot), R2-13, G-1, G-2, N5, T-036, T-038, Q2 / N6 / N13 / N15 bounds (Quinn answers by 8.5) |
| 8 | collet (7 sizes, one generator) | 8.5 | printed | `core.diameters`, `collets.*`, `collet.*`, NEW `collet.length` [96, 128], NEW `collet.segment_count`, NEW `collet.print_orientation` | none (inside the stand_receiver) | extend `build_parts/collet_family.py` (CJ_D iteration kept) | Q5, R2-18d, G-2 (length load cases), N19 (segments) |
| 9 | holder (1) | 8.5 | printed | `holder.*`, `cone.*`, `stop.collar_top_z`, NEW `fit.holder_receiver_gap`, NEW `holder.print_orientation` | none | extend `build_parts/holder.py` | G12 (G6), T-065 bound stays green |
| 10 | wingnut (1) | 8.5 | printed, geometry change not expected | `nut.*` (press pads `nut.pad_*`), NEW `nut.print_orientation` | clear of `base_member_*`, `stand_node` (g_min 10) | `build_parts/nut.py` (re-export to output/step8) | R2-18b, G11 (G5) |
| 11 | washer (1) | 8.5 | PTFE sheet, cut | `washer.*`, `nut.washer_pocket_depth` | none | `build_parts/washer.py` (re-export) | G11 (G5) |
| 12 | loadcell_box (1, with the enable lamp: **merge M-6**) | 8.5 | bought enclosure, 4 wood screws into the plywood | `loadcell.box`, `loadcell.box_xy`, `loadcell.box_mass`, `base.plywood` | `plywood_base` top z_S 19.05; clear of `foot_plate_c`, `foot_gusset_l_c/r_c`, `base_member_c`, `floor_pad_c` | `stand.py` (envelope solid) | Decision 6, R2-11 lamp hardware (moved forward from 8.6), G-6 (hardware half) |
| 13 | carrier (stock, no solid) | 8.5 | PA6 rod, cut | `carrier.*`, `liner.*`, NEW `collet.length` | none | slice arithmetic, written back to `carrier.length` source | Q4, Q6, Q10 (slice arithmetic on the longer collet) |
| 14 | column (3, weldment: tube, foot plate, top stub: **merge M-7**) | 8.6 | steel tube 60 x 60 x 4, 1965.40 (block-out r2 row 1), plate 210 x 210 x 10, stub 40 | `frame_upper.radius` 290, `frame_upper.foot`, `frame_upper.foot_bolts_a/b/c`, `frame_upper.member_wall`, `foot.m8_hole`, `loadcell.hole_near`/`hole_far`, NEW `guide.rail_bolt_pitch`, NEW `guide.rail_bolt_end`, NEW `guide.rail_bolt_tap_drill` | `frame_upper_<x>`, `foot_plate_<x>`, `tie_post_<x>` (Quinn) | new `build_parts/frame_upper.py` | T-031 (8 x M8 on the slot lines, 24 of 24), G-4 (rail mounting), R2-16g (foot rating) |
| 15 | tie_ring (1, weldment: 2 flanges, 2 webs: **merge M-8**) | 8.6 | S355 plate 5 (OD 652 / ID 400), strip 3 (1370 / 2140 cut) | `frame_upper.tie_plate_r_out` 326 (Quinn), `frame_upper.tie_plate_r_in` 200, `frame_upper.top_tie_z`, `frame_upper.tie_*` | `top_tie_plate` (Quinn); column-top cut-outs | `frame_upper.py` | replan section 2 "tie ring box at r_out 326" |
| 16 | rail (6: 3 x 701.4, 3 x 762.8) | 8.6 | HGR15 1200, bought, cut (Decision 3) | `guide.rail_length`, `guide.rail_length_low`, NEW `guide.rail_bolt_*` | `rail_<x>`, `rail_low_<x>` (Quinn, s 245 to 260) | `frame_upper.py` | N17, G-4, T-037 |
| 17 | drill_ring (1: ring, 3 lobes, 3 nut housings: **merge M-3**) | 8.6 | machined plate 12 (`ring.thickness` ASSUMED) | `ring.*` (`ring.nut_mounting`, `ring.nut_screw_*`, `ring.lobe_*`, `ring.clearance_bore`), `link.radius`, `link.count`, NEW `ring.r_max_at_rail` 235, NEW `link.ring_hole_drill`, NEW `ring.nut_screw_tap_drill`, NEW `ring.bracket_bolt_hole` | `ring` containment (Quinn), rail face s 245, `link_90/210/330`, `carriage_<x>` | new `build_parts/ring.py` | N1 (outline), placeholders.md `ring` link holes, R2-18c (nut on the ring), W item ring 2.97 kg |
| 18 | top_bracket (3) | 8.6 | printed CF-PC | `top_bracket.*`, `guide.block_bolt_cbore`, `printed.*`, NEW `guide.block_bolt_hole`, NEW `guide.block_bolt_pattern`, NEW `ring.bracket_bolt_hole` | `carriage_<x>` (HGH15CA, one block, Quinn), `top_bracket_<x>` envelope 42 x 80.4 x 119.4 | new `build_parts/ring_brackets.py` | G-3, R2-4 (detailing), R2-16j torque route |
| 19 | bottom_bracket (3, one HGH15CA each) | 8.6 | printed CF-PC | `bottom_bracket.*`, `guide.stab_block_count` 1, `printed.k_rot_flange_twist`, `liftmotor.body` (DECLARED), NEW `liftmotor.rear_keepout`, NEW `guide.block_bolt_*`, NEW `ring.bracket_bolt_hole` | `stab_carriage_<x>` (Quinn draws two blocks; one is built, Design Note 55 (4)), `bottom_bracket_<x>` envelope 107 x 119.4 x 295.7, `camera` between the feet | `ring_brackets.py` | G-3, N18, F-4, R2-15f; **rear keep-out conflict** (Correction 14, section 2) |
| 20 | stabilizer_ring (1) | 8.6 | 6061-T6 plate 20, machined | `stabilizer.*`, `link.*`, NEW `link.stab_hole` 9 | `stabilizer_ring` placeholder, `link_*` | new `build_parts/stabilizer.py` | placeholders.md `stabilizer_ring`, W item 2.85 kg |
| 21 | roller_carrier (3) | 8.6 | steel 10, machined | `stabilizer.carrier_*`, `stabilizer.stud_*` | `roller_carrier_<x>` | `stabilizer.py` | R2-17f (KRE32 stud on the carrier) |
| 22 | anchor_block and anchor_cover (3 + 3) | 8.6 | 6061 block 56 x 42 x 30, machined | `jackscrew.anchor_*`, `jackscrew.pitch_radius`, `liftmotor.bolt_pattern` 31.0, `liftmotor.pilot` 22.0 x 2.0 (DECLARED, NEMA ICS 16) | `anchor_<x>` (z +79.44), `rail_low_<x>` (12 at s 233, MEASURED Quinn layout) | new `build_parts/lift_stack.py` | R2-2, R2-17b |
| 23 | loadcell_carrier (3) | 8.6 | steel, machined (web, pad, foot) | `loadcell.foot_*`, `loadcell.web_*`, `loadcell.carrier_*` | `bracket_anchor_<x>`, `loadcell_foot_<x>` | `lift_stack.py` | R2-2, R2-17a |
| 24 | loadcell_seat (3) | 8.6 | steel L (leg and shelf one piece) | `loadcell.seat_*`, `loadcell.clamp_*`, `loadcell.sleeve` | `loadcell_seat_<x>`, `loadcell_seat_leg_<x>`; column bolt holes | `lift_stack.py` | R2-17a, G-5 cable start |
| 25 | top_guide (3: guide block, guide bracket, stop plate, stop sleeve, home-switch mount: **merge M-4**) | 8.6 | 6061, machined | `jackscrew.guide_*`, `jackscrew.stop_*`, `jackscrew.top_stop_overtravel`, `jackscrew.top_guide_z`, NEW `liftload.f_stall_up` | `guide_<x>`, `bracket_guide_<x>`, `stop_sleeve_<x>`, `home_switch_<x>`, `tie_post_<x>` | `lift_stack.py` | G-7, R2-1 (top stop rated to 409.44 N per screw) |
| 26 | descent_arm (3, weldment: arm, cleat, post: **merge M-5**) | 8.6 | steel flat 40 x 20 | `descent.arm_z`, `frame_upper.descent_arm_*`, `descent.pad_*` | `descent_arm*`, `descent_stop_post*` | `lift_stack.py` | R2-10, R2-16a, R2-16d, T-045, T-033 |
| 27 | descent_pad (3) | 8.6 | steel, machined, shimmed coplanar 0.05 | `stop.pad_thickness`, `descent.pad_coplanar_tol`, `stop.height_z`, `ring.position_above_tip` | `descent_stop*` | `lift_stack.py` | R2-10, N7 (pads), T-045 |
| 28 | jackscrew (3) | 8.6 | Tr14x3 bar, bought, cut 831.56, journals turned | `jackscrew.*`, NEW `jackscrew.bar_length` | `screw_<x>`, `screw_end_<x>` | `lift_stack.py` | R2-6a, R2-17d (vendor nut mass) |
| 29 | coupling_sleeve (3) | 8.6 | steel sheet 1, bent | `liftmotor.coupling_sleeve_*`, `liftmotor.coupling_length` | `coupling_sleeve_<x>` | `lift_stack.py` | R2-15b |
| 30 | liftmotor (3) | 8.6 | bought NEMA 17; frame DECLARED (face 42.3, M3 on 31.0, pilot 22.0 x 2.0, shaft 5); body length open | `liftmotor.body`, `liftmotor.bolt_pattern`, `liftmotor.pilot`, `liftmotor.shaft_od`, `liftmotor.coupling_length`, NEW `liftmotor.rear_keepout` | `liftmotor_<x>` placeholder (Sean S2/S3), mounting face z_S 1087.99 (DERIVED = Quinn top face, MEASURED) | `lift_stack.py` (frame solid and keep-out prism) | frame closed here; R2-7a, R2-8, R2-9, Q8, DN23-a model values **pending, due Step 8.6** |
| 31 | link_rod (3) | 8.6 | M8 rod class 4.6, bought, cut 742 | `link.*` | `link_90/210/330` (Quinn) | `ring.py` (rod solids for the hole tests) | R2-14 (link replaces the hexapod), ring and stabilizer link holes |

N3 (lit_review flag for this phase): **no**. The detailed design runs on Quinn's fixed layout and on catalogue values cited per key. No new technical claim needs a primary source. This closes N3 (section 5, item 3).

### 1.3 Merges (Sean's manufacturability concern)

Each merge removes parts from Quinn's model or from the Step 2 record. Sean approves each one with the work order.

| ID | Merge | Parts out | Basis |
|---|---|---|---|
| M-1 | Collet stand and receiver into one printed `stand_receiver`: the threaded receiver cup rises from a flange bolted to the stand node pad | separate stand, receiver spigot, D200 shoulder, 4 x M5 shoulder bolts (`receiver.shoulder_*`) | Quinn receiver note items 1 to 3 (nothing below the collet needs to be steel); the receiver already holds collet, holder and nut |
| M-2 | Foot gusset l and r: one design printed six times | one design | mirror-symmetric web, flipped at fitting |
| M-3 | Drill ring, three lobes and three nut housings in one machined plate; the brass nut floats under the ring on its three shoulder screws (`ring.nut_mounting`) | 3 lobes, 3 housings | `ring.nut_screw_*` already seat the nut on a counterbore floor; float 0.5 and play 0.05 re-checked at 8.6 (R2-18c) |
| M-4 | Top-guide block, guide bracket, stop plate, stop sleeve and home-switch mount: one machined `top_guide` per column | 12 parts (4 x 3) | G-7 rating carried in one body |
| M-5 | Descent arm, cleat and post: one weldment per column; the pad stays separate for shimming | 6 parts | `descent.pad_coplanar_tol` 0.05 needs a loose pad |
| M-6 | Enable lamp in the load-cell box lid | lamp bracket | box beside foot c (Decision 6) |
| M-7 | Column tube, foot plate and column-top stub: one weldment per column | one part design for 9 pieces | `frame_upper.member_material` (moment-fixed welded foot) |
| M-8 | Tie ring flanges and webs: one weldment | one part design for 4 pieces | S355 welded box |
| M-9 | Star members A and B: one part design | one design | identical mitred cut |

Not merged: anchor block and load-cell carrier (bolted, Design Note 50 addendum); anchor cover (clamps the bearing outer races); roller carriers (removable to pass the 177.8 head at assembly, `stabilizer.ring_id` source); collets (seven sizes from one generator).

### 1.4 NEW keys proposed (31; written back at 8.5 / 8.6, each tested by W10; the fix pass adds 22, section 6.4)

| Key | Value | Status | Source | Written at |
|---|---|---|---|---|
| `printed.envelope_max` | 300 mm | ASSUMED | Quinn step12.4_engineer_layout.md Brackets: "All at most 300 (asserted)" | 8.5 |
| `printed.density` | 1250 kg/m3 | ASSUMED | Quinn step12.1b_loftsman/materials.py CFPC rho (step8.2_engineer_w_restatement.md Correction 5) | 8.5 |
| `layout.g_min` | 10 mm | DECLARED | Quinn 12.4 acceptance: "no pair below g_min 10" | 8.5 |
| `w.moving_mass` | 63.668 kg | DERIVED | step8.2_engineer_w_restatement.md section 1 | 8.5 |
| `rating.sf_min` | 2.0 | ASSUMED | 8.4 working value; Sean rules at 8.5 | 8.5 |
| `stand.form` | text, merge M-1 | ASSUMED | this work order M-1 | 8.5 |
| `stand.envelope_r` | 80 mm | ASSUMED | receiver placeholder r 80 (solids_start.json `receiver` bbox +-80, MEASURED) | 8.5 |
| `stand.height_max` | 250 mm | ASSUMED | `printed.envelope_max` 300 less 50 | 8.5 |
| `stand.bolt_pattern` | VOID (section 7, R-1): the stand flange takes the `base.stand_node_bolts` set | | | |
| `stand.bolt_tap_drill` | VOID (section 7, R-1): the pad is drilled clearance, `foot.m6_hole` 6.6 | | | |
| `stand.print_orientation` | flange face on the bed, axis along printer Z | ASSUMED | 8.4 working value | 8.5 |
| `base.stand_node_bolts` | 4 x M6 ISO 4762 at x +-15, y +-25 through the stand flange and the pad into roll-in T-nuts in C's top slots (one set; no A, B slot bolts); heads in the plinth cavity, driven through the receiver floor hole with the collet out | ASSUMED | Designer re-check R-1 (head r 34.15 inside the r 40 floor hole, DERIVED) | 8.5 |
| `collet.length` | [96, 128] mm | ASSUMED | Quinn receiver note item 4 (3 to 4 x 32) | 8.5 |
| `collet.segment_count` | 12 | DERIVED | = `collet.slit_count` 12 | 8.5 |
| `collet.print_orientation` | large end on the bed, axis along printer Z | ASSUMED | 8.4 working value | 8.5 |
| `holder.print_orientation` | flange face on the bed | ASSUMED | 8.4 working value | 8.5 |
| `nut.print_orientation` | skirt bottom on the bed | ASSUMED | 8.4 working value | 8.5 |
| `fit.holder_receiver_gap` | 0.2 mm | DECLARED | S1 declared G 0.2 (step12.2_manager_close.md G6) | 8.5 |
| `ring.r_max_at_rail` | 235 mm | DECLARED | Notes from Quinn 2026-12-07 item 4 | 8.6 |
| `link.ring_hole_drill` | 8.3 mm | ASSUMED | M8 helical-coil insert tap drill, catalogue class (not fetched) | 8.6 |
| `link.stab_hole` | 9.0 mm | DECLARED | placeholders.md `stabilizer_ring` "three link holes D9" | 8.6 |
| `ring.nut_screw_tap_drill` | 4.2 mm | ASSUMED | ISO M5 tap drill (`ring.nut_screw_thread_d` 5) | 8.6 |
| `ring.bracket_bolt_hole` | 5.5 mm | ASSUMED | M5 clearance, medium (bracket forms: M5 through-bolts) | 8.6 |
| `guide.block_bolt_hole` | 4.5 mm | ASSUMED | M4 clearance, medium | 8.6 |
| `guide.block_bolt_pattern` | [26, 26] mm | DECLARED | `guide.block_bolt_cbore` source "B 26 x C 26" | 8.6 |
| `guide.rail_bolt_pitch` | 60 mm | ASSUMED | HGR15 catalogue P 60 (catalogue class, not fetched) | 8.6 |
| `guide.rail_bolt_end` | 20 mm | ASSUMED | HGR15 catalogue E 20; the cut end takes 21.4 (upper) and 22.8 (lower) (DERIVED) | 8.6 |
| `guide.rail_bolt_tap_drill` | 3.3 mm | ASSUMED | ISO M4 tap drill; M4 tapped in the 4 mm tube wall (`frame_upper.member_wall` 4), 5.7 threads (DERIVED) | 8.6 |
| `jackscrew.bar_length` | 831.56 mm | DERIVED | step2_lift_decision.md 6.1 R2-6a | 8.6 |
| `liftload.f_stall_up` | 409.44 N | DERIVED | S3 r14 `f_stall` at T 0.6, mu 0.15 (step2_lift_decision.md 6.1 R2-1) | 8.6 |
| `liftmotor.rear_keepout` | 95 mm, from the mounting face, 42.3 square | ASSUMED | section 2: longest common NEMA 17 body 60 + rear connector 15 + cable bend 20 (keep-out depth, not a body length) | 8.6 |

Changed existing keys (docs/sketches/proposed_params.yaml, promoted with the write-back): `liftmotor.body` 42 ASSUMED to 42.3 DECLARED; `liftmotor.bolt_pattern` 31 to 31.0 DECLARED; `liftmotor.pilot` [22, 2] DECLARED; `liftmotor.shaft_od` 5 DECLARED; all four with the source "NEMA ICS 16, frame 17". `liftmotor.length` 48 goes VOID (NO ROLE): body length is not constrained, and the keep-out takes its place. Rail hole counts from these keys: 12 per upper run, 13 per lower run (DERIVED; control test_control_rail_hole_count_arithmetic).

### 1.5 Step 6 / 7 modules this work order retires (write-back at 8.5)

`build_parts/base.py` (base plate), `frame.py` and `frame_profiles.py` (R1 rails; replaced by `star.py`, T-018 rebuilt from it), `bracket.py` (purchased and printed corner brackets, replaced by the node wedges), `foot.py` (bolt-down foot; free-standing), `stop.py` (column-face stop; replaced by descent_pad), and the Step 7 assembler's base instances. `tnut.py` stays (M6 roll-in T-nut, node wedges and pad). Their tests retire as rows in the 8.5 test-retirement list (T-040, T-052 to T-055).

## 2 Motor dependency

Sean, 2026-12-07 (correction): NEMA 17 is a standard frame, so its geometry is DECLARED. The body length is open, and the space behind the back face stays clear for wiring.

| Key | Value | Status | Source |
|---|---|---|---|
| `liftmotor.body` (faceplate square) | 42.3 mm | DECLARED | NEMA ICS 16, frame 17 (Sean, 2026-12-07) |
| `liftmotor.bolt_pattern` (M3 holes, square) | 31.0 mm | DECLARED | NEMA ICS 16, frame 17 |
| `liftmotor.pilot` (boss diameter, height) | 22.0, 2.0 mm | DECLARED | NEMA ICS 16, frame 17 |
| `liftmotor.shaft_od` | 5 mm | DECLARED | NEMA ICS 16, frame 17 |
| `liftmotor.length` | 48 (was ASSUMED) | VOID | body length not constrained (Sean) |
| `liftmotor.rear_keepout` (NEW) | 95 mm from the mounting face, 42.3 square | ASSUMED | below |

**Rear keep-out, 95 mm (ASSUMED).** Longest common NEMA 17 body 60 (catalogue lengths 34, 40, 48, 60 are the common range; 60-class bodies such as the 17HS24 type) + rear connector and strain relief 15 + cable bend 20 (about 4 x a 5 mm lead, against `loadcell.cable_bend_r` 15 at 3 x for a 5 mm lead). Catalogue values were not fetched. Measured from the mounting face (z_S 1087.99 at all poses, DERIVED = `jackscrew.anchor_z` + 81.05 - `liftmotor.coupling_length` 36), the zone runs down to z_S 992.99. It is a clearance test (W11): the probe builds `motor_keepout_<x>` and every built instance and the nearby Quinn solids (load cells, stabilizer carriages, both rail runs, columns, camera, link rods) must be strictly outside it at all five poses.

**Conflict (Correction 14).** Quinn's bottom bracket is 37.0 inside the keep-out at top_stop and 32.0 inside at load and park (DERIVED from MEASURED clash distances 10.00 and 15.00 and the 48 placeholder).

Pick: **lower the torsion-box top by 37.0, `bottom_bracket.box_up` 81.2 to 44.2 above the carriage top (DERIVED).** The bracket then keeps the 10 g_min under a 95 zone at top_stop and stays inside Quinn's envelope, so W3 holds. The stiffness change is computed at 8.6 and goes to Quinn as a note, with the F-4 one-block estimate (low band 0.109 against 0.143, N18). This is a stop point for Sean at the 8.4 gate.

Rejected alternatives:
- Notch the box top under the motor footprint only: it opens the closed torsion section that carries the 23.0 % term.
- Shorten the keep-out with a side-exit connector (about 75): it still intrudes 17 at top_stop and takes away the wiring room Sean asked for.

**Still pending for Sean, due Step 8.6:** model-specific values only, holding torque and pull-out curve, for R2-7a, R2-8, R2-9 (step2_lift_decision.md 6.1), Q8 and DN23-a (Open Questions). The frame geometry is not pending. At W 63.67 kg the capture lift needs 72.7 percent of 0.6 N m and 96.9 percent of a 0.45 N m class (DERIVED, step2_lift_decision.md 6.2). A model below 0.45 N m reopens R2-7a before 8.7 purchasing.

Parts and tests that read the motor (each message carries "[lift motor: NEMA 17 frame DECLARED (NEMA ICS 16), body length open behind the rear keep-out]"):

| Part / test | What reads it |
|---|---|
| liftmotor (row 30): W1 face 42.3, bolt square 31.0, pilot 22.0, shaft 5, mounting face z | the frame solid |
| W11 a, b, c | `motor_keepout_<x>` empty of every part at every pose |
| bottom_bracket (row 19) | W11 (keep-out); W2 to `coupling_sleeve_<x>` |
| anchor_block (row 22) | standoff holes on the 31.0 square (pilot unseated, section 6.2 row 22) |
| coupling_sleeve (row 29) | 36 gap above the face |
| W8 | the four frame keys DECLARED, source NEMA ICS 16 |

## 3 Suite

Counts and test list in this section are the first draft. Section 6.5 gives the fix-pass suite (171 collected, 152 red, 19 green).

`tests/test_step8_parts.py`. It reads layered params (params.yaml, then docs/sketches/proposed_params.yaml for keys params.yaml lacks), Quinn's `research/quinn/sketch3d/out/solids_<pose>.json`, `output/step8/<part>.step`, `results/probes/step8_parts.json` and `results/step8_ratings.json` (contract in the docstring).

| Test | Per | What it checks | Count |
|---|---|---|---|
| W0 | part | module present, STEP present, probe entry per instance, valid, one solid, volume > 0 | 30 |
| W1 | part | placement datums against params and the layout (eq / le / ge, tolerance per rule) | 29 |
| W2 | part | min distance over the five poses >= `layout.g_min` 10 (pairs below) | 16 |
| W3 | part | built bbox inside Quinn's envelope (union of the layout solids, start pose, tol 0.5); stand and box from keys | 25 |
| W4 | hole callout | diameter and count, pitch / radius / plan points, coaxial with the mating part's holes (0.2) | 16 |
| W5 | printed part | print bbox <= `printed.envelope_max` 300; print orientation equals the params text | 9 |
| W6a | one | W with the rebuilt ring, stabilizer ring, carriers, top and bottom brackets swapped in <= `w.moving_mass` 63.668 kg | 1 |
| W6b | one | every fixed part (outside W) has a mass in the probe: the fixed-mass list is named per part | 1 |
| W7 | one | no LANG_BANNED word in this file, the suite or the NEW key names (invariant) | 1 |
| W8 | one | motor frame keys DECLARED to NEMA ICS 16 (42.3, 31.0, 22.0 x 2.0, 5) | 1 |
| W9 | rating | capacity >= `rating.sf_min` x load, load >= the params load (7 ratings below) | 7 |
| W10 | NEW key | key written back with status and source | 31 |
| W11 | motor | rear keep-out `motor_keepout_<x>` empty of every part and the nearby Quinn solids at all poses | 3 |
| Z (2), controls (11) | | layout and clearance ids resolve in Quinn's solids or the table; Quinn's printed envelopes fit 300; no park-pin or guard part; stub gate names the part; envelope, clearance, placement, holes, print, W rollup, banned word, rail hole count, keep-out and motor frame: good passes, planted bad fires | 13 |

Clearance pairs (W2, g_min 10, every pose): star_member_c | loadcell_box; foot_gusset_l_c, foot_gusset_r_c | loadcell_box; wingnut | base_member_a/b/c, stand_node; loadcell_box | foot_plate_c, foot_gusset_l_c/r_c, base_member_c, floor_pad_c; tie_ring | drill_ring, top_bracket_a/b/c; drill_ring | rail and rail_low a/b/c, frame_upper a/b/c, carriage a/b/c, top_tie_plate; top_bracket_x | rail_x, frame_upper_x, screw_x, anchor_block_x, top_tie_plate, tie_post_x, top_guide_x; bottom_bracket_x | coupling_sleeve_x, frame_upper_x, rail_low_x, rail_x, screw_x, camera, loadcell_seat_x, descent_arm_x; stabilizer_ring | frame_upper, rail, rail_low, screw, descent_arm (a/b/c); anchor_block_x and anchor_cover_x | rail_low_x, rail_x, frame_upper_x, top_bracket_x, descent_arm_x; loadcell_carrier_x | rail_x, rail_low_x, top_bracket_x, descent_arm_x; loadcell_seat_x | rail_low_x, rail_x, stab_carriage_x, bottom_bracket_x, descent_arm_x; top_guide_x | carriage_x, top_bracket_x, rail_x; descent_arm_x | rail_x, rail_low_x, carriage_x, stab_carriage_x, bottom_bracket_x, stabilizer_ring, loadcell_seat_x, link_90/210/330; jackscrew_x | rail_x, rail_low_x, frame_upper_x; coupling_sleeve_x | bottom_bracket_x. The motor body has no pairs; W11 keeps the zone behind its face empty. Mating contacts are left out of the pairs: bracket on block, bracket on ring, nut flange on the stop sleeve at top_stop, ring on the pads at the stop, pad on member tops.

Ratings (W9): stand_path_n5, node_wedge_n5, core_axial_n5 (8.5, load `stop.rated_load` 1852.90 N DERIVED); descent_pad_post_arm, column_foot (8.6, 1852.90 N); top_guide_stall_up (8.6, `liftload.f_stall_up` 409.44 N); bottom_bracket_one_block (8.6, `stabilizer.lateral_tip_load` 100 N ASSUMED).

**Run (MEASURED, 2026-12-07, D: venv, `-p no:cacheprovider`).** tests/test_step8_parts.py: **182 collected, 169 failed, 13 passed** on stubs. Every discriminator is red. Each part-level failure names the part: "part <id>: MISSING module build_parts/<module>.py" for new modules, "part <id>: MISSING built STEP output/step8/<id>.step" for the five existing modules (receiver, collet_family, holder, nut, washer). Ratings fail "rating <id> (Step n; closes ...): MISSING results/step8_ratings.json". W10 fails "ABSENT FEATURE: params key <k> (NEW at 8.4, write-back at Step n)". W8 fails on `liftmotor.body` 42 against 42.3 and on ASSUMED status (standard dimensions). W11 fails "motor_keepout_<x> (part liftmotor_<x>): MISSING probe". The 13 passing tests are W7 and the 12 invariants and controls. Run time 22 s (MEASURED).

**Existing tests untouched (MEASURED).** `pytest --collect-only -q tests` before the new file: 663 collected. After: 845 collected (663 + 182); with tests/test_step8_parts.py removed from the listing, 663 node ids, identical (diff empty). Logs: D:/Unleashed Robotics/_scratch/cutjig/open4/e84/collect_before.txt, collect_after.txt, run2.txt.

## 4 Change-list holds (step83_change_list.md section 5, rows held at 8.4, 8.5 or 8.6)

| Row | Hold | Disposition |
|---|---|---|
| T-001 | icd.stop_rating (R2-16d), icd.column_foot_moment (R2-16g) at 8.6 | Test here: W9 descent_pad_post_arm, column_foot. Write-back at 8.6: `stop.rated_load` source names the component rating; `icd.column_foot_moment` value |
| T-004 | allocations at 8.5 / 8.6 (R2-16h, G-4) | Write-back: `icd.coaxiality_chain` [0], [1] at 8.5 (pad on C, collet in stand_receiver; W1 stand axis_r), [2], [3] at 8.6 (rail to column, HGH15CA; W4 rail holes) |
| T-006 | rating at 8.6 (R2-16a); sentence held N8 | Test here: W9 descent_pad_post_arm. Sentence stays HELD N8 |
| T-018 | pending 8.4: results/frame_profiles.json rebuild | Write-back at 8.5: frame_profiles rebuilt from `star.py` (C 559.96, A/B 377.68); test_P5 goes green then |
| T-029 | Step 7 MEASURES map, re-based in the 8.4 suite | Replaced by W1 to W3 for the 12.4 parts. RETIRE row at 8.5 with the Step 7 assembly |
| T-030 | replacement: foot gusset envelope and N5 rating (G-1) | Test here: W3 foot_gusset, W5 foot_gusset, W9 stand_path_n5, node_wedge_n5 |
| T-031 | replacement: foot plate on the slot lines, 24 of 24 bolts in slots | Test here: W4 column "foot plate 8 x M8 clearance on the member top slot lines" (plan points `frame_upper.foot_bolts_a/b/c`, 3 x 8 = 24) |
| T-032 | strap clearance, 8.4 suite named | Named write-back: no strap solid in 12.4 (MEASURED, solids_park.json has no strap or handle id); A1e loses its measure when probe_poses retires at 8.5 (T-052); Sean to rule at the 8.4 gate: measured at 8.7 assembly, or RETIRE with R2-16c (section 6.3, D6) |
| T-033 | rewrite at 8.6 with the stop-path measure (G-3) | Write-back at 8.6: test_A2c rewritten (stop path holds no printed member); W9 descent_pad_post_arm carries the load |
| T-036 | rewrite at 8.5 with the stand fit measures | Write-back at 8.5: test_A3b key/pin rewritten on pad to C and collet to stand_receiver; W1 stand_node_pad and stand_receiver axis_r here |
| T-037 | rewrite at 8.6 with rail and carriage fit (G-4) | Write-back at 8.6; W4 column / rail holes here |
| T-038 | replacement: stand, pad T-nut joint and wedges rated to N5 1852.90 N (G-1) | Test here: W9 stand_path_n5, node_wedge_n5 |
| T-039 | pending 8.4: renamed at 8.4 with a RETIRE row | RETIRE at 8.5 when star.py exists (test_P6_split_ids reads the name; renamed in the same change). Replaced by W0, W1, W3 star_member_c / star_member_ab |
| T-040 | Step 6 base parts retire in the 8.4 work order | Section 1.5 names them. RETIRE rows at 8.5 |
| T-041 | replacement: one solid per star member | Test here: W0 star_member_c, star_member_ab |
| T-042 | replacement: star lengths, footprint 789.16 x 683.43 | Test here: W1 length (559.96, 377.68), W3 envelopes on base_member_a/b/c (the footprint is their union) |
| T-044 | replacement: four node wedges, 4 x M6 roll-in T-nuts per leg | Test here: W0, W4 node_wedge_acute / obtuse (8 holes each) |
| T-045 | red until rewritten at 8.6 on the descent-arm pad (R2-10) | Write-back at 8.6: test_ST1 rewritten; W1 descent_pad face_z here (`stop.height_z` + `ring.position_above_tip` + 81.05 = 1244.39 z_S, DERIVED = Quinn `descent_stop` top, MEASURED) |
| T-047, T-050 | pending 8.4: Step 7 frame footprint measure | RETIRE at 8.5 with the Step 7 frame measure; replaced by W3 star envelopes |
| T-049 | pending 8.5 (with A3b) | With T-036 at 8.5 |
| T-052 to T-055 | probe_poses retires with the Step 7 assembly at 8.4 | RETIRE at 8.5 (the 8.5 probe `probe_step8_parts.py` replaces it) |

Step 2 record section 6 rows moved to 8.5 / 8.6, with their test or part: R2-1 (W9 top_guide_stall_up; I/O list at 8.6), R2-2 (rows 22, 23), R2-4 (rows 16, 18, 19), R2-6a (row 28, W1 bar_length), R2-7a / R2-8 / R2-9 (section 2, pending), R2-10 (rows 26, 27, W9), R2-11 (row 12, lamp), R2-13 (rows 6, 7, W9), R2-17a (rows 23, 24, W2), R2-17b (row 22), R2-17d (row 28), R2-17f (row 21), R2-18a (row 7), R2-18b (row 10), R2-18c (row 17, M-3), R2-18d (row 8). Gaps: G-1 (W9 stand / wedge), G-2 (W9 core_axial_n5; collet length cases at 8.5), G-3 (rows 18, 19, W9 bottom_bracket_one_block), G-4 (W4 rail holes, T-037), G-5 and G-6 (8.7; box and lamp hardware here), G-7 (row 25, W9).

Open Questions due 8.4 to 8.6: Q2, N6, N13, N15 (Quinn answers by 8.5; they bound stand_receiver and collet clearances, W3 envelope keys); Q4, Q6, Q10 (row 13); Q5 (row 8, `collet.length`); Q8, DN23-a (section 2); N1 (row 17); N2 (rows 18, 19); N3 (answered, section 1.2); N5 (W9); N7 (rows 12, 27); N17 (row 16); N18 (row 19); N19 ("segments" in the work order, suite and keys; W7 green).

G2 (gameplan "G1", drill flange insert pocket): no part in 8.5 / 8.6. Recommend it close with the S3 freeze (sketch-source only). Sean to confirm at the work-order gate.

## 5 Gameplan lines to change

1. Steps row 8.4, Status cell (fragment; row begins `| 8.4 | Detailed-design work order and CAD test suite`).
Old:
```
| Suite red on stubs before geometry | Not started |
```
New:
```
| Suite red on stubs before geometry | Engineer draft 2026-12-07 (research/sean/cr_scratch/step8.4_engineer_work_order.md): 31 rows (8.5: 12 parts and the carrier; 8.6: 18), merges M-1 to M-9, 31 NEW keys; tests/test_step8_parts.py 182 collected, 169 red on stubs, 13 invariants and controls green; existing collect 663 unchanged; lift motor frame DECLARED to NEMA ICS 16, body length open behind a 95 rear keep-out (W11); keep-out against the bottom bracket (37.0 at top_stop) to Sean |
```

2. Open Questions, row Q8, Owner cell (fragment).
Old:
```
| Sean (R2-7a model and body length by Step 8.4; curve), Step 8.4 |
```
New:
```
| Sean (R2-7a holding torque; pull-out curve), Step 8.6 (Sean, motor model: holding torque, pull-out curve; frame DECLARED at 8.4) |
```

3. Open Questions, row DN23-a, Owner cell (fragment).
Old:
```
| Sean (owns the motors; model and body length), Step 8.4 |
```
New:
```
| Sean (owns the motors; model, holding torque), Step 8.6 (Sean, motor model: holding torque, pull-out curve; frame DECLARED at 8.4) |
```

4. Open Questions, row N3, Status and Owner cells (fragment).
Old:
```
| OWNED: lit_review flag for the detailed-design phase | Sean, Step 8.4 (work order states it) |
```
New:
```
| ANSWERED 2026-12-07: lit_review no for the detailed-design phase (design on Quinn's fixed layout; catalogue values cited per key) (source: research/sean/cr_scratch/step8.4_engineer_work_order.md section 1.2) | Sean, Step 8.4 |
```

5. Progress Log, insert after the line beginning `| 8.3 | 2026-12-07 | Gate 2 accepted by Sean (Design Note 59)`:
```
| 8.4 | 2026-12-07 | Engineer work order and suite (`step8.4_engineer_work_order.md`): 31 rows, merges M-1 (stand and receiver one printed part) to M-9, 31 NEW keys; tests/test_step8_parts.py 182 collected, 169 red on stubs (each names its part), 13 green; existing collect 663 identical; motor frame DECLARED (NEMA ICS 16: 42.3, M3 on 31.0, pilot 22.0 x 2.0, shaft 5), body length open, rear keep-out 95 tested (W11), bottom-bracket box top to drop 37.0 (Sean); R2-7a, R2-8, R2-9, Q8, DN23-a model values due 8.6; drive top end, tray and plug have no step (to Sean); G2 flange pocket to close with the freeze. |
```

Outside the gameplan (orchestrator): in research/sean/cr_scratch/step2_lift_decision.md 6.1, the Step cells of rows R2-7a, R2-8 and R2-9 read "Step 8.4 (...)". Each becomes "Step 8.6 (Sean, motor model: holding torque, pull-out curve; frame DECLARED at 8.4)".

## 6 Fix pass (2026-12-07)

Applies research/sean/cr_scratch/step8.4_software_engineer_review.md (FIX 1 to 10) and step8.4_designer_review.md (FIX 1 to 9) to this file and to tests/test_step8_parts.py. Sections 1 to 5 stand except where 6.2 to 6.6 amend them.

### 6.0 Corrections to the brief (fix pass)

1. **File name.** The fix-pass order names `step84_work_order.md`; that file does not exist (MEASURED). The fix applies to this file.
2. **The Designer's sleeve term is a LANG_BANNED word** (tests/test_params_bom.py, MEASURED). This file and the suite write "spacer sleeve". W7 stays green.
3. **The cleat joint is a moment, the pad-post-arm rating is a force.** Designer FIX 3 asks for joint coverage "under descent_pad_post_arm". One rating entry carries one unit (SE FIX 3), so the joint gets its own rating id, `descent_cleat_joint`, on `descent.cleat_moment` (N m). descent_pad_post_arm stays on `stop.rated_load` (N).
4. **Ring-side bracket holes are clearance holes.** In plan, Quinn's `nut_housing_a` box (x -202.5 to -152.5, y 77.5 to 127.5) lies inside `top_bracket_a` (x -230.8 to -134.7, y 43.3 to 167.7) (MEASURED, solids_start.json). A zone cannot split two tapped M5 groups there. The brackets take M5 heat-set inserts (NEW `ring.bracket_insert_hole`). The rings get M5 clearance holes (`ring.bracket_bolt_hole`). The nut flange holes stay tapped (`ring.nut_screw_tap_drill`). The diameters separate the groups. Bolt heads sit on the metal rings.
5. **Washer plates go under the HGH15CA M4 heads.** With the ring joint on inserts, the printed surface under bolt heads is the bracket flange on the carriage block. `top_bracket.washer_plate` and `bottom_bracket.washer_plate` are the steel plates there (Designer FIX 8).
6. **SE FIX 7 counts are superseded.** The review predicted 152 collected, 138 red, 14 green (DERIVED by the SE) before the Designer's holes and the new controls. The measured counts are in 6.5.

### 6.1 FIX dispositions

| FIX | Disposition | Where |
|---|---|---|
| SE 1 | Applied. Hole specs take `zone` (Quinn id, start bbox grown 2.0, `zone_axes` xyz or xy). Column zones: rail_{x}, rail_low_{x}, loadcell_seat_leg_{x}, foot gussets, descent arm, bracket_guide_{x}. `points` now counts only holes within 0.2 of a point. Control `test_control_hole_groups_by_zone_share_a_diameter` shows diameter-only grouping failing a correct column and the zone grouping passing it | `zone_filter`, `pattern_errors`, `hole_groups`, W4 |
| SE 2 | Applied. `keepout_ids(x)` drops `liftmotor_{x}` and `coupling_sleeve_{x}`, comment as written | W11, control |
| SE 3 | Applied. column_foot reads `icd.column_foot_moment` (100 N m ASSUMED, MEASURED in params), fails while that leaf is ASSUMED. Entries carry load, capacity, unit, basis; unit must equal the leaf unit | `rating_errors`, W9 |
| SE 4 | Applied. Docstring contract line on built ids against Quinn ids | docstring |
| SE 5 | Applied. `DATUMS` defines each W1 datum from the solid. block_count and lamp_hole deleted; holder datum `collar_top_z` with want `stop.height_z - stop.g_stop + D` | `DATUMS`, Z test, control |
| SE 6 | Applied. Orientation compare deleted; print_bbox is the bbox after the module's `PRINT_PLACEMENT[<part id>]`; `*.print_orientation` keys stay as shop text | `print_errors`, W5, docstring |
| SE 7 | Applied. W10 is one test listing every absent or sourceless key; W6b deleted; `solid_errors` fails "part <id>/<inst>: no mass_kg" | W0, W10 |
| SE 8 | Applied. `rating_errors` and `test_control_rating_fires` (good, low capacity, low load, wrong unit, missing fields) | W9 |
| SE 9 | Applied. `max` of the bbox sides; largest Quinn envelope 295.7 (bottom_bracket_a, MEASURED) passes | Z test |
| SE 10 | Applied. T-032 row in section 4; decision D6 | section 4, 6.3 |
| D 1 | Applied. Plinth side pockets: flange 6, pocket 8, floor 6 (ASSUMED); keys in 6.4; stand-side W4 entry (I-1) with mate stand_node_pad; `stand.form` text: the four M6 locate, N5 goes through the wall in compression at 0.84 MPa (DERIVED, Designer 1.1) | row 7, W1, W4 |
| D 2 | Applied as a Sean decision (D5): options with numbers, pick B. `collet.cone_length` NEW; `stand.envelope_r` held until ruled | 6.3, W1 collet |
| D 3 | Applied. M-5 stays bolted. `descent.cleat_bolts`, `descent.cleat_moment` 233.9 N m (DERIVED, 1852.90 N x 126.22, Designer row 26). Column cleat holes (I-7) and arm-side holes in W4; rating `descent_cleat_joint` (Correction 6.0.3) | rows 14, 26, W4, W9 |
| D 4 | Applied. VOID `ring.ear_*`, `ring.guide_lug_*`, `ring.guide_interface`, `ring.nut_housing_height`, `ring.nut_housing_od`, `ring.nut_housing_placement`; `top_bracket.blade_height` stays 19.0 with the expr dropped; `ring.material` 6061-T6, `ring.screw_pass_hole` 25; `ring.material_form` flat plate, profile-cut; ring W4 entries for the top-bracket holes (I-3) and the support-box pattern (I-8) | row 17, W4 |
| D 5 | Applied. W4 entries: column gusset holes (I-2), stabilizer bracket holes (I-4), top_guide to column on both sides (I-6, `top_guide.column_bolts`) | rows 14, 20, 25 |
| D 6 | Applied. Pilot dropped from the anchor_block reads; `liftmotor.standoff` text gains the unseated-pilot rule | row 22, section 2 table |
| D 7 | Applied. Columns and tie ring are one weldment, top flange last (`frame_upper.weld_sequence`); rails fitted after welding against `guide.rail_seat_straightness` 0.283 (DERIVED, allocation [2]); W1 column datum | rows 14, 15 |
| D 8 | Applied. `base.foot_gusset_wall`, `base.foot_gusset_sleeve`, `loadcell.lamp_hole_d`, both washer plates (Correction 6.0.5), `descent.pad_bolts`, `descent.shim_set`; lamp hole W4 on loadcell_box | 6.4 |
| D 9 | Applied. 6.3; Correction 12 moved before 13; the dead "section 5, item 4" reference in Correction 5 now points to 6.3 D2 | Corrections, 6.3 |

None disputed.

### 6.2 Work order rows amended

| Row | Amendment |
|---|---|
| 5 foot_gusset | NEW `base.foot_gusset_wall` 5 (W1 `wall` ge), `base.foot_gusset_sleeve` [14, 8.5, 56] (sleeve OD, bolt hole, sleeve length); the four gusset holes at the bolt hole, coaxial with column holes |
| 7 stand_receiver | Plinth side pockets (flange 6, pocket 8, floor 6, ASSUMED); NEW `stand.flange_thickness`, `stand.floor_thickness`, `stand.drain_pocket` (was `stand.bolt_pocket`, section 7), `stand.bolt_clear` 6.6; W4 4 x M6 clearance, mate stand_node_pad; `receiver.register_depth` re-derives from `collet.cone_length` |
| 8 collet | NEW `collet.cone_length` (D5); `collet.slit_length` re-derives from it |
| 9 holder | Datum `collar_top_z` (z_S); `holder.length` re-derives from `collet.cone_length` |
| 12 loadcell_box | lamp_hole datum deleted; NEW `loadcell.lamp_hole_d` 16 and a W4 one-hole entry |
| 14 column | Weldment with the tie ring, top flange last; W4 zones for upper and lower rail runs, load-cell seat, foot gusset l and r, descent cleat, top guide; foot plate 8 x M8 counted only at the slot-line points; rail seat straightness 0.283 is an 8.7 inspection value on the welded column (dial along each run before the rails are fitted); not a CAD datum (section 7) |
| 15 tie_ring | Welded in the column fixture |
| 17 drill_ring | Flat 6061-T6 plate, profile-cut; nut housings VOID, the nut floats on its shoulder screws under the plate through `ring.screw_pass_hole` 25; W4: link holes, pass hole, nut flange 3 x M5 tapped, top bracket 4 x M5 clearance per bracket, support-box holes per lobe (values from the drive-top-end step before 8.6) |
| 18, 19 brackets | M5 heat-set inserts (`ring.bracket_insert_hole`); steel washer plates under the HGH15CA M4 heads; bottom bracket block_count datum deleted (W4 counts the four holes) |
| 20 stabilizer_ring | W4 8 x M5 clearance per bottom bracket, mate bottom_bracket_{x} |
| 22 anchor_block | Pilot dropped from the reads; `liftmotor.standoff` gains "pilot unseated; M3 standoffs on the 31.0 square locate; the beam coupling takes the offset" |
| 25 top_guide | NEW `top_guide.column_bolts` [2, 9.0, 9.0] (count, column hole, block hole); W4 both sides |
| 26 descent_arm | Bolted to the column: NEW `descent.cleat_bolts` [2, 14.2, 9.0] (count, column near-wall sleeve hole, cleat hole, as `loadcell.seat_attach`); W4 both sides; W9 `descent_cleat_joint` |
| 27 descent_pad | NEW `descent.pad_bolts` [2, 6.6], `descent.shim_set` [0.1, 0.2, 0.5]; W4 pad bolts to the post |

### 6.3 Decisions for Sean

Each item leads with the recommended pick. Views (research/quinn/cr_scratch/step6_renders/): D3 tray_cross_section.png, base_tray_drain_section.png; D5 collet_097p5_section.png, receiver_front.png; D7 nut_wing0_top.png. Layout 12.4 has no PNG for D1, D2, D4 or D6; their geometry is research/quinn/sketch3d/out/solids_start.json and clash_top_stop.json (pair bottom_bracket_a | liftmotor_a).

**D1 Keep-out against the bottom bracket. Pick: lower the torsion-box top 37.0.** `bottom_bracket.box_up` 81.2 to 44.2 (DERIVED); box height 213.3 to 176.3 (DERIVED). Closed-section J falls to 0.772 of today (DERIVED, Designer D1); `bottom_bracket.k_crank` 3664.9 (ASSUMED) to 2829 (DERIVED). The one-block bracket stiffness falls about 1.8 %: 223 to 219 N/mm nominal, 114 to 112 low (DERIVED, Designer D1 on F-4). The 95 keep-out stays clear (W11). Rejected alternatives: notch the box around the motor footprint (an open section where the box carries torsion); route the wiring out the side and shorten the keep-out (ties the motor pick to a connector orientation).

**D2 Drive top end. Pick: give it its own step after 8.6, and fix the ring lobe hole pattern before the drill ring is cut at 8.6.** placeholders.md names Sean as owner of the bevels and pinions. The one shared part is the drill ring: `ring.support_box_holes` and `ring.support_box_hole_d` (NEW) come from that step's first item, so the ring is machined once. Rejected alternative: class the drive top end as Quinn's 12.1 bought parts (contradicts placeholders.md).

**D3 Tray and drain plug. Pick: delete both at 8.5.** The tray is 560 x 520 x 25 (ASSUMED), over the 300 print volume (DERIVED), with no seat on the star. The plinth side pockets (D 1) drain cuttings onto member C and the plywood. Rejected alternatives: hold to 8.7 (separates it from the drain feature that decides it); a bought drip tray if Sean runs wet (nothing to design; add it then).

**D4 G2 flange pocket. Pick: close G2 as a sketch item with the S3 freeze; carry the insert pocket as a line in the drive-top-end step (D2).** Rejected alternative: a drill-flange model now (no 8.5 / 8.6 part is the flange).

**D5 Collet length rule. Pick: B, the cone runs the full length at `cone.alpha` 10, with `collet.length` 96.** `collet.cone_length` = `collet.length`.

| Option | Rule | Numbers | Cost |
|---|---|---|---|
| **B (pick)** | Full-length cone, alpha 10 (ASSUMED) kept | Thread major 149.58 to 172.85 at L 96, 184.14 at L 128 (DERIVED, Designer 1.2); wingnut body OD 166.28 to 189.55 at L 96 (DERIVED, +23.27); clamp stroke and `wingnut.turns_to_clamp` 4.45 unchanged; part height 172.5 at L 96 against 300 (DERIVED) | `stand.envelope_r` 80 to 100 (ASSUMED, thread major r 86.43 plus wall); receiver, holder flange, wingnut and nut seat re-derive at 8.5 |
| A (rejected) | Cone `chain.H` 30 at the top, straight band below | Thread major 149.58 unchanged | Grip only over the 30 cone; the band carries no radial clamp; against Quinn's receiver note item 5 (grip along the length) |
| C (rejected) | Full-length cone, same radial growth | alpha 3.15 at L 96, 2.37 at L 128 (DERIVED); stroke x3.2 / x4.3; turns to clamp about 14.2 / 19.1 (DERIVED); tan alpha 0.055 / 0.041 under mu_k,min 0.25 (ASSUMED) | Self-locks; needs a push-off at release; long clamp |

B at L 96 keeps the cone angle that releases by hand and the turn count. L 128 adds 11.29 to the thread major (DERIVED) for 32 more grip length; take it only if Quinn's Q5 load cases need it. Rows 7, 8, 9: `receiver.register_depth`, `collet.slit_length` and `holder.length` re-derive from `collet.cone_length` at 8.5.

**D6 T-032 strap clearance. Pick: measure it at 8.7 assembly.** No strap or handle solid exists in 12.4 (MEASURED, solids_park.json); A1e loses its measure when probe_poses retires at 8.5 (T-052). The assembly step has the strap in hand. Rejected alternative: RETIRE with R2-16c (drops the check before anything measures it).

**D7 Wingnut span. Pick: S1 230.00 (DECLARED) governs; Quinn's 190.28 (MEASURED) model re-derives at 8.5.** Under D5 B the wingnut body OD is 189.55 (DERIVED), so a 190.28 span leaves 0.37 per side of wing (DERIVED) and no grip. At 230 the wing arm is 20.23 (DERIVED, was 31.86): the wings spin the nut and the tommy bar gives the clamp torque; `nut.arrow_length` re-derives to 10.23. 230 is the ceiling: `bottom_bracket.body_s` starts at wingnut r 115 + g 10. Rejected alternative: Quinn's 190.28 (fits the old 166.28 body only). `wingnut.hand_clearance` 50 (ASSUMED) to the star and pad is a W2 pair to add at 8.5 once the span is ruled.

### 6.4 NEW keys added by the fix pass (22; total 53)

| Key | Value | Status | Source | Step |
|---|---|---|---|---|
| `collet.cone_length` | 96 mm | ASSUMED | D5 pick B (= `collet.length`), Sean rules | 8.5 |
| `stand.flange_thickness` | 6 mm | ASSUMED | Designer 1.1 | 8.5 |
| `stand.floor_thickness` | 6 mm | ASSUMED | Designer 1.1 | 8.5 |
| `stand.drain_pocket` | [4, 14, 8] (count, width, height) mm, open from the plinth cavity to the outside; no bolt heads | ASSUMED | Designer re-check R-1 | 8.5 |
| `stand.bolt_clear` | 6.6 mm | DECLARED | ISO 273 medium, as `foot.m6_hole` | 8.5 |
| `base.foot_gusset_wall` | 5 mm | ASSUMED | Designer row 5 | 8.5 |
| `base.foot_gusset_sleeve` | [14, 8.5, 56] mm (sleeve OD, bolt hole, length) | ASSUMED | Designer row 5 | 8.5 |
| `loadcell.lamp_hole_d` | 16 mm | ASSUMED | Designer row 12 (M-6) | 8.5 |
| `descent.cleat_bolts` | [2, 14.2, 9.0] (count, column near-wall hole, cleat hole) | ASSUMED | Designer FIX 3, as `loadcell.seat_attach` | 8.6 |
| `descent.cleat_moment` | 233.9 N m | DERIVED | `stop.rated_load` 1852.90 N x lever 126.22 mm (Designer row 26) | 8.6 |
| `descent.pad_bolts` | [2, 6.6] (count, hole) | ASSUMED | Designer row 27 | 8.6 |
| `descent.shim_set` | [0.1, 0.2, 0.5] mm | ASSUMED | Designer row 27 | 8.6 |
| `ring.material` | 6061-T6 | ASSUMED | Designer M-3 | 8.6 |
| `ring.screw_pass_hole` | 25 mm | DERIVED | nut body 24 + 2 x 0.5 | 8.6 |
| `ring.support_box_holes` | plan points per lobe | ASSUMED | D2 step, before 8.6; empty list reads absent | 8.6 |
| `ring.support_box_hole_d` | from the D2 step | ASSUMED | D2 step, before 8.6 | 8.6 |
| `ring.bracket_insert_hole` | 6.4 mm | ASSUMED | M5 heat-set insert bore, supplier sheet at 8.6 | 8.6 |
| `top_guide.column_bolts` | [2, 9.0, 9.0] (count, column hole, block hole) | ASSUMED | Designer I-6 | 8.6 |
| `frame_upper.weld_sequence` | columns to the tie-ring bottom flange in one fixture, stubs to both flanges, top flange last; rails fitted after welding | ASSUMED | Designer M-7, M-8 | 8.6 |
| `guide.rail_seat_straightness` | 0.283 mm per run | DERIVED | allocation [2] | 8.6 |
| `top_bracket.washer_plate` | [3, 40, 40] mm (t, w, l), steel, 4 holes on 26 x 26 | ASSUMED | Designer row 18; Correction 6.0.5 | 8.6 |
| `bottom_bracket.washer_plate` | [3, 40, 40] mm, steel, 4 holes on 26 x 26 | ASSUMED | Designer row 19; Correction 6.0.5 | 8.6 |

VOID at 8.6 (D 4): `ring.ear_r_out`, `ear_half_width`, `ear_theta_offset`, `ear_thickness`, `ear_face_offset`, `ear_s_in`, `ear_s_out`, `ring.guide_lug_r_out`, `guide_lug_half_width`, `ring.guide_interface`, `ring.nut_housing_height`, `nut_housing_od`, `nut_housing_placement`. Changed: `ring.material_form` "flat plate, profile-cut"; `top_bracket.blade_height` 19.0 expr dropped (DERIVED value kept, nut flange to bar gap 11); `liftmotor.standoff` text (row 22); `stand.form` text (D 1).

### 6.5 Suite after the fix pass

**Run (MEASURED, 2026-12-07, D: venv, `-p no:cacheprovider`).** tests/test_step8_parts.py: **171 collected, 152 failed, 19 passed** on stubs. Red by family: W0 30, W1 29, W2 16, W3 25, W4 29, W5 9, W6 1, W8 1, W9 8, W10 1, W11 3 (MEASURED). Every W0 to W5 failure names its part ("part <id>: MISSING module ..." or "MISSING built STEP ..."); W9 names the rating; W11 names `motor_keepout_<x> (part liftmotor_<x>)`; W6 and W10 name the absent params key; W8 names `liftmotor.body` 42 against 42.3. Green: W7, two Z invariants, 16 controls. Log: D:/Unleashed Robotics/_scratch/cutjig/open4/e84/fix_run.txt.

**Red first (MEASURED).** The five stage-1 controls (zone groups, points counting, keep-out ids, rating, datum definitions) ran red against the first-draft suite: 5 failed, 1 passed (fix_stage1.txt). Against the first-draft predicates, the mass control fires red (`solid_errors` returned [] for mass 0), the points control fires red (3 holes counted against 2), Z used `min`, and W9 column_foot read `stop.rated_load`. The empty-list control is new with `nonempty`. All 16 controls are green on the fixed predicates.

**Existing tests (MEASURED).** `--collect-only -q tests`: 834 collected (663 + 171); with tests/test_step8_parts.py ignored, 663 node ids, identical to collect_before.txt (diff empty). Log: collect_after2.txt.

| Test | Count |
|---|---|
| W0 built, valid, one solid, mass | 30 |
| W1 placement datums (DATUMS defines each) | 29 |
| W2 g_min 10 | 16 |
| W3 envelope | 25 |
| W4 hole callouts by zone, coaxial with the mate | 29 |
| W5 print volume after PRINT_PLACEMENT | 9 |
| W6 W rollup | 1 |
| W7 naming (invariant) | 1 |
| W8 motor frame DECLARED | 1 |
| W9 ratings (8, with descent_cleat_joint) | 8 |
| W10 NEW keys written back (one test, 53 keys) | 1 |
| W11 rear keep-out | 3 |
| Z invariants | 2 |
| controls | 16 |

### 6.6 Gameplan lines to change

These replace section 5 lines 1 and 5. Section 5 lines 2, 3 and 4 and the outside-gameplan note stand.

1. Steps row 8.4, Status cell (fragment; row begins `| 8.4 | Detailed-design work order and CAD test suite`).
Old:
```
| Suite red on stubs before geometry | Not started |
```
New:
```
| Suite red on stubs before geometry | Engineer fix pass 2026-12-07 (research/sean/cr_scratch/step8.4_engineer_work_order.md section 6): SE FIX 1 to 10 and Designer FIX 1 to 9 applied; 31 rows, 53 NEW keys; tests/test_step8_parts.py 171 collected, 152 red on stubs (each names its part, rating, motor or key), 19 invariants and controls green; existing collect 663 unchanged; seven decisions to Sean at the gate (section 6.3) |
```

2. Progress Log, insert after the line beginning `| 8.3 | 2026-12-07 | Gate 2 accepted by Sean (Design Note 59)`:
```
| 8.4 | 2026-12-07 | Engineer work order, suite and fix pass (`step8.4_engineer_work_order.md`): 31 rows, merges M-1 to M-9 (M-3 flat plate, M-5 bolted, M-7 and M-8 one weldment), 53 NEW keys; tests/test_step8_parts.py 171 collected, 152 red on stubs, 19 green; existing collect 663 identical; W4 holes grouped by zone, W9 ratings with units, W1 datums defined from the solid; motor frame DECLARED (NEMA ICS 16), body length open, rear keep-out 95 (W11); decisions to Sean: D1 box top down 37.0 (bracket -1.8 %), D2 drive top end own step, D3 tray and plug deleted, D4 G2 closes as sketch item, D5 collet cone full length at alpha 10 with L 96, D6 T-032 at 8.7 assembly, D7 wingnut span 230; R2-7a, R2-8, R2-9, Q8, DN23-a model values due 8.6. |
```

## 7 Final edits (2026-12-07)

The orchestrator ruled the four re-check items as the reviewers wrote them (step8.4_software_engineer_review.md Re-check items 1 and 2; step8.4_designer_review.md Re-check R-1 and D7). This section governs where it differs from sections 1 to 6.

### 7.0 Corrections to the brief (final edits)

1. **The SE's planted column-c hole sat on the inside of the zone.** The re-check control reads `[-28.0 - 1e-6, -276.0, 1005.0]`. Zone `loadcell_seat_leg_c` runs x -50.00 to -30.00 (MEASURED, solids_start.json). Grown 2.0, its edge is x -28.00. A hole at -28.000001 lies inside that edge, so the control as written passed at 2.0 (MEASURED). The float error the SE describes pushes the mid-wall hole toward the tube axis, to x -28.0 + 1e-6. The control uses that value. It fails at 2.0 ("assert []", MEASURED) and passes at 5.0. The intent and the 5.0 edit are unchanged.

### 7.1 Edits applied

| Item | Edit | Where |
|---|---|---|
| SE re-check 1 | `ZONE_GROW` 2.0 to 5.0 with the reviewer's comment; column-c mid-wall line added to `test_control_hole_groups_by_zone_share_a_diameter` (red at 2.0, green at 5.0, MEASURED) | suite |
| SE re-check 2 | W1 `rail_seat_straightness` datum and its `DATUMS` entry deleted. `guide.rail_seat_straightness` 0.283 (DERIVED) stays in NEW_KEYS; it is the 8.7 inspection value on the welded column (6.2 row 14) | suite, 6.2 |
| Designer R-1 | One set: 4 x M6 ISO 4762 at x +-15, y +-25 through the stand flange and the pad into roll-in T-nuts in C's top slots. Heads in the plinth cavity (flange 6, cavity 8, floor 6, ASSUMED), driven through the 80 floor hole with the collet out (head r 34.15 inside r 40, DERIVED). Pad drilled 4 x 6.6 clearance. `base.stand_node_bolts` rewritten (1.4); `stand.bolt_pattern` and `stand.bolt_tap_drill` VOID; `stand.bolt_pocket` renamed `stand.drain_pocket` (drain exits, no heads). Suite: pad W4 "4 x M6 clearance, coaxial with stand_receiver and the C slot lines"; stand W4 4 x 6.6; both counted at the `base.stand_node_bolts` plan points | 1.2 row 6, 1.4, 6.2 row 7, 6.4, suite |
| Designer D7 | Cost line and ceiling added (7.3 D7) | 6.3, 7.3 |

NEW keys: 51 (53 - `stand.bolt_pattern` - `stand.bolt_tap_drill`; the rename keeps the count). The `base.stand_node_bolts` value written at 8.5 is the four plan points [[-15, -25], [15, -25], [-15, 25], [15, 25]] mm, which W4 reads as `points`.

### 7.2 Suite

**Run (MEASURED, 2026-12-07, D: venv, `-p no:cacheprovider`).** tests/test_step8_parts.py: **170 collected, 151 failed, 19 passed** on stubs. Red by family: W0 30, W1 29, W2 16, W3 25, W4 28 (the pad's tapped-hole entry is gone), W5 9, W6 1, W8 1, W9 8, W10 1, W11 3. Every red names its part, rating, motor (`motor_keepout_<x> (part liftmotor_<x>)`) or params key. Green: W7, two Z invariants, 16 controls. Log: D:/Unleashed Robotics/_scratch/cutjig/open4/e84/final_run.txt.

**Existing tests (MEASURED).** `--collect-only -q tests --ignore=tests/test_step8_parts.py`: 663 node ids, identical to collect_before.txt (diff empty). Total with the new file 833 (663 + 170, DERIVED). Log: collect_final.txt.

### 7.3 Decisions for Sean (final)

Views (research/quinn/cr_scratch/step6_renders/): D3 tray_cross_section.png, base_tray_drain_section.png; D5 collet_097p5_section.png, receiver_front.png; D7 nut_wing0_top.png. D1, D2, D4 and D6 have no 12.4 PNG; their geometry is research/quinn/sketch3d/out/solids_start.json and clash_top_stop.json (pair bottom_bracket_a | liftmotor_a).

**D1 Keep-out against the bottom bracket. Pick: lower the torsion-box top 37.0.** `bottom_bracket.box_up` 81.2 to 44.2; box height 213.3 to 176.3; closed-section J to 0.772 of today; `bottom_bracket.k_crank` 3664.9 (ASSUMED) to 2829; one-block bracket stiffness about -1.8 %, 223 to 219 N/mm nominal and 114 to 112 low (all DERIVED, Designer D1). The 95 keep-out stays clear (W11). The bracket gets smaller and its print margin grows. Rejected alternatives: notch the box around the motor footprint (opens the section that carries torsion); side-exit wiring with a shorter keep-out (ties the motor pick to a connector orientation).

**D2 Drive top end. Pick: its own step after 8.6, with the ring lobe hole pattern (`ring.support_box_holes`, `ring.support_box_hole_d`) fixed before the drill ring is cut at 8.6.** The ring is machined once. Rejected alternative: class the bevels and pinions as Quinn's 12.1 bought parts (placeholders.md names Sean as owner).

**D3 Tray and drain plug. Pick: delete both at 8.5.** The tray is 560 x 520 x 25 (ASSUMED), over the 300 print volume (DERIVED), with no seat on the star. The stand drain pockets (`stand.drain_pocket`) send cuttings onto member C and the plywood. Rejected alternatives: hold to 8.7 (separates it from the drain that decides it); a bought drip tray if Sean runs wet (nothing to design).

**D4 G2 flange pocket. Pick: close G2 as a sketch item with the S3 freeze; carry the insert pocket as a line in the D2 step.** Rejected alternative: a drill-flange model now (no 8.5 / 8.6 part is the flange).

**D5 Collet length rule. Pick: B, full-length cone at `cone.alpha` 10, `collet.length` 96, `collet.cone_length` 96.** Thread major 149.58 to 172.85 (DERIVED); wingnut body 166.28 to 189.55 (DERIVED); stroke and 4.45 turns unchanged; part 172.5 tall against 300; holder 88 to 152 and collar margin 86.0 under `stop.height_z` - `stop.g_stop` (DERIVED, Designer re-check); `stand.envelope_r` 80 to 100 (ASSUMED). Rejected alternatives: A, a 30 cone over a straight band (grip only at the cone, against Quinn's receiver note item 5); C, a 3.15 / 2.37 deg cone (tan 0.055 / 0.041 under mu 0.25 self-locks, push-off needed, 14.2 / 19.1 turns, DERIVED). L 128 adds 11.29 to the thread major (DERIVED); take it only if Q5 needs it.

**D6 T-032 strap clearance. Pick: measure it at 8.7 assembly.** No strap or handle solid exists in 12.4 (MEASURED); A1e loses its measure when probe_poses retires at 8.5 (T-052). Rejected alternative: RETIRE with R2-16c (drops the check before anything measures it).

**D7 Wingnut span. Pick: S1 230.00 (DECLARED) governs; Quinn's model re-derives at 8.5.** Under D5 B the body is 189.55 (DERIVED). At 230 the wing arm is 20.23 (DERIVED, was 31.86): the wings spin the nut and the tommy bar (`nut.tommy_bar_length` 122, ASSUMED) gives the clamp torque; `nut.arrow_length` re-derives to 10.23 (DERIVED). 230 is the ceiling: `bottom_bracket.body_s` starts at wingnut r 115 + g 10, so a wider span reopens the bracket at park. Rejected alternative: Quinn's 190.28 (MEASURED), which leaves 0.37 per side of wing (DERIVED). The `wingnut.hand_clearance` 50 (ASSUMED) W2 pair is added at 8.5.

### 7.4 Gameplan lines to change (governing; replaces sections 5 and 6.6)

1. Steps row 8.4, Status cell (fragment; row begins `| 8.4 | Detailed-design work order and CAD test suite`).
Old:
```
| Suite red on stubs before geometry | Not started |
```
New:
```
| Suite red on stubs before geometry | Engineer final 2026-12-07 (research/sean/cr_scratch/step8.4_engineer_work_order.md sections 6 and 7): SE and Designer FIX items and re-check items applied; 31 rows, 51 NEW keys; tests/test_step8_parts.py 170 collected, 151 red on stubs (each names its part, rating, motor or key), 19 invariants and controls green; existing collect 663 unchanged; seven decisions to Sean at the gate (section 7.3) |
```

2. Open Questions, row Q8, Owner cell (fragment).
Old:
```
| Sean (R2-7a model and body length by Step 8.4; curve), Step 8.4 |
```
New:
```
| Sean (R2-7a holding torque; pull-out curve), Step 8.6 (Sean, motor model: holding torque, pull-out curve; frame DECLARED at 8.4) |
```

3. Open Questions, row DN23-a, Owner cell (fragment).
Old:
```
| Sean (owns the motors; model and body length), Step 8.4 |
```
New:
```
| Sean (owns the motors; model, holding torque), Step 8.6 (Sean, motor model: holding torque, pull-out curve; frame DECLARED at 8.4) |
```

4. Open Questions, row N3, Status and Owner cells (fragment).
Old:
```
| OWNED: lit_review flag for the detailed-design phase | Sean, Step 8.4 (work order states it) |
```
New:
```
| ANSWERED 2026-12-07: lit_review no for the detailed-design phase (design on Quinn's fixed layout; catalogue values cited per key) (source: research/sean/cr_scratch/step8.4_engineer_work_order.md section 1.2) | Sean, Step 8.4 |
```

5. Progress Log, insert after the line beginning `| 8.3 | 2026-12-07 | Gate 2 accepted by Sean (Design Note 59)`:
```
| 8.4 | 2026-12-07 | Engineer work order, suite, fix pass and final edits (`step8.4_engineer_work_order.md`): 31 rows, merges M-1 to M-9 (M-3 flat plate, M-5 bolted, M-7 and M-8 one weldment), 51 NEW keys; tests/test_step8_parts.py 170 collected, 151 red on stubs, 19 green; existing collect 663 identical; W4 holes grouped by zone (grow 5.0), W9 ratings with units, W1 datums defined from the solid; stand bolted by one 4 x M6 set into C through the floor hole; motor frame DECLARED (NEMA ICS 16), body length open, rear keep-out 95 (W11); decisions to Sean: D1 box top down 37.0 (bracket -1.8 %), D2 drive top end own step, D3 tray and plug deleted, D4 G2 closes as sketch item, D5 collet cone full length at alpha 10 with L 96, D6 T-032 at 8.7 assembly, D7 wingnut span 230 (ceiling; wing arm 20.23, torque by tommy bar); R2-7a, R2-8, R2-9, Q8, DN23-a model values due 8.6. |
```

Outside the gameplan (orchestrator): in research/sean/cr_scratch/step2_lift_decision.md 6.1, the Step cells of rows R2-7a, R2-8 and R2-9 read "Step 8.4 (...)". Each becomes "Step 8.6 (Sean, motor model: holding torque, pull-out curve; frame DECLARED at 8.4)".
