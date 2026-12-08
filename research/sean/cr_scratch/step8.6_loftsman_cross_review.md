# Step 8.6 geometry cross-review: built base, stand and upper package (The Loftsman, 2026-12-08)

Verdict: **FIX.** Every built part sits where params and Quinn's layout put it: 297 checks, none off by more than 0.05 mm or 0.05 deg. Five items need a fix, though: the install core no longer fits under the parked drill (64.0 short), the stop face is 1.0 off the declared nut, the D5 B write has to be one atomic set, the home switch has no defined trip face, and two coaxiality entries are not delivered by the hardware.

Tags: MEASURED (read from the probe run of the built solids `results/probes/step8_parts.json`, a part record in `parts_cache/step8/`, or Quinn's `research/quinn/sketch3d/out/solids_<pose>.json`), DERIVED (computed here), DECLARED (params status DECLARED, catalogue or standard), ASSUMED (working value).
Scripts (read-only, pure python, no FreeCAD run, nothing written outside the scratch folder): `_scratch/cutjig/open4/l86/placement_check.py` and `d5b_lift.py`. Outputs are in `placement_out.txt` and `d5b_lift_out.txt` in the same folder.

## Corrections to the brief

1. **Azimuths 90 / 210 / 330 are the lobe, link and pinion azimuths.** Columns, rails and jack screws are at a 150, b 30, c 270 (`jackscrew.angle`, DECLARED Quinn 12.4). Both sets were checked.
2. **"r 235 ring at the rails" is the limit, not the built radius.** `ring.r_max_at_rail` is 235 (DECLARED). The ring is built at r 230 there (MEASURED, probe datum `r_at_rail_max`). That is 15.0 from the rail face at s 245 and 30.0 from the column face (DERIVED; 30.0 MEASURED, probe).
3. **The open "9.0 under the stop boss" is measured against Quinn's placeholder nut, not the declared one.** Quinn's `nut_a` is a D42 x 30 cylinder centred on the plate: 9.00 below it and 9.00 above (MEASURED). The declared flange nut (flange 8 under the plate, length 30) stands 10.0 above the plate (DERIVED). See F2.
4. **The D5 B list in the brief (holder.length, thread.\*, receiver.\*) is incomplete.** `chain.H` and `collet.slit_length` must move in the same write. Otherwise `step8lib.derived()` adds the growth a second time. `holder.flange_od`, `holder.key_width`, `washer.*`, `wingnut.body_od`, `nut.*` and `stop.collar_top_z` are also built off-key. See F3.
5. **Coaxiality entries [0] and [2] are assembly and inspection settings, not built geometry.** Below I check what the hardware allows for each entry.

## 1 Placement (task 1)

Method. For each instance I computed the datums by hand from params (z_S = z_A + `jig.datum_a_above_floor` 81.05, DERIVED), and I computed the azimuth from `jackscrew.angle` / `link.angle`. I then compared each datum with the probe's measured hole centres and bounding boxes:
- Column-frame parts: every measured hole centre is rotated into the column frame (s, t, z). A 0.05 deg azimuth error would show as 0.18 mm in t at r 205, so the 0.05 mm test also covers azimuth.
- Axisymmetric parts with no holes (screw, motor, keep-out, sleeve, link rods): the AABB centre gives r and azimuth.
- Star, wedges, stand pad, rail, roller carrier, descent pad, tie ring, link rod and stabilizer: AABB checked against the matching Quinn 12.4 solid.

Result: **297 checks on 83 instances, 0 off** (MEASURED against DERIVED). The worst deviation is 0.005 mm: the top-guide D26 seat mid-plane at 1929.545 against 1929.55, an artefact of the 0.01 overlap in the build cut. The worst azimuth deviation is 0.0001 deg, on descent pad a. Not checked: the six Quinn carriages, which are bought blocks and not 8.5 / 8.6 parts.

| Datum | Hand formula | Value z_S / r | Built |
|---|---|---|---|
| tip at start | `upper.park_z` + 81.05 - 125 (park dz, Quinn) | 903.89 DERIVED | Quinn tip 903.89 MEASURED |
| ring underside / top | tip + `ring.position_above_tip` 840.5; + 12 | 1744.39 / 1756.39 DERIVED | drill_ring bbox, same MEASURED |
| lift block centre | ring mid 1750.39 - `guide.ring_bracket_offset` 55.7 | 1694.69 DERIVED | top-bracket M4 at 1681.69 / 1707.69, t +-13 MEASURED |
| stabilizer | tip + 88.5 +- 10 | 982.39 to 1002.39 DERIVED | MEASURED, same |
| stabilizer block (the one kept) | 992.39 - `guide.stab_hang_offset` 235 + 61.4 / 2 | 788.09 DERIVED | bottom-bracket M4 at 775.09 / 801.09 MEASURED |
| upper rail | park tip + 840.5 + 6 - 55.7 + 30.7 + 5 + 5; less 701.4 | 1860.39 / 1158.99 DERIVED | MEASURED, same; first bolt +20 |
| lower rail | stab block top at top_stop 948.79 + 5; less 762.8 | 953.79 / 190.99 DERIVED | MEASURED, same |
| rail section | s 290 - 30 - 15 to 290 - 30 | s 245 to 260, t 0 DERIVED | MEASURED, all six |
| column | r `frame_upper.radius`; foot at datum A; top at `top_tie_z` + 81.05 | r 290.000, 81.05 to 2056.45 DERIVED | MEASURED, a / b / c |
| tie ring | r 200 to `tie_plate_r_out` 326, 50 high | 2056.45 to 2106.45 DERIVED | MEASURED; tube corner r 321.40 inside the outer web face r 323 (1.60) DERIVED |
| anchor | `anchor_z` + 81.05; + 30; seat at `anchor_bearing_z` + 81.05 | 1123.99 / 1153.99 / 1138.99, r 205 DERIVED | MEASURED |
| motor face | anchor bottom - `liftmotor.coupling_length` 36 | 1087.99 DERIVED | MEASURED |
| screw | face + shaft 24 + gap 1; top at `top_guide_z` + 81.05 | 1112.99 to 1944.55, r 205 DERIVED | MEASURED |
| top guide | top - 30; seat at `guide_bearing_z` + 81.05 | 1914.55 to 1944.55, 1929.55 DERIVED | MEASURED (1929.545) |
| descent arm / pad | `descent.arm_z` + 81.05; pad face = ring underside at capture_end | 1115.53 / 1244.39 DERIVED | MEASURED; pad azimuths 176.00 / 4.00 / 296.00 against `descent.pad_theta` |
| load-cell seat, carrier | `loadcell.*_z` + 81.05; s 278 and s 205 +- 23.5 | 984.99 / 1044.99; 1128.99 / 1141.99 DERIVED | MEASURED; column near / far holes on the right sides for a, b, c |
| link rods | r 150 at 90 / 210 / 330, ring underside down `link.length` 742 | 1002.39 to 1744.39 DERIVED | MEASURED |
| stand, pad, collets | axis r 0; pad 81.05 to 89.05; floor top 89.05 + 6 + 8 + 6 | 109.05 DERIVED | MEASURED; rim 261.55 |
| load-cell box | `loadcell.box_xy` on the plywood top 19.05 | DECLARED / MEASURED | MEASURED |

Mating holes agree across parts (MEASURED, column frame):
- rail bolts and column taps (12 + 13 per column);
- gusset bolts and column bores (s 290, z_S 121.05 / 161.05);
- seat and cleat near / far bores (near wall on the seat or arm side);
- top-guide and column bolts (t +-15, z_S 1929.55);
- the ring D5.5 holes and the top-bracket inserts (s 198 / 214, |t| 47.35);
- the stabilizer D5.5 holes and the bottom-bracket inserts.

## 2 Coaxiality chain (task 2)

`icd.coaxiality_chain` [0.27, 0.25, 0.283, 0.15] sums to **0.953 against the 1.0 budget, margin 0.047** (DERIVED). The sum is met at nominal. Per entry, against what the built hardware delivers:

| Entry | What delivers it | Built (tag) | Holds? |
|---|---|---|---|
| [0] 0.27 pad and stand dialled to the drill axis | dial at assembly, then clamp. The adjustment range on 6.6 holes over M6 is 0.30 radial at the pad and 0.30 at the stand, 0.60 combined (DERIVED). Column feet M8 in D9 float 0.50 (DERIVED) | range 0.60 > 0.50 frame float | yes, by procedure |
| [1] 0.25 register | stand bore r 78.9276 (MEASURED, D157.8552); holder r 78.6776 by the build rule r_reg - g_reg (DERIVED). Radial gap 0.250 | nominal 0.250. **No print tolerance is drawn on either diameter** | only at nominal; the 0.047 margin allows 0.094 combined diametral error across bore and holder |
| [2] 0.283 rail seat straightness | `guide.rail_seat_straightness`: the seat face (s) dialled along the run. **The rails float in t**: HGR15 D4.5 holes over M4 give 0.25 per bolt (DERIVED), and nothing dials t | s covered; t not covered | not as written |
| [3] 0.15 HGH15CA running parallelism | catalogue. The HIWIN C-grade figure is about 0.02 over 1 m (ASSUMED, catalogue not read, as in 8.6 section 3) | about 0.13 slack if the figure holds | yes |

Answer: 0.953 is met as a nominal sum. It is not yet met as built, because [1] carries no print tolerance and [2] does not cover the tangential rail position. Fix in F5.

## 3 D5 B re-derived Step 7 keys (task 3)

Growth terms (DERIVED): dr = (`collet.cone_length` 96 - `chain.H` 30) tan 10 = 11.6376; dL = `collet.length` 96 - (`collet.slit_length` 25 + 3 + 8 / 2) = 64. The built 8.5 solids use key + dr (or 2 dr on diameters, + dL on lengths) through `step8lib.derived()`. The params keys still carry the Step 7 values.

| Key | Current (params) | Hand (DERIVED) | Built 8.5 | Built source | Write |
|---|---|---|---|---|---|
| `chain.H` | 30 | 96 | 96 | collets, cone 96 (MEASURED) | 96, DERIVED = `collet.cone_length` |
| `collet.slit_length` | 25.0 | 89.0 | 89 | derived() (DERIVED) | 89.0 |
| `holder.length` | 88.0 | 152.0 | 152.0 | holder record (MEASURED) | 152.0 |
| `thread.major` | 149.58 | 172.855 | 172.855 | derived() r_maj (DERIVED) | 172.86 |
| `thread.minor` | 144.58 | 167.855 | 167.855 | wingnut crest bore 168.555 - 2 x 0.35 (MEASURED) | 167.86 |
| `receiver.register_bore_radius` | 67.29 | 78.928 | 78.928 | stand bore D157.855 (MEASURED) | 78.93 |
| `receiver.register_depth` | 48.0 | 112.0 | 112.0 | identity holder.length - 40 (DERIVED) | 112.0 |
| `receiver.rim_above_floor` | 88.5 | 152.5 | 152.5 | rim 261.55 - floor 109.05 (MEASURED) | 152.5 |
| `holder.flange_od` | 144.08 | 167.355 | 167.355 | holder bbox (MEASURED) | 167.36 |
| `holder.key_width` | 11.75 | 11.56 | 11.56 | holder record (MEASURED) | 11.56 |
| `washer.id` / `washer.od` | 136.8 / 143.2 | 160.075 / 166.475 | same | washer (MEASURED) | 160.08 / 166.48 |
| `wingnut.body_od` | 166.28 | 189.555 | 189.555 | derived() (DERIVED) | 189.56 |
| `nut.plate_hole_dia`, `washer_pocket_od`, `pad_id`, `skirt_r_out`, `tab_inner_radius` | 136.08, 143.8, 143.0, 95.14, 70.6 | 159.355, 167.075, 166.275, 106.778, 82.238 | same | derived() (DERIVED) | as hand |
| `stop.collar_top_z` | 147.84 z_A | 211.84 z_A | 211.84 | holder collar top z_S 292.89 (MEASURED) | **hold until F1 is ruled** (see F3) |

`thread.lead_in_length`, `land_width`, `run_turns`, `pitch`, `receiver.key_slot_*`, `floor_hole_dia` and `register_chamfer` are unchanged (built from the key, DERIVED). `receiver.spigot_od` 160 has no feature on the 8.5 stand and stays as Step 7 history. `icd.datum_b` text "r 67.29" becomes "r 78.93".

## 4 Lift stack (task 4)

All arithmetic DERIVED from params, with poses from Quinn (dz load +125, start 0, capture_end -500, park +125, top_stop +130; MEASURED).

- **Screw 831.56.** 1944.55 - 1112.99 = 831.56 = `jackscrew.length` 820.56 + the D8 coupling end 11.00. The screw bottom sits at face 1087.99 + shaft 24 + gap 1.
- **Stroke.** Park - capture_end = 125 - (-500) = 625 = `guide.stroke`. Top_stop = park + `jackscrew.top_stop_overtravel` 5 = +130. Park tip 1028.89 = `upper.park_z` 947.84 + 81.05.
- **Nut on the thread.** The thread runs z_S 1158.99 to 1911.55 (`thread_start_z` / `thread_end_z` + 81.05). The nut runs 1236.39 at capture_end (flange bottom) to 1896.39 at top_stop (body top): 77.40 and 15.16 inside the thread. The drawn D14 runs 1153.99 to 1914.55, a drawing simplification only.
- **Rails at the ends of travel.** Upper block: 5.00 to the rail top at top_stop and 5.00 to the rail bottom at capture_end. Lower (one) block: 5.00 at top_stop and 66.40 at capture_end.
- **95 keep-out against the bottom bracket.**
  - Keep-out bottom = 1087.99 - 95 = 992.99.
  - Box top = 899.99 - 47.0 = 852.99 at start.
  - Gap: 15.00 at park and **10.00 at top_stop** (meets `layout.g_min` 10; MEASURED 10.00 by probe).
  - Motor body 48 leaves 47 spare inside the keep-out.
- **Drill ring and stop boss at top_stop.**
  - Boss bottom 1895.39 (MEASURED); ring top 1756.39 + 130 = 1886.39, so the probe reads 9.00 (MEASURED), a clearance.
  - The stop is the nut: protrusion = `nut_length` 30 - `nut_flange_thickness` 8 - `ring.thickness` 12 = **10.0**, so the nut top at start is 1744.39 - 8 + 30 = 1766.39.
  - At top_stop (+130) that nut top is at 1896.39, **1.00 into the boss**. The nut is not a probe solid, so the suite cannot see this.
  - In practice the nut lands at dz +129.00: overtravel 4.00, ring to boss 10.00, keep-out gap 11.00.
  - At park the nut top is 4.00 under the boss and the ring is 14.00 under it.
- **Park against the install core.**
  - Built collar top z_S 292.89 (MEASURED; Quinn's 12.4 collar top 228.89). The 96 collet raised it by dL 64.
  - Park rule (S1-3, `upper.park_z` expr): collar top + `core.length_install` 750 + `upper.load_clearance` 50 = 1092.89, against the park tip 1028.89: **short 64.0**.
  - The gap collar to tip is 736.0. The 750 core is 14.0 longer than that gap with no clearance at all.
  - The 8.5 report (3.4) checked only the 500 removal (N6). See F1.

## 5 Findings

| # | Finding | Numbers (tag) | Fix |
|---|---|---|---|
| F1 | **Install core does not fit under the parked drill.** D5 B raised the holder collar top 64 (Quinn 228.89 to built 292.89 z_S). The park rule now asks for a park tip at 1092.89; Quinn's park tip is 1028.89 | short 64.0 with the 50 clearance, 14.0 without (DERIVED; collar MEASURED) | **Sean picks. Pick:** loading feeds the core top up into the drill bore (`drill.bore_ceiling_above_tip` 800, ASSUMED). The core top passes 14.0 past the tip, or 64.0 if the 50 clearance is kept. No geometry change. Rewrite S1-3 and the `upper.park_z` expr to that rule before any `stop.collar_top_z` write. Rejected alternatives: raise park 64, which moves the rails, screw, columns and tie ring (support box at top_stop 2046.45 + 64 runs into the tie ring at 2056.45) and makes the jig 64 taller; go back to the 32 collet, which undoes D5 B |
| F2 | **Stop face 1.0 off the declared nut.** The boss bottom 1895.39 was taken from Quinn's placeholder nut, which is centred on the plate | declared nut top at top_stop 1896.39 against the boss 1895.39: 1.00 overlap (DERIVED) | Shorten the boss 1.0: boss bottom at z_S 1896.39. Add key `top_guide.stop_face_z` DERIVED = ring top at top_stop + `nut_length` - `nut_flange_thickness` - `ring.thickness`. Quinn's top_stop pose stays at +130. Ring to boss becomes 10.00 = g_min, which **closes the open 9.0 item**. Keep-out 10.00 and rail margin 5.00 are unchanged. Rejected alternative: keep the boss and move top_stop to +129 (that edits Quinn's pose) |
| F3 | **The D5 B write has to be one atomic set.** derived() adds dr = (cone_length - chain.H) tan and dL = L - (slit_length + 7) to the keys | writing the outputs alone gives register r 90.57 (double count, DERIVED) | Write section 3 in one commit **together with** `chain.H` 96 and `collet.slit_length` 89. dr and dL then go to 0 and every built size is unchanged. Hold `stop.collar_top_z` 211.84 until F1 is ruled: its expr moves `upper.park_z` +64. Re-pin `tests/test_params_bom.py` lines 525 / 526 (67.29 to 78.93; 48.0 to 112.0). `test_thread_clamp` follows `chain.H` through `thread_major_chain` with no re-pin. The Step 7 FCStd caches and probes go stale and rebuild |
| F4 | **The home switch has no defined trip face.** `liftsync.lever_free_gap` 1.16 was set on the nut-housing top, which M-3 voided. The lever tip (r 218, -11 deg) sits at column s 214.0, t -41.6 | ring top reaches the free tip only at dz +135.16, beyond top_stop +130. The top-bracket washer plate (3 x 40 x 40, ASSUMED centred on the foot bolts) is under the tip and is reached at +132.16. An M5 head (ISO 4762, 8.5 dia) sits 1.50 beside the tip and is reached at +127.16 (all DERIVED) | Make the washer-plate top the trip face: lever tip at \|t\| 36 or less (7.1 clear of the head). Mount the switch on 2 x M2.5 in vertical slots 10 long in the top-guide tab and set it at fit-up, free tip 1.16 above the plate top at park (z_S 1885.55). Rewrite `liftsync.lever_free_gap` and `lever_r_tip` sources on the plate |
| F5 | **Coaxiality [1] and [2] are not delivered as written** (section 2) | [2]: rails float 0.25 in t on D4.5 / M4. [1]: margin 0.047 radial means 0.094 combined diametral print error (DERIVED) | [2]: the 8.7 inspection dials each rail on both faces (s and t) along the run to 0.283; `guide.rail_seat_straightness` source says so. [1]: read the HIWIN HG running-parallelism table and restate [3] to it (about 0.02, ASSUMED). That frees about 0.13 for a drawn register tolerance (stand bore +0.10 / 0, holder 0 / -0.10 dia gives 0.35 radial worst) and keeps the sum at or below 1.0 |
| F6 | Link rods are drawn 742 (the gap). The cut length 791.5 appears only in the `link.mass` source | 742 = 1744.39 - 1002.39 (MEASURED); 791.5 (DERIVED, params source) | Add `link.cut_length` 791.5 DERIVED for the cut list. The STEP rod can stay as the gap |
| F7 | Placement: no part off | 297 checks, worst 0.005 mm, 0.0001 deg (MEASURED against DERIVED) | none |
| F8 | Optional simplification. With one block per stabilizer carriage, the lower run needs only 953.79 - (257.39 - 5) = 701.4: the same length as the upper run | 66.40 spare at capture_end (DERIVED) | For Sean, not a fix: all six runs at one cut length 701.4 (Design Note 55 (1) fixed 762.8; the stock count is unchanged) |

## Gameplan lines to change

1. Steps table, row 8.6, status cell. This applies after the Engineer's 8.6 item 1; Old is the Engineer's New status cell.

Old:
```
| Exploratory pass built (step8.6_engineer_exploratory.md): 176 / 179 green; open: descent cleat joint sf 1.68, column W4 zone defect on a / b, R2-17f collar, capture lift 3.7 percent short at mu 0.20 |
```
New:
```
| Exploratory pass built (step8.6_engineer_exploratory.md): 176 / 179 green; open: descent cleat joint sf 1.68, column W4 zone defect on a / b, R2-17f collar, capture lift 3.7 percent short at mu 0.20. Loftsman geometry cross-review FIX (step8.6_loftsman_cross_review.md): placement 297 / 297 within 0.05; F1 install core 64.0 short of the park rule under D5 B (Sean picks), F2 stop boss bottom to 1896.39 (closes the 9.0 item at 10.00), F3 D5 B keys as one atomic write with chain.H 96 and collet.slit_length 89, F4 home-switch trip face, F5 coaxiality [1] tolerance and [2] t-dial |
```
