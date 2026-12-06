# Step 12.2 clash report: 3D sketch assembly (S1 r16, S2 r16, S3 r14, S4 r8, S6 r7)

Build: HEAD `e2ce880352bf`, FreeCAD 1.1.4, poses load, start, capture_end, park, top_stop. Solids per pose: load 191, start 191, capture_end 192, park 191, top_stop 191. Pairs: 3757 boolean pairs over the five poses (bounding boxes within max(10, g_min) mm), 87159 separated by the prefilter. Findings: 498 pose rows, 106 distinct pair/class/tag rows; 0 pose rows are boolean errors. N table: 517 pose rows. Inputs and their SHA-256 are in `not_modelled.md`.

Rules: class from the spec neighbours over every view at the pose (C if any view says C; M where an N view's source names a mesh; N; G with the largest g_min; else F; undeclared pairs F). Overlap is V > 1 mm3 and t = 2V/A > 0.05 mm (common with fuzzy 0.05). F and G overlap is a finding; G also when distToShape < g_min - 0.05; C when overlapping or open by more than 0.05; M re-runs S2-3 on the 3D pinion back face (pitch radius to gear.pitch_diameter / 2 within 0.05). Tag build_artefact: either solid carries a rule 2 (d), rule 4 or rule 5 stand-in (depth cylinder, gear blank, screw cylinder, lift-motor box, revolved pinion, ASSUMED envelope), the boolean failed, or one solid's box lies inside the other's across two of the three axes, an overlap only (a part in a bore, pocket or seat the outer form does not cut: round and radial footprints are full discs and boxes, plan_poly rows carry no holes); geometry otherwise. Base parts are the Step 7 models (receiver, holder, wing nut, collet 100) translated in z only onto their S1 r16 row bottoms.

## Finding counts (distinct rows)

| Tag | C | M | N | G | F |
|---|---|---|---|---|---|
| build_artefact | 52 | 0 | 0 | 12 | 34 |
| geometry | 2 | 0 | 0 | 2 | 4 |

## Findings

Volume (mm3), penetration t (mm), dist (mm) and location (x, y, z in z_S) at the pose of largest volume.

| Pair | Poses | Class | g_min | Volume | t | dist | Location | Tag | Note |
|---|---|---|---|---|---|---|---|---|---|
| back_cap / hanger_330_30 | all | F |  | 3803.7 | 2.075 | 0.000 | (108, 42, 1840) | geometry |  |
| back_cap / hanger_210_270 | all | F |  | 3803.7 | 2.075 | 0.000 | (-18, -115, 1840) | geometry |  |
| back_cap / hanger_330_270 | all | F |  | 3803.7 | 2.075 | 0.000 | (18, -115, 1840) | geometry |  |
| back_cap / hanger_210_150 | all | F |  | 3803.7 | 2.075 | 0.000 | (-108, 42, 1840) | geometry |  |
| back_cap / drill_tube | all | C |  | 0.0 | 0.000 | 0.100 | (76, 0, 1820) | geometry | C pair open |
| nut_housing_c / stop_sleeve_c | park | C |  | 0.0 | 0.000 | 5.000 | (25, -205, 1884) | geometry | for cross-review (possible rule 6 neighbour carry-over); C pair open |
| nut_housing_a / stop_sleeve_a | top_stop | G | 5.0 | 0.0 | 0.000 | 0.000 | (-153, 102, 1886) | geometry | for cross-review (possible rule 6 neighbour carry-over);  |
| nut_housing_b / stop_sleeve_b | top_stop | G | 5.0 | 0.0 | 0.000 | 0.000 | (203, 102, 1886) | geometry | for cross-review (possible rule 6 neighbour carry-over);  |
| carrier / core_750 | capture_end | F |  | 1256637.1 | 38.095 | 0.000 | (0, 0, 182) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| core_100 / core_750 | capture_end | F |  | 785398.2 | 33.333 | 0.000 | (0, 0, 312) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| drill_head / iris_envelope | all | F |  | 329401.0 | 10.521 | 0.000 | (0, 0, 1055) | build_artefact | ASSUMED envelope; stand-in (rule 2 (d), 4 or 5) |
| drill_flange / flange_bolts | all | C |  | 216421.6 | 10.244 | 0.000 | (0, 0, 1954) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| flange_bolts / race | all | F |  | 197271.2 | 9.510 | 0.000 | (0, 0, 1961) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| drill_bevel / flange_bolts | all | F |  | 181482.3 | 8.837 | 0.000 | (0, 0, 1943) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| base_plate / receiver_spigot | all | G | 0.1 | 180955.7 | 9.231 | 0.000 | (0, 0, 66) | build_artefact | nested in plan: bore or pocket not in the outer form |
| back_cap / flange_bolts | all | C |  | 180351.3 | 8.750 | 0.000 | (0, 0, 1943) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| drill_flange / v_insert | all | C |  | 126896.8 | 4.102 | 0.000 | (0, 0, 1831) | build_artefact | nested in plan: bore or pocket not in the outer form |
| receiver / receiver_shoulder | all | F |  | 120637.2 | 6.667 | 0.000 | (0, -0, 76) | build_artefact | nested in plan: bore or pocket not in the outer form |
| arc_insert / iris_bevel | all | C |  | 73390.3 | 3.154 | 0.000 | (0, 0, 1193) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| back_cap / ring | all | G | 10.0 | 68763.2 | 4.800 | 0.000 | (0, 0, 1091) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| collet / receiver | all | C |  | 51753.5 | 4.271 | 0.000 | (0, 0, 106) | build_artefact | nested in plan: bore or pocket not in the outer form |
| collar / holder | all | C |  | 51607.8 | 4.558 | 0.000 | (0, 0, 217) | build_artefact | nested in plan: bore or pocket not in the outer form |
| nut_c / nut_housing_c | all | C |  | 41563.3 | 12.353 | 0.000 | (-0, -205, 1866) | build_artefact | nested in plan: bore or pocket not in the outer form |
| ring / ring_lobe_a | all | C |  | 29739.5 | 7.852 | 0.000 | (-212, -122, 1866) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| ring / ring_lobe_b | all | C |  | 29739.5 | 7.852 | 0.000 | (212, -122, 1866) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| ring / ring_lobe_c | all | C |  | 29739.5 | 7.852 | 0.000 | (0, 246, 1866) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| race / v_insert | all | C |  | 28481.6 | 1.779 | 0.000 | (0, 0, 1183) | build_artefact | nested in plan: bore or pocket not in the outer form |
| carrier / receiver | all | F |  | 28360.3 | 4.988 | 0.000 | (0, 0, 107) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| nut_housing_c / ring | all | C |  | 23561.9 | 8.108 | 0.000 | (-0, -205, 1866) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| nut_housing_b / nut_screws_b | all | C |  | 22167.1 | 9.081 | 0.000 | (178, 103, 1873) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| nut_b / nut_screws_b | all | F |  | 22167.1 | 9.081 | 0.000 | (178, 103, 1873) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| nut_c / nut_screws_c | all | F |  | 22167.1 | 9.081 | 0.000 | (-0, -205, 1873) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| nut_housing_c / nut_screws_c | all | C |  | 22167.1 | 9.081 | 0.000 | (-0, -205, 1873) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| nut_a / nut_screws_a | all | F |  | 22167.1 | 9.081 | 0.000 | (-178, 102, 1873) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| nut_housing_a / nut_screws_a | all | C |  | 22167.1 | 9.081 | 0.000 | (-178, 102, 1873) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| arc_insert / race | all | C |  | 21424.2 | 1.199 | 0.000 | (0, 0, 1971) | build_artefact | nested in plan: bore or pocket not in the outer form |
| drill_bevel / drill_flange | all | C |  | 18246.4 | 2.400 | 0.000 | (0, 0, 1171) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| holder / receiver | all | G | 0.2 | 12973.9 | 1.913 | 0.000 | (0, 0, 155) | build_artefact | nested in plan: bore or pocket not in the outer form |
| frame_upper_b / ring | all | G | 10.0 | 12547.0 | 6.396 | 0.000 | (218, 126, 1866) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| frame_upper_a / ring | all | G | 10.0 | 12547.0 | 6.396 | 0.000 | (-218, 126, 1091) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| frame_upper_c / ring | all | G | 10.0 | 12547.0 | 6.396 | 0.000 | (-0, -253, 1866) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| nut_screws_b / ring | all | F |  | 9698.1 | 5.250 | 0.000 | (178, 103, 1869) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| nut_screws_c / ring | all | F |  | 9698.1 | 5.250 | 0.000 | (-0, -205, 1869) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| nut_screws_a / ring | all | F |  | 9698.1 | 5.250 | 0.000 | (-178, 102, 1869) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| anchor_b / anchor_bearing_b | all | C |  | 8494.9 | 7.172 | 0.000 | (178, 103, 1050) | build_artefact | nested in plan: bore or pocket not in the outer form |
| anchor_bearing_c / anchor_c | all | C |  | 8494.9 | 7.172 | 0.000 | (-0, -205, 1050) | build_artefact | nested in plan: bore or pocket not in the outer form |
| anchor_a / anchor_bearing_a | all | C |  | 8494.9 | 7.172 | 0.000 | (-178, 102, 1050) | build_artefact | nested in plan: bore or pocket not in the outer form |
| nut_screws_b / stop_sleeve_b | top_stop | F |  | 6303.8 | 3.740 | 0.000 | (178, 103, 1889) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| nut_screws_c / stop_sleeve_c | top_stop | F |  | 6303.8 | 3.740 | 0.000 | (-0, -205, 1889) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| nut_screws_a / stop_sleeve_a | top_stop | F |  | 6303.8 | 3.740 | 0.000 | (-178, 102, 1889) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| drill_bush_out_c / support_box_c | all | C |  | 5566.0 | 5.622 | 0.000 | (0, 213, 1916) | build_artefact | nested in plan: bore or pocket not in the outer form |
| iris_bush_out_c / support_box_c | all | C |  | 5566.0 | 5.622 | 0.000 | (0, 213, 2008) | build_artefact | nested in plan: bore or pocket not in the outer form |
| drill_bush_in_c / support_box_c | all | C |  | 4840.0 | 5.238 | 0.000 | (0, 184, 1141) | build_artefact | nested in plan: bore or pocket not in the outer form |
| iris_bush_in_c / support_box_c | all | C |  | 4840.0 | 5.238 | 0.000 | (0, 184, 2008) | build_artefact | nested in plan: bore or pocket not in the outer form |
| nut_c / screw_c | all | C |  | 4618.1 | 5.676 | 0.000 | (-0, -205, 1866) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| guide_b / guide_bearing_b | all | C |  | 4247.4 | 4.952 | 0.000 | (178, 103, 1920) | build_artefact | nested in plan: bore or pocket not in the outer form |
| guide_bearing_c / guide_c | all | C |  | 4247.4 | 4.952 | 0.000 | (-0, -205, 1920) | build_artefact | nested in plan: bore or pocket not in the outer form |
| guide_a / guide_bearing_a | all | C |  | 4247.4 | 4.952 | 0.000 | (-178, 102, 1920) | build_artefact | nested in plan: bore or pocket not in the outer form |
| collet / holder | all | C |  | 3868.1 | 0.472 | 0.000 | (0, 0, 121) | build_artefact | nested in plan: bore or pocket not in the outer form |
| coupling_sleeve_b / liftmotor_pilot_b | all | F |  | 3528.0 | 1.826 | 0.000 | (178, 103, 1000) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| coupling_sleeve_a / liftmotor_pilot_a | all | F |  | 3528.0 | 1.826 | 0.000 | (-178, 102, 1000) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| coupling_sleeve_c / liftmotor_pilot_c | all | F |  | 3528.0 | 1.826 | 0.000 | (-0, -205, 1000) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| nut_screws_b / screw_b | all | F |  | 3163.4 | 5.221 | 0.000 | (178, 102, 1876) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| nut_screws_a / screw_a | all | F |  | 3163.4 | 5.221 | 0.000 | (-178, 102, 1876) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| nut_screws_c / screw_c | all | F |  | 3163.4 | 5.221 | 0.000 | (-0, -205, 1876) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| iris_flange / race | all | F |  | 2573.8 | 2.890 | 0.000 | (0, 0, 1966) | build_artefact | nested in plan: bore or pocket not in the outer form |
| anchor_bearing_c / screw_c | all | C |  | 2463.0 | 4.870 | 0.000 | (-0, -205, 1050) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| anchor_bearing_a / screw_a | all | C |  | 2463.0 | 4.870 | 0.000 | (-178, 102, 1050) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| anchor_bearing_b / screw_b | all | C |  | 2463.0 | 4.870 | 0.000 | (178, 102, 1050) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| roller_b / stabilizer_ring | all | G | 3.0 | 2414.4 | 3.828 | 0.000 | (87, 50, 333) | build_artefact | nested in plan: bore or pocket not in the outer form |
| roller_a / stabilizer_ring | all | G | 3.0 | 2414.4 | 3.828 | 0.000 | (-87, 50, 1108) | build_artefact | nested in plan: bore or pocket not in the outer form |
| roller_c / stabilizer_ring | all | G | 3.0 | 2414.4 | 3.828 | 0.000 | (-0, -104, 1108) | build_artefact | nested in plan: bore or pocket not in the outer form |
| core_seat / receiver | all | C |  | 2309.1 | 1.364 | 0.000 | (0, 0, 101) | build_artefact | nested in plan: bore or pocket not in the outer form |
| collet / core_seat | all | C |  | 1877.8 | 1.220 | 0.000 | (0, 0, 101) | build_artefact | nested in plan: bore or pocket not in the outer form |
| drill_bush_in_c / drill_stub_c | all | C |  | 1656.0 | 3.943 | 0.000 | (0, 183, 1916) | build_artefact | nested in plan: bore or pocket not in the outer form |
| iris_bush_in_c / iris_stub_c | all | C |  | 1656.0 | 3.943 | 0.000 | (0, 183, 2008) | build_artefact | nested in plan: bore or pocket not in the outer form |
| drill_bush_out_c / drill_stub_c | all | C |  | 1656.0 | 3.943 | 0.000 | (0, 213, 1916) | build_artefact | nested in plan: bore or pocket not in the outer form |
| iris_bush_out_c / iris_stub_c | all | C |  | 1656.0 | 3.943 | 0.000 | (0, 213, 2008) | build_artefact | nested in plan: bore or pocket not in the outer form |
| anchor_a / anchor_locknut_a | all | F |  | 1526.8 | 3.600 | 0.000 | (-178, 102, 1040) | build_artefact | nested in plan: bore or pocket not in the outer form |
| anchor_b / anchor_locknut_b | all | F |  | 1526.8 | 3.600 | 0.000 | (178, 103, 1040) | build_artefact | nested in plan: bore or pocket not in the outer form |
| anchor_c / anchor_locknut_c | all | F |  | 1526.8 | 3.600 | 0.000 | (-0, -205, 1040) | build_artefact | nested in plan: bore or pocket not in the outer form |
| drill_coupling_c / drill_stub_c | all | C |  | 1440.0 | 3.750 | 0.000 | (0, 226, 1916) | build_artefact | nested in plan: bore or pocket not in the outer form |
| iris_coupling_c / iris_stub_c | all | C |  | 1440.0 | 3.750 | 0.000 | (0, 226, 2008) | build_artefact | nested in plan: bore or pocket not in the outer form |
| flange_bolts / rod | all | F |  | 1407.4 | 3.500 | 0.000 | (0, 0, 1952) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| flange_bolts / iris_flange | all | F |  | 1372.3 | 1.756 | 0.000 | (0, 0, 1965) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| guide_bearing_c / screw_c | all | C |  | 1231.5 | 3.733 | 0.000 | (-0, -205, 1920) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| guide_bearing_a / screw_a | all | C |  | 1231.5 | 3.733 | 0.000 | (-178, 102, 1920) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| guide_bearing_b / screw_b | all | C |  | 1231.5 | 3.733 | 0.000 | (178, 102, 1920) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| drill_stub_c / pinion_c | all | C |  | 1224.1 | 0.708 | 0.000 | (0, 158, 1141) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| iris_pinion_c / iris_stub_c | all | C |  | 1224.1 | 0.708 | 0.000 | (0, 158, 2008) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| anchor_locknut_b / screw_b | all | C |  | 923.6 | 3.231 | 0.000 | (178, 102, 1040) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| anchor_locknut_c / screw_c | all | C |  | 923.6 | 3.231 | 0.000 | (-0, -205, 1040) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| anchor_locknut_a / screw_a | all | C |  | 923.6 | 3.231 | 0.000 | (-178, 102, 1040) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| drill_coupling_c / motor_shaft_c | all | C |  | 896.0 | 3.111 | 0.000 | (0, 244, 1916) | build_artefact | nested in plan: bore or pocket not in the outer form |
| race / rod | all | F |  | 638.4 | 3.042 | 0.000 | (0, 0, 1962) | build_artefact | nested in plan: bore or pocket not in the outer form |
| drill_bevel / rod | all | F |  | 527.8 | 2.897 | 0.000 | (0, 0, 1943) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| receiver / wingnut | all | C |  | 456.9 | 0.268 | 0.000 | (0, 0, 161) | build_artefact | nested in plan: bore or pocket not in the outer form |
| iris_coupling_c / motor17_shaft_c | all | C |  | 350.0 | 2.121 | 0.000 | (0, 244, 2008) | build_artefact | nested in plan: bore or pocket not in the outer form |
| carriage_b / ring | all | F |  | 292.4 | 1.209 | 0.000 | (244, 92, 1866) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| carriage_a / ring | all | F |  | 292.4 | 1.209 | 0.000 | (-244, 92, 1866) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| carriage_c / ring | all | F |  | 292.4 | 1.209 | 0.000 | (43, -258, 1866) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| roller_stud_c / stabilizer_ring | all | F |  | 222.6 | 1.051 | 0.000 | (-0, -101, 335) | build_artefact | nested in plan: bore or pocket not in the outer form |
| washer / wingnut | all | C |  | 6.3 | 0.172 | 0.000 | (16, 0, 206) | build_artefact | nested in plan: bore or pocket not in the outer form |
| rail_a / ring | all | G | 10.0 | 0.0 | 0.000 | 6.183 | (-243, 106, 1872) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| rail_b / ring | all | G | 10.0 | 0.0 | 0.000 | 6.183 | (243, 106, 1872) | build_artefact | stand-in (rule 2 (d), 4 or 5) |
| rail_c / ring | all | G | 10.0 | 0.0 | 0.000 | 6.183 | (30, -263, 1872) | build_artefact | stand-in (rule 2 (d), 4 or 5) |

## ASSUMED envelopes (rule 5, other developer)

Engineer stand-ins with no source; their pairs carry the build_artefact tag.

| Envelope | Status | Keys | Extent |
|---|---|---|---|
| iris_envelope | ASSUMED | iris.throat_open_radius, drill.inner_barrel_id, drill.head_length (tip, head_top) | rule 5: iris (other developer): annulus iris.throat_open_radius to drill.inner_barrel_id / 2 over the head band tip to head_top |
| spider_joint_envelope | ASSUMED | drill.inner_barrel_id, drill.length (drill_top), drill.barrel_socket_floor_above_tip | rule 5: spider-to-inner-barrel joint (other developer): disc r drill.inner_barrel_id / 2 from drill_top to the barrel socket floor |

## N table (declared non-contact overlaps, for review; not findings)

| Pair | Poses | Volume | t | dist | Location | Views |
|---|---|---|---|---|---|---|
| hanger_210_150 / hanger_210_270 | all | 573055.6 | 13.658 | 0.000 | (-186, -110, 1374) | s1:N, s6:N |
| hanger_330_270 / hanger_330_30 | all | 573055.6 | 13.658 | 0.000 | (186, -110, 1374) | s1:N, s6:N |
| hanger_90_150 / hanger_90_30 | all | 573055.6 | 13.658 | 0.000 | (0, 215, 1374) | s1:N, s2:N, s6:N |
| core_750 / drill_head | capture_end | 549778.7 | 29.167 | 0.000 | (0, 0, 280) | s1:N, s3:N |
| back_cap / drill_bevel | all | 458119.6 | 9.600 | 0.000 | (0, 0, 1818) | s2:N |
| core_100 / drill_head | capture_end | 419340.1 | 25.702 | 0.000 | (0, 0, 289) | s4:N |
| drill_flange / race | all | 378251.3 | 4.718 | 0.000 | (0, 0, 1958) | s6:N |
| hood_23c / motor23_c | all | 248659.8 | 20.780 | 0.000 | (0, 296, 1916) | s2:N, s6:N |
| iris_bevel / race | all | 144862.1 | 3.595 | 0.000 | (0, 0, 1966) | s6:N |
| carrier / drill_head | capture_end | 141489.2 | 13.084 | 0.000 | (0, 0, 254) | s4:N |
| hanger_330_30 / hanger_90_30 | all | 46553.8 | 2.396 | 0.000 | (110, 63, 1499) | s1:N, s6:N |
| hanger_210_270 / hanger_330_270 | all | 46553.8 | 2.396 | 0.000 | (-0, -128, 1374) | s1:N, s6:N |
| hanger_210_150 / hanger_90_150 | all | 46553.8 | 2.396 | 0.000 | (-110, 63, 1374) | s1:N, s6:N |
| coupling_sleeve_b / liftmotor_shaft_b | all | 42336.0 | 11.200 | 0.000 | (178, 103, 1012) | s3:N |
| coupling_sleeve_a / liftmotor_shaft_a | all | 42336.0 | 11.200 | 0.000 | (-178, 102, 1012) | s3:N |
| coupling_sleeve_c / liftmotor_shaft_c | all | 42336.0 | 11.200 | 0.000 | (-0, -205, 1012) | s3:N |
| nut_a / nut_housing_a | all | 41563.3 | 12.353 | 0.000 | (-178, 102, 1866) | s1:N, s2:N |
| nut_b / nut_housing_b | all | 41563.3 | 12.353 | 0.000 | (178, 102, 1866) | s1:N, s2:N |
| core_750 / receiver | capture_end | 26860.6 | 4.872 | 0.000 | (0, 0, 107) | s1:N, s3:N |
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
| back_cap / hanger_90_30 | all | 3803.7 | 2.075 | 0.000 | (90, 73, 1840) | s2:N |
| back_cap / hanger_90_150 | all | 3803.7 | 2.075 | 0.000 | (-90, 73, 1840) | s2:N |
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
| back_cap / rod | all | 0.0 | 0.000 | 2.000 | (5, -0, 1948) | s6:N |
| drill_flange / rod | all | 0.0 | 0.000 | 2.000 | (5, -0, 1960) | s6:N |
| drill_tube / stabilizer_ring | all | 0.0 | 0.000 | 23.800 | (88, 0, 1098) | s1:N, s2:N, s3:F, s6:G |
| iris_pinion_a / support_box_a | all | 0.0 | 0.000 | 1.500 | (-154, -89, 2023) | s1:N, s2:N, s6:N |
| iris_pinion_b / support_box_b | all | 0.0 | 0.000 | 1.500 | (154, -89, 2023) | s1:N, s2:N, s6:N |
| iris_pinion_c / support_box_c | all | 0.0 | 0.000 | 1.500 | (0, 178, 2014) | s2:N, s3:N, s6:N |
| pinion_a / support_box_a | all | 0.0 | 0.000 | 1.500 | (-154, -89, 1931) | s1:N, s2:N, s6:N |
| pinion_b / support_box_b | all | 0.0 | 0.000 | 1.500 | (154, -89, 1931) | s1:N, s2:N, s6:N |
| pinion_c / support_box_c | all | 0.0 | 0.000 | 1.500 | (0, 178, 1922) | s2:N, s3:N, s6:N |
| roller_a / roller_carrier_a | all | 0.0 | 0.000 | 3.000 | (-65, 52, 1117) | s6:N |
| roller_b / roller_carrier_b | all | 0.0 | 0.000 | 3.000 | (96, 46, 1117) | s6:N |
| roller_c / roller_carrier_c | all | 0.0 | 0.000 | 3.000 | (16, -92, 1117) | s6:N |
| collar / core_750 | capture_end | 0.0 | 0.000 | 5.000 | (52, -0, 214) | s1:N, s3:N |
| collet / core_750 | capture_end | 0.0 | 0.000 | 0.000 | (-38, 29, 103) | s1:N, s3:N |
| core_750 / drill_tube | capture_end | 0.0 | 0.000 | 23.025 | (62, -0, 852) | s1:N, s3:N |
| core_750 / holder | capture_end | 0.0 | 0.000 | 5.000 | (52, -0, 214) | s1:N, s3:N |
| core_750 / wingnut | capture_end | 0.0 | 0.000 | 18.040 | (59, -0, 213) | s1:N, s3:N |

## Cross-sketch table

Rows of one id in two specs differing by more than 0.01 mm: none (4,962 comparisons in the test plan's scratch build agree). Step 7 models against their S1 r16 rows, differences above 0.05 mm (delta = Step 7 - S1):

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
| receiver | step7_z_max | all | 188.50 | 200.50 | +12.000 |
| wingnut | step7_y_max | all | 115.00 | 95.14 | -19.860 |
| wingnut | step7_y_min | all | -115.00 | -95.14 | +19.860 |

## Pairs whose views disagree on the class

| Pair | 3D class | Views | Poses |
|---|---|---|---|
| anchor_a / coupling_sleeve_a | C | s1:C, s3:N | all |
| anchor_b / coupling_sleeve_b | C | s1:C, s3:N | all |
| anchor_c / screw_c | N | s2:N, s3:F, s3:inset_plan:N, s6:N | all |
| back_cap / drill_flange | C | s1:C, s2:N, s3:C, s6:C | all |
| back_cap / drill_tube | C | s1:G, s2:C, s3:G, s6:G | all |
| base_frame / base_plate | C | s1:C, s2:C, s3:F | all |
| coupling_sleeve_a / liftmotor_a | C | s1:C, s3:N | all |
| coupling_sleeve_b / liftmotor_b | C | s1:C, s3:N | all |
| drill_bevel / drill_flange | C | s1:C, s2:N, s3:C, s6:C | all |
| drill_bush_in_c / drill_stub_c | C | s6:C, s6:N | all |
| drill_bush_out_c / drill_stub_c | C | s6:C, s6:N | all |
| drill_coupling_c / drill_stub_c | C | s6:C, s6:N | all |
| drill_coupling_c / motor_shaft_c | C | s6:C, s6:N | all |
| drill_stub_c / pinion_c | C | s6:C, s6:N | all |
| drill_tube / stabilizer_ring | N | s1:N, s2:N, s3:F, s6:G | all |
| gear_guard_2 / ring | C | s1:F, s2:C, s3:C, s6:C | all |
| guide_c / screw_c | N | s2:N, s3:F, s6:F | all |
| iris_bush_in_c / iris_stub_c | C | s6:C, s6:N | all |
| iris_bush_out_c / iris_stub_c | C | s6:C, s6:N | all |
| iris_coupling_c / iris_stub_c | C | s6:C, s6:N | all |
| iris_coupling_c / motor17_shaft_c | C | s6:C, s6:N | all |
| iris_pinion_c / iris_stub_c | C | s6:C, s6:N | all |
| nut_c / nut_housing_c | C | s2:N, s3:C, s6:C | all |
| nut_c / ring | N | s2:N, s3:F | all |
| nut_c / screw_c | C | s2:N, s3:C, s6:C | all |
| nut_housing_c / ring | C | s2:N, s3:C, s6:N | all |
| nut_housing_c / screw_c | N | s2:N, s3:F, s3:inset_plan:N, s6:N | all |
| nut_housing_c / stop_sleeve_c | C | s2:G, s3:G, s6:C, s6:G | park, top_stop |
| ring / ring_lobe_a | C | s1:N, s2:C, s6:C | all |
| ring / ring_lobe_b | C | s1:N, s2:C, s6:C | all |
| ring / screw_c | N | s2:N, s3:F, s6:N | all |
| screw_c / stop_sleeve_c | N | s2:N, s3:F, s6:F | all |
