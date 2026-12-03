# Step 1.5 Manager Close (sean): S6 ring gear and pinions on Quinn's 12.1 top end, with S1 r14, S2 r14, S3 r12, S4 r6

## Corrections to the brief

1. Three records-of-record facts in the brief and the open differ from the tree. The accepted revisions are S1 r14, S2 r14, S3 r12, S4 r6 and S6 r5 (MEASURED, `accepted` true, `superseded_by` null), not the open's planned S1 r11, S2 r12, S3 r10, S4 r3, S6 r1. The full controls set holds 1063 controls (Z 276, B 782, smoke 5; MEASURED at run 2b and here), not the 596 of P10f. The brief's P10f times (471.5 s full, 38.1 s fast) are stale: run of record 2b took 1065.8 s, and the fast tier takes about 145 s (DECLARED, Progress rows).
2. Two `deps_*` folders sit in `C:\Users\UR\AppData\Local\Temp` (deps__84kyulq 2.0 MB, deps_uw65d53d 3.1 MB). Their mtime is 2026-11-29 21:33, after the open counted 0 (MEASURED). They are in ORCH-A's run-1 C: listing both before and after that run (`_scratch/cutjig/open15/orch/run1_ctmp_*.txt`, MEASURED), so they predate run 1 and come from the P0 to P0f window. No Progress row reports them.
3. `D:\Unleashed Robotics\_scratch\cutjig\tmp` held 12 entries before this close's runs (MEASURED). The open counted 2 (the matplotlib cache and one other). The extras are cutjig_run_2jc0laty and cutjig_run_z5vqmoct (per-run roots that were not removed; 5.5 MB), draw_* x5 (2.8 MB, 2026-12-02 14:27 to 15:30), m1px_* x2 and m1pxk_* x1 (0.4 MB), and an empty d1diff.sh. The Progress rows for run 2 and run 2b say "temp folders unchanged", which is true across each run but hides these leftovers from earlier agent work.
4. C: free space is 5,241,380,864 bytes (5.24 GB) after this close's runs against 5,443,731,456 bytes (5.44 GB) at the open (MEASURED, Get-PSDrive). The drop is 202,350,592 bytes (0.20 GB) since the open, 2.2 MB of it during this close's runs with the C: Temp listing unchanged (the session harness writes its task-output files under C:\Users\UR\AppData\Local\Temp\claude).
5. `step1.5_manager_open.md` section 1.3 DC4 requires "the exemption list is empty at close". `sketch_common.K4NP_EXEMPT` (l.4123 to 4126) still names s1_checks_r10, s2_checks_r11, s3_checks_r9 and s4_checks_r2 (MEASURED). All four records are superseded, so the entries exempt nothing that is live. Control fixture `step15_fixtures.py` l.830 still names `s4_checks_r2.json`.

## Verdict

**READY FOR SEAN.** The five accepted records re-run equal, and their PNGs re-render byte-equal. Run of record 3 is green (1063/1063). `--stale` shows 0 differences on 5 records and deps. The committed tree is unchanged by the runs (SHA-256). No item blocks the gate. Five items need Sean's decision (section 8):

- **D1. Temp residue.** Two C: `deps_*` folders (5.1 MB) were written after the open. D: holds 11 leftover temp entries from agent work outside the runner. Deleting them needs Sean's permission.
- **D2. `K4NP_EXEMPT`.** It still names the four superseded records (DC4 as written).
- **D3. Controls wall.** Run 3 took 1191.6 s for 1063 controls, against the 297.5 s Sean accepted at STOP S6-W. Four full runs ran outside the three runs of record. The selected-run rule missed SCRIPT-B drift.
- **D4. Gameplan items.** 23 agent items from P6 to P9 were never applied at their save points. They are applied at this close. The 1.4 D2 rule is offered again.
- **D5. Quinn batch 4.** It is not yet sent (Design Note 37 A16).

Design Note 43's carried NOTEs go with the gate as recorded.

## 1. Done criteria

| # | Status | Evidence |
|---|---|---|
| DC1 | MET by ruling | P0S-a profile: K8 41.3 %, K4 36.0 %, K7 5.5 % of 5242.9 control-seconds. Rulings: prune 0, speed-ups b1 to b3 landed at P0. Floor with every build at 0 s: 202.6 to 213.2 s (P0S-b). ORCH-A run 1: 297.5 s at 12 jobs for 701 controls. STOP S6-W B (Design Note 36 addendum) retired the 200 s target. Wall at close with the S6 controls: 1191.6 s (13005.2 control-seconds) for 1063 controls (MEASURED, section 1.1), about 3.6 times the wall Sean accepted at S6-W. No rule caps it (section 6) |
| DC2 | MET | P0S-a P10f FIX 1: DEPS 22/22 live and in the accept simulation; guard deletion red on Z6, B14, B15; DEPS-Z7 added (manifest, MEASURED) |
| DC3 | MET | Clauses (n), (o)/(o2), (p) with premises (a) to (d). Each B is red on the pre-change code. Thresholds are in mm at the saved dpi. Designer B signed at P0D/P0r/P0f2, Topologist at P0T/P0f3 (premise (d) after Sean's "Fix now"). Dry-run table on S1 r10 173, S2 r11 53, S3 r9 55, S4 r2 78 (P0); as drawn S1 159, S2 41, S3 57, S4 62 (P0f) |
| DC4 | MET in effect; list not emptied | All four pre-clause records read "exempt, accepted before K4 (n) to (p)" until ORCH-B superseded them (MEASURED, `superseded_by` 14, 14, 12, 6). The five accepted 1.5 records pass K4 with no exemption (MEASURED, K4 `pass`, no `k4_np_exempt` field). `K4NP_EXEMPT` still holds the four dead names (Correction 5; decision D2) |
| DC5 | MET (naming done at this close) | Every accepted 1.5 revision passes K4 (n) to (q) (records and re-runs, section 1.1). R5 NOTEs and the clause that now catches each on its record, from the P0 dry runs (DERIVED from `step1.5_topologist_step0_check.md` TP1.5-4 and `step1.5_engineer_step0_fixes.md` dry_np): S1 r10 F1 end gap by (p); S3 r9 F1 fan leaders under fills by (o2); S3 r9 F2 leader inside the top-end block by (n); S4 r2 F1 leaders through cut parts by (n)/(n1). No 1.5 file named them before this close |
| DC6 | PARTLY MET | R3 per-run temp root with "temp left by" reporting (P0; Software Engineer PASS). Run of record Z: this close's full run left 0 new entries (listing identical before and after; per-control temp reported and removed by the runner) (section 1.1). Leftovers from agent work outside the runner persist on D: (Correction 3), and two `deps_*` folders reached C: after the open (Correction 2). The runner holds, but agent shims and scratch scripts (`draw_*`, `m1px*`, killed-run roots) are not covered by any rule |
| DC7 | MET | `checks_s1.RECORD_SET = ("s1_mass_report_r{rev}.json",)`; S2, S3, S4, S6 declare none (MEASURED). ORCH-B `--accept s1 --rev 14` copied `s1_mass_report_r14.json`, which S2 r14 cites in its certifier files (MEASURED, s2 deps) |
| DC8 | MET | Manifest `reads_live` on S3-FULL, DEPS-B15, SEL-B3, LIVE-Z, LIVE-B, each with its reason (MEASURED). LIVE-B is the lint B. Results carry `harness_sha256` (committed `fixtures/controls_results.json` 1fff3adf…, MEASURED). The fingerprint matches the live tree at this close: run 3 harness_sha256 equals the committed record's (1fff3adf…, MEASURED) |
| DC9 | MET | `--m1-controls` n from {4, 5, 6}. Keys: s15r1 n 6 (side 4, plan 2, PASS 2, FAIL 4); s15r2 n 5 (3, 2, 3, 2); s15r3 n 5 (2, 3, 2, 3); s15r3b n 6 (2, 4, 5, 1) (MEASURED, `_scratch/cutjig/open15/orch/m1key_*.json`). Software Engineer PASS at P0S-b/P0r. The P8 briefs state no count, mix or outcome (section 3) |
| DC10 | MET | P0 R7: reader found. The incidental reads were excluded with a Z and a B. S3 r12 keys_read is 346 (MEASURED) on the re-based spec |
| DC11 | MET | P0 R8 `draw_gear_section` inside the K1 scan, with a B (Topologist P0T R8 PASS). S6 drawn section_yz (Design Note 37 A1) on the section tick admission |
| DC12 | MET | `step1.5_designer_params_review.md`, `step1.5_loftsman_arithmetic.md`, `step1.5_systems_engineer_loops.md`; Design Note 37 with Sean's words and six addenda |
| DC13 | MET | s6_spec signed by the Designer (part list) and the Loftsman, chains signed by the Systems Engineer (P3a/P3b/P3S, P2r, P2f2 sign-offs). One overlay re-base at P2. X1 passes on 90 shared rows (P2); X1 `pass` on every accepted record (MEASURED). 17 reported items on S6 |
| DC14 | MET | `s6_checks_r0.json` red by cause (K4, K6 to K9, S6-1 to S6-11, RPT fail; K1 to K3, K5, X1, SYM pass; MEASURED); copied up at ORCH-B (SHA equal, Progress). `baseline_red.json` run2 source `wip/s6_checks_r0.json` (MEASURED). S3-3 and S3-1 re-based Bs. P5, P5T, P5L, P5r, P5f2 to P5f4 signed |
| DC15 | MET | `docs/sketches/s6_ring_gear.py`. S6 r5 24/24, S1 r14 19/19, S2 r14 18/18, S3 r12 16/16, S4 r6 14/14 (records and re-runs, section 1.1) |
| DC16 | MET | P7a hand values (largest agreeing difference 0.033 mm; FIX 6 closed at r2). P7b senses (drill teeth down, iris up, dz +28 / -28, ratio -6 / +6, race compression, TP1.5e-1 closed by SUPS). r2 to r3b re-checks signed |
| DC17 | MET with one ruling | S2 r14, S3 r12, S4 r6 PASS at s15r3 (5/5 matched). S6 r5 and S1 r14 PASS at s15r3b (5/6; over-strict miss counted by Design Note 42). Accepted PNGs are byte-equal to the gated wip PNGs (9 of 9 SHA-256 equal, MEASURED) and to this close's re-renders (section 1.1). Fresh tokens every round (22 distinct tokens over 4 keys) and four distinct compositions |
| DC18 | MET | Design Notes 13 rows, Design Notes 38 to 43. ORCH-B accepted in the order S1, S2, S3, S4, S6, re-ran S2, S3 and S6 on the refreshed certifiers, and re-accepted them. `--stale` at close: 5 records, 0 differences, deps 5 records, 0 exempt, 0 differences, X1 pass (MEASURED). Post-accept reads_live 5/5 and fast 214/214 (Progress) |
| DC19 | MET | `s6_summary_r5.md` reported items: s6_ratio 96/16 = 6; s6_drill_torque 10 N m driver cap against loads.torque_design; s6_reaction_torque 12.17 N per carriage at 274.00; s6_pinion_forces (114.97 N vertical static per drill pinion; iris pinion stall-down 527.70 / 451.59 N); s6_race_fault 1583.09 / 1354.76 N; s6_hanger_stiffness 28.72 / 28.37 against 22.5 N/µm; s6_guide_deflection 0.263 against 0.30; s6_highest 2041.25 z_S; s6_members_stock; s6_W 71.32 kg (MEASURED from the summary). Nothing asserted beyond its ruled gate |
| DC20 | NOT MET at the save points; repaired at close | 23 agent items missed (all from P6 to P9) and 3 files with no items section (section 2). Every agent return has a Progress row. C: free is down by 202,350,592 bytes (0.20 GB) since the open, 2.2 MB of it during this close's runs with the C: Temp listing unchanged (the session harness writes its task-output files under C:\Users\UR\AppData\Local\Temp\claude), and two `deps_*` folders were written to C: (Correction 2) |

DC met: **17 of 20** (DC1 and DC17 through recorded rulings; DC5 completed by the naming at this close). DC4 is met in effect with the list not emptied, DC6 is partly met, and DC20 was not met at the save points and was repaired at this close.

### 1.1 Runs at close (from `docs/sketches/`, TMP and TEMP on `D:\Unleashed Robotics\_scratch\cutjig\tmp`, PYTHONDONTWRITEBYTECODE=1, machine exclusive)

| Run | Result (MEASURED) | Wall (MEASURED, with start-up) |
|---|---|---|
| `--controls` (default 12 jobs, run of record 3) | Z clean 276/276, B fired 782/782, smoke 5/5, rc 0; 13005.2 control-seconds; sibling_lint 0 over 37880 pairs; harness_sha256 1fff3adf…; longest BUDGET-B1 461.6 s, FREE-B 367.3 s, DET-Z 299.9 s; family seconds K8 2054, K4 1720, S6-VERD 1243, BUDGET 681, K7 522 | 1191.6 s (1197.3 s with start-up) |
| `--controls --fast` | 214 controls: Z 104/104, B 106/106, smoke 4/4; 1232.8 control-seconds | 146.0 s (151.2 s) |
| `s6 --rev 5` | 24/24; results, measured values, keys_read (293) and deps equal to `s6_checks_r5.json` | 153.4 s |
| `s1 --rev 14` | 19/19; equal (K2 b_result tally "fired 11/11" against the record's "10/10": a K2 B added after the record) | 133.2 s |
| `s2 --rev 14` | 18/18; equal | 157.1 s |
| `s3 --rev 12` | 16/16; equal | 102.8 s |
| `s4 --rev 6` | 14/14; equal (K2 tally as S1) | 58.5 s |
| `--stale` | 5 records, 0 differences; deps 5 records, 0 exempt, 0 differences; X1 pass, 95 shared rows, section_true on 7 | 15.0 s |
| PNG re-render (scripts run with `sketch_loader.WIP` pointed at `p10\render\`) | 9 of 9 PNGs byte-equal (SHA-256) to the accepted `docs/sketches/` copies: s6_ring_gear_r5, s1_pose_{load,start,capture_end,park}_r14, s2_plan_r14, s3_jackscrew_section_r12, s4_base_section_r6, s4_liner_section_r6 (render 104, 72, 131, 75, 26 s) | — |
| Committed files | 2532 files in the project tree (wip/, caches, .git and the three files this close edits excluded): SHA-256 before = after. wip/ changed only in the run outputs (controls results, one partial file, the five re-run records and summaries); no wip PNG changed | — |
| TMP and C: | `_scratch\cutjig\tmp` listing identical before and after every run (12 entries; the runner reported and removed each control's temp). C: Temp listing identical (169 entries). C: free 5,243,584,512 bytes before and 5,241,380,864 after the runs | — |

Scratch evidence: `D:\Unleashed Robotics\_scratch\cutjig\open15\p10\` (`run_all.sh`, `progress.txt`, the run logs, `controls_results_full.json`, `sha_before.txt`, `sha_after.txt`, `wip_before.txt`, `wip_after.txt`, `tmp_*.txt`, `ctemp_*.txt`, `cfree_*.txt`, `gameplan_before_close.md`, `accumulator_before_close.md`, the edit scripts `apply_miss.py`, `gp_close1.py` to `gp_close4.py`, `acc.py`).

## 2. Gameplan-line audit

Scope: 102 agent returns plus the open's section 6 (MEASURED; `step1.5_stop_s6a_merge.md` is an orchestrator sheet with no items section). Each item was checked against the gameplan as it stood at this close before any close edit (`p10\gameplan_before_close.md`). P2 to P5 items were checked against the orchestrator's apply report `_scratch/cutjig/open15/gpa/applied.md` (114 items, 51 applied, 1 already, 57 superseded).

| Span | Files | Items | Applied | Superseded | Missed |
|---|---|---|---|---|---|
| Open section 6 | 1 | 22 | 19 | 3 | 0 |
| (a), step 0 (P1, P1L, P1S, P0S-a to P0f3) | 17 | 47 | 28 | 19 | 0 |
| (b), (c) (P2 to P5f4) | 35 | 114 | 52 | 57 (incl. 2 merged C1, C2) | 0 |
| (d), (e), (h) (P6 to P9r4, SCRIPT-B) | 49 | 45 | 1 | 6 | 23 (+18 Progress-row proposals replaced by orchestrator wording; 3 files with no section) |

Misses (all applied at this close, section 7 item 1):
1. Detail 1.5 never received a single (d), (e) or (h) line. The last 1.5 line was the P5f4 sign-off. The 20 "Insert after" items that missed: engineer_draw_r1, r1b, r1c, r1d, r1e; designer_draw_r1, r1b, r1c, r1d _inputs; topologist_draw_r1, r1b, r1c _inputs; software_engineer_draw_r1, r1b, r1c, r1d _inputs; software_engineer_r2_inputs; systems_engineer_r2_recheck item 1 (supersedes its r2_inputs item 1); software_engineer_r2_recheck item 1; topologist_crossreview item 1.
2. topologist_crossreview item 2: TP-n row, S6 r1 rows.
3. loftsman_r3b_signoff item 1: the acceptance-order line (l.387) still named S1 r11 to S4 r3 and S6 r1. It was applied with the accepted revisions (S1 r14, S2 r14, S3 r12, S4 r6, S6 r5) and the ORCH-B re-run, rewritten against its Old.
4. software_engineer_r2_recheck item 2: the Progress row "seven manifest re-plants" now reads "six" (P9c changed six manifest rows, MEASURED by the Software Engineer).

Malformed: engineer_revision_r3b, engineer_revision_r4 and software_engineer_script_b have no "Gameplan lines to change" section. loftsman_p5_recheck item 1 has no Old/New ("concurs"). engineer_step0_fixes3 has an unnumbered paragraph before item 1.

Superseded without a Supersedes note: loftsman_redfirst_check items 2 and 3 ("by Design Note 37": the values stand in their Progress row only). Conflicts C1 to C3 were resolved once each (Progress row of the P2 to P5 apply). No item appears twice in the gameplan. No two conflicting items were both applied.

Progress rows: every return has one. None names a missing file. There are no duplicate rows. Rows 2026-12-02 "Pre-M2 run 2" and "run 2 repeated" are two runs, not one run logged twice. The M1 s15r2 row was written into the same table row as the P9d sign-offs. Seven rows name their files only by wildcard or brace pattern (P5r, P5f2, r2 re-checks, r2c, r3, r3b, r4 sign-offs). The P5f3 sign-off row names no file.

Cause (system): the orchestrator applied items with a batch apply task at the P5 save point (one Progress row). Nothing scheduled the next batch, and every P6 to P9 save point applied none. This is the 1.4 close's D2 second rule ("apply at each save point, nothing deferred to the close"), which Sean did not adopt. It recurred.

## 3. Control-blinding audit

| Round | Brief (`_scratch/cutjig/open15/<id>/brief.md`) | Key n and mix (MEASURED) | Score (gate footer, Progress) | Credit |
|---|---|---|---|---|
| s15r1 (p8) | folder path only; "each is either a drill side view or a plan view"; no count, mix or outcome | 6: side 4, plan 2, PASS 2, FAIL 4 | 6/6 | earned |
| s15r2 (p8r2) | as s15r1 | 5: side 3, plan 2, PASS 3, FAIL 2 | 5/5 | earned |
| s15r3 (p8r3) | as s15r1, plus Design Note 38 text (closed classes) | 5: side 2, plan 3, PASS 2, FAIL 3 | 5/5 | earned |
| s15r3b (p8r3b) | as s15r3, plus Design Note 41 | 6: side 2, plan 4, PASS 5, FAIL 1 | 5/6 (m1c_618b74 side_correct called FAIL) | counted by Design Note 42 (over-strict) |

Findings:
1. No brief or reviewer-facing file states a control count, mix or expected outcome. The harness numbers in the briefs (596 controls, Z 130, B 462) are harness controls, not M1 figures. Every token is fresh (22 tokens, none repeated across keys). The four compositions are distinct. Each gate file carries the orchestrator footer with the score.
2. s15r1 served three byte-identical side_drill_tip_up figures (MD5 equal; the reviewer reported it). That tells the reviewer three figures share a role. M1PX (distinct pixels per instance) landed at r2.
3. Same-role figures are still recognisable as shifts of one drawing. The s15r2 reviewer overlaid m1c_86f7c7 on m1c_04ed5b ("matches line for line"). At s15r3b the 1 px line-width side effect of the shift produced the only miss of the step (Design Note 42 NOTE to the Software Engineer). This leaks "these two share a verdict", not the verdict. It is still a route to inference, and it caused a miss.
4. The s15r3 and s15r3b briefs paste Design Notes 38 and 41. Those notes name earlier gate files (`s6_visual_gate_r2.md` and others) as sources. The reviewer independence rule forbids an earlier gate file in the packet. The notes cite the paths and the prior findings by id, and none of the s15r3 or s15r3b gate files shows a read of an earlier gate file (grep, MEASURED). This is a weak point in the packet, not a breach.
5. Four fresh M1 rounds ran before M2. The open's loop cap is three. The fourth (s15r3b, S6 and S1 only) ran on Sean's ruling (Design Note 41), so it is recorded.

## 4. Findings F5-1 to F5-22

| # | Disposition at close |
|---|---|
| F5-1 | Closed. Detail 1.5 rewritten at the open and at P2 (S6-1 to S6-11 as ruled). S6 r5 accepted |
| F5-2 | Closed. One batch (Design Note 36 A). Revisions ran to S1 r14, S2 r14, S3 r12, S4 r6 (section 6) |
| F5-3 | Closed. The feasibility values went in: `drill.mass` 35.16, CF-PC 26.51 in `drill.mass_cfpc`, rod 81.24, running torque 20.1 (MEASURED overlay `drill.mass`; s6_iris_torque). W is now 71.32 kg with the hanger and stabilizer (50.10 without) |
| F5-4 | Closed. No accepted record reads `loads.axial_design`, `loads.wob_max` or `bearing.*` (MEASURED, keys_read). S3-1 and S3-3 are re-based on stall_down. S6-5 is the stall-down chain through the iris mesh and race (42 links). 933 N is reconciled as eta 0.33 and recorded 11.76 N above the Tr14x3 stall-up band (Design Note 37 A9). Params keys to Step 4 |
| F5-5 | Closed by B1. S3-3 is a local segment with no record certifiers (s3 r12 deps certifiers empty, MEASURED). S6 r5 certifies on S1 r14, S2 r14, S3 r12, S4 r6 (MEASURED) |
| F5-6 | Closed for 1.5. Section 5 holds the forward check for Step 2 and 1.6 |
| F5-7 | Closed. z_F enters as above-tip keys (`ring.position_above_tip` expr `drill.cap_top_above_tip - 88` = 840.5, MEASURED). check_stack keeps one conversion |
| F5-8 | Closed. section_yz x = 0 (Design Note 37 A1) |
| F5-9 | Closed (DC3 to DC5) |
| F5-10 | Closed by ruling (STOP S6-W B). Reopened as a cost: 1191.6 s (13005.2 control-seconds) at close (section 6; decision D3) |
| F5-11 | Runner closed (R3). Residue outside the runner: Corrections 2 and 3; decision D1 |
| F5-12 | Closed (DC7) |
| F5-13 | Closed (DC8). Post-accept coverage ran as designed: reads_live 5 plus fast (Progress) |
| F5-14 | Closed (DC10) |
| F5-15 | Closed. The P10f DEPS check is done (DC2). The l.155 superseded tail is gone ("77 controls" absent from l.155, MEASURED) |
| F5-16 | Closed (DC9). Residual inference route: section 3 item 3 |
| F5-17 | Closed for the columns by bought steel tube (Design Note 37 C4 addendum). On-hand 30-6060 stays for the base frame. S5 premise updated (section 5) |
| F5-18 | Carried. The hanger is drawn as a hexapod stand-in (B3), and its stiffness is reported (28.72 / 28.37 against 22.5 N/µm) and gated at the designed-hanger revision (A12). The guide is HGR15 rails on steel-tube columns tied by the box ring (0.263 against 0.30). Step 2 decides the designed hanger |
| F5-19 | Closed. Open Questions DN23-b to -e, N1, N4, N12 ANSWERED; Q2 partly answered |
| F5-20 | Closed. Highest point 2041.25 z_S reported (s6_highest). Operator rows re-derived at (a). Phase kept 90 / 210 / 330 with T2-a by camera (A13) |
| F5-21 | Closed. Roster A (Design Note 36). The Systems Engineer ran at (a), (b), (d), (h) |
| F5-22 | Closed in form: three runs of record ran (run 1, run 2/2b, run 3 here). Breached in practice: four extra full runs (section 6) |

## 5. Sequencing check for Step 2 (lift decision record) and 1.6 (S5)

| Check | Against the accepted records | Status at close |
|---|---|---|
| X2-1 | The screw is Tr14x3 (Design Note 37 addendum 2E). The old X2-1 named T8 / TR10 / TR12 | Stale before this close. Rewritten to Tr14x3 with the four S3-2 cases of s3_checks_r12 (S3-2 pass, MEASURED). The detail 2 "Screw size" row was rewritten as decided |
| X2-2 | One controller, three drivers, home switch per screw (s3_spec, Echo) | Consistent |
| X2-3 | Anti-rotation under (A): carriage_a/_b/_c on rail_a/_b/_c with ring ears (s6_spec rows, MEASURED); S6-3 asserts the reaction path | Consistent. The members to name in the record are `rail_*`, `carriage_*`, `ring_ear_*`. S5 maps the rails as bought stock |
| X2-4 | Six NEMA 17 (three lift, three iris) and three NEMA 23 are drawn (S3 r12, S6 r5). The old X2-4 counted three | Stale before this close. Rewritten to count 6 and 3. DN23-a updated |
| X2-5 | S3-3 is green on s3_checks_r12 as the local stall-down segment (B1). S6-3 to S6-7 are green on s6_checks_r5 (S6-5 the stall-down loop, 42 links). `--stale` 5 records, 0 differences (section 1.1) | Rewritten to name S3-3 in its re-based form and S6-3 to S6-7 (the record-certifier chains), S6-5 included. The B fixture (`stop.collar_top_z`) still applies |
| Detail 2 rows | "Base carries the cut reaction" (N5) now reads the stall-down fault 3 F_stall + W 1699.68 to 1928.01 N (N5 updated). The weight and stall-fault row already reads configuration (A) | Step 2 open to re-read the row list against Design Note 37 |
| S5 stock map | Columns a, b 1975.40, c 1987.40 (steel tube; s6_members_stock). Members 1923.5 / 1935.5. On-hand 30-6060 longest 1540, short by 383.5 / 395.5 for any member-length use (DERIVED). C4 closes the columns on bought tube: 5938.20 of tube from one 6 m length (61.80 left before kerfs; two saw cuts at about 3 mm leave about 56, DERIVED, kerf ASSUMED); three 40 stubs need a second length or offcut | Detail 1.6 "Shows" was updated to carry a bought-stock table. S5-2 must map the bought tube, the box tie ring and three HGR15 rails 851.40 as extra-cut or bought items. S5-1 and S5-3 stand for the on-hand base members. The `bom_stock_allocation.md` 1540 reservation stays the R16 item |

Order holds: Step 2 reads only accepted S1, S2, S3, S4, S6 records, and S5 runs after Step 2. No check is cited before the step that writes it.

## 6. Process

**Revisions and causes.**

| Sketch | Revisions | Causes | System or one-off |
|---|---|---|---|
| S6 | r1 to r5 | r1 P6 to P6e to green (K7 71, K8 22, K4 51 to 0); r2 M1 s15r1 FAIL 8 (leader class) plus TP1.5e-1 and Loftsman FIX 6; r3 M1 s15r2 FAIL 6 (Design Note 38); r4 record changes at r3b; r5 M1 s15r3 F1 hidden strut (repeat of s15r2 F5) | System: the leader class (K4 drawn path) repeated over s15r1 and s15r2 after its one fix pass and closed as NOTEs by ruling; the hidden-strut class repeated once and closed by HDPX |
| S1 | r11 to r14 | r11 batch; r12, r13 M1 leader findings; r14 stabilizer extent by pose (s15r3 F1) | Leader class system; r14 one-off, now caught by SIDEXT |
| S2 | r12 to r14 | batch; s15r1, s15r2 leader and tie-ring findings; F2, F3 to M2 NOTEs (Design Note 39) | System (leader class) |
| S3 | r10 to r12 | batch; s15r1, s15r2 leader findings and F5 wing label | System (leader class). SCRIPT-B drift came from r12's F5 (section 6 controls) |
| S4 | r3 to r6 | batch; detail D for the nested labels; kerf at the 70 head (Design Note 38 R3); r6 record-only (RPT advance, spec text, K2; PNGs byte-identical to r5) | Kerf one-off by ruling; detail D a harness rule |

The open planned one revision per sketch. The step took 18 revisions across five sketches. Most came from one class: leaders read against cut parts, fills and reference lines. The harness gained K4 (n) to (q), TXCL, label_rules and the placer, and M1 still found the class twice. Sean closed the residue as visual-only NOTEs (Design Notes 38 R1, 39). The A.4 path worked as written. The cost was two extra fresh M1 rounds and three Engineer passes.

**Controls wall and selected runs.**

| Point | Controls | Full wall | Fast tier |
|---|---|---|---|
| P10f (open) | 596 | 471.5 s | 38.1 s |
| P0 / run 1 (ORCH-A) | 642 / 701 | 289.7 / 297.5 s | 39.8 s |
| P6c (not of record) | Z 223 + B 707 + smoke | 648 s | 257.7 s |
| P6l-swe tree (not of record) | Z 228 + B 719 + smoke | 713.7 s | 128.1 s |
| P6e (not of record) | not stated in the row | not stated in the row | 133.0 s |
| P9c (not of record) | 1037 (Z 265, B 767, smoke 5) | 1352.7 s | 177.6 s |
| run 2 / 2b (pre-M2) | 1063 | 1170.2 / 1065.8 s | 147.0 s |
| run 3 (this close) | 1063 | 1191.6 s (13005.2 control-seconds) | 146.0 s |

1. Four full runs ran outside the three runs of record that Design Note 36 set (P6c, P6l-swe, P6e, P9c): at least 45 min of exclusive machine time (DERIVED: 648 + 713.7 + 1352.7 s; P6e's wall not stated). Each was labelled "not of record". Design Note 36 says every other run selects. The rule was broken four times, each time without a stop.
2. The full set grew by 362 controls (+52 %) after STOP S6-W B and its wall grew about 3.6 times. That ruling accepted 297.5 s. Nothing re-asks when the wall triples.
3. Selected runs missed drift. `full_only` families (SCRIPT, CUTC, RHUB) sit outside `--fast` and outside the touched-family selection, so SCRIPT-B drifted at P9r3 and surfaced only at run 2. One run of record was lost (about 20 min). The cause is a system gap: the selection rule has no clause for full-only families that read a changed sketch.
4. The fast tier rose from 39.8 s to about 145 s, against the P6c budget 150 s / 1400 control-seconds that the harness now enforces (FAST_WALL_MAX).

## 7. Gameplan close edits (applied by The Manager)

Before-copy: `D:\Unleashed Robotics\_scratch\cutjig\open15\p10\gameplan_before_close.md`. Applied:

1. Section 2 misses: 20 detail 1.5 (d)/(e)/(h) lines inserted after the P5f4 sign-off line, in return order, plus one Manager line for r2 to r4, the M1 rounds and the acceptance. Also the TP-n row S6 r1 rows (topologist_crossreview item 2), the acceptance-order line with the accepted revisions (loftsman_r3b_signoff item 1, rewritten), and the "six re-plants" row text (software_engineer_r2_recheck item 2). Script `p10\apply_miss.py`.
2. Echo Site Registry: three screws and six pinions; screw length row (anchor 975.5 to guide 1875.5, Tr14x3 bar 911.00); screw frame radius row (members 1923.5 / 1935.5, columns 1975.40 / 1987.40); drill tube row (barrels under (A)); new bevel-set row (96 / 16, module 3.5, ratio 6, cones 80.538 / 9.462, senses, paths). The ring position, anchors and guides, W, highest point, stall-down and 1000 N rows were already current (checked against the overlay and the S6 r5 summary).
3. Open Questions: Q8 (Tr14x3, 0.6 N m motors, homing cap, lift speed), DN23-a (six NEMA 17, three NEMA 23), N5 (stall-down fault on the kept parts), N7 (Tr14x3 still self-locking). New N13 core face radius against the 70 head, N14 cutter-to-outer-barrel joint, N15 iris and cutter envelope, N16 Quinn's 933 N; owners Quinn batch 4.
4. Design Notes 25: "Status at the 1.5 close" line. Closed: S6-a, S6-b, N1 and the Design Notes 35 R5 NOTEs (each with its clause). Still open: TP-n, the Design Notes 38 R1 and 39 NOTEs, the Design Note 43 carried items, and `K4NP_EXEMPT`.
5. Detail 2 and 1.6: X2-1, X2-4 and X2-5 rewritten (section 5); the detail 2 screw-size row; the detail 1.6 "Shows" line with the bought-stock table.
6. Current step, Steps row 1 and Steps row 1.5 status.
7. Progress Log: the P10 close row.

Accumulator: Cycle 1.5 entries appended for The Manager, The Engineer, The Software Engineer, The Systems Engineer, The Designer (spawn A, spawn B, M1 p8, p8r2, p8r3, p8r3b), The Loftsman and The Topologist. Before-copy `p10\accumulator_before_close.md`.

## 8. Decisions for Sean at the inter-step gate

- **D1. Temp leftovers.** Two `C:\Users\UR\AppData\Local\Temp\deps_*` folders (5.1 MB, 2026-11-29) and the D: tmp leftovers (cutjig_run_* x2, draw_* x5, m1px* x3, d1diff.sh; about 9 MB). Deletion is permanent. Recommendation: delete both sets, and have the Step 2 open require every agent shim to root its temp folders under its spawn scratch folder.
- **D2. `K4NP_EXEMPT`.** (A) Empty it at the next harness pass and move the exemption control onto a frozen record copy. (B) Ratify the four dead names as the record of the exemption. Recommendation: A (DC4 as written).
- **D3. Controls wall.** The full set is 1191.6 s (13005.2 control-seconds) for 1063 controls against the 297.5 s Sean accepted at S6-W. (A) A Software Engineer cost pass before the next run of record, with a target Sean names. (B) Accept the wall and add a rule: a full run outside the runs of record needs a stop. Recommendation: B, plus a selection rule that adds every `full_only` family reading a changed sketch (the SCRIPT-B gap).
- **D4. Gameplan items at save points.** The 1.4 D2 second rule was not adopted, and 23 items missed again. Recommendation: adopt it. The orchestrator applies each agent's items at the save point after that agent returns, rewrites each Old against the current line, and logs applied, superseded and missed counts in that Progress row.
- **D5. Quinn batch 4 (Design Note 37 A16).** Not yet sent. Contents: hanger re-run of the 12.1a fit after the designed hanger, basis (a) 0.0498 against 0.047, T12a-16 NEMA 17 running load, the cutter-to-outer-barrel joint and owner (N14), the iris and cutter envelope (N15), core face radius against the 70 head (N13), and 933 N against the Tr14x3 band (N16). Recommendation: send now.
- **Carried with the acceptance (Design Note 43), for the record:** Design Notes 38 R1 and 39 visual-only NOTEs; S1 nut fill over the stabilizer ring (N5); S6 detail T nut-housing top not drawn; S6 paths without arrows; Design Note 37 addendum torque 0.058 stale against 0.0714 (Loftsman); Step 4 NOTE `ring.lobe_r_in` 220; harness NOTEs to Step 4c and the designed-hanger revision (M1PX line width included).

## Gameplan lines to change

none (the close edits in section 7 were applied by The Manager; nothing is left for the orchestrator to apply)
