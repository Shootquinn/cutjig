# Step 12.3 sub-step 5 cross-review: R1 rail-guided stabilizer build (The Loftsman and The Topologist, 2026-12-06)

Inputs: `step12.3_engineer_build.md`, `step12.3_hanger_design.md` (R1), `sketch3d/clash_report.md`, `placeholders.md`, `not_modelled.md`, `design_12.3.yaml`, `proposed_overlay_12.3.yaml`, `out/solids_*.json`, `out/plan.json`, `out/clash_*.json`, `out_run7/clash_*.json`, `s3d_plan.py`, `step12.3_hanger/r1_layout.py`. z_S throughout; z_A = z_S - 60 (seat top flush with base_frame top z_S 60, MEASURED).

## The Loftsman

### L1. Rail placement (sound)
- Built rail z_S 1045.04 to 1895.04, 850.00 (MEASURED, rail_a/b/c). The brief's 1057.0 to 1907.0 is the run-7 datum; option B moves it -12. Rail bottom minus park tip is 37.20 in both (DERIVED).
- Rail top = park tip 1007.84 + 840.5 + 6 + 30.7 + 5 + 5 = 1895.04 (DERIVED = MEASURED). Top margin at top_stop, carriage_a top 1890.04: 5.00 (MEASURED).
- Arm top 1035.04 = rail bottom - 10.00 (MEASURED). The descent_arm z_rule repeats the rail z_min expression, so the gap holds by construction.

### L2. a / b and block stacking (sound)
- Lift carriage centre = ring mid-plane, 1254.34 at capture_end (MEASURED): a = 0.
- Stabilizer pair 1065.64 to 1188.44 = 122.80 = 2 x 61.4 (MEASURED). Centre minus stabilizer mid 496.34 = 630.70, lower block centre +600.00 (MEASURED). b = 600 + 61.4 / 2 (DERIVED).
- Pair top to lift carriage bottom 35.20 at every pose (MEASURED) = S - b_lower - 2 L_c = 758 - 600 - 122.8 (DERIVED).

### L3. Stroke limit 615.6 (closed form)
- s_max = L_rail - m_top - o - m_bot - L_c - (S - b_lower) = 850 - 5 - 5 - 5 - 61.4 - 158 = 615.60 (DERIVED). The second block sits in the 35.2 gap and does not enter s_max.
- Check: capture_end pair bottom 1065.64 - rail bottom 1045.04 - margin 5 = 15.60 spare (MEASURED). 600 + 15.6 = 615.6.

### L4. capture_end pose arithmetic (sound)
- Tip z_S: load / park 1007.84, start 882.84, capture_end 407.84, top_stop 1012.84 (MEASURED, tip_z_S). Stroke 600.00, capture 475.00 (MEASURED). Tip z_A 347.84 = 947.84 - 600 (DERIVED).
- Ring bottom at capture_end 1248.34 = descent_stop pad top 1248.34 (MEASURED): the pad is the lower stop at the capture_end pose, 0 overtravel. descent_stop_post 1035.04 to 1236.34, 201.30 (MEASURED).
- stop.height_range [347.84, 478.00] and stop.start_z [822.84, 953.00] each keep the run-7 width 130.16 and shift -12 (DERIVED).

### L5. M8 rod top end inside the pinion envelope (new finding, not visible to the build)
- link.angle = pinion.angle, so each rod at r 150 sits directly under a pinion axis. Pinion (plan.json revolve_radial: zc = ring top + 44.00, MEASURED at load, capture_end, top_stop; profile radius 27.18 at r 137.72 to 32.995 at r 167.17): underside 14.40 above the ring top at r 150, 12.72 at r 158.5, the edge of a D17 spherical washer (DERIVED).
- link.form puts spherical washers and two nuts above the ring. `r1_layout.py:517` allows 20 per end (link_len + 40, DECLARED). An M8 nut plus a DIN 6319 C/D pair alone is about 13 (ASSUMED, catalogue class). The stack and rod end enter a rotating gear envelope, and no stack height meets g_min 10 (limit 2.7, DERIVED).
- The build cannot see it: link_* z_max is the ring underside (1848.34 at load, MEASURED). The link / pinion bbox gap is 23.01 (MEASURED), so the pair is prefiltered. The R1 "18.01 to pinion" omits the stack.
- Edit (overlay `link.form`, design_12.3.yaml link rows `shape`): "top end M8 tapped blind into the ring underside with a lock nut under the ring; nothing above the ring top; spherical washer pair at the stabilizer end only". A fixed top end adds 3EI/L^3 = 1.5e-4 N/mm of lateral stiffness (DERIVED, I 105 mm4 at d 6.8), which is negligible. Rotating link.angle off the pinion needs >= 18.7 deg (t 29.6 + 8.5 + 10 at r 150, DERIVED) and lands in the ear-root sector, so it is not the cheap fix.

### L6. Hole ligaments at r 150 (sound)
- Ring: bore r 130 to D9 hole edge 15.5. Stabilizer: 45.5 to ID r 100, 10.5 to OD r 165 (DERIVED, keys ring.clearance_bore 260, stabilizer.ring_id 200 / ring_od 330).

### L7. Ear root geometry
- Root s 90 to 130, t 40 to 135 (DECLARED, stab_bracket.ear_root_*). r spans 98.5 to 187.4. 529 of 3800 mm2 (14 %) overhang OD 165. 3 mm2 at corner (90, 40) lie inside the bore r 100 (DERIVED). Root centroid (110, 87.5): r 140.6, 38.5 deg off the column radial (DERIVED).
- Link in the column frame: s 75.0, t 129.9. To the s 90 edge: 11.00 (DERIVED = MEASURED for ear_a / link_210, ear_b / link_330).
- rail_side (a CCW, b CW, c CCW) puts ear_b and ear_c both beside link_330, 20.88 apart (MEASURED). link_90 has no ear neighbour. ear_c / link_330 is 11.00 (DERIVED); its bbox gap 11.0 drops it at the prefilter. No edit; the pattern is not 3-fold.
- Edit placeholders.md:27: "root M6 pattern inside r 104 to 160; root corner at (s 90, t 40) trimmed to r >= 100; 529 mm2 overhangs the stabilizer OD".

### L8. Flexure free axis and height
- The block pair constrains s and t, so the ear flexure must free s. Free axis = column radial s (jackscrew.angle[j]). The three free lines meet at the drill axis, so the thermal centre stays on the axis (DERIVED). A blade set laid on the drill radial through the root centroid would sit 38.5 deg off s and couple into t.
- The blade stack height is in no z_rule: the ear is drawn on the stabilizer top (506.34 to 521.34 at capture_end, MEASURED). Post length 580.7 and the k_stab_post term (3EI/L^3) depend on that height.
- Edit placeholders.md:27: "blades in t-z planes, free along the column radial s (jackscrew.angle[j]); blade free length and clamp height not in the ear z_rule (post 580.7 assumes zero)".

### L9. Post cleats against the descent arm
- At start the post bottom is 996.34 and the arm is 1015.04 to 1035.04 (MEASURED). A 4-thick L40 cleat (ASSUMED) on the inboard post face (t 125) leaves 14.04 - 4 = 10.04 to descent_arm at g_min 10 (DERIVED).
- Edit placeholders.md (new row, stab_post_*): "L40 x 40 x 4 cleats on the +-s faces of the post; none on the inboard t 125 face (10.04 to descent_arm)".

### L10. Stale text
- design_12.3.yaml:373, 375 (and 832 / 835, 1292 / 1294): "965.64 to 985.64 z_A ... run-7 height + 1.40". Built arm z_A 955.04 to 975.04 (MEASURED); run-7 + 1.40 - 12. Edit: "955.04 to 975.04 z_A (run-7 height + 1.40, then option B -12)".
- step12.3_hanger_design.md section 2 table (lines 45 to 49): 688.5 +- 30.7, post 550, plate s 248 to 298. Built values: 719.2 +- 61.4, post 580.7, plate s 249 to 299 (MEASURED, column c). Section 3 table line 60: 359.84 against the option-B 347.84. Edit: one line under each heading, "superseded by sub-step 4: pair centre 719.2 above tip, span 122.8, post 580.7; capture_end 347.84 (option B)".

Verdict, The Loftsman: SIGN WITH EDITS. (1) link.form / link shape: top end tapped into the ring underside, nothing above the ring top (L5). (2) placeholders.md:27 root trim and bolt band (L7). (3) placeholders.md:27 flexure free axis s and height (L8). (4) placeholders.md new stab_post cleat row (L9). (5) design_12.3.yaml:373/375, 832/835, 1292/1294 arm z_A text (L10). (6) step12.3_hanger_design.md sections 2 and 3 superseded lines (L10).

## The Topologist

### T1. Deletions: no orphans (sound)
- Zero solids named base_plate, gear_guard_*, node_block_* or hanger_* at all five poses (MEASURED, 191 / 191 / 191 / 190 / 190). Zero rows naming them in out/clash_*.json (MEASURED).
- Outside the change table they appear only as deletion records: clash_report.md:3 and :29, and not_modelled.md:11, 30 to 32, 49 to 51, 78 to 90. One exception: placeholders.md:26 lists gear_guard_1..3 in a table whose header (line 3) reads "every solid". Edit: move that row under a `## Not drawn (hazards)` subheading.
- Node-block rows (design_12.3.yaml:1548 to 1583) carry a `deleted` reason, no z_rule, no place, neighbours []. They are sound. Weak point: if the `deleted` key is lost, the row falls to the "no z_rule" not-modelled path and T3D-1 still passes (non-empty reason). Edit (test plan, next revision; test file not touched): control `restore_node_block` asserting the reason starts with "deleted".

### T2. Deleted mass still in W
- stabilizer.mass 4.371 includes node blocks 0.57 and bottom clevis cheeks 0.30 (proposed_params, DECLARED). The build subtracts the cheeks only.
- Hung mass 20.69 becomes 20.12 kg, rod force 67.7 becomes 65.8 N (DERIVED). The error is conservative.
- Edit proposed_overlay_12.3.yaml: add `stabilizer.mass` 3.501 (4.371 - 0.57 node blocks - 0.30 cheeks, R1 gate item 4). Same correction at step12.3_engineer_build.md:49.

### T3. Run-7 change table (consistent)
- Removed 199 (MEASURED): hanger-only 107, hanger / hanger 6, hanger / node_block 6, node_block-only 16, gear_guard 50, base_plate 11, prefilter-out at capture_end 3.
- Added 71 (MEASURED): new-part 62, option-B prefilter-in 8, re-tied 1.
- Changed 0: across all poses, the only retained pairs with |dd| > 0.05 are descent_arm* / liftmotor_shaft*, 29.49 -> 29.62, F ok (15 pose rows, MEASURED out_run7 vs out). The table's class / verdict / tag definition loses nothing material.
- Column c lacks rows that a and b have (stab_carriage_c / stab_top_c F 10, rail_c / stab_plate_c G 13, frame_upper_c / stab_plate_c G 28). Column c is axis-aligned, so its bbox gap equals the true gap (10.00, 13.00, 28.00) and the prefilter drops it at or above g_min. Sound.

### T4. New contact classes and orientation (sound)
- Load chain stab_carriage -> stab_plate -> stab_top -> stab_post -> stab_ear -> stabilizer_ring: five C pairs at d 0.00 for a, b and c (MEASURED). link_* / ring and link_* / stabilizer_ring: C 0.00, x3 (MEASURED).
- stab_carriage / rail N volume 19,709.4 = 2 x (45 - 34.3) x 15 x 61.4 (DERIVED = MEASURED). It equals 2 x the carriage_* / rail_* 9,854.7.
- Side: rail axis_theta - column theta = +7.79, -7.79, +7.79 for a, b, c (MEASURED), matching guide.rail_side CCW, CW, CCW. stab_carriage theta equals carriage theta: 159.56, 20.44, 279.56 (MEASURED).
- stab_carriage / frame_upper G 4.30 at g_min 4.3 (catalogue H1, DECLARED) pins equality one-sided: it fails below 4.25, and nothing detects an outward drift.
- Edit (test plan, next revision): N check V(stab_carriage_j / rail_j) = guide.stab_block_count x 9,854.7 +- 1. This volume changes if a block sits on the -t side, rides off the rail, or drifts off the face.

### T5. Rod faces: wrong half-space in the neighbour text
- design_12.3.yaml:1419 / 1423 (and 1472 / 1476, 1525 / 1529): "rod nut on the stabilizer top" / "rod nut under the ring". In tension, the bearing faces are the ring top (+z) and the stabilizer underside (-z). The nuts as written load the rod in compression, which contradicts "tension only".
- Edit: "rod nut under the stabilizer" / "rod at the ring underside (tapped, L5)".
- The rod is drawn face to face (506.34 to 1248.34 at capture_end, 742.00, MEASURED), so the through-hole relation is carried by name only. placeholders.md:21 (ring) omits the three D9 link holes; row 24 (stabilizer_ring) lists them. Edit placeholders.md:21: append "; three link holes D9 at r 150, link.angle (tapped M8 per L5)".

### T6. A3-4 nesting tag: premise broken by the 12.3 plan_polys
- The link_210 xy bbox lies inside stab_ear_a's, link_330 inside stab_ear_b's, and receiver_spigot inside receiver_seat's (MEASURED bboxes).
- Neither outer is full-fill. The ear is an L at V 183,750; its bbox (column c) is 135 x 209 x 15 = 423,225. The seat is two U halves at V 190,324, 44 % of its bbox 432,960 (MEASURED).
- A real overlap in these G pairs would be tagged build_artefact. The Step 12.2 ruling (A3-4 sound for full-fill outers) assumed rectangular plan_polys.
- Edit s3d_plan.py:51: "nesting tags build_artefact only when the outer row is not a 12.3 design row (revision '12.3' rows are exact geometry)".
- s3d_plan.py:53 ROW_OMITS tags every stabilizer_ring finding, which masks the ear / stabilizer and link / stabilizer C pairs. Edit: "apply ROW_OMITS only when the finding location lies at r 100 to 112 within stabilizer.pocket_half_width of a roller angle".

### T7. receiver_seat / receiver_spigot (sound, one stale key list)
- The seat hole is a 72-gon circumscribed on r 80.20 (vertices r 80.276). The flats give 0.20 to the spigot r 80 (MEASURED) against g_min 0.1.
- Seat volume (36,080 - 20,219.6) x 12 = 190,324.8 (DERIVED) against 190,323.8 (MEASURED). Spigot z_S 48 to 60 equals the seat band, so the bottoms are flush. receiver_shoulder / seat and base_frame / seat: C 0.00 (MEASURED).
- design_12.3.yaml:1806 to 1807: receiver_spigot keys list base.plate_thickness and base.spigot_hole_dia, but its z_rule reads receiver_seat.thickness. Edit: replace them with receiver_seat.thickness and receiver_seat.spigot_hole_dia.

### T8. Undeclared simplifications
- stab_post V 1,451,750 = 50 x 50 x 580.7 and stab_top V 267,500 = 50 x 50 x 107 (MEASURED): the SHS 50 x 3 (section 564 mm2) is drawn full-fill. The L40 cleats are not drawn.
- Neither appears in placeholders.md. Edit: add row "`stab_post_*` `stab_top_*`: SHS 50 x 50 x 3 drawn as solid 50 x 50 prisms; L40 cleats and M6 sets not drawn (L9 cleat faces)".

Verdict, The Topologist: SIGN WITH EDITS. (1) placeholders.md:26 gear_guard row under "Not drawn (hazards)" (T1). (2) Test plan control restore_node_block (T1). (3) Overlay stabilizer.mass 3.501, hung 20.12 kg, 65.8 N (T2). (4) Test plan N-volume check for stab_carriage / rail (T4). (5) design_12.3.yaml:1419/1423, 1472/1476, 1525/1529 rod face text (T5). (6) placeholders.md:21 ring link holes (T5). (7) s3d_plan.py:51 exclude 12.3 design outers from the nesting tag; s3d_plan.py:53 ROW_OMITS by location (T6). (8) design_12.3.yaml:1806 to 1807 spigot keys (T7). (9) placeholders.md SHS / cleat row (T8).
