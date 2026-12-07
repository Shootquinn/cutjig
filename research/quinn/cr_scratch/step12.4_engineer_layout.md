## Corrections to the brief

1. R 285 does not hold. The printed top-bracket flange (`printed.flange_thickness` 10, DECLARED by 3b) sits on the HGH15CA mounting face at s = R - 58 and must clear the screw (s_max 212, MEASURED) by g 10: R >= 212 + 10 + 10 + 58 = 290 (DERIVED). At 285 the gap is 5.0 (DERIVED). Ring rim and nut housing alone give 285.0 (DERIVED).
2. Option (c) R 298 with a = 0 fails: the flange face meets the nut housing (s_max 230) at gap 0.0 (DERIVED). a = 0 needs R >= 308 (DERIVED). For R < 308 the lift block and flange sit below the housing: a >= 15 + 10 + 30.7 = 55.7 (DERIVED).
3. A single rail run with the stabilizer carriage above the stabilizer passes the bottom bracket through the lift-stack band (z_S 869.5 to 1053.5, MEASURED). Stroke is then 302.14 (one block) or 271.44 (two blocks) (DERIVED). The recommended layout hangs the bottom bracket below the stabilizer. Each column then carries two rail runs: an upper run above the lift stack and a lower run below it.
4. With the R1 stack height, the signed T12.4-5 rule (pure s) fired on the lower run against the side-face load-cell parts (`loadcell_clamp_low_c` s_max 286, `loadcell_seat_leg_c` 288, rail s_min 245; physical gaps 10.0 and 22.85, DERIVED). After the 3g stack shift (+79.44) no load-cell part shares z with the lower run: the seat-leg bottom is z_S 948.94 and the lower-run top 932.74 (DERIVED). The T12.4-5 rows left are `rail_c` against the screw (gap 33) and the nut housing (15), both pass pure s.
5. The 650 target is not reachable with the lift stack where it is. Best capture is 579.44 at R 290 and 596.7 at R 308 (DERIVED). Gate 3g set capture to 500 (Requirement and acceptance).

## R2-6 sizing

| Option | R | Stroke / capture | Changed keys | Tie ring, tie post | Frame alone | Descent, ears | Verdict |
|---|---|---|---|---|---|---|---|
| (a) Manager | 285 | n/a | radius, tie, ear keys | r_out 321, posts +11 | 0 % | ears deleted | fails: flange 5.0 from screw |
| (a') two runs | 290 | 704.44 / 579.44 | radius, tie, guide.*, descent.arm_z, ear keys | r_out 326, posts +16 | 0 % (925.27 both) | arm at R1 height; post and pad re-tied; ears deleted | recommended |
| (a') pure-s fallback | 290 | 704.44 / 579.44 | as (a'), b 267.54, one block + steel adapter (3b J2) | as (a') | 0 % | as (a') | if T12.4-5 stays pure-s |
| (b) stacks beside rail | 274 | 665.6 / 540.6 (1 blk); 634.9 / 509.9 (2 blk) | jackscrew.angle split from rail angle, ring notch | unchanged | 0 % | S2 azimuth +14.2 deg | estimate only; ring notch at every screw |
| (c) a = 0 | 298 | n/a | radius, tie | r_out 334 | 0 % | n/a | fails: flange 0.0 from housing |
| (c') a = 1.54 | 308 | 721.7 / 596.7 | radius, tie, guide.* | r_out 344, posts +34 | 0 % | as (a') | +17.26 stroke for +18 R; base overhang 34 |

Table values are the pre-3g sizing (R1 stack height). All values DERIVED in `r2_layout.py`. "Frame alone" is the frame FE with rigid brackets. Moving R changes it by less than 0.001 % (925.2676 at 290, 925.2674 at 274), because the rail spring point and the column move together. Recommendation: (a') R 290 (DECLARED). It is the smallest R that clears the screw with a printed flange, and its stroke is limited by the anchor, not by R.

## Rails

Both runs per column sit on the inboard face: s [R - 45, R - 30] = [245, 260], t +-7.5 (DERIVED). Lengths are cut from 1200 kit rails, so the build needs six kit rails (DERIVED).

- Upper run (`rail_<x>`), z_S 1137.94 to 1839.34, length 701.4 = `guide.stroke` + overtravel 5 + one block 61.4 + 2 x 5 (DERIVED).
  - Top end: 54.16 below `bracket_guide_c` (1893.5, MEASURED) and 15 radially from the ring rim (DERIVED).
  - Bottom end: 5 above the anchor top (z_S 1132.94 after the 3g shift) and 12 outboard of it in s, 13 in 3D (DERIVED). The rail ends above the lift stack.
- Lower run (`rail_low_<x>`), z_S 169.94 to 932.74, length 762.8 (DERIVED).
  - Top end: set by b 235 (`guide.stab_hang_offset`, DECLARED), not by the stack. It stays at 932.74, now 86.2 below the lift-motor bottom (1018.94 after the shift; 6.76 before) (DERIVED). With the motor 79.44 higher, b_min falls from 233.24 to 153.8 (DERIVED); b is kept at 235.
  - Bottom end: 99.94 above the foot plate (70) (DERIVED); the bottom end follows capture_end.
  - Mounting is M4 into the column face on the 60 pitch, as R1.

## Jack screws

The jack screws are inboard (`jackscrew.placement` inboard, DECLARED). Gaps to the rail s_min 245 (DERIVED):

| Part | s_max | Gap to rail |
|---|---|---|
| screw | 212 | 33 |
| nut housing | 230 | 15 |
| anchor | 233 | 12 |

The screw cannot move inboard. The drill bevel r 168.32 + g 10 + stop-sleeve r 25 = 203.32 (DERIVED) sits just under r_j 205.

## Printed brackets

Both brackets are PETG (`printed.material`) and print flange-down, with s along printer Z and the load plane in XY (`*.print_orientation`, DECLARED). The joint to the block is 4 x M4 per block into the HGH15CA 26 x 26 face, heads counterbored. The ring and stabilizer sides use M5 through-bolts with washer plates (3b).

**Top bracket.**
- Shape: a flange s 222 to 232 (t_f 10) on one block, a bar across t +-59.7 under the nut housing (10 below it), and two feet at s 190 to 222 and |t| 35 to 59.7, bolted through the ring (DERIVED).
- Radial flexure: carried as two 5 mm blades in the feet. Radial stiffness is 1150 N/mm and tangential 4956 N/mm (DERIVED); the R1 spring-steel blade role is kept.
- Blocks: one. 3b allows one block at a <= 150, and a is 55.7.
- OBB 42 x 80.4 x 119.4 (DERIVED).

**Bottom bracket.**
- Feet: on the stabilizer underside at s 125 to 163, |t| 35 to 59.7, straddling the camera (DERIVED).
- Body: a closed box 119.4 (t) x 38 (s) with 6 mm walls, running down beside the lift stack.
- Crank: a closed box out to a flange on both blocks, pair centre b 235 below the stabilizer mid-plane (DERIVED).
- Radial flexure: the body bending in s, 114.8 N/mm (DERIVED), replaces the blade.
- Blocks: two. 3b fails one block under a printed flange at this lever (148 against 130 N/mm needed, with slip within a month).
- OBB 107 x 119.4 x 275.7 (DERIVED).

**col_box, column c (analytic, DERIVED).**

| Part | s | t |
|---|---|---|
| rails | [245, 260] | +-7.5 |
| carriages | [232, 255.7] | +-17 |
| top bracket | [190, 232] | +-59.7 |
| bottom bracket | [125, 232] | +-59.7 |
| jack-screw stack (screw to anchor) | [177, 233] | |

Every new-part pair holds g_min 10 at all five poses, except the designed C contacts and the 4.3 block-over-column gap (R1 basis) (DERIVED, log).

## Travel (R2)

TRAVEL 625.00 mm, capture 500.00 mm, limited by `carriage_c` against `anchor_c` at `capture_end`

Gate 3g (human, 2026-12-07): capture max 500. The anchor / lift motor / coupling / load-cell stack moves UP by 79.44 = 579.44 - 500 (DERIVED). Anchor top z_S 1053.5 -> 1132.94; `jackscrew.anchor_z` 963.5 -> 1042.94 (z_A).

Formula: T = ring mid at park 1854.34 - a 55.7 - L/2 30.7 - (anchor top 1132.94 + g 10) = 625.00 (DERIVED). The clearance class is G with g_min 10 (`guide.stack_clear`, DECLARED in the overlay and on the `carriage_<x>` row). At capture_end the clearance is 10.00 (DERIVED). The top-bracket flange bottom sits at the carriage bottom, so `top_bracket_c` against `anchor_c` ties at 10.00. Every other stack clearance is constant with stroke or larger (log, fixed-vs-moving check).

Re-tied with the stack (+79.44 in z): `screw_end`, `anchor`, `bracket_anchor`, `liftmotor`, `coupling`, `coupling_sleeve`, the load-cell group (`loadcell.cell_z`, `foot_z`, `web_z_top`, `carrier_bolt_z`, `seat_leg_z`, `seat_shelf_z`, `clamp_bolt_z`), `jackscrew.thread_start_z` 1077.94, `descent.arm_z` 1034.48. `jackscrew.top_guide_z` stays 1863.5, so `jackscrew.length` 900 -> 820.56 and the drawn bar (screw_end bottom to guide top) 911.00 -> 831.56 (DERIVED).

The lower run allows 719.94, a margin of 94.94 (DERIVED). In z_S (DERIVED):
- capture_end tip 382.84;
- ring bottom at capture_end 1223.34, which equals the descent-pad top; post from the arm top 1114.48 to the pad underside 1211.34;
- `stop.height_z` 322.84 (z_A), `upper.travel_max` 500.0, `stop.height_range` [322.84, 453.0].

Clearances after the shift (log, analytic, column c): no pair below g_min 10. Changes against the pre-3g run: `loadcell_clamp_low_c` / `rail_low_c` 10.00 -> 25.26; `loadcell_clamp_c` / `rail_low_c` 10.68 -> above 40; `bottom_bracket_c` / `descent_arm_c` 10.76 -> 11.21; `liftmotor_c` / `stab_carriage_c` 13.20 -> above 40. The stabilizer ring passes the stack at plan gaps 11.05 (load-cell foot), 11.33 (descent arm), 12.00 (anchor), unchanged in plan from R1.

## Frame-path stiffness (R2)

| Path | k (N/um) | Band | Worst pose | Brackets (3), N/mm | Frame alone, N/mm | Drift at 100 N, um | Tag |
|---|---|---|---|---|---|---|---|
| ring-to-frame | 0.3431 | 0.255 to 0.357 | top_stop | 2846 | 390.1 | 291 | DERIVED |
| stabilizer-to-frame | 0.2966 | 0.184 to 0.388 | top_stop | 436.5 | 925.3 | 337 | DERIVED |

- Method: the R1 frame FE (`frame_k`), with the bracket lever negative (carriage below the load point), the spring at the rail centre radius 252.5, and path factor 1.5. Printed terms come from the 3b keys. Band: low uses the low terms plus foot krot 5e8, high uses the high terms.
- Both paths pass 0.143 (`stabilizer.stiffness_min`) at the nominal value and the low band (DERIVED).
- The 3g stack shift changes nothing in this table: the worst pose is top_stop, a and b are unchanged, and the frame FE reads the carriage heights only (DERIVED, rerun 2026-12-07).
- Per-bracket need for 0.143: stabilizer 112.8 N/mm, ring 150.5 N/mm. Built: 291.0 and 1897.4 N/mm. With 1000 h moduli on the printed terms: 224.1 and 1493.9 N/mm (DERIVED).
- The bottom bracket's crank torsion (45 %) and body bending (36 %) govern it.

## Link

Keep 3 x M8, tension only (DECLARED). The link carries the hung stabilizer weight, so the printed brackets see only lateral cutting load and no sustained load. That is the 3b basis for the 1 h modulus and the creep check. No bracket stands in the rod path; the rods are 60 deg from each bracket.

## Seat legs (item 8)

`receiver_seat.angle_leg_side` (DERIVED, analytic; support inner face x 82):

| Case | Contact | Extent | Area each |
|---|---|---|---|
| inboard | horizontal leg x 52 to 82 bears on the spigot underside | \|y\| <= 60.79 | 2363 mm2 |
| outboard | vertical leg x 79 to 82 touches the spigot rim (r 80) at z_S 48, overlap 1.0 | \|y\| <= 12.61 | 16.8 mm2 |

The outboard case is a line contact on the rim edge, with no bearing seat.

## Candidate files

- `step12.4_layout/overlay_keys_R2.yaml`: every leaf carries source and status. Stale downstream exprs are re-set, including the ring-ear keys, which are tagged NO ROLE.
- `step12.4_layout/design_rows_R2.yaml`: rows for rails (upper and lower), carriages, brackets (multi-prism `bodies`), the descent arm and post (z re-tie), and the links. `delete:` holds 15 ids (ring_ear, stab_ear, stab_plate, stab_post, stab_top x 3).
- Gate 3g: `stabilizer.stiffness_min_ring` removed from `overlay_keys_R2.yaml`; the load-cell z keys and `jackscrew.anchor_z`, `length`, `thread_start_z` added.
- The script runs in about 4 min. Word count excluding tables: 2270 (regex `\S+` on non-table lines).

## Sean-owned changes

| Key | Was | Now | Effect | Owner |
|---|---|---|---|---|
| `frame_upper.radius` | 274 | 290 | columns, foot plates, tie posts, bracket_guide out 16; base frame overhang 16 at column c | Sean |
| `frame_upper.tie_plate_r_out` | 310 | 326 | box tie ring re-drawn | Sean |
| `guide.type` | side-face rail, ring ears | inboard rail, two runs, printed brackets | rail layout | Sean |
| `guide.rail_face` | absent | inboard | R2-1 | Sean |
| `guide.rail_length` | 850 | 701.4 | upper run | Sean |
| `guide.rail_length_low` | absent | 762.8 | lower run, 2 more kit rails | Sean |
| `guide.stroke` | 600 | 625.0 | capture 500; stop, pads, posts re-tied | Sean |
| `guide.ring_bracket_offset` | 0 | 55.7 | lift block below the ring | Sean |
| `guide.stab_hang_offset` | absent | 235 | stab blocks below the stabilizer | Sean |
| `guide.stack_clear` | absent | 10 | limiting-pair g_min | Sean |
| `guide.lift_block_count` | absent | 1 | one lift block | Sean |
| `guide.k_lift_yaw` | absent | 25785.7 | stiffness term | Sean |
| `guide.k_stab_couple` | absent | 9723.8 | stiffness term | Sean |
| `guide.k_frame_ring` | 391.45 | 390.10 | stiffness term | Sean |
| `guide.k_frame_stab` | 534.87 | 925.27 | stiffness term | Sean |
| `guide.stiffness_ring_frame` | 0.368551 | 0.343076 | path k | Sean |
| `guide.stiffness_stabilizer_frame` | 0.152047 | 0.296570 | path k | Sean |
| `guide.k_ring_ear` | 5048.23 | 2457.6 | NO ROLE (ears deleted) | Sean |
| `guide.k_stab_ear` | 13886.28 | 10882.02 | NO ROLE | Sean |
| `ring.ear_s_out` | 291 | 307 | NO ROLE | Sean |
| `ring.ear_theta_offset` | 11.95 | 11.31 | NO ROLE | Sean |
| `jackscrew.anchor_z` | 963.5 | 1042.94 | stack up 79.44 (3g); motor, coupling, sleeve, bracket_anchor follow by expr | Sean |
| `jackscrew.anchor_bearing_z` | 978.5 | 1057.94 | expr, follows anchor_z | Sean |
| `jackscrew.length` | 900 | 820.56 | top_guide_z held 1863.5; drawn bar 831.56 (was 911.00) | Sean |
| `jackscrew.thread_start_z` | 998.5 | 1077.94 | with the anchor | Sean |
| `jackscrew.placement` | absent | inboard | R2-5 | Sean |
| `jackscrew.placement_reason` | absent | inboard holds at R 290 | R2-5 | Sean |
| `descent.arm_z` | absent | 1034.48 | arm at R1 height + 79.44 with the stack; post to pad 1223.34 z_S | Sean |

Also Sean-owned, outside the T12.4-6 prefixes: `loadcell.seat_leg_s`, `seat_shelf_s` and `clamp_bolt_s` each +16 with the column face; `loadcell.cell_z` [984.94, 1006.94], `foot_z` [1012.94, 1022.94], `web_z_top` 1065.94, `carrier_bolt_z` [1047.94, 1060.94], `seat_leg_z` [888.94, 978.94], `seat_shelf_z` [958.94, 978.94], `clamp_bolt_z` [903.94, 963.94], each +79.44 (3g). `stop.height_z` 322.84 and `upper.travel_max` 500 follow by expr.

## Problems

1. Two rail runs per column break T12.3-4, carriage_volume and T12.4-2 `bracket_spec` (one `rail_<x>` with both carriages). They need amending to read `rail` per carriage.
2. Closed at 3g: T12.4-5 becomes an (s, t) footprint check (orchestrator), no fallback adapter. After the stack shift the lower run shares no z with the load-cell parts.
3. Closed at 3g: capture 500 (human).
4. Column c foot plate overhangs the base frame by 16; 10 of 12 foot bolts leave their slots (Column c foot (for Sean)). Pending human.
5. The crank torsion term is ASSUMED (closed-box formula, band x0.5 to x2).

## Column c foot (for Sean)

Base frame (params, DECLARED): base plate y +-304; c-side rail y -304 to -244, top slot lines y -289 and -259; plate supports at x +-112, ends y -234 (T-nut held 12.5 inside: |y| <= 221.5).

| | R 274 (R1) | R 290 (R2) |
|---|---|---|
| column tube y | -304 to -244 | -320 to -260 |
| foot_c plate 220 x 130 x 10, y | -304 to -174, flush with the plate edge | -320 to -190 if it moves with the column |
| overhang past the base plate and rail outer face | 0 | 16 (220 x 16 strip, unsupported) |
| 8 rail bolts (x +-60, +-90) | y -289, -259, on the slots | y -305 (off the base plate), -275 (between slots): all 8 lose their slot |
| 4 plate-support bolts (x +-97) | y -214, -189 | y -230 (4 from the support end, under 12.5): 2 lose; y -205 holds |
| column centre to bolt-group centroid (y -249.83) | 24.17 | 40.17 |

All DERIVED from `frame_upper.foot_c_*` and `frame_upper.radius`. 10 of 12 bolts lose engagement.

Fix options:
1. Re-drawn plate, bolts on the existing slots. Plate 220 x 146 x 10, y -320 to -174; bolt holes stay at y -289 / -259 (rail) and -214 / -189 (supports), tied to the base rail, not to `frame_upper.radius`. Changes: `foot_c_plate_y` 130 -> 146, mass 2.245 -> 2.521 kg, bolt-row key re-sourced; the outer 16 of the plate overhangs the base edge unbolted; column-to-centroid offset 40.17 (24.17 in R1), so S6-13 foot SF (2.54 in R1) is rerun. No base-frame change.
2. Base frame out 16 on the c side. c-side rail centre y -274 -> -290 (slots -305, -275), end members 488 -> 504, plate supports lengthened at the c end so the T-nut at y -230 sits 12.5 inside (support end <= -242.5; 468 -> 484 with the plate), base plate 608 -> 624 in y (asymmetric by 8 about the drill axis; 640 and both rails out 16 keep it symmetric, end members 520). Foot plate and its 12 bolts move with the column unchanged; S6-13 unchanged. Changes Sean's base cut list and `icd.footprint_y`.
3. Same plate, re-drilled. The 220 x 130 plate moves with the column (y -320 to -190). Both rail slot lines lie under it, so the 8 rail bolts go back on y -289 / -259 (column centre + 1 / + 31). Of the support bolts only the y -214 row fits (the -189 row falls 1 outside the plate edge): 2 bolts. Changes: hole pattern only, 12 -> 10 bolts, centroid y -262.0, column offset 28.0; S6-13 rerun on 10 bolts; the outer 16 overhangs the base edge unbolted. No new part, no base-frame change.

Columns a and b: foot plates 90 (x) x 210 (y) over the end members (x 202 to 262, slot lines x 217, 247). The column centre moves (237.29, 137.0) -> (251.15, 145.0). Plate x 206.15 to 296.15 and y 40 to 250 stay on the base plate (edges x 322, y 304): no overhang. Affected in two numbers, both holes re-drilled with the column:
- slot line x 217 lands 10.85 from the plate inner edge (24.71 in R1); widening the plate inboard by 14 (x 192.15 to 296.15) restores 24.85;
- outer bolt row y 235 sits 9 from the end-member end (y 244); R1 had 17. Rows at +-60 / +-82 put it at 227 (17).
All DERIVED.

## Stiffness with 3b keys

Written by `research/quinn/cr_scratch/step12.4_layout/r2_layout.py` from `3b printed_keys.yaml` (E_xy 1500, E_z 1400 MPa, 1 h factor 0.8519, material `Prusament PETG`). DERIVED.

| Path | k (N/um) | Band | Worst pose | Per bracket, N/mm | Drift at 100 N, um | vs 0.143 |
|---|---|---|---|---|---|---|
| ring-to-frame | 0.3431 | 0.255 to 0.357 | top_stop | 1897 | 291 | pass |
| stabilizer-to-frame | 0.2966 | 0.184 to 0.388 | top_stop | 291 | 337 | pass |


## Requirement and acceptance

Gate 3g rulings, 2026-12-07:

| # | Ruling | By |
|---|---|---|
| 1 | APPROVED option (a'): `frame_upper.radius` 290, `frame_upper.tie_plate_r_out` 326 | human |
| 2 | APPROVED two rail runs per column (6 kit rails) | human |
| 3 | Capture max 500. Anchor / lift motor / coupling / load-cell stack moves up 79.44; travel 625.00, capture 500.00; limiting pair `carriage_c` against `anchor_c` at capture_end, 10.00 (tie: `top_bracket_c` flange, 10.00) | human |
| 4 | PETG stays the calculation basis; material not raised again | human |
| 5 | No requirement split: both paths gate on `stabilizer.stiffness_min` 0.143; `stabilizer.stiffness_min_ring` removed | orchestrator |
| 6 | T12.4-5 becomes an (s, t) footprint check (Software Engineer amends the test); no fallback adapter | orchestrator |
| 7 | Tests amended for two rails per column (Software Engineer) | orchestrator |

Acceptance on the 3g rerun (DERIVED, `r2_layout.py`, log ends `SENTINEL r2_layout.py done`): capture 500.00, stroke 625.00; no new-part pair and no fixed-vs-moving pair below g_min 10 (except the designed 4.3 block over the column face); ring-to-frame 0.3431 and stabilizer-to-frame 0.2966 N/um against 0.143, low band 0.255 and 0.184.

Pending human, unchanged in the files:
1. `receiver_seat.angle_leg_side`: kept inboard (current key value).
2. Column c foot plate and base-frame overhang (Column c foot (for Sean), options 1 to 3).
3. Bottom-bracket crank torsion term (`bottom_bracket.k_crank`, ASSUMED, band x0.5 to x2; 45 % of the stabilizer bracket compliance).
