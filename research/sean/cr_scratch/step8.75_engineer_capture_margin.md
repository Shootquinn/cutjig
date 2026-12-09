# Step 8.75 Engineer: positive margin for capture room and lift-block rail end (DN 63 (n), S-4)

Read-only on the repo. Scripts and raw numbers: `D:/Unleashed Robotics/_scratch/cutjig/open4/s4m/` (chk3.py sweep arithmetic, railchk.py FreeCAD distances). z_S unless marked z_A (z_S = z_A + 81.05). Tags: MEASURED, DERIVED, DECLARED, ASSUMED.

## Pick

- Capture room: lower the anchor stack 5 mm (`jackscrew.anchor_z` 1042.94 to 1037.94), stop pads, park and stroke unchanged. Capture room 505.00 (+5.00). Needs Quinn's OK (his anchor).
- Lift-block rail end: raise the lift rails only 5 mm on the columns (lift rail z_S 670.55 to 1870.55). End gap at top_stop 10.00 against 5 (+5.00). No Quinn value touched.
- Both margins come from independent keys: the lift block, the ring and the stroke do not move.

## 1 What sets each margin (chain)

Capture room (DERIVED, reproduces 500.00):
- room = (block_zc - carriage/2) - (anchor cover top + g_min) at start = (1694.69 - 30.7) - (1153.99 + 10) = 500.00.
- block_zc 1694.69 = ring mid 1750.39 (start tip 903.89 = `stop.start_z`[0] 822.84 + 81.05, + `ring.position_above_tip` 840.5 + `ring.thickness`/2 6) - `guide.ring_bracket_offset` 55.7 (expr: `ring.nut_housing_height`/2 15 + `guide.stack_clear` 10 + `guide.carriage_length`/2 30.7).
- cover top 1153.99 = `jackscrew.anchor_z` 1042.94 + 81.05 + `jackscrew.anchor_allowance` 30. `jackscrew.anchor_z` has no expr: it was set by hand so capture = 500 (gate 3g ruling 3).
- Same number as `guide.stroke` expr (park + ring - ring_bracket_offset - carriage/2 - anchor_z - anchor_allowance - stack_clear) = 630.16; `stop.height_z` = `upper.park_z` 953 - `guide.stroke` = 322.84; `upper.travel_max` = `stop.start_z`[0] - `stop.height_z` = 500 (DECLARED). Physical meaning: the block-to-cover gap at capture_end is exactly g_min 10.00.
- The stop pads (`stop.height_z`, pad top z_S 1244.39 = ring bottom at capture_end, MEASURED) set the real capture_end. So an anchor lowered by m leaves the pad, park, stroke, bore feed 24.84 alone and puts the block 10 + m over the cover at capture_end.

Lift-block rail end at top_stop (DERIVED, reproduces 5.00):
- block top at top_stop = park tip 1034.05 + 840.5 + 6 - 55.7 + 30.7 + `jackscrew.top_stop_overtravel` 5 = 1860.55 (top_stop dz 135.16 = 130.16 park + 5).
- rail top 1865.55 = `guide.rail_z`[1] 1784.50 + 81.05 = `guide.rail_z`[0] 584.50 + `guide.rail_length` 1200. Gap 5.00 = `guide.rail_end_margin` 5 (ASSUMED).
- Rail sits on the column (top 1621.05) and its top 244.5 stands on the tower (`tower.rail_overrun`); tower top 1902.55, tower height 300.0 (`tower.height_total`).

Coupling: capture room + rail end gap = 500.00 + 5.00 + 0 = fixed 5.00 budget for any block move on the bracket (`guide.ring_bracket_offset`): moving the block up x gives +x capture and -x rail end. The extra 10 mm of budget can only come from the anchor (down) or the rail (up).

## 2 Capture room options (target margin m)

| | What moves (key, old, new) | Cost | New margin |
|---|---|---|---|
| C-A anchor stack down m (PICK, m = 5) | `jackscrew.anchor_z` 1042.94 to 1037.94; `jackscrew.length` 825.72 to 830.72 (top guide held at 1868.66); `jackscrew.bar_length` 836.72 to 841.72 (stock 1000, release/gen_release.py "cut to 836.72"); `thread_start_z` 1077.94 to 1072.94; `anchor_bearing_z` 1057.94 to 1052.94; cover top 1153.99 to 1148.99; new key `guide.capture_margin` 5 (DECLARED, Sean) into the `guide.stroke` expr (`- guide.stack_clear - guide.capture_margin`) so stroke stays 630.16 | stroke 630.16 same, park 953 same, bore feed 24.84 same, capture_end 322.84 same, `core.length_capture` 500 same. Quinn-owned touched: `jackscrew.anchor_z` and his anchor top 1153.99 (Quinn's 12.4 anchor layer, gate 3g ruling 3). Moves with it: anchor_block, anchor_cover, liftmotor, loadcell_carrier, cell, loadcell_seat (x3 columns); the seat's M8 tap and clamp strip move 5 down the column. Nothing grows toward 300 (no printed part changes size). Rail position unchanged. | capture 505.00 (+5.00); block-to-cover gap at capture_end 15.00; stroke room (rail top - cover - g - carriage) 650.16 (+10) |
| C-A at m = 10 | anchor_z 1032.94; length 835.72; bar_length 846.72 (< 1000 stock); cover top 1143.99 | same keys, same Quinn item | capture 510.00 (+10.00) |
| C-B block up the bracket | `guide.ring_bracket_offset` 55.7 to 50.7 (m = 5) | top_bracket re-printed (block seat 5 up); stack_clear term in the expr must be split. Block top to ring underside today 19.0 (1744.39 - 1725.39, DERIVED), g_min 10 caps the move at 9. Costs the rail end 1:1 (5.00 to 0.00 at m = 5), so it needs C-A's budget anyway. Rejected. | capture +5, rail end -5 |
| C-C shorten capture, thin cover, lower g_min | `core.length_capture` DECLARED 500 (Quinn); cover 7 thick is a bearing cover; g_min 10 DECLARED (Quinn 12.4) | not available | rejected |

Swept clearances for C-A (arithmetic on `results/probes/step8_sweep.json` pairs and `step8_parts.json` bboxes; static group shifted down m, pose dz range [-500, 135.16] kept; a static moved down m sees the old pose dz + m):
- Gains at capture_end (anchor below top_bracket, dz -500): anchor_cover/top_bracket 17.78 to 22.1 (m 5) and 26.65 (m 10); anchor_block, loadcell_carrier / top_bracket 23.89 to 28.4 (m 5) and 33.24 (m 10); head_topbracket pairs 25.2 and 32.0 rise by about the same.
- Only pair that tightens below 20: anchor_cover/stabilizer_ring at top_stop 15.27 to 12.85 (m 5), floors at 12.00 for m >= 9.4 because the lateral gap 12.0 (= anchor_block/stabilizer_ring 12.0 at dz 130.16, MEASURED) takes over. Still >= g_min 10.
- Other tightening pairs (anchor_cover/head_stabbracket_*, roller_carrier) stay >= 31.5 (m 10).
- Lateral pass-by gaps (anchor_block, anchor_cover, liftmotor, loadcell_carrier / bottom_bracket 10.00 at dz -90, -70, +30; heads 6.0 to 6.95; jackscrew / drill_ring 7.5) are xy-limited: values unchanged, dz location moves by -m and stays inside the range. The heads at 6.0 to 6.95 are already below 10 and stay as they are (no change from this option).
- Jackscrew bar bottom 1112.99 to 1107.99: below the lowest moving part at any pose (top_bracket bottom 1168.69 at capture_end, ring 1244.39), so no new pairs.
- cleat_block, descent_arm/post/pad, tower, top_guide, tie ring do not move; their pairs are unchanged.

## 3 Lift-block rail-end options (target margin r)

| | What moves | Cost | New margin |
|---|---|---|---|
| R-A lift rails up r (PICK, r = 5) | new key `guide.lift_rail_z` = [589.50, 1789.50] z_A (lift rail z_S 670.55 to 1870.55); `guide.rail_z` stays [584.50, 1784.50] for the stabilizer rails; `tower.rail_overrun` 244.50 to 249.50; 4 lift heat-set inserts per tower (`tower.insert_hole`) at z_S 1650.55, 1710.55, 1770.55, 1830.55 (were 1645.55 ... 1825.55; count 8 per tower unchanged); lift-rail M4 taps in the column 5 up on the t -15 line (own line, 30 from the stab line) | stroke, park, bore feed, capture: unchanged. Quinn-owned: none. Tower height 300.0 unchanged (rail top 1870.55 is 32.0 under tower top 1902.55); P-12 unaffected. Rails not cut. Code: `build_parts/frame_upper.py` lines 23-25 and `build_parts/tower.py` lines 30-31, 64 take `rail_z` for both rails: split per rail; `tests/test_step8_parts.py` rail pins (bottom_z, top_z, lines 296-297) split by instance | rail end gap 10.00 (+5.00); stroke room +5 |
| R-A at r = 10 | `guide.lift_rail_z` [594.50, 1794.50] | same | +10.00 (rail top 1875.55, 27.0 under tower top) |
| R-B both rails up | `guide.rail_z` +5 | stabilizer block bottom at capture_end 671.69 (DERIVED, S-04 least 6.14) against stab rail bottom 665.55: 6.14 to 1.14 < 5. Fails. Max both-rail raise 1.14 | rejected |
| R-C block down the bracket | `guide.ring_bracket_offset` 55.7 to 60.7 | takes 5 from capture (505 to 500 again) so C-A would need 10 not 5; top_bracket re-printed; nut_cleat/top_bracket pairs re-swept (min 44.7 today, z-limited near capture_end) | +5 at the cost of the capture margin; rejected |
| R-D overtravel 5 to 0 | `jackscrew.top_stop_overtravel` | home-switch trip plus deceleration allowance (ASSUMED 5); moves park/top_stop pose, sweep dz 135.16, S-04 | rejected |

Checks for R-A:
- FreeCAD distToShape (output/step8 rail.step, top_bracket.step, fastener_heads_mov.step, drill_ring.step) at top_stop dz 135.16, lift rail raised 0, 5, 10, 15 on columns a, b, c: least gap rail/top_bracket 13.00 (lateral, identical at every raise), rail/head_topbracket 23.09, drill ring and ring heads above 23 (MEASURED). g_min 10 holds.
- Rails are not in the swept pair list (no `rail_*` static in `step8_sweep.json`), so the sweep result is unchanged; add no new pair for this option, but the rail/top_bracket 13.00 above should be recorded as a pair.
- Stabilizer rail unchanged: stab block end margins 6.14 at capture_end stay.

## 4 Margin size

- Chain at the capture gap: anchor seat, cover height, pad stack, block seat on the bracket and ring plate: 5 positions at the suite's 0.3 (`close_errors` tolerance, ASSUMED shop figure) = 1.5, plus rail seat straightness 0.283 (DERIVED, `guide.rail_seat_straightness`) = 1.8 worst case. +5 is 2.8 times that; the 0.3 build error that read 9.7 against g_min now leaves 14.7.
- Rail end: the block ends 5 under the rail top at top_stop (overtravel 5 ASSUMED already inside that figure); the stop is mechanical (nut on stop boss, stall-up 402.61 N) with sweep deflection 0.5. +5 doubles the end cushion; a block running off an HGR15 end spills its balls, so this one gets the full 5 and a +10 option is cheap (R-A at 10, no new clearance cost).
- If Sean wants 10 on capture as in the brief example: C-A at m = 10 costs the same keys, same Quinn item, tightest swept pair 12.00; bar 846.72 still under the 1000 stock.

## 5 Reruns

Pick (C-A 5 + R-A 5):
- Sweep pairs: statics anchor_block, anchor_cover, liftmotor, loadcell_carrier, loadcell_seat, jackscrew, columns a, b, c: 336 of 574 recorded pairs (318 added, 18 bracket). R-A adds none (record rail/top_bracket 13.00 as a new pair).
- Probes and tests: R2 (block end margin, S-04: lift block 5.00 to 10.00 at top_stop, stab 6.14 stays), R3 (S-03, S-01: capture room 505.00, stroke room 650.16 and 655.16 with rail up), R4 unchanged (offset 55.7 stays), rail place pins and holes per rail, tower insert holes, jackscrew bar length/place pins, anchor/loadcell pins, release `gen_release.py` bar cut 841.72, jig_test_plan rows S-03, S-04, S-11 (minimum DECLARED 5, then S-03 reads it), 6 and A-5 (bar 836.72 and 831.56 rows), step8 FCStd parity.
- Ratings: none of the 14 ids in `build_parts/step8_ratings.py` reads `jackscrew.anchor_z`, `bar_length`, `guide.rail_z`, `ring_bracket_offset` or `tower.rail_overrun` (grep). Values unchanged; `tower_stall_up` (rail side load 20 N m ASSUMED, tower.stall_moment 42.7) and `loadcell_seat_clamp` re-run only to refresh the record.
- Gameplan/DN text: Item 6 of step8.75_engineer_defects.md options 2 and 3 (offset 54.7, anchor 1041.94) are replaced by C-A and R-A; Quinn message to carry: anchor stack 5 mm lower, cover top 1148.99, nothing else of his.

## 6 Not checked

- Printed top_bracket/ring underside lateral gap for C-B (19.0 is z only, block s 253 against ring r 246.9 gives 6.1 radial; geometry not modeled).
- Bar thread run and critical speed/buckling of the 5 mm longer bar (not a rating id; free span 825.72 to 830.72, +0.6 percent).
