## Corrections to the brief

1. The brief counts 34 parts. The cache holds 34 part files; they instance 32 PartDesign Bodies per assembly link set plus two Part::Feature proxy files (fastener_heads 77 heads, fastener_heads_mov 90 heads). All 34 read. MEASURED.
2. The sweep's "touching" test (distToShape) reads a positive distance for a body buried inside another. It cannot see containment. Containment was tested here by common volume. MEASURED (see BLOCK-1).
3. Washer plates (S235 3 x 40 x 40) are BOM items, not modelled (release/bom.md lines 100-101). Heads that seat on them float. DECLARED.

## Coverage

| Item | Read | Result |
|---|---|---|
| Parts (cache files) | 34 / 34 | all single solid, valid, closed; feature chain unbroken; XOR vs STEP 0 except holder 3.5e-07, top_guide 4.2e-06 (ratio) |
| Assembly (jig_assembly.FCStd, five poses) | 1 / 1 | link placements match records; mirror/rotation tables consistent |
| Overlap, common volume, 378 pairs at start, 26-53 per other pose | done | 18 rows at start, 0 at capture_end, load, park, top_stop |
| Contact faces (face-pair common area) | done | list under NOTE-3 |

## BLOCK

**BLOCK-1. stand_receiver, bolts 4..7 buried in the plinth.**
- Part/feature: fastener_heads, head_stand_4..7 vs stand_receiver (BoltCavity/plinth).
- Measured: common volume 471.239 mm3 per head = 100 % of head volume (MEASURED, ov3 start pose). Head boxes x +-10..20, y -70..-60 and 60..70, z 96.65..102.65; heads 0..3 at y +-20..30 are not buried (0 overlap).
- Source read: params.yaml base.stand_node_bolts (8 positions, y +-25 and +-65), build_parts/step8_heads.py line 125-126, parts_cache/step8/stand_receiver.json.
- Exact change: the receiver cavity ("bolt cavity 8, heads inside") covers only the y +-25 pair of bolts. Either (a) widen the BoltCavity pocket in build_parts/pd_stand_receiver.py to include centres (+-15, +-65) with 16 mm head clearance, or (b) cut base.stand_node_bolts to the four inner positions and re-derive the 543 N per bolt claim (SF 3.76 assumes 8). Option (a) keeps the declared 8 bolts. Pick needs Sean only if (b).  [PENDING S-n if the bolt count is one of the open questions]

## FIX

**FIX-1. washer vs wingnut, 1.327 mm3 overlap.** MEASURED: 3 lumps x 0.442 mm3 at r 86.0, z 294.639-295.439 (the 0.8 mm PressPad height), az 97, -143, -23. The washer OD 86.059 exceeds the pad inner edge nut_r_pad by about 0.059 mm (DERIVED from vertex radii 82.859 / 84.112 / 86.059). params.yaml nut.retention states the pads are a designed interference "contact class P". Change: add washer<->wingnut to the PLACEHOLDER/allowed list in tests/probes/overlap_rules.py with a 1.5 mm3 cap, or set nut_r_pad = 86.059 for zero interference. Pick the allow-list entry; the lip is intentional.

**FIX-2. top_guide 0.02 sliver.** build_parts/step8pd_ext_b3b.py `saw_walls(..., eps=1e-9)`: raise eps to 1e-6 and offset the saw cut by 0.02 so the sliver face merges. XOR 4.2e-06 is the residue. MEASURED.

**FIX-3. tower CapInserts breakthrough.** MEASURED (holes2): CapInserts D8 depth 12 at s 255 reaches 11.488 into material (breaks out of the section floor by 0.512); at s 276 the cut runs 27.571 (floor 15.57 beyond the 12 depth). Change in build_parts/pd_tower.py line 69: set depth to 11.0 for s 255 (own Hole with TC.CAP_S[0]) so 0.488 of floor stays; s 276 is fine at 12.

**FIX-4. Seven collet variants stacked.** collet_090p0..105p0 all sit in the assembly and each overlaps holder by 20736-20790 mm3 (MEASURED). Change in build_parts/step8_assemble.py: link only the active collet; hide or move the other six to a park row. Otherwise the volume total is overstated by about 13.9 % (4.39e6 of 3.17e7 mm3, DERIVED).

**FIX-5. motor_keepout counted as geometry.** liftmotor vs motor_keepout overlap 84261.6 mm3 x 3 (MEASURED); the keep-out prism is a "not a part" per its record. Change: exclude motor_keepout_* from the volume sum and the overlap sweep in tests/probes/overlap_rules.py.

**FIX-6. Floating heads (36).** The washer plates are not modelled, so the heads whose seat is a washer plate sit in air. Change: either model the plate as a 3 x 40 x 40 Pad in the host part or tag the 36 heads "washer-seated" in the sweep so they stop reading as unseated. Use the tag; the plates are bought parts.

**FIX-7. head_tower_X_2 inside tower_X.** MEASURED: 1104.375 mm3 per tower = the full head volume of head_tower_a_2 (s 311, t 0, z 1894.55-1901.35, seats tower + frame_upper). The head is buried because the frame_upper seat it belongs to is not in the part set. Change: move the head seat to the tower pocket floor, or remove the head from tower seats and keep it on frame_upper only.

## NOTE

**NOTE-1. Thread recommendation.** Keep cosmetic holes with a thread note. Experiment: PartDesign::SubtractiveHelix works (right-hand, -0.07 % volume) and the native Hole with Threaded=True, ModelThread=False keeps one solid and a tap-drill diameter. Modelled threads add B-spline faces with loose BoundBox and no load benefit. Use the native Hole cosmetic thread, Diameter = tap drill, for every tapped hole; keep the wingnut/jackscrew Boolean thread tool only where the thread is the part's function (pitch 8, 45 deg, major 178.4976). DERIVED.

**NOTE-2. Placement.** All five poses resolve; moving links carry `Placement.Base.z = Poses.dz_moving + z`; heads sit on the right flank for every column (a 150, b 30, c 270 checked through SIDE_ARM / SIDE_SEAT). 0 mismatches. MEASURED.

**NOTE-3. Load-bearing faces touch (face-pair common area, start pose).** column_X-cleat_block 2605 mm2, column_X-loadcell_seat 2033, column_X-rail_lift 6654, column_X-rail_stab 6689, rail-tower 3644/3569, foot_saddle-t_stem 9176, stand_receiver-t_stem 7686, top_guide-tower 1880, drill_ring-link_socket (210, 330) 5132, link_socket_bot-stabilizer_ring 3929. All plane contact. Not touching (area 0 at start pose): cleat_block_c-descent_arm_c, bottom_bracket_c-stabilizer_ring, drill_ring-top_bracket_c, link_socket_90_bot-stabilizer_ring, drill_ring-link_socket_90_top, link_pipe_*-link_socket_*_top (6), roller_carrier_a-stabilizer_ring, tie_seg_6/7-tower_c, anchor_cover_X-loadcell_carrier_X. The _c and _90 rows are the third-column mirror; a 0.3 mm near-gap at z 81.05 between column_a and foot_saddle_a is vertex-to-edge only (common 0). The a/b vs c split means one column of three is not seated in the model. Change: seat the c column and 90 degree link by the same offset as a/b in step8_assemble.py, and confirm the gap against the record in step8col.py POSE_DZ. The link_pipe top row reads 0 because the pipe ends on the bottom socket only; confirm that is the intended single seat. [PENDING S-n for the column radius 311 (params.yaml, Design Note 63 (a))]
