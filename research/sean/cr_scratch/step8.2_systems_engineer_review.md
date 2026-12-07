## Corrections to the brief

1. **The live gameplan carries the 8.2 W-restatement Progress Log line twice** (gameplan l.908 and l.909, identical; `grep -c` gives 2, MEASURED). Freeze item 35 was applied by inserting the Old line again as well as the New line. FIX 12.
2. **Steps row 8.2 promised more than step82_check.py checks.** The approved plan (step_replan_manager_open.md section 3, row 8.2; Design Note 55 (9)) says step82_check.py proves "every R2 row, every Design Note 54 item and every hold-list line has a disposition". D82-1 reads R2 rows only (`d82_1`, no Design Note 54 or block-out parse, MEASURED). I checked the other two by hand. All nine Design Note 54 (b) items map to a Steps row 8.2 to 8.6, and all 17 hold-list lines in docs/blockout/blockout_2026-12-07.md section 2 carry a "Released by" step from 8.5 to 8.7 (MEASURED by reading). The content holds, but the check does not cover it. FIX 12 records this.
3. **R2-7a, R2-8 and R2-9 are section 6 rows, not Open Questions.** They are KEPT rows with a Sean owner and a Step 8.6 due. Only Q8 and DN23-a are Open Questions rows with OWNED status.
4. **Not every Quinn-dependent item has an Open Questions row.** Batch 7 also asks B7-1 (b) (rail run lengths), B7-2 (one-block stabilizer stiffness) and B7-5 ("segments"). None of the three has an Open Questions row (MEASURED, step1_quinn_batch7.md l.18 to 21). FIX 9.

Tags: MEASURED (tool output or file text), DERIVED (arithmetic, premise stated), DECLARED (Sean or Quinn), ASSUMED (working value). Runs (TMP, TEMP on D:, PYTHONDONTWRITEBYTECODE=1; logs in D:/Unleashed Robotics/_scratch/cutjig/open4/y82/logs/):
- step82_check.py on the live files: exit 0. D82-1 51 rows (KEPT 18, REPLACED 4, MOVED 24, RETIRED 5), D82-2 37 pairs, D82-3 19 ANSWERED and 13 OWNED (MEASURED).
- step2_check.py (no --controls): exit 0. X2-1, 2, 4, 5, 6 pass and X2-3 retired, 29.7 s (MEASURED).

## 1 Dispositions

### 1.1 REPLACED rows: what covers each one

| Row | Quinn coverage (MEASURED in the overlays and files) | Holds? |
|---|---|---|
| R2-4 | `guide.type`, `guide.rail_face`, `guide.lift_block_count` 1 ("one HGH15CA per lift carriage"), `guide.rail_length` 701.4, `guide.rail_length_low` 762.8 (12.4) | **Partly.** The lift carriage is covered. The stabilizer carriage is not. Quinn's 12.3 `guide.stab_block_count` still reads **2** (DECLARED). One block per stabilizer carriage rests on Quinn's handoff note item 6 and Design Note 55 (4), and the row cites neither. The hand estimate for one block is 0.109 N/um at the low band against 0.143 (DERIVED, F-4). That estimate is with Quinn in B7-2, unsent. "Quinn closed stiffness" applies to the two-block model (accepted 0.2504 / 0.2092). Rail mounting to the 4 mm tube wall, and the coaxiality allocations it must meet, have no row (gap G-4). FIX 5 |
| R2-12 | `base.footprint_tip_edge` 190.0, `base.plywood` 914.4 square, `icd.footprint_x`, `bolt_down.method` (12.4) | Yes. Quinn's least foot load is 31.6 N at foot b, against a preload of about 435 N (DECLARED, layout "Uplift"). The net change at 8.2 is small and of mixed sign: -1.4 kg of ring-side mass (W 63.67 kg against Quinn's 65.07 model) and +2.61 kg of tie box. The "lower bound" wording stands because Quinn's 132.8 kg excludes printed parts and fasteners |
| R2-14 | 12.3 `link.form` (3 x M8, tension only), `link.mass`, `stabilizer.mass` | Yes. The link carries weight only. The lateral load goes through the bottom brackets (R2-4 above) |
| R2-15a | placeholders.md `gear_guard_1` ("no drive-enable interlock"), Design Note 55 (8) | Yes for the guard. The drivers-locked-out rule is owned at 8.7, but its scope is the mesh only (gap G-6) |

### 1.2 MOVED rows

Each owner and step is correct. Two have sequencing holes:
- **R2-16a, d, g, h.** The 8.3 list writes statuses whose values come later. The pad, post, arm and cleat rating and the foot moments come from 8.6 (R2-16g says "value from 8.6"). The stand-path coaxiality entries [0] and [1] come from the stand at 8.5. Steps rows 8.5 and 8.6 do not list writing those values back into `stop.rated_load`, `icd.column_foot_moment` and `icd.coaxiality_chain`. As written, 8.3 lands text that nobody comes back to fill. FIX 8.
- **R2-13.** Owner and step are right (Sean, 8.5), but the row drops a check and misses part of the loop. See 1.4 (stall-down) and FIX 2 and 3.

### 1.3 KEPT and RETIRED rows that are wrong on 12.4

| Row | Problem | FIX |
|---|---|---|
| R2-18d (KEPT, "stays retired") | Section 1 retires both "push rod, pucks, liner push-pop" and the "taller collet alternate", on "the kept 32 mm collet (Design Note 34)". Quinn's receiver note item 4 reverses the taller-collet half: collets 3 to 4 times longer (DECLARED). Open Questions Q5 already records the reversal, so section 6 and the Open Questions table disagree | FIX 1 |
| R2-1 (KEPT, no owner) | The row holds two items that 12.4 changes and nobody owns. (a) The controller I/O list loses the pin switch and three guard interlocks and gains a lamp output. (b) The top stop takes the full-current homing stall: 409.44 N per screw, 1228.32 N for three (S3 RPT f_stall at T 0.6, MEASURED in section 1; DERIVED x 3). On 12.4 the stop sleeve sits under a top-guide block at `jackscrew.top_guide_z` 1863.5 (12.4 source text, MEASURED). The hold list holds the part (8.6) but no rating is owned | FIX 4 |
| R2-6a (KEPT) | "The 12.4 screw is 820.56" compares the length key with the old drawn bar. The bar the vendor cuts is 831.56 ("drawn bar (screw_end bottom to guide top) 831.56, was 911.00", 12.4 `jackscrew.length` source, MEASURED) | FIX 6 |
| R2-15e (KEPT) | "+21.05 in z_S" counts the datum change only. F-9 also records the 12.3 drop of 12 in z_A for everything above the base, a net +9.05 where that applies (DERIVED). Travel also falls from 650 to 625. The 8.3 restatement must derive the value from the 12.4 keys, not add 21.05 | FIX 6 |
| R2-11 (RETIRED) | Retiring the pin is right. The row still carries live work (Sean, 8.6, lamp and controller output), and D82-1 does not check owners on RETIRED rows. The old operator sequence (park, re-home, pin in, load, pin out) retires with no replacement (gap G-6) | FIX 4, FIX 11 |

### 1.4 Load loops on the 12.4 layout

| Loop | 12.4 path | Owner today | Verdict |
|---|---|---|---|
| Weight W 624.58 N (DERIVED, 6.2) | ring, nut, screw, anchor pair, anchor block and load-cell carrier (+79.44), column, foot plate, arm, floor pad, plywood, floor | R2-2 (8.6), R2-10 feet (8.6) | Owned |
| Torque reaction (10 N m at the core, DECLARED DN23-c) | drill, pinion motors, ring, **printed top brackets**, one HGH15CA, upper rail, column, foot, star, node, stand, collet, core | R2-16j (8.3 text); brackets (R2-4, 8.6); collet-to-stand key R2-18a (8.5) | The R2-16j text leaves out the printed top brackets. FIX 5 adds them |
| Stall-down N5 1852.90 N = 3 x 409.44 + 624.58 (DERIVED) | drill, core, collet grip or seat, stand, stand node pad (M6 roll-in T-nuts in the C, A and B top slots, 12.4 `base.stand_node`), member C, **node wedges** (printed CF-PC, 4 x M6 roll-in T-nuts per leg), arms A and B, foot plates, columns, anchors, screws in tension, nuts, ring, iris pinions, race | R2-13 (stand only, 8.5) | **Two links have no owner.** (i) The core's axial reaction: section 6 retires the carrier-annulus bearing check (12.91 MPa) "with the receiver path". The core still carries N5 in compression into whatever holds it (collet grip or a seat), against the prescribed compressive strength in Quinn's receiver note item 5. FIX 2. (ii) The node joint: column a's and b's shares cross the printed wedges in bending. At N5/3 = 617.63 N per foot and a 260 lever (R 290 less C's 30 half-width), the moment at the node face of each arm is 160.6 N m. It is 117.3 N m if the stand flange bears on A and B at r 100 (DERIVED; premise equal thirds per foot, load at the axis). Quinn's FE rated stiffness at 100 N side load, not strength at N5. The hold list holds the wedges for "walls, web, T-nut holes, print setup" only. FIX 3 |
| Stall-up 1228.32 N (homing at full current) | nut housing, stop sleeve, top-guide block, column (screw in compression, S3-2 stall-up margin 7.76) | none (R2-1 KEPT, no due) | FIX 4 |
| Landing on pads (every capture at full current) | ring, pad, post, arm (on the stack, `descent.arm_z` 1034.48), column, anchor, screw, nut, ring | R2-10, R2-16a, R2-17a (8.6) | Owned |
| Lateral 100 N | stabilizer rollers, stabilizer ring, **printed bottom bracket on one HGH15CA**, lower rail, column, foot, star, node, stand, collet, core | R2-4 (8.6 bracket); stiffness closed by Quinn on two blocks | One block is not covered by Quinn's closure until B7-2 is answered. FIX 5, FIX 9 |
| Stand and collet path (replaces the receiver seat) | collet in the stand, stand on the pad, pad on C | R2-13, R2-18a, R2-18b, Q5 (8.5) | Owned, except the core axial reaction (FIX 2) and the load cases the collet length is sized on (gap G-2) |

## 2 Interfaces the 12.4 layout creates

Some of these are owned only as parts on the hold list or in the Steps rows, with no load or tolerance attached. Each gap below is named with a Step 8.x owner.

| # | Interface | Owned as part | Unowned | Proposed owner |
|---|---|---|---|---|
| G-1 | Stand to base member C (pad M6 T-nuts in C, A and B; node wedges) | Stand and pad holes (hold list, 8.5); wedges, geometry only (8.5) | N5 strength of the pad T-nut joint and the node wedges. R2-16m's descent loop text stops at "member C, star" | Sean, Step 8.5 (FIX 3) |
| G-2 | Collet to stand, and collet to core | R2-18a key, R2-18b pads, Q5 length (8.5) | The core's axial reaction at N5 (FIX 2). No row names the load cases the collet length is sized on: N5 axial, 10 N m torque, 100 N lateral at the tip, against the core's compressive and tensile limits (Quinn note item 5) | Sean, Step 8.5 |
| G-3 | Printed brackets to rings and carriages | Top and bottom brackets, ring link holes (hold list, 8.6) | Torque-reaction route in R2-16j. One-block bottom bracket against 0.143 (B7-2). Bolt-preload relaxation in printed clamps (Quinn's overlay carries 24 h and 720 h relaxation terms) needs a re-torque step in the assembly order | Sean, Step 8.6; re-torque at Step 8.7 |
| G-4 | Rail to column | "Every hole through the columns: rail mounting" (hold list, 8.6) | Rail straightness and parallelism, across three columns and between the two runs on one column. These must meet the coaxiality allocations R2-16h keeps unchanged: [2] 0.283 column foot, [3] 0.15 carriage guide (sum 0.953 pinned by test_P10_coaxiality_chain). Those allocations were set for welded steel feet on a base plate, not printed gussets on a 30-6060 star | Sean, Step 8.6 (allocations confirmed or re-split; written back per FIX 8) |
| G-5 | Load-cell box to plywood | Seat and screws (hold list, 8.5; Design Note 55 (6)) | The cable route from the three anchor load cells (z about 1050, MEASURED `anchor_bearing_z` 1057.94) down to the box beside foot c, and the box-to-controller link | Sean, Step 8.7 (BOM and assembly order) |
| G-6 | Enable lamp and lead-only hold | Lamp hardware (R2-11, 8.6) | The controller I/O list (R2-1 has no owner). The load and unload sequence with no pin: R2-15a's drivers-locked-out rule covers the mesh only, and R2-11's pin sequence retires with no replacement | I/O: Sean, Step 8.6 (FIX 4). Sequence: Step 8.7 (FIX 11) |
| G-7 | Top stop (top-guide block, stop sleeve) | "top stop sleeves", "top-guide blocks" (hold list, 8.6) | Rating against stall up 1228.32 N | Sean, Step 8.6 (FIX 4) |

## 3 Open Questions: Quinn waits and the motor model

| Row | Due as written | Step that first needs it | Blocks 8.3 or 8.4? |
|---|---|---|---|
| N8, N9 | needed by 8.3 | 8.3 (ASSEMBLY.md ICD rows R2-16f, l, m, o; test_P10 source) | **Yes, 8.3 in part.** Batch 7 B7-3 is drafted and held for Sean to send. Without an answer, 8.3 makes no ASSEMBLY.md ICD edit (B7-3's own fallback), and test_P10 stays red on each 12.4 key in the 8.3 full pytest if Quinn says no. FIX 10: send batch 7 before 8.3 opens, and state the fallback in the 8.3 row |
| Q2 | 8.5 | 8.5 (collet top and stand clearances). 8.4 writes the clearance tests on params keys, so ASSUMED values serve | No |
| N13 | 8.5 | 8.5 (slice arithmetic) | No |
| N15 | 8.5 | 8.5 (collet top). 8.4 uses Quinn's ASSUMED `iris_envelope` placeholder | No |
| N14 | 8.8, record only | No Sean part reads it | No |
| N6 | 8.7 (operating sequence) | **8.5.** Taking a 500 mm core out of the raised drill sets the clear height between the parked drill tip and the collet top, and the collet grows 3 to 4 times at 8.5. If the core leaves downward, the stand and collet must leave room. If it leaves upward, the hook height (R2-15e, 8.3) is affected | No, but it is due too late. FIX 7 |
| Q8, DN23-a, R2-7a | 8.6 | **8.4.** `liftmotor.length` is 48 ASSUMED, "no source" (MEASURED). The motor hangs under its anchor block. Quinn sized the stabilizer bottom-bracket torsion box to "g 10 under the lift motor at top_stop" (layout "Bottom bracket", DECLARED). The 8.4 work order fixes that envelope. A 0.45 N m class passes the capture lift at 96.9 percent, 2.38 kg from failing (DERIVED, 6.2). If the on-hand motor is that class, a purchase decision must come before 8.7. The motors are on Sean's shelf, so the model can be read today | No hard block. Due moves to 8.4. FIX 7 |
| R2-8, R2-9 (curve, model read) | 8.6 | 8.6 (firmware limits) | No |
| B7-1 (b), B7-2, B7-5 (no Open Questions rows) | none | B7-5 at 8.4 (naming, has a fallback); B7-1 (b) and B7-2 at 8.6 (rail runs, bottom bracket) | No, but untracked. FIX 9 |

## 4 step2_check.py frozen-set branch

It does not hide a real failure (MEASURED: my run is green; the Engineer's B run, with S4 r8 un-marked, fires X2-5g, h and i).
- `latest_accepted` falls back to a frozen record only when a sketch has no live record. A partial freeze or a new live 2D revision fails loudly at X2-5h.
- X2-3 retires whenever S6 is frozen. The rail count it guarded is now checked by blockout_check.py (planted "6 runs from 4 rails", 8.1).
- X2-6 skipping `superseded_by` affects wildcard expansion only.

Two notes, not FIXes:
- X2-1, 2, 4 and 6 now certify history at W 82.51 kg. Their "pass: clean" lines say nothing about 12.4. Section 6 governs.
- `--controls` was not re-run, and its fixtures need live records. The 8.8 re-run should run step2_check.py without `--controls`, or record the control set as certified at the Step 2 close. The new branches X2-3f and X2-5g, h, i have no standing scripted controls, only the one hand-run B.

## Verdict: FIX (12)

1. **R2-18d is wrong as KEPT.** Basis: Quinn's receiver note item 4 (longer collets) reverses the taller-collet half of the Design Note 34 retirement. Edit (step2_lift_decision.md 6.1, The Engineer), R2-18d row:
   - Disposition: REPLACED.
   - 12.4 effect: "Push rod, pucks and liner push-pop stay retired (Design Note 34); the taller-collet alternate is reversed: collets 3 to 4 x longer, scripted (Quinn receiver note item 4; Q5)".
   - Key cell: `12.4 placeholder; `research/quinn/sketch3d/placeholders.md` "Sean (receiver / collet redesign, Design Notes 28)"`.
   - Owner: Sean. Step: 8.5.
   - Counts become KEPT 17, REPLACED 5.
2. **R2-13 drops the core's axial check.** Basis: section 6 retires the carrier annulus 12.91 MPa "with the receiver path", but the core still carries N5 into the collet grip or a seat, against the prescribed compressive strength (Quinn note item 5). Edit, R2-13 last cell: replace "Carrier annulus 12.91 MPa retires with the receiver path" with "The core's axial reaction at N5 (collet grip or seat bearing; was the carrier annulus 12.91 MPa on the receiver path) is checked at 8.5 against the core's prescribed compressive strength". Add the same clause to Open Questions N5.
3. **The stall-down loop crosses unrated printed node wedges and pad T-nuts.** Basis: 160.6 N m per arm at the node face at N5 (DERIVED, 1.4). Quinn rated stiffness, not strength. Edits:
   - R2-13 effect: "... the stall-down path is collet, stand, stand node pad and its M6 T-nuts, member C, node wedges, arms A and B, feet".
   - Owner: "Sean (stand, pad joint and node wedges rated to N5)".
   - R2-16m effect: add "node wedges".
   - Steps row 8.5: see Gameplan lines item 3.
4. **R2-1 has unowned work: the stall-up stop and the controller I/O list.** Basis: homing at full current puts 1228.32 N into the top stop (DERIVED). The I/O list changes with Design Note 55 (7) and (8). Edits:
   - R2-1: Owner "Sean (top stop and top-guide block rated to stall up 409.44 N per screw; controller I/O list: three home switches in, enable lamp out, pin and guard inputs deleted)". Step "Step 8.6".
   - R2-11: leave RETIRED. Point its owner cell at R2-1 for the lamp.
5. **R2-4 cites the lift carriage only.** Basis: 12.3 `guide.stab_block_count` reads 2. One block rests on Quinn note item 6 and Design Note 55 (4), with B7-2 open. Edits:
   - R2-4 key cell: add `guide.stab_block_count` (12.3, 2; set to 1 at 8.3 per Quinn handoff note item 6 and Design Note 55 (4); low-band estimate 0.109 against 0.143 with Quinn as B7-2).
   - R2-4 owner: "Sean (bracket detailing; rail mounting to the coaxiality allocations [2] 0.283, [3] 0.15)".
   - R2-16j effect: insert "printed top brackets" between "carriages" and "rails".
6. **Two KEPT rows carry wrong numbers.** Edits:
   - R2-6a: "the 12.4 screw is 820.56" becomes "the 12.4 drawn bar is 831.56 (`jackscrew.length` 820.56 source)".
   - R2-15e: "Hook height moves +21.05 in z_S" becomes "Hook height re-derived at 8.3 from the 12.4 keys (datum +21.05 in z_S, 12.3 base stack -12 in z_A, travel 625)".
7. **N6 and the motor model are due too late.** Basis: section 3 above. Edits: Gameplan lines items 1, 2 and 4. Section 6 R2-7a Step becomes "Step 8.4 (model, holding torque, body length; curve may follow at 8.6)".
8. **8.3 writes statuses whose values arrive at 8.5 and 8.6, and nobody writes them back.** Edit: Steps rows 8.5 and 8.6 gain the write-back (Gameplan lines items 3 and 6).
9. **Batch 7 items B7-1 (b), B7-2 and B7-5 have no Open Questions rows.** Edit: add N17 to N19 (Gameplan lines item 5).
10. **N8 and N9 block the ASSEMBLY.md and test_P10 part of 8.3, and batch 7 is unsent.** Edit: Steps row 8.3 gains an entry condition (Gameplan lines item 7). Sean sends batch 7 before 8.3 opens.
11. **The load and unload sequence under the lead-only hold has no owner.** Basis: the R2-11 pin sequence retired, and R2-15a's rule covers the mesh only. Edit: Steps row 8.7 (Gameplan lines item 8), which also takes the load-cell cable route (G-5) and the printed-clamp re-torque (G-3).
12. **Record keeping.** (a) Delete the duplicated Progress Log line (item 9). (b) Steps row 8.2 status records that D82-1 covers R2 rows only, with the Design Note 54 items and hold-list lines checked by hand here, and the review outcome (item 10).

After FIXes 1 to 6 The Engineer re-runs step82_check.py (D82-1 counts change to KEPT 17, REPLACED 5). After the gameplan lines, D82-3 should read 19 ANSWERED, 16 OWNED.

## Gameplan lines to change

1. Open Questions, row Q8 (due 8.6 to 8.4).
Old:
```
| Q8 | Manual or powered travel; feed control | OWNED: powered travel, loaded lift 7.5 mm/s, rapid only unloaded, homing at full current ruled (Design Note 46 D4, addendum (a)); restated at W 63.67 kg: rapid threshold 0.375 N m, capture lift 0.436 N m at mu 0.20 (step8.2_engineer_w_restatement.md section 2); open: the lift motor model and pull-out curve (R2-7a, R2-8). Detail 3 closed this ANSWERED at Step 3; an OWNED status with a later due is Sean's ruling at the 8.2 gate | Sean (R2-7a model and curve), Step 8.6 |
```
New:
```
| Q8 | Manual or powered travel; feed control | OWNED: powered travel, loaded lift 7.5 mm/s, rapid only unloaded, homing at full current ruled (Design Note 46 D4, addendum (a)); restated at W 63.67 kg: rapid threshold 0.375 N m, capture lift 0.436 N m at mu 0.20 (step8.2_engineer_w_restatement.md section 2); open: the lift motor model and pull-out curve (R2-7a, R2-8). The model and body length are due at 8.4 because `liftmotor.length` (48 ASSUMED) bounds the stabilizer bottom bracket ("g 10 under the lift motor at top_stop"); the curve may follow at 8.6. Detail 3 closed this ANSWERED at Step 3; an OWNED status with a later due is Sean's ruling at the 8.2 gate | Sean (R2-7a model and body length by Step 8.4; curve), Step 8.4 |
```

2. Open Questions, row DN23-a.
Old:
```
| DN23-a | NEMA 17 count on hand | OWNED: counts answered 2026-12-03 (Design Note 45 item 6: at least six NEMA 17 and three NEMA 23); model and pull-out curve open (R2-7a). At W 63.67 kg the capture lift needs 72.7 percent of 0.6 N m and 96.9 percent of a 0.45 N m class (marginal) | Sean (owns the motors; model and curve), Step 8.6 |
```
New:
```
| DN23-a | NEMA 17 count on hand | OWNED: counts answered 2026-12-03 (Design Note 45 item 6: at least six NEMA 17 and three NEMA 23); model and pull-out curve open (R2-7a). At W 63.67 kg the capture lift needs 72.7 percent of 0.6 N m and 96.9 percent of a 0.45 N m class (marginal; a 0.45 class may need a purchase before 8.7) | Sean (owns the motors; model and body length), Step 8.4 |
```

3. Steps row 8.5.
Old:
```
| 8.5 | Base and stand package: stand on the node pad, receiver and holder re-seat, collet generator, slice arithmetic, cross members, load-cell box seat, wedge and gusset detail, G11, G12, R2-13, R2-18a, R2-18b | The Engineer, The Loftsman and The Topologist (combined cross-review with 8.6), The Designer (exploratory and production gates, image-capable), Sean (M2 on section renders) | 8.4 suite green; section renders | Not started |
```
New:
```
| 8.5 | Base and stand package: stand on the node pad, receiver and holder re-seat, collet generator, slice arithmetic, cross members, load-cell box seat, wedge and gusset detail, G11, G12, R2-13, R2-18a, R2-18b; stand, pad M6 T-nut joint and node wedges rated to N5 1852.90 N; the core's axial reaction at N5 against its compressive strength; collet length load cases (N5, 10 N m, 100 N lateral); clear height for removing the 500 mm core (N6); stand-path coaxiality entries [0], [1] written back to `icd.coaxiality_chain` | The Engineer, The Loftsman and The Topologist (combined cross-review with 8.6), The Designer (exploratory and production gates, image-capable), Sean (M2 on section renders) | 8.4 suite green; section renders | Not started |
```

4. Open Questions, row N6.
Old:
```
| N6 | Removing the 500 mm captured core from the raised drill (tied to DN23-e) | OWNED: removing the 500 mm captured core from the raised drill; no answer from batch 1 | Quinn (answer); Sean (operating sequence in the assembly order), Step 8.7 |
```
New:
```
| N6 | Removing the 500 mm captured core from the raised drill (tied to DN23-e) | OWNED: removing the 500 mm captured core from the raised drill; no answer from batch 1; the removal direction sets the clear height between the parked tip and the longer collet (8.5) or the hook height (R2-15e, 8.3) | Quinn (answer, needed by Step 8.5); Sean (operating sequence in the assembly order, Step 8.7) |
```

5. Open Questions, insert after row N16.
Old:
```
| N16 | Quinn's lift-stall 933 N (eta 0.33) lies 11.76 N above the Tr14x3 stall-up band 749.99 to 921.24 N; the S3 load table governs (Design Note 37 A9, 1A) | ANSWERED 2026-12-01: the S3 load table governs (source: `research/sean/gameplan.md` "Quinn's 933 N (eta 0.33) lies 11.76 N above it"); at T 0.6 the stall band is 999.98 to 1228.32 N and 933 N lies below it; no check reads 933 N | Quinn heard it with batch 4 |
```
New:
```
| N16 | Quinn's lift-stall 933 N (eta 0.33) lies 11.76 N above the Tr14x3 stall-up band 749.99 to 921.24 N; the S3 load table governs (Design Note 37 A9, 1A) | ANSWERED 2026-12-01: the S3 load table governs (source: `research/sean/gameplan.md` "Quinn's 933 N (eta 0.33) lies 11.76 N above it"); at T 0.6 the stall band is 999.98 to 1228.32 N and 933 N lies below it; no check reads 933 N | Quinn heard it with batch 4 |
| N17 | Rail runs: may all six HGR15 runs be cut 701.4 with one block per stabilizer carriage (batch 7 B7-1 (b)) | OWNED: runs 3 x 701.4 and 3 x 762.8 per Design Note 55 (3) stand until answered; block-out r2 cuts 762.8 (long, trimmable) | Quinn (batch 7 B7-1, held for Sean to send), needed by Step 8.6 (rail mounting) |
| N18 | One-block stabilizer stiffness: 0.162 N/um nominal, 0.109 at the low band against 0.143 (batch 7 B7-2; step_replan_manager_open.md F-4); Quinn's 12.3 `guide.stab_block_count` reads 2 | OWNED: one block per Quinn handoff note item 6 and Design Note 55 (4); Quinn's stiffness closure is on two blocks | Quinn (batch 7 B7-2), needed by Step 8.6 (bottom bracket) |
| N19 | Collet leaves named "segments" in place of "finger" (batch 7 B7-5; test_P22 LANG_BANNED) | OWNED: "segments" used in Sean's files until answered | Quinn (batch 7 B7-5), needed by Step 8.4 (work order naming) |
```

6. Steps row 8.6.
Old:
```
| 8.6 | Rings, columns and rail hardware package: ring within r 235 at the rails, link holes, one-block stabilizer bracket, top bracket, rail mounting, tie ring box at r 326, anchor and load-cell carrier, descent arms, hold per Decision 7, G1, R2-17a/b/f, R2-18c | as 8.5 | as 8.5 | Not started |
```
New:
```
| 8.6 | Rings, columns and rail hardware package: ring within r 235 at the rails, link holes, one-block stabilizer bracket, top bracket, rail mounting, tie ring box at r 326, anchor and load-cell carrier, descent arms, hold per Decision 7, G1, R2-17a/b/f, R2-18c; top stop and top-guide block rated to stall up 409.44 N per screw; controller I/O list (R2-1); rail straightness and parallelism against coaxiality entries [2] 0.283 and [3] 0.15; pad, post, arm and foot ratings and foot moments written back to `stop.rated_load`, `icd.column_foot_moment` | as 8.5 | as 8.5 | Not started |
```

7. Steps row 8.3.
Old:
```
| 8.3 | Params and tests: 12.3 and 12.4 keys into params.yaml (63 Sean-owned signed), overlay reduced, R2-16 statuses and ASSEMBLY.md on the stand-node path, test dispositions | The Engineer, The Software Engineer (signs audit), The Systems Engineer (ASSEMBLY.md), Sean (list, then execution) | A4-1 to A4-4 red on an empty list; pytest before and after | Not started |
```
New:
```
| 8.3 | Params and tests: 12.3 and 12.4 keys into params.yaml (63 Sean-owned signed), overlay reduced, R2-16 statuses and ASSEMBLY.md on the stand-node path, test dispositions. Opens after batch 7 is sent; without Quinn's B7-3 answer, 8.3 edits params and tests, makes no ASSEMBLY.md ICD edit (R2-16f, l, m, o held) and records test_P10 as held on N9. Statuses whose values come from 8.5 or 8.6 (R2-16a, d, g, h) land marked pending, with the write-back step named | The Engineer, The Software Engineer (signs audit), The Systems Engineer (ASSEMBLY.md), Sean (list, then execution) | A4-1 to A4-4 red on an empty list; pytest before and after | Not started |
```

8. Steps row 8.7.
Old:
```
| 8.7 | BOM, cut list, assembly order; block-out r3 shop release (8.7.1 suite, 8.7.2 outline and matrix, 8.7.3 write, 8.7.4 revise) | The Software Engineer (suite), The Engineer (outline, write, fix), The Designer (review) | Suite, outline, write, revise; cut-list check on stock.on_hand; number audit | Not started |
```
New:
```
| 8.7 | BOM, cut list, assembly order; block-out r3 shop release (8.7.1 suite, 8.7.2 outline and matrix, 8.7.3 write, 8.7.4 revise). The assembly order carries the load and unload sequence under the lead-only hold (drivers locked out, enable lamp off, before any reach under the ring or into the mesh), the load-cell cable route from the three anchors to the box beside foot c, and a re-torque step for bolts clamping printed parts | The Software Engineer (suite), The Engineer (outline, write, fix), The Designer (review) | Suite, outline, write, revise; cut-list check on stock.on_hand; number audit | Not started |
```

9. Progress Log, remove the duplicated line.
Old:
```
| 8.2 | 2026-12-07 | W restatement input (`step8.2_engineer_w_restatement.md`, report only): W 63.67 kg on 12.4 with Design Note 55 rulings (Quinn's model as drawn 65.07), down 18.84 from 82.51; race ratio 0.878 (was 0.986); N5 1852.90 N; flips: a 0.45 N m class passes the capture lift at 96.9 percent (2.38 kg margin), full current frees a 300 N bind to mu 0.222 (was 0.174), homing at 0.45 not ruled out by mass (R2-1 not reopened). Quinn batch 7 drafted (`step1_quinn_batch7.md`, B7-1 rails, B7-2 one-block estimate, B7-3 N8/N9, B7-5 'segments'; B7-4 dropped), held for Sean to send. |
| 8.2 | 2026-12-07 | W restatement input (`step8.2_engineer_w_restatement.md`, report only): W 63.67 kg on 12.4 with Design Note 55 rulings (Quinn's model as drawn 65.07), down 18.84 from 82.51; race ratio 0.878 (was 0.986); N5 1852.90 N; flips: a 0.45 N m class passes the capture lift at 96.9 percent (2.38 kg margin), full current frees a 300 N bind to mu 0.222 (was 0.174), homing at 0.45 not ruled out by mass (R2-1 not reopened). Quinn batch 7 drafted (`step1_quinn_batch7.md`, B7-1 rails, B7-2 one-block estimate, B7-3 N8/N9, B7-5 'segments'; B7-4 dropped), held for Sean to send. |
```
New:
```
| 8.2 | 2026-12-07 | W restatement input (`step8.2_engineer_w_restatement.md`, report only): W 63.67 kg on 12.4 with Design Note 55 rulings (Quinn's model as drawn 65.07), down 18.84 from 82.51; race ratio 0.878 (was 0.986); N5 1852.90 N; flips: a 0.45 N m class passes the capture lift at 96.9 percent (2.38 kg margin), full current frees a 300 N bind to mu 0.222 (was 0.174), homing at 0.45 not ruled out by mass (R2-1 not reopened). Quinn batch 7 drafted (`step1_quinn_batch7.md`, B7-1 rails, B7-2 one-block estimate, B7-3 N8/N9, B7-5 'segments'; B7-4 dropped), held for Sean to send. |
```

10. Steps row 8.2 status.
Old:
```
Engineer draft 2026-12-07 (research/sean/cr_scratch/step8.2_engineer_freeze.md): five records frozen, --stale 0 records; step82_check.py red 147 then green; Step 2 record section 6 (51 rows); Open Questions 19 ANSWERED, 13 OWNED; Systems Engineer review and Sean confirmation pending |
```
New:
```
Engineer draft 2026-12-07 (research/sean/cr_scratch/step8.2_engineer_freeze.md): five records frozen, --stale 0 records; step82_check.py red 147 then green; Step 2 record section 6 (51 rows); Open Questions 19 ANSWERED, 13 OWNED. Systems Engineer review 2026-12-07 (research/sean/cr_scratch/step8.2_systems_engineer_review.md): FIX 12 (R2-18d reversed by Quinn note item 4; core axial reaction and node wedges in the stall-down loop; top stop and I/O list under R2-1; one-block stabilizer under R2-4; N6 and the motor model due earlier; N17 to N19 added); D82-1 covers R2 rows only, Design Note 54 items and hold-list lines checked by hand (all owned); section 6 fixes and Sean confirmation pending |
```

## Re-check

Inputs: step8.2_engineer_freeze.md sections 7 and 8; step2_lift_decision.md 6.1 and 6.3; step82_check.py with D82-4; the live gameplan with the orchestrator's ten items applied.

Runs (TMP, TEMP on D:, PYTHONDONTWRITEBYTECODE=1; logs in D:/Unleashed Robotics/_scratch/cutjig/open4/y82/logs/re_*.log, MEASURED):
- step82_check.py: exit 0. D82-1 51 rows (KEPT 17, REPLACED 5, MOVED 24, RETIRED 5); D82-2 37 pairs, 62 citations; D82-3 36 rows (20 ANSWERED, 16 OWNED); D82-4 7 rows.
- step2_check.py: exit 0. X2-1, 2, 4, 5, 6 pass; X2-3 retired; 30.1 s.

**Defect the fix pass introduced: Open Questions row N16 appears twice** (gameplan l.1325 and l.1326, identical, MEASURED). This is the application of my item 5. The Old line was kept and the New block, which repeats it, was inserted after it. It is the same failure as freeze item 35 (the Progress Log duplicate). D82-3 passes because it does not reject a repeated row ID: D82-1 checks section 6 for duplicates (`dup`), and `d82_3` does not. The reported 20 ANSWERED is 19 rows plus the duplicate (DERIVED: 36 rows less 16 OWNED, with N16 counted twice).

| Item | Status | Basis |
|---|---|---|
| FIX 1 R2-18d | CLOSED | REPLACED, key source resolves, Sean 8.5 (6.1 l.310) |
| FIX 2 core axial reaction | OPEN | The R2-13 cell is fixed. Open Questions N5 does not carry the clause (gameplan l.1314, MEASURED). The fault is mine: FIX 2 asked for the clause but I gave no gameplan line for it. Line below |
| FIX 3 stall-down loop | CLOSED | R2-13 effect and owner, R2-16m, Steps row 8.5, 6.3 G-1 |
| FIX 4 R2-1 | CLOSED | Owner and Step 8.6 on the top stop and the I/O list; R2-11 points at R2-1. D82-1 owner-needs-step rule is red-first with control B5 |
| FIX 5 R2-4 | CLOSED | `guide.stab_block_count` 2 to 1, B7-2 and N18 cited; rail-mount allocations in the owner cell; R2-16j names the printed top brackets |
| FIX 6 R2-6a, R2-15e | CLOSED | 831.56; hook height re-derived at 8.3 |
| FIX 7 due dates | CLOSED | R2-7a Step 8.4; Q8, DN23-a Step 8.4; N6 needed by 8.5 (gameplan l.1301, 1305, 1315) |
| FIX 8 write-back | CLOSED | Steps rows 8.3, 8.5, 8.6 applied |
| FIX 9 N17 to N19 | OPEN | The rows are present and D82-3 reads them, but the insert duplicated N16 |
| FIX 10 8.3 entry | CLOSED | Steps row 8.3 applied |
| FIX 11 load and unload sequence | CLOSED | Steps row 8.7; 6.3 G-6 |
| FIX 12 record keeping | CLOSED | (a) `grep -c` gives 1. (b) The Steps row 8.2 status records that Design Note 54 items and hold-list lines are hand-checked |
| G-1 to G-7 | CLOSED | 6.3 holds one row each with owner and Step 8.5 to 8.7; D82-4 red-first with Z, B1, B2 |

Note (no FIX): section 6.3 sits before 6.2 in step2_lift_decision.md (l.314, l.326). The order is cosmetic; D82-4 finds the table by its header.

### Fixes still due

1. Delete the duplicate N16 row (gameplan line 1 below).
2. Add the core axial clause to N5 (gameplan line 2 below).
3. step82_check.py D82-3: fail on a repeated Open Questions row ID, red-first on the current gameplan (N16) and green after line 1. The Engineer owns this, with a planted-duplicate B control.

### Gameplan lines to change

1. Open Questions, duplicate row N16.
Old:
```
| N16 | Quinn's lift-stall 933 N (eta 0.33) lies 11.76 N above the Tr14x3 stall-up band 749.99 to 921.24 N; the S3 load table governs (Design Note 37 A9, 1A) | ANSWERED 2026-12-01: the S3 load table governs (source: `research/sean/gameplan.md` "Quinn's 933 N (eta 0.33) lies 11.76 N above it"); at T 0.6 the stall band is 999.98 to 1228.32 N and 933 N lies below it; no check reads 933 N | Quinn heard it with batch 4 |
| N16 | Quinn's lift-stall 933 N (eta 0.33) lies 11.76 N above the Tr14x3 stall-up band 749.99 to 921.24 N; the S3 load table governs (Design Note 37 A9, 1A) | ANSWERED 2026-12-01: the S3 load table governs (source: `research/sean/gameplan.md` "Quinn's 933 N (eta 0.33) lies 11.76 N above it"); at T 0.6 the stall band is 999.98 to 1228.32 N and 933 N lies below it; no check reads 933 N | Quinn heard it with batch 4 |
```
New:
```
| N16 | Quinn's lift-stall 933 N (eta 0.33) lies 11.76 N above the Tr14x3 stall-up band 749.99 to 921.24 N; the S3 load table governs (Design Note 37 A9, 1A) | ANSWERED 2026-12-01: the S3 load table governs (source: `research/sean/gameplan.md` "Quinn's 933 N (eta 0.33) lies 11.76 N above it"); at T 0.6 the stall band is 999.98 to 1228.32 N and 933 N lies below it; no check reads 933 N | Quinn heard it with batch 4 |
```

2. Open Questions, row N5 (fragment).
Old:
```
step8.2_engineer_w_restatement.md section 2); R2-13 MOVED to 8.5 | Sean (stand rating), Step 8.5 |
```
New:
```
step8.2_engineer_w_restatement.md section 2); R2-13 MOVED to 8.5; the core's axial reaction at N5 (collet grip or seat; was the carrier annulus 12.91 MPa on the receiver path) is checked at 8.5 against the core's prescribed compressive strength | Sean (stand, pad joint, node wedges and core axial reaction), Step 8.5 |
```

After both lines, D82-3 should read 35 rows, 19 ANSWERED, 16 OWNED.

**Final verdict: FIX (3: duplicate N16, N5 clause, D82-3 duplicate-ID rule).**
