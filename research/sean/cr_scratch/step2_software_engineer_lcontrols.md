## Corrections to the brief

1. **Commit d34adcb diff.** Git is barred. The diff was read as the working copy against the L1 pre-change copy D:/Unleashed Robotics/_scratch/cutjig/open2/l1/pre (the tree the red-first runs used). Files that differ: checks_s2.py, checks_s3.py, sketch_common.py, fixtures/builders.py, fast.yaml, manifest.yaml, s3_fixtures.py, s6_fixtures.py, s6_verd_issues.json; step2l_fixtures.py and record_tree/s1_checks_r16, s2_checks_r16, s3_checks_r14 are new (MEASURED).
2. **Red-first log names.** L1 section 1.4 cites red_s2new.log and red_s2new2.log. red_s2_9.log is a failed launch (exit 2, "can't open file ... l1\red\check_sketch.py") and carries no evidence (MEASURED).
3. **--wip-dir does not move the partial results.** `check_sketch.py --controls --only ... --wip-dir <scratch>` wrote its partial JSON to docs/sketches/wip/fixtures/ (MEASURED, my first run). That one file of mine was removed. My later runs write there as every --only run does.
4. **The L1 control selection omitted eight full-only families the change reaches** (section 6). Each builds a live S2, S3 or S6 drawing. Two of them read parts L1 moved: FREE (S3 labels) and SUBNOTE (S3 figure note).

## 1 New checks S2-8, S2-9, S2-10 and their 7 controls

| Control | In manifest | Red on pre-change code | Green now (my run) | Reason substrings unique in the manifest |
|---|---|---|---|---|
| S2-8-Z | l.1326 | error, check absent (red_s2new.log, red_s2new2.log) | clean | n/a |
| S2-8-B1 | l.1327 | error, check absent (both logs) | fires 3, planted 3 | "a fixed M6 at s" 1, "overlaps loadcell_seat_leg_a by" 1 |
| S2-9-Z | l.1328 | error, check absent (both logs) | clean | n/a |
| S2-9-B1 | l.1329 | error, check absent (both logs) | fires 1, planted 1 | "cable drop s 205 inboard of the cell outer end" 1 |
| S2-9-B2 | l.1330 | error, check absent (red_s2new2.log) | fires 9, planted 9 | "to coupling sleeve a (square)" 1, "cable a (s 220 to 306) to liftmotor_a" 1 |
| S2-10-Z | l.1331 | error, check absent (both logs) | clean | n/a |
| S2-10-B1 | l.1332 | error, check absent (both logs) | fires 3, planted 3 | "loadcell_box to base_slots:" 1, "loadcell_box to foot_plate_c:" 1, "loadcell_box to foot_bolt_c:" 1 |

Counts are manifest occurrences (MEASURED, grep -cF). sibling_lint: 0 issues over 2 pairs.

**My run** (`--controls --only 'S2-8-*,S2-9-*,S2-10-*'`, l2s/logs/only_s2new.log): Z clean 3/3, B fired 4/4, 0 mismatches; wall 40.4 s, 151.0 control-seconds (MEASURED).

**Reads.** All three checks read overlay keys (loadcell.*, liftmotor.coupling_sleeve_side, jackscrew.angle, jackscrew.pitch_radius, tray.*) and the s2_spec s2_checks blocks (l.83 to 85). The geometry carries no literals. The B plants are values set on the live overlay through builders._s2_ctx, drawn faithfully. No fixture reads a mutable record.

**Branch coverage and what the checks test** (probe scripts l2s/probe_s2.py, probe_s2b.py, probe_s210.py; logs l2s/logs/probe_*.log):

- **S2-8, hole layout.** S2-8 places both holes of an end on the cell centre line, |t| 47 (checks_s2.py l.502). It does not read loadcell.hole_across 15 (DECLARED). Under the diagonal reading, one free-end hole sits at |t| 39.5. With S2-8 run on that reading:
  - Sense +1: 3 issues, "a free M6 at s 199 ... overlaps bracket_anchor_a by 1.47 mm2" at a, b and c (MEASURED).
  - Sense -1: 3 issues, s 186, 1.46 mm2 (MEASURED).

  This is Loftsman FIX 1 (0.5 mm in |t|), now measured by the check itself. The Z is green only on the ASSUMED centre-line layout. FIX 1.
- **S2-8, free end.** The free-end column is built separately: z from foot top upward (l.506), against the fixed end's z from shelf underside downward. S2-8-B1 fires the fixed end only. No B covers the free-end band, so a sign error there would go unseen. FIX 1.
- **S2-8, pose.** S2-8 passes at start, capture_end and park as at load: 12 columns each, least 2.00 mm (MEASURED).
- **S2-8, tool envelope.** I lengthened the columns past the bolt to take a tool: +85 mm below the fixed end (hex key long arm), +100 mm above the free end (socket and extension). Results:
  - At load: clear at D10. With a D16 socket (10 AF hex, free end), the free end stays clear.
  - At capture_end: the ring covers the free-end column, 78.56 mm2 at D10 and 201.10 mm2 at D16, at all three screws (MEASURED).

  The swap pose matters for the free end. NOTE 1.
- **S2-9.** Live values and coverage:
  - The tested path is the segment from s_out 304 to cable_s 306, 2.00 mm long (l.541). It sits 82.22 mm from lift motor, anchor and coupling square at every screw (MEASURED).
  - To fire the clearance branch, S2-9-B2 had to plant the cell itself inboard (s_out 220, |t| 2 to 32), through the coupling square. The branch cannot fire on any cable route, so it is ceremony as written.
  - Cable c drops at (-47.00, -306.00), 2.00 outside the drawn base-plate outline (MEASURED). S2-9 does not test this.
  - The route along y -300 crosses column c over 60.0 mm (Loftsman FIX 2 dry run). S2-9 does not test this either.

  FIX 2.
- **S2-10.** The check has three branches: box off the plate, box to through features, box to the tray footprint. S2-10-B1 covers the second only. Dry runs of the two branches with no B:
  - loadcell.box_xy [130, 210, -320, -290]: 1 issue, "loadcell_box: 1280.00 mm2 of 2400.00 off the base plate" (MEASURED).
  - loadcell.box_xy [-40, 40, -150, -120]: 1 issue, "loadcell_box to the tray footprint: 0.00" (MEASURED).

  FIX 3.

## 2 sketch_common.depth_split, HDEP_DZ

**Change** (l.9024 to 9025, 9232 to 9233). The renderer's z samples per beyond piece go from a fixed 5 to max(5, ceil(dz / 2.0)), still at cell midpoints.

**Correctness.**
- The samples set the column signature that _breaks splits on in u. The per-band z breaks are then found at HDEP_STEP 0.25. So a gap is now resolved in u wherever it is at least 2.0 mm tall.
- The HDEP check samples independently (_cover_samples on the drawn pieces). The renderer can therefore still miss a gap under 2.0 mm that the check sees. This is the same class at a smaller size. NOTE 2.
- S4 calls render_section, but s4_spec has 0 beyond rows and 0 stand-in struts, so depth_rows is empty and S4 r7 is not reached (MEASURED). S1 and S2 do not call render_section.

**Controls it reaches:**
- HDEP, which is full-only, and the K8 depth check in S3 and S6.
- Every family that builds a fresh S3 or S6 drawing: S3-FULL, S6-FULL, S6-VERD, KRS, S3-3, SCRIPT, LAT, FREE, SUBNOTE, KEYMARK, BLOCK, DETT and SCORE.

**No B shows the old 5-sample skip red.** I built live S3 fresh, outside draw_cache:
- HDEP_DZ 1e9 (the old 5-sample form): depth_issues gives 1 issue, "capture_end/loadcell_c: 10 sample(s) visible drawn dashed, u -224.60 to -185.40, z 1000.35 to 1001.20 (section convention (3) by depth, HDEP)" (MEASURED, l2s/logs/probe_hdep.log).
- HDEP_DZ 2.0: 0 issues (MEASURED).

The substring "capture_end/loadcell_c" occurs 0 times in the manifest. FIX 4.

**Cost.** One fresh S3 build took 123.2 s at 2.0 against 100.5 s at 1e9 (MEASURED, one pair, the first build in the process). The --fast prebuild "script s3" went from 103.9 s at the 2.R close to 136.0 s, and "s3 fixture" from 16.0 to 48.5 s (MEASURED, partial results 20261204T075435Z and 20261204T190256Z).

## 3 s6_verd_issues.json (+18 K8)

K8 has 394 issues before and 409 after. 18 are new and 3 are gone; K4 to K7 are unchanged (MEASURED, against l1/s6_verd_issues_pre.json). Every new issue is an "[inset_plan] capture_end/<row> cover:" line. This is the recorded fixture-shortcut class: the plain fixture renderer leaves the covered part solid, where the script renderer dashes it (N2). The pre-change K8 already carries 167 lines of this class; there are 182 after.

The live script drawing passes K8 on the same rows: s6_checks_r7.json K8 pass, "[inset_plan] 396 predicate(s) hold" (MEASURED).

| New issue rows | Count | Cause | Sign |
|---|---|---|---|
| foot_plate_a, _b, _c (replace 3 gone lines) | 3 | covering set gains loadcell_foot_l (and bracket_anchor_c at c); sample counts 2485 to 2489, 4080 to 4217 | SIGNED |
| bracket_anchor_a, _b, _c | 3 | carrier web plan_poly under nut_housing_l, top_tie_plate | SIGNED |
| loadcell_a, _b, _c | 3 | cell wholly under foot, web, top tie plate (and carriage, rail, ring ear at a, b) | SIGNED |
| loadcell_foot_a, _b, _c | 3 | partly under ring_ear_l, top_tie_plate | SIGNED |
| loadcell_seat_a, _b, _c | 6 | two plan pieces per seat (shelf, leg top): one partly covered, one wholly under | SIGNED |

## 4 fast.yaml and the --fast budget

The 2.R close run (20261204T075435Z) and fast2 (20261204T190256Z) compare as follows (MEASURED):

| Run | Rows | Wall | Control-seconds |
|---|---|---|---|
| 2.R close | 238 | 166.2 s | 1408.5 |
| L1 fast.log, before the six rows | 238 | 181.5 s | 1499.6 |
| L1 fast2 | 244 | 187.7 s | 1518.2 |

**The six new rows add 72.2 control-seconds** (MEASURED):

| Row | Control-seconds |
|---|---|
| S2-8-Z | 14.3 |
| S2-8-B1 | 31.4 |
| S2-9-Z | 0.2 |
| S2-9-B1 | 12.6 |
| S2-10-Z | 0.2 |
| S2-10-B1 | 13.5 |

**The 238 common rows add +37.4 control-seconds** (MEASURED). That is inside their own spread: six --fast runs of the same 238 rows on 2026-12-04 before L1 read 1362.7 to 1449.2 (MEASURED). Per-row time also moves between rows with the worker that pays the shared prebuild. Examples: ARROWV-Z -28.9, PLC-Z -31.8, against S3-FULL +46.5 and BODYAX-Z +38.8.

**The wall rise of +21.5 s follows the S3 and S6 script prebuilds:**
- s3: 103.9 to 136.0 s.
- s6: 134.5 to 143.8 s.

**S2-8 cost.** S2-8-Z costs 14.3 s on the cached context, against 0.2 s for S2-9-Z and S2-10-Z. _lc_rows_at runs once per screw and end (6 calls, l.511). Its result depends on the end only. Hoisting it out of the screw loop makes 2 calls: about 14 to 5 s on the Z and 31 to 22 s on the B1 (DERIVED, linear in calls). Carried inside FIX 1.

**Ruling: NOTE for the P6 close** (NOTE 3). Both caps are reported values with no control (check_sketch.py l.1082, fast.yaml header). The control-seconds cap of 1400 already sat inside the run spread at the 2.R close. The trims on the table:
- The S2-8 hoist, about -18 control-seconds (DERIVED).
- The HDEP_DZ cost on every fresh S3 build, about 22.7 s (MEASURED, one pair). FIX 4 settles it after Topologist FIX 1.

Re-base at the P6 close on the median of three --fast runs after those land.

## 5 Fixtures moved

| Fixture | Claims | Check | Result |
|---|---|---|---|
| record_tree/s1_checks_r16.json | wip S1 r16 record | byte compare | identical; s1 rev 16, accepted false, 2026-12-04T12:41:06, 20/20 |
| record_tree/s2_checks_r16.json | wip S2 r16 record | byte compare | identical; 2026-12-04T12:51:04, 22/22 |
| record_tree/s3_checks_r14.json | wip S3 r14 record | byte compare | identical; 2026-12-04T13:35:51, 16/16 |
| record_tree/s4_checks_r7.json | S4 r7 (kept) | byte compare with the pre-change copy; field compare with accepted s4_checks_r7.json | unchanged by L1; equal to the accepted record except accepted, accepted_at, accepted_note, timestamp |
| s6_fixtures.RECORDS (l.38) | S1 r16, S2 r16, S3 r14, S4 r7 | names | match the four files above |

All MEASURED. SIGNED.

The three new copies freeze wip records. The 2.L revision re-runs S3 r14 (Topologist FIX 1) and S2/S3 (M1 s2l1 F1 and F2), and L1 item 10 re-runs S1 r16 at acceptance. Those runs make the copies stale. NOTE 4.

## 6 Selection: full-only families not run at L1

The L1 selection (l1/logs/sel.txt) omits eight families:

| Family | What it builds | Why the L1 change reaches it |
|---|---|---|
| FREE | live S3 script, K4 on white-space labels | L1 moved anchor_c label and the 'A' letter |
| SUBNOTE | live S3 and S4, figure-note lines | the S3 note was rewritten |
| KEYMARK | live S6 | s6_spec changed |
| BLOCK | live S6 | s6_spec changed |
| DETT | live S6 | s6_spec changed |
| YLAB | live S2, K4 | s2_spec changed |
| SCORE | S3 and S6 scripts | specs changed |
| DET | spawn placer builds | specs changed |

Design Note 44 D3 puts every full-only family the touched code reaches in the 2.R and 2.L selection.

**My run** (`--only 'FREE-*,KEYMARK-*,BLOCK-*,DETT-*,SUBNOTE-*,YLAB-*,SCORE-*,DET-*,HDEP-*'`, l2s/logs/only_fullonly.log; partial results docs/sketches/wip/fixtures/controls_results_partial_20261204T192718Z_8428_d51621.json):
- Z clean 12/12, B fired 16/16, 0 mismatches.
- sibling_lint 0 issues over 26 pairs.
- Wall 439.2 s, 2954.8 control-seconds (MEASURED).

The gap is closed on the present tree (NOTE 6). These eight families belong in the selection list of the 2.L revision.

**TMP** D:\Unleashed Robotics\_scratch\cutjig\tmp:
- 2 entries before my runs (mpl, system-commandline-sentinel-files).
- 3 entries during the full-only run (the runner's cutjig_run_* folder).
- 2 entries after (MEASURED).

## 7 Findings

**FIX 1. S2-8 reads the centre-line hole layout only, and its free-end branch has no B.**
- Measurement: under the DECLARED hole_across 15, read diagonally, S2-8 fires 3 issues per sense, free M6 at s 199 / 186 against bracket_anchor_l, 1.47 / 1.46 mm2 (MEASURED).
- Required:
  - (a) S2-8 tests the centre line and both diagonal readings (±hole_across / 2, the hole 12 from the end on either side). The Z then reads red until the Designer clears the |t| 39.5 head (Loftsman FIX 1 owns the geometry).
  - (b) New S2-8-B2 on the free-end band. Plant loadcell.web_t [23, 45]. Dry run on the present code: 6 issues, "a free M6 at s 186 ... overlaps bracket_anchor_a by 15.64 mm2" and s 199 at 19.82 mm2, at a, b and c (MEASURED). Reason "a free M6 at s 186" (0 manifest occurrences); planted re-counted after (a). Red-first: error, check absent (l1/red).
  - (c) _lc_rows_at hoisted out of the screw loop (cost, section 4).
- Owner: The Engineer; dry run with the counts after (a).

**FIX 2. S2-9 tests a 2 mm stub; the route it signs is not tested.**
- Measurement: the segment s 304 to 306 lies 82.22 mm from every named footprint. Cable c drops 2.00 outside the base-plate outline. The stated plate-top route crosses column c over 60.0 mm (Loftsman FIX 2). S2-9-Z is green on all of it (MEASURED).
- Required, once the Designer gives route points (L1 item 5.4, Loftsman FIX 2):
  - (a) Drop branch: the drop point lies on the drawn base plate or foot plate c, or inside a stated off-plate allowance.
  - (b) Route branch: the plate-top polyline from the drop to the box, built from overlay keys, clears every row whose z band meets the plate-top cable band and the tray footprint.
  - (c) The motor, coupling and anchor test stays only if the route polyline can reach them. Otherwise the branch and S2-9-B2 are pruned. A B can fire that branch only by moving the cell through the coupling.
  - One B per branch, each red on the present S2-9 (dry runs: the c drop at y -306; the y -300 route through column c).
- Owner: The Engineer, after the Designer's route.

**FIX 3. S2-10 has two branches with no B.**
- Measurement (both MEASURED):
  - box_xy [130, 210, -320, -290]: 1 issue, "loadcell_box: 1280.00 mm2 of 2400.00 off the base plate".
  - box_xy [-40, 40, -150, -120]: 1 issue, "loadcell_box to the tray footprint: 0.00".
- Required: S2-10-B2 and S2-10-B3 with those plants, planted 1 each.
  - Reasons: "mm2 of 2400.00 off the base plate" and "loadcell_box to the tray footprint:".
  - Red-first: error, check absent.
  - Full tier only (fast keeps the least-time B).
- Owner: The Engineer.

**FIX 4. No B shows the HDEP_DZ change red.**
- Measurement: live S3 drawn with HDEP_DZ 1e9 gives 1 depth issue, "capture_end/loadcell_c: 10 sample(s) visible drawn dashed"; at 2.0 it gives 0 (MEASURED).
- Required: HDEP-B3, a fresh S3 build under `_flags(sc, HDEP_DZ=1e9)`.
  - The build must bypass draw_cache, which keys on the spec and script files, not on sketch_common flags.
  - Reasons: "capture_end/loadcell_c:", "visible drawn dashed", "(section convention (3) by depth, HDEP)"; planted 1; full_only with HDEP.
- Sequencing: Topologist FIX 1 adds clause (iv), the closed-outline occluder, to _depth_hidden. The motivating gap is in the bore of the cut anchor_c, so under (iv) both the renderer and the check read it hidden, and this B may read clean. At that revision, choose one with its dry run:
  - re-plant the B on a gap that survives (iv); or
  - revert HDEP_DZ, recovering about 22.7 s per fresh S3 build.
- Owner: The Engineer; I review the dry run.

**NOTEs:**
1. **Swap pose.** Free-end tool access holds with the ring raised (load, park). At capture_end the ring covers the free-end columns (78.56 mm2 at D10). The record text should state that cells are swapped with the ring raised.
2. **Renderer and check sample z independently.** A see-through gap under HDEP_DZ 2.0 mm can still split differently. One shared z grid, or samples at occluder z breaks, closes the class. Harness item for P6.
3. **--fast budget.** 187.7 s against 180 and 1518.2 against 1400 go to the P6 close with the data in section 4. The six S2 rows are the minimum the fast rule allows (least-time Z and B per family).
4. **Frozen records.** Refresh record_tree s1_checks_r16, s2_checks_r16 and s3_checks_r14 after the 2.L revision re-runs, then re-run the S6 certifier families (S6-4 to S6-7, S6-VERD, RCV, RSP, HULL, RHN, PATT, RPK, RTK, RRB).
5. **Literal plants.** S2-8-B1 (seat_leg_s [248, 285]) and S2-9-B2 depend on hole_from_end and s_out as drawn. If FIX 1 or Loftsman FIX 1 moves either, re-count them. This is the SWE NOTE 1 class.
6. **Selection.** L1 omitted FREE, SUBNOTE, KEYMARK, BLOCK, DETT, YLAB, SCORE and DET. My run of them matches 28/28 (section 6). The revision's selection lists them.

## Verdict

FIX (4): FIX 1 S2-8 hole layout and free-end B; FIX 2 S2-9 route; FIX 3 S2-10 B2, B3; FIX 4 HDEP-B3. SIGNED: s6_verd_issues.json (18 issues), the moved fixtures (section 5), the 7 controls as registered (Z and B present, red-first error, green now, reasons unique). The --fast budget goes to the P6 close as NOTE 3.

## Gameplan lines to change

none
