# Step 1.6 (a) The Designer: S5 stock map params review, member table and placement (sean, 2026-12-05, spawn p1)

## Corrections to the brief

1. The brief says the detail 1.6 text holds the stale values 1975.40 / 1987.40. That is no longer true: gameplan l.429 now reads "columns a, b, c 1965.40 each", rewritten at the open save point (MEASURED, grep 2026-12-05). The stale copies left are in the Progress Log (l.800) and the S6-6 row (l.381). Both are history, and S5 reads neither.
2. Task 4 lists the block-out columns "part, qty, stock, finished size, rough cut". S5-4 (gameplan l.440) compares part, quantity, stock and finished size only. The rough cut is shop text with no key behind it, so the bought table carries it as text and no check reads it.
3. Block-out row 2 cites `frame_upper.tie_joint_stiffness` as the source of the 40 mm stub. The stub length comes from the box geometry instead: `frame_upper.tie_box_height` 50 - 2 x `frame_upper.tie_flange_thickness` 5 = 40 (DERIVED). The new key `stockmap.stub_length` (section 3) carries that expression. The value agrees, so S5-4 passes either way.
4. Three member classes that STOP S5-0 item 2 puts on the map are named on no block-out hold-list line: the stop sleeves (`stop_sleeve_*`), the descent-stop posts (`descent_stop_post*`) and the home-switch brackets (S3 `not_drawn`). Hold rows l.31 and l.32 read "Released by 2.L acceptance". 2.L was accepted on 2026-12-04, but the sheet was not reissued, and no stock line exists for the parts those rows release (MEASURED, docs/blockout/blockout_2026-12-04.md l.31 to 40). These parts are listed below as "held, no stock on file" against the nearest line, with the gap stated.
5. Shape text for the bracket arms: S1 and S6 say "30-6060 stub", and S3 and S6 add "cut lengthwise". S2 `bracket_guide_c` says "radial 60-wide strip" and names no material. The geometry is the same in all four (place r 226 to 244, half_width 30, z 1845.5 to 1875.5; MEASURED, spec rows).
6. The CONTEXT puts new S5 keys into the overlay, while step1.6_manager_open.md P2 gives the overlay keys to the Engineer at (b). I set the key names and values here and dry-ran the exact block in the live overlay (section 3: K2 controls clean, --stale 0 differences, --fast clean). I then restored `docs/sketches/proposed_params.yaml` byte for byte (cmp equal), so the overlay is unchanged and the Engineer pastes the block at P2.

## 1 Member table

Stock classes: **OH** = on-hand 30-6060 length. **BR** = bought raw stock (block-out row n). **BC** = bought component. **HLD** = held, no stock on file (hold-list line l.n of docs/blockout/blockout_2026-12-04.md). **OUT** = outside the map.

Each column is one piece covering two rows: `frame_upper_k` (z_A 22 to 1935.5) and `tie_post_k` (1935.5 to 1987.4). For a and b, 22 = `base.plate_thickness` + `frame_upper.foot_plate_thickness` and 1935.5 = 12 + `member_length` 1923.5. For c the top is `member_length_rail` 1935.5. 1913.5 + 51.9 = 1965.40 (DERIVED).

| # | Spec row id(s) | Member | Qty | Class | Section | Cut length: expression = value | Source keys | Whole / cut | Drawn by | Chosen by |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `base_frame` (pieces `rail`) | base frame side rail along X | 2 | OH 644 | 30-6060 | `frame.members` rail cut_mm = 644 (= `icd.footprint_x`) | frame.members, icd.footprint_x | whole | S1, S2, S3 | Design Notes 7; params frame.members (ASSUMED roles) |
| 2 | `base_frame` (pieces `end`) | base frame end member between the rails | 2 | OH 488 | 30-6060 | `icd.footprint_y` - 2 `profile.width` = 488 | frame.members, icd.footprint_y, profile.width | whole | S1, S2, S3 | Design Notes 7 |
| 3 | `base_frame` (pieces `plate_support`) | base plate support cross member at x +-112 | 2 | OH 468 | 30-6060 | `frame.members` plate_support cut_mm = 468 (10 short of the 488 gap at each end, DERIVED; joint form on Quinn's Step 6 definition) | frame.members, frame.support_x | whole | S1, S2, S3 | Design Notes 7 |
| 4 | `bracket_guide_a`, `_b`, `_c` | top-guide bracket arm | 3 | OH 728 (#1), **flagged** | 30-6060, ripped to 30 tall | `stockmap.arm_length` = `frame_upper.radius` - `profile.width`/2 - `jackscrew.pitch_radius` - `jackscrew.nut_flange_od`/2 = 18; rip to `jackscrew.guide_allowance` 30 | frame_upper.radius, profile.width, jackscrew.pitch_radius, jackscrew.nut_flange_od, jackscrew.guide_allowance | cut + rip | S1 (a, b), S2 (a, b, c), S3 (c), S6 (c) | Designer M1 r2 F2 (S1 r2, T2-b); Design Note 53 (6) |
| 5 | `frame_upper_a` + `tie_post_a`, `frame_upper_b` + `tie_post_b`, `frame_upper_c` + `tie_post_c` | steel-tube column, one tube each | 3 | BR row 1 | tube 60 x 60 x 4 | `stockmap.column_length` = `frame_upper.top_tie_z` - `base.plate_thickness` - `frame_upper.foot_plate_thickness` = 1987.4 - 12 - 10 = 1965.40 | frame_upper.top_tie_z, base.plate_thickness, frame_upper.foot_plate_thickness | saw cut | S1 (a, b), S2, S3, S6 | Design Note 37 addendum "Steel tube + tie plate", C4; 47 addenda (a), 3 (i); R2-4 |
| 6 | `top_tie_plate` (pieces `stub_a/_b/_c`) | column-top stub inside the box tie ring | 3 | BR row 2 | tube 60 x 60 x 4 | `stockmap.stub_length` = `frame_upper.tie_box_height` - 2 `frame_upper.tie_flange_thickness` = 40 | frame_upper.tie_box_height, tie_flange_thickness | saw cut | S1, S2, S6 (tie_post shape text) | Design Note 37 addendum "Adopt box ring"; Designer P2f2 sign-off R5 |
| 7 | `top_tie_plate` (pieces `flange_top`, `flange_bottom`) | tie ring flange | 2 | BR row 3 | S355 plate 5 | annulus OD 2 `tie_plate_r_out` = 620, ID 2 `tie_plate_r_in` = 400 | frame_upper.tie_plate_r_in, tie_plate_r_out, tie_flange_thickness | blank | S1, S2, S6 | Design Note 37 addendum "Adopt box ring" |
| 8 | `top_tie_plate` (piece `web_inner`) | tie ring inner web | 1 | BR row 4 | strip 3 | 2 pi (`tie_plate_r_in` + `tie_web_thickness`/2) = 1266.06 developed, 40 high (`tie_box_height` - 2 flange) | tie_plate_r_in, tie_web_thickness, tie_box_height, tie_flange_thickness | saw cut, rolled | S1, S2, S6 | as row 7 |
| 9 | `top_tie_plate` (piece `web_outer`) | tie ring outer web | 1 | BR row 5 | strip 3 | 2 pi (`tie_plate_r_out` - `tie_web_thickness`/2) = 1938.36 developed, 40 high | tie_plate_r_out, tie_web_thickness, tie_box_height, tie_flange_thickness | saw cut, rolled | S1, S2, S6 | as row 7 |
| 10 | `foot_plate_a`, `foot_plate_b` | column foot plate a, b | 2 | BR row 6 | steel plate 10 | `foot_plate_y` x `foot_plate_x` = 210 x 90 | frame_upper.foot_plate_x, _y, _thickness | blank | S1, S2, S6 | Design Note 47 addendum (a); R2-10 |
| 11 | `foot_plate_c` | column foot plate c, bridging the notch | 1 | BR row 7 | steel plate 10 | `foot_c_plate_x` x `foot_c_plate_y` = 220 x 130 | frame_upper.foot_c_plate_x, _y | blank | S2, S3, S6 | Design Note 47 addendum 3 (i); R2-10 |
| 12 | `base_plate` | base plate with two column notches | 1 | BR row 8 (material not set, shop note 1) | plate 12 | `icd.footprint_x` x `icd.footprint_y` = 644 x 608, notch `base.column_notch` 70 x 65 | icd.footprint_x, icd.footprint_y, base.plate_thickness, base.column_notch | blank | S1, S2, S3, S4 | ICD; Quinn Step 6 base |
| 13 | `hanger_90_30`, `hanger_90_150`, `hanger_210_150`, `hanger_210_270`, `hanger_330_270`, `hanger_330_30` | hexapod strut tube | 6 | BR row 9 | tube 48.3 x 4.0 | `hanger.strut_length` = 750.47 node to node (DERIVED); tube length set by the held end fittings, rough 800 | hanger.strut_od, strut_wall, strut_length, strut_count | saw cut | S1, S2 (two), S6 | R2-14 B; Design Note 46 D9 B; 47 addendum 4 (m) |
| 14 | `rail_a`, `rail_b`, `rail_c` | HGR15 profile rail | 3 | BC (vendor cut to length) | HGR15 | rail_k z_max - z_min = (park tip - capture_end tip) + `guide.carriage_length` + `jackscrew.top_stop_overtravel` + 2 `guide.rail_end_margin` = 851.40 (MEASURED, z_A 995.64 to 1847.04; pose-evaluated, so no single-key expression) | guide.carriage_length, guide.rail_end_margin, jackscrew.top_stop_overtravel, pose tips | cut by vendor | S1 (a, b), S2, S6 | R2-4; Design Note 37 B2 |
| 15 | `carriage_a`, `carriage_b`, `carriage_c` | HGH15CA carriage | 3 | BC "bought HGH15CA" | catalogue | none | guide.carriage_* | whole (catalogue) | S1 (a, b), S2, S6 | R2-4 |
| 16 | `ring_ear_a`, `ring_ear_b`, `ring_ear_c` | ring ear | 3 | OUT "ring body (upper assembly), outside the stock map" | one body with the ring | none | ring.ear_* | n/a | S1 (a, b), S2, S6 | R2-4; Design Note 53 (4) |
| 17 | `anchor_a`, `_b`, `_c` | fixed-anchor block 56 x 42 x 23 with bolted cover 56 x 42 x 7 | 3 + 3 | HLD l.38 (motor model) | block and plate, material not on file | `jackscrew.anchor_block_length` x `anchor_block_width` x `anchor_allowance` = 56 x 42 x 30 (block plus cover) | jackscrew.anchor_block_*, anchor_allowance | n/a | S1, S2, S3, S6 | R2-2; Design Note 50 addendum |
| 18 | `guide_a`, `_b`, `_c` | top-guide block D42 x 30 | 3 | HLD l.38 | round bar, material not on file | D `jackscrew.nut_flange_od` 42 x `guide_allowance` 30 | jackscrew.nut_flange_od, guide_allowance | n/a | S1, S2, S3, S6 | R2-2 |
| 19 | `stop_sleeve_a`, `_b`, `_c` | top stop sleeve D50 / D45 with D50 x 5 top plate | 3 | HLD, **no hold-list line names it** (nearest l.38) | tube D50 x 2.5 + plate 5 | length from the park stack (S1, S2, S3 z_rule), not a single key | jackscrew.stop_sleeve_od, _id, top_stop_overtravel | n/a | S1, S2, S3, S6 | Design Note 37 A10; S6-6 |
| 20 | `home_switch_a/_b/_c` (bracket, `not_drawn` in S3) | home-switch bracket, 3 mm steel angle | 3 | HLD, **no hold-list line names it** (nearest l.38) | angle 3 thick | not on file | liftsync.switch_bracket_thickness, switch_r_in, switch_r_out | n/a | S3 (not_drawn) | Designer 1.5 (c) re-check; Design Note 31 (sync) |
| 21 | `bracket_anchor_a/_b/_c` + `loadcell_foot_a/_b/_c` | load-cell carrier, web and foot one body | 3 | HLD l.32 (release met at 2.L; no stock line) | steel 10 thick | web s 177 to 233 x z 945.5 to 998.5; foot s 174 to 226, t 23 to 62 | loadcell.web_*, loadcell.foot_* | n/a | S1, S2, S3, S6 | Design Note 48 addendum; 50 (a) |
| 22 | `loadcell_seat_a/_b/_c` + `loadcell_seat_leg_a/_b/_c`, crush sleeves in `loadcell_clamp_*` | machined L seat (S355J2 or C45), crush sleeves 14 x 8.5 x 56 (2 per column) | 3 + 6 | HLD l.32 (release met at 2.L; no stock line); column holes l.31 | bar, tube 14 x 8.5 | shelf s 272 to 304, leg z 821.5 to 911.5; sleeve `loadcell.sleeve` [2] 56 | loadcell.seat_*, loadcell.sleeve | n/a | S1, S2, S3 | Design Note 48 addendum D2 B |
| 23 | `loadcell_a/_b/_c` | filler bar 6061 130 x 30 x 22 (default build) and end spacers 30 x 32 x 6 (2 per set) | 3 + 6 | HLD l.32 (release met; no stock line) | 6061 bar | `loadcell.body` 130 x 30 x 22; `loadcell.spacer` 30 x 32 x 6 | loadcell.body, loadcell.spacer | n/a | S1, S2, S3, S6 | Design Note 48 (2) |
| 24 | `loadcell_box` | transmitter box placeholder 80 x 50 x 30 | 1 | HLD l.32 (release met; bought enclosure, no line) | enclosure | `loadcell.box` | loadcell.box, box_xy | n/a | S2 | Design Note 48 addendum D3 A |
| 25 | `descent_stop`, `descent_stop_b`, `descent_stop_c` | metal descent-stop pad r 200 to 215 x 40 | 3 | HLD l.36 | metal, not on file | radial `stop_pad_r_out` - `stop_pad_r_in` 15 x `stop_pad_width` 40 x `stop.pad_thickness` | frame_upper.stop_pad_*, stop.pad_thickness | n/a | S1, S2, S6 | R2-10 B; Design Note 46 D5 B |
| 26 | `descent_stop_post`, `_post_b`, `_post_c` | descent-stop post under the pad | 3 | HLD, **l.36 does not name posts** | not on file | pose-evaluated z_rule | frame_upper.stop_pad_*, descent_arm_gap | n/a | S1, S2, S6 | R2-10 B |
| 27 | `descent_arm`, `descent_arm_b`, `descent_arm_c` | descent arm and cleat, flat bar 40 x 20, two pieces each | 3 x 2 | HLD l.36 (piece lengths not on the sheet) | flat bar 40 x 20 | cleat t 30 to t_c - 10 (50.96, DERIVED); arm s 264 to the post (shop drawing) | frame_upper.descent_arm_*, descent.pad_member_offset | n/a | S1, S2, S6 | R2-10 B; Design Note 37 addendum "Designer sets azimuth + arm", "Accept 176" |
| 28 | `park_pin_block` | park-pin block 20 x 35 x 40 welded to column a | 1 | HLD l.40 (Design Note 52 (d)) | steel block | `park_pin.block_s_out` - `block_s_in` 20 x 35 x `block_height` 40 | park_pin.block_* | n/a | S1, S2, S6 | R2-11 C |
| 29 | hexapod end fittings (in `hanger_*` shape text) | tabs 12 x 40 (12), clevis cheeks (24 on 12 joints, `hanger.clevis_cheek_t` 10), node blocks (3 top, 3 bottom) | set | HLD l.34 (Step 4 strut test, Design Note 52 (b)) | flat bar 12 x 40, plate 10 | not on file | hanger.end_fitting, clevis_cheek_t, node_block_* | n/a | S6 | R2-14 B |

Counts (DERIVED from the table): 29 member lines. OH 4 lines (9 pieces), BR 9 lines (24 pieces), BC 2 lines (6 pieces), OUT 1 line (3 ears), HLD 13 lines.

Out of the map, named in the figure note: the ring-mounted upper parts (ring, ring ears, park-pin lug, stabilizer ring, support boxes, gear guard and its end angles, NEMA 23 strike hood, camera, the hexapod node blocks on the ring and stabilizer); the lead screws and nuts (l.37); the lift motors, couplings and coupling sleeves (l.38); the park pin, plunger, knob, flag and switch (l.39); the load cells (user-fitted, Design Note 48); and the fasteners (`foot_bolt_*`, the clamp, cell and carrier bolts, slot-8 T-nuts; bom_purchased.md).

## 2 On-hand placement (30-6060, kerf `stockmap.kerf` 3.0 ASSUMED; factory ends square)

| Length | Piece | Assigned | Cuts | Leftover after kerfs |
|---|---|---|---|---|
| 1540 | #1 to #4 | none | 0 | 1540 each, 6160 total (DECLARED stock; DERIVED sum) |
| 980 | #1 to #4 | none | 0 | 980 each, 3920 total |
| 952 | #1 | none | 0 | 952 |
| 728 | #1 | `bracket_guide_a`, `_b`, `_c`, 18 each, each ripped to 30 tall | 3 cross-cuts + 3 rips | 728 - 3 x 18 - 3 x 3 = **665.00** (DERIVED); each rip leaves a 60 - 30 - 3 = 27-tall offcut 18 long (scrap) |
| 728 | #2 | none | 0 | 728 |
| 644 | #1, #2 | `base_frame/rail_1`, `base_frame/rail_2` | 0 | 0 (whole length) |
| 488 | #1, #2 | `base_frame/end_1`, `base_frame/end_2` | 0 | 0 |
| 468 | #1, #2 | `base_frame/plate_support_1`, `_2` | 0 | 0 |

The jig uses 3200 + 54 = 3254 of 15688. With 9 of kerf that consumes 3263, and 12425 stays with the other projects (6160 + 3920 + 952 + 728 + 665; all DERIVED). No 1540 is used, so `test_P3_1540_unused` stays green. The 1540s were reserved for columns that are now bought steel tube (Design Note 37 C4), and no accepted spec draws a piece longer than 728.

Why the 728 #1: it is the shortest length outside the base frame and the 1540s. Cutting it keeps the four 980s and the 952 whole for the shared stock, and its 665 remnant is still a usable length. The second 728 stays whole. (Params `hoist.anchor_member` names a 728 cross member from the superseded configuration, Design Note 2; S5 reads it nowhere.)

## 3 Kerf and the keys S5 reads

New overlay namespace `stockmap` (K2: no shadow, value, unit, source and status on every leaf, expr on each DERIVED leaf). Dry-run block (scratch copy `D:\Unleashed Robotics\_scratch\cutjig\open3\p1\stockmap_block.yaml`; source texts abbreviated here):

```yaml
stockmap:
  kerf: {value: 3.0, unit: "mm", source: "...", status: ASSUMED}
  tube_length: {value: 6000, unit: "mm", source: "... block-out row 1 ...", status: ASSUMED}
  column_length: {value: 1965.4, expr: "frame_upper.top_tie_z - base.plate_thickness - frame_upper.foot_plate_thickness", unit: "mm", source: "...", status: DERIVED}
  stub_length: {value: 40, expr: "frame_upper.tie_box_height - 2 * frame_upper.tie_flange_thickness", unit: "mm", source: "...", status: DERIVED}
  arm_length: {value: 18, expr: "frame_upper.radius - profile.width / 2 - jackscrew.pitch_radius - jackscrew.nut_flange_od / 2", unit: "mm", source: "...", status: DERIVED}
```

Kerf 3.0 mm (ASSUMED). Reason: carbide-tipped 254 to 305 mm blades on a chop or mitre saw cut 2.8 to 3.2 mm wide. A band saw on the steel tube cuts about 1.6, so one value of 3.0 errs toward the smaller leftover on both materials. Factory ends are taken as square, with no trim cut. `stock.cut_cost` 2.20 USD per cut (DECLARED) prices cut-to-order 30-6060 only and is no kerf.

`tube_length` 6000 is ASSUMED: the block-out sheet says "one 6 m length" and no purchase is on file. Bought tube 60 x 60 x 4:

- Columns from length 1 at finished length leave 6000 - 3 x 1965.40 - 3 x 3 = **94.80** (DERIVED). At the block-out rough cut (3 x about 1975) they leave 66.
- Three stubs need 3 x 40 + 3 x 3 = 129, so they cannot come from the column length.
- Two stubs fit in the 94.80 remnant (86, 8.80 left); the third needs a second length. At the rough cut only one fits (43).
- The bought table therefore states the stubs as "second length, at least 129".

Dry run (MEASURED, block appended to the live overlay, then the file restored byte for byte):

| Run | Result | Time |
|---|---|---|
| `check_sketch.py --stale` | 5 records, 0 differences; deps 5, 0 exempt; X1 pass, 137 shared rows | 18 s |
| `--controls --only "K2*"` | Z clean 2/2, B fired 8/8 (the expr-agreement lint read the three DERIVED stockmap leaves) | wall 12.4 s, 45.9 control-s |
| `--controls --fast` | Z clean 117/117, B fired 121/121, smoke 4/4, no "match no" | wall 169.8 s, 1465.9 control-s (budget 1660 / 180 s) |
| `--stale` after the restore | 5 records, 0 differences | 18 s |

There are no S5-x controls or allocation-hook controls yet, and I edited no K-family code. The partial results files are in docs/sketches/wip/fixtures/ (controls_results_partial_20261205T083642Z_..., ...T083702Z_...). TMP entry count: 2 before, 2 after (mpl, system-commandline-sentinel-files).

Keys S5 reads (read only):

- params: `stock.on_hand`, `stock.cut_cost`, `frame.members`, `frame.support_x`, `profile.width`, `profile.height`, `base.plate_thickness`, `base.column_notch`, `icd.footprint_x`, `icd.footprint_y`.
- overlay, frame and tie ring: `frame_upper.top_tie_z`, `frame_upper.foot_plate_thickness`, `frame_upper.foot_plate_x`, `_y`, `frame_upper.foot_c_plate_x`, `_y`, `frame_upper.tie_plate_r_in`, `_r_out`, `frame_upper.tie_box_height`, `frame_upper.tie_flange_thickness`, `frame_upper.tie_web_thickness`, `frame_upper.tie_box_mass`, `frame_upper.radius`, `frame_upper.member_length`, `frame_upper.member_length_rail` (column row check only).
- overlay, screw supports: `jackscrew.pitch_radius`, `jackscrew.nut_flange_od`, `jackscrew.guide_allowance`, `jackscrew.top_guide_z`, `jackscrew.anchor_block_*`, `jackscrew.anchor_allowance`.
- overlay, hanger and guide: `hanger.strut_od`, `hanger.strut_wall`, `hanger.strut_length`, `hanger.strut_count`, `guide.rail_*`, `guide.carriage_*`.
- overlay, held rows (label text only): `descent.*`, `park_pin.block_*`, `loadcell.*`.
- new: `stockmap.*`.

No params key, no existing overlay key and no spec text is edited (MEASURED: params.yaml and the spec files untouched; overlay cmp-equal to its state at the open).

One premise the Engineer should code with its Z and B: for each column, z_max of `frame_upper_k` equals z_min of `tie_post_k`, and the two lengths sum to `stockmap.column_length`. This is the "one tube over two rows" fact S5-2 maps.

## 4 Bought-stock table (S5-4 compares the raw-stock rows with block-out rows 1 to 9)

| BO row | Part | Row id | Qty | Stock | Finished size (keys) | Rough cut (text) |
|---|---|---|---|---|---|---|
| 1 | Column a, b, c | frame_upper_k + tie_post_k | 3 | Steel tube 60 x 60 x 4 | 1965.40 (`stockmap.column_length`) | 3 x about 1975 from one 6 m length; 94.80 left at finished length after 3 kerfs (DERIVED) |
| 2 | Column-top stub | top_tie_plate/stub_k | 3 | Steel tube 60 x 60 x 4 | 40 (`stockmap.stub_length`) | second length, at least 129 (3 x 40 + 3 kerfs); not from the column length |
| 3 | Tie ring flange | top_tie_plate/flange_top, _bottom | 2 | S355 plate 5 | annulus OD 620, ID 400 | laser or plasma blank |
| 4 | Tie ring inner web | top_tie_plate/web_inner | 1 | Steel strip 3 | 40 high, r 200 to 203, 1266.06 developed | strip about 1300 |
| 5 | Tie ring outer web | top_tie_plate/web_outer | 1 | Steel strip 3 | 40 high, r 307 to 310, 1938.36 developed | strip about 1970 |
| 6 | Foot plate a, b | foot_plate_a, _b | 2 | Steel plate 10 | 210 x 90 | blank, no holes |
| 7 | Foot plate c | foot_plate_c | 1 | Steel plate 10 | 220 x 130 | blank, no holes |
| 8 | Base plate | base_plate | 1 | Plate 12 (material: confirm) | 644 x 608, notch 70 x 65 at x 0 on each long edge | blank, outline only |
| 9 | Hexapod strut | hanger_* (6 ids) | 6 | Steel tube 48.3 x 4.0 | 750.47 node to node | 6 x 800 (4.8 m) + 6 kerfs = 4818 (DERIVED); stock length not on file |
| BC | HGR15 rail | rail_a, _b, _c | 3 | bought, vendor cut | 851.40 each (2554.20 total, DERIVED) | vendor |
| BC | HGH15CA carriage | carriage_a, _b, _c | 3 | bought HGH15CA | catalogue | none |
| OUT | Ring ear | ring_ear_a, _b, _c | 3 | ring body (upper assembly), outside the stock map | none | none |
| HLD | Anchor block + cover; top-guide block | anchor_k; guide_k | 3 + 3; 3 | no stock on file | 56 x 42 x 23 + 7; D42 x 30 | hold l.38 |
| HLD | Stop sleeve D50 / D45 + D50 x 5 plate | stop_sleeve_k | 3 | no stock on file | from the park stack | no hold line (nearest l.38) |
| HLD | Home-switch bracket, 3 mm angle | home_switch_k bracket | 3 | no stock on file | not on file | no hold line (nearest l.38) |
| HLD | Load-cell carrier; L seat and sleeves; filler and spacers; box | bracket_anchor_k + loadcell_foot_k; loadcell_seat_k (+ leg, sleeves); loadcell_k; loadcell_box | 3; 3 + 6; 3 + 6; 1 | no stock on file | per loadcell.* | l.32 (release met at 2.L); column holes l.31 |
| HLD | Descent pad, post, arm and cleat | descent_stop*, descent_stop_post*, descent_arm* | 3 sets | flat bar 40 x 20 (arm, cleat); pad and post not on file | not on the sheet | l.36 (posts not named) |
| HLD | Park-pin block | park_pin_block | 1 | no stock on file | 20 x 35 x 40 | l.40 |
| HLD | Hexapod end fittings | hanger_* fittings | set | flat bar 12 x 40, plate 10 | not on file | l.34 |

The finished sizes in rows 1 to 9 equal block-out rows 1 to 9 when evaluated from the live keys. MEASURED: 1965.40, 40, 620 / 400 / 5, 40 x 3 at r 200 / 307, 210 x 90 x 10, 220 x 130 x 10, 644 x 608 x 12 with [70, 65], 48.3 x 4.0 at 750.473. Developed web lengths: 1266.06 and 1938.36 (DERIVED) against "about 1266 / 1938" on the sheet.

## 5 Allocation entries (STOP S5-0 item 4; written by checks_s5.py)

One entry per piece, so every bar segment maps to one entry. A row with several pieces uses `<row>/<piece>`, the same form as `base_frame/<piece>`.

| member | stock | source | cut | qty |
|---|---|---|---|---|
| base_frame/rail_1, base_frame/rail_2 | 30-6060 on hand | 644 #1, #2 | 644 (whole) | 1 each |
| base_frame/end_1, base_frame/end_2 | 30-6060 on hand | 488 #1, #2 | 488 (whole) | 1 each |
| base_frame/plate_support_1, _2 | 30-6060 on hand | 468 #1, #2 | 468 (whole) | 1 each |
| bracket_guide_a, _b, _c | 30-6060 on hand (flagged, Design Note 53 (6)) | 728 #1 | 18, ripped to 30 | 1 each |
| frame_upper_a, _b, _c (rows: frame_upper_k, tie_post_k) | steel tube 60 x 60 x 4, bought | tube length 1 (stockmap.tube_length) | 1965.40 | 1 each |
| top_tie_plate/stub_a, _b, _c | steel tube 60 x 60 x 4, bought | tube length 2 | 40 | 1 each |
| top_tie_plate/flange_top, _bottom | S355 plate 5, bought | blank | annulus 620 / 400 | 1 each |
| top_tie_plate/web_inner, _outer | steel strip 3, bought | strip | 1266.06, 1938.36 developed | 1 each |
| foot_plate_a, _b | steel plate 10, bought | blank | 210 x 90 | 1 each |
| foot_plate_c | steel plate 10, bought | blank | 220 x 130 | 1 |
| base_plate | plate 12, bought | blank | 644 x 608 | 1 |
| hanger_90_30, hanger_90_150, hanger_210_150, hanger_210_270, hanger_330_270, hanger_330_30 | steel tube 48.3 x 4.0, bought | tube | 750.47 node to node | 1 each |
| rail_a, rail_b, rail_c | bought HGR15, vendor cut | catalogue rail | 851.40 | 1 each |
| carriage_a, carriage_b, carriage_c | bought HGH15CA | catalogue | none | 1 each |
| ring_ear_a, ring_ear_b, ring_ear_c | ring body (upper assembly), outside the stock map | none | none | 1 each |
| anchor_a/_b/_c, guide_a/_b/_c | held, no stock on file (block-out hold l.38) | none | none | 1 each |
| stop_sleeve_a/_b/_c, home_switch_a/_b/_c/bracket | held, no stock on file (no hold line; nearest l.38) | none | none | 1 each |
| bracket_anchor_a/_b/_c, loadcell_seat_a/_b/_c, loadcell_a/_b/_c, loadcell_box | held, no stock on file (l.32, release met at 2.L) | none | none | 1 each |
| descent_stop, _b, _c; descent_stop_post, _b, _c; descent_arm, _b, _c | held, no stock on file (l.36) | none | none | 1 each |
| park_pin_block | held, no stock on file (l.40, Design Note 52 (d)) | none | none | 1 |

X2-3 finds `rail_c`, `carriage_c` and `ring_ear_c` in this list. The base rails carry `base_frame/` and cannot satisfy the regex in step2_check.py l.291.

## 6 Representative-shape note (8.4b) for S5 r1

- **What a bar shows.** Each on-hand 30-6060 piece is one horizontal bar drawn to scale in view `stock`: x "length (mm)" from 0 to the piece length, y "bar (mm)", bar height `profile.height` 60, equal aspect. There are 17 bars, grouped and ordered by length from 1540 at the top down to 468, with a 30 gap between bars. Each bar's label at its left edge names the length and piece, e.g. "728 #1 (mm)".
- **Allocated.** A solid segment in one fill colour from x 0 to the cut length, labelled with the row id and the cut, e.g. "base_frame/rail_1 644, whole". A whole-length allocation fills the bar end to end, labelled "whole, no cut".
- **Cut and kerf.** Every cut is a dark vertical tick at the cut position. One callout on the 728 #1 bar reads "kerf 3 (stockmap.kerf, ASSUMED)": at this scale a 3 mm band is invisible, and the tick carries it.
- **Rip.** On the 728 #1 bar each arm segment fills only the lower 30 of the 60 bar height. The upper 27 is cross-hatched as rip offcut. Because y is the profile height, the rip reads to scale and the flag needs no words. The three 18 mm segments take one leader to a label: "bracket_guide_a, _b, _c 18 x 60 x 30, cut + rip, flagged (Design Note 53 (6))".
- **Leftover and unused.** A leftover is the bar outline with diagonal hatch after the last tick, labelled "left 665". An unused bar is outline only in grey, labelled "unused, 1540 left". Allocated (solid), leftover (hatched) and unused (outline) read apart in greyscale.
- **Bought table.** A second Axes below the bars, with no scale and no axes frame, titled "Bought stock (not on-hand 30-6060): block-out rows 1 to 9, bought components, held rows". Columns: BO row, part, row id, qty, stock, finished size, rough cut. Held rows are grey and cite their hold-list line. The table must not sit on the bar Axes, so no table row can be read as a bar length.
- **Labels (K4).** Every number carries its dimension or key, e.g. "644 (mm)" or "kerf 3 (mm)". No bare integers.
- **Figure note.** Names what is out of the map: the ring-mounted upper parts (ring, ring ears, park-pin lug, stabilizer ring, support boxes, gear guard and end angles, NEMA 23 hood, camera, hexapod node blocks), the lead screws and nuts, the lift motors, couplings and coupling sleeves, the park pin set, the load cells and the fasteners (bom_purchased.md). It also says that the columns, stubs, tie ring, plates and struts are bought stock in the table, and that no 1540 is used.
- No projection, no placement, no operator task: rubric V8 and V9 only, V10 N/A.

## 7 Manufacturability (Design Note 51 (D3))

Counts over the mapped pieces (DERIVED from sections 1 and 4):

| Class | Pieces | Saw cut | Whole | Blank (profile cut) |
|---|---|---|---|---|
| 30-6060 on hand | 9 | 3 (+3 rips) | 6 | 0 |
| Steel tube 60 x 60 x 4 | 6 | 6 | 0 | 0 |
| Plate (5, 10, 12) | 6 | 0 | 0 | 6 |
| Strip 3 | 2 | 2 (then rolled) | 0 | 0 |
| Tube 48.3 x 4 | 6 | 6 | 0 | 0 |
| HGR15 rail | 3 | 3 (vendor) | 0 | 0 |
| HGH15CA | 3 | 0 | 3 | 0 |
| **Total** | **35** | **20** (17 in the shop) | **9** | **6** |

R16 (whole lengths preferred) is met by 6 of the 9 on-hand pieces, and the only 30-6060 saw cuts in the jig are on the three bracket arms.

Distinct stock lines on the map: 9. They are 30-6060 on hand, tube 60 x 60 x 4, S355 plate 5, strip 3, plate 10, plate 12, tube 48.3 x 4, HGR15 rail and HGH15CA. The held rows name 7 more with no line on file: flat bar 40 x 20, angle 3, block bar for the anchor, guide and park-pin blocks, tube D50 x 2.5, 6061 bar 30 x 22, tube 14 x 8.5, and flat bar 12 x 40. Two held parts can share existing lines: the carrier web and foot and the clevis cheeks with plate 10 (BO rows 6, 7), and the stop-sleeve top plate with plate 5 (BO row 3).

Members a simpler stock choice would remove (flags for the Step 4a list; no new part, no drawn change):

1. **Top-guide bracket arm, 30-6060 cut and ripped (3 pieces).** A steel block 60 x 30 cut to 18, or a tab welded on at column fabrication (the columns are cut but not yet fabricated, Step 2 close section 10), fills the same 18 x 60 x 30 envelope. This removes the extrusion piece, the 3 rips and the only 30-6060 saw cuts in the jig. The on-hand map then becomes six whole lengths (R16 met in full) and the 728 stays whole. A ripped 30-6060 piece also loses its closed core and two slot faces, yet still carries the top-guide bearing, so it looks like an extrusion and does not work like one. Reopens: Designer M1 r2 F2 (arm form, S1 r2; T2-b). Already on the Step 4a list under Design Note 53 (6).
2. **Descent cleat (3 pieces).** Each set is two 40 x 20 flat-bar pieces forming an L in plan (cleat on the column face, arm parallel to the member radial). One L profile-cut from 20 mm plate removes the 3 cleats and the 3 arm-to-cleat joints. It adds no stock line, because plate 20 replaces flat bar 40 x 20, which is not on file either. Reopens: R2-10 (two-piece arm text) and Design Note 37 addendum "Designer sets azimuth + arm".

Not flagged: the column-top stubs. They force a second tube purchase of at least 129, but no stock choice removes them. Ordering the columns and stubs cut to length by the stockist removes the six shop saw cuts on the 60 tube; that is a purchasing choice for the Step 4a list, not a member change.

## 8 V9

The figure must let a reader state: "Every on-hand 30-6060 piece in the jig is a whole length (the six base-frame members) except the three 18 mm top-guide arms, cut and ripped from one 728 that keeps 665; the four 1540s, four 980s, the 952 and the other 728 stay unused, and every other frame member is bought stock listed in the table."

## 9 Decisions for Sean

none (every item falls inside STOP S5-0: scope item 2, allocation form item 4, bracket arms item 6 with the 728 as the source other than a 1540, stock item 8; kerf and keys are this sub-step's task).

## Gameplan lines to change

1. Detail 1.6, Params keys line (l.431), fragment.
Old:
```
new S5 keys (kerf) in their own overlay namespace (1.6 (a)).
```
New:
```
new S5 keys in the overlay namespace `stockmap` (1.6 (a), research/sean/cr_scratch/step1.6_designer_params_review.md section 3; written by the Engineer at 1.6 (b)): `stockmap.kerf` 3.0 (ASSUMED), `stockmap.tube_length` 6000 (ASSUMED), `stockmap.column_length` 1965.4, `stockmap.stub_length` 40, `stockmap.arm_length` 18 (DERIVED, expr on each).
```

2. Detail 1.6, Reported line (l.442), fragment.
Old:
```
leftovers per length after kerfs (kerf ASSUMED, key set at 1.6 (a))
```
New:
```
leftovers per length after kerfs (`stockmap.kerf` 3.0, ASSUMED, set at 1.6 (a))
```
