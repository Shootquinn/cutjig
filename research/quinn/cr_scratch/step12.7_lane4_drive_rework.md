# 12.7 E lane 4 Drive rework (Engineer, 2026-12-13)

1. New parts (column frame s/t/z_S, all a/b/c): `rail_stop_x` (printed PLA), `screw_support_x` (printed CF-PC), `motor_bracket_x` (bought steel proxy, Part::Feature). `loadcell_x` is now a thru-hole load washer. Rebuilt with no shape change: `liftmotor_x` + `lift_coupling_x` and `motor_keepout_x` (motor face 402.39, keep-out 307.39 to 402.39, same position as before).
2. Rail stop: a U block, z_S 219.05 to 259.19, with a landing boss s 233 to 252, t -39 to 39, up to 267.19. The inboard block sits on the column inside face and wraps the HGR15 rail end (pocket s 265.5 to 281, t -23 to -7, open toward +s, so it slides on from the inside). Legs 10 thick run along both side faces to s 341. Each leg takes 4 x M6 x 16 into roll-in T-nuts (slots s 296 / 326, z 229 / 249), heads on the outer faces. Fillets: r 10 / 5 lobes, r 3 on the boss corners and root, r 1 breaks on the boss top, body top and bottom (all landed).
3. Landing: the lower hanging cage bracket's flange bottom lands on the boss top 267.19 at capture_end (gap 0.000 on a, b, c). The lower HGH15CA sits 8 above the stop's rail-wrap top (grease-nipple room) and 1.24 clear of the boss to the side. capture_end dz -500 is unchanged.
4. Lower block raised 40: `jig2.cage.lower_block_bottom_min_at_capture_end` changed from 227.19 to 267.19. Rebuilt `pd_cage_bracket.py` (lower bracket now 103 x 90 x 215.2; upper unchanged) and `pd_cage_hardware.py` (cage_block_low now 767.19 to 828.59 at start; lift_nut unchanged). Only the feature text of the hardware record changed.
5. Screw support (CF-PC): built in the top guide's style on the +t face only.
   - Housing: the lobed plan s 281 to 341, t 30 to 94 (r 12 / 10 arcs), z_S 438.89 to 468.39.
   - Seat: D26 x 26 from the top, load washer first, then the 7000 back-to-back pair (452.39 to 468.39); D16 bore; the M10x0.75 locknut sits inside the washer bore.
   - Face flange: t 30 to 44, down to 370.0 beside the motor. Bolts are 4 x M6 into T-nuts in slots s 296 / 326: the z 385 row in D11 counterbores (t 37 floor), the z 420 row through the steel bracket's base leg.
   - Up-thrust retention: 3 x M4 x 8 DIN 7984 + washer at r 16.5 hold the upper outer race against up-thrust from a stall at capture_end.
   - Also: 6 x 6 cable slot out the +s side, r 5 flange-to-housing fillet, r 1 breaks. Print with the t 30 face on the bed, 60 x 64 x 98.4.
6. Thrust path: screw D14 shoulder -> pair -> load washer -> 3.5 floor -> block -> 4 x M6 -> +t face. No part touches another column face. Load arm by inspection: 40 from the face to the screw axis, the same as the top guide; the bolt rows sit 35 apart in z under the housing.
7. Load cell choice: the 130 x 30 x 22 bending beam needs 93 between its fixed and free hole groups, so one of its ends must sit past the 60 column face. That is what forced lane 2's corner seat. It is replaced by a thru-hole compression load washer in the support seat. Envelope ASSUMED: ID 19 / OD 26 / H 10, 2 kN class, full bridge. No vendor drawing was reached. Buy any catalogue load washer with ID >= 19, OD 26 and H <= 10, or re-cut the seat to match. The 3 bending-beam cells become spares.
8. Motor bracket: a bought folded steel NEMA 17 L-bracket, StepperOnline ST-M1 class. The vendor page refused the automated fetch (HTTP 403) and no drawing was reached, so the dims are ASSUMED for the common 3 mm bracket:
   - 49 wide; motor leg t 44 to 95 with a D23 pilot hole and 4 x D3.5 on a 31 square.
   - Base leg 31 tall (z 402.39 to 433.39) with 2 x 6.5 x 14 slots at s 296 / 326.
   - The motor centre is 26 from the base leg's back face (= screw axis t 70), with the base leg clamped on the support flange. Check the bought bracket's centre offset and slot spacing on arrival.
   - The motor hangs under the leg on 4 x M3 x 6; the shaft goes up into the D20 x 23 coupling (414.89 to 437.89). The coupling set screws are reachable from the s sides.
9. Screw: `screw_steps` and bar 1000 unchanged; the jackscrew was not rebuilt. Gaps: support top to the nut bottom at capture_end 10.00; support to the stabilizer ring at capture_end 14.00.
10. Retired to superseded/ (git mv where tracked, mv where untracked):
    - Builders in build_parts/superseded/: pd_descent_arm.py, pd_descent_post.py, pd_descent_pad.py, pd_cleat_block.py, pd_anchor_block_12p7.py, pd_loadcell_seat_12p7.py.
    - Records (json/FCStd/FCBak) to parts_cache/step8/superseded/ and STEPs to output/step8/superseded/: descent_arm, descent_post, descent_pad, cleat_block, anchor_block (with anchor_cover), loadcell_seat.
    - lift_stack.py: `export()` now exports nothing. The file stays because step8_heads.py still calls `pad_bolt_pts`.
11. Files:
    - New: build_parts/pd_rail_stop.py, pd_screw_support.py, pd_motor_bracket.py.
    - Edited: pd_loadcell.py (rewritten for the washer), pd_liftmotor.py (text), pd_cage_bracket.py (text), pd_cage_hardware.py (feature text), lift_stack.py, params.yaml.
12. Params:
    - jig2.drive: new support_block (DECLARED), loadcell_washer (ASSUMED), motor_bracket (ASSUMED). Changed: lift_stack_z (motor, motor_bracket, coupling, keepout_bottom), anchor_bearing_z 460.39. Retired: loadcell_st, seat_mount, cleat_mount.
    - New jig2.stop: z, land_z, plan_st, boss, rail_pocket, bolts.
    - jig2.cage.lower_block_bottom_min_at_capture_end 267.19.
    - validate_params reports only the existing te_* MEASURED-status errors; none come from these keys.
13. Sentinels:
    - STEP8_PD_OK + DRIVE2_RECORD_OK: rail_stop, screw_support, loadcell, liftmotor, motor_keepout.
    - STEP8_PD_OK + CAGE_RECORD_OK: motor_bracket, cage_bracket, cage_block, lift_nut.
14. Neighbour check: scratchpad/lane4/check4.py, 45 s, **0 hits**. Parts checked: rail_stop, screw_support, motor_bracket, liftmotor, motor_keepout and loadcell.
    - Fixed neighbours (checked in place): column, foot_saddle, rail, top_guide, jackscrew, frame_bracket.
    - Moving neighbours, swept dz -500 to +374.85 in 5 mm steps: lift_nut, stabilizer_ring, cage_bracket, cage_block, drill_ring, link_pipe, link_socket.
    - Also checked: the lane-4 parts against each other, and cage_bracket_low swept against the fixed set and the stop.
    - The first run found 0.204 mm3 between the bracket base leg and the support's r 5 root fillet. Fixed by shortening the leg 1 (top now 433.39).
15. Gaps: stop to foot_saddle 3.00 (a, b) and 8.00 (c); stop to drill_ring at capture_end 977; motor_keepout to stop 49.18; motor_keepout to foot_saddle 91.82 (a, b) and 96.80 (c).
16. Check gaps (not done):
    - stabilizer_ring is lane 5's open edit; it was checked as it stood at 2026-12-13 evening.
    - The HGH15CA grease nipple is not in the block proxy (8 allowed).
    - Fastener heads were not modelled (Orchestrator join).
17. Renders (FreeCAD GUI saveImage), output/step8/renders/drive2/:
    - rail_stop_c_capture_end.png (lower bracket landed)
    - rail_stop_c_underside.png
    - screw_support_c_lift_stack.png (nut at capture_end)
18. Buy:
    - 3 x thru-hole load washer (item 7, new purchase, Quinn's call).
    - 3 x steel NEMA 17 L-bracket (ST-M1 class).
    - 36 x M6 roll-in T-nuts (24 stop, 12 support); 24 x M6 x 16 ISO 4762 (stop); 6 x M6 x 16 + 6 x M6 x 20 (support).
    - 9 x M4 x 8 DIN 7984 + 9 x M4 washers; 12 x M3 x 6 (motors).
    - Motors, couplings, the 7000 pairs and the locknuts are the existing set, unchanged in count.
19. Print:
    - 3 x rail_stop, PLA, 109 x 80 x 48.1, bottom on the bed.
    - 3 x screw_support, CF-PC, 60 x 64 x 98.4.
    - 3 x cage_bracket_low, PLA, 103 x 90 x 215.2 (shorter by 40).
20. For the Orchestrator join:
    - step8_assemble needs the ids rail_stop, screw_support and motor_bracket, and must drop the retired ids.
    - step8_heads still emits the cleat/pad/post heads and fastener_heads* the old stack heads.
    - Step 8 tests in tests/ still name descent_*, cleat_block, anchor_block and loadcell_seat.
