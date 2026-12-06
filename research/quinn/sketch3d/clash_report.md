# Step 12.2 clash report: 3D sketch assembly (S1 r16, S2 r16, S3 r14, S4 r8, S6 r7)

Build: HEAD `987ffe409526`, FreeCAD 1.1.4, poses load, start, capture_end, park, top_stop. Solids per pose: load 185, start 185, capture_end 185, park 184, top_stop 184. Pairs: 3506 boolean pairs over the five poses (bounding boxes within max(10, g_min) mm), 81226 separated by the prefilter. Findings: 345 pose rows, 69 distinct pair/class/tag rows; 5 pose rows are boolean errors. N table: 514 pose rows. Inputs and their SHA-256 are in `not_modelled.md`.

Rules: class from the spec neighbours over every view at the pose (C if any view says C; M where an N view's source names a mesh; N; G with the largest g_min; else F; undeclared pairs F). Overlap is V > 1 mm3 and t = 2V/A > 0.05 mm (common with fuzzy 0.05). F and G overlap is a finding; G also when distToShape < g_min - 0.05; C when overlapping or open by more than 0.05; M re-runs S2-3 on the 3D pinion back face (pitch radius to gear.pitch_diameter / 2 within 0.05). Top stop (A3-3): neighbour entries flagged stop_overtravel are the only views of nut_housing / stop_sleeve a, b, c there; park entries are not carried to top_stop. Tag (A3-4) build_artefact: the boolean failed; a solid declares a stand-in (rule 2 (d) depth cylinder, rule 4 gear blank, screw cylinder, lift-motor box or revolved pinion, the stabilizer_ring section that omits its roller pockets, rule 5 ASSUMED envelope; a rotated copy takes its c row's); or one solid's box lies inside the other's on xy, xz or yz and the outer solid is a full-fill form (place_round, place_radial, plan_poly, depth). A base_part or section outer is geometry. back_cap / drill_tube (A3-5): C in S2, G 0 in S1, S3 and S6; open by the designed socket clearance (drill.barrel_socket_d - drill.tube_od) / 2 = 0.100, verdict ok, tag view_disagreement. Base parts (B2): Step 7 models translated in z only; receiver and collet (collet_100p0_clamped_Kd1, as the Kd1 holder) on the receiver floor datum (model z 0 = floor, z_S 100), holder and wing nut with model z_min on their S1 r16 row bottoms. Hangers (B1): cylinders D hanger.strut_od between the spec `ends` points.

## Finding counts (distinct rows)

| Tag | C | M | N | G | F |
|---|---|---|---|---|---|
| build_artefact | 39 | 0 | 0 | 11 | 13 |
| geometry | 5 | 0 | 0 | 1 | 0 |

## Geometry findings

Volume (mm3), penetration t (mm), dist (mm) and location (x, y, z in z_S) at the pose of largest volume. G numbers are the markers in the isometric PNGs.

| # | Pair | Poses | Class | g_min | Volume | t | dist | Location | Note |
|---|---|---|---|---|---|---|---|---|---|
| G1 | receiver / receiver_spigot | all | C |  | 180955.7 | 9.231 | 0.000 | (0, -0, 66) | One body twice: the Step 7 receiver includes the spigot that S4 draws as receiver_spigot. Model-source; no design action. |
| G2 | drill_flange / v_insert | all | C |  | 126896.8 | 4.102 | 0.000 | (0, 0, 1831) | S3 drill_flange section is solid where the S6 v_insert sits (no insert pocket drawn in S3). Sketch-source; Sean: S3 section only. |
| G3 | collar / holder | all | C |  | 51607.8 | 4.558 | 0.000 | (0, 0, 217) | One body twice: the Step 7 holder carries the collar that S4 draws as collar (holder z_max +6.00 below). Model-source; no design action. |
| G4 | collet / core_seat | all | C |  | 2250.3 | 1.326 | 0.000 | (0, 0, 101) | One body twice: S4 core_seat is the ledge of the Step 7 Kd1 collet. Model-source; no design action. |
| G5 | washer / wingnut | all | C |  | 6.3 | 0.172 | 0.000 | (16, 0, 206) | S4 washer face 0.172 into the Step 7 wing-nut seat; unchanged after the receiver re-placement. Sean: which stack governs. |
| G6 | holder / receiver | all | G | 0.2 | 0.0 | 0.000 | 0.125 | (52, 47, 109) | Step 7 Kd1 holder to Step 7 receiver 0.125 at r 70, z_S 109; S1 declares G 0.2. Sean: confirm g_min or the register fit. |

Cross-review note for Sean: the S2 back_cap / hanger_90_30, _90_150 N source figure 0.32 mm2 is stale; the 3D strut clears the cap by 81.14 (N table).

## Build-artefact findings

| # | Pair | Poses | Class | g_min | Volume | t | dist | Location | Note |
|---|---|---|---|---|---|---|---|---|---|
| B1 | drill_head / iris_envelope | all | F |  | 329401.0 | 10.521 | 0.000 | (0, 0, 1055) | ASSUMED envelope; stand-in iris_envelope: rule 5: iris (other developer): annulus iris.throat_open_radius to drill.inn |
| B2 | base_plate / receiver | all | C |  | 180955.7 | 9.231 | 0.000 | (0, -0, 66) | receiver nested in base_plate (plan_poly: no bore or pocket in the form) |
| B3 | base_plate / receiver_spigot | all | G | 0.1 | 180955.7 | 9.231 | 0.000 | (0, 0, 66) | receiver_spigot nested in base_plate (plan_poly: no bore or pocket in the form) |
| B4 | receiver / receiver_shoulder | all | F |  | 120637.2 | 6.667 | 0.000 | (0, -0, 76) | receiver nested in receiver_shoulder (place_round: no bore or pocket in the form) |
| B5 | arc_insert / iris_bevel | all | C |  | 73390.3 | 3.154 | 0.000 | (0, 0, 1193) | stand-in iris_bevel: rule 4: bevel gear as its revolved half-section with the tooth rim (top_end_hal |
| B6 | back_cap / ring | all | G | 10.0 | 68763.2 | 4.800 | 0.000 | (0, 0, 1091) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max |depth| on the drill axis (contain |
| B7 | nut_c / nut_housing_c | all | C |  | 41563.3 | 12.353 | 0.000 | (-0, -205, 1866) | nut_c nested in nut_housing_c (place_round: no bore or pocket in the form) |
| B8 | ring / ring_lobe_a | all | C |  | 29739.5 | 7.852 | 0.000 | (-212, -122, 1866) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max |depth| on the drill axis (contain |
| B9 | ring / ring_lobe_b | all | C |  | 29739.5 | 7.852 | 0.000 | (212, -122, 1866) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max |depth| on the drill axis (contain |
| B10 | ring / ring_lobe_c | all | C |  | 29739.5 | 7.852 | 0.000 | (0, 246, 1866) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max |depth| on the drill axis (contain |
| B11 | nut_housing_c / ring | all | C |  | 23561.9 | 8.108 | 0.000 | (-0, -205, 1866) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max |depth| on the drill axis (contain |
| B12 | drill_bevel / drill_flange | all | C |  | 18246.4 | 2.400 | 0.000 | (0, 0, 1171) | stand-in drill_bevel: rule 4: gear blank at its drawn footprint (tip diameter) |
| B13 | frame_upper_b / ring | all | G | 10.0 | 12547.0 | 6.396 | 0.000 | (218, 126, 1866) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max |depth| on the drill axis (contain |
| B14 | frame_upper_a / ring | all | G | 10.0 | 12547.0 | 6.396 | 0.000 | (-218, 126, 1091) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max |depth| on the drill axis (contain |
| B15 | frame_upper_c / ring | all | G | 10.0 | 12547.0 | 6.396 | 0.000 | (-0, -253, 1866) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max |depth| on the drill axis (contain |
| B16 | anchor_b / anchor_bearing_b | all | C |  | 8494.9 | 7.172 | 0.000 | (178, 103, 1050) | anchor_bearing_b nested in anchor_b (place_radial: no bore or pocket in the form) |
| B17 | anchor_bearing_c / anchor_c | all | C |  | 8494.9 | 7.172 | 0.000 | (-0, -205, 1050) | anchor_bearing_c nested in anchor_c (place_radial: no bore or pocket in the form) |
| B18 | anchor_a / anchor_bearing_a | all | C |  | 8494.9 | 7.172 | 0.000 | (-178, 102, 1050) | anchor_bearing_a nested in anchor_a (place_radial: no bore or pocket in the form) |
| B19 | drill_bush_out_c / support_box_c | all | C |  | 5566.0 | 5.622 | 0.000 | (0, 213, 1916) | drill_bush_out_c nested in support_box_c (place_radial: no bore or pocket in the form) |
| B20 | iris_bush_out_c / support_box_c | all | C |  | 5566.0 | 5.622 | 0.000 | (0, 213, 2008) | iris_bush_out_c nested in support_box_c (place_radial: no bore or pocket in the form) |
| B21 | drill_bush_in_c / support_box_c | all | C |  | 4840.0 | 5.238 | 0.000 | (0, 184, 1141) | drill_bush_in_c nested in support_box_c (place_radial: no bore or pocket in the form) |
| B22 | iris_bush_in_c / support_box_c | all | C |  | 4840.0 | 5.238 | 0.000 | (0, 184, 2008) | iris_bush_in_c nested in support_box_c (place_radial: no bore or pocket in the form) |
| B23 | nut_c / screw_c | all | C |  | 4618.1 | 5.676 | 0.000 | (-0, -205, 1866) | stand-in screw_c: rule 4: screw as a cylinder at its drawn footprint (major diameter) |
| B24 | guide_b / guide_bearing_b | all | C |  | 4247.4 | 4.952 | 0.000 | (178, 103, 1920) | guide_bearing_b nested in guide_b (place_round: no bore or pocket in the form) |
| B25 | guide_bearing_c / guide_c | all | C |  | 4247.4 | 4.952 | 0.000 | (-0, -205, 1920) | guide_bearing_c nested in guide_c (place_round: no bore or pocket in the form) |
| B26 | guide_a / guide_bearing_a | all | C |  | 4247.4 | 4.952 | 0.000 | (-178, 102, 1920) | guide_bearing_a nested in guide_a (place_round: no bore or pocket in the form) |
| B27 | coupling_sleeve_b / liftmotor_pilot_b | all | F |  | 3528.0 | 1.826 | 0.000 | (178, 103, 1000) | stand-in liftmotor_pilot_b: rule 4: lift motor as the liftmotor.body frame box at plan rot liftmotor |
| B28 | coupling_sleeve_a / liftmotor_pilot_a | all | F |  | 3528.0 | 1.826 | 0.000 | (-178, 102, 1000) | stand-in liftmotor_pilot_a: rule 4: lift motor as the liftmotor.body frame box at plan rot liftmotor |
| B29 | coupling_sleeve_c / liftmotor_pilot_c | all | F |  | 3528.0 | 1.826 | 0.000 | (-0, -205, 1000) | stand-in liftmotor_pilot_c: rule 4: lift motor as the liftmotor.body frame box at plan rot liftmotor |
| B30 | anchor_bearing_c / screw_c | all | C |  | 2463.0 | 4.870 | 0.000 | (-0, -205, 1050) | stand-in screw_c: rule 4: screw as a cylinder at its drawn footprint (major diameter) |
| B31 | anchor_bearing_a / screw_a | all | C |  | 2463.0 | 4.870 | 0.000 | (-178, 102, 1050) | stand-in screw_a: rule 4: screw as a cylinder at its drawn footprint (major diameter) |
| B32 | anchor_bearing_b / screw_b | all | C |  | 2463.0 | 4.870 | 0.000 | (178, 102, 1050) | stand-in screw_b: rule 4: screw as a cylinder at its drawn footprint (major diameter) |
| B33 | roller_b / stabilizer_ring | all | G | 3.0 | 2414.4 | 3.828 | 0.000 | (87, 50, 333) | stand-in stabilizer_ring: revolved section omits the roller pockets r 100 to 112 (cross-review 2: no |
| B34 | roller_a / stabilizer_ring | all | G | 3.0 | 2414.4 | 3.828 | 0.000 | (-87, 50, 1108) | stand-in stabilizer_ring: revolved section omits the roller pockets r 100 to 112 (cross-review 2: no |
| B35 | roller_c / stabilizer_ring | all | G | 3.0 | 2414.4 | 3.828 | 0.000 | (-0, -104, 1108) | stand-in stabilizer_ring: revolved section omits the roller pockets r 100 to 112 (cross-review 2: no |
| B36 | drill_bush_in_c / drill_stub_c | all | C |  | 1656.0 | 3.943 | 0.000 | (0, 183, 1916) | drill_stub_c nested in drill_bush_in_c (place_radial: no bore or pocket in the form) |
| B37 | iris_bush_in_c / iris_stub_c | all | C |  | 1656.0 | 3.943 | 0.000 | (0, 183, 2008) | iris_stub_c nested in iris_bush_in_c (place_radial: no bore or pocket in the form) |
| B38 | drill_bush_out_c / drill_stub_c | all | C |  | 1656.0 | 3.943 | 0.000 | (0, 213, 1916) | drill_stub_c nested in drill_bush_out_c (place_radial: no bore or pocket in the form) |
| B39 | iris_bush_out_c / iris_stub_c | all | C |  | 1656.0 | 3.943 | 0.000 | (0, 213, 2008) | iris_stub_c nested in iris_bush_out_c (place_radial: no bore or pocket in the form) |
| B40 | anchor_a / anchor_locknut_a | all | F |  | 1526.8 | 3.600 | 0.000 | (-178, 102, 1040) | anchor_locknut_a nested in anchor_a (place_radial: no bore or pocket in the form) |
| B41 | anchor_b / anchor_locknut_b | all | F |  | 1526.8 | 3.600 | 0.000 | (178, 103, 1040) | anchor_locknut_b nested in anchor_b (place_radial: no bore or pocket in the form) |
| B42 | anchor_c / anchor_locknut_c | all | F |  | 1526.8 | 3.600 | 0.000 | (-0, -205, 1040) | anchor_locknut_c nested in anchor_c (place_radial: no bore or pocket in the form) |
| B43 | drill_coupling_c / drill_stub_c | all | C |  | 1440.0 | 3.750 | 0.000 | (0, 226, 1916) | drill_stub_c nested in drill_coupling_c (place_radial: no bore or pocket in the form) |
| B44 | iris_coupling_c / iris_stub_c | all | C |  | 1440.0 | 3.750 | 0.000 | (0, 226, 2008) | iris_stub_c nested in iris_coupling_c (place_radial: no bore or pocket in the form) |
| B45 | guide_bearing_c / screw_c | all | C |  | 1231.5 | 3.733 | 0.000 | (-0, -205, 1920) | stand-in screw_c: rule 4: screw as a cylinder at its drawn footprint (major diameter) |
| B46 | guide_bearing_a / screw_a | all | C |  | 1231.5 | 3.733 | 0.000 | (-178, 102, 1920) | stand-in screw_a: rule 4: screw as a cylinder at its drawn footprint (major diameter) |
| B47 | guide_bearing_b / screw_b | all | C |  | 1231.5 | 3.733 | 0.000 | (178, 102, 1920) | stand-in screw_b: rule 4: screw as a cylinder at its drawn footprint (major diameter) |
| B48 | drill_stub_c / pinion_c | all | C |  | 1224.1 | 0.708 | 0.000 | (0, 158, 1141) | stand-in pinion_c: rule 4: pinion trapezoid (pinion_c vertices, s6) revolved about the radial axis |
| B49 | iris_pinion_c / iris_stub_c | all | C |  | 1224.1 | 0.708 | 0.000 | (0, 158, 2008) | stand-in iris_pinion_c: rule 4: pinion trapezoid (iris_pinion_c vertices, s3) revolved about the rad |
| B50 | anchor_locknut_b / screw_b | all | C |  | 923.6 | 3.231 | 0.000 | (178, 102, 1040) | stand-in screw_b: rule 4: screw as a cylinder at its drawn footprint (major diameter) |
| B51 | anchor_locknut_c / screw_c | all | C |  | 923.6 | 3.231 | 0.000 | (-0, -205, 1040) | stand-in screw_c: rule 4: screw as a cylinder at its drawn footprint (major diameter) |
| B52 | anchor_locknut_a / screw_a | all | C |  | 923.6 | 3.231 | 0.000 | (-178, 102, 1040) | stand-in screw_a: rule 4: screw as a cylinder at its drawn footprint (major diameter) |
| B53 | drill_coupling_c / motor_shaft_c | all | C |  | 896.0 | 3.111 | 0.000 | (0, 244, 1916) | motor_shaft_c nested in drill_coupling_c (place_radial: no bore or pocket in the form) |
| B54 | drill_bevel / rod | all | F |  | 527.8 | 2.897 | 0.000 | (0, 0, 1943) | stand-in drill_bevel: rule 4: gear blank at its drawn footprint (tip diameter) |
| B55 | iris_coupling_c / motor17_shaft_c | all | C |  | 350.0 | 2.121 | 0.000 | (0, 244, 2008) | motor17_shaft_c nested in iris_coupling_c (place_radial: no bore or pocket in the form) |
| B56 | carriage_b / ring | all | F |  | 292.4 | 1.209 | 0.000 | (244, 92, 1866) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max |depth| on the drill axis (contain |
| B57 | carriage_a / ring | all | F |  | 292.4 | 1.209 | 0.000 | (-244, 92, 1866) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max |depth| on the drill axis (contain |
| B58 | carriage_c / ring | all | F |  | 292.4 | 1.209 | 0.000 | (43, -258, 1866) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max |depth| on the drill axis (contain |
| B59 | roller_stud_c / stabilizer_ring | all | F |  | 222.6 | 1.051 | 0.000 | (-0, -101, 335) | stand-in stabilizer_ring: revolved section omits the roller pockets r 100 to 112 (cross-review 2: no |
| B60 | rail_a / ring | all | G | 10.0 | 0.0 | 0.000 | 6.183 | (-243, 106, 1872) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max |depth| on the drill axis (contain |
| B61 | rail_b / ring | all | G | 10.0 | 0.0 | 0.000 | 6.183 | (243, 106, 1872) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max |depth| on the drill axis (contain |
| B62 | rail_c / ring | all | G | 10.0 | 0.0 | 0.000 | 6.183 | (30, -263, 1872) | stand-in ring: rule 2 (d): depth-only row, cylinder of radius max |depth| on the drill axis (contain |
| B63 | receiver / wingnut | all | C |  | 0.0 | 0.000 | 0.000 | (-73, 3, 158) | common raised: Null shape at every pose; this C pair is unchecked. |

## ASSUMED envelopes (rule 5, other developer)

Engineer stand-ins with no source; their pairs carry the build_artefact tag.

| Envelope | Status | Keys | Extent |
|---|---|---|---|
| iris_envelope | ASSUMED | iris.throat_open_radius, drill.inner_barrel_id, drill.head_length (tip, head_top) | rule 5: iris (other developer): annulus iris.throat_open_radius to drill.inner_barrel_id / 2 over the head band tip to head_top |
| spider_joint_envelope | ASSUMED | drill.inner_barrel_id, drill.length (drill_top), drill.barrel_socket_floor_above_tip | rule 5: spider-to-inner-barrel joint (other developer): disc r drill.inner_barrel_id / 2 from drill_top to the barrel socket floor |

## N table (declared non-contact overlaps, for review; not findings)

| Pair | Poses | Volume | t | dist | Location | Views |
|---|---|---|---|---|---|---|
| core_750 / drill_head | capture_end | 549778.7 | 29.167 | 0.000 | (0, 0, 280) | s1:N, s3:N |
| back_cap / drill_bevel | all | 458119.6 | 9.600 | 0.000 | (0, 0, 1818) | s2:N |
| hood_23c / motor23_c | all | 248659.8 | 20.780 | 0.000 | (0, 296, 1916) | s2:N, s6:N |
| hanger_90_150 / hanger_90_30 | all | 117790.2 | 14.284 | 0.000 | (0, 219, 1664) | s1:N, s2:N, s6:N |
| hanger_210_150 / hanger_210_270 | all | 117790.2 | 14.284 | 0.000 | (-185, -105, 1664) | s1:N, s6:N |
| hanger_330_270 / hanger_330_30 | all | 117790.2 | 14.284 | 0.000 | (185, -105, 1664) | s1:N, s6:N |
| hanger_210_150 / hanger_90_150 | all | 71786.4 | 13.281 | 0.000 | (-118, 69, 404) | s1:N, s6:N |
| hanger_330_30 / hanger_90_30 | all | 71447.4 | 13.259 | 0.000 | (118, 69, 1054) | s1:N, s6:N |
| coupling_sleeve_b / liftmotor_shaft_b | all | 42336.0 | 11.200 | 0.000 | (178, 103, 1012) | s3:N |
| coupling_sleeve_a / liftmotor_shaft_a | all | 42336.0 | 11.200 | 0.000 | (-178, 102, 1012) | s3:N |
| coupling_sleeve_c / liftmotor_shaft_c | all | 42336.0 | 11.200 | 0.000 | (-0, -205, 1012) | s3:N |
| nut_a / nut_housing_a | all | 41563.3 | 12.353 | 0.000 | (-178, 102, 1866) | s1:N, s2:N |
| nut_b / nut_housing_b | all | 41563.3 | 12.353 | 0.000 | (178, 102, 1866) | s1:N, s2:N |
| nut_housing_a / ring | all | 23561.9 | 8.108 | 0.000 | (-178, 102, 1866) | s1:N, s2:N, s6:N |
| nut_housing_b / ring | all | 23561.9 | 8.108 | 0.000 | (178, 102, 1866) | s1:N, s2:N, s6:N |
| drill_coupling_c / support_box_c | all | 18750.0 | 8.824 | 0.000 | (0, 236, 1916) | s6:N |
| iris_coupling_c / support_box_c | all | 18750.0 | 8.824 | 0.000 | (0, 236, 2008) | s6:N |
| nut_c / ring | all | 16625.3 | 7.636 | 0.000 | (-0, -205, 1866) | s2:N, s3:F |
| nut_a / ring | all | 16625.3 | 7.636 | 0.000 | (-178, 102, 1866) | s1:N, s2:N |
| nut_b / ring | all | 16625.3 | 7.636 | 0.000 | (178, 102, 1866) | s1:N, s2:N |
| frame_upper_b / loadcell_clamp_low_b | all | 13056.0 | 6.528 | 0.000 | (228, 130, 897) | s1:N, s2:N |
| frame_upper_b / loadcell_clamp_b | all | 13056.0 | 6.528 | 0.000 | (228, 130, 957) | s1:N, s2:N |
| frame_upper_a / loadcell_clamp_a | all | 13056.0 | 6.528 | 0.000 | (-228, 130, 956) | s1:N, s2:N |
| frame_upper_c / loadcell_clamp_low_c | all | 13056.0 | 6.528 | 0.000 | (-0, -262, 896) | s2:N |
| frame_upper_a / loadcell_clamp_low_a | all | 13056.0 | 6.528 | 0.000 | (-228, 130, 896) | s1:N, s2:N |
| frame_upper_c / loadcell_clamp_c | all | 13056.0 | 6.528 | 0.000 | (-0, -262, 956) | s2:N |
| carriage_c / rail_c | all | 9854.7 | 5.669 | 0.000 | (40, -274, 1866) | s2:N, s6:N |
| carriage_a / rail_a | all | 9854.7 | 5.669 | 0.000 | (-257, 103, 1091) | s1:N, s2:N, s6:N |
| carriage_b / rail_b | all | 9854.7 | 5.669 | 0.000 | (257, 103, 1866) | s1:N, s2:N, s6:N |
| drill_stub_c / support_box_c | all | 7488.0 | 5.379 | 0.000 | (0, 205, 1916) | s6:N |
| iris_stub_c / support_box_c | all | 7488.0 | 5.379 | 0.000 | (0, 205, 2008) | s6:N |
| coupling_b / coupling_sleeve_b | all | 5670.6 | 6.441 | 0.000 | (178, 103, 1024) | s3:N |
| coupling_c / coupling_sleeve_c | all | 5670.6 | 6.441 | 0.000 | (-0, -205, 1024) | s3:N |
| coupling_a / coupling_sleeve_a | all | 5670.6 | 6.441 | 0.000 | (-178, 102, 1024) | s3:N |
| ring / ring_ear_b | all | 5621.5 | 5.193 | 0.000 | (234, 62, 1866) | s1:N, s2:N, s6:N |
| ring / ring_ear_c | all | 5621.5 | 5.193 | 0.000 | (64, -235, 1866) | s2:N, s6:N |
| ring / ring_ear_a | all | 5621.5 | 5.193 | 0.000 | (-234, 62, 1866) | s1:N, s2:N, s6:N |
| park_pin / park_pin_block | all | 5120.0 | 5.714 | 0.000 | (-230, 190, 1840) | s1:N, s2:N, s6:N |
| park_pin / park_pin_lug | load, park, top_stop | 5120.0 | 5.714 | 0.000 | (-204, 175, 1840) | s1:N, s2:N, s6:N |
| anchor_a / screw_a | all | 4618.1 | 5.676 | 0.000 | (-178, 102, 1050) | s1:N, s2:N, s3:N, s6:N |
| anchor_b / screw_b | all | 4618.1 | 5.676 | 0.000 | (178, 102, 1050) | s1:N, s2:N, s3:N, s6:N |
| guide_a / screw_a | all | 4618.1 | 5.676 | 0.000 | (-178, 102, 1920) | s1:N, s2:N |
| guide_b / screw_b | all | 4618.1 | 5.676 | 0.000 | (178, 102, 1920) | s1:N, s2:N |
| nut_a / screw_a | all | 4618.1 | 5.676 | 0.000 | (-178, 102, 1866) | s1:N, s2:N |
| nut_b / screw_b | all | 4618.1 | 5.676 | 0.000 | (178, 102, 1866) | s1:N, s2:N |
| nut_housing_a / screw_a | all | 4618.1 | 5.676 | 0.000 | (-178, 102, 1866) | s1:N, s2:N, s3:N, s6:N |
| nut_housing_b / screw_b | all | 4618.1 | 5.676 | 0.000 | (178, 102, 1866) | s1:N, s2:N, s3:N, s6:N |
| anchor_c / screw_c | all | 4618.1 | 5.676 | 0.000 | (-0, -205, 1050) | s2:N, s3:F, s3:inset_plan:N, s6:N |
| guide_c / screw_c | all | 4618.1 | 5.676 | 0.000 | (-0, -205, 1920) | s2:N, s3:F, s6:F |
| nut_housing_c / screw_c | all | 4618.1 | 5.676 | 0.000 | (-0, -205, 1866) | s2:N, s3:F, s3:inset_plan:N, s6:N |
| roller_c / roller_stud_c | all | 3969.4 | 5.660 | 0.000 | (-0, -92, 1108) | s6:N |
| liftmotor_pilot_b / liftmotor_shaft_b | all | 3528.0 | 1.826 | 0.000 | (178, 103, 1000) | s3:N |
| liftmotor_pilot_c / liftmotor_shaft_c | all | 3528.0 | 1.826 | 0.000 | (-0, -205, 1000) | s3:N |
| liftmotor_pilot_a / liftmotor_shaft_a | all | 3528.0 | 1.826 | 0.000 | (-178, 102, 1000) | s3:N |
| screw_a / stop_sleeve_a | all | 2949.5 | 5.127 | 0.000 | (-178, 102, 1896) | s1:N, s2:N |
| screw_b / stop_sleeve_b | all | 2949.5 | 5.127 | 0.000 | (178, 102, 1896) | s1:N, s2:N |
| screw_c / stop_sleeve_c | all | 2949.5 | 5.127 | 0.000 | (-0, -205, 1896) | s2:N, s3:F, s6:F |
| coupling_b / liftmotor_shaft_b | all | 2835.3 | 4.872 | 0.000 | (178, 103, 1018) | s3:N |
| coupling_c / liftmotor_shaft_c | all | 2835.3 | 4.872 | 0.000 | (-0, -205, 1018) | s3:N |
| roller_carrier_c / roller_stud_c | all | 2835.3 | 4.872 | 0.000 | (-0, -92, 998) | s6:N |
| coupling_a / liftmotor_shaft_a | all | 2835.3 | 4.872 | 0.000 | (-178, 102, 1018) | s3:N |
| loadcell_clamp_low_b / loadcell_seat_leg_b | all | 2355.2 | 4.135 | 0.000 | (246, 97, 897) | s1:N, s2:N |
| loadcell_clamp_low_c / loadcell_seat_leg_c | all | 2355.2 | 4.135 | 0.000 | (-39, -262, 896) | s2:N |
| loadcell_clamp_low_a / loadcell_seat_leg_a | all | 2355.2 | 4.135 | 0.000 | (-246, 97, 896) | s1:N, s2:N |
| loadcell_clamp_b / loadcell_seat_b | all | 1913.6 | 3.902 | 0.000 | (246, 97, 958) | s1:N, s2:N |
| loadcell_clamp_a / loadcell_seat_a | all | 1913.6 | 3.902 | 0.000 | (-246, 97, 958) | s1:N, s2:N |
| loadcell_clamp_c / loadcell_seat_c | all | 1913.6 | 3.902 | 0.000 | (-39, -262, 958) | s2:N |
| ring / screw_a | all | 1847.3 | 4.421 | 0.000 | (-178, 102, 1866) | s1:N, s2:N, s6:N |
| ring / screw_b | all | 1847.3 | 4.421 | 0.000 | (178, 102, 1866) | s1:N, s2:N, s6:N |
| ring / screw_c | all | 1847.3 | 4.421 | 0.000 | (-0, -205, 1866) | s2:N, s3:F, s6:N |
| motor_shaft_b / support_box_b | all | 1344.0 | 3.360 | 0.000 | (214, -124, 1916) | s1:N, s2:N |
| motor_shaft_a / support_box_a | all | 1344.0 | 3.360 | 0.000 | (-214, -124, 1916) | s1:N, s2:N |
| motor_shaft_c / support_box_c | all | 1344.0 | 3.360 | 0.000 | (0, 247, 1916) | s2:N, s3:N, s6:N |
| coupling_sleeve_c / screw_end_c | all | 552.9 | 2.933 | 0.000 | (-0, -205, 1030) | s3:N |
| coupling_sleeve_b / screw_end_b | all | 552.9 | 2.933 | 0.000 | (178, 103, 1030) | s3:N |
| coupling_sleeve_a / screw_end_a | all | 552.9 | 2.933 | 0.000 | (-178, 102, 1030) | s3:N |
| motor17_shaft_c / support_box_c | all | 525.0 | 2.234 | 0.000 | (0, 247, 2008) | s6:N |
| coupling_c / screw_end_c | all | 452.4 | 2.769 | 0.000 | (-0, -205, 1029) | s3:N |
| coupling_b / screw_end_b | all | 452.4 | 2.769 | 0.000 | (178, 103, 1029) | s3:N |
| coupling_a / screw_end_a | all | 452.4 | 2.769 | 0.000 | (-178, 102, 1029) | s3:N |
| loadcell_clamp_b / loadcell_seat_leg_b | all | 441.6 | 1.951 | 0.000 | (246, 97, 950) | s1:N, s2:N |
| loadcell_clamp_a / loadcell_seat_leg_a | all | 441.6 | 1.951 | 0.000 | (-246, 97, 950) | s1:N, s2:N |
| loadcell_clamp_c / loadcell_seat_leg_c | all | 441.6 | 1.951 | 0.000 | (-39, -262, 950) | s2:N |
| anchor_locknut_c / coupling_sleeve_c | all | 0.0 | 0.000 | 1.000 | (9, -205, 1036) | s3:N |
| anchor_locknut_a / coupling_sleeve_a | all | 0.0 | 0.000 | 1.000 | (-182, 95, 1036) | s3:N |
| anchor_locknut_b / coupling_sleeve_b | all | 0.0 | 0.000 | 1.000 | (173, 110, 1036) | s3:N |
| back_cap / hanger_90_150 | all | 0.0 | 0.000 | 81.138 | (-8, 157, 1811) | s2:N |
| back_cap / hanger_90_30 | all | 0.0 | 0.000 | 81.138 | (8, 157, 1811) | s2:N |
| back_cap / rod | all | 0.0 | 0.000 | 2.000 | (5, -0, 1948) | s6:N |
| collar / core_750 | load, start, capture_end | 0.0 | 0.000 | 5.000 | (52, -0, 214) | s1:N |
| core_750 / holder | load, start, capture_end | 0.0 | 0.000 | 5.000 | (52, -0, 214) | s1:N |
| core_750 / receiver | load, start, capture_end | 0.0 | 0.000 | 17.290 | (59, 0, 188) | s1:N |
| core_750 / wingnut | load, start, capture_end | 0.0 | 0.000 | 18.040 | (59, -0, 213) | s1:N |
| drill_flange / rod | all | 0.0 | 0.000 | 2.000 | (5, -0, 1960) | s6:N |
| drill_tube / stabilizer_ring | all | 0.0 | 0.000 | 23.800 | (88, 0, 1098) | s1:N, s2:N, s3:F, s6:G |
| hanger_210_270 / hanger_330_270 | all | 0.0 | 0.000 | 0.000 | (25, -140, 1138) | s1:N, s6:N |
| iris_pinion_a / support_box_a | all | 0.0 | 0.000 | 1.500 | (-154, -89, 2023) | s1:N, s2:N, s6:N |
| iris_pinion_b / support_box_b | all | 0.0 | 0.000 | 1.500 | (154, -89, 2023) | s1:N, s2:N, s6:N |
| iris_pinion_c / support_box_c | all | 0.0 | 0.000 | 1.500 | (0, 178, 2014) | s2:N, s3:N, s6:N |
| pinion_a / support_box_a | all | 0.0 | 0.000 | 1.500 | (-154, -89, 1931) | s1:N, s2:N, s6:N |
| pinion_b / support_box_b | all | 0.0 | 0.000 | 1.500 | (154, -89, 1931) | s1:N, s2:N, s6:N |
| pinion_c / support_box_c | all | 0.0 | 0.000 | 1.500 | (0, 178, 1922) | s2:N, s3:N, s6:N |
| roller_a / roller_carrier_a | all | 0.0 | 0.000 | 3.000 | (-65, 52, 1117) | s6:N |
| roller_b / roller_carrier_b | all | 0.0 | 0.000 | 3.000 | (96, 46, 1117) | s6:N |
| roller_c / roller_carrier_c | all | 0.0 | 0.000 | 3.000 | (16, -92, 1117) | s6:N |
| collet / core_750 | start, capture_end | 0.0 | 0.000 | 0.000 | (-44, -17, 102) | s1:N |
| core_750 / drill_tube | capture_end | 0.0 | 0.000 | 23.025 | (62, -0, 852) | s1:N, s3:N |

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
| holder | step7_z_max | all | 213.84 | 219.84 | +6.000 |
| receiver | step7_x_max | all | 100.00 | 80.00 | -20.000 |
| receiver | step7_x_min | all | -100.00 | -80.00 | +20.000 |
| receiver | step7_y_max | all | 100.00 | 80.00 | -20.000 |
| receiver | step7_y_min | all | -100.00 | -80.00 | +20.000 |
| receiver | step7_z_min | all | 72.00 | 60.00 | -12.000 |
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
| base_frame / base_plate | C | s1:C, s2:C, s3:F | all | ok |  | 0.000 |
| coupling_sleeve_a / liftmotor_a | C | s1:C, s3:N | all | ok |  | 0.000 |
| coupling_sleeve_b / liftmotor_b | C | s1:C, s3:N | all | ok |  | 0.000 |
| drill_bevel / drill_flange | C | s1:C, s2:N, s3:C, s6:C | all | finding | build_artefact | 0.000 |
| drill_bush_in_c / drill_stub_c | C | s6:C, s6:N | all | finding | build_artefact | 0.000 |
| drill_bush_out_c / drill_stub_c | C | s6:C, s6:N | all | finding | build_artefact | 0.000 |
| drill_coupling_c / drill_stub_c | C | s6:C, s6:N | all | finding | build_artefact | 0.000 |
| drill_coupling_c / motor_shaft_c | C | s6:C, s6:N | all | finding | build_artefact | 0.000 |
| drill_stub_c / pinion_c | C | s6:C, s6:N | all | finding | build_artefact | 0.000 |
| drill_tube / stabilizer_ring | N | s1:N, s2:N, s3:F, s6:G | all | n_table |  | 23.800 |
| gear_guard_2 / ring | C | s1:F, s2:C, s3:C, s6:C | all | ok |  | 0.000 |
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
