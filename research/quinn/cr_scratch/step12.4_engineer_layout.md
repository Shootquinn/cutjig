## Corrections to the brief

1. R 285 does not hold. The printed top-bracket flange (`printed.flange_thickness` 10, DECLARED by 3b) sits on the HGH15CA mounting face at s = R - 58 and must clear the screw (s_max 212, MEASURED) by g 10: R >= 212 + 10 + 10 + 58 = 290 (DERIVED). At 285 the gap is 5.0 (DERIVED). Ring rim and nut housing alone give 285.0 (DERIVED).
2. Option (c) R 298 with a = 0 fails: the flange face meets the nut housing (s_max 230) at gap 0.0 (DERIVED). a = 0 needs R >= 308 (DERIVED). For R < 308 the lift block and flange sit below the housing: a >= 15 + 10 + 30.7 = 55.7 (DERIVED).
3. A single rail run with the stabilizer carriage above the stabilizer passes the bottom bracket through the lift-stack band (z_S 869.5 to 1053.5, MEASURED). Stroke is then 302.14 (one block) or 271.44 (two blocks) (DERIVED). The recommended layout hangs the bottom bracket below the stabilizer. Each column then carries two rail runs: an upper run above the lift stack and a lower run below it.
4. The signed T12.4-5 rule (pure s) fires on the lower run against the side-face load-cell parts. `loadcell_clamp_low_c` s_max is 286 and `loadcell_seat_leg_c` is 288 against rail s_min 245 (DERIVED). The physical gaps are 10.0 and 22.85 (DERIVED), because those parts sit at t <= -30.
5. The 650 target is not reachable with the lift stack where it is. Best capture is 579.44 at R 290 and 596.7 at R 308 (DERIVED).

## R2-6 sizing

| Option | R | Stroke / capture | Changed keys | Tie ring, tie post | Frame alone | Descent, ears | Verdict |
|---|---|---|---|---|---|---|---|
| (a) Manager | 285 | n/a | radius, tie, ear keys | r_out 321, posts +11 | 0 % | ears deleted | fails: flange 5.0 from screw |
| (a') two runs | 290 | 704.44 / 579.44 | radius, tie, guide.*, descent.arm_z, ear keys | r_out 326, posts +16 | 0 % (925.27 both) | arm at R1 height; post and pad re-tied; ears deleted | recommended |
| (a') pure-s fallback | 290 | 704.44 / 579.44 | as (a'), b 267.54, one block + steel adapter (3b J2) | as (a') | 0 % | as (a') | if T12.4-5 stays pure-s |
| (b) stacks beside rail | 274 | 665.6 / 540.6 (1 blk); 634.9 / 509.9 (2 blk) | jackscrew.angle split from rail angle, ring notch | unchanged | 0 % | S2 azimuth +14.2 deg | estimate only; ring notch at every screw |
| (c) a = 0 | 298 | n/a | radius, tie | r_out 334 | 0 % | n/a | fails: flange 0.0 from housing |
| (c') a = 1.54 | 308 | 721.7 / 596.7 | radius, tie, guide.* | r_out 344, posts +34 | 0 % | as (a') | +17.26 stroke for +18 R; base overhang 34 |

All values DERIVED in `r2_layout.py`. "Frame alone" is the frame FE with rigid brackets. Moving R changes it by less than 0.001 % (925.2676 at 290, 925.2674 at 274), because the rail spring point and the column move together. Recommendation: (a') R 290 (DECLARED). It is the smallest R that clears the screw with a printed flange, and its stroke is limited by the anchor, not by R.

## Rails

Both runs per column sit on the inboard face: s [R - 45, R - 30] = [245, 260], t +-7.5 (DERIVED). Lengths are cut from 1200 kit rails, so the build needs six kit rails (DERIVED).

- Upper run (`rail_<x>`), z_S 1058.5 to 1839.34, length 780.84 = `guide.stroke` + overtravel 5 + one block 61.4 + 2 x 5 (DERIVED).
  - Top end: 54.16 below `bracket_guide_c` (1893.5, MEASURED) and 15 radially from the ring rim (DERIVED).
  - Bottom end: 5 above the anchor top (z_S 1053.5) and 12 outboard of it in s, 13 in 3D (DERIVED). The rail ends above the lift stack.
- Lower run (`rail_low_<x>`), z_S 90.5 to 932.74, length 842.24 (DERIVED).
  - Top end: 6.76 below the lift-motor bottom (939.5, MEASURED).
  - Bottom end: 20.5 above the foot plate (70) (DERIVED).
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

TRAVEL 704.44 mm, capture 579.44 mm, limited by `carriage_c` against `anchor_c` at `capture_end`

Formula: T = ring mid at park 1854.34 - a 55.7 - L/2 30.7 - (anchor top 1053.5 + g 10) = 704.44 (DERIVED). The clearance class is G with g_min 10 (`guide.stack_clear`, DECLARED in the overlay and on the `carriage_<x>` row). At capture_end the clearance is 10.00 (DERIVED).

The lower run allows 719.94, a margin of 15.5 (DERIVED). In z_S (DERIVED):
- capture_end tip 303.4;
- ring bottom at capture_end 1143.9, which equals the descent-pad top;
- `stop.height_z` 243.4 (z_A), `upper.travel_max` 579.44, `stop.height_range` [243.4, 373.56].

Against the 650 target the shortfall is 70.56 (DERIVED). The lever is the anchor height: each mm the anchor/motor/load-cell stack drops adds 1 mm, until the lower run limit (15.5) binds.

## Frame-path stiffness (R2)

| Path | k (N/um) | Band | Worst pose | Brackets (3), N/mm | Frame alone, N/mm | Drift at 100 N, um | Tag |
|---|---|---|---|---|---|---|---|
| ring-to-frame | 0.3431 | 0.255 to 0.357 | top_stop | 2846 | 390.1 | 291 | DERIVED |
| stabilizer-to-frame | 0.2966 | 0.184 to 0.388 | top_stop | 436.5 | 925.3 | 337 | DERIVED |

- Method: the R1 frame FE (`frame_k`), with the bracket lever negative (carriage below the load point), the spring at the rail centre radius 252.5, and path factor 1.5. Printed terms come from the 3b keys. Band: low uses the low terms plus foot krot 5e8, high uses the high terms.
- Both paths pass both bases, at the nominal value and the low band: 0.143 (`stabilizer.stiffness_min`) and 0.0892 (`stabilizer.stiffness_min_ring` at R 290) (DERIVED).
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
- The script runs in about 4 min. Word count excluding tables: 1388 (regex `\S+` on non-table lines).

## Sean-owned changes

| Key | Was | Now | Effect | Owner |
|---|---|---|---|---|
| `frame_upper.radius` | 274 | 290 | columns, foot plates, tie posts, bracket_guide out 16; base frame overhang 16 at column c | Sean |
| `frame_upper.tie_plate_r_out` | 310 | 326 | box tie ring re-drawn | Sean |
| `guide.type` | side-face rail, ring ears | inboard rail, two runs, printed brackets | rail layout | Sean |
| `guide.rail_face` | absent | inboard | R2-1 | Sean |
| `guide.rail_length` | 850 | 780.84 | upper run | Sean |
| `guide.rail_length_low` | absent | 842.24 | lower run, 2 more kit rails | Sean |
| `guide.stroke` | 600 | 704.44 | stop, pads, posts re-tied | Sean |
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
| `jackscrew.placement` | absent | inboard | R2-5 | Sean |
| `jackscrew.placement_reason` | absent | inboard holds at R 290 | R2-5 | Sean |
| `descent.arm_z` | absent | 955.04 | arm held at R1 height; post to pad 1143.9 z_S | Sean |

Also Sean-owned, outside the T12.4-6 prefixes: `loadcell.seat_leg_s`, `seat_shelf_s` and `clamp_bolt_s` each +16 with the column face.

## Problems

1. Two rail runs per column break T12.3-4, carriage_volume and T12.4-2 `bracket_spec` (one `rail_<x>` with both carriages). They need amending to read `rail` per carriage.
2. The lower run fails the signed pure-s T12.4-5. Either amend it to an (s, t) footprint check (physical gap 10.0), or use the fallback: one stab block on a steel adapter, b 267.54.
3. Capture is 579.44, short of 650.
4. Column c foot plate overhangs the base frame by 16 (y -320 against -304). The foot bolt line leaves the rail slot.
5. The crank torsion term is ASSUMED (closed-box formula, band x0.5 to x2).

## Stiffness with 3b keys

Written by `research/quinn/cr_scratch/step12.4_layout/r2_layout.py` from `3b printed_keys.yaml` (E_xy 1500, E_z 1400 MPa, 1 h factor 0.8519, material `Prusament PETG`). DERIVED.

| Path | k (N/um) | Band | Worst pose | Per bracket, N/mm | Drift at 100 N, um | vs 0.143 | vs ring split |
|---|---|---|---|---|---|---|---|
| ring-to-frame | 0.3431 | 0.255 to 0.357 | top_stop | 1897 | 291 | pass | pass (0.0892) |
| stabilizer-to-frame | 0.2966 | 0.184 to 0.388 | top_stop | 291 | 337 | pass | pass (0.0892) |


## Requirement and acceptance
