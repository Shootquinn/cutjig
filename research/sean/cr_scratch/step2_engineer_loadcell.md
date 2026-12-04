## Corrections to the brief

1. **K 0.7 credit stiffness.** The brief (task 2) and the Design Note 48 addendum give 3.7e7 N mm/rad, the L0 value. L0b section 3 gives 3.53e7 N mm/rad in series (DERIVED): carrier web 6.05e7, cell torsion about 9.6e7 on an ASSUMED section, seat clamp 7.74e8. The S3 record NOTE carries 3.53e7. The S3 figure text carries 3.5e7, as L0b section 3 words it. Gameplan item 6.1.
2. **S6-5 loop chains.** The 41 bracket_anchor occurrences in s6_spec.yaml (L0) are confirmed: 41 (MEASURED, pre-change copy). The chains held 36 link lines with a bracket_anchor end: 18 carrier-to-member links and 18 block-to-carrier links (MEASURED).
3. **Row split.** The brief asks for loadcell_a/b/c and seat_a/b/c rows. A single row cannot draw an L seat with clamp bolts or a carrier with a foot. Each set is 7 rows:
   - bracket_anchor_l is the carrier web (plan_poly, row id kept).
   - loadcell_foot_l is the carrier foot.
   - loadcell_l is the cell or filler envelope 130 x 30 x 22 with the two 6 mm end spacers.
   - loadcell_seat_l is the shelf with the leg top; loadcell_seat_leg_l is the leg.
   - loadcell_clamp_l and loadcell_clamp_low_l are the two M8 x 80 bolts, each with its sleeve and washer.

   The carrier web/foot and the seat/leg pairs are one_body links.
4. **Coupling sleeve footprint.** The coupling sleeve footprint changed from the circumscribing circle (r 29.70) to the 42 mm square (liftmotor.coupling_sleeve_side, faces radial) in S1, S2, S3 and S6. The carrier web sits 2.0 off the sleeve face (L0 2 (1)), so the circle reads as an overlap. This is a drawing-convention change: the part is unchanged.
5. **Cable.** The cable is not_drawn in S2, with the route by text. The S2-9 gate holds the drop line outboard of the cell end and clear of the lift motor, coupling sleeve and anchor (section 1.4).
6. **Member c in the S3 section.** Two parts are deferred, each with its cause (item 3 of the task, section 1.3):
   - The carrier web c lies wholly behind the cut anchor block c and coupling sleeve c.
   - The plane cuts the clamp bolts c square to their axis.
7. **Harness change outside the brief.** sketch_common.depth_split now samples z at least every 2.0 mm (HDEP_DZ). The old fixed 5 samples skipped the 6.4 mm gap under the anchor bore, and HDEP found the loadcell_c area drawn dashed where it is visible (10 samples, MEASURED, logs/dbg_s3a.log). The Software Engineer should review this change.
8. **S3 inset section letter.** The S3 inset 'A' letter moved off the cut line end (offset 2 pt away from the line). It sat on cell/seat a in the inset, and K4 failed on it.

## 1 Spec edits

### 1.1 Overlay (proposed_params.yaml)

- **New section `loadcell`, 61 keys** (MEASURED count): 45 ASSUMED, 16 DERIVED, tagged as L0b section 2 tags them. Keys the Designer marked DECLARED by Sean (body, thread, hole layout, capacity, side, seat_attach, box) carry status ASSUMED under the K2 citation rule, with "DECLARED by Sean" in the source.
- **Keys added beyond the L0b list.** Each is a drawing or gate value read from L0/L0b text; none is a new design value:
  - web_s [184, 226] (L0 2 (1) parts table).
  - end_bolt_len [40, 30] (L0b 1.5).
  - end_bolt_head [10, 6]. D10 is from L0b 1.5; the head height 6 is ISO 4762 k = d (item 5.1).
  - clamp_bolt_d 8, clamp_bolt_len 80, clamp_washer [16, 1.6], clamp_head_h 5.3 (L0b 1.1).
  - cable_s 306 (L0 2 (4) "s 306 or more").
- **mount_stiffness_min** is written 5490000 (5.49e6 N mm/rad DERIVED). PyYAML reads `5.49e6` as a string, and the RPT format then fails.
- W stays 82.51 kg (DERIVED, s3_spec load_cases). Every load-cell part is fixed mass, outside W.

### 1.2 Rows (MEASURED counts)

| Sketch | Rows before | After | Added | Changed |
|---|---|---|---|---|
| S1 r16 | 96 | 108 | 12: the a, b sets (6 new rows each) | bracket_anchor_a, _b: radial arm to carrier web plan_poly; coupling_a, _b footprint square; G sibling lines for foot, cell, seat |
| S2 r16 | 112 | 131 | 19: the a, b, c sets (18) and loadcell_box | bracket_anchor_a, _b, _c as carrier webs; coupling sleeves square; part_list, figure note, descent-arm and lug G sources |
| S3 r14 | 80 | 92 | 12: c foot, cell, seat (axes section + inset, section_class beyond) and seat leg (section, beyond); a, b foot, cell, seat, carrier (inset only) | bracket_anchor_c: inset only (section: not_drawn); anchor_c label_at z 1015 to 1025; coupling_c square |
| S6 r7 | 124 | 136 | 12: carrier foot, cell, seat for a, b, c (inset_plan) | chains (1.5); not_drawn; figure note; s6_clearances text |

The clamp rows and the seat legs of a and b are not in the S3 and S6 insets. The S3 and S6 not_drawn lists name them (rows_s2) and S2 draws them.

### 1.3 Not drawn (new entries)

- **S1:**
  - 'load-cell set c (carrier, cell or filler, seat, clamp bolts)': off_plane, rows_s2, drawn in S2 and S3.
  - 'load-cell transmitter box and cables': off_plane, behind the drill axis in this view.
- **S2:** 'load-cell cables': not_drawn. Route by text: from the cell fixed end outboard to the drop at s 306 (ASSUMED), down the column flank, then along the plate top outside the tray footprint to the box.
- **S3:**
  - 'load-cell carrier web c (section)': deferred, rows [bracket_anchor_c]. Cause: the web lies wholly behind the cut anchor block c and coupling sleeve c (s 184 to 226, z_A 945.5 to 998.5, x -21 to -35, DERIVED). The depth convention reads the cut block's bore as see-through, so the web draws as visible through the block. Harness item 5.6. The inset draws the web.
  - 'seat clamp bolts c (2 x M8 x 80, crush sleeves, washers)': deferred. Cause: the plane x = 0 cuts each bolt and sleeve square to its axis (s 262, z_A 836.5 and 896.5, DERIVED), so each cut face is a disc and two annuli. The section admits circles only as ball sub-artists. A cut circle form is a harness item (5.6). S2 draws the bolts.
  - 'load-cell sets a and b' (rows_s2, inset).
  - 'load-cell transmitter box and cables' (S2).
- **S6:**
  - 'load-cell set c (S3)': deferred to S3 r14 section A-A. Rows: foot, cell, seat, leg c.
  - 'load-cell carrier web c': as S3.
  - 'seat clamp bolts c': as S3.
  - 'load-cell legs, clamps a, b, box and cables': rows_s2.

### 1.4 New checks (checks_s2.py) and controls

| Check | Gate (Design Note 48) | Z | B (plant) | Red-first |
|---|---|---|---|---|
| S2-8 | item (3) M6 tool access at both cell ends at load: the fixed end from below the shelf, the free end from above the foot, columns of head D10 x bolt length | S2-8-Z (live) | S2-8-B1: seat leg s 248 to 285, over the fixed-end M6; fires 3 | error: check absent |
| S2-9 | item (4): cable drop outboard of the cell end; path clear of the lift motor, coupling sleeve square and anchor | S2-9-Z | S2-9-B1: drop at s 205, fires 1 (drop branch). S2-9-B2: cell at s_out 220, \|t\| 2 to 32, fires 9 (clearance branch) | error: check absent |
| S2-10 | addendum D3 A: box on the plate, clear of the through features and the tray footprint | S2-10-Z | S2-10-B1: box at x 70 to 150, fires 3 (slot, foot plate c, foot bolt c) | error: check absent |

- Live measures (MEASURED, s2_checks_r16.json):
  - S2-8: 0 issues over 12 access columns, least plan distance 2.00 mm.
  - S2-9: least 82.22 mm.
  - S2-10: 20.00 mm to the nearest through feature, 10.00 mm to the tray footprint.
- Red-first evidence: logs/red_s2new.log and red_s2new2.log, run on the pre-change code in l1/red. All 7 rows read error, because the check is absent (MEASURED).
- The hole layout, bolt sizes and cable_s that S2-8 and S2-9 read are ASSUMED working values; the user's cell data replaces them. The Software Engineer reviews S2-8, S2-9, S2-10 and their 7 controls (item 5.5).

### 1.5 Chains (S6 and S3)

- **S6 links.** Each of the 18 carrier-to-member links became 4 links:
  - bracket_anchor_l to loadcell_foot_l (one_body)
  - loadcell_foot_l to loadcell_l
  - loadcell_l to loadcell_seat_l
  - loadcell_seat_l to frame_upper_l
- **S6 certifiers.** The 18 block-to-carrier links were re-certified:
  - a, b: "S1 record x\|y", "S2 record x\|y".
  - c: "S2 record x\|y". S1 does not draw set c.
- **S3 chain c.** Chain c carries the same path as declared off-plane links. They are certified by declaration (Designer L0 2 (1)), because set c lies behind the plane.

## 2 Per-sketch results and change list

Every check passes in the four opened sketches (MEASURED, wip/ records). S6 ran with --docs-dir l1/acc, a dry-run accept folder: the new S1 r16, S2 r16, S3 r14 records and the accepted S4 r7, marked accepted, plus the S1 mass report r16.

| Sketch | Record | Checks | Wall |
|---|---|---|---|
| S1 r16 | wip/s1_checks_r16.json | 20 / 20 | 325 s |
| S1 mass report r16 | wip/s1_mass_report_r16.json | W 82.51 kg | 148 s |
| S2 r16 | wip/s2_checks_r16.json | 22 / 22 | 439 s |
| S3 r14 | wip/s3_checks_r14.json | 16 / 16 | 168 s |
| S6 r7 | wip/s6_checks_r7.json | 28 / 28 | 172 s |

**Parts whose pixels changed:**
- **S1, four poses** (s1_pose_*_r16.png):
  - Carriers a, b (web replaces the stub arm; foot).
  - Cell or filler envelopes a, b with end spacers.
  - Seats and seat legs a, b; clamp bolts a, b (two each).
  - Coupling sleeves a, b (square width).
  - Axial-loop note text, figure note, the anchor block b mark.
- **S2** (s2_plan_r16.png):
  - Carriers a, b, c; feet, cells or fillers, seats, legs, clamp bolts a, b, c.
  - Transmitter box on the plate back edge.
  - Coupling sleeves a, b, c (square); figure note; part list.
- **S3** (s3_jackscrew_section_r14.png):
  - Section: carrier foot, cell or filler, seat and seat leg c, drawn beyond (dashed where hidden).
  - anchor_c label moved up 10.
  - Inset: carriers, feet, cells or fillers, seats a, b, c; coupling sleeve c square; section letter 'A' moved.
  - Figure note: the not_drawn entries and the D4 text, one clause per line.
- **S6** (s6_ring_gear_r7.png): the plan inset draws carrier, foot, cell or filler and seat for a, b, c; figure note.

**Notes on outputs:**
- The S1 summary wip/s1_summary_r16.md holds the mass-report section in place of the check run's reported-values tables. s1_mass_report.py replaces the summary from the "## Reported values, drawn" marker on. The S1 record holds both reported items (section 3).
- The S3 figure note was first a single long last line, which widened the PNG from 4064 to 7287 px (MEASURED). The D4 text is now split into "; " clauses and the PNG is 4064 x 5885 px. S3 and S6 were re-run after that edit (the S3 r14 and S6 r7 rows above).

## 3 Moved reported values (old and new)

5 reported values moved (MEASURED, logs/compare_items.log):

| Sketch, item | Old (accepted) | New (wip) |
|---|---|---|
| S1 com_height (z_S, DERIVED) | load 1196.2, start 1137.4, capture_end 856.5, park 1254.9; mass 190.96 kg (park 175.36) | load 1191.5, start 1133.9, capture_end 858.8, park 1248.5; mass 194.94 kg (park 179.34) |
| S1 tip_force (N, DERIVED) | frame top 272 (park 249); at the CoM 476 / 501 / 665 / 417 | frame top 277 (park 255); at the CoM 488 / 513 / 677 / 428 |
| S2 tip_force_footprint (N, DERIVED) | 476 / 501 / 665 / 417 over lever 304 | 488 / 513 / 677 / 428 over lever 304 |
| S3 loadcell_mount (new item, DERIVED) | none | required 5.49e6 N mm/rad about both horizontal axes; K 1.0 static_lateral 2.85 against SF 3; NOTE: the K 0.7 credit with cells rests on 3.53e7 N mm/rad (carrier web 6.05e7, cell torsion about 9.6e7 on an ASSUMED section, seat clamp 7.74e8) |
| S6 s6_clearances (text) | "descent arm to bracket_anchor_a 10.00" | "descent arm a to the load-cell carrier foot 10.14 (z; plan 8.96)" (DERIVED, L0 2 (5)) |

- **Fixed mass in the mass report r16:** 4 rows, +3.984 kg total (DERIVED):
  - carriers 1.032
  - cells or fillers with spacers 0.966
  - seats 1.530
  - clamps 0.456
- The transmitter box has no mass in L0/L0b (item 5.2).
- **W:** 82.51 kg before and after (DERIVED).
- **New check measures:** S2-8, S2-9 and S2-10 (section 1.4) are new and have no old value.

## 4 Runs

TMP and TEMP were D:\Unleashed Robotics\_scratch\cutjig\tmp and PYTHONDONTWRITEBYTECODE=1 in every process. Logs are under _scratch/cutjig/open2/l1/logs/.

| Run | Result (MEASURED) | Wall |
|---|---|---|
| check_sketch.py s1 --rev 16 | 20 / 20; K2 pass; X1 pass, 137 shared rows | 325 s |
| s1_mass_report.py --rev 16 | W 82.51 kg; mass 194.94 kg | 148 s |
| check_sketch.py s2 --rev 16 --docs-dir l1/acc | 22 / 22; K2 pass | 439 s |
| check_sketch.py s3 --rev 14 (final, run4) | 16 / 16; K2 pass (707 spec keys) | 168 s |
| check_sketch.py s6 --rev 7 --docs-dir l1/acc (final, run5) | 28 / 28; K2 pass | 172 s |
| PNG mains: s1_side_poses 16, s2_plan 16, s3_jackscrew_section 14, s6_ring_gear 7 | exit 0 each | 167, 372, 105, 114 s |
| --stale (stale2.log) | 5 records, 0 key differences; X1 pass 137 shared rows; deps 14 differences (item 5.4) | 20 s |

**Controls selection** (Design Note 44 D3; no full --controls run). The families my changes reach (logs/sel.txt):
- K2, K4 to K9, X1, SYM, SYM-P, SYMOF, RPT, KRS.
- S1-*, S2-*, S3-*, S6-*.
- Full-only and record families: HDEP, SIDEHID, SIDEXT, CUTC, SCRIPT, RHUB, BUDGET, LWITH, LPOSES, LAT, PLC, TXCL, TXA, CALL, K5ADM, K5SI, K7R, RCV, RST, RSP, HULL, RHN, PATT, RPK, RTK, RRB, VERDF, DEPS, SIBL, PLANCVX, K4UNPL, STUB, ONEB, CERT.

| Run | Controls | Result (MEASURED) | Wall |
|---|---|---|---|
| selA, the selection, live tree | 842 | Z 190 / 196, B 579 / 642, smoke 4 / 4, 69 mismatches; sibling_lint 2 | 1591 s |
| selB, re-based rows, live tree | 30 | Z 7 / 7, B 29 / 30 (S2-9-B2 planted unset), sibling_lint 0 | 211 s |
| selC, S2-9-*, live tree | 3 | 3 / 3 | about 10 s |
| selD, S6 and record families, dry-run accept tree l1/acc2 | 139 | Z 15 / 21, B 65 / 117: unchanged from selA. The S6 fixtures read the frozen copies in fixtures/record_tree, not the docs dir | 245 s |
| selE, the same families, live tree, after the record_tree re-point | 139 | Z 21 / 21, B 112 / 117, smoke 1 / 1, 5 mismatches (record names in reasons; RCV1-B count) | 257 s |
| selF, the 5 rows after re-basing | 5 | 5 / 5 | 72 s |
| --controls --fast (fast.log) | 238 | Z 114 / 115, B 117 / 119, smoke 4 / 4; FAST-Z, FAST-B1, FAST-B4 fire on the new S2 gates, which are missing from the fast tier | 187 s |
| --controls --fast after the fast.yaml edit (fast2.log) | 244 | **Z 118 / 118, B 122 / 122, smoke 4 / 4, 0 mismatches; sibling_lint 0 over 793 pairs** | 193 s |

Every selected control matches in its last run (MEASURED).

The --fast tier is over its budget: 187.7 s wall against 180, and 1518.2 control-seconds against 1400 (MEASURED). The first --fast, before the six S2-8/9/10 rows, was already at 181.5 s and 1499.6 control-seconds. The controls over 60 s are S3-FULL 83.9, S1-FULL 79.0, S6-VERD 76.0, S6-FULL 70.9, S6-VERD-B 70.3 and BODYAX-Z 63.7 (item 5.5).

**The 69 selA mismatches and their disposition:**

| Rows | Cause | Change | Now |
|---|---|---|---|
| S6-4..7 Z and B, S6-14-Z2, S6-VERD, S6-VERD-B, B2, VERDF-B, RSP-B1, B3, HULL-B1, B2, RHN-B, RST-B2, RCV1-B, RCV3-B1, B2, PATT-B1..B3, RPK-B1, B2, RTK-B1, B2, RRB-B, S6-7-B7 (52 rows) | The S6 fixture record certifiers read frozen copies of S1 r15 and S2 r15 (fixtures/record_tree, s6_fixtures.RECORDS, 2.R rspec 8.5 item 1). Those copies hold no load-cell pairs ("pair bracket_anchor_a\|loadcell_foot_a absent"), and the S6-VERD identity record predates the new inset rows | RECORDS re-pointed to frozen copies of S1 r16, S2 r16, S3 r14 (S4 r7 kept). fixtures/s6_verd_issues.json rewritten by write_s6_verd_issues: K8 394 to 409 issues (18 new, 3 gone), all inset_plan "cover" issues of the fixture's plain renderer, the recorded fixture-shortcut class; K4 to K7 unchanged. Then the S6-5-B5, B7, Bi and S6-4-B7 reasons re-pointed to the r16 / r14 record names, and RCV1-B planted 11 to 15 (the converse on the member c entry rows) | match (selE, selF) |
| K7-B20 | the carrier web is no longer a frame_upper_a neighbour; seat and seat leg a are | reason "loadcell_seat_a\|frame_upper_a C"; planted 52 to 56 | match (selB) |
| S3-3-B10 | anchor_c plant (2.L retarget) fires the veto premise, the depth state and the chain a links through SYM | planted 3 to 10 | match (selB) |
| S2-5a-B1 | the widened sector reaches load-cell rows a, b | planted 14 to 16 | match (selB) |
| K8-B54 | 3 new beyond rows mirrored | planted 176 to 182 | match (selB) |
| K8-B77, K8-B78 | loadcell_foot_c, loadcell_c behind coupling_c and liftmotor_shaft_c | planted 7 to 9 each | match (selB) |
| K4-B27 | bracket_anchor_c is not drawn in the section: its label-anchor firing goes | planted 2 to 1 | match (selB) |
| SCRIPT-B | S3 r14 labels | planted 14 to 16 | match (selB) |
| SYMOF-B3 | a 2.R carry: the pre-L1 tree (l1/pre) reads 4 against 3 (MEASURED). roller_carrier_c has no place theta since the 2.R chevron carrier | planted 3 to 4 | match (selB) |
| S2-9-B1 | the drop branch fires alone; the clearance substrings never fire on that plant | reason the drop issue only; new S2-9-B2 for the clearance branch (red-first: error) | match (selC) |
| S2-10-B1 | the plant also meets foot plate c and foot bolt c | planted 3, three reasons | match (selB) |
| sibling_lint S3-3-B13 / B14 | both fire the same reason on foot_plate_c\|frame_upper_c | reasons name the face key: "(base.plate_thickness + frame_upper.foot_plate_thickness)" and "(jackscrew.anchor_z)" | sibling_lint 0 (selB) |

**Fixture edits:**
- fixtures/manifest.yaml: the rows above, plus S2-8-Z, S2-8-B1, S2-9-Z, S2-9-B1, S2-9-B2, S2-10-Z and S2-10-B1.
- fixtures/step2l_fixtures.py (new).
- builders.py: k7_b19 plants on the carrier web; k8_b15 retargeted to bracket_guide_a.
- s3_fixtures.py: s3_3_true_cut on anchor_c; B14 and B16 on foot_plate_c\|frame_upper_c.
- s6_fixtures.py: RECORDS re-pointed to S1 r16, S2 r16, S3 r14, with frozen copies in fixtures/record_tree. fixtures/s6_verd_issues.json rewritten.
- fast.yaml: S2-8-Z, S2-8-B1, S2-9-Z, S2-9-B1, S2-10-Z and S2-10-B1 added. Each is under 60 control-seconds: 0.4 to 41.8 s (MEASURED).

**TMP** D:\Unleashed Robotics\_scratch\cutjig\tmp:
- 2 entries before (mpl, system-commandline-sentinel-files).
- 3 during selA, with the runner's per-run folder; the runner removed the per-control DEPS-* and CERT-B folders.
- 2 entries after the last run (mpl, system-commandline-sentinel-files).

## 5 Items to the Designer and Sean

**To the Designer:**
1. **end_bolt_head height.** I applied 6 mm (ISO 4762 M6 socket head, k = d, ASSUMED) because the S2-8 access columns need a head height and L0b gives only D10. The free-end bolt is 8.8 hex. Proposed: keep 6 for both ends, or give the hex head height (4 mm, ISO 4017).
2. **Transmitter box mass.** L0/L0b give none. Proposed: 0.25 kg (ASSUMED). Not applied; the mass report r16 has no box row. Fixed mass outside W, so W does not move.
3. **web_s [184, 226].** This was read from the L0 2 (1) parts table, because the L0b key list does not carry it. Please confirm.
4. **Cable route coordinates.** The route is text only. If a drawn polyline is wanted, give the plan points: the drop at s 306, the plate-edge path at y about -300 and x about +-300 (L0 2 (4)), and the box entry. The cable lengths 1.1 / 1.4 / 1.8 m are DERIVED by the Designer and not checked.

**To Sean and the Software Engineer:**
5. **Software Engineer review.**
   - The new checks S2-8, S2-9 and S2-10 with their 7 controls.
   - The HDEP_DZ change in sketch_common.depth_split (Correction 7).
   - The s6_verd_issues.json rewrite: 18 new K8 fixture-shortcut issues, to be signed.
   - The --fast budget: 187.7 s and 1518.2 control-seconds (section 4).
6. **S4 r7 deps go stale on acceptance.** S4 r7 records deps spec_read s3_spec.yaml, and S3 r14 changes that file. S4 is not opened by the brief, so --stale deps will list S4 r7 after S3 r14 is accepted. Decision for Sean: open S4 r8 (re-run only, no S4 spec change) or exempt the dep.
7. **S6 record certifiers on acceptance.** The live s6 --rev 7 record passes 28 / 28 against the dry-run accept folder (l1/acc). In docs/sketches it needs S1 r16, S2 r16 and S3 r14 accepted first; the accept order S1, S2, S3, then S6 meets that.
8. **Harness items.** Owner: The Engineer, with the Software Engineer's review.
   - (a) A cut circle form for a bolt end-on in a section, for seat clamp bolts c.
   - (b) Hidden detail behind a cut prism with a bore, for carrier web c in S3 and S6.
9. **Tip force rises 12 N at the CoM** (488 / 513 / 677 / 428 N, DERIVED) from the 3.98 kg fixed mass. The bolt-down or footprint question at the Step 2 row is unchanged in kind.
10. **S1 summary r16.** The mass report overwrote the RPT tables in wip/s1_summary_r16.md (section 2 note). If the accepted summary should carry both, run check_sketch.py s1 --rev 16 again after the mass report at acceptance. That reproduces the record values.

## 6 Gameplan lines to change

1. Design Notes, 48 addendum (line 1078): the K 0.7 credit value (Correction 1).

Old:
```
the K 0.7 credit with cells (3.7e7 N mm/rad on an ASSUMED cell section) is an S3 NOTE
```
New:
```
the K 0.7 credit with cells (3.53e7 N mm/rad in series, L0b 3, cell torsion on an ASSUMED section) is an S3 NOTE
```

2. Key values table, "Bracket arms" row (line 1133): the anchor arm is retired.

Old:
```
| Bracket arms **r 226 to 244** (18 long) at frame_upper.radius 274, screws at r 205;
```
New:
```
| Bracket arms **r 226 to 244** (18 long; top-guide arms only: the anchor stub arms are the load-cell carriers since 2.L L1, Design Note 48) at frame_upper.radius 274, screws at r 205;
```
