## Corrections to the brief

1. **"Park pin drawn at park only" cannot be done in S6 as filed.** S6 draws one pose, capture_end. With `poses: [park]` on park_pin, the pin leaves the S6 drawing, and K7 reads 51 swept capture_end..park pairs on park_pin as "untestable, not drawn" (MEASURED, logs/dbg_s6c.log). The row is reverted. The pin is drawn engaged (moves false). The swept overlap ring|park_pin 46.582 mm2 is now a recorded S6-VERD K7 identity line (section 1.5). Item 4.3.
2. **The S6-4 frozen-record B needs both records.** The brief's B drops foot_plate_a|base_plate from the frozen S1 record alone, and that reads clean (S6-4-B7 first form: "clean (0 issue(s))", MEASURED, logs/selA.log). chain weight takes either certifier, S1 or S2. The filed B drops the pair from both frozen S1 r15 and S2 r15.
3. **S6-14-B12 red rests on the reason, not on deletion.** Reverted to the old expression max(0, s_out - (s_out + clear)) = max(0, -clear), the trip plant switch_withdrawn_clear -3 still fires (window 3, MEASURED, t0_delete). It is red on the pre-change code (t0a) because the old message "enable window 3 mm ... switch_engagement" lacks the B12 reason "enable trip s" (MEASURED, logs/t0_redfirst.log). On the tree before the fix pass (t0b), every new fixture errors (MEASURED).
4. **The guard-1 beyond rows (S3, S6) and the four node-cut struts (S6) are deferred, not drawn.** rfixes 2.2 has "55 K8 ... S3 redraw" clear by drawing gear_guard_1 as a beyond row. The redraw drew it, and K8 HDEP failed:
   - S3: 10 hidden samples drawn solid, 3 visible drawn dashed (MEASURED, dbg_s3b).
   - S6: 8 and 7 (MEASURED, dbg_s6a).

   sketch_common.depth_split gives one hidden state per u column at the column-middle u. The sloped cut edges of pinion c fall inside a column. K8 clears by a deferred not_drawn entry naming the cause (item 4.1). The four struts the plane cuts at a node need a tube section form the renderer lacks (item 4.2).
5. **Six label positions moved in-Axes or to the margin by spec point.** By the label_at convention these are Designer-signed white space. They are filed for the Designer's sign (item 4.4): S3 anchor_c; S1 keepout; S1 drill_tube (label_at removed); S1 anchor_b (label_poses); S6 motor23_c label moved to hood_23c; S6 callout_hanger leader to hanger_330_30.

## 1 Per-sketch results

Runs of record: `check_sketch.py sN --rev k` into docs/sketches/wip/. S6 ran with `--docs-dir r2/acc`, where acc holds copies of the wip S1 r15, S2 r15, S3 r13, S4 r7 records and the S1 mass report, marked accepted. That is a dry run of --accept for the S6 record certifiers, and nothing under docs/sketches/ was marked. PNGs come from each script's `main --rev k`. S1 mass report: `s1_mass_report.py --rev 15`, written to wip/s1_mass_report_r15.json.

| Sketch | Checks | Wall | Open |
|---|---|---|---|
| S1 r15 | 19 pass, 1 fail (K4, 14 issues) | 304 s | ring label unplaceable at all four poses; stabilizer_ring unplaceable at load |
| S2 r15 | 18 pass, 1 fail (K4, 3 issues) | 418 s | screw_b label unplaceable at load; screw_b leader crosses descent_stop_b; leader 0.11 mm from a foot_bolt_b vertex |
| S3 r13 | 16 pass, 0 fail | 114 s | none |
| S4 r7 | 14 pass, 0 fail | 63 s | none |
| S6 r6 | 28 pass, 0 fail | 157 s | none |

All counts and walls are MEASURED (logs/fin1_sN.log).

### 1.1 Task 0 (Software Engineer re-sign NEW 1, orchestrator A.4)

- **checks_s6.s6_14_spec_issues.** The always-0 window is replaced. The enable trip is now read against the lug band at park, from the stack: trip s = lug outer s + park_pin.switch_withdrawn_clear. The window is the tip travel inside the band [lug s_min, lug s_max] with the enable closed. A filed switch_engagement leaf reads as a trip at lug outer s less its value.
- **Live result.** "enable trip s 284.00 against the lug band s 195.00 to 274.00, window 0" (MEASURED).
- **New Bs.** Each is planted 1 unless stated, each has a unique reason, and sibling_lint is 0 over 402 pairs (MEASURED, selB):

| B | Plant | Live | Pre-change (t0a) |
|---|---|---|---|
| S6-14-B8 | switch_withdrawn_clear 40 | fires, "withdrawn tip ... want park_pin.switch_withdrawn_clear" | fires; t0b errors; branch deleted: pass 0 |
| S6-14-B9 | stroke 51 | fires, "withdrawn tip ... outside the block" | as B8 |
| S6-14-B10 | park_pin plan_poly start +5 (engagement 15) | fires, "pin at park: engagement ... below park_pin.engagement" | as B8 |
| S6-14-B11 | block_s_in 250 | fires, "pin at park: ... not through the block" | as B8 |
| S6-14-B12 | switch_withdrawn_clear -3 | fires, "enable trip s 271.00 ... window 3.00" | old message lacks "enable trip s": red by reason |
| S6-14-B14 | park_pin_lug plan_poly and place removed (planted 2) | fires, "enable trip: park_pin_lug has no plan pieces at park" | fires 1 without that reason: red by reason |

- **Drawn half (rspec 8.5 item 1).**
  - S6-14-Z2 (s6_live): clean on the re-pointed records.
  - S6-14-B13 (park_pin_lug removed from the inset): fires 1, "park_pin_lug not drawn in Axes inset_plan".
  - B13 red-first on a copy with CHAIN_NEED S6-14 emptied: fires 6 on chain certifiers, without the B13 reason (MEASURED, logs/t13.log).
- **Spec text.**
  - S6-14 rule, Z, B list and source are restated.
  - The S6-14-Z desc reads the trip and the lug band.
  - rspec 8.4, S6-14 row, restated: chains park_pin_down and park_pin_up, each closed. The pin is checked at park from the stack. The withdrawn tip is at least switch_withdrawn_clear outside the lug and inside the block. The enable trip is read against the lug band, window 0. Controls: Z, Z2, B1 to B14.

### 1.2 Text corrections

- **S2 rows hanger_90_30 and hanger_90_150.** Shape: "steel tube strut 48.3 x 4.0 (designed hanger, Design Note 46 D9 B) ... drawn phantom". The neighbour sources name the M16 friction-grip joints.
- **s2_plan.py legend.** "phantom, brown: hanger struts 90-30 and 90-150 (the load-sector pair)".
- **s6_spec carrier sources (three rows).** "block r 120 to the carrier apex r 110.3: 9.70 (Designer 2.R R1d 3; was r 112: 8.00)".
- **s6_spec screws.**
  - l.170 now reads "r 104, t +-23".
  - l.171 now reads x +-23.
  - carrier_screw_c name now reads (x -23).

### 1.3 Drawing changes, per sketch (the parts whose pixels changed)

Every PNG changed size against its accepted copy, so no pixel-by-pixel diff applies (MEASURED). For example, S1 load went from 4047 x 3717 to 5402 x 3717. The parts below are the ones whose drawing changed in this pass. The remaining pixel changes are the 2.R R0 to R1j rows already in the r15/r13/r7/r6 specs before this pass: foot plates and bolts, descent arms and posts, park-pin lug and block, hood, guards, camera, W notes.

- **S1 r15:**
  - hanger_90_30, 90_150, 210_150, 210_270, 330_270, 330_30 are drawn as projected tube outlines, OD 48.3. Before, they were rectangles. This clears K5 (24) and K7 back_cap|hanger.
  - gear_guard_2|ring is F (K7 5.482 cleared).
  - Labels:
    - drill_head is placed at load and park through label_angles 35 deg.
    - drill_tube is placed in the margin.
    - keepout text is at z 640.
    - anchor_b's key mark is drawn at load, capture_end and park only.
    - ring and stabilizer_ring are unplaced, drawn at the placer's fallback.
- **S2 r15:**
  - The screw a and screw b tags move to the nearest white space.
  - The drill_head, stabilizer_ring and screw_b leaders are re-placed: label_budget 4096, label_angles 35 and 45. stabilizer_ring moves to the left column.
  - The legend line changed.
- **S3 r13:**
  - The anchor_c label is at x -178, z 1015 (was x -181).
  - gear_guard_1 is in the inset only, and the not_drawn entry is deferred with its cause.
  - The figure note changed.
- **S4 r7:** no part changed in this pass. The record and PNGs were re-run on the current harness.
- **S6 r6:**
  - hood_23c is cut (U: top wall, outboard end wall, underside; steel hatch). Before, it had section_class None.
  - camera is cut (plastic hatch).
  - gear_guard_2 is cut in section_full (plastic hatch).
  - hanger_90_150 and 210_270 leave section_full and are drawn in the inset.
  - callout_hanger moves to the inset, with its leader to hanger_330_30.
  - The motor23_c label moves to hood_23c as "NEMA 23 (drill) in strike hood, frame 57.2".
  - The not_drawn entries for foot_plate_c (S3), foot_bolt_c (Designer), the four node-cut struts and gear guard 1 (deferred) are added. The figure note is updated to match.

### 1.4 rfixes 2.2 mismatch list

| Mismatch (rfixes 2.2) | Status | Evidence |
|---|---|---|
| S6-4 (Z, B1 to B6, Bf) | cleared | RECORDS re-pointed to frozen s1_checks_r15, s2_checks_r15, s3_checks_r13, s4_checks_r7 (fixtures/record_tree). S6-4 9/9 match, S6-4-B7 added (selB) |
| S6-VERD family | cleared, see 1.5 | fixture inset callouts drawn as tagged text; S6-VERD pass 0 after the identity re-base |
| K5-Z2, K5-Z5, 12 K5 B; K7-Z10 and 9 K7 B | see section 3 | S1 strut outlines, gear_guard_2\|ring F |
| 55 K8 (S3 gear_guard_1); CUTC-Z | see section 3; cause in Correction 4 | guard 1 deferred with cause |
| K4-Z8, B26, B28 to B31, B36, B64 (S3 anchor_c) | see section 3 | anchor_c placed (S3 K4 pass) |
| BUDGET-B1, B3, B4, B5; LWITH-Z, LWITH-B; LPOSES-Z | see section 3 | |
| --fast S6-4-Z, S6-4-B1, S6-VERD, S6-VERD-B | see section 3 | |

### 1.5 S6-VERD re-base

S6_VERDICTS has no verdict change once the fixture draws the inset callout. K9 read "spec row callout_hanger has no patch" before that (MEASURED). The identity record fixtures/s6_verd_issues.json was rewritten by write_s6_verd_issues() (MEASURED, logs/verd_diff.log):

- **K4 (24 to 24).** Added: callout_hanger in the inset, hood_23c in the section (no annotation). Gone: motor23_c, and callout_hanger in section_full.
- **K7 (50 to 51).** Added: "[inset_plan] swept capture_end..park/ring|park_pin F: ... overlap 46.582 mm2" (Correction 1).
- **K8 (352 to 393).** Added 58:
  - cover lines of the foot bolts a/b/c (26), foot plates, descent arms, stops and posts, park pin/lug/block, ring and the six struts;
  - hood_23c 6, camera 2, gear_guard_2 1, roller_carrier_a 2.

  Gone 17: the old strut, ring and carrier_screw_c lines.

### 1.6 Other harness edits

- **sketch_common.angled_candidates.** A row's `label_angles` are offered after every other candidate, so no other placement moves. Used by S1 drill_head and S2 drill_head, screw_b and stabilizer_ring.
- **s1_side_poses._strut_outline.** Draws the strut as the band of half-width OD/2 about the projected axis, clipped to the row's plan x band by the node z band (K8 projected_extent).
- **s3_jackscrew_section.draw_inset_row.** Draws plan_poly rows without a place as their pieces.
- **s6_ring_gear.py.** Unchanged against the pre-change tree. The beyond-plate branch was removed with the guard-1 deferral.
- **Fixtures.**
  - s6_fixtures.RECORDS re-pointed.
  - s6_7_b2 retargeted: the six struts leave section_full, so the all_of strut test reads the inset strip. The plant shifts the hanger_90_150 strip 1 mm.
  - S6-4-B4 and S6-7-B3 reasons read "inset strip (0 piece(s))".
  - S6-5-B5, B7 and Bi reasons carry the new record names.

## 2 Moved reported values

The reported dict moved 0 values in every sketch (MEASURED, logs/compare_fin.log, accepted record against the wip record). 19 reported_drawn rows moved. Every move comes from the 2.R keys (W 82.51 kg, F_stall_up at T 0.6, hood, strut OD 48.3, joints). The drawing changes of this pass move no reported value. Values are DERIVED by the checks; old is the accepted record, new is wip.

| Sketch | Row | Old | New |
|---|---|---|---|
| S1 | com_height (load / start / capture_end / park) | 1203.6 / 1146.0 / 874.5 / 1270.7 z_S; mass 170.77 (park 155.17) kg; W 71.33 kg | 1194.8 / 1136.0 / 855.1 / 1253.4 z_S; mass 190.96 (park 175.36) kg; W 82.51 kg |
| S1 | tip_force at frame top / at CoM | load 243 / 423 N; start 243 / 444; capture_end 243 / 582; park 221 / 364 | load 272 / 477 N; start 272 / 501; capture_end 272 / 666; park 249 / 417 |
| S2 | outline extents, every drawn part | y -310.00 to 333.83 | y -310.00 to 348.33 (hood) |
| S2 | outline extents, parts above the plate | x -310.09 to 310.00, y to 333.83 | x -310.09 to 310.09, y to 348.33 |
| S2 | S2-5b strike list at load | without park_pin_lug, hood, guards | adds park_pin_lug 1820.34 to 1860.34, gear_guard_1 and 3 1872.34 to 1992.34, hood_23c 1883.24 to 1949.44 |
| S3 | kept_axial | mu 0.15 1928.02 N, mu 0.2 1699.68 N | 2037.72 N, 1809.39 N |
| S3 | lift_pullout | 0.392 / 0.481 N m; 80.2 % of 0.6; rapid 0.342 / 0.420 | 0.445 / 0.547 N m; 91.1 %; rapid 0.395 / 0.486 |
| S3 | lift_torque | static 0.342 / 0.420, capture 0.392 / 0.481 N m | static 0.395 / 0.486, capture 0.445 / 0.547 N m |
| S3 | pcr_margin, K 0.7, per screw static / capture / retract / lateral / stall_up | 13.62 / 11.88 / 9.53 / 6.24 / 10.34 | 11.77 / 10.45 / 8.59 / 5.83 / 7.76 |
| S3 | retract_limit | none | (W + 300) / 3 = 369.80 N; mu 0.15 0.542, mu 0.2 0.666 N m; full current frees 300 N to mu 0.174 |
| S3 | screw_share static / capture / retract / lateral / stall_up | 233.23 / 267.24 / 333.23 / 508.52 / 307.08 N | 269.80 / 303.81 / 369.80 / 545.09 / 409.44 N |
| S3 | wob_max | 1928.02 / 1699.68 N; stall-up band 749.99 to 921.24 at T 0.45; Quinn 933 +11.76 | 2037.72 / 1809.39 N; stall-up band 999.98 to 1228.32 at T 0.6; Quinn 933 -295.32 |
| S4 | kept_axial | 1928.02 / 1699.68 N | 2037.72 / 1809.39 N |
| S4 | seat_bearing, carrier annulus | 12.21 MPa | 12.91 MPa |
| S6 | s6_W | 71.325 kg (699.70 N, 233.23 per screw); 0.342 / 0.420 / 0.392 / 0.481 N m | 82.508 kg (809.41 N, 269.80); 0.395 / 0.486 / 0.445 / 0.547 N m |
| S6 | s6_hanger_stiffness | struts only 28.72 N/um; strut mass 17.057 kg | with joints 24.95 N/um (joints 905 per end), struts 33.13, gated by S6-12; residual 229.13 N/um open (Quinn); strut mass 19.678 kg, end fittings 5.546 kg |
| S6 | s6_members_stock | foot 4 x M8 | members a, b on 8 x M8 foot plates; member c 12 x M8 bridging plate |
| S6 | s6_pinion_forces, iris pinion stall-down | mu 0.15 527.70 N (axial 87.95), mu 0.2 451.59 (75.26) | 564.27 (94.04), 488.16 (81.36) |
| S6 | s6_race_fault | 1583.10 / 1354.76 N; ring-side 36.17 kg | 1692.80 / 1464.47 N; ring-side 47.35 kg |

Check measured values that moved: S3-2 least margin 6.245 to 5.826 (2.R keys). S6-12 24.95, S6-13 904.8, S6-14 0 and S6-15 5.28 are new checks with no r5 value (MEASURED).

## 3 Runs

TMP (D:\Unleashed Robotics\_scratch\cutjig\tmp): 2 entries before the runs (mpl, system-commandline-sentinel-files) and 2 after (MEASURED). No process was stopped.

| Run | Result | Wall |
|---|---|---|
| s1 --rev 15 | 19/20 (K4) | 304 s |
| s2 --rev 15 | 18/19 (K4) | 418 s |
| s3 --rev 13 | 16/16 | 114 s |
| s4 --rev 7 | 14/14 | 63 s |
| s6 --rev 6 --docs-dir r2/acc | 28/28 | 157 s |
| s1_mass_report.py --rev 15 | wip/s1_mass_report_r15.json written, W 82.51 kg (MEASURED, logs/mass_r15.log) | under 300 s |
| PNG mains s1, s2, s3, s4, s6 | exit 0 | 228, 410, 81, 30, 111 s |
| --stale | 5 accepted records stale against the 2.R specs and keys: 23 key and 18 deps differences; X1 pass, 121 shared rows | 26 s |

All rows in this table are MEASURED. The stale accepted records clear at re-accept.

Selected controls (Design Note 44 D3, 2.R block):

- **A.** `--only 'S6-4-*,S6-5-*,S6-6-*,S6-7-*,S6-13-*,S6-14-*'` (56 controls).
  - Before the reason updates: 7 mismatches (selA).
  - After: Z 7/7, B 49/49, sibling_lint 0 over 402 pairs, 35.9 s (selB).
- **C.** `--only` with these families (672 controls): Z 139/144, B 488/527, 44 mismatches, 1009 s:
  - K4, K5, K6, K7, K8, K9;
  - CUTC, SCRIPT, BUDGET, LWITH, LPOSES, LAT, PLC, TXCL, TXA, HDEP*, CALL;
  - K5ADM, K5SI, K7R;
  - RCV*, RST*, RSP*, HULL*, RHN*, PATT*, RPK*, RTK*, RRB*, VERDF*;
  - S6-*, KRS.
  - The mismatches in K5SI-B1..B3, RST-B1..B3, HDEP-B, CALL-B1, CALL-B3, RCV1-B, RSP-B3 and K8-B54 come from S6 fixture branches that went dormant or were retargeted: no strut in section_full, and callout_hanger moved to the inset. Item 9.
- **D.** Rerun of C's failing families after the fixture and call-site fixes: `--only` K4, K5, K7, BUDGET, LWITH, LPOSES, RHUB (304 controls). Z 67/69, B 228/235, 714 s. Open: K7-B13, K7-B20, K4-B26, BUDGET-B3, B4, B5, LWITH-Z, LWITH-B, LPOSES-Z. Item 9.
- **--fast** (234 controls): Z 113/113, B 115/117, smoke 4/4, 157.8 s. Open: K5SI-B1, STUB-B2. Item 9.

Every count in the selection is MEASURED (r2/logs/selA, selB, selC, selD, fast).

## 4 Items to Sean

1. **Beyond rows behind sloped cut edges (S3 and S6 gear_guard_1).** The renderer (sketch_common.depth_split) splits a beyond area into u columns and evaluates hidden z at the column-middle u. HDEP samples finer and finds 10 + 3 (S3) and 8 + 7 (S6) mismatched samples behind pinion c (MEASURED). Guard 1 is deferred in both sketches with that cause. The clearing work is a region split by the occluder outlines, with its own Z and B. That is a harness item for The Engineer with The Topologist.
2. **Tube struts cut by the plane at a node (S6 hanger_90_30, 90_150, 210_270, 330_270).** The stand-in centreline admission retired with the stand-in. A tube strut crossing x = 0 needs a section form: the cut tube end at the node, and the tube outline beyond, split by depth. That is The Engineer with The Designer and The Topologist. The struts are drawn in the plan inset meanwhile.
3. **Park pin at park only (Correction 1).** A pose-scoped row in a one-pose figure leaves 51 swept K7 pairs untestable. Options:
   - (a) The Topologist admits a pose-scoped row in K7 swept pairs (the pin withdrawn by the stroke at the other poses).
   - (b) The pin row gets a withdrawn place at the non-park poses (a Designer value: withdrawn s band).

   Until then, the overlap 46.582 mm2 is a recorded S6-VERD line.
4. **Label positions for the Designer's sign (Correction 5), and the open K4 labels:**
   - S1 ring: anchors x -230 to 230; every candidate to a margin crosses screw a or b hatch, sits under nut a or b, or ends on a strut line (placer table, MEASURED, wip/s1_checks_r15.json). For drill_tube, no white cell exists outside the tube at every pose with 12 px clear (MEASURED, freecell5), so its label_at was removed.
   - S1 stabilizer_ring at load: the core blocks the in-Axes route used at park.
   - S2 screw_b: 528 of 1408 candidates anchor on hidden ink, the rest pass the foot_bolt_b vertices or descent_stop_b. Each S2 run is 418 to 790 s (MEASURED).
   - The Designer picks text points (label_at) for these three. The redraw takes them at the next fix pass.
5. **Member c foot bolt bound (rfixes Correction 3).** Corner bound T_max 690.4 N, signed-elastic 505.0 N (DERIVED, rfixes). The gate uses the corner bound. This goes to The Designer as a NOTE. No drawing change follows from it.
6. **M16 strut-joint bolt heads and nuts on the clevis cheeks.** No spec row carries head, nut or cheek geometry. Drawing them needs Designer values: head and nut across-flats, cheek faces, bolt axis. This goes to The Designer.
7. **S6-7 section_full strut branch dormant.** With no strut in section_full, checks_s6 lines 506 to 519 (the drawn strut runs node to node) have no live input. S6-7-B2 moved to the inset branch. Retire or keep: Software Engineer.
8. **A full --controls run needs Sean's OK at a stop.** This pass ran the selection in section 3.
9. **Control mismatches open after 2.R (section 3, C, D and --fast).**
   - S6 dormant or retargeted branches: K5SI-B1..B3, RST-B1..B3, HDEP-B, CALL-B1, CALL-B3, RCV1-B, RSP-B3, K8-B54. Each B targets a strut in section_full or callout_hanger in the main view; neither input exists in 2.R. Retarget to the inset or retire: Software Engineer with the orchestrator.
   - Placer families: BUDGET-B3, B4, B5, LWITH-Z, LWITH-B, LPOSES-Z, K4-B26. The 2.R rows raise label_budget to 4096 and add label_poses on anchor_b, which moves the fixture rows these controls read. Fixture re-base: Software Engineer.
   - K7-B13, K7-B20: swept pairs that read the 2.R strut outlines (Polygon struts in s1_side_poses). Fixture re-base: Software Engineer.
   - STUB-B2: --fast only; it reads the angled_candidates signature. Software Engineer.
   - Each listed B shows red in the logs. The orchestrator decides the --accept.

## 5 Gameplan lines to change

none
