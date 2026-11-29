# Step 1.5 (a) params review: S6 on Quinn's Step 12.1 top end, and the S1 to S4 back-edge (The Designer, 2026-11-29)

Sources: `research/quinn/step12.1_feasibility.md` (wins), `research/quinn/cr_scratch/step12.1a_s6_handoff.md`, `research/quinn/cr_scratch/step12.1b_back_cap/back_cap_section.png` and `back_cap_section.py` (geometry of Quinn's section, read for the z_F and r values tagged MEASURED below), `docs/sketches/proposed_params.yaml`, `params.yaml`, `docs/sketches/s1_spec.yaml` to `s4_spec.yaml`, `docs/sketches/check_stack.py` (pose_vars), `docs/sketches/s1_mass_report_r10.json`, `research/sean/cr_scratch/step1.5_systems_engineer_loops.md` (read for agreement only). Working arithmetic: `D:\Unleashed Robotics\_scratch\cutjig\open15\p1\calc.py`.

## Corrections to the brief

1. **F6 basis.** The handoff F6 eye limits (axis 1.28 m, cutter rim 1.35 m, "the NEMA 23 at theta 90 hides the axis") are reproduced only with the eye at theta 90, r 400: 1.285 / 1.347 m z_S at capture_end (DERIVED). The overlay watch position is theta 60 (`operator.watch_theta`, ASSUMED), where the NEMA 23 at theta 90 is off the sightline. With the stabilizer ring added, the stabilizer governs F6 from every azimuth (section 6).
2. **933 N.** 933.05 N is 3 x 2 pi x 0.45 x 0.33 / 0.003, the stall thrust at the overlay `jackscrew.efficiency` 0.33 (DERIVED). The S3 r9 band is 846.64 to 1029.54 N (mu 0.20 to 0.15, DERIVED); 1029.54 governs. Quinn's race check (0.581 at 997.7 N) does not carry the ring-side weight. Stall-down race force = F_stall + (W - drill.mass) g = 1077.6 to 1174.1 N at W 49.90 kg (DERIVED; agrees with the Systems Engineer section 1.3). Race and iris-pinion checks re-run at 1174.1 N plus the hanger weight (Loftsman).
3. **Rod.** Rod 81.24 long (feasibility, R15, DECLARED) runs z_F 31.91 to -49.33 (DERIVED). The handoff H6 bottom z_F -34.20 is superseded.
4. **Drill head against the stabilizer.** The overlay head band (`drill.head_od` 177.8 x `drill.head_length` 106.369 from the tip, ASSUMED) covers tip + 88.5, where Quinn puts the stabilizer rollers on the outer barrel (r 76.2). Both cannot hold: at tip + 88.5 the rollers would run on r 88.9. Decision 2.
5. **Guide rod radius.** Under (A) the ring reaches r 230 at the screw azimuths (Quinn's section, MEASURED: lift ring r 130 to 230 at theta 270, 130 to 262 at theta 90). `guide.radius` 230 puts the rod axis on the ring rim. The rods move out (section 5).
6. **Descent-stop pad.** `frame_upper.stop_pad_r_in` / `r_out` 200 / 215 at `jackscrew.angle[1]` (theta 150) straddles screw b at r 205 under (A) (screw r 199 to 211, DERIVED). The pad moves (Decision 8).
7. **Frame stock.** Members 1923.5 / 1935.5 (DERIVED) against the longest on-hand 30-6060 of 1540 (`stock.on_hand`, DECLARED): no on-hand length fits (Decision 3).
8. **W.** 49.90 kg (48.43 + 1.47, DERIVED; the Loftsman confirms) excludes the stabilizer ring, rollers and hanger. A hanger at 22.5 N/µm adds 14 to 18 kg (section 4, DERIVED). Lift and S3-2 numbers below are given with and without it.
9. **Frame sway.** The 30-6060 second moment of area is not on file (`profile.*` carries area and mass only). Frame numbers in section 5 use I = 2.6e5 mm⁴ (ASSUMED, catalogue class) and E 69 GPa (ASSUMED).
10. **Feasibility "S1 r10: none from 12.1".** The handoff's own key table moves S1 keys (ring position, screw radius, anchors, guides, members, gears), and keys_read at the 1.5 open (MEASURED) confirms S1 r10 reads them. S1 r11 is a drawn change.

## 1. S6 view and plane

| | section_yz (x = 0, viewer at +X, u = +Y) | side_xz |
|---|---|---|
| Meshes | true section of the theta 90 drill and iris pinion pair, stub shafts, both bushings, jaw couplings, NEMA 23 and NEMA 17, support box plates (Quinn's section is this plane) | pinions at 210 / 330 projected at 30 deg off the plane: foreshortened trapezoids, no stub-shaft or bushing section |
| Back cap and bevels | true section: cap cup and bottom plate, flange with integral bevel, flange bolts at theta 90 / 270 (pattern 0 + 30n, DECLARED H8), race ball on Ø302, iris bevel, iris flange, rod | same parts as a silhouette, no inside |
| Weight and stall-down paths | every link of both chains lies in the plane at theta 90 | links hidden behind the drill |
| Screw side | screw c, nut housing, member c at theta 270 (u -): S3 plane, the S3-3 / S6 joint at one figure | screws a, b projected |
| Guide members | rods at 0 / 180 project onto u = 0, behind the drill axis | rods at u = ±(guide.radius) in clear view |
| Stabilizer and hanger | roller and bottom node at theta 270 in the plane; top node at theta 90 in the plane | rollers at 30 / 150 projected |
| Harness | section_yz signed at S3 and S4 (renderer, per-Axes K3 to K9, mark section form) | side_xz used by S1 only |

**Recommendation: section_yz**, pose capture_end (the stall-down pose, the same pose as S3 section A-A). Three Axes: (1) top-end section z_F -150 to +100 (above tip 778.5 to 1028.5), u -340 to +340, at S3 scale (about 2.45 px/mm) so module 3.5 teeth read (S6-b); (2) full-drill section tip - 30 to tip + 1030, u -300 to +300, carrying the stabilizer, hanger, outer and inner barrels and the lateral path; (3) plan inset (end view): both bevels, six pinions, support boxes, lobed ring, screws, guide members, rollers (dashed, below), hanger struts (dashed strips). The guide members read in the plan inset and in S1 / S2; under the rail option (section 5, G4) the theta 270 rail lies in the plane.

## 2. Key table

Count (leaves): 75 added (2.3, hanger.* as six), 44 moved (2.2; `drill.length` and `drill.bore_ceiling_above_tip` re-sourced at the same value, not counted), 25 voided (2.4: 24 overlay leaves plus params `loads.axial_design` to the Step 4 list).

### 2.1 Frame conversion (Design Notes 17: one conversion)

Tip at z_F -928.5 (DERIVED twice: ring underside z_F -88 at tip + 840.5, handoff (A); outer barrel 800 tip to cap underside z_F -128.5, handoff Barrels row). Every z_F value enters as an above-tip key:

above_tip = `drill.length` + `drill.cap_length` + z_F = 928.50 + z_F

`drill.length` keeps 800 with the meaning "tip to back-cap underside (outer barrel exposed length)". The one constant is `drill.cap_top_above_tip` = `drill.length + drill.cap_length` (expr key, DERIVED 928.50).

### 2.2 Keys that move for S1 to S4 under (A)

Status after the value: D = DECLARED, De = DERIVED, A = ASSUMED. Records: S1 = S1 r10, S2 = S2 r11, S3 = S3 r9, S4 = S4 r2.

| Key | Old | New | Unit | Source | Status | Drill-relative expression | Records and rows changed |
|---|---|---|---|---|---|---|---|
| `ring.position_above_tip` | 130 | 840.50 | mm | handoff (A) ring underside z_F -88 | De | `drill.cap_top_above_tip - 88.00` | S1: ring, nut_housing_a/b, nut_a/b (nut_z), guide_lug_a/b, guide_bushing_a/b, motor_mount_a/b, bearing, gear, gear_hub, pinion_a/b, motor23_a/b, motor_shaft_a/b, pinion_axis_a/b; S1-4, S1-5b, S1-7; RPT highest_point, ring_position, com_height, tip_force. S2: the same rows' z bands, S2-5b. S3: ring, nut_housing_c, nut_c, nut_screws_c, bearing, gear, gear_hub, pinion_c, motor23_c, motor_shaft_c, motor_mount_c, pinion_axis_c; S3-3 links; load arrows. S4: read, no drawn row moves (ring above the crop) |
| `jackscrew.pitch_radius` | 160 | 205 | mm | handoff H4 | D | plan key, no z | S1: screw_a/b, nut_a/b, nut_housing_a/b, anchor_a/b, guide_a/b, liftmotor_a/b, bracket arms (r 181 to 244 becomes 226 to 244), descent_stop(_post). S2: every screw-set row, S2-2 (205 - 21 - 86.2 = 97.80, De), S2-5a (23.36, handoff De). S3: screw_c set, inset |
| `jackscrew.anchor_z` | 265 | 975.50 | mm z_A | handoff (A) | De | old value + 710.50, the ring-position shift (De); the S1-4 band moves with it | S1, S2, S3 screw, anchor, liftmotor, bracket_anchor, descent_stop_post rows; S1-4 margin 10.84 unchanged (De, shift-invariant) |
| `jackscrew.top_guide_z` | 1165 | 1875.50 | mm z_A | anchor_z + 900 | De | expr unchanged | S1, S2, S3 guide rows, bracket_guide, guide ties, K6 stack_ties member_top_a/_b/_c; S4 reads the term, no drawn row |
| `jackscrew.anchor_bearing_z` | 280 | 990.50 | mm z_A | handoff | De | expr | S3 anchor_bearing_c, span_lt (L_t 870 unchanged) |
| `jackscrew.guide_bearing_z` | 1150 | 1860.50 | mm z_A | handoff | De | expr | S3 guide_bearing_c, span_lt |
| `jackscrew.thread_start_z` / `thread_end_z` | 300 / 1120 | 1010.50 / 1830.50 | mm z_A | handoff | De | +710.50 | S3 screw_c thread band, S1 screw lead ticks |
| `frame_upper.member_length` | 1213 | 1923.50 | mm | handoff | De | expr | S1 frame_upper_a/b, S2 member z bands, mass report |
| `frame_upper.member_length_rail` | 1225 | 1935.50 | mm | handoff | De | expr | S2 frame_upper_c, S3 member c |
| `guide.length` | 1200 | 1910.50 | mm | handoff (rod top 1922.5) | De | old + 710.50; rod top 1922.5, 13 below the member top as at S1 r5 | S1 guide_member(_b), guide ties; mass report |
| `guide.top_support` (text) | tie z_A 1165 to 1225, rod top 1212 | tie z_A 1875.5 to 1935.5, rod top 1922.5 | | handoff | De | text | S1, S2 guide_tie_a/_b |
| `guide.radius` | 230 | 255 | mm | ring rim r 230 under (A) + LM30UU housing r 27.5 - 2.5 overlap into a lug | A | plan key | S1, S2 guide_member, guide_bushing, guide_lug rows (section 5) |
| `guide.rod_od` | 20 | 30 | mm | section 5 (Decision 4) | A | | S1, S2 guide rows; mass report (2 x 10.67 kg, De) |
| `guide.bushing_*` | LM20UU 32 x 42, housing 40, drop 30 | LM30UU 45 x 64, housing 55, drop 52 | mm | catalogue class | A | drop = length - ring.thickness | S1, S2 guide_bushing rows; S2-5a unaffected (theta 0 / 180) |
| `ring.od` | 420 | VOID, replaced by `ring.r_base` 230 and `ring.lobe_r_out` 262 | mm | Quinn section (MEASURED) | D | plan keys | S1, S2, S3 ring rows (lobed plan_poly in S2) |
| `ring.clearance_bore` | 200 | 260 | mm | Quinn section, ring r 130 | D | | S1, S2, S3 ring; cap r 118 clears by 12.00 (De) |
| `ring.guide_lug_r_out` / `_half_width` | 250 / 20 | 285 / 27.5 | mm | rod r 255 + housing r 27.5 + 2.5 | A | | S1, S2 guide_lug rows |
| `ring.mass` | 6 | 4.2 | kg | plate Ø460 / Ø260 x 12 with three lobes 3.85 (De) + housings | A | | W item (Loftsman's table governs) |
| `gear.tooth_count` | 60 | 96 | | H1 | D | | S1, S2, S3 gear rows; S2-3 |
| `gear.pitch_diameter` | 250 | 336.00 | mm | H1 | De | | S1, S2, S3 gear, pinion placement; S2-3 |
| `gear.pitch_angle` | 71.565 | 80.538 | deg | H1, atan(96 / 16) | De | | S1, S3 gear section |
| `gear.od` | 252.64 | 337.15 | mm | H1 (T12a-3 basis) | De | | S1, S2, S3 gear |
| `gear.face_width` | 30 | 30 | mm | H1 | D | | no change |
| `pinion.tooth_count` | 20 | 16 | | H3 | D | | S1, S2, S3 pinion rows |
| `pinion.pitch_angle` | 18.435 | 9.462 | deg | H3 | De | | pinion rows |
| `pinion.pitch_diameter` | 83.33 | 56.00 | mm | H3 | De | | pinion rows |
| `pinion.outer_diameter` | 91.24 | 65.99 | mm | H3 | De | | pinion rows, motor z |
| `pinion.r_toe` | 96.54 | 137.72 | mm | H3 toe tip (section MEASURED); toe pitch point 138.41 (De) | De | | pinion place r_in |
| `pinion.r_heel` | 125 | 168.83 | mm | Quinn section pinion heel face (MEASURED) | De | | pinion place |
| `pinion.hub_length` | 15 | 8.50 | mm | hub r 168.83 to 177.33 (MEASURED) | De | | pinion place r_out |
| `pinion.axis_above_ring_top` | 52 | 44.00 | mm | drill pinion axis z_F -32, ring top z_F -76 | De | `(drill.cap_top_above_tip - 32.00) - (ring.position_above_tip + ring.thickness)` | pinion, motor23 z_rule |
| `pinion.motor_r_in` | 142 | 257.83 | mm | H4 (A) motor face | De | | motor23 place; S2-5b; plan extent r 333.83 (De) |
| `pinion.motor_body` | 57 | 57.2 | mm | H4 / R5 | D | | motor23 rows |
| `pinion.mass` | 0.5 | 0.4 | kg | 16 T m 3.5, face 30, 4140 | A | | W item |
| `pinion.motor_shaft_od` / `_length` | 8 / 21 | 8 / 21 | mm | NEMA 23 common; coupling bore | A | | no change |
| `drill.mass` | 8 | 35.16 | kg | feasibility (Loftsman 3d); 26.51 CF-PC recorded as `drill.mass_cfpc` | D | | S3 load_cases W, S3-2, RPT; S1 mass report (Decision 9) |
| `drill.rpm` | 60 | 30 | rpm | H9 | D | | S1 watch row text; RPT |
| `drill.bore_ceiling_above_tip` | 800 | 800 (re-sourced) | mm | cap underside z_F -128.5; the spider spigot face (other developer) may sit lower; S1-5a margin 192.34 against 25 (handoff, De) allows 167.34 of spigot | A | `drill.cap_top_above_tip - drill.cap_length` | no value change; source text only |
| `drill.length` | 800 | 800 (re-sourced) | mm | outer barrel tip to cap underside, handoff Barrels row (ASSUMED by Quinn) | A | | no value change; meaning text |
| `drill.head_length` | 106.369 | 70 | mm | Decision 2: head band ends 8.5 below the stabilizer ring underside (tip + 78.5) | A | | S1, S2, S3, S4 drill_head rows; drill_tube z_min; S4 drawn change |
| `liftsync.switch_r_in` / `_r_out` / `lever_r_tip` | 190 / 210 / 182 | 235 / 255 / 227 | mm | shift with pitch radius (+45) | De | | S3 home switch rows |
| `frame_upper.stop_pad_*` | r 200 to 215 at theta 150 | r 200 to 215 at theta 168 (new `frame_upper.stop_pad_theta`) | mm, deg | Decision 8 | A | | S1, S2 descent_stop, descent_stop_post |
| `loads.axial_design` (params) | 1000 | retired, Step 4 list (overlay cannot shadow, K2) | N | Quinn R2a | D | | S3 cut case, S3-1, S3-3 sense, RPT kept_axial / wob_max |

S1-1 to S1-3, S1-5a, S1-6 values: unchanged (tip-based). S1-5a 192.34 (handoff, De) against g_stop 25. S1-4 10.84 unchanged.

### 2.3 New keys for S6 (and for S1 to S3 rows that draw the top end)

Every z key below is above the tip, value = 928.50 + z_F. Source "Q" = Quinn's section script geometry (`back_cap_section.py`, MEASURED from a DECLARED drawing).

| Key | Value | Unit | Source | Status | Expression |
|---|---|---|---|---|---|
| `drill.cap_length` | 128.5 | mm | H7 | D | |
| `drill.cap_top_above_tip` | 928.50 | mm | | De | `drill.length + drill.cap_length` |
| `drill.cap_od` / `cap_bore` | 236 / 220 (Ø206 at the input shoulder) | mm | H7, Q | D | |
| `drill.cap_wall` | 12 | mm | H7 (end walls) | D | |
| `drill.cap_dowels` | 6 x Ø4 at z_F -123.5 (805.00 above tip) | | Barrels/Joints row | D | `drill.cap_top_above_tip - 123.50` |
| `drill.barrel_socket` | Ø152.60 H9 x 10, z_F -128.5 to -118.5 (800.00 to 810.00) | mm | Joints row | D | |
| `drill.inner_barrel_od` / `_id` | 139.70 / 133.35 | mm | R7 | D | |
| `drill.sleeve_wall` | 3.175 (PTFE, top end z_F -118.5) | mm | R7, Q | D | |
| `drill.flange_thickness` | 12 (z_F 0 to 12; back face 940.50) | mm | H1 | D | `drill.cap_top_above_tip + 12.00` |
| `drill.flange_pilot` | Ø236 H7 x 4 (z_F -4 to 0) | mm | H8 | D | |
| `drill.flange_bolts` | 12 x M6 SHCS, Ø6.3 holes, PCD 142.01, 0 + 30n deg, heads z_F 12 to 18 | | H8, Q | D | |
| `drill.rod_d` / `rod_length` | 8 / 81.24 | mm | H6, R15 | D | |
| `drill.rod_top_above_tip` | 960.41 | mm | H6 z_F 31.91 | De | `drill.cap_top_above_tip + 31.91` |
| `drill.rod_bore` | 12 (2.0 radial gap) | mm | H6 | D | |
| `drill.hex_socket` | 8 A/F x 22.1 engagement in the Ø24.8 sun-shaft section | mm | R15 | D | |
| `drill.mass_cfpc` | 26.51 | kg | feasibility | D | |
| `gear.module` | 3.5 | mm | H1 | D | |
| `gear.apex_above_tip` | 896.50 | mm | H1 apex z_F -32.00 | De | `drill.cap_top_above_tip - 32.00` |
| `gear.tooth_face` | toe r 138.67 at z_F -10.50, heel r 168.32 at z_F -5.91 (918.00, 922.59) | mm | Q | D | relative to cap top |
| `gear.material` | 6061-T6, Type III hard anodize | | feasibility | D | |
| `gear.iris_apex_above_tip` | 988.41 | mm | H2 apex z_F +59.91 | De | `drill.cap_top_above_tip + 59.91` |
| `gear.iris_underside_above_tip` | 944.41 | mm | H2 z_F 15.91 | De | `drill.cap_top_above_tip + 15.91` |
| `gear.iris_tooth_face` | heel r 168.32 at z_F 33.82, toe r 138.67 at z_F 38.41 (962.32, 966.91) | mm | Q | D | |
| `gear.iris_ledge` | r 114 to 137, z_F 15.91 to 23.91 | mm | Q | D | |
| `iris_flange.od` / `thickness` / `hub_od` | 252 / 8 / 30 | mm | H2, Q | D | disc z_F 23.91 to 31.91 (952.41 to 960.41) |
| `race.ball_count` / `ball_d` / `ball_circle_d` | 74 / 12.7 / 302 | /mm | H5 | D | |
| `race.ball_centre_above_tip` | 941.98 | mm | Q z_F 13.48 | De | `drill.cap_top_above_tip + 13.48` |
| `race.groove` | drill side 90 deg V (r 143.5 to 158.5, floor z_F 4.5); iris side R 6.40 arc | | H5, Q | D | |
| `race.inserts` | V insert r 141.0 to 161.0, z_F 2.5 to 12.0; arc insert r 143.0 to 159.0, z_F 15.91 to 22.83; hardened steel, pressed and bonded | mm | feasibility | D | |
| `pinion.iris_axis_above_tip` | 988.41 | mm | H3 z_F +59.91 | De | `drill.cap_top_above_tip + 59.91` |
| `pinion.iris_motor_class` / `iris_motor_body` / `iris_motor_length` | NEMA 17 / 42.3 / 48 | mm | H4, R5 | D | body z_F 38.76 to 81.06 |
| `pinion.material` | 4140 QT | | feasibility | D | |
| `pinion.stub_shaft_d` / `stub_shaft_r` | 12 / r 137.72 to 230.83 | mm | Q, fit r6 (A) | D | |
| `pinion.bushing` | flanged bronze Ø12 / Ø16 x 10, flange Ø22 x 1.5, two per pinion at r 183.83 and 213.83 (12 total) | mm | Q | D | |
| `pinion.coupling` | jaw coupling Ø25 x 30, r 220.83 to 250.83 (6 total) | mm | Q | D | |
| `supportbox.count` / `angle` | 3 / `pinion.angle` | | handoff (A) | D | |
| `supportbox.inner_plate_r` / `outer_plate_r` / `motor_plate_r` | 178.83 to 188.83 / 208.83 to 218.83 / 251.83 to 257.83 | mm | Q | D | |
| `supportbox.side_plate` | two plates at ±30 from the radial (box 60 wide), 6 thick | mm | Q (side plates at x ±30); thickness A | A | |
| `supportbox.top_above_tip` | 1012.56 | mm | Q plate top z_F 84.06 | De | `drill.cap_top_above_tip + 84.06` |
| `supportbox.mass` | 1.2 each | kg | 6061 plates, about 0.43 L | A | |
| `ring.r_base` / `ring.lobe_r_out` / `ring.lobe_half_width` | 230 / 262 / 40 | mm | Q; lobe width box 60 + 2 x 10 | D / D / A | |
| `stabilizer.position_above_tip` | 88.5 | mm | feasibility, R12 (z_F -840) | D | `drill.cap_top_above_tip - 840.00` |
| `stabilizer.stiffness_min` | 22.5 | N/µm | feasibility open item 1 | D | |
| `stabilizer.lateral_tip_load` | 100 | N | Quinn Detail 2 item 3(a) | D | |
| `stabilizer.roller_count` / `roller_angle` | 3 / [30, 150, 270] | /deg | Engineer 3b; Systems Engineer finding 6 | D / A | |
| `stabilizer.roller` | cam follower OD 32 x 14 on an M12 eccentric stud (±0.5), KRE32 class | mm | catalogue class | A | |
| `stabilizer.ring_id` / `ring_od` / `ring_thickness` | 200 / 280 / 20 (tip + 78.5 to 98.5) | mm | bore passes the 177.8 head at assembly with 11.1 a side | A | |
| `hanger.*` | section 4 | | | A | |
| `guide.lateral_allowance` | 0.79 | mm | feasibility basis (b) | D | |
| `liftload.f_stall_fault` | [846.64, 1029.54]; 933.05 at eta 0.33 | N | S3 r9; Quinn | De | |
| `operator.watch_theta` | 60 (unchanged) | deg | | A | |

### 2.4 Keys with no role under (A), and what replaces them per spec

| Key(s) | Status | S1 | S2 | S3 | S4 | S6 |
|---|---|---|---|---|---|---|
| `bearing.*` (8 leaves) | VOID (N4 answered: no drill-to-ring bearing, R9); `bearing.axial_rating_up` retired by Quinn | row bearing deleted; ring_on_tube predicate rewritten (2.6) | row bearing deleted | row bearing deleted; ring\|bearing, bearing\|drill_tube chain links replaced by the iris-path segment certified by S6 | none | none |
| `drill.top_block_length`, `_od`, `_mass` | VOID (top end is the cap, flange and bevel stack) | row drill_top_block replaced by rows back_cap, drill_flange (with drill bevel), iris_bevel, iris_flange; keep-out z_max top_block_top becomes cap underside | n/a (not drawn) | row drill_top_block replaced as in S1 | stack name only | rows in section 3 |
| `gear.bore`, `gear.hub`, `gear.hub_mass`, `gear.mass`, `gear.toe_tip_above_pinion_axis`, `gear.back_face_above_pinion_axis` | VOID (bevel integral with the flange; mass inside drill.mass) | gear and gear_hub rows become drill_flange (bevel) with z from `gear.tooth_face` and `drill.flange_thickness` | gear annulus becomes the drill-bevel annulus r 6 to 168.58, iris bevel annulus r 114 to 168.58 (z-separated) | as S1 | n/a | |
| `ring.gear_seat`, `ring.bearing_seat`, `ring.pinion_support`, `ring.motor_mount_height`, `ring.motor_mount_*` | VOID / rewritten | motor_mount_a/b become support_box_a/b | motor_mount_a to c become support_box_a to c | motor_mount_c becomes support_box_c | n/a | |
| `drill.top_block_mass`, `bearing.mass`, `gear.mass`, `gear.hub_mass` in W | out of W | mass report item list rewritten: drill.mass, ring, 3 x NEMA 23, 3 x NEMA 17, 6 pinions, 6 stub shafts, 12 bushings, 6 couplings, 3 support boxes, 3 nuts, 2 guide bushings, iris head (Quinn's W), stabilizer and hanger (new) | | load_cases W | | |
| `loads.axial_design` | retired (Step 4) | | | cut case deleted; S3-1 on stall_down (Systems Engineer section 2) | | |

### 2.5 K7 g_min seed changes (detail 1.0)

1. Keep-out seed: the stabilizer rollers join the exemptions (C on the outer barrel at r 76.2, inside 86.2). The keep-out band ends at the cap underside (`drill.cap_top_above_tip - drill.cap_length`); above it the drill's own parts are the envelope.
2. Rotating drill parts (cap r 118, flange and bevels r 168.58, iris flange r 126) against the fixed-to-ring parts (ring bore r 130, inner bushing plate r 178.83, hanger struts): G 10. Cap to ring bore 12.00 (De) passes.
3. Pinion heel or hub to the inner bushing plate flange: G 10 per the handoff least clearance 10.00 (H4, De); drill pinion toe to cap OD 19.72 (H3, De).
4. Rod in the drill-flange, cap-wall and input-spider bores: G 2.0 (H6, D), stated per pair; relative rotation by design.
5. Iris pinion toe lower edge to iris flange top: 0.81 axial, 11.72 radial (Q, De): G 10 on the radial distance.
6. Stabilizer ring and hanger at capture_end against the base parts (S1-5b group): G 10; stabilizer underside 263.34 z_A against the collar top 159.84 (103.50, De).
7. The "moving parts against fixed frame members and lift motors, G 10" seed adds the support boxes, NEMA 17s, hanger struts and stabilizer ring. Ring rim r 230 to member inner face r 244: 14.00 (De).

### 2.6 Predicates that change with the keys (S1 rubric_additions, K8)

- "ring assembly on the drill tube between the head and the top-end block" becomes: ring underside above the stabilizer ring top and below the drill bevel tooth toe; cap inside the ring bore (K8 between and inside).
- "motors outboard of the pinions, below the gear back face" becomes: NEMA 23 below the drill bevel, NEMA 17 above the iris bevel, both outboard of the support box motor plate (r >= 257.83).
- "drill head at the bottom and the top-end block at the top" becomes: head at the bottom, back cap and flange stack at the top.
- New senses: drill pinions below the drill bevel (teeth down); iris pinions above the iris bevel (teeth up); race between the two bevels.

## 3. Shape notes (8.4b), S6 parts

Each note goes into the spec `shape` field. Every named sub-part has a row or a `not_drawn` entry (detail 1 common (b)).

| Part | Shape note |
|---|---|
| Back cap | Cup in true section: wall r 110 to 118 from z_F -128.5 to -40.2, thicker shoulder r 103 to 118 from -40.2 to -12.0, aft end wall 12 thick r 6 to 118 (rod bore Ø12); bottom plate 12 thick with bore Ø141 and the barrel socket Ø152.60 x 10; six Ø4 dowels drawn as short cross lines at z_F -123.5 (two in plane). Aluminium hatch. Interior (PSRU) drawn as Quinn's section in Axes 1, or one hatched block labelled "PSRU double planetary, Quinn 12.1 (see back_cap_section.png)" in Axes 2 |
| Flange with integral drill bevel | One body, one hatch: disc r 6 to 168.32, z_F 0 to 12; pilot lip r 118 to 124 down to z_F -4 over the cap OD; bevel rim four-vertex section toe (138.67, -10.50) to heel (168.32, -5.91), teeth DOWN; V groove on the back face (r 143.5 to 158.5, floor z_F 4.5) with the insert outline r 141 to 161, z_F 2.5 to 12 drawn as a second hatch; 12 x M6 heads on the top face at PCD 142.01 (two in plane, shanks dashed into the cap wall 10 deep) |
| Iris bevel | Ring section: ledge r 114 to 137 at z_F 15.91 to 23.91, rim r 137 to 168.32 at 15.91 to 27.91, tooth rim heel (168.32, 33.82) to toe (138.67, 38.41), teeth UP; R 6.40 arc groove on the underside over the ball; arc insert r 143 to 159, z_F 15.91 to 22.83 as a second hatch |
| Race and inserts | One ball circle Ø12.7 per side at r 151, z_F 13.48, drawn as a section circle (steel); label "74 x Ø12.7 on Ø302". Inserts hatched steel inside both bevels |
| Iris flange | Disc r 4 to 126, z_F 23.91 to 31.91 on the iris-bevel ledge; hub r 4 to 15 down to 15.91; Ø3 cross pin at z_F 19.91 through hub and rod |
| Rod | Ø8 steel, z_F 31.91 to -49.33, hex 8 A/F x 22.1 at the bottom in the sun-shaft socket; clear Ø12 bores drawn in the flange, cap wall and input spider |
| Stub shafts (6) | Ø12 radial bars r 137.72 to 230.83 on the pinion axis; centre line extended dash-dot through pinion, bushings and coupling |
| Bronze bushings (12) | Flanged sleeves Ø12 / Ø16 x 10 in the inner and outer bushing plates, flange 1.5 on the inboard face; bronze hatch |
| Support box | Four plates standing on the ring lobe top (z_F -76) to z_F 84.06: inner bushing plate r 178.83 to 188.83, outer bushing plate r 208.83 to 218.83, motor plate r 251.83 to 257.83, each with the two shaft holes (drill at z_F -32, iris at 59.91); side plates at ±30 shown beyond as an outline; bolts to the lobe drawn as two short verticals per plate foot. Reads as an open box with two shafts through it |
| Jaw couplings (6) | Ø25 x 30 r 220.83 to 250.83: two hubs and a spider band drawn as three rectangles |
| NEMA 23 (3) | 57.2 square x 76 body on a radial axis, face on the motor plate at r 257.83, z_F -60.6 to -3.4; pilot boss and Ø8 shaft into the coupling; connector stub outboard |
| NEMA 17 (3) | 42.3 square x 48 body, face r 257.83, z_F 38.76 to 81.06; Ø5 shaft into the coupling (bore step drawn in the coupling) |
| Drill and iris pinions (6) | Four-vertex trapezoid: toe (137.72, axis ±27.19), heel (168.83, axis ±33.0), hub r 168.83 to 177.33 x 30; toothed flank toward its bevel (drill pinion upper flank, iris pinion lower flank); pitch line dashed |
| Ticks | Drill bevel: 6 ticks normal to the tooth face from toe to heel, pointing down; iris bevel: 6 ticks pointing up; each pinion: 4 ticks on its toothed flank pointing at the bevel; tick length = whole depth 7.7 (module 3.5 x 2.2, De), at least 12 px at the saved scale. Ticks are drawn if named (S3 position, Design Notes 35 carry) |
| Cutter ticks | Head bottom edge: ticks every 10 mm of u across the head, pointing down, length 5; label "cutter / iris head ASSUMED (other developer)" |
| Lobed ring | Plate 12 thick in section: r 130 to 262 at theta 90 (u +), r 130 to 230 at theta 270 (u -) with the nut housing Ø50 x 30 (z_F -97 to -67) at r 205; plan: Ø460 base with three lobes to r 262, 80 wide, at 90 / 210 / 330; guide lugs to r 285 at 0 / 180 |
| Outer barrel, inner barrel, PTFE sleeve | Three concentric thin walls in section: outer r 73.03 to 76.2 (tip to z_F -118.5, socketed), sleeve 3.175 between, inner r 66.68 to 69.85; inner barrel hatched as "other developer (R14)" above the spider joint; break lines at mid-length in Axes 1 |
| Stabilizer ring | Steel ring r 100 to 140, tip + 78.5 to 98.5; roller brackets on the top face at 30 / 150 / 270 carrying the eccentric studs vertical; bottom hanger nodes as clevis lugs on the top face at r 125 |
| Rollers (3) | Cam follower OD 32 x 14, axis vertical, rolling on the barrel OD at tip + 88.5; eccentric stud M12 with its lock nut above the bracket; the theta 270 roller in section, 150 beyond |
| Hanger | Six steel tube struts 42.4 x 4 (section 4): in-plane nodes sectioned (top theta 90, bottom theta 270), struts beyond drawn as projected outlines, struts in front cut away; clevis pins as Ø12 circles at the nodes |
| Guide member | Section 5 pick. Rods: Ø30 round bars to z_A 1922.5 with clamp blocks at both ends; LM30UU housings Ø55 under the lugs. In S6 the rods appear in the plan inset only (they project onto u = 0) |
| Callout | "Iris and spider-to-inner-barrel joint: other developer (Notes from Quinn item 7)" on the hatched block, K9 |

Part list for the (b) sign-off: back_cap, cap_dowels, barrel_socket, drill_flange, flange_bolts, race_ball, race_inserts, iris_bevel, iris_flange, rod_pin, rod, drill_pinion_c, iris_pinion_c, drill_stub_c, iris_stub_c, bushings x 4 (theta 90), couplings x 2, support_box_c (four plates), motor23_c, motor17_c, ring, nut_housing_c, screw_c, member_c, outer_barrel, sleeve, inner_barrel (other developer), head, stabilizer_ring, roller_c (270), hanger struts in view, plan inset rows. Not drawn with reason: PSRU internals in Axes 2 (Axes 1 carries them); 72 race balls off the plane; side plates in front; pinion sets a, b (beyond, plan inset only).

## 4. Stabilizer hanger

**Form drawn: a six-strut hexapod.** Three top nodes on the ring underside under the lobes at theta 90 / 210 / 330, r 235 (between the outer bushing plate r 218.83 and the motor plate r 251.83, bolted through the lobe with the box feet); three bottom nodes on the stabilizer ring top at theta 30 / 150 / 270, r 125 (over the rollers). Each top node feeds the two bottom nodes 60 deg either side. Members: steel tube 42.4 x 4.0 (EN 10219 class), six off, length 779.1 (De). Joints: welded clevis tabs at each strut end, double shear, reamed Ø12 pins H7 / g6, bolted node blocks (aluminium on the ring lobe, steel on the stabilizer ring). No rod ends (radial play kills the stiffness).

| Item | Value | Tag |
|---|---|---|
| Vertical drop, ring underside to stabilizer | 752.00 (840.5 - 88.5) | De |
| Strut horizontal projection | 203.7 | De |
| sin² alpha | 0.0683 | De |
| Strut axial stiffness EA / L (A 482.5 mm², E 200 GPa) | 123.9 kN/mm per strut (L 779.1) | De, E ASSUMED |
| Lateral stiffness, struts only, pinned ideal joints: 3 k_s sin² alpha | 25.4 N/µm (Ø40 x 4: 23.8; Ø45 x 4: 27.1) | De |
| Strut mass, six off | 17.7 kg | De |
| Lower bound on strut mass for 22.5 N/µm, any section, this geometry | 15.7 kg (k per kg 1.43 N/µm, De); 14.0 kg with top nodes at r 250 | De |
| Sector intrusion (theta 90 +- 45) | struts from the theta 90 node lie inside the sector from the ring underside down to 1231 z_S at load, r 128 to 235 (De); above the hand band | De |

Margins: 25.4 against 22.5 (struts only). Node blocks, pin clearance and the 12 mm lobe in bending take the remainder; the Loftsman's estimate includes them. Below 22.5 with joints included, the next step is Ø48.3 x 4 (k 29.3 struts only, De; mass 20.4 kg).

Why this form: three plain cantilevers need I about 5.0e6 mm⁴ each (Systems Engineer finding 7), 100 x 100 x 8 box, over 50 kg. A cylindrical skirt reaches 22.5 at about 12 kg (steel, r 125, bending only, De) but closes the barrel from view and access and carries the same mass class. The hexapod carries the lateral load axially, leaves the barrel visible, and its bottom nodes sit on Quinn's roller azimuths.

**Cost that has to be faced:** 22.5 N/µm over a 752 mm drop costs 14 to 18 kg of steel in any form inside r 250 (De). W goes from 49.90 to about 67 to 70 kg with the stabilizer ring (about 2 kg, A). That moves the lift (section 5, last table) and is Decision 5.

Stand-in rule for S6 r1: the hexapod is drawn as stated with `stand_in_owner` The Designer and a figure-note line "hanger: stiffness DERIVED struts only; Loftsman estimate open". Quinn's T12a-4 / -11 / -18 re-run on the drawn hanger (feasibility open item 3).

## 5. Guide members under 100 N lateral

Quinn's rods: 1.16 (ends fixed) to 4.62 mm (ends pinned) at Ø20 over 1910.5 against 0.79 (DECLARED). The Systems Engineer names the nut radial float 0.5 as the binding limit (finding 1; 0.30 with e_align 0.2 ASSUMED). The rod ends are only as fixed as the frame top. Three 30-6060 members 1923.5 tall, fixed at the plate and tied at the top with no bracing, sway 1.10 mm under 100 N (3 x 12 E I / L³ = 90.8 N/mm, I ASSUMED 2.6e5 mm⁴, De). A rod tied to an unbraced frame counts as pinned.

Bracing constraint: the triangle between member centres has sides 137 from the axis (274 cos 60, De); the ring (r 230), lobes (262) and motors (334) pass through every face plane between members. No planar brace can sit between members below the highest moving part at park, 1981.25 z_A (De). A top tie triangle has to clear it: underside at 1991.25 z_A or above, frame top at 2051.25 z_A (2111.25 z_S, De).

| Option | Deflection at 100 N (De) | S2 cost | S1 cost |
|---|---|---|---|
| G1 Ø30 rods, ends clamped, top tie on the existing arms (no frame change) | rod 0.23 + frame top about 1.1 (rod top on a swaying member): fails | rod circles Ø30 and LM30UU housings Ø55 at r 255, lugs to r 285 (S2-5a unaffected at 0 / 180) | rods 2 x 10.67 kg; drawn wider |
| G2 Ø35 rods, ends clamped, top ends in a top ring triangle at 1991.25 to 2051.25 z_A, members to the triangle | rod 0.12; frame with a rigid top 1.10 (members bend as fixed-guided columns): fails without stiffer columns | top triangle chords drawn in plan (r 137 at the chord midpoints, over the support boxes) | members 2.05 m, frame top 2111 z_S (+111 over 2000); rods 2 x 14.5 kg |
| G3 Three rods | a third rod cannot sit at 120 deg: the free azimuths are the motor azimuths 90 / 210 / 330 and the screw azimuths 30 / 150 / 270; a rod at 240 or 300 adds about 1.5x in one direction only | one more housing; inside no sector, but between a support box and a member | third rod and lug |
| G4 Profile rails on the side faces of the three members, three carriages on ring ears at theta 30 / 150 / 270 + 15 deg | column bending governs: same 1.10 frame sway at a rigid top, worse without; rail stiffness irrelevant until the columns stiffen | ears at r 274 to 310 beside each member; S2-5a: ear at 150 + 15 = 165 deg clears the sector edge at 135 | rails 3 x about 1.9 m (new stock), carriages in W |
| G5 Stiffer columns plus G1: paired 30-6060 (60 x 120, 120 radial) or steel 60 x 60 x 4 tube, top tie triangle above the moving envelope, Ø30 rods clamped | columns 5x to 8x stiffer (I 1.3e6 to 2.2e6 mm⁴ class, A): frame 0.14 to 0.21 + rod 0.23 = 0.37 to 0.44 against 0.79, and against 0.5 float it passes only with e_align at or below 0.06 | as G2 plus member outlines 60 x 120 | as G2; six member lengths about 2.05 m to buy |
| G6 Ask Quinn whether the 100 N tip lateral case survives precast cores (no drilling) | if retired: G1 at Ø20 stands, stabilizer kept for coaxiality only, hanger target re-set | none | none |

**Recommendation:** send G6 to Quinn now (the case's params source, `loads.lateral`, is a cutting side load on the core, DECLARED for the old drilling case). For S2 r12 / S1 r11 draw G1 (Ø30 clamped rods at r 255) with the frame sway reported (RPT s6_guide_deflection, s6_frame_sway) and G5 named as the Step 2 frame row. G2 and G4 do not pass without G5's columns.

**Lift load with the new W (Tr12x3, NEMA 17 0.45 N m holding, ASSUMED):**

| Case | Per screw (N) | Torque per screw mu 0.15 / 0.20 (N m) | Of holding |
|---|---|---|---|
| W 49.90 | 163.2 | 0.214 / 0.260 | 0.48 / 0.58 |
| W 49.90 + 0.5 m core 10.4 kg | 197.2 | 0.259 / 0.314 | 0.58 / 0.70 |
| + hanger and stabilizer (about 19.7 kg) + core | 261.6 | 0.343 / 0.417 | 0.76 / 0.93 |

DERIVED. At `liftload.rapid_speed` 25 mm/s the screw turns 500 rpm, where a NEMA 17's pull-out torque is commonly 40 to 60 percent of holding (ASSUMED, no motor curve on file). The last row does not lift at rapid. S3-2 margins (P_cr 1363.8 N, L_t 870, K 0.7, De): static 8.36, capture 6.92, capture with hanger 5.21 against SF 3; the stall cases do not depend on W. Decision 6.

## 6. Motor azimuth phase

Keep pinions at 90 / 210 / 330.

1. The screw gaps are 90 / 210 / 330, and the members sit at 30 / 150 / 270 at r 274. A motor at r 257.83 to 333.83 at a screw azimuth hits its member (r 244 to 304). Rotation by 60 is out.
2. Rotation by 30 (60 / 180 / 300) puts a motor at 60, inside the theta 90 +- 45 sector, and one at 180 on the guide rod. No gain.
3. F6 (eye 1.6 m z_S, r 400, De, stabilizer ring r 140 ASSUMED, bottom at tip + 78.5):

| Pose | Blocker | Axis eye limit (z_S) | Cutter rim r 88.9 (z_S) |
|---|---|---|---|
| capture_end, eye theta 90 | NEMA 23 at theta 90 (handoff basis) | 1.285 | 1.347 |
| capture_end, eye theta 60 | ring r 230 alone | 1.707 | 2.098 |
| capture_end, any eye azimuth | stabilizer ring | 0.469 | 0.723 |
| start, any eye azimuth | stabilizer ring | 1.119 | 1.373 |

The stabilizer ring hides the cutter from a standing 1.6 m eye at every pose and every azimuth. Motor phase does not change F6. T2-a closes with a camera on the stabilizer ring (it moves with the drill, about 0.1 m from the cutter) or an end-of-cut indicator.
4. S2-5a: 23.36 lift motor to sector edge (handoff, De; 11.71 at r 160). S2-5b at load: lowest moving part in the sector is the drill head tip 959.84 z_A (margin 19.84, unchanged); stabilizer ring underside 1038.34 z_A (98.34 over 940); NEMA 23 at theta 90 bottom 1827.74 z_A (887.74 over).
5. Head strike at load: NEMA 23 at theta 90 overhangs the stance (r 304 to 333.83) at 1887.7 to 1944.9 z_S; support box at theta 90 from the ring top 1872.34 to 2032.40 z_S (De). Step 2 guard row (T2-d, section 8).

## 7. S6 check set (replaces S6-1 to S6-5)

Pose capture_end unless stated. "Chain" = every consecutive pair class C in its certifier with a named face and sense (S3-3 form), kinds face, fastened, one_body, mesh, rolling, declared.

| ID | Check | Z | B | Source |
|---|---|---|---|---|
| S6-1 | Flange-to-cap joint: flange underside on the cap aft face (C, face z_F 0, sense down); pilot r 118 on the cap OD within the H7 band; 12 bolts on PCD 142.01, two in plane, head on flange top, thread in the cap wall | fixture from the spec | flange drawn 1 above the cap; pilot bore = cap OD - 1 | H8; replaces gear-bore fit |
| S6-2 | Bevel geometry, both sets from the drawn trapezoids: pitch lines meet within 0.5 of the axis at `gear.apex_above_tip` (drill) and `gear.iris_apex_above_tip` (iris); tan(gear pitch angle) = 96 / 16 within 0.5 percent; drill teeth face down, iris teeth up | fixture | pitch angles swapped; iris bevel drawn teeth down | H1, H2, H3 |
| S6-3 | Torque chain: head, outer barrel, socket bond and dowels, cap, flange (bolts and pilot), drill bevel, drill mesh, drill pinion, stub shaft, coupling, NEMA 23, motor plate, support box, ring lobe, ring, guide bushing housing, guide member, frame, base frame, base plate, receiver, collet, core, head | fixture | guide bushings removed; flange bolts removed (pilot alone carries no torque: declared kind fastened fails) | Design Notes 11; H11 |
| S6-3b | Iris torque chain: inner barrel (declared to other developer), spider (declared), PSRU output, sun shaft, hex socket, rod, cross pin, iris flange, iris bevel, iris mesh, iris pinion, stub, coupling, NEMA 17, motor plate, support box (joins S6-3) | fixture | cross pin removed | H10; R15 |
| S6-4 | Weight chain: drill, cap, flange, drill bevel, drill mesh (pinion below the bevel, sense up), drill pinion, stub shaft, inner and outer bushings, bushing plates, ring lobe (face z_F -76, sense down), ring, nut housings, nuts, screws, anchors, members, base | fixture | bushing plate drawn 1 clear of the lobe top; drill pinion drawn above the drill bevel | R9 (A); [DN23] |
| S6-5 | Stall-down chain: ring, support box, iris bushings, iris stub, iris pinion (above the iris bevel, sense down), iris mesh, iris bevel, race ball (V flanks and arc, compression), drill flange back, flange underside on the cap aft face, cap, socket, outer barrel, head, core, core seat (or carrier on core seat with the S4 route), collet, receiver, base plate, frame, anchors, screws (tension below the nut), nuts, ring; the drill mesh is not in the chain | fixture | race ball removed (no path from iris bevel to flange); iris pinion drawn below the iris bevel | H12; feasibility 933 N fault; Systems Engineer 1.3 |
| S6-6 | Lateral chain: head, outer barrel, rollers (three, rolling contact C at r 76.2, at least 90 deg apart in every pair of adjacent rollers), stabilizer ring, six struts (axial members, both clevis pins C), top nodes, ring lobes, ring, guide bushings, guide members, frame | fixture | one roller removed (two rollers 120 deg apart leave one direction free); one strut drawn 1 short of its bottom pin | feasibility R12 |
| S6-7 | Senses (K8 signed): drill pinions below the drill bevel; iris pinions above the iris bevel; race between the bevels; NEMA 23 below NEMA 17 on each motor plate; stabilizer ring below the cap and above the head; hanger nodes top on the ring underside, bottom on the stabilizer top | fixture | NEMA 17 and NEMA 23 swapped on one plate | handoff H3, H4 |

Reported, not gated: stiffness and deflection (RPT section 9). The Systems Engineer's S6-6 stall-up (top stop) and S6-8 nut-float gate are compatible with this set; the orchestrator merges at STOP S6-A.

## 8. Operator-task rows re-derived

Values DERIVED from the stack (tip at load 959.84 z_A, ring underside load / start / capture_end 1800.34 / 1675.34 / 1025.34 z_A; z_S = z_A + 60).

| Task | Pose | Sketch | Reach height and stance | Sightline | Hazard | Check or rubric |
|---|---|---|---|---|---|---|
| Lift a 0.75 m core (15.6 kg) into the collet under the parked ring | load | S1, S2, S6 | as before: core bottom over the collar top 219.84 z_S, core top at entry 969.84 z_S, 50.00 below the tip 1019.84; stance in the theta 90 +- 45 sector, torso at r >= 304, hands 0.5 to 1.0 m | down the holder bore from the sector, under the stabilizer ring (1098.34 to 1118.34 z_S, r 100 to 140) | stabilizer ring 98 above the hand band; hanger struts from the theta 90 node inside the sector from 1.23 to 1.86 m z_S at r 128 to 235 (face height when leaning in); ring underside 1860.34 z_S, NEMA 23 at theta 90 over the stance at 1887.7 to 1944.9 z_S (r to 333.83): head strike for operators taller than about 1.85 m; highest point 2041.25 z_S (iris pinion tip at theta 90); outer barrel r 76.2 from 1019.84 to 1819.84 z_S idle at load; W about 50 to 70 kg overhead on the self-locking lead | S1-3, S2-5, S2-5b, V10 |
| Change a collet (wing nut, 230 span) beneath the ring | load | S1, S2 | wing nut 157 to 213 z_S, sweep r 115; kneel in the sector | wing nut from the sector at knee height | lift motors and couplings now at about 951 to 1035 z_S at r 205, theta 30 / 150 (chest height at the sector edges, 23.36 in plan); anchor arms 1035.5 to 1065.5 z_S; drill head overhead at 1019.84 z_S; stabilizer ring above it | S1-5b, S2-5, V10 |
| Stand and watch during a cut | start to capture_end | S1, S2, S6 | r 400, theta 60, eye 1.6 m | the stabilizer ring hides the cutter from any standing eye: axis limit 1.12 m at start, 0.47 m at capture_end; rim 1.37 / 0.72 m (section 6) | drill bevel r 168.58 and six pinions turning (drill 30 rpm, pinions 180 rpm) at 1.09 to 1.27 m z_S at capture_end; NEMA 23 / 17 bodies ride with the ring; barrel and rollers turning at the stabilizer; gear guard and interlock (Step 2) | K7 swept case, V10; T2-a camera |
| Load a core under the parked ring held by the power-off hold | load | S3 | as the load row | hold state not visible | ring assembly W 49.90 kg (67 to 70 kg with the hanger) at 1860.34 z_S and the drill hanging to 1019.84 z_S on the self-locking lead; homing interlock and visible hold state to Step 2 | V10 |
| Change a collet beside the lift motors and couplings | load | S3 | kneel in the sector, hands at r <= 115 | couplings at screws a, b at the sector edges | couplings at 1013.5 to 1033.5 z_S (r 195.5 to 214.5), 0.8 m above the hand zone: knee-height hazard gone; lift motors at chest height when standing | V10 |
| Install or remove the drill | capture_end (ring lowest) | S6, S1 | drill 35.16 kg (26.51 CF-PC) lowered from above through the ring bore Ø260 (cap Ø236, 12 a side) and the stabilizer bore Ø200 (head Ø177.8, 11.1 a side) until the flange seats on the three drill pinions; flange at about 2.0 m z_S at entry | flange to pinions from the sector | overhead lift of 35 kg to 2 m: hoist or two people (Step 2 row); rollers backed off on their eccentrics before entry; flange can meet one pinion first (no lead-in): a pilot cone or three guide pins on the flange OD to Step 2 | V10 |
| Set the stabilizer rollers | park, drill unpowered | S6 | stand in the sector; rollers at 1098 to 1118 z_S, r 92, theta 30 / 150 / 270 | rollers through the hanger struts | eccentric studs set with the tip indicated (12.1b); 30 and 150 reachable from the sector, 270 from the rear; lockout of the NEMA 23 drivers | V10 |

## 9. Reported items for S6

| id | text | source | needs_drawing |
|---|---|---|---|
| s6_ratio | Gear ratio, both sets: 96 / 16 = 6 | `gear.tooth_count`, `pinion.tooth_count` | false |
| s6_drill_torque | Drill torque limit at the core by the NEMA 23 driver cap, 10 N m (H11), against `loads.torque_design` 10 N m; 3.15 N m left for the cutter | H11 | false |
| s6_iris_torque | Spider torque at rated current: hold 57.3, running 20.1, braking 63.7 N m (info); rod 10.62 hold / 7.43 running | feasibility; H10 | false |
| s6_reaction_torque | Reaction torque on the anti-rotation member (guide bushings), per bushing at `guide.radius` | S6-3 chain, drawn radius | true |
| s6_pinion_forces | Vertical, tangential and separating force per drill pinion, static (114.97 N vertical at 35.16 kg, De) and stall-up; per iris pinion in stall-down | drill.mass, H12, drawn pitch radius | true |
| s6_race_fault | Stall-down force on the race and iris mesh: F_stall + ring-side weight, 1077.6 to 1174.1 N at W 49.90 (plus hanger), against Quinn's 997.7 N check (0.581) | S3 load table, W items | false |
| s6_wear_drop | Drill drops 0.139 per 0.1 mm tooth wear (mesh is the axial bearing) | handoff (A) | false |
| s6_hanger_stiffness | Hanger lateral stiffness, struts only and with joints, against 22.5 N/µm; strut mass | section 4; Loftsman | true |
| s6_guide_deflection | Ring deflection under 100 N at the worst cut pose, rods plus frame sway, against 0.79 and the 0.5 nut float | section 5; drawn rod OD and length | true |
| s6_frame_sway | Frame top sway under 100 N, I of the drawn member section stated | section 5 | true |
| s6_coax_a | Coaxiality basis (a) 0.0498 against 0.047 (reported only, R10); closes at roller band roundness plus set residual <= 0.017 | feasibility | false |
| s6_highest | Highest point at load and park: 2041.25 z_S (iris pinion tip), +41.25 over the soft 2000, accepted by Quinn (R9) | drawn extents | true |
| s6_members_stock | Frame member lengths 1923.5 / 1935.5 against the longest on-hand 1540 | `frame_upper.*`, `stock.on_hand` | false |
| s6_W | Moving mass W itemised (49.90 kg without the hanger and stabilizer), lift torque per screw against NEMA 17 holding | Loftsman W table; section 5 | false |
| s6_f6 | F6 eye limits at start and capture_end with the stabilizer ring | section 6 | true |
| s6_clearances | Least clearances: cap to ring bore 12.00, pinion heel to inner bushing plate 10.00, drill pinion toe to cap 19.72, ring rim to member 14.00 | drawn | true |

## 10. Decisions for Sean

1. **S6 view.** Options: section_yz (x = 0, viewer +X, u = +Y), capture_end, three Axes; side_xz. **Recommend section_yz** (section 1).
2. **Drill head against the stabilizer.** Options: (a) `drill.head_length` 106.369 to 70 (ASSUMED), `head_od` 177.8 kept, head band below the stabilizer with 8.5 clear; drawn change in S1 r11, S2 r12 (no plan change), S3 r10, S4 r3; Quinn asked for the iris / cutter envelope in the next batch. (b) Keep the overlay head and ask Quinn to move the stabilizer up (his value). (c) `head_od` to 152.4 (head flush with the barrel). **Recommend (a)** plus the batch question.
3. **Frame member stock.** Options: (a) buy three 30-6060 lengths at 2 m, cut to 1923.5 / 1923.5 / 1935.5; (b) splice 1540 + about 390 offcuts from the 980s with joining plates; the splice falls between the anchor (975.5) and the guide (1875.5) on the screw-carrying column. (c) Decide with G5 (paired columns, six lengths). **Recommend (c), else (a).**
4. **Guide members.** Options G1 to G6 (section 5). **Recommend G6 to Quinn now; draw G1 (Ø30 clamped at r 255) in the batch with frame sway reported; G5 to the Step 2 frame row.**
5. **Hanger.** Options: (a) hexapod, six 42.4 x 4 steel struts, 17.7 kg, 25.4 N/µm struts only; (b) cylindrical steel skirt, about 12 kg, hides the barrel; (c) draw (a) as a stand-in and hold the mass until Quinn answers G6. **Recommend (a) drawn, mass in W, with (c)'s question in the same batch.**
6. **Lift motors under the new W.** Options: (a) keep NEMA 17 0.45 N m and cut the rapid to the speed where pull-out torque covers 0.42 N m per screw (motor curve needed); (b) NEMA 17 at about 0.6 N m holding; (c) NEMA 23 lift motors (anchor block and standoffs grow). **Recommend (b) with (a) checked on the motor curve; the Systems Engineer re-runs the S3 lift table.**
7. **Motor azimuth.** Options: keep 90 / 210 / 330; rotate 30. **Recommend keep** (section 6); T2-a camera on the stabilizer.
8. **Descent-stop pad.** Options: (a) pad to theta 168, r 200 to 215 under the ring base, post on a short arm from member b; (b) delete the pad and stop on the anchor blocks under the nut housings (nut housing to anchor 10.84 at capture_end); (c) leave to Step 2 and draw none (N7). **Recommend (a)** for the batch; Step 2 rules N7.
9. **drill.mass case.** Options: steel PSRU 35.16 kg (worst case for W and lift); CF-PC 26.51 kg (the test build). **Recommend 35.16** in the overlay, CF-PC recorded in `drill.mass_cfpc`.

## Gameplan lines to change

1. Detail 1 common, operator-task table, line 215 (applies the (A) values; S6-A adoption).
Old:
```
| Lift a 0.75 m core (15.6 kg) into the collet under the parked ring | load | S1, S2 | Core bottom passes over the collar top at 219.84. The core top at entry is 969.84, 50.00 below the tip at 1019.84 (tilt costs at most 6.64). Operator stands in the S2-5 sector (theta 90 +- 45, the screw gap with no guide rod), torso outside the frame members (r >= 304 at frame_upper.radius 274), arms reaching about 330 to the axis with the core upright; hands 0.5 to 1.0 m | down into the holder bore from the sector, between the base (213) and the bearing bottom at 1136.84 | 15.6 kg held about 330 mm out, about 50 N m at the shoulder (Step 2 loading aid). Ring assembly at 1136.84 to 1275.84, with the NEMA 23 at theta 90 in the sector at 1185.34 to 1242.34 (r 142 to 218), above the ring rim that overhangs every sector at 1136.84 to 1161.84: head strike when leaning in (Step 2 guard; S2-5b keeps it above the hand band). Ring overhead on the power-off hold (Step 2) | S1-3, S2-5, V10 |
```
New:
```
| Lift a 0.75 m core (15.6 kg) into the collet under the parked ring | load | S1, S2, S6 | as before: core bottom over the collar top 219.84 z_S, core top at entry 969.84 z_S, 50.00 below the tip 1019.84; stance in the theta 90 +- 45 sector, torso at r >= 304, hands 0.5 to 1.0 m | down the holder bore from the sector, under the stabilizer ring (1098.34 to 1118.34 z_S, r 100 to 140) | stabilizer ring 98 above the hand band; hanger struts from the theta 90 node inside the sector from 1.23 to 1.86 m z_S at r 128 to 235 (face height when leaning in); ring underside 1860.34 z_S, NEMA 23 at theta 90 over the stance at 1887.7 to 1944.9 z_S (r to 333.83): head strike for operators taller than about 1.85 m; highest point 2041.25 z_S (iris pinion tip at theta 90); outer barrel r 76.2 from 1019.84 to 1819.84 z_S idle at load; W about 50 to 70 kg overhead on the self-locking lead | S1-3, S2-5, S2-5b, V10 |
```

2. Detail 1 common, operator-task table, line 216 (applies the (A) values; S6-A adoption).
Old:
```
| Change a collet (wing nut, 230 span) beneath the ring, between screws | load | S1, S2 | Wing nut body 157 to 213, sweep radius 115. Kneel or crouch in the sector (theta 90 +- 45), hands at r <= 115, reach about 190 from r 304 | wing nut from the sector at knee height | Either side of the sector: lift motors and couplings at the screw azimuths (252 to 325, r 160), anchor arms (325 to 355, r 181 to 244), descent-stop pad (363 to 375, theta 150, r 200 to 215). Drill head overhead at 1019.84 | S1-5b, S2-5, V10 |
```
New:
```
| Change a collet (wing nut, 230 span) beneath the ring, between screws | load | S1, S2 | wing nut 157 to 213 z_S, sweep r 115; kneel in the sector | wing nut from the sector at knee height | lift motors and couplings now at about 951 to 1035 z_S at r 205, theta 30 / 150 (chest height at the sector edges, 23.36 in plan); anchor arms 1035.5 to 1065.5 z_S; drill head overhead at 1019.84 z_S; stabilizer ring above it | S1-5b, S2-5, V10 |
```

3. Detail 1 common, operator-task table, line 222 (applies the (A) values; S6-A adoption).
Old:
```
| Stand and watch during a cut | start to capture_end | S1, S2 | outside the frame at r 400, theta 60 (operator.watch_*), eye 1.6 m, standing | At start the cutter (894.84 to 1001.21) is in view under the ring. At capture_end the ring rim (r 210, underside 374.84) hides the cutter (244.84 to 351.21) from any eye above about 0.49 m at r 400 (0.58 m for the cutter rim r 88.9; S2 sightline_f6); a standing observer cannot see the end of the cut | The gear (r <= 126.32) and three pinions turn at drill.rpm 60, and the NEMA 23s (r <= 218) ride with them. The gear passes 1150.84 to 467.07 through the open operator sector, so a guard or interlock is needed (Step 2 row) | K7 swept case, V10 |
```
New:
```
| Stand and watch during a cut | start to capture_end | S1, S2, S6 | r 400, theta 60, eye 1.6 m | the stabilizer ring hides the cutter from any standing eye: axis limit 1.12 m at start, 0.47 m at capture_end; rim 1.37 / 0.72 m (section 6) | drill bevel r 168.58 and six pinions turning (drill 30 rpm, pinions 180 rpm) at 1.09 to 1.27 m z_S at capture_end; NEMA 23 / 17 bodies ride with the ring; barrel and rollers turning at the stabilizer; gear guard and interlock (Step 2) | K7 swept case, V10; T2-a camera |
```

4. Detail 1 common, operator-task table, line 223 (applies the (A) values; S6-A adoption).
Old:
```
| Load a core under the parked ring held by the power-off hold | load | S3 | as the S1/S2 load row | ring and housings visible from the sector; the hold state is not visible (self-locking lead) | ring assembly 24.25 kg plus drill overhead at 1136.84 to 1275.84 on the lead alone; homing moves the ring up to the switches while the operator may be under it: interlock and a visible hold state (park pin flag or enable lamp) to Step 2 | V10 |
```
New:
```
| Load a core under the parked ring held by the power-off hold | load | S3 | as the load row | hold state not visible | ring assembly W 49.90 kg (67 to 70 kg with the hanger) at 1860.34 z_S and the drill hanging to 1019.84 z_S on the self-locking lead; homing interlock and visible hold state to Step 2 | V10 |
```

5. Detail 1 common, operator-task table, line 224 (applies the (A) values; S6-A adoption).
Old:
```
| Change a collet beside the lift motors and couplings | load | S3 | kneel in the sector, hands at r <= 115, knee height | couplings at screws a, b in view at the sector edges | couplings (r 150.5 to 169.5, z_S 303 to 323) 35.5 radially from the hand zone, exposed between the 36-long standoffs, with 12 of bare 5 mm motor shaft below each (z_S 291 to 303); the lift is idle at load; coupling guard sleeve to Step 2 | V10 |
```
New:
```
| Change a collet beside the lift motors and couplings | load | S3 | kneel in the sector, hands at r <= 115 | couplings at screws a, b at the sector edges | couplings at 1013.5 to 1033.5 z_S (r 195.5 to 214.5), 0.8 m above the hand zone: knee-height hazard gone; lift motors at chest height when standing | V10 |
```

6. Detail 1 common, operator-task table, after line 224.
Insert after:
```
| Change a collet beside the lift motors and couplings | load | S3 | kneel in the sector, hands at r <= 115, knee height | couplings at screws a, b in view at the sector edges | couplings (r 150.5 to 169.5, z_S 303 to 323) 35.5 radially from the hand zone, exposed between the 36-long standoffs, with 12 of bare 5 mm motor shaft below each (z_S 291 to 303); the lift is idle at load; coupling guard sleeve to Step 2 | V10 |
```
New:
```
| Install or remove the drill | capture_end (ring lowest) | S6, S1 | drill 35.16 kg (26.51 CF-PC) lowered from above through the ring bore Ø260 (cap Ø236, 12 a side) and the stabilizer bore Ø200 (head Ø177.8, 11.1 a side) until the flange seats on the three drill pinions; flange at about 2.0 m z_S at entry | flange to pinions from the sector | overhead lift of 35 kg to 2 m: hoist or two people (Step 2 row); rollers backed off on their eccentrics before entry; flange can meet one pinion first (no lead-in): a pilot cone or three guide pins on the flange OD to Step 2 | V10 |
| Set the stabilizer rollers | park, drill unpowered | S6 | stand in the sector; rollers at 1098 to 1118 z_S, r 92, theta 30 / 150 / 270 | rollers through the hanger struts | eccentric studs set with the tip indicated (12.1b); 30 and 150 reachable from the sector, 270 from the rear; lockout of the NEMA 23 drivers | V10 |
```

7. Detail 1.0, K7 g_min seed list, line 181.
Old:
```
- Any part other than the core, the collet (slice mode) and the gear hub against the drill swept envelope at `icd.keepout_radius` 86.2: G, g_min 0. The keep-out already carries the 10 mm face margin in `drill.r_face`.
```
New:
```
- Any part other than the core, the collet (slice mode), the gear hub (pre-1.5 sketches) and the S6 stabilizer rollers (C on the outer barrel at r 76.2) against the drill swept envelope at `icd.keepout_radius` 86.2: G, g_min 0. The keep-out already carries the 10 mm face margin in `drill.r_face`. From 1.5 the keep-out band ends at the back-cap underside (`drill.length` above the tip); above it the drill's own parts (cap, flange, bevels) are the envelope, and fixed-to-ring parts take G 10 against them (Designer 1.5 (a) section 2.5).
```

8. Detail 1.0, K7 g_min seed list, line 182.
Old:
```
- Moving parts (ring, gear, pinions, NEMA 23 motors, lead-screw nuts) against fixed frame members and lift motors: G, 10 mm.
```
New:
```
- Moving parts (ring, gear, pinions, NEMA 23 motors, lead-screw nuts; from 1.5 also the support boxes, NEMA 17 motors, hanger struts and stabilizer ring) against fixed frame members and lift motors: G, 10 mm.
```
