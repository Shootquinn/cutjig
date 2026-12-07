# Step 12.4 clash report: 3D sketch assembly, Revision R2 (S1 r16, S2 r16, S3 r14, S4 r8, S6 r7, 12.3 and 12.4 layers)

Step 12.4 layer: `research/quinn/sketch3d/proposed_overlay_12.4.yaml` (sha256 `d0fc8e1c9109`, 139 keys changed against params + proposed + 12.3) and `research/quinn/sketch3d/design_12.4.yaml` (sha256 `df50cb855e8d`). R2: rails on the inboard face in two runs per column at R 290, printed CF-PC top and bottom brackets, the 600 drop brackets deleted (superseded, Detail 12.4 R2), the receiver seat deleted (Design Notes 28), base: the R2-7 30-6060 star with printed CF-PC node wedges, printed foot gussets and a bolted stand node pad, standing on the floor under its own weight (Rerun: floor contact, 2026-12-07); no floor anchors.

Step 12.3 layer: `research/quinn/sketch3d/proposed_overlay_12.3.yaml` (sha256 `f8d041106ed8`, 84 keys changed against params + proposed) and `research/quinn/sketch3d/design_12.3.yaml` (sha256 `78ef06753cf9`). Deleted: base_plate, gear_guard_1 to _3 (Design Notes 26), the six hanger struts (superseded, Detail 12.3 R1) and node_block_30 / _150 / _270 (R1 gate item 4). Receiver seat option B: base stack down 12 (tie underside 2035.40 z_S, frame top 2085.40 z_S). Stroke 600: capture_end tip +175.00 against the base stack and +163.00 z_S against run 7 (stack down 12); other poses -12.00 z_S. New: rails cut to 850, two-block stabilizer carriages, stabilizer brackets (plate, top member, post, ear), three M8 link rods, receiver_seat with its two hanger angles as ASSUMED envelopes; descent arms, posts and pads re-tied (Sean-owned).

Build: HEAD `b8fe7258f8be`, FreeCAD 1.1.4, poses load, start, capture_end, park, top_stop. Solids per pose: load 200, start 200, capture_end 200, park 199, top_stop 199. Pairs: 3535 boolean pairs over the five poses (bounding boxes within max(10, g_min) mm), 95567 separated by the prefilter. Findings: 347 pose rows, 70 distinct pair/class/tag rows; 5 pose rows are boolean errors. N table: 484 pose rows. Inputs and their SHA-256 are in `not_modelled.md`.

Rules: class from the spec neighbours over every view at the pose (C if any view says C; M where an N view's source names a mesh; N; G with the largest g_min; else F; undeclared pairs F). Overlap is V > 1 mm3 and t = 2V/A > 0.05 mm (common with fuzzy 0.05). F and G overlap is a finding; G also when distToShape < g_min - 0.05; C when overlapping or open by more than 0.05; M re-runs S2-3 on the 3D pinion back face (pitch radius to gear.pitch_diameter / 2 within 0.05). Top stop (A3-3): neighbour entries flagged stop_overtravel are the only views of nut_housing / stop_sleeve a, b, c there; park entries are not carried to top_stop. Tag (A3-4) build_artefact: the boolean failed; a solid declares a stand-in (rule 2 (d) depth cylinder, rule 4 gear blank, screw cylinder, lift-motor box or revolved pinion, the stabilizer_ring section that omits its roller pockets, rule 5 ASSUMED envelope; a rotated copy takes its c row's); or one solid's box lies inside the other's on xy, xz or yz and the outer solid is a full-fill form (place_round, place_radial, plan_poly, depth). A base_part or section outer is geometry. back_cap / drill_tube (A3-5): C in S2, G 0 in S1, S3 and S6; open by the designed socket clearance (drill.barrel_socket_d - drill.tube_od) / 2 = 0.100, verdict ok, tag view_disagreement. Base parts (B2): Step 7 models translated in z only; receiver and collet (collet_100p0_clamped_Kd1, as the Kd1 holder) on the receiver floor datum (model z 0 = floor, z_S 100), holder and wing nut with model z_min on their S1 r16 row bottoms. Step 12.3 classes: a design neighbour entry (design_12.3.yaml) governs its pair; spec entries naming a deleted id are dropped.

## Finding counts (distinct rows)

| Tag | C | M | N | G | F |
|---|---|---|---|---|---|
| build_artefact | 38 | 0 | 0 | 10 | 10 |
| geometry | 4 | 0 | 0 | 1 | 7 |

## Geometry findings

Volume (mm3), penetration t (mm), dist (mm) and location (x, y, z in z_S) at the pose of largest volume. G numbers are the markers in the isometric PNGs.

| # | Pair | Poses | Class | g_min | Volume | t | dist | Location | Note |
|---|---|---|---|---|---|---|---|---|---|
| G1 | drill_flange / v_insert | all | C |  | 126896.8 | 4.102 | 0.000 | (0, 0, 1965) | S3 drill_flange section is solid where the S6 v_insert sits (no insert pocket drawn in S3). Sketch-source; Sean: S3 section only. Owner: Sean (S3 drill_flange section) |
| G2 | base_member_c / receiver | all | F |  | 60825.0 | 7.832 | 0.000 | (-0, -0, 75) | . Owner: Sean (placeholder finding, 12.4 rulings (a) and (b): the receiver / collet / holder / load-cell placeholders stay where they are; the receiver and collet re-seat on the stand node pad is Sean's redesign) |
| G3 | collar / holder | all | C |  | 51607.8 | 4.558 | 0.000 | (0, 0, 226) | One body twice: the Step 7 holder carries the collar that S4 draws as collar (holder z_max +6.00 below). Model-source; no design action. Owner: Quinn (model source, no design action) |
| G4 | node_bracket_obtuse_b / receiver | all | F |  | 29905.8 | 7.877 | 0.000 | (55, -32, 75) | . Owner: Sean (placeholder finding, 12.4 rulings (a) and (b): the receiver / collet / holder / load-cell placeholders stay where they are; the receiver and collet re-seat on the stand node pad is Sean's redesign) |
| G5 | node_bracket_obtuse_a / receiver | all | F |  | 29905.8 | 7.877 | 0.000 | (-55, -32, 75) | . Owner: Sean (placeholder finding, 12.4 rulings (a) and (b): the receiver / collet / holder / load-cell placeholders stay where they are; the receiver and collet re-seat on the stand node pad is Sean's redesign) |
| G6 | base_member_a / receiver | all | F |  | 27460.7 | 7.888 | 0.000 | (-55, 25, 75) | . Owner: Sean (placeholder finding, 12.4 rulings (a) and (b): the receiver / collet / holder / load-cell placeholders stay where they are; the receiver and collet re-seat on the stand node pad is Sean's redesign) |
| G7 | base_member_b / receiver | all | F |  | 27460.7 | 7.888 | 0.000 | (55, 25, 75) | . Owner: Sean (placeholder finding, 12.4 rulings (a) and (b): the receiver / collet / holder / load-cell placeholders stay where they are; the receiver and collet re-seat on the stand node pad is Sean's redesign) |
| G8 | node_bracket_acute_a / receiver | all | F |  | 2698.4 | 4.318 | 0.000 | (-40, 63, 75) | . Owner: Sean (placeholder finding, 12.4 rulings (a) and (b): the receiver / collet / holder / load-cell placeholders stay where they are; the receiver and collet re-seat on the stand node pad is Sean's redesign) |
| G9 | node_bracket_acute_b / receiver | all | F |  | 2698.4 | 4.318 | 0.000 | (40, 63, 75) | . Owner: Sean (placeholder finding, 12.4 rulings (a) and (b): the receiver / collet / holder / load-cell placeholders stay where they are; the receiver and collet re-seat on the stand node pad is Sean's redesign) |
| G10 | collet / core_seat | all | C |  | 2250.3 | 1.326 | 0.000 | (0, 0, 110) | One body twice: S4 core_seat is the ledge of the Step 7 Kd1 collet. Model-source; no design action. Owner: Quinn (model source, no design action) |
| G11 | washer / wingnut | all | C |  | 6.3 | 0.172 | 0.000 | (16, 0, 215) | S4 washer face 0.172 into the Step 7 wing-nut seat; unchanged after the receiver re-placement. Sean: which stack governs. Owner: Sean (which stack governs) |
| G12 | holder / receiver | all | G | 0.2 | 0.0 | 0.000 | 0.125 | (52, 47, 118) | Step 7 Kd1 holder to Step 7 receiver 0.125 at r 70, z_S 109; S1 declares G 0.2. Sean: confirm g_min or the register fit. Owner: Sean (g_min or register fit) |

The six hanger struts and their node blocks are deleted (Detail 12.3 R1); the S2 back_cap / hanger N entries no longer apply. The stabilizer rides the rails (rail_*, stab_carriage_*, stab_* brackets) and hangs on link_90 / _210 / _330.

## Build-artefact findings

| # | Pair | Poses | Class | g_min | Volume | t | dist | Location | Note |
|---|---|---|---|---|---|---|---|---|---|
| B1 | drill_head / iris_envelope | all | F |  | 329401.0 | 10.521 | 0.000 | (0, 0, 439) | ASSUMED envelope; stand-in iris_envelope: rule 5: iris (other developer): annulus iris.throat_open_radius to drill.inn. Owner: other developer (iris and spider joint), via Quinn; ASSUMED envelope placeholder |
| B2 | receiver / receiver_shoulder | all | F |  | 120637.2 | 6.667 | 0.000 | (0, -0, 85) | receiver nested in receiver_shoulder (place_round: no bore or pocket in the form). Owner: Quinn (3D model stand-in form; no design action) |
| B3 | arc_insert / iris_bevel | all | C |  | 73390.3 | 3.154 | 0.000 | (0, 0, 1352) | stand-in iris_bevel: rule 4: bevel gear as its revolved half-section with the tooth rim (top_end_hal. Owner: Quinn (3D model stand-in form; no design action) |
| B4 | back_cap / ring | all | G | 10.0 | 68763.2 | 4.800 | 0.000 | (0, 0, 1875) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max /depth/ on the drill axis (contain. Owner: Quinn (3D model stand-in form; no design action) |
| B5 | nut_c / nut_housing_c | all | C |  | 41563.3 | 12.353 | 0.000 | (-0, -205, 1250) | nut_c nested in nut_housing_c (place_round: no bore or pocket in the form). Owner: Quinn (3D model stand-in form; no design action) |
| B6 | ring / ring_lobe_a | all | C |  | 29739.5 | 7.852 | 0.000 | (-212, -122, 1875) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max /depth/ on the drill axis (contain. Owner: Quinn (3D model stand-in form; no design action) |
| B7 | ring / ring_lobe_b | all | C |  | 29739.5 | 7.852 | 0.000 | (212, -122, 1875) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max /depth/ on the drill axis (contain. Owner: Quinn (3D model stand-in form; no design action) |
| B8 | ring / ring_lobe_c | all | C |  | 29739.5 | 7.852 | 0.000 | (0, 246, 1875) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max /depth/ on the drill axis (contain. Owner: Quinn (3D model stand-in form; no design action) |
| B9 | nut_housing_c / ring | all | C |  | 23561.9 | 8.108 | 0.000 | (-0, -205, 1250) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max /depth/ on the drill axis (contain. Owner: Quinn (3D model stand-in form; no design action) |
| B10 | drill_bevel / drill_flange | all | C |  | 18246.4 | 2.400 | 0.000 | (0, 0, 1330) | stand-in drill_bevel: rule 4: gear blank at its drawn footprint (tip diameter). Owner: Quinn (3D model stand-in form; no design action) |
| B11 | anchor_b / anchor_bearing_b | all | C |  | 8494.9 | 7.172 | 0.000 | (178, 103, 1139) | anchor_bearing_b nested in anchor_b (place_radial: no bore or pocket in the form). Owner: Quinn (3D model stand-in form; no design action) |
| B12 | anchor_bearing_c / anchor_c | all | C |  | 8494.9 | 7.172 | 0.000 | (-0, -205, 1139) | anchor_bearing_c nested in anchor_c (place_radial: no bore or pocket in the form). Owner: Quinn (3D model stand-in form; no design action) |
| B13 | anchor_a / anchor_bearing_a | all | C |  | 8494.9 | 7.172 | 0.000 | (-178, 102, 1139) | anchor_bearing_a nested in anchor_a (place_radial: no bore or pocket in the form). Owner: Quinn (3D model stand-in form; no design action) |
| B14 | drill_bush_out_c / support_box_c | all | C |  | 5566.0 | 5.622 | 0.000 | (0, 213, 1925) | drill_bush_out_c nested in support_box_c (place_radial: no bore or pocket in the form). Owner: Quinn (3D model stand-in form; no design action) |
| B15 | iris_bush_out_c / support_box_c | all | C |  | 5566.0 | 5.622 | 0.000 | (0, 213, 2017) | iris_bush_out_c nested in support_box_c (place_radial: no bore or pocket in the form). Owner: Quinn (3D model stand-in form; no design action) |
| B16 | drill_bush_in_c / support_box_c | all | C |  | 4840.0 | 5.238 | 0.000 | (0, 184, 1925) | drill_bush_in_c nested in support_box_c (place_radial: no bore or pocket in the form). Owner: Quinn (3D model stand-in form; no design action) |
| B17 | iris_bush_in_c / support_box_c | all | C |  | 4840.0 | 5.238 | 0.000 | (0, 184, 2017) | iris_bush_in_c nested in support_box_c (place_radial: no bore or pocket in the form). Owner: Quinn (3D model stand-in form; no design action) |
| B18 | nut_c / screw_c | all | C |  | 4618.1 | 5.676 | 0.000 | (-0, -205, 1875) | stand-in screw_c: rule 4: screw as a cylinder at its drawn footprint (major diameter). Owner: Quinn (3D model stand-in form; no design action) |
| B19 | guide_b / guide_bearing_b | all | C |  | 4247.4 | 4.952 | 0.000 | (178, 103, 1930) | guide_bearing_b nested in guide_b (place_round: no bore or pocket in the form). Owner: Quinn (3D model stand-in form; no design action) |
| B20 | guide_bearing_c / guide_c | all | C |  | 4247.4 | 4.952 | 0.000 | (-0, -205, 1930) | guide_bearing_c nested in guide_c (place_round: no bore or pocket in the form). Owner: Quinn (3D model stand-in form; no design action) |
| B21 | guide_a / guide_bearing_a | all | C |  | 4247.4 | 4.952 | 0.000 | (-178, 102, 1930) | guide_bearing_a nested in guide_a (place_round: no bore or pocket in the form). Owner: Quinn (3D model stand-in form; no design action) |
| B22 | coupling_sleeve_b / liftmotor_pilot_b | all | F |  | 3528.0 | 1.826 | 0.000 | (178, 103, 1089) | stand-in liftmotor_pilot_b: rule 4: lift motor as the liftmotor.body frame box at plan rot liftmotor. Owner: Quinn (3D model stand-in form; no design action) |
| B23 | coupling_sleeve_a / liftmotor_pilot_a | all | F |  | 3528.0 | 1.826 | 0.000 | (-178, 102, 1089) | stand-in liftmotor_pilot_a: rule 4: lift motor as the liftmotor.body frame box at plan rot liftmotor. Owner: Quinn (3D model stand-in form; no design action) |
| B24 | coupling_sleeve_c / liftmotor_pilot_c | all | F |  | 3528.0 | 1.826 | 0.000 | (-0, -205, 1089) | stand-in liftmotor_pilot_c: rule 4: lift motor as the liftmotor.body frame box at plan rot liftmotor. Owner: Quinn (3D model stand-in form; no design action) |
| B25 | rail_c / ring | load, start, capture_end, park | G | 10.0 | 2700.0 | 4.615 | 0.000 | (-0, -252, 1750) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max /depth/ on the drill axis (contain. Owner: Quinn (3D model stand-in form; no design action) |
| B26 | rail_b / ring | load, start, capture_end, park | G | 10.0 | 2700.0 | 4.615 | 0.000 | (219, 126, 1750) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max /depth/ on the drill axis (contain. Owner: Quinn (3D model stand-in form; no design action) |
| B27 | rail_a / ring | load, start, capture_end, park | G | 10.0 | 2700.0 | 4.615 | 0.000 | (-219, 126, 1750) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max /depth/ on the drill axis (contain. Owner: Quinn (3D model stand-in form; no design action) |
| B28 | anchor_bearing_c / screw_c | all | C |  | 2463.0 | 4.870 | 0.000 | (-0, -205, 1139) | stand-in screw_c: rule 4: screw as a cylinder at its drawn footprint (major diameter). Owner: Quinn (3D model stand-in form; no design action) |
| B29 | anchor_bearing_a / screw_a | all | C |  | 2463.0 | 4.870 | 0.000 | (-178, 102, 1139) | stand-in screw_a: rule 4: screw as a cylinder at its drawn footprint (major diameter). Owner: Quinn (3D model stand-in form; no design action) |
| B30 | anchor_bearing_b / screw_b | all | C |  | 2463.0 | 4.870 | 0.000 | (178, 102, 1139) | stand-in screw_b: rule 4: screw as a cylinder at its drawn footprint (major diameter). Owner: Quinn (3D model stand-in form; no design action) |
| B31 | roller_b / stabilizer_ring | all | G | 3.0 | 2414.4 | 3.828 | 0.000 | (87, 50, 1117) | stand-in stabilizer_ring: revolved section omits the roller pockets r 100 to 112 (cross-review 2: no. Owner: Quinn (3D model stand-in form; no design action) |
| B32 | roller_a / stabilizer_ring | all | G | 3.0 | 2414.4 | 3.828 | 0.000 | (-87, 50, 1117) | stand-in stabilizer_ring: revolved section omits the roller pockets r 100 to 112 (cross-review 2: no. Owner: Quinn (3D model stand-in form; no design action) |
| B33 | roller_c / stabilizer_ring | all | G | 3.0 | 2414.4 | 3.828 | 0.000 | (-0, -104, 992) | stand-in stabilizer_ring: revolved section omits the roller pockets r 100 to 112 (cross-review 2: no. Owner: Quinn (3D model stand-in form; no design action) |
| B34 | drill_bush_in_c / drill_stub_c | all | C |  | 1656.0 | 3.943 | 0.000 | (0, 183, 1925) | drill_stub_c nested in drill_bush_in_c (place_radial: no bore or pocket in the form). Owner: Quinn (3D model stand-in form; no design action) |
| B35 | drill_bush_out_c / drill_stub_c | all | C |  | 1656.0 | 3.943 | 0.000 | (0, 213, 1800) | drill_stub_c nested in drill_bush_out_c (place_radial: no bore or pocket in the form). Owner: Quinn (3D model stand-in form; no design action) |
| B36 | iris_bush_in_c / iris_stub_c | all | C |  | 1656.0 | 3.943 | 0.000 | (0, 183, 2017) | iris_stub_c nested in iris_bush_in_c (place_radial: no bore or pocket in the form). Owner: Quinn (3D model stand-in form; no design action) |
| B37 | iris_bush_out_c / iris_stub_c | all | C |  | 1656.0 | 3.943 | 0.000 | (0, 213, 2017) | iris_stub_c nested in iris_bush_out_c (place_radial: no bore or pocket in the form). Owner: Quinn (3D model stand-in form; no design action) |
| B38 | anchor_a / anchor_locknut_a | all | F |  | 1526.8 | 3.600 | 0.000 | (-178, 102, 1128) | anchor_locknut_a nested in anchor_a (place_radial: no bore or pocket in the form). Owner: Quinn (3D model stand-in form; no design action) |
| B39 | anchor_b / anchor_locknut_b | all | F |  | 1526.8 | 3.600 | 0.000 | (178, 103, 1128) | anchor_locknut_b nested in anchor_b (place_radial: no bore or pocket in the form). Owner: Quinn (3D model stand-in form; no design action) |
| B40 | anchor_c / anchor_locknut_c | all | F |  | 1526.8 | 3.600 | 0.000 | (-0, -205, 1128) | anchor_locknut_c nested in anchor_c (place_radial: no bore or pocket in the form). Owner: Quinn (3D model stand-in form; no design action) |
| B41 | drill_coupling_c / drill_stub_c | all | C |  | 1440.0 | 3.750 | 0.000 | (0, 226, 1925) | drill_stub_c nested in drill_coupling_c (place_radial: no bore or pocket in the form). Owner: Quinn (3D model stand-in form; no design action) |
| B42 | iris_coupling_c / iris_stub_c | all | C |  | 1440.0 | 3.750 | 0.000 | (0, 226, 2017) | iris_stub_c nested in iris_coupling_c (place_radial: no bore or pocket in the form). Owner: Quinn (3D model stand-in form; no design action) |
| B43 | guide_bearing_a / screw_a | all | C |  | 1231.5 | 3.733 | 0.000 | (-178, 102, 1930) | stand-in screw_a: rule 4: screw as a cylinder at its drawn footprint (major diameter). Owner: Quinn (3D model stand-in form; no design action) |
| B44 | guide_bearing_b / screw_b | all | C |  | 1231.5 | 3.733 | 0.000 | (178, 102, 1930) | stand-in screw_b: rule 4: screw as a cylinder at its drawn footprint (major diameter). Owner: Quinn (3D model stand-in form; no design action) |
| B45 | guide_bearing_c / screw_c | all | C |  | 1231.5 | 3.733 | 0.000 | (-0, -205, 1930) | stand-in screw_c: rule 4: screw as a cylinder at its drawn footprint (major diameter). Owner: Quinn (3D model stand-in form; no design action) |
| B46 | drill_stub_c / pinion_c | all | C |  | 1224.1 | 0.708 | 0.000 | (0, 158, 1930) | stand-in pinion_c: rule 4: pinion trapezoid (pinion_c vertices, s6) revolved about the radial axis. Owner: Quinn (3D model stand-in form; no design action) |
| B47 | iris_pinion_c / iris_stub_c | all | C |  | 1224.1 | 0.708 | 0.000 | (0, 158, 1892) | stand-in iris_pinion_c: rule 4: pinion trapezoid (iris_pinion_c vertices, s3) revolved about the rad. Owner: Quinn (3D model stand-in form; no design action) |
| B48 | frame_upper_a / ring | all | G | 10.0 | 1027.0 | 1.268 | 0.000 | (-225, 130, 1875) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max /depth/ on the drill axis (contain. Owner: Quinn (3D model stand-in form; no design action) |
| B49 | frame_upper_b / ring | all | G | 10.0 | 1027.0 | 1.268 | 0.000 | (225, 130, 1875) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max /depth/ on the drill axis (contain. Owner: Quinn (3D model stand-in form; no design action) |
| B50 | frame_upper_c / ring | all | G | 10.0 | 1027.0 | 1.268 | 0.000 | (-0, -261, 1250) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max /depth/ on the drill axis (contain. Owner: Quinn (3D model stand-in form; no design action) |
| B51 | anchor_locknut_b / screw_b | all | C |  | 923.6 | 3.231 | 0.000 | (178, 102, 1128) | stand-in screw_b: rule 4: screw as a cylinder at its drawn footprint (major diameter). Owner: Quinn (3D model stand-in form; no design action) |
| B52 | anchor_locknut_c / screw_c | all | C |  | 923.6 | 3.231 | 0.000 | (-0, -205, 1128) | stand-in screw_c: rule 4: screw as a cylinder at its drawn footprint (major diameter). Owner: Quinn (3D model stand-in form; no design action) |
| B53 | anchor_locknut_a / screw_a | all | C |  | 923.6 | 3.231 | 0.000 | (-178, 102, 1128) | stand-in screw_a: rule 4: screw as a cylinder at its drawn footprint (major diameter). Owner: Quinn (3D model stand-in form; no design action) |
| B54 | drill_coupling_c / motor_shaft_c | all | C |  | 896.0 | 3.111 | 0.000 | (0, 244, 1925) | motor_shaft_c nested in drill_coupling_c (place_radial: no bore or pocket in the form). Owner: Quinn (3D model stand-in form; no design action) |
| B55 | drill_bevel / rod | all | F |  | 527.8 | 2.897 | 0.000 | (0, 0, 1952) | stand-in drill_bevel: rule 4: gear blank at its drawn footprint (tip diameter). Owner: Quinn (3D model stand-in form; no design action) |
| B56 | iris_coupling_c / motor17_shaft_c | all | C |  | 350.0 | 2.121 | 0.000 | (0, 244, 2017) | motor17_shaft_c nested in iris_coupling_c (place_radial: no bore or pocket in the form). Owner: Quinn (3D model stand-in form; no design action) |
| B57 | roller_stud_c / stabilizer_ring | all | F |  | 222.6 | 1.051 | 0.000 | (-0, -101, 1119) | stand-in stabilizer_ring: revolved section omits the roller pockets r 100 to 112 (cross-review 2: no. Owner: Quinn (3D model stand-in form; no design action) |
| B58 | receiver / wingnut | all | C |  | 0.0 | 0.000 | 0.000 | (-73, 3, 167) | common raised: Null shape at every pose; this C pair is unchecked. Owner: Quinn (boolean failed; check by hand) |

## ASSUMED envelopes (rule 5)

Engineer stand-ins with no drawn source. iris_envelope and spider_joint_envelope: other developer; their pairs carry the build_artefact tag. receiver_seat_angle_px / _nx: Quinn (12.3 design, visual gate F3).

| Envelope | Status | Keys | Extent |
|---|---|---|---|
| iris_envelope | ASSUMED | iris.throat_open_radius, drill.inner_barrel_id, drill.head_length (tip, head_top) | rule 5: iris (other developer): annulus iris.throat_open_radius to drill.inner_barrel_id / 2 over the head band tip to head_top |
| spider_joint_envelope | ASSUMED | drill.inner_barrel_id, drill.length (drill_top), drill.barrel_socket_floor_above_tip | rule 5: spider-to-inner-barrel joint (other developer): disc r drill.inner_barrel_id / 2 from drill_top to the barrel socket floor |

## N table (declared non-contact overlaps, for review; not findings)

| Pair | Poses | Volume | t | dist | Location | Views |
|---|---|---|---|---|---|---|
| core_750 / drill_head | capture_end | 549778.7 | 29.167 | 0.000 | (0, 0, 439) | s1:N, s3:N |
| back_cap / drill_bevel | all | 458119.6 | 9.600 | 0.000 | (0, 0, 1952) | s2:N |
| hood_23c / motor23_c | all | 248659.8 | 20.780 | 0.000 | (0, 296, 1925) | s2:N, s6:N |
| receiver_shoulder / stand_node | all | 115200.0 | 7.059 | 0.000 | (0, 0, 85) | s2:N |
| receiver / stand_node | all | 74218.0 | 6.115 | 0.000 | (0, -0, 85) | s2:N |
| coupling_sleeve_b / liftmotor_shaft_b | all | 42336.0 | 11.200 | 0.000 | (178, 103, 1100) | s3:N |
| coupling_sleeve_a / liftmotor_shaft_a | all | 42336.0 | 11.200 | 0.000 | (-178, 102, 1100) | s3:N |
| coupling_sleeve_c / liftmotor_shaft_c | all | 42336.0 | 11.200 | 0.000 | (-0, -205, 1100) | s3:N |
| nut_a / nut_housing_a | all | 41563.3 | 12.353 | 0.000 | (-178, 102, 1250) | s1:N, s2:N |
| nut_b / nut_housing_b | all | 41563.3 | 12.353 | 0.000 | (178, 102, 1250) | s1:N, s2:N |
| nut_housing_a / ring | all | 23561.9 | 8.108 | 0.000 | (-178, 102, 1250) | s1:N, s2:N, s6:N |
| nut_housing_b / ring | all | 23561.9 | 8.108 | 0.000 | (178, 102, 1250) | s1:N, s2:N, s6:N |
| rail_low_c / stab_carriage_c | all | 19709.4 | 5.943 | 0.000 | (-0, -250, 257) | s6:N |
| rail_low_a / stab_carriage_a | all | 19709.4 | 5.943 | 0.000 | (-217, 125, 257) | s6:N |
| rail_low_b / stab_carriage_b | all | 19709.4 | 5.943 | 0.000 | (217, 125, 257) | s6:N |
| drill_coupling_c / support_box_c | all | 18750.0 | 8.824 | 0.000 | (0, 236, 1925) | s6:N |
| iris_coupling_c / support_box_c | all | 18750.0 | 8.824 | 0.000 | (0, 236, 2017) | s6:N |
| nut_c / ring | all | 16625.3 | 7.636 | 0.000 | (-0, -205, 1875) | s2:N, s3:F |
| nut_a / ring | all | 16625.3 | 7.636 | 0.000 | (-178, 102, 1875) | s1:N, s2:N |
| nut_b / ring | all | 16625.3 | 7.636 | 0.000 | (178, 102, 1875) | s1:N, s2:N |
| frame_upper_c / loadcell_clamp_c | all | 13056.0 | 6.528 | 0.000 | (-0, -278, 1045) | s2:N |
| frame_upper_c / loadcell_clamp_low_c | all | 13056.0 | 6.528 | 0.000 | (-0, -278, 985) | s2:N |
| frame_upper_b / loadcell_clamp_b | all | 13056.0 | 6.528 | 0.000 | (242, 138, 1045) | s1:N, s2:N |
| frame_upper_b / loadcell_clamp_low_b | all | 13056.0 | 6.528 | 0.000 | (242, 138, 985) | s1:N, s2:N |
| frame_upper_a / loadcell_clamp_a | all | 13056.0 | 6.528 | 0.000 | (-242, 138, 1045) | s1:N, s2:N |
| frame_upper_a / loadcell_clamp_low_a | all | 13056.0 | 6.528 | 0.000 | (-242, 138, 985) | s1:N, s2:N |
| carriage_c / rail_c | all | 9854.7 | 5.669 | 0.000 | (-0, -250, 1820) | s6:N |
| carriage_a / rail_a | all | 9854.7 | 5.669 | 0.000 | (-217, 125, 1820) | s6:N |
| carriage_b / rail_b | all | 9854.7 | 5.669 | 0.000 | (217, 125, 1820) | s6:N |
| drill_stub_c / support_box_c | all | 7488.0 | 5.379 | 0.000 | (0, 205, 1925) | s6:N |
| iris_stub_c / support_box_c | all | 7488.0 | 5.379 | 0.000 | (0, 205, 2017) | s6:N |
| coupling_b / coupling_sleeve_b | all | 5670.6 | 6.441 | 0.000 | (178, 103, 1112) | s3:N |
| coupling_c / coupling_sleeve_c | all | 5670.6 | 6.441 | 0.000 | (-0, -205, 1112) | s3:N |
| coupling_a / coupling_sleeve_a | all | 5670.6 | 6.441 | 0.000 | (-178, 102, 1112) | s3:N |
| park_pin / park_pin_block | all | 5120.0 | 5.714 | 0.000 | (-230, 190, 1849) | s1:N, s2:N, s6:N |
| park_pin / park_pin_lug | load, park, top_stop | 5120.0 | 5.714 | 0.000 | (-204, 175, 1849) | s6:N |
| anchor_a / screw_a | all | 4618.1 | 5.676 | 0.000 | (-178, 102, 1139) | s1:N, s2:N, s3:N, s6:N |
| anchor_c / screw_c | all | 4618.1 | 5.676 | 0.000 | (-0, -205, 1139) | s2:N, s3:F, s3:inset_plan:N, s6:N |
| anchor_b / screw_b | all | 4618.1 | 5.676 | 0.000 | (178, 102, 1139) | s1:N, s2:N, s3:N, s6:N |
| guide_a / screw_a | all | 4618.1 | 5.676 | 0.000 | (-178, 102, 1930) | s1:N, s2:N |
| guide_b / screw_b | all | 4618.1 | 5.676 | 0.000 | (178, 102, 1930) | s1:N, s2:N |
| nut_a / screw_a | all | 4618.1 | 5.676 | 0.000 | (-178, 102, 1875) | s1:N, s2:N |
| nut_b / screw_b | all | 4618.1 | 5.676 | 0.000 | (178, 102, 1875) | s1:N, s2:N |
| nut_housing_a / screw_a | all | 4618.1 | 5.676 | 0.000 | (-178, 102, 1875) | s1:N, s2:N, s3:N, s6:N |
| nut_housing_b / screw_b | all | 4618.1 | 5.676 | 0.000 | (178, 102, 1875) | s1:N, s2:N, s3:N, s6:N |
| guide_c / screw_c | all | 4618.1 | 5.676 | 0.000 | (-0, -205, 1930) | s2:N, s3:F, s6:F |
| nut_housing_c / screw_c | all | 4618.1 | 5.676 | 0.000 | (-0, -205, 1875) | s2:N, s3:F, s3:inset_plan:N, s6:N |
| roller_c / roller_stud_c | all | 3969.4 | 5.660 | 0.000 | (-0, -92, 492) | s6:N |
| liftmotor_pilot_b / liftmotor_shaft_b | all | 3528.0 | 1.826 | 0.000 | (178, 103, 1089) | s3:N |
| liftmotor_pilot_c / liftmotor_shaft_c | all | 3528.0 | 1.826 | 0.000 | (-0, -205, 1089) | s3:N |
| liftmotor_pilot_a / liftmotor_shaft_a | all | 3528.0 | 1.826 | 0.000 | (-178, 102, 1089) | s3:N |
| screw_a / stop_sleeve_a | all | 2949.5 | 5.127 | 0.000 | (-178, 102, 1905) | s1:N, s2:N |
| screw_b / stop_sleeve_b | all | 2949.5 | 5.127 | 0.000 | (178, 102, 1905) | s1:N, s2:N |
| screw_c / stop_sleeve_c | all | 2949.5 | 5.127 | 0.000 | (-0, -205, 1905) | s2:N, s3:F, s6:F |
| coupling_b / liftmotor_shaft_b | all | 2835.3 | 4.872 | 0.000 | (178, 103, 1107) | s3:N |
| coupling_c / liftmotor_shaft_c | all | 2835.3 | 4.872 | 0.000 | (-0, -205, 1107) | s3:N |
| coupling_a / liftmotor_shaft_a | all | 2835.3 | 4.872 | 0.000 | (-178, 102, 1107) | s3:N |
| roller_carrier_c / roller_stud_c | all | 2835.3 | 4.872 | 0.000 | (-0, -92, 1132) | s6:N |
| loadcell_clamp_low_c / loadcell_seat_leg_c | all | 2355.2 | 4.135 | 0.000 | (-39, -278, 985) | s2:N |
| loadcell_clamp_low_b / loadcell_seat_leg_b | all | 2355.2 | 4.135 | 0.000 | (260, 105, 985) | s1:N, s2:N |
| loadcell_clamp_low_a / loadcell_seat_leg_a | all | 2355.2 | 4.135 | 0.000 | (-260, 105, 985) | s1:N, s2:N |
| loadcell_clamp_c / loadcell_seat_c | all | 1913.6 | 3.902 | 0.000 | (-39, -278, 1046) | s2:N |
| loadcell_clamp_b / loadcell_seat_b | all | 1913.6 | 3.902 | 0.000 | (260, 105, 1046) | s1:N, s2:N |
| loadcell_clamp_a / loadcell_seat_a | all | 1913.6 | 3.902 | 0.000 | (-260, 105, 1046) | s1:N, s2:N |
| ring / screw_a | all | 1847.3 | 4.421 | 0.000 | (-178, 102, 1875) | s1:N, s2:N, s6:N |
| ring / screw_b | all | 1847.3 | 4.421 | 0.000 | (178, 102, 1875) | s1:N, s2:N, s6:N |
| ring / screw_c | all | 1847.3 | 4.421 | 0.000 | (-0, -205, 1875) | s2:N, s3:F, s6:N |
| motor_shaft_b / support_box_b | all | 1344.0 | 3.360 | 0.000 | (214, -124, 1925) | s1:N, s2:N |
| motor_shaft_a / support_box_a | all | 1344.0 | 3.360 | 0.000 | (-214, -124, 1925) | s1:N, s2:N |
| motor_shaft_c / support_box_c | all | 1344.0 | 3.360 | 0.000 | (0, 247, 1925) | s2:N, s3:N, s6:N |
| coupling_sleeve_c / screw_end_c | all | 552.9 | 2.933 | 0.000 | (-0, -205, 1118) | s3:N |
| coupling_sleeve_b / screw_end_b | all | 552.9 | 2.933 | 0.000 | (178, 103, 1118) | s3:N |
| coupling_sleeve_a / screw_end_a | all | 552.9 | 2.933 | 0.000 | (-178, 102, 1118) | s3:N |
| motor17_shaft_c / support_box_c | all | 525.0 | 2.234 | 0.000 | (0, 247, 2017) | s6:N |
| coupling_c / screw_end_c | all | 452.4 | 2.769 | 0.000 | (-0, -205, 1117) | s3:N |
| coupling_b / screw_end_b | all | 452.4 | 2.769 | 0.000 | (178, 103, 1117) | s3:N |
| coupling_a / screw_end_a | all | 452.4 | 2.769 | 0.000 | (-178, 102, 1117) | s3:N |
| loadcell_clamp_c / loadcell_seat_leg_c | all | 441.6 | 1.951 | 0.000 | (-39, -278, 1038) | s2:N |
| loadcell_clamp_b / loadcell_seat_leg_b | all | 441.6 | 1.951 | 0.000 | (260, 105, 1038) | s1:N, s2:N |
| loadcell_clamp_a / loadcell_seat_leg_a | all | 441.6 | 1.951 | 0.000 | (-260, 105, 1038) | s1:N, s2:N |
| anchor_locknut_c / coupling_sleeve_c | all | 0.0 | 0.000 | 1.000 | (9, -205, 1124) | s3:N |
| anchor_locknut_a / coupling_sleeve_a | all | 0.0 | 0.000 | 1.000 | (-182, 95, 1124) | s3:N |
| anchor_locknut_b / coupling_sleeve_b | all | 0.0 | 0.000 | 1.000 | (173, 110, 1124) | s3:N |
| back_cap / rod | all | 0.0 | 0.000 | 2.000 | (5, -0, 1957) | s6:N |
| collar / core_750 | load, start, capture_end | 0.0 | 0.000 | 5.000 | (52, -0, 223) | s1:N |
| core_750 / holder | load, start, capture_end | 0.0 | 0.000 | 5.000 | (52, -0, 223) | s1:N |
| core_750 / receiver | load, start, capture_end | 0.0 | 0.000 | 17.290 | (59, 0, 197) | s1:N |
| core_750 / wingnut | load, start, capture_end | 0.0 | 0.000 | 18.040 | (59, -0, 222) | s1:N |
| drill_flange / rod | all | 0.0 | 0.000 | 2.000 | (5, -0, 1969) | s6:N |
| drill_tube / stabilizer_ring | all | 0.0 | 0.000 | 23.800 | (88, 0, 1107) | s1:N, s2:N, s3:F, s6:G |
| iris_pinion_a / support_box_a | all | 0.0 | 0.000 | 1.500 | (-154, -89, 2032) | s1:N, s2:N, s6:N |
| iris_pinion_b / support_box_b | all | 0.0 | 0.000 | 1.500 | (154, -89, 2032) | s1:N, s2:N, s6:N |
| iris_pinion_c / support_box_c | all | 0.0 | 0.000 | 1.500 | (0, 178, 2023) | s2:N, s3:N, s6:N |
| pinion_a / support_box_a | all | 0.0 | 0.000 | 1.500 | (-154, -89, 1940) | s1:N, s2:N, s6:N |
| pinion_b / support_box_b | all | 0.0 | 0.000 | 1.500 | (154, -89, 1940) | s1:N, s2:N, s6:N |
| pinion_c / support_box_c | all | 0.0 | 0.000 | 1.500 | (0, 178, 1931) | s2:N, s3:N, s6:N |
| roller_a / roller_carrier_a | all | 0.0 | 0.000 | 3.000 | (-65, 52, 1126) | s6:N |
| roller_b / roller_carrier_b | all | 0.0 | 0.000 | 3.000 | (96, 46, 1126) | s6:N |
| roller_c / roller_carrier_c | all | 0.0 | 0.000 | 3.000 | (16, -92, 1126) | s6:N |
| collet / core_750 | start, capture_end | 0.0 | 0.000 | 0.000 | (-44, -17, 112) | s1:N |
| core_750 / drill_tube | capture_end | 0.0 | 0.000 | 23.025 | (62, -0, 862) | s1:N, s3:N |

## Changes from R1

Pairs against `out_r1/` (R1 build, 08a1b2c), per pose, collapsed over poses: 115 removed, 0 changed in class, verdict or tag, 220 added. R1 and Rebuild give class, verdict, tag and distance at the first listed pose.

| Poses | Pair | Change | R1 | Rebuild | Note |
|---|---|---|---|---|---|
| all | anchor_bearing_a / frame_upper_a | removed | F ok, d 26.00 |  | R2 geometry (R 290, travel 625, stack +79.44): the pair moved outside the 10 mm prefilter (R1 ok). Owner: Quinn (12.4 rebuild; no action) |
| all | anchor_bearing_b / frame_upper_b | removed | F ok, d 26.00 |  | R2 geometry (R 290, travel 625, stack +79.44): the pair moved outside the 10 mm prefilter (R1 ok). Owner: Quinn (12.4 rebuild; no action) |
| all | anchor_locknut_a / frame_upper_a | removed | F ok, d 30.00 |  | R2 geometry (R 290, travel 625, stack +79.44): the pair moved outside the 10 mm prefilter (R1 ok). Owner: Quinn (12.4 rebuild; no action) |
| all | anchor_locknut_b / frame_upper_b | removed | F ok, d 30.00 |  | R2 geometry (R 290, travel 625, stack +79.44): the pair moved outside the 10 mm prefilter (R1 ok). Owner: Quinn (12.4 rebuild; no action) |
| all | base_frame / foot_plate_a | removed | F ok, d 0.00 |  | base_frame superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | base_frame / foot_plate_b | removed | F ok, d 0.00 |  | base_frame superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | base_frame / foot_plate_c | removed | F ok, d 0.00 |  | base_frame superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | base_frame / frame_upper_a | removed | F ok, d 10.00 |  | base_frame superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | base_frame / frame_upper_b | removed | F ok, d 10.00 |  | base_frame superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | base_frame / frame_upper_c | removed | F ok, d 10.00 |  | base_frame superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | base_frame / loadcell_box | removed | F ok, d 0.00 |  | base_frame superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | base_frame / receiver | removed | F ok, d 2.00 |  | base_frame superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | base_frame / receiver_seat | removed | C ok, d 0.00 |  | base_frame superseded, Detail 12.4 R2; receiver_seat deleted, Design Notes 28: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | base_frame / receiver_seat_angle_nx | removed | F ok, d 0.00 |  | base_frame superseded, Detail 12.4 R2; receiver_seat_angle_nx deleted, Design Notes 28: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | base_frame / receiver_seat_angle_px | removed | F ok, d 0.00 |  | base_frame superseded, Detail 12.4 R2; receiver_seat_angle_px deleted, Design Notes 28: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | base_frame / receiver_shoulder | removed | F ok, d 0.00 |  | base_frame superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | base_frame / receiver_spigot | removed | F ok, d 2.00 |  | base_frame superseded, Detail 12.4 R2; receiver_spigot deleted, Design Notes 28: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | carriage_a / ring | removed | F finding build_artefact, d 0.00 |  | new or re-laid 12.4 part carriage_a (R1 finding). Owner: Quinn (12.4 design) |
| all | carriage_a / ring_ear_a | removed | C ok, d 0.00 |  | ring_ear_a superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | carriage_b / ring | removed | F finding build_artefact, d 0.00 |  | new or re-laid 12.4 part carriage_b (R1 finding). Owner: Quinn (12.4 design) |
| all | carriage_b / ring_ear_b | removed | C ok, d 0.00 |  | ring_ear_b superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | carriage_c / ring | removed | F finding build_artefact, d 0.00 |  | new or re-laid 12.4 part carriage_c (R1 finding). Owner: Quinn (12.4 design) |
| all | carriage_c / ring_ear_c | removed | C ok, d 0.00 |  | ring_ear_c superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | coupling_a / frame_upper_a | removed | F ok, d 29.50 |  | R2 geometry (R 290, travel 625, stack +79.44): the pair moved outside the 10 mm prefilter (R1 ok). Owner: Quinn (12.4 rebuild; no action) |
| all | coupling_b / frame_upper_b | removed | F ok, d 29.50 |  | R2 geometry (R 290, travel 625, stack +79.44): the pair moved outside the 10 mm prefilter (R1 ok). Owner: Quinn (12.4 rebuild; no action) |
| start | coupling_sleeve_a / stabilizer_ring | removed | F ok, d 19.97 |  | R2 geometry (R 290, travel 625, stack +79.44): the pair moved outside the 10 mm prefilter (R1 ok). Owner: Quinn (12.4 rebuild; no action) |
| start | coupling_sleeve_b / stabilizer_ring | removed | F ok, d 19.97 |  | R2 geometry (R 290, travel 625, stack +79.44): the pair moved outside the 10 mm prefilter (R1 ok). Owner: Quinn (12.4 rebuild; no action) |
| all | descent_arm / rail_a | removed | F ok, d 10.00 |  | new or re-laid 12.4 part descent_arm, rail_a (R1 ok). Owner: Quinn (12.4 design) |
| start, capture_end | descent_arm / stab_post_a | removed | G ok, d 14.04 |  | stab_post_a superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | descent_arm_b / rail_b | removed | F ok, d 10.00 |  | new or re-laid 12.4 part descent_arm_b, rail_b (R1 ok). Owner: Quinn (12.4 design) |
| start, capture_end | descent_arm_b / stab_post_b | removed | G ok, d 14.04 |  | stab_post_b superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | descent_arm_c / rail_c | removed | F ok, d 10.00 |  | new or re-laid 12.4 part descent_arm_c, rail_c (R1 ok). Owner: Quinn (12.4 design) |
| load, park, top_stop | descent_stop_post / stab_ear_a | removed | F ok, d 12.77 |  | stab_ear_a superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| load, park, top_stop | descent_stop_post_b / stab_ear_b | removed | F ok, d 12.77 |  | stab_ear_b superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| load, park, top_stop | descent_stop_post_c / stab_ear_c | removed | F ok, d 12.77 |  | stab_ear_c superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | frame_upper_a / guide_a | removed | F ok, d 18.00 |  | R2 geometry (R 290, travel 625, stack +79.44): the pair moved outside the 10 mm prefilter (R1 ok). Owner: Quinn (12.4 rebuild; no action) |
| all | frame_upper_a / guide_bearing_a | removed | F ok, d 26.00 |  | R2 geometry (R 290, travel 625, stack +79.44): the pair moved outside the 10 mm prefilter (R1 ok). Owner: Quinn (12.4 rebuild; no action) |
| all | frame_upper_a / nut_a | removed | F ok, d 18.00 |  | R2 geometry (R 290, travel 625, stack +79.44): the pair moved outside the 10 mm prefilter (R1 ok). Owner: Quinn (12.4 rebuild; no action) |
| all | frame_upper_a / ring_ear_a | removed | G ok, d 28.00 |  | ring_ear_a superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | frame_upper_a / stab_plate_a | removed | G ok, d 28.00 |  | stab_plate_a superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | frame_upper_a / stab_top_a | removed | F ok, d 38.00 |  | stab_top_a superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | frame_upper_b / guide_b | removed | F ok, d 18.00 |  | R2 geometry (R 290, travel 625, stack +79.44): the pair moved outside the 10 mm prefilter (R1 ok). Owner: Quinn (12.4 rebuild; no action) |
| all | frame_upper_b / guide_bearing_b | removed | F ok, d 26.00 |  | R2 geometry (R 290, travel 625, stack +79.44): the pair moved outside the 10 mm prefilter (R1 ok). Owner: Quinn (12.4 rebuild; no action) |
| all | frame_upper_b / nut_b | removed | F ok, d 18.00 |  | R2 geometry (R 290, travel 625, stack +79.44): the pair moved outside the 10 mm prefilter (R1 ok). Owner: Quinn (12.4 rebuild; no action) |
| all | frame_upper_b / ring_ear_b | removed | G ok, d 28.00 |  | ring_ear_b superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | frame_upper_b / stab_plate_b | removed | G ok, d 28.00 |  | stab_plate_b superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | frame_upper_b / stab_top_b | removed | F ok, d 38.00 |  | stab_top_b superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| start | liftmotor_a / stabilizer_ring | removed | F ok, d 19.00 |  | R2 geometry (R 290, travel 625, stack +79.44): the pair moved outside the 10 mm prefilter (R1 ok). Owner: Quinn (12.4 rebuild; no action) |
| start | liftmotor_b / stabilizer_ring | removed | F ok, d 19.00 |  | R2 geometry (R 290, travel 625, stack +79.44): the pair moved outside the 10 mm prefilter (R1 ok). Owner: Quinn (12.4 rebuild; no action) |
| start | liftmotor_pilot_a / stabilizer_ring | removed | F ok, d 19.97 |  | R2 geometry (R 290, travel 625, stack +79.44): the pair moved outside the 10 mm prefilter (R1 ok). Owner: Quinn (12.4 rebuild; no action) |
| start | liftmotor_pilot_b / stabilizer_ring | removed | F ok, d 19.97 |  | R2 geometry (R 290, travel 625, stack +79.44): the pair moved outside the 10 mm prefilter (R1 ok). Owner: Quinn (12.4 rebuild; no action) |
| start | liftmotor_shaft_a / stabilizer_ring | removed | F ok, d 19.97 |  | R2 geometry (R 290, travel 625, stack +79.44): the pair moved outside the 10 mm prefilter (R1 ok). Owner: Quinn (12.4 rebuild; no action) |
| start | liftmotor_shaft_b / stabilizer_ring | removed | F ok, d 19.97 |  | R2 geometry (R 290, travel 625, stack +79.44): the pair moved outside the 10 mm prefilter (R1 ok). Owner: Quinn (12.4 rebuild; no action) |
| all | link_210 / stab_ear_a | removed | G ok, d 11.00 |  | stab_ear_a superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | link_330 / stab_ear_b | removed | G ok, d 11.00 |  | stab_ear_b superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| start | loadcell_a / stab_ear_a | removed | F ok, d 44.00 |  | stab_ear_a superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| start, capture_end | loadcell_a / stab_post_a | removed | F ok, d 63.06 |  | stab_post_a superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| start | loadcell_a / stabilizer_ring | removed | F ok, d 11.92 |  | R2 geometry (R 290, travel 625, stack +79.44): the pair moved outside the 10 mm prefilter (R1 ok). Owner: Quinn (12.4 rebuild; no action) |
| start | loadcell_b / stab_ear_b | removed | F ok, d 44.00 |  | stab_ear_b superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| start, capture_end | loadcell_b / stab_post_b | removed | F ok, d 63.06 |  | stab_post_b superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| start | loadcell_b / stabilizer_ring | removed | F ok, d 11.92 |  | R2 geometry (R 290, travel 625, stack +79.44): the pair moved outside the 10 mm prefilter (R1 ok). Owner: Quinn (12.4 rebuild; no action) |
| start | loadcell_c / stabilizer_ring | removed | F ok, d 11.92 |  | R2 geometry (R 290, travel 625, stack +79.44): the pair moved outside the 10 mm prefilter (R1 ok). Owner: Quinn (12.4 rebuild; no action) |
| start | loadcell_foot_a / stab_ear_a | removed | F ok, d 44.00 |  | stab_ear_a superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| start | loadcell_foot_b / stab_ear_b | removed | F ok, d 44.00 |  | stab_ear_b superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | nut_a / park_pin_lug | removed | F ok, d 19.00 |  | new or re-laid 12.4 part park_pin_lug (R1 ok). Owner: Quinn (12.4 design) |
| all | nut_housing_a / park_pin_lug | removed | F ok, d 15.00 |  | new or re-laid 12.4 part park_pin_lug (R1 ok). Owner: Quinn (12.4 design) |
| top_stop | rail_a / ring | removed | G finding build_artefact, d 6.18 |  | new or re-laid 12.4 part rail_a (R1 finding). Owner: Quinn (12.4 design) |
| all | rail_a / ring_ear_a | removed | G ok, d 13.00 |  | ring_ear_a superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | rail_a / stab_carriage_a | removed | N n_table, d 0.00 |  | new or re-laid 12.4 part rail_a, stab_carriage_a (R1 n_table). Owner: Quinn (12.4 design) |
| all | rail_a / stab_plate_a | removed | G ok, d 13.00 |  | stab_plate_a superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | rail_a / stab_top_a | removed | F ok, d 23.00 |  | stab_top_a superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| top_stop | rail_b / ring | removed | G finding build_artefact, d 6.18 |  | new or re-laid 12.4 part rail_b (R1 finding). Owner: Quinn (12.4 design) |
| all | rail_b / ring_ear_b | removed | G ok, d 13.00 |  | ring_ear_b superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | rail_b / stab_carriage_b | removed | N n_table, d 0.00 |  | new or re-laid 12.4 part rail_b, stab_carriage_b (R1 n_table). Owner: Quinn (12.4 design) |
| all | rail_b / stab_plate_b | removed | G ok, d 13.00 |  | stab_plate_b superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | rail_b / stab_top_b | removed | F ok, d 23.00 |  | stab_top_b superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| top_stop | rail_c / ring | removed | G finding build_artefact, d 6.18 |  | new or re-laid 12.4 part rail_c (R1 finding). Owner: Quinn (12.4 design) |
| all | rail_c / stab_carriage_c | removed | N n_table, d 0.00 |  | new or re-laid 12.4 part rail_c, stab_carriage_c (R1 n_table). Owner: Quinn (12.4 design) |
| load, park, top_stop | rail_c / stab_ear_c | removed | F ok, d 80.00 |  | stab_ear_c superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | receiver / receiver_seat | removed | G ok, d 0.20 |  | receiver_seat deleted, Design Notes 28: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | receiver / receiver_seat_angle_nx | removed | F ok, d 0.00 |  | receiver_seat_angle_nx deleted, Design Notes 28: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | receiver / receiver_seat_angle_px | removed | F ok, d 0.00 |  | receiver_seat_angle_px deleted, Design Notes 28: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | receiver / receiver_spigot | removed | C finding geometry, d 0.00 |  | receiver_spigot deleted, Design Notes 28: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | receiver_seat / receiver_seat_angle_nx | removed | F ok, d 0.00 |  | receiver_seat deleted, Design Notes 28; receiver_seat_angle_nx deleted, Design Notes 28: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | receiver_seat / receiver_seat_angle_px | removed | F ok, d 0.00 |  | receiver_seat deleted, Design Notes 28; receiver_seat_angle_px deleted, Design Notes 28: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | receiver_seat / receiver_shoulder | removed | C ok, d 0.00 |  | receiver_seat deleted, Design Notes 28: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | receiver_seat / receiver_spigot | removed | G ok, d 0.20 |  | receiver_seat deleted, Design Notes 28; receiver_spigot deleted, Design Notes 28: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | receiver_seat_angle_nx / receiver_spigot | removed | F ok, d 0.00 |  | receiver_seat_angle_nx deleted, Design Notes 28; receiver_spigot deleted, Design Notes 28: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | receiver_seat_angle_px / receiver_spigot | removed | F ok, d 0.00 |  | receiver_seat_angle_px deleted, Design Notes 28; receiver_spigot deleted, Design Notes 28: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | receiver_shoulder / receiver_spigot | removed | F ok, d 0.00 |  | receiver_spigot deleted, Design Notes 28: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | ring / ring_ear_a | removed | N n_table, d 0.00 |  | ring_ear_a superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | ring / ring_ear_b | removed | N n_table, d 0.00 |  | ring_ear_b superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | ring / ring_ear_c | removed | N n_table, d 0.00 |  | ring_ear_c superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | roller_a / stab_ear_a | removed | F ok, d 24.19 |  | stab_ear_a superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | roller_b / stab_ear_b | removed | F ok, d 24.19 |  | stab_ear_b superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | roller_carrier_a / stab_ear_a | removed | G ok, d 12.00 |  | stab_ear_a superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | roller_carrier_b / stab_ear_b | removed | G ok, d 12.00 |  | stab_ear_b superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | stab_carriage_a / stab_plate_a | removed | C ok, d 0.00 |  | stab_plate_a superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | stab_carriage_a / stab_top_a | removed | F ok, d 10.00 |  | stab_top_a superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | stab_carriage_b / stab_plate_b | removed | C ok, d 0.00 |  | stab_plate_b superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | stab_carriage_b / stab_top_b | removed | F ok, d 10.00 |  | stab_top_b superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | stab_carriage_c / stab_plate_c | removed | C ok, d 0.00 |  | stab_plate_c superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | stab_ear_a / stab_post_a | removed | C ok, d 0.00 |  | stab_ear_a superseded, Detail 12.4 R2; stab_post_a superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | stab_ear_a / stabilizer_ring | removed | C ok, d 0.00 |  | stab_ear_a superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | stab_ear_b / stab_ear_c | removed | F ok, d 20.88 |  | stab_ear_b superseded, Detail 12.4 R2; stab_ear_c superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | stab_ear_b / stab_post_b | removed | C ok, d 0.00 |  | stab_ear_b superseded, Detail 12.4 R2; stab_post_b superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | stab_ear_b / stabilizer_ring | removed | C ok, d 0.00 |  | stab_ear_b superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | stab_ear_c / stab_post_c | removed | C ok, d 0.00 |  | stab_ear_c superseded, Detail 12.4 R2; stab_post_c superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | stab_ear_c / stabilizer_ring | removed | C ok, d 0.00 |  | stab_ear_c superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | stab_plate_a / stab_top_a | removed | C ok, d 0.00 |  | stab_plate_a superseded, Detail 12.4 R2; stab_top_a superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | stab_plate_b / stab_top_b | removed | C ok, d 0.00 |  | stab_plate_b superseded, Detail 12.4 R2; stab_top_b superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | stab_plate_c / stab_top_c | removed | C ok, d 0.00 |  | stab_plate_c superseded, Detail 12.4 R2; stab_top_c superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | stab_post_a / stab_top_a | removed | C ok, d 0.00 |  | stab_post_a superseded, Detail 12.4 R2; stab_top_a superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | stab_post_b / stab_top_b | removed | C ok, d 0.00 |  | stab_post_b superseded, Detail 12.4 R2; stab_top_b superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| all | stab_post_c / stab_top_c | removed | C ok, d 0.00 |  | stab_post_c superseded, Detail 12.4 R2; stab_top_c superseded, Detail 12.4 R2: pair gone. Owner: Quinn (12.4 deletion; no action) |
| capture_end | anchor_a / carriage_a | added |  | G ok, d 10.00 | new or re-laid 12.4 part carriage_a, verdict ok. Owner: Quinn (12.4 design) |
| all | anchor_a / rail_a | added |  | G ok, d 13.00 | new or re-laid 12.4 part rail_a, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | anchor_a / stabilizer_ring | added |  | F ok, d 12.00 | R2 geometry (R 290, travel 625, stack +79.44): the pair moved inside the 10 mm prefilter, verdict ok. Owner: Quinn (12.4 rebuild; no action) |
| capture_end | anchor_a / top_bracket_a | added |  | G ok, d 10.00 | new or re-laid 12.4 part top_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| capture_end | anchor_b / carriage_b | added |  | G ok, d 10.00 | new or re-laid 12.4 part carriage_b, verdict ok. Owner: Quinn (12.4 design) |
| all | anchor_b / rail_b | added |  | G ok, d 13.00 | new or re-laid 12.4 part rail_b, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | anchor_b / stabilizer_ring | added |  | F ok, d 12.00 | R2 geometry (R 290, travel 625, stack +79.44): the pair moved inside the 10 mm prefilter, verdict ok. Owner: Quinn (12.4 rebuild; no action) |
| capture_end | anchor_b / top_bracket_b | added |  | G ok, d 10.00 | new or re-laid 12.4 part top_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | anchor_bearing_a / stabilizer_ring | added |  | F ok, d 27.24 | R2 geometry (R 290, travel 625, stack +79.44): the pair moved inside the 10 mm prefilter, verdict ok. Owner: Quinn (12.4 rebuild; no action) |
| load, park, top_stop | anchor_bearing_b / stabilizer_ring | added |  | F ok, d 27.24 | R2 geometry (R 290, travel 625, stack +79.44): the pair moved inside the 10 mm prefilter, verdict ok. Owner: Quinn (12.4 rebuild; no action) |
| capture_end | anchor_c / carriage_c | added |  | G ok, d 10.00 | new or re-laid 12.4 part carriage_c, verdict ok. Owner: Quinn (12.4 design) |
| capture_end | anchor_c / top_bracket_c | added |  | G ok, d 10.00 | new or re-laid 12.4 part top_bracket_c, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | anchor_locknut_a / stabilizer_ring | added |  | F ok, d 31.00 | R2 geometry (R 290, travel 625, stack +79.44): the pair moved inside the 10 mm prefilter, verdict ok. Owner: Quinn (12.4 rebuild; no action) |
| load, park, top_stop | anchor_locknut_b / stabilizer_ring | added |  | F ok, d 31.00 | R2 geometry (R 290, travel 625, stack +79.44): the pair moved inside the 10 mm prefilter, verdict ok. Owner: Quinn (12.4 rebuild; no action) |
| all | base_member_a / base_member_c | added |  | C ok, d 0.00 | new or re-laid 12.4 part base_member_a, base_member_c, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_a / floor_pad_a | added |  | C ok, d 0.00 | new or re-laid 12.4 part base_member_a, floor_pad_a, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_a / foot_gusset_l_a | added |  | F ok, d 10.00 | new or re-laid 12.4 part base_member_a, foot_gusset_l_a, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_a / foot_gusset_r_a | added |  | F ok, d 10.00 | new or re-laid 12.4 part base_member_a, foot_gusset_r_a, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_a / foot_plate_a | added |  | C ok, d 0.00 | new or re-laid 12.4 part base_member_a, foot_plate_a, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_a / frame_upper_a | added |  | F ok, d 10.00 | new or re-laid 12.4 part base_member_a, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_a / node_bracket_acute_a | added |  | C ok, d 0.00 | new or re-laid 12.4 part base_member_a, node_bracket_acute_a, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_a / node_bracket_obtuse_a | added |  | C ok, d 0.00 | new or re-laid 12.4 part base_member_a, node_bracket_obtuse_a, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_a / plywood_base | added |  | F ok, d 2.00 | new or re-laid 12.4 part base_member_a, plywood_base, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_a / receiver | added |  | F finding geometry, d 0.00 | new or re-laid 12.4 part base_member_a, verdict finding. Owner: Sean (placeholder finding, 12.4 rulings (a) and (b): the receiver / collet / holder / load-cell placeholders stay where they are; the receiver and collet re-seat on the stand node pad is Sean's redesign) |
| all | base_member_a / receiver_shoulder | added |  | F ok, d 0.00 | new or re-laid 12.4 part base_member_a, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_a / stand_node | added |  | C ok, d 0.00 | new or re-laid 12.4 part base_member_a, stand_node, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_b / base_member_c | added |  | C ok, d 0.00 | new or re-laid 12.4 part base_member_b, base_member_c, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_b / floor_pad_b | added |  | C ok, d 0.00 | new or re-laid 12.4 part base_member_b, floor_pad_b, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_b / foot_gusset_l_b | added |  | F ok, d 10.00 | new or re-laid 12.4 part base_member_b, foot_gusset_l_b, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_b / foot_gusset_r_b | added |  | F ok, d 10.00 | new or re-laid 12.4 part base_member_b, foot_gusset_r_b, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_b / foot_plate_b | added |  | C ok, d 0.00 | new or re-laid 12.4 part base_member_b, foot_plate_b, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_b / frame_upper_b | added |  | F ok, d 10.00 | new or re-laid 12.4 part base_member_b, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_b / node_bracket_acute_b | added |  | C ok, d 0.00 | new or re-laid 12.4 part base_member_b, node_bracket_acute_b, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_b / node_bracket_obtuse_b | added |  | C ok, d 0.00 | new or re-laid 12.4 part base_member_b, node_bracket_obtuse_b, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_b / plywood_base | added |  | F ok, d 2.00 | new or re-laid 12.4 part base_member_b, plywood_base, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_b / receiver | added |  | F finding geometry, d 0.00 | new or re-laid 12.4 part base_member_b, verdict finding. Owner: Sean (placeholder finding, 12.4 rulings (a) and (b): the receiver / collet / holder / load-cell placeholders stay where they are; the receiver and collet re-seat on the stand node pad is Sean's redesign) |
| all | base_member_b / receiver_shoulder | added |  | F ok, d 0.00 | new or re-laid 12.4 part base_member_b, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_b / stand_node | added |  | C ok, d 0.00 | new or re-laid 12.4 part base_member_b, stand_node, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_c / floor_pad_c | added |  | C ok, d 0.00 | new or re-laid 12.4 part base_member_c, floor_pad_c, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_c / foot_gusset_l_c | added |  | F ok, d 10.00 | new or re-laid 12.4 part base_member_c, foot_gusset_l_c, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_c / foot_gusset_r_c | added |  | F ok, d 10.00 | new or re-laid 12.4 part base_member_c, foot_gusset_r_c, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_c / foot_plate_c | added |  | C ok, d 0.00 | new or re-laid 12.4 part base_member_c, foot_plate_c, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_c / frame_upper_c | added |  | F ok, d 10.00 | new or re-laid 12.4 part base_member_c, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_c / node_bracket_acute_a | added |  | C ok, d 0.00 | new or re-laid 12.4 part base_member_c, node_bracket_acute_a, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_c / node_bracket_acute_b | added |  | C ok, d 0.00 | new or re-laid 12.4 part base_member_c, node_bracket_acute_b, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_c / node_bracket_obtuse_a | added |  | C ok, d 0.00 | new or re-laid 12.4 part base_member_c, node_bracket_obtuse_a, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_c / node_bracket_obtuse_b | added |  | C ok, d 0.00 | new or re-laid 12.4 part base_member_c, node_bracket_obtuse_b, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_c / plywood_base | added |  | F ok, d 2.00 | new or re-laid 12.4 part base_member_c, plywood_base, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_c / receiver | added |  | F finding geometry, d 0.00 | new or re-laid 12.4 part base_member_c, verdict finding. Owner: Sean (placeholder finding, 12.4 rulings (a) and (b): the receiver / collet / holder / load-cell placeholders stay where they are; the receiver and collet re-seat on the stand node pad is Sean's redesign) |
| all | base_member_c / receiver_shoulder | added |  | C ok, d 0.00 | new or re-laid 12.4 part base_member_c, verdict ok. Owner: Quinn (12.4 design) |
| all | base_member_c / stand_node | added |  | C ok, d 0.00 | new or re-laid 12.4 part base_member_c, stand_node, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_a / bracket_anchor_a | added |  | F ok, d 14.00 | new or re-laid 12.4 part bottom_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| capture_end | bottom_bracket_a / collar | added |  | F ok, d 48.80 | new or re-laid 12.4 part bottom_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_a / coupling_a | added |  | F ok, d 39.38 | new or re-laid 12.4 part bottom_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_a / coupling_sleeve_a | added |  | F ok, d 21.38 | new or re-laid 12.4 part bottom_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_a / descent_arm | added |  | F ok, d 17.58 | new or re-laid 12.4 part bottom_bracket_a, descent_arm, verdict ok. Owner: Quinn (12.4 design) |
| all | bottom_bracket_a / drill_head | added |  | F ok, d 36.10 | new or re-laid 12.4 part bottom_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| all | bottom_bracket_a / drill_tube | added |  | F ok, d 51.28 | new or re-laid 12.4 part bottom_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| capture_end | bottom_bracket_a / foot_gusset_l_a | added |  | F ok, d 28.00 | new or re-laid 12.4 part bottom_bracket_a, foot_gusset_l_a, verdict ok. Owner: Quinn (12.4 design) |
| capture_end | bottom_bracket_a / foot_gusset_r_a | added |  | F ok, d 28.00 | new or re-laid 12.4 part bottom_bracket_a, foot_gusset_r_a, verdict ok. Owner: Quinn (12.4 design) |
| all | bottom_bracket_a / frame_upper_a | added |  | F ok, d 28.00 | new or re-laid 12.4 part bottom_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| capture_end | bottom_bracket_a / holder | added |  | F ok, d 48.80 | new or re-laid 12.4 part bottom_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| all | bottom_bracket_a / inner_barrel | added |  | F ok, d 57.63 | new or re-laid 12.4 part bottom_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_a / liftmotor_a | added |  | G ok, d 15.00 | new or re-laid 12.4 part bottom_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_a / liftmotor_pilot_a | added |  | F ok, d 21.38 | new or re-laid 12.4 part bottom_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_a / liftmotor_shaft_a | added |  | F ok, d 21.38 | new or re-laid 12.4 part bottom_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_a / loadcell_a | added |  | F ok, d 27.00 | new or re-laid 12.4 part bottom_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_a / loadcell_clamp_a | added |  | F ok, d 39.85 | new or re-laid 12.4 part bottom_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| load, start, park, top_stop | bottom_bracket_a / loadcell_clamp_low_a | added |  | F ok, d 38.00 | new or re-laid 12.4 part bottom_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_a / loadcell_foot_a | added |  | G ok, d 11.00 | new or re-laid 12.4 part bottom_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| all | bottom_bracket_a / rail_low_a | added |  | F ok, d 13.00 | new or re-laid 12.4 part bottom_bracket_a, rail_low_a, verdict ok. Owner: Quinn (12.4 design) |
| capture_end | bottom_bracket_a / receiver | added |  | F ok, d 50.21 | new or re-laid 12.4 part bottom_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| all | bottom_bracket_a / roller_a | added |  | F ok, d 25.42 | new or re-laid 12.4 part bottom_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_a / screw_end_a | added |  | F ok, d 45.23 | new or re-laid 12.4 part bottom_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| all | bottom_bracket_a / sleeve | added |  | F ok, d 54.45 | new or re-laid 12.4 part bottom_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| all | bottom_bracket_a / stab_carriage_a | added |  | C ok, d 0.00 | new or re-laid 12.4 part bottom_bracket_a, stab_carriage_a, verdict ok. Owner: Quinn (12.4 design) |
| all | bottom_bracket_a / stabilizer_ring | added |  | C ok, d 0.00 | new or re-laid 12.4 part bottom_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| capture_end | bottom_bracket_a / washer | added |  | F ok, d 53.40 | new or re-laid 12.4 part bottom_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| capture_end | bottom_bracket_a / wingnut | added |  | G ok, d 21.91 | new or re-laid 12.4 part bottom_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_b / bracket_anchor_b | added |  | F ok, d 14.00 | new or re-laid 12.4 part bottom_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| capture_end | bottom_bracket_b / collar | added |  | F ok, d 48.80 | new or re-laid 12.4 part bottom_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_b / coupling_b | added |  | F ok, d 39.38 | new or re-laid 12.4 part bottom_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_b / coupling_sleeve_b | added |  | F ok, d 21.38 | new or re-laid 12.4 part bottom_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_b / descent_arm_b | added |  | F ok, d 17.58 | new or re-laid 12.4 part bottom_bracket_b, descent_arm_b, verdict ok. Owner: Quinn (12.4 design) |
| all | bottom_bracket_b / drill_head | added |  | F ok, d 36.10 | new or re-laid 12.4 part bottom_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| all | bottom_bracket_b / drill_tube | added |  | F ok, d 51.28 | new or re-laid 12.4 part bottom_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| capture_end | bottom_bracket_b / foot_gusset_l_b | added |  | F ok, d 28.00 | new or re-laid 12.4 part bottom_bracket_b, foot_gusset_l_b, verdict ok. Owner: Quinn (12.4 design) |
| capture_end | bottom_bracket_b / foot_gusset_r_b | added |  | F ok, d 28.00 | new or re-laid 12.4 part bottom_bracket_b, foot_gusset_r_b, verdict ok. Owner: Quinn (12.4 design) |
| all | bottom_bracket_b / frame_upper_b | added |  | F ok, d 28.00 | new or re-laid 12.4 part bottom_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| capture_end | bottom_bracket_b / holder | added |  | F ok, d 48.80 | new or re-laid 12.4 part bottom_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| all | bottom_bracket_b / inner_barrel | added |  | F ok, d 57.63 | new or re-laid 12.4 part bottom_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_b / liftmotor_b | added |  | G ok, d 15.00 | new or re-laid 12.4 part bottom_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_b / liftmotor_pilot_b | added |  | F ok, d 21.38 | new or re-laid 12.4 part bottom_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_b / liftmotor_shaft_b | added |  | F ok, d 21.38 | new or re-laid 12.4 part bottom_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_b / loadcell_b | added |  | F ok, d 27.00 | new or re-laid 12.4 part bottom_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_b / loadcell_clamp_b | added |  | F ok, d 39.85 | new or re-laid 12.4 part bottom_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| load, start, park, top_stop | bottom_bracket_b / loadcell_clamp_low_b | added |  | F ok, d 38.00 | new or re-laid 12.4 part bottom_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_b / loadcell_foot_b | added |  | G ok, d 11.00 | new or re-laid 12.4 part bottom_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| all | bottom_bracket_b / rail_low_b | added |  | F ok, d 13.00 | new or re-laid 12.4 part bottom_bracket_b, rail_low_b, verdict ok. Owner: Quinn (12.4 design) |
| capture_end | bottom_bracket_b / receiver | added |  | F ok, d 50.21 | new or re-laid 12.4 part bottom_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| all | bottom_bracket_b / roller_b | added |  | F ok, d 25.42 | new or re-laid 12.4 part bottom_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_b / screw_end_b | added |  | F ok, d 45.23 | new or re-laid 12.4 part bottom_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| all | bottom_bracket_b / sleeve | added |  | F ok, d 54.45 | new or re-laid 12.4 part bottom_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| all | bottom_bracket_b / stab_carriage_b | added |  | C ok, d 0.00 | new or re-laid 12.4 part bottom_bracket_b, stab_carriage_b, verdict ok. Owner: Quinn (12.4 design) |
| all | bottom_bracket_b / stabilizer_ring | added |  | C ok, d 0.00 | new or re-laid 12.4 part bottom_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| capture_end | bottom_bracket_b / washer | added |  | F ok, d 53.40 | new or re-laid 12.4 part bottom_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| capture_end | bottom_bracket_b / wingnut | added |  | G ok, d 21.91 | new or re-laid 12.4 part bottom_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_c / bracket_anchor_c | added |  | F ok, d 14.00 | new or re-laid 12.4 part bottom_bracket_c, verdict ok. Owner: Quinn (12.4 design) |
| all | bottom_bracket_c / camera | added |  | G ok, d 10.00 | new or re-laid 12.4 part bottom_bracket_c, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_c / coupling_c | added |  | F ok, d 39.38 | new or re-laid 12.4 part bottom_bracket_c, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_c / coupling_sleeve_c | added |  | F ok, d 21.38 | new or re-laid 12.4 part bottom_bracket_c, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_c / descent_arm_c | added |  | F ok, d 17.58 | new or re-laid 12.4 part bottom_bracket_c, descent_arm_c, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_c / liftmotor_c | added |  | G ok, d 15.00 | new or re-laid 12.4 part bottom_bracket_c, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_c / liftmotor_pilot_c | added |  | F ok, d 21.38 | new or re-laid 12.4 part bottom_bracket_c, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_c / liftmotor_shaft_c | added |  | F ok, d 21.38 | new or re-laid 12.4 part bottom_bracket_c, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_c / loadcell_c | added |  | F ok, d 27.00 | new or re-laid 12.4 part bottom_bracket_c, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_c / loadcell_foot_c | added |  | G ok, d 11.00 | new or re-laid 12.4 part bottom_bracket_c, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bottom_bracket_c / screw_end_c | added |  | F ok, d 45.23 | new or re-laid 12.4 part bottom_bracket_c, verdict ok. Owner: Quinn (12.4 design) |
| all | bottom_bracket_c / stab_carriage_c | added |  | C ok, d 0.00 | new or re-laid 12.4 part bottom_bracket_c, stab_carriage_c, verdict ok. Owner: Quinn (12.4 design) |
| all | bottom_bracket_c / stabilizer_ring | added |  | C ok, d 0.00 | new or re-laid 12.4 part bottom_bracket_c, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | bracket_anchor_a / stabilizer_ring | added |  | F ok, d 13.24 | R2 geometry (R 290, travel 625, stack +79.44): the pair moved inside the 10 mm prefilter, verdict ok. Owner: Quinn (12.4 rebuild; no action) |
| load, park, top_stop | bracket_anchor_b / stabilizer_ring | added |  | F ok, d 13.24 | R2 geometry (R 290, travel 625, stack +79.44): the pair moved inside the 10 mm prefilter, verdict ok. Owner: Quinn (12.4 rebuild; no action) |
| load, park, top_stop | camera / loadcell_foot_c | added |  | F ok, d 12.04 | R2 geometry (R 290, travel 625, stack +79.44): the pair moved inside the 10 mm prefilter, verdict ok. Owner: Quinn (12.4 rebuild; no action) |
| all | carriage_a / nut_a | added |  | F ok, d 11.66 | new or re-laid 12.4 part carriage_a, verdict ok. Owner: Quinn (12.4 design) |
| all | carriage_a / nut_housing_a | added |  | G ok, d 10.20 | new or re-laid 12.4 part carriage_a, verdict ok. Owner: Quinn (12.4 design) |
| all | carriage_a / screw_a | added |  | G ok, d 20.00 | new or re-laid 12.4 part carriage_a, verdict ok. Owner: Quinn (12.4 design) |
| all | carriage_a / top_bracket_a | added |  | C ok, d 0.00 | new or re-laid 12.4 part carriage_a, top_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| all | carriage_b / nut_b | added |  | F ok, d 11.66 | new or re-laid 12.4 part carriage_b, verdict ok. Owner: Quinn (12.4 design) |
| all | carriage_b / nut_housing_b | added |  | G ok, d 10.20 | new or re-laid 12.4 part carriage_b, verdict ok. Owner: Quinn (12.4 design) |
| all | carriage_b / screw_b | added |  | G ok, d 20.00 | new or re-laid 12.4 part carriage_b, verdict ok. Owner: Quinn (12.4 design) |
| all | carriage_b / top_bracket_b | added |  | C ok, d 0.00 | new or re-laid 12.4 part carriage_b, top_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| all | carriage_c / nut_c | added |  | F ok, d 11.66 | new or re-laid 12.4 part carriage_c, verdict ok. Owner: Quinn (12.4 design) |
| all | carriage_c / nut_housing_c | added |  | G ok, d 10.20 | new or re-laid 12.4 part carriage_c, verdict ok. Owner: Quinn (12.4 design) |
| all | carriage_c / top_bracket_c | added |  | C ok, d 0.00 | new or re-laid 12.4 part carriage_c, top_bracket_c, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | coupling_a / stabilizer_ring | added |  | F ok, d 30.50 | R2 geometry (R 290, travel 625, stack +79.44): the pair moved inside the 10 mm prefilter, verdict ok. Owner: Quinn (12.4 rebuild; no action) |
| load, park, top_stop | coupling_b / stabilizer_ring | added |  | F ok, d 30.50 | R2 geometry (R 290, travel 625, stack +79.44): the pair moved inside the 10 mm prefilter, verdict ok. Owner: Quinn (12.4 rebuild; no action) |
| load, park, top_stop | coupling_sleeve_a / stabilizer_ring | added |  | F ok, d 19.00 | R2 geometry (R 290, travel 625, stack +79.44): the pair moved inside the 10 mm prefilter, verdict ok. Owner: Quinn (12.4 rebuild; no action) |
| load, park, top_stop | coupling_sleeve_b / stabilizer_ring | added |  | F ok, d 19.00 | R2 geometry (R 290, travel 625, stack +79.44): the pair moved inside the 10 mm prefilter, verdict ok. Owner: Quinn (12.4 rebuild; no action) |
| load, park, top_stop | descent_arm_c / stabilizer_ring | added |  | F ok, d 22.69 | new or re-laid 12.4 part descent_arm_c, verdict ok. Owner: Quinn (12.4 design) |
| capture_end | descent_stop / top_bracket_a | added |  | G ok, d 10.11 | new or re-laid 12.4 part top_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| capture_end | descent_stop_b / top_bracket_b | added |  | G ok, d 10.11 | new or re-laid 12.4 part top_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| capture_end | descent_stop_post / top_bracket_a | added |  | F ok, d 10.11 | new or re-laid 12.4 part descent_stop_post, top_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| capture_end | descent_stop_post_b / top_bracket_b | added |  | F ok, d 10.11 | new or re-laid 12.4 part descent_stop_post_b, top_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| all | floor_pad_a / plywood_base | added |  | C ok, d 0.00 | new or re-laid 12.4 part floor_pad_a, plywood_base, verdict ok. Owner: Quinn (12.4 design) |
| all | floor_pad_b / plywood_base | added |  | C ok, d 0.00 | new or re-laid 12.4 part floor_pad_b, plywood_base, verdict ok. Owner: Quinn (12.4 design) |
| all | floor_pad_c / plywood_base | added |  | C ok, d 0.00 | new or re-laid 12.4 part floor_pad_c, plywood_base, verdict ok. Owner: Quinn (12.4 design) |
| all | foot_gusset_l_a / foot_gusset_r_a | added |  | F ok, d 60.00 | new or re-laid 12.4 part foot_gusset_l_a, foot_gusset_r_a, verdict ok. Owner: Quinn (12.4 design) |
| all | foot_gusset_l_a / foot_plate_a | added |  | C ok, d 0.00 | new or re-laid 12.4 part foot_gusset_l_a, foot_plate_a, verdict ok. Owner: Quinn (12.4 design) |
| all | foot_gusset_l_a / frame_upper_a | added |  | C ok, d 0.00 | new or re-laid 12.4 part foot_gusset_l_a, verdict ok. Owner: Quinn (12.4 design) |
| all | foot_gusset_l_b / foot_gusset_r_b | added |  | F ok, d 60.00 | new or re-laid 12.4 part foot_gusset_l_b, foot_gusset_r_b, verdict ok. Owner: Quinn (12.4 design) |
| all | foot_gusset_l_b / foot_plate_b | added |  | C ok, d 0.00 | new or re-laid 12.4 part foot_gusset_l_b, foot_plate_b, verdict ok. Owner: Quinn (12.4 design) |
| all | foot_gusset_l_b / frame_upper_b | added |  | C ok, d 0.00 | new or re-laid 12.4 part foot_gusset_l_b, verdict ok. Owner: Quinn (12.4 design) |
| all | foot_gusset_l_c / foot_plate_c | added |  | C ok, d 0.00 | new or re-laid 12.4 part foot_gusset_l_c, foot_plate_c, verdict ok. Owner: Quinn (12.4 design) |
| all | foot_gusset_l_c / frame_upper_c | added |  | C ok, d 0.00 | new or re-laid 12.4 part foot_gusset_l_c, verdict ok. Owner: Quinn (12.4 design) |
| all | foot_gusset_r_a / foot_plate_a | added |  | C ok, d 0.00 | new or re-laid 12.4 part foot_gusset_r_a, foot_plate_a, verdict ok. Owner: Quinn (12.4 design) |
| all | foot_gusset_r_a / frame_upper_a | added |  | C ok, d 0.00 | new or re-laid 12.4 part foot_gusset_r_a, verdict ok. Owner: Quinn (12.4 design) |
| all | foot_gusset_r_b / foot_plate_b | added |  | C ok, d 0.00 | new or re-laid 12.4 part foot_gusset_r_b, foot_plate_b, verdict ok. Owner: Quinn (12.4 design) |
| all | foot_gusset_r_b / frame_upper_b | added |  | C ok, d 0.00 | new or re-laid 12.4 part foot_gusset_r_b, verdict ok. Owner: Quinn (12.4 design) |
| all | foot_gusset_r_c / foot_plate_c | added |  | C ok, d 0.00 | new or re-laid 12.4 part foot_gusset_r_c, foot_plate_c, verdict ok. Owner: Quinn (12.4 design) |
| all | foot_gusset_r_c / frame_upper_c | added |  | C ok, d 0.00 | new or re-laid 12.4 part foot_gusset_r_c, verdict ok. Owner: Quinn (12.4 design) |
| all | foot_plate_a / node_bracket_acute_a | added |  | F ok, d 33.04 | new or re-laid 12.4 part foot_plate_a, node_bracket_acute_a, verdict ok. Owner: Quinn (12.4 design) |
| all | foot_plate_a / node_bracket_obtuse_a | added |  | F ok, d 67.68 | new or re-laid 12.4 part foot_plate_a, node_bracket_obtuse_a, verdict ok. Owner: Quinn (12.4 design) |
| all | foot_plate_a / receiver_shoulder | added |  | F ok, d 85.00 | new or re-laid 12.4 part foot_plate_a, verdict ok. Owner: Quinn (12.4 design) |
| all | foot_plate_b / node_bracket_acute_b | added |  | F ok, d 33.04 | new or re-laid 12.4 part foot_plate_b, node_bracket_acute_b, verdict ok. Owner: Quinn (12.4 design) |
| all | foot_plate_b / node_bracket_obtuse_b | added |  | F ok, d 67.68 | new or re-laid 12.4 part foot_plate_b, node_bracket_obtuse_b, verdict ok. Owner: Quinn (12.4 design) |
| all | foot_plate_b / receiver_shoulder | added |  | F ok, d 85.00 | new or re-laid 12.4 part foot_plate_b, verdict ok. Owner: Quinn (12.4 design) |
| all | frame_upper_a / rail_low_a | added |  | C ok, d 0.00 | new or re-laid 12.4 part rail_low_a, verdict ok. Owner: Quinn (12.4 design) |
| all | frame_upper_a / top_bracket_a | added |  | F ok, d 28.00 | new or re-laid 12.4 part top_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| all | frame_upper_b / rail_low_b | added |  | C ok, d 0.00 | new or re-laid 12.4 part rail_low_b, verdict ok. Owner: Quinn (12.4 design) |
| all | frame_upper_b / top_bracket_b | added |  | F ok, d 28.00 | new or re-laid 12.4 part top_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| all | frame_upper_c / rail_low_c | added |  | C ok, d 0.00 | new or re-laid 12.4 part rail_low_c, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | liftmotor_shaft_a / stabilizer_ring | added |  | F ok, d 19.00 | R2 geometry (R 290, travel 625, stack +79.44): the pair moved inside the 10 mm prefilter, verdict ok. Owner: Quinn (12.4 rebuild; no action) |
| load, park, top_stop | liftmotor_shaft_b / stabilizer_ring | added |  | F ok, d 19.00 | R2 geometry (R 290, travel 625, stack +79.44): the pair moved inside the 10 mm prefilter, verdict ok. Owner: Quinn (12.4 rebuild; no action) |
| load, park, top_stop | loadcell_foot_a / stabilizer_ring | added |  | F ok, d 11.05 | R2 geometry (R 290, travel 625, stack +79.44): the pair moved inside the 10 mm prefilter, verdict ok. Owner: Quinn (12.4 rebuild; no action) |
| load, park, top_stop | loadcell_foot_b / stabilizer_ring | added |  | F ok, d 11.05 | R2 geometry (R 290, travel 625, stack +79.44): the pair moved inside the 10 mm prefilter, verdict ok. Owner: Quinn (12.4 rebuild; no action) |
| load, park, top_stop | loadcell_foot_c / stabilizer_ring | added |  | F ok, d 11.05 | R2 geometry (R 290, travel 625, stack +79.44): the pair moved inside the 10 mm prefilter, verdict ok. Owner: Quinn (12.4 rebuild; no action) |
| all | node_bracket_acute_a / plywood_base | added |  | F ok, d 2.00 | new or re-laid 12.4 part node_bracket_acute_a, plywood_base, verdict ok. Owner: Quinn (12.4 design) |
| all | node_bracket_acute_a / receiver | added |  | F finding geometry, d 0.00 | new or re-laid 12.4 part node_bracket_acute_a, verdict finding. Owner: Sean (placeholder finding, 12.4 rulings (a) and (b): the receiver / collet / holder / load-cell placeholders stay where they are; the receiver and collet re-seat on the stand node pad is Sean's redesign) |
| all | node_bracket_acute_a / receiver_shoulder | added |  | F ok, d 0.00 | new or re-laid 12.4 part node_bracket_acute_a, verdict ok. Owner: Quinn (12.4 design) |
| all | node_bracket_acute_a / stand_node | added |  | C ok, d 0.00 | new or re-laid 12.4 part node_bracket_acute_a, stand_node, verdict ok. Owner: Quinn (12.4 design) |
| all | node_bracket_acute_b / plywood_base | added |  | F ok, d 2.00 | new or re-laid 12.4 part node_bracket_acute_b, plywood_base, verdict ok. Owner: Quinn (12.4 design) |
| all | node_bracket_acute_b / receiver | added |  | F finding geometry, d 0.00 | new or re-laid 12.4 part node_bracket_acute_b, verdict finding. Owner: Sean (placeholder finding, 12.4 rulings (a) and (b): the receiver / collet / holder / load-cell placeholders stay where they are; the receiver and collet re-seat on the stand node pad is Sean's redesign) |
| all | node_bracket_acute_b / receiver_shoulder | added |  | F ok, d 0.00 | new or re-laid 12.4 part node_bracket_acute_b, verdict ok. Owner: Quinn (12.4 design) |
| all | node_bracket_acute_b / stand_node | added |  | C ok, d 0.00 | new or re-laid 12.4 part node_bracket_acute_b, stand_node, verdict ok. Owner: Quinn (12.4 design) |
| all | node_bracket_obtuse_a / plywood_base | added |  | F ok, d 2.00 | new or re-laid 12.4 part node_bracket_obtuse_a, plywood_base, verdict ok. Owner: Quinn (12.4 design) |
| all | node_bracket_obtuse_a / receiver | added |  | F finding geometry, d 0.00 | new or re-laid 12.4 part node_bracket_obtuse_a, verdict finding. Owner: Sean (placeholder finding, 12.4 rulings (a) and (b): the receiver / collet / holder / load-cell placeholders stay where they are; the receiver and collet re-seat on the stand node pad is Sean's redesign) |
| all | node_bracket_obtuse_a / receiver_shoulder | added |  | F ok, d 0.00 | new or re-laid 12.4 part node_bracket_obtuse_a, verdict ok. Owner: Quinn (12.4 design) |
| all | node_bracket_obtuse_a / stand_node | added |  | C ok, d 0.00 | new or re-laid 12.4 part node_bracket_obtuse_a, stand_node, verdict ok. Owner: Quinn (12.4 design) |
| all | node_bracket_obtuse_b / plywood_base | added |  | F ok, d 2.00 | new or re-laid 12.4 part node_bracket_obtuse_b, plywood_base, verdict ok. Owner: Quinn (12.4 design) |
| all | node_bracket_obtuse_b / receiver | added |  | F finding geometry, d 0.00 | new or re-laid 12.4 part node_bracket_obtuse_b, verdict finding. Owner: Sean (placeholder finding, 12.4 rulings (a) and (b): the receiver / collet / holder / load-cell placeholders stay where they are; the receiver and collet re-seat on the stand node pad is Sean's redesign) |
| all | node_bracket_obtuse_b / receiver_shoulder | added |  | F ok, d 0.00 | new or re-laid 12.4 part node_bracket_obtuse_b, verdict ok. Owner: Quinn (12.4 design) |
| all | node_bracket_obtuse_b / stand_node | added |  | C ok, d 0.00 | new or re-laid 12.4 part node_bracket_obtuse_b, stand_node, verdict ok. Owner: Quinn (12.4 design) |
| all | nut_a / rail_a | added |  | F ok, d 19.00 | new or re-laid 12.4 part rail_a, verdict ok. Owner: Quinn (12.4 design) |
| all | nut_a / top_bracket_a | added |  | F ok, d 10.00 | new or re-laid 12.4 part top_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| all | nut_b / rail_b | added |  | F ok, d 19.00 | new or re-laid 12.4 part rail_b, verdict ok. Owner: Quinn (12.4 design) |
| all | nut_b / top_bracket_b | added |  | F ok, d 10.00 | new or re-laid 12.4 part top_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| all | nut_c / top_bracket_c | added |  | F ok, d 10.00 | new or re-laid 12.4 part top_bracket_c, verdict ok. Owner: Quinn (12.4 design) |
| all | nut_housing_a / rail_a | added |  | G ok, d 15.00 | new or re-laid 12.4 part rail_a, verdict ok. Owner: Quinn (12.4 design) |
| all | nut_housing_a / top_bracket_a | added |  | G ok, d 10.00 | new or re-laid 12.4 part top_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| all | nut_housing_b / rail_b | added |  | G ok, d 15.00 | new or re-laid 12.4 part rail_b, verdict ok. Owner: Quinn (12.4 design) |
| all | nut_housing_b / top_bracket_b | added |  | G ok, d 10.00 | new or re-laid 12.4 part top_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| all | nut_housing_c / top_bracket_c | added |  | G ok, d 10.00 | new or re-laid 12.4 part top_bracket_c, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | park_pin / top_bracket_a | added |  | F ok, d 22.00 | new or re-laid 12.4 part top_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | park_pin_block / top_bracket_a | added |  | F ok, d 52.00 | new or re-laid 12.4 part top_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| all | park_pin_lug / top_bracket_a | added |  | G ok, d 10.00 | new or re-laid 12.4 part park_pin_lug, top_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| all | rail_a / top_bracket_a | added |  | F ok, d 13.00 | new or re-laid 12.4 part rail_a, top_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| all | rail_b / top_bracket_b | added |  | F ok, d 13.00 | new or re-laid 12.4 part rail_b, top_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| all | rail_low_a / stab_carriage_a | added |  | N n_table, d 0.00 | new or re-laid 12.4 part rail_low_a, stab_carriage_a, verdict n_table. Owner: Quinn (12.4 design) |
| all | rail_low_b / stab_carriage_b | added |  | N n_table, d 0.00 | new or re-laid 12.4 part rail_low_b, stab_carriage_b, verdict n_table. Owner: Quinn (12.4 design) |
| all | rail_low_c / stab_carriage_c | added |  | N n_table, d 0.00 | new or re-laid 12.4 part rail_low_c, stab_carriage_c, verdict n_table. Owner: Quinn (12.4 design) |
| all | receiver / stand_node | added |  | N n_table, d 0.00 | new or re-laid 12.4 part stand_node, verdict n_table. Owner: Quinn (12.4 design) |
| all | receiver_shoulder / stand_node | added |  | N n_table, d 0.00 | new or re-laid 12.4 part stand_node, verdict n_table. Owner: Quinn (12.4 design) |
| all | ring / top_bracket_a | added |  | C ok, d 0.00 | new or re-laid 12.4 part top_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| all | ring / top_bracket_b | added |  | C ok, d 0.00 | new or re-laid 12.4 part top_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| all | ring / top_bracket_c | added |  | C ok, d 0.00 | new or re-laid 12.4 part top_bracket_c, verdict ok. Owner: Quinn (12.4 design) |
| all | screw_a / top_bracket_a | added |  | G ok, d 10.00 | new or re-laid 12.4 part top_bracket_a, verdict ok. Owner: Quinn (12.4 design) |
| all | screw_b / top_bracket_b | added |  | G ok, d 10.00 | new or re-laid 12.4 part top_bracket_b, verdict ok. Owner: Quinn (12.4 design) |
| all | screw_c / top_bracket_c | added |  | G ok, d 10.00 | new or re-laid 12.4 part top_bracket_c, verdict ok. Owner: Quinn (12.4 design) |
| load, park, top_stop | screw_end_a / stabilizer_ring | added |  | F ok, d 36.00 | R2 geometry (R 290, travel 625, stack +79.44): the pair moved inside the 10 mm prefilter, verdict ok. Owner: Quinn (12.4 rebuild; no action) |
| load, park, top_stop | screw_end_b / stabilizer_ring | added |  | F ok, d 36.00 | R2 geometry (R 290, travel 625, stack +79.44): the pair moved inside the 10 mm prefilter, verdict ok. Owner: Quinn (12.4 rebuild; no action) |

## Cross-sketch table

Rows of one id in two specs differing by more than 0.01 mm: 0. Step 7 models against their S1 r16 rows, differences above 0.05 mm (delta = Step 7 - S1):

| Id | Field | Poses | S1 | Step 7 | Delta |
|---|---|---|---|---|---|
| collet | step7_x_max | all | 67.29 | 66.99 | -0.300 |
| collet | step7_x_min | all | -67.29 | -66.99 | +0.300 |
| collet | step7_y_max | all | 67.29 | 66.99 | -0.300 |
| collet | step7_y_min | all | -67.29 | -66.99 | +0.300 |
| holder | step7_x_max | all | 72.04 | 76.20 | +4.160 |
| holder | step7_x_min | all | -72.04 | -76.20 | -4.160 |
| holder | step7_y_max | all | 72.04 | 76.20 | +4.160 |
| holder | step7_y_min | all | -72.04 | -76.20 | -4.160 |
| holder | step7_z_max | all | 222.89 | 228.89 | +6.000 |
| receiver | step7_x_max | all | 100.00 | 80.00 | -20.000 |
| receiver | step7_x_min | all | -100.00 | -80.00 | +20.000 |
| receiver | step7_y_max | all | 100.00 | 80.00 | -20.000 |
| receiver | step7_y_min | all | -100.00 | -80.00 | +20.000 |
| receiver | step7_z_min | all | 81.05 | 69.05 | -12.000 |
| wingnut | step7_y_max | all | 115.00 | 95.14 | -19.860 |
| wingnut | step7_y_min | all | -115.00 | -95.14 | +19.860 |

All 16 rows (80 pose rows) are Step 7 models against S1 r16 rows. receiver radial -20.0: S1 row includes the D200 shoulder (receiver_shoulder), Step 7 receiver has none; receiver z_min -12.0: Step 7 receiver includes the spigot (G1). holder radial +4.16, z_max +6.0: Step 7 holder envelope with its collar (G3). collet radial -0.30: Step 7 clamped Kd1 file against the S1 row diameter. wingnut y -19.86: S1 row span 230.00, Step 7 nut 190.28; Sean: which governs. Model-source; no design interference.

## Pairs whose views disagree on the class

| Pair | 3D class | Views | Poses | Verdict | Tag | dist |
|---|---|---|---|---|---|---|
| anchor_a / coupling_sleeve_a | C | s1:C, s3:N | all | ok |  | 0.000 |
| anchor_b / coupling_sleeve_b | C | s1:C, s3:N | all | ok |  | 0.000 |
| anchor_c / screw_c | N | s2:N, s3:F, s3:inset_plan:N, s6:N | all | n_table |  | 0.000 |
| back_cap / drill_flange | C | s1:C, s2:N, s3:C, s6:C | all | ok |  | 0.000 |
| back_cap / drill_tube | C | s1:G, s2:C, s3:G, s6:G | all | ok | view_disagreement | 0.100 |
| coupling_sleeve_a / liftmotor_a | C | s1:C, s3:N | all | ok |  | 0.000 |
| coupling_sleeve_b / liftmotor_b | C | s1:C, s3:N | all | ok |  | 0.000 |
| drill_bevel / drill_flange | C | s1:C, s2:N, s3:C, s6:C | all | finding | build_artefact | 0.000 |
| drill_bush_in_c / drill_stub_c | C | s6:C, s6:N | all | finding | build_artefact | 0.000 |
| drill_bush_out_c / drill_stub_c | C | s6:C, s6:N | all | finding | build_artefact | 0.000 |
| drill_coupling_c / drill_stub_c | C | s6:C, s6:N | all | finding | build_artefact | 0.000 |
| drill_coupling_c / motor_shaft_c | C | s6:C, s6:N | all | finding | build_artefact | 0.000 |
| drill_stub_c / pinion_c | C | s6:C, s6:N | all | finding | build_artefact | 0.000 |
| drill_tube / stabilizer_ring | N | s1:N, s2:N, s3:F, s6:G | all | n_table |  | 23.800 |
| guide_c / screw_c | N | s2:N, s3:F, s6:F | all | n_table |  | 0.000 |
| iris_bush_in_c / iris_stub_c | C | s6:C, s6:N | all | finding | build_artefact | 0.000 |
| iris_bush_out_c / iris_stub_c | C | s6:C, s6:N | all | finding | build_artefact | 0.000 |
| iris_coupling_c / iris_stub_c | C | s6:C, s6:N | all | finding | build_artefact | 0.000 |
| iris_coupling_c / motor17_shaft_c | C | s6:C, s6:N | all | finding | build_artefact | 0.000 |
| iris_pinion_c / iris_stub_c | C | s6:C, s6:N | all | finding | build_artefact | 0.000 |
| nut_c / nut_housing_c | C | s2:N, s3:C, s6:C | all | finding | build_artefact | 0.000 |
| nut_c / ring | N | s2:N, s3:F | all | n_table |  | 0.000 |
| nut_c / screw_c | C | s2:N, s3:C, s6:C | all | finding | build_artefact | 0.000 |
| nut_housing_c / ring | C | s2:N, s3:C, s6:N | all | finding | build_artefact | 0.000 |
| nut_housing_c / screw_c | N | s2:N, s3:F, s3:inset_plan:N, s6:N | all | n_table |  | 0.000 |
| ring / ring_lobe_a | C | s1:N, s2:C, s6:C | all | finding | build_artefact | 0.000 |
| ring / ring_lobe_b | C | s1:N, s2:C, s6:C | all | finding | build_artefact | 0.000 |
| ring / screw_c | N | s2:N, s3:F, s6:N | all | n_table |  | 0.000 |
| screw_c / stop_sleeve_c | N | s2:N, s3:F, s6:F | all | n_table |  | 0.000 |
