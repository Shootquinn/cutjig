# Step 12.6.4 lane B1 key proposals (The Engineer, 2026-12-10)

These are for the params.yaml merger. The values live in `build_parts/te_b1_common.py` `LANE` and `DENSITY` until they merge. After the merge, the scripts read the keys and the `LANE` entry is deleted. Every proposed key is new; no existing key changes value.

| Proposed key | Value | Unit | Status | Source / basis |
|---|---|---|---|---|
| te_box.side_wall_t | 6.0 | mm | DECLARED | side walls t ±30 to ±36; equals te_box.motor_wall_t |
| te_box.tube_wall | 6.0 | mm | DECLARED | bushing tube OD 28 = te_box.bushing_od 16 + 2 x 6 (te_box.bushing_tube source: "tube wall set at 12.6.4") |
| te_box.rib_t | 10.0 | mm | DECLARED | horizontal rib on the stub axis, z_stub ±5, wall to wall over the tube length r 178.83 to 218.83 (LR2 F3) |
| te_box.bulkhead | [178.83, 188.83] | mm | DECLARED | inner bulkhead, r band, wall to wall, pad top -63 to box top 84.06 (free-body row B1-1, step12.6.4_engineer_lane_b1.md) |
| te_box.window | [4.0, 15.0] | mm | DECLARED | coupling access windows in both side walls: r from tube end + 4 (222.83) to motor wall − 4 (247.83); z_stub ±15 |
| te_box.n23_hole_d | 5.5 | mm | DECLARED | M5 clearance, ISO 273 medium (te_fast.n23_screw) |
| te_box.n17_hole_d | 3.4 | mm | DECLARED | M3 clearance, ISO 273 medium (te_fast.n17_screw) |
| te_box.nut_slot_dir | t | — | DECLARED | M6 nut entry slot runs along t to the nearer pad side face, width = te_box.nut_pockets[0] (free-body row B1-4) |
| te_box.mount_split_z | 17.68 | mm | DERIVED | mean of the NEMA 23 top (-32 + 28.6) and the NEMA 17 bottom (59.91 − 21.15); boundary between Motor mount n23 and n17 |
| te_box.coupling_split | 15.0 | mm | ASSUMED | coupling bore depth from each end (half of te_box.coupling_l 30): stub bore 12 x 15, motor bore 8 or 5 x 15 |
| te_box.n23_shaft | [8.0, 21.0] | mm | ASSUMED | 23HS30-3004S front shaft D, length from the mounting face (maker drawing not on file) |
| te_box.n17_shaft | [5.0, 24.0] | mm | ASSUMED | 17HS19-2004S1 front shaft D, length from the mounting face (maker drawing not on file) |
| te_box.n23_mass | 1.15 | kg | ASSUMED | 23HS30-3004S catalogue mass |
| te_box.n17_mass | 0.39 | kg | ASSUMED | 17HS19-2004S1 catalogue mass |
| te_pinion.cross_pin_dir | t | — | DECLARED | the Ø3 cross pin axis through the hub and the stub runs along t (horizontal). The stub cross hole is built that way. The pinion lane drills its hub hole on the same axis |
| te_mass.density | {PETG: 1.27, steel: 7.85, bronze: 8.8, aluminium: 2.70} | g/cm3 | ASSUMED | catalogue values. Lane 2 proposes the same keys in te_b2_common.DENSITY with sintered bronze at 7.0. One value is picked at the merge |

## Added 2026-12-10 (Designer completeness fix 3)

| Proposed key | Value | Unit | Status | Source / basis |
|---|---|---|---|---|
| te_box.n23_nut_pocket | [8.2, 4.9] | mm | DECLARED | M5 hex pocket, ISO 4032 s 8.0 / m 4.7 + 0.2 (same as te_psru.carrier_nut_pocket); floor on the motor wall inner face r 251.83 |
| te_box.n23_boss | [7.0, 7.0] | mm | DECLARED | nut boss half height (z) and depth (r 244.83 to 251.83), t from the hole − 7 to the side wall |
| te_box.boss_snap | 2.0 | mm | DECLARED | a boss edge within 2 of the pad top runs down to the pad |
| te_box.n23_flange_t | 5.0 | mm | ASSUMED | NEMA 23 flange thickness (te_fast.n23_screw source: "flange 5 (not on file)"); M5 head underside r 262.83 |
| te_box.n23_head_relief | [10.0, 10.0] | mm | ASSUMED | envelope relief behind the flange at each corner hole, D x depth |
| te_box.n17_tap_relief_depth | 4.5 | mm | ASSUMED | NEMA 17 tapped-hole relief in the envelope: te_fast.n17_screw l 10 − wall 6 + 0.5 |
