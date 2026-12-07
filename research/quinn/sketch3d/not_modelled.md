# Step 12.3 not modelled and input manifest

264 unique feature ids across the five specs; 82 are not modelled (below), the rest are solids at every pose their source row applies (rule 6). Rows of kind line, arrow and callout are annotations (rule 3).

## Not modelled

| Id | Reason |
|---|---|
| base_frame | superseded, Detail 12.4 R2 |
| base_key_pockets | annotation (kind line, s2) |
| base_pin_pocket | annotation (kind line, s2) |
| base_plate | deleted, Design Notes 26 |
| base_slots | annotation (kind line, s2) |
| base_spigot_hole | annotation (kind line, s2) |
| bore_ceiling | annotation (kind line, s1) |
| callout_cutter_joint | annotation (kind callout, s6) |
| callout_hanger | annotation (kind callout, s6) |
| callout_iris | annotation (kind callout, s6) |
| carrier | S4 figure configuration (Q10 core on the carrier), not a jig-pose part |
| collet_105 | s4: section row applies at no jig pose (poses ['__absent__']) |
| collet_axis | annotation (kind arrow, s2) |
| core_100 | S4 figure configuration (Q10 core on the carrier), not a jig-pose part |
| core_seat_105 | s4: section row applies at no jig pose (poses ['__absent__']) |
| drill_axis | annotation (kind line, s6) |
| drill_tube_stub | S4 figure crop (cut line at z_A 330), not a part extent |
| flange_bolts | fastener (Detail 12.2 rule 4) |
| floor | annotation (kind line, s4) |
| foot_bolt_a | fastener (Detail 12.2 rule 4) |
| foot_bolt_b | fastener (Detail 12.2 rule 4) |
| foot_bolt_c | fastener (Detail 12.2 rule 4) |
| gear_guard_1 | deleted, Design Notes 26 |
| gear_guard_2 | deleted, Design Notes 26 |
| gear_guard_3 | deleted, Design Notes 26 |
| hanger_210_150 | superseded, Detail 12.3 R1 |
| hanger_210_270 | superseded, Detail 12.3 R1 |
| hanger_330_270 | superseded, Detail 12.3 R1 |
| hanger_330_30 | superseded, Detail 12.3 R1 |
| hanger_90_150 | superseded, Detail 12.3 R1 |
| hanger_90_30 | superseded, Detail 12.3 R1 |
| height_target | annotation (kind line, s1) |
| hold_callout | annotation (kind callout, s3) |
| keepout | annotation (kind line, s3) |
| line_kerf | annotation (kind line, s4) |
| line_min_core | annotation (kind line, s4) |
| line_stop | annotation (kind line, s4) |
| liner | s4: section row applies at no jig pose (poses ['__absent__']) |
| load_comp_c | annotation (kind arrow, s3) |
| load_stall_down | annotation (kind arrow, s3) |
| load_tension_c | annotation (kind arrow, s3) |
| node_block_150 | deleted, Detail 12.3 R1 gate item 4 (gate ruling (human, 2026-12-06)): no hanger strut lands on the stabilizer |
| node_block_270 | deleted, Detail 12.3 R1 gate item 4 (gate ruling (human, 2026-12-06)): no hanger strut lands on the stabilizer |
| node_block_30 | deleted, Detail 12.3 R1 gate item 4 (gate ruling (human, 2026-12-06)): no hanger strut lands on the stabilizer |
| nut_screws_c | fastener (Detail 12.2 rule 4) |
| nut_station_park | annotation (kind line, s3) |
| nut_station_start | annotation (kind line, s3) |
| operator_sector | s2: no z_rule |
| pinion_axis_a | annotation (kind line, s2) |
| pinion_axis_b | annotation (kind line, s2) |
| pinion_axis_c | annotation (kind line, s3) |
| plan_axes | annotation (kind line, s3) |
| plane_cc | annotation (kind line, s6) |
| race | balls (Detail 12.2 rule 4) |
| receiver_seat | deleted, Design Notes 28 |
| receiver_spigot | deleted, Design Notes 28 |
| ring_ear_a | superseded, Detail 12.4 R2 |
| ring_ear_b | superseded, Detail 12.4 R2 |
| ring_ear_c | superseded, Detail 12.4 R2 |
| ring_ref | annotation (kind line, s3) |
| section_line | annotation (kind line, s3) |
| sightline_f6 | annotation (kind line, s2) |
| slot_line_c | annotation (kind line, s2) |
| slot_lines | annotation (kind line, s2) |
| span_lt | annotation (kind line, s3) |
| stab_ear_a | superseded, Detail 12.4 R2 |
| stab_ear_b | superseded, Detail 12.4 R2 |
| stab_ear_c | superseded, Detail 12.4 R2 |
| stab_plate_a | superseded, Detail 12.4 R2 |
| stab_plate_b | superseded, Detail 12.4 R2 |
| stab_plate_c | superseded, Detail 12.4 R2 |
| stab_post_a | superseded, Detail 12.4 R2 |
| stab_post_b | superseded, Detail 12.4 R2 |
| stab_post_c | superseded, Detail 12.4 R2 |
| stab_top_a | superseded, Detail 12.4 R2 |
| stab_top_b | superseded, Detail 12.4 R2 |
| stab_top_c | superseded, Detail 12.4 R2 |
| standoffs_c | fastener, M3 hex standoffs (Detail 12.2 rule 4); screw a and b copies not built |
| sync_callout | annotation (kind callout, s3) |
| wingnut_sweep | annotation (kind line, s3) |
| receiver_seat_angle_px | deleted, Design Notes 28 |
| receiver_seat_angle_nx | deleted, Design Notes 28 |

## Deleted (Design Notes 26)

Deleted ids: no solid at any pose; their spec rows stay, and every neighbour entry naming them is dropped from the clash views.

| Id | Reason |
|---|---|
| base_frame | superseded, Detail 12.4 R2 |
| base_plate | deleted, Design Notes 26 |
| gear_guard_1 | deleted, Design Notes 26 |
| gear_guard_2 | deleted, Design Notes 26 |
| gear_guard_3 | deleted, Design Notes 26 |
| hanger_210_150 | superseded, Detail 12.3 R1 |
| hanger_210_270 | superseded, Detail 12.3 R1 |
| hanger_330_270 | superseded, Detail 12.3 R1 |
| hanger_330_30 | superseded, Detail 12.3 R1 |
| hanger_90_150 | superseded, Detail 12.3 R1 |
| hanger_90_30 | superseded, Detail 12.3 R1 |
| node_block_150 | deleted, Detail 12.3 R1 gate item 4 (gate ruling (human, 2026-12-06)): no hanger strut lands on the stabilizer |
| node_block_270 | deleted, Detail 12.3 R1 gate item 4 (gate ruling (human, 2026-12-06)): no hanger strut lands on the stabilizer |
| node_block_30 | deleted, Detail 12.3 R1 gate item 4 (gate ruling (human, 2026-12-06)): no hanger strut lands on the stabilizer |
| receiver_seat | deleted, Design Notes 28 |
| receiver_spigot | deleted, Design Notes 28 |
| ring_ear_a | superseded, Detail 12.4 R2 |
| ring_ear_b | superseded, Detail 12.4 R2 |
| ring_ear_c | superseded, Detail 12.4 R2 |
| stab_ear_a | superseded, Detail 12.4 R2 |
| stab_ear_b | superseded, Detail 12.4 R2 |
| stab_ear_c | superseded, Detail 12.4 R2 |
| stab_plate_a | superseded, Detail 12.4 R2 |
| stab_plate_b | superseded, Detail 12.4 R2 |
| stab_plate_c | superseded, Detail 12.4 R2 |
| stab_post_a | superseded, Detail 12.4 R2 |
| stab_post_b | superseded, Detail 12.4 R2 |
| stab_post_c | superseded, Detail 12.4 R2 |
| stab_top_a | superseded, Detail 12.4 R2 |
| stab_top_b | superseded, Detail 12.4 R2 |
| stab_top_c | superseded, Detail 12.4 R2 |
| receiver_seat_angle_px | deleted, Design Notes 28 |
| receiver_seat_angle_nx | deleted, Design Notes 28 |

## Solids added beyond the spec ids

Rotated copies (rule 4, screw-train rows drawn for screw c only; rotated about the drill axis by the S2 screw angle difference, screw a -120 deg, screw b -240 deg): anchor_bearing_a, anchor_bearing_b, anchor_locknut_a, anchor_locknut_b, coupling_a, coupling_b, guide_bearing_a, guide_bearing_b, liftmotor_pilot_a, liftmotor_pilot_b, liftmotor_shaft_a, liftmotor_shaft_b, screw_end_a, screw_end_b.

| Envelope | Status | Keys | Extent |
|---|---|---|---|
| iris_envelope | ASSUMED | iris.throat_open_radius, drill.inner_barrel_id, drill.head_length (tip, head_top) | rule 5: iris (other developer): annulus iris.throat_open_radius to drill.inner_barrel_id / 2 over the head band tip to head_top |
| spider_joint_envelope | ASSUMED | drill.inner_barrel_id, drill.length (drill_top), drill.barrel_socket_floor_above_tip | rule 5: spider-to-inner-barrel joint (other developer): disc r drill.inner_barrel_id / 2 from drill_top to the barrel socket floor |

Amendment A2: drill_tube_stub (S4 figure crop) and the fastener groups foot_bolt_a/b/c and standoffs_c are not modelled; standoffs_a and standoffs_b (rotated copies of standoffs_c, not spec ids) are not built. Amendment A3-2: core_100 and carrier (S4 figure parts), flange_bolts and nut_screws_a/b/c (fasteners) and race (balls) are not modelled; nut_screws_c's rotated copies are not built. carrier_screw_c stays a solid by the test plan source rule. core_750 (A3-1) is a solid at load and start from S1 r16 and at capture_end from S3 r14.

## Input manifest

HEAD `b8fe7258f8be8a481ba75dc421cfb618bee7a7f0`; FreeCAD 1.1.4.

| File | SHA-256 |
|---|---|
| docs/sketches/proposed_params.yaml | `91ed528bf7135340313d9ea601db267c7c490a423ee9afbad256888853be9d75` |
| docs/sketches/s1_checks_r16.json | `be5e2916c73031c117bcfcbe2fd22c9fbe04da15f27ff1df50fe8cdecb77d853` |
| docs/sketches/s1_spec.yaml | `c00ef857d344fb6402fcd827413d1fa0ab32181ac3175fb10f8d083e9b1c75db` |
| docs/sketches/s2_checks_r16.json | `65b35b5cbd91de30e4a01664e97b1e149dc4d8d68d1a5cfdd5b91d8d11131450` |
| docs/sketches/s2_spec.yaml | `50e229a0ac9deb032f290a0768856ba78090a3ebade167aa0c26795efaaa5afe` |
| docs/sketches/s3_checks_r14.json | `0ae2e7610cc5078593a741acd6cd881946163ca9a7cc46e42d558c3115614239` |
| docs/sketches/s3_spec.yaml | `f613fa84bd2ddc9bc418aea61c7c15172b748ec9dbc0a8b3c448971f5511f42a` |
| docs/sketches/s4_checks_r8.json | `ff351c31777c7da8b33bccfc362f0f3f004e9910ad36999b8720551d64bfba07` |
| docs/sketches/s4_spec.yaml | `a66f0bcadde9c36c0ed0358f20130a239ab64c0197892cc0526a0e3a7cfafd34` |
| docs/sketches/s6_checks_r7.json | `db61dbb107e8ed2f72f2bd9bc040948817d5e93cfedb3c490f13e137ee9df306` |
| docs/sketches/s6_spec.yaml | `129aa06c6623e632068917ac837ccc99216e19cbdab3c8df6a17293660875b77` |
| params.yaml | `9469288a75c2dc57536e2a37f4e18db32e5da2a10d3bf8139cedfe006811c7b7` |
| research/quinn/sketch3d/proposed_overlay_12.3.yaml | `f8d041106ed88ee77aa368dccf855c758f0d5654ad6d4ac6e88dc836533bb3d3` |
| research/quinn/sketch3d/design_12.3.yaml | `78ef06753cf9ecbc2ad6cb3233ce6341a70eb239aa2d77d7817ea4f68175eefb` |

| Base part | Step 7 file | Transform (translation, mm) |
|---|---|---|
| collet | parts_cache/collet_100p0_clamped_Kd1.FCStd | z +109.050 |
| holder | parts_cache/holder.FCStd | z +118.140 |
| receiver | parts_cache/receiver.FCStd | z +109.050 |
| wingnut | parts_cache/nut.FCStd | z +166.140 |
