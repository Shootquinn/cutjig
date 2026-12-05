## Corrections to the brief

1. **TMP and runs.** D:\Unleashed Robotics\_scratch\cutjig\tmp held 2 entries before and 2 after (MEASURED). There was no check_sketch run of any kind, because a `--only` run writes docs/sketches/wip/fixtures/controls_results_partial.json whatever `--wip-dir` says (check_sketch.py l.1259, output_path). Two in-process reads ran against the live tree, both in D:\Unleashed Robotics\_scratch\cutjig\open2\l8t\:
   - blk.py (blk.log): anchor place and carrier plan_poly in (s, side*t), S1, S2, S3, S6; the S3 anchor_c section_u pieces.
   - crop.py (crop.log, s3_anchor.png): S3 capture_end figure, built in memory, cropped to scratch.

   Control results are quoted from the Engineer's logs: l7/logs/ctl_sel.log (live) and red_l7.log (pre-L7 tree). No process stopped.
2. **Frame.** s is radial along jackscrew.angle [30, 150, 270] (b, a, c). t is positive on the cell side (loadcell.side [-1, 1, -1]). Block coordinates put the screw axis at s 0, t 0. z is in z_A.

## 1 Items

| # | Status | Evidence |
|---|---|---|
| FIX 1 carrier tapped holes vs anchor block bores (now the L6d M4 pattern) | **CLOSED** | **Pattern** (live keys, ASSUMED): carrier_bolt_s 23.5, carrier_bolt_z [980.5, 993.5], carrier_bolt_d 4, carrier_bolt_drill [3.3, 13] (drill end at \|t\| 8), anchor_block_length 56, anchor_bearing_od 26 over z 982.5 to 998.5, M3 standoffs at (+-15.5, +-15.5). **Hand values** (DERIVED): (B1) seat: hypot(23.5, 8) - 13 - 1.65 = 10.17. The true cylinder wall is 10.27, at (21.85, 8); the clause reads low by 0.10, the safe side. (B2) M3: 23.5 - 2.0 - 15.5 - 1.5 = 4.50 in plan for any M3 depth (hole axes cross, M4 along t and M3 along z). (B3) end: 28 - 23.5 - 2.0 = 2.50. Upper hole top 995.5 sits 3.0 under the cover joint at 998.5. Lower hole bottom 978.5 sits 3.0 over the block underside at 975.5. **Clauses:** checks_s2.s2_11 F11 to F13 match my B1 to B3 sign for sign, re-targeted to M4: F11 runs on rows whose hole band meets the bearing band, F12 takes the plan wall or a drill end short of the standoff, F13 reads anchor_block_length / 2. S2 r16 reason "seat wall 10.17, M3 wall 4.50, end wall 2.50 mm" agrees with the hand values (MEASURED, wip/s2_checks_r16.json). S2-11-Z clean. B9, B10 and B11 fire 1 each, match yes (ctl_sel.log). On the pre-L7 tree B9 reads clean and B10, B11 error (red_l7.log), so all three are shown red. **Placement and sense** (MEASURED, blk.log): anchor_a, _b, _c place r 177 to 233, half_width 21, z 975.5 to 1005.5 in S1, S2, S3 and S6. bracket_anchor_a, _b, _c read s 177.00 to 233.00, side*t 21.00 to 33.00, z 945.5 to 998.5 in all four. Pad face to block flank at side*t 21 is a touching face. S3 anchor_c section_u (u = -205 -+): outer pieces -233 to -215 / -218 / -213 and inner pieces -195 / -192 / -197 to -177, at the D20, D26 and D16 bore walls in their z bands. The outer face is at u -233 (r 233, -u radial at theta 270). Web c sits at x -33 to -21. That is behind the plane for the +X viewer and inside 0 > x >= -60, so `section_class: beyond` has the right sense. s3_anchor.png shows the 56 cut block 11 off column c (u -244) and the label clear. |
| NOTE 1 T-slot neck (cable legs) | **CLOSED (retired)** | 0 loadcell_cable rows in s1, s2, s3, s6 specs, s2_plan.py and checks_s2.py. cable_route_*, cable_face and cable_off_footprint appear only in retirement text (proposed_params l.675, s2_spec not_drawn l.130). The text route names the T-slot as available. No drawn route remains to check. |
| NOTE 2 counterbore in the web free length | **CLOSED** | No counterbore in any carrier text ("no counterbores" in S1, S2, S3, S6 and loadcell.carrier_bolts). Lower hole edge z 978.5 sits 3.0 above the free-length top at 975.5 (DERIVED). The DIN 7984 M4 head (D7) bears on the web face at z 977.0 to 984.0, 1.5 above the free length, outside the web material (t 33 to 35.8). |

## 2 New findings (fix pass and L6d only)

**Verdict on new items: NOTE (2), no FIX.**

| # | Finding | Measurement |
|---|---|---|
| NOTE 1 | **Cover fasteners against the carrier holes.** The bolted cover (56 x 42 x 7) has no declared screw pattern (grep: no cover screw key or text in proposed_params or s3_spec). L6d puts the upper carrier holes in the new s-end material: \|s\| 21.5 to 25.5, t 8 to 21 on the cell side, z 991.5 to 995.5, which is 3.0 under the cover joint. A cover screw tapped down from z 998.5 at \|s\| about 23.5 on the cell side with 2d engagement reaches z of about 988, so it crosses that volume. | Owner: the Designer, when the cover screws are declared. Put them on the t < 0 half or at \|s\| <= 19. Add a clause beside F11 to F13: plan wall from each cover-screw hole to each carrier hole >= w_min, or cover-hole bottom above z_h + r_M + w_min. |
| NOTE 2 | **F11 premise edges.** (a) t_end = hw - dl is not clamped at 0. If the drill runs past the screw axis plane (dl > 21), hypot(bs, t_end) overstates the wall. The nearest point is then at t 0: bs - r_d - 13. (b) When no row meets the bearing band, all([]) passes F11 and reports "wall 0". At live values (dl 13, upper row in band) neither edge is reached. | Remedy (Software Engineer, next S2-11 edit): `t_end = max(hw - dl, 0)`. Fail F11 with "no row in the bearing band" when a hole band touches the D20 or D16 bore band and w_seat is empty, or test those bores with their own radii. |

The zero-margin F12 and F13 (4.50 against 4.5, 2.50 against 2.5, minimums equal to the design walls) are the Engineer's item 5.1, already with the Designer. The minimums still need to come from a requirement, not from the current geometry.

## 3 Manufacturability

The fix pass and L6d add no part and no operation beyond the Engineer's item 5.8 list: block and cover from 14 longer stock, +1 flank setup, +4 blind M4 tapped holes per anchor, carrier 4 plain 4.5 holes with the counterbores removed. One unlisted dependency: the cover screws (undeclared before and after) now have a keep-out on the cell-side s ends (NOTE 1). That is a placement constraint, not an added operation.

## 4 Verdict

**SIGNED.** FIX 1, NOTE 1 and NOTE 2 are closed. New NOTE 1 (cover-screw keep-out) and NOTE 2 (F11 premise edges) go forward as next-revision NOTEs.

## 5 Gameplan lines to change

none
