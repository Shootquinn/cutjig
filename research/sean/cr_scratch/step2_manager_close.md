# Step 2 Manager Close (sean): lift decision record, 2.R and 2.L

Date: 2026-12-05. HEAD 394ca2e (read from `.git/refs/heads/main`; no git run). Accepted state at close: S1 r16, S2 r16, S3 r14, S4 r8, S6 r7 (records `accepted` true, `superseded_by` null; S1, S2, S3, S6 note "Design Note 50 (a) and addenda, STOP M2-L 2026-12-04", S4 "Design Note 50 addendum 3"; MEASURED). Scratch `D:\Unleashed Robotics\_scratch\cutjig\open2\p6\` (logs, scripts, re-run records, audit helpers in `auditA\`, `auditB\`, `auditC\`).

## Corrections to the brief

1. **The brief cites Design Notes 45 to 47 for "Step 2 stops: not yet ruled".** All three are ruled (Design Note 45 STOP S2-0, 46 STOP S2-A with addenda 1 and 2, 47 STOP S2-B with addenda 1 to 4), plus 48, 49, 50 and their addenda (MEASURED, gameplan l.1079 to 1111).
2. **"Batch 5 held as regenerated."** Design Note 46 ruled "Regenerate at new W, then send"; Design Note 47 addendum 4 (o) ruled "Separate batch 6" and "batch 5 stays as regenerated". No Progress row or Design Note records batch 5 as sent; its header still reads "Sean sends it" (MEASURED, `step1_quinn_batch5.md` l.3). Batch 5 and batch 6 are both unsent.
3. **The gameplan header and Steps row 2 still describe 2.R as open.** Current step (l.43): "2.R revision batch open on S1, S2, S3, S4, S6, then P6 Manager close". Steps row 2 Status ends "2.R open on S1, S2, S3, S4, S6". Neither names the 2.R acceptance (7efde51) or 2.L (MEASURED). Section 14 items 1, 2.
4. **Design Notes 13 holds no row for any Step 2 acceptance.** The 2.R block (open section 3, R4) assigns "The orchestrator writes Design Notes 13 rows with Sean's words, then ORCH-R". The last row is S6-r5 (l.886); S1 r15 to S6 r7 (ten acceptances) have none (MEASURED). Section 14 item 5.
5. **The decision record's rows due "2.R" were never restated after 2.R ran.** 28 of 51 decision-table rows carry Due "2.R" (MEASURED, awk on column 10). ORCH-L added one header line per section: "Design Notes 47 to 50 and addenda supersede the values in this section where they differ". The rows themselves still state pre-2.R values: R2-14 "struts only 33.13 N/um, W +2.62 kg" (accepted: friction-grip joints, 24.95 N/um DERIVED, W 82.51 kg); R2-2 "42 mm square block" (56 x 42 since Design Note 50 addendum); R2-17a "descent arm to bracket_anchor_a 10.00" (retired at 2.L, `step2_engineer_lrecord.md` section 2); R2-5 race 0.938 / 0.922 (ruled 0.986 at 82.51 kg); section 4 at W 74.22 kg. Five of the 28 are Sean's inputs that 2.R did not receive: R2-6a (Tr14x3 vendor and bar), R2-7a (NEMA 17 model), R2-8 (pull-out at the model), R2-9 and R2-16i (model read against the band). Verdict item E1.
6. **Open Questions carry the STOP S2-B values.** N5 "1956.38 N at W 74.22 kg" (ruled 2037.73 N at 82.51 kg, Design Note 47 addendum 4 (n)); Q8 "0.437 N m or more at W 74.22 kg" (ruled 0.486); DN23-a owner "Sean (owns the motors), 2.R" (2.R closed); N7 "azimuths and landing-loop chains at 2.R" (drawn in S6 r6, r7). Echo "Moving mass" row stops at 76.08 kg (2.R R1); Echo "Footprint" cites S2 r14 and the S1 r14 tip forces (MEASURED). Section 14 items 7 to 12.
7. **The --fast control-seconds NOTE has three values on file.** 1408.5 (ORCH-R), 1478.9 (ORCH-L), 1518.2 (SWE lcontrols, L3 tree), and the brief's 1478.9 / 171.6 s. Section 2 adds three close runs.
8. **TMP held 1 entry at the open (`mpl`); it holds 2 at this close (`mpl`, `system-commandline-sentinel-files`).** The second entry predates this spawn (present at L9, l10s and lrecord, MEASURED in their files). Its name is the .NET System.CommandLine sentinel folder, not a harness root.
9. **Gate-file headers in round s2r2 read "R4 pass (Step 1.5 (f))"** (s1_visual_gate_r15.md and four siblings, MEASURED). Template text; the content is the Step 2 round. NOTE only.

## 0. Verdict

**NOT READY, 2 items.** Both are record edits; neither reopens a design value.

- **E1. Restate the decision record to the accepted state.** One Engineer text pass on `step2_lift_decision.md`: each of the 28 rows with Due "2.R" takes its 2.R or 2.L outcome and the accepted revision (Design Notes 47 addenda 1 to 4, 49, 50 and addenda), or a new owner and due step (the five Sean rows: Step 3 unless Sean rules otherwise, decision D2); section 4 at W 82.51 kg with the batch 6 item beside each batch 5 item; preamble l.3 to the accepted state; R2-2 to the 56 x 42 block. Then `step2_check.py` on the record (X2-6 pins the cited values) and a Systems Engineer read of the restated rows against the detail 2 checklist (one item: "every row has a choice, or an owner and a due step"). DC2-6 waits on it.
- **E2. Apply the close edits in section 14** at the close save point (header, Steps row 2, detail 2, Design Notes 13 rows, Design Notes 25 status, Echo rows, Open Questions, Progress row). DC2-11 waits on it.

Done criteria: 9 of 13 met (DC2-9 with stale values, DC2-12 with record gaps), 4 partly (DC2-5, DC2-6, DC2-10, DC2-11). DC2-13 was met at STOP S2-B for the record as accepted; the E1 restatement goes back to Sean as a no-change confirmation at the inter-step gate.

## 1. Done criteria

| # | State | Evidence |
|---|---|---|
| DC2-1 | met | P1 `step2_engineer_check_suite.md`, `step2_check_r0.json`: empty record 6/6 red "row absent", missing file 6/6; 19/19 branches deleted turn their B clean (P1), 23/23 after PF (`step2_check_r1.json`). Close re-run: controls Z 8/8, B 25/25, 168.5 s (section 2) |
| DC2-2 | met | P2S FIX 7, PF, P2SR SIGNED at SHA-256 fe3cfc79 before P3 (Progress l.765 to 767). step2_check.py unedited since (SHA in lrecord section 3; close SHA-256 manifest, section 2) |
| DC2-3 | met | P1O inventory 78 items, 1 without a row (KRE32, put into R2-17f); P2Y FIX 8, re-check OPEN 2 closed by PFb under the A.4 ruling (Progress l.761, 764, 767 to 769) |
| DC2-4 | met | Option sheet `step2_engineer_options.md`; P2L FIX 3, re-check PASS (`step2_loftsman_p2_recheck.md`) |
| DC2-5 | partly | STOP S2-A ruled (Design Note 46, both addenda). Batch 5 not sent (Correction 2); batch 6 drafted, not sent (Progress l.806, B6-11 added at 2.L). Decision D1 |
| DC2-6 | partly | Record in the format; every row has a choice or an owner and due; picks cite revision and Design Note (P4Y PASS at PR2). 28 rows due "2.R" not restated after 2.R (Correction 5). Item E1 |
| DC2-7 | met | Close: step2_check.py X2-1, X2-2, X2-4, X2-5, X2-6 pass, X2-3 "S5 branch deferred to 1.6 close", 25.2 s; `--stale` 5 records, 0 differences, deps 0 exempt 0 differences, X1 pass 137 shared rows (section 2) |
| DC2-8 | met | P4Y checklist FIX 7, PR2 (`step2_systems_engineer_p4_recheck.md`) FIX 1 to 7, NOTE 1, 2 closed; NOTE 3 to 1.6 |
| DC2-9 | met (values stale) | Record section 4 states batch item, ASSUMED value and consequence per row. Values at W 74.22 kg; batch 6 carries 82.51 kg. Restated under E1 |
| DC2-10 | partly | 2.R and 2.L each ran detail 1 common (a) to (h): spec edits, red-first, redraw, Loftsman and Topologist cross-review, two fresh M1 rounds each (controls s2r1 6/6, s2r2 6/6, s2l1 5/5, s2l2 5/5 against `orch/m1key_r1, r2, l1, l2.json`, MEASURED by token match; accepted gate files byte-equal to the round copies), STOP M2-R and M2-L, `--accept`, `--stale` 0, step2_check.py green. K4NP_EXEMPT emptied at R1 (K4-Z22 retired, K4-B106 added). Gaps: (a) s2l2 S2 r16 and S3 r14 FAIL (V7) closed by the raiser's confirmation (`step2_designer_m1_lconfirm.md`), no fresh round; (b) L9 then added the assembly-order line to both figure notes, so the accepted S2 r16 and S3 r14 pixels postdate the last independent look (the Engineer's crops at l9 are a self-look, A.3.1); (c) R2-17e: the Design Note 43 drawing NOTEs were to fold into 2.R; S6 r7 still has detail T without the nut-housing top and paths without arrows (s6_visual_gate_r7.md "Carried, unchanged") |
| DC2-11 | partly | Detail 2 rows and checks (open items 5 to 12, 14 applied; X2-6 row). Design Notes 13: open item 13 applied (S1 r14 to S6 r5 rows), no rows for the ten Step 2 acceptances (Correction 4). Open Questions updated at S2-B, values stale (Correction 6). Echo rows stale. Item E2 |
| DC2-12 | met (with record gaps) | 96 gameplan items over 66 returns: 0 missing, 0 duplicate (section 3). Progress rows: 63 for 66 returns; L0b has no row; 13 rows combine returns. C: free 5,484,339,200 bytes against 5,250,875,392 at the open (MEASURED); 0 `deps_*` on C:. TMP counts recorded by every run return read (2 before, 2 after at L9, l10s, lrecord). No full `--controls` in Step 2 (section 8) |
| DC2-13 | met | STOP S2-B "Accept the record (Rec.)", Design Note 47. E1 restatement goes to Sean as a confirmation |

## 2. Re-runs at close

Environment: TMP and TEMP `D:/Unleashed Robotics/_scratch/cutjig/tmp`, PYTHONDONTWRITEBYTECODE=1; scripts `p6\scripts\run1.sh`, `run2.sh`. Sketch re-runs wrote their records to `p6\wip\` (`--wip-dir`); controls ran on a copy of `docs/sketches` and `params.yaml` at `p6\live\` (an `--only` or `--fast` run writes its partial JSON under the tree it runs in; Software Engineer lfinal Correction 2).

| Run | Result | Wall |
|---|---|---|
| `step2_check.py --controls` | Z 8/8 clean, B 25/25 fired, 0 mismatches, rc 0 | 168.5 s |
| `step2_check.py` on the record | X2-1, X2-2, X2-4, X2-5, X2-6 pass; X2-3 deferred "S5 branch deferred to 1.6 close"; rc 0 | 25.2 s |
| `check_sketch.py --stale` | 5 records (s1 r16, s2 r16, s3 r14, s4 r8, s6 r7), 0 differences; deps 5 records, 0 exempt, 0 differences; X1 pass, 137 shared rows | 18 s |
| s1 --rev 16 | 20/20 pass; record equal to `docs/sketches/s1_checks_r16.json` (timestamp and acceptance fields excluded) | 326 s |
| s2 --rev 16 | 22/22 pass; equal | 437 s |
| s3 --rev 14 | 16/16 pass; equal | 139 s |
| s4 --rev 8 | 14/14 pass; equal | 65 s |
| s6 --rev 7 | 28/28 pass; equal | 173 s |
| `--controls --fast` run 1 | Z 117/117, B 121/121, smoke 4/4; 1488.0 control-seconds; over 60 s: S1-FULL 81.1, S6-FULL 70.1 | 177.6 s |
| `--controls --fast` run 2 | same tally; 1511.3 control-seconds; over 60 s: S1-FULL 79.7, S6-FULL 72.4, K4UNPL-B 60.6 | 178.7 s |
| `--controls --fast` run 3 | same tally; 1508.1 control-seconds; over 60 s: S1-FULL 80.0, S6-FULL 76.4, K4UNPL-B 60.7 | 180.9 s |
| `--controls --only` L9 selection (`open2/l9/sel.txt`: K1 to K9, X1, RPT, S2-\*, S3-\*, S6-\*, S6-VERD and the harness families; full-only SCRIPT, HDEP, SUBNOTE, LAT, FREE, YLAB, LWITH, KEYMARK, BLOCK, DETT, S6-VERD) | 927 controls: Z 216/216, B 706/706, smoke 5/5; sibling_lint 0 over 38598 pairs; rc 0 | 1286.7 s, 14883.8 control-seconds |

- **Selection basis.** No harness, spec, script or overlay change is recorded after L9 (ORCH-L and lrecord Progress rows: accepts, record text and gameplan only; DECLARED). The L9 selection is the last selection on this code. The L9 selection is the set the last change reached; it matches its L9 result (Z 216/216, B 706/706 at 1278.2 s). No full `--controls` (D3).
- **PNGs.** A check run writes no PNG (ORCH-L row). Accepted figures were not re-rendered here; ORCH-L rendered S4 r8 and compared pixels with r7.
- **SHA-256** of every file under the project root except `.git`, `docs/sketches/wip` and `__pycache__`: 2669 files before, 2670 after. Changed: `research/sean/accumulator.md` (this close's entries); added: this file. No other file changed (MEASURED, `p6\sha_before.json`, `sha_after.json`).
- **TMP** `D:\Unleashed Robotics\_scratch\cutjig\tmp`: 2 entries before (`mpl`, `system-commandline-sentinel-files`), 2 after, same names. Per-run roots removed by the runner ("temp left by ..." lines report entries removed).
- **C:** free 5,483,667,456 bytes at close against 5,250,875,392 at the open; 0 `deps_*` folders in `C:\Users\UR\AppData\Local\Temp` (MEASURED).
- Copy for the controls (`p6\live\`) removed after the runs.

## 3. Gameplan-items audit (task 2)

Method: every New block (2 to 4 distinctive fragments, then the whole block) searched in the current gameplan with exact substring match; helper scripts `p6\auditA\audit.py`, `p6\auditB\chk.py` (MEASURED).

| Set | Returns | With items | "none" | No section | Items | Applied | Superseded | Missing | Duplicate |
|---|---|---|---|---|---|---|---|---|---|
| Open, P-phase, 2.R | 44 | 17 | 27 | 0 | 83 | 72 | 11 | 0 | 0 |
| 2.L | 22 | 6 | 16 | 0 | 13 | 5 | 8 | 0 | 0 |
| Total | 66 | 23 | 43 | 0 | 96 | 77 | 19 | 0 | 0 |

- **Superseded without a declaration (5):** `step2_engineer_options.md` 2 (operator row l.223) by `step2_designer_params_review.md` 3; options 7 (DN23-a) by `step2_engineer_record.md` 3; record 12 (Echo "Bracket arms") by `step2_engineer_rspec.md` 4; `step2_loftsman_rspec_resign.md` 1 by `step2_designer_rvalues.md` 1 (rvalues names only the signoff item); `step2_engineer_loadcell_rev.md` declared its supersessions in a preamble, not per item. No harm: each later item replaced the same line.
- **Application timing.** Items were applied only at the save points ORCH-A (l.769), ORCH-B (l.778), ORCH-R (l.799) and the 2.L record save point (l.821). In 2.L no item was applied after L1, lcross, L2d, L3 or L5d; the whole chain landed at l.821 as em2l 1 to 4 plus loadcell 2. Batch application with supersession chains gave 0 misses this step, against 23 at 1.5 and 30 at 1.4.
- **Format defects:** `step2_engineer_rspec.md` has two "Gameplan lines to change" sections (7 and 8.8); open items 20 and 21 had no Old or Insert-after block (templates, applied as Design Notes 46, 47); cited line numbers in the 2.L items were stale by up to 21 lines (DN48 addendum now l.1099). The Design Note 48 addendum keeps "about 2.6 kg fixed mass" beside "fixed mass 4.34 kg" (item 13 of section 14 removes the first).
- **Misses that are not agent items (Design Note 44 D4 not adopted; cause: status edits sit with the orchestrator and have no return to audit):** Current step and Steps row 2 not updated at ORCH-R or ORCH-L (Correction 3); Design Notes 13 rows for ten acceptances (Correction 4); Open Questions and Echo values after 2.R (Correction 6). Same class as the 1.4 and 1.5 closes: edits that belong to a save point and not to a return.
- **Progress rows.** 63 rows for Step 2 (l.759 to 821). One return without a row: `step2_designer_loadcell_values.md` (L0b); Sean's L0 picks D1 to D4 (Design Note 48 addendum) also have no row. 13 rows combine returns or events (l.767, 771, 773, 784, 792, 794, 796, 797, 798, 802, 808, 819, 821); two returns span two rows (manager_open l.759, 760; engineer_rspec l.782, 783). Section 14 item 14 adds the L0b row.

## 4. Findings F2-1 to F2-22

| # | Disposition |
|---|---|
| F2-1 | Closed. Clean at open; clean at close on the 2.L set (section 2) |
| F2-2 | Closed. Rows R2-14 to R2-18 added (open items 6 to 10, P1O, PF2 R2-18a to d); P1O inventory 78 items; DC2-3 |
| F2-3 | Closed. R2-4 consolidates HGR15 rails, columns, box ring (S6 r7); N2 rewritten (open item 15) |
| F2-4 | Closed. Checklist wording (open item 12); Design Notes 13 rows S1 r14 to S6 r5 (item 13). Recurred for Step 2 acceptances (Correction 4) |
| F2-5 | Closed. X2-1 reads all five S3-2 cases (open item 11; X2-1e branch) |
| F2-6 | Partly closed. Counts answered (Design Note 45 (6): at least 6 and 3+); model and curve not available, R2-7a and R2-8 due 2.R, still open (decision D2) |
| F2-7 | Closed by design change. Three pads (Design Note 46 D5 B), landing chains in S6, feet 8 x M8 (a, b) and 12 x M8 (c); one-pad bound gated by S6-13. `upper.metal_stop` REWRITE at 4c (R2-16a). Quinn consulted: B5-2 superseded by B6-5, unsent |
| F2-8 | Open with Quinn. Race 0.986 at W 82.51 kg ruled (Design Note 47 addendum 4 (n)); 1.4 percent headroom, about 2.4 kg of ring-side mass (2.49 DERIVED, batch 6 Correction 1). B6-3, B6-7 unsent |
| F2-9 | Closed by design. Designed hanger: hexapod 48.3 x 4 with friction-grip M16 joints, 24.95 N/um DERIVED (Design Note 47 addendum 4 (m)); S6-12 gate at S6 r6. Quinn re-run and 22.5 scope: B6-1, B6-2, B6-9 unsent |
| F2-10 | Closed. R2-12 free-standing; Echo footprint row updated at S2-B; stale again after 2.L (section 14 item 9) |
| F2-11 | Carried. Batches 1 to 4 open; batch 5 and 6 unsent; section 6 |
| F2-12 | Closed (open item 17) |
| F2-13 | Closed (DC2-1, DC2-2) |
| F2-14 | Closed. K4NP_EXEMPT emptied at 2.R R1; D3 held: no full `--controls` (section 8) |
| F2-15 | Closed. R2-1: one controller, homing at full current (Design Note 46 addendum (a), D13 (ii)), pin-in and guard interlocks as controller inputs |
| F2-16 | Partly closed. Tr14x3 consolidated; vendor and bar length R2-6a open (decision D2); Quinn B5-5 / B6-8 unsent |
| F2-17 | Closed. R2-11 C: park pin, flag, latched-out enable switch (Design Note 47 addendum 2 (g)); Quinn B6-6 unsent |
| F2-18 | Closed in text at S2-B; Q8 value stale after 2.R (section 14 item 10) |
| F2-19 | Closed. W history: 71.33 (S6 r5), 74.22 (STOP S2-A picks), 76.08 (R0), 78.88 (R1d), 82.51 kg (R1j; S6 r6, r7) |
| F2-20 | Partly closed. Nut fill over the stabilizer ring not seen at S1 r15 (s1_visual_gate_r15.md); detail T nut-housing top and path arrows carried unchanged (s6_visual_gate_r7.md); Design Note 38 R1 leader classes carried. Owner Step 4c (record R2-17e to say so, E1) |
| F2-21 | Held. 0 missing items this step (section 3); the status-line misses recur (Corrections 3, 4, 6) |
| F2-22 | Closed. Every return read reports TMP counts; per-run roots removed by their runners; nothing on C: |

## 5. Carried NOTEs: disposition

| NOTE | Disposition |
|---|---|
| --fast control-seconds over 1400 (1408.5 ORCH-R, 1478.9 ORCH-L; wall 166.2, 171.6 s) | Close runs median 1508.1 control-seconds, wall 178.7 s (one run 180.9). Same 242 controls; the excess is variance plus the S1-FULL and S6-FULL builds (70 to 81 s each). Decision D4 |
| N5 2037.73 ruled against 2037.72 recorded | Closed as rounding (0.01 N; batch 6 prints the record value). The record cites 2037.72 from s3_checks_r14 `kept_axial` |
| Hexapod residual 228.9 ruled against 229.13 on S6 r6 / r7 | Closed: 229.13 is the overlay expression on the rounded 24.95, 228.9 the unrounded R1j value; batch 6 B6-2 asks the larger. No action |
| Record preamble l.3 names the 1.5 accepted state | E1 |
| R2-2 ruled text 42 mm block (56 x 42 since Design Note 50 addendum) | E1 |
| BUDGET-B4 re-count at the next S1 label move | Carried to the next S1 revision (owner Engineer; 1.6 if S5 touches S1 labels, else Step 4c) |
| B16 reason literal 279 | Carried, class of SWE NOTE 1 (literal plants). Owner Software Engineer at the next S6 revision |
| Dead stand-in code (SWE FIX 2) | Carried to 1.6 step 0 (harness pass), owner Engineer |
| Topologist K8 side predicates and TP2R-19 | Carried to the next S1 / S6 revision; TP-n at every M1 (Design Notes 25) |
| Loftsman N2 (S2 tip_force_footprint re-run after S1 accept) | Closed: S2 r16 reads s1_mass_report_r16 (489 / 514 / 679 / 430 N, s2_summary_r16 l.97) |
| Loftsman N5 (frame sway from z_A 0, safe side) | Carried, reported only; Step 4 strut and frame test |
| M1 S1 strut band 30 mm jog at the bottom node | Carried with Design Note 49 (c) to the designed-hanger tube-section harness work (1.6 step 0 or Step 4c) |
| Three null labels and the Designer's label convention (Design Note 49 addendum) | Carried to the next S1 / S2 revision, owner Designer |
| Anchor cover screw pattern undeclared (Topologist 2.L) | Carried to the Designer at Step 4 shop drawings (block-out hold row l.38) |
| S2-11 F11 passes empty when no row meets the bearing band (Topologist) | Carried to the Software Engineer, 1.6 step 0 |
| F12 and F13 at zero margin (Loftsman, SWE N14) | Carried, reported; owner Designer at shop drawings |
| Cable a length 2.2 against 2.23 m (Loftsman N2) | Closed as NOTE: cable lengths are estimates (Design Note 50 (b)); user routes the cable |
| Tray notches and r 103 hole on Quinn's tray (B6-11) | With Quinn in batch 6 (unsent); decision D1 |

## 6. Quinn-dependent rows at close (task 4)

| Row | Batch item(s) | State |
|---|---|---|
| R2-4 coaxiality basis (a) | B5-7 | unsent; reported only |
| R2-5 race, bushings, stubs, mesh; cutter joint | B5-4 → B6-3, B6-7; B4-2 (sent 12-02) | unsent (5, 6); B4-2 no answer. Race 0.986 ruled, 1.4 percent headroom |
| R2-6 Tr14x3 | B5-5 → B6-8 (static lateral at K 1.0 2.85 below SF 3 flagged) | unsent |
| R2-7, R2-7a, R2-8 motors | B5-1 → B6-4 | unsent; model with Sean |
| R2-10 three pads, `upper.metal_stop` | B5-2 → B6-5; B4-4 (sent) | unsent; B4-4 no answer |
| R2-11 hold, `upper.park_lock` | B5-3 → B6-6 | unsent |
| R2-12 floor datum | batch 1 N10 | no answer |
| R2-13 N5 base reaction | B5-8 → B6-10 | provisional by Sean (Design Note 46 D8, 2037.73 N); confirmation unsent |
| R2-14 hanger | B5-6 → B6-9; B6-1, B6-2 (22.5 scope, residual 229.13) | unsent |
| R2-16 statuses | batch 1 N8, N9 | no answer; before 4b |
| 2.L tray | B6-11 | unsent |

Batch 5: held (Correction 2). Batch 6: drafted, not sent. Batches 1 to 4: open, no answer cells filled.

## 7. Sequencing: 1.6 (S5), Step 3, Step 4 list (task 5)

- **S5-2 members to map** (from the accepted specs; detail 1.6 must list them): three column tubes 60 x 60 x 4 at 1965.40 (5896.20 total, 41.47 kg) and three 40 stubs; S355 box tie ring (two 5 mm flanges r 200 to 310, inner and outer 3 x 40 webs); three HGR15 rails and HGH15CA carriages; foot plates a, b (210 x 90 x 10) and c (220 x 130 x 10); base plate 644 x 608 x 12; six hexapod struts 48.3 x 4 (750.47 node to node); three descent pad sets (pad, post, arm, cleat); park-pin block and switch; gear guard end angles; three anchor blocks 56 x 42 x 30 with covers; three load-cell carriers, seats, column clamps, fillers, spacers; transmitter box; and the on-hand 30-6060 base frame. The removed 30-6060 stub arms (2.L) leave S5. Bought tube, plate and bar are outside the 30-6060 stock map; S5-2 states them as bought, with the cut list of `docs/blockout/blockout_2026-12-04.md` rows 1 to 9 as the source.
- **X2-3 S5 branch** due at the 1.6 close (deferred at every run; close run "S5 branch deferred to 1.6 close").
- **Step 3 receives these OWNED rows:** R2-5 (Quinn, B5-4 / B6-3, B6-7), R2-13 (Quinn confirmation, B6-10), R2-6a, R2-7a, R2-8, R2-9, R2-16i (Sean; past due 2.R, decision D2), R2-17h (Sean, other B2-6 masses), batch 1 N5 to N10, B4-2, B4-4, B6-1, B6-2, B6-11, N13 to N16.
- **Step 4 list receives** R2-16a to o (Design Note 2 statuses: `upper.metal_stop`, `upper.park_lock`, strap keys, `stop.rated_load`, `icd.stop_rating`, `icd.column_foot_moment`, `icd.coaxiality_chain`, `icd.torque_reaction`, `icd.tipover_statement`, the ASSEMBLY.md Load path and stop row, U15 retired), executed at 4c after Quinn's review (N8, N9 before 4b). R2-16k quotes S1 r14 tip forces; at 4a it takes the S1 r16 values (430 to 679 N at the COM, 256 to 278 N at the frame top).
- **Manufacturability review** (section 9) belongs in the Step 4a list as candidate simplifications, each with the ruling it reopens.

## 8. Process (task 6)

**Volume.** 66 returns, 63 Progress rows, 10 acceptances, 4 fresh M1 rounds. P-phase: P1, P1O, three reviews, PF, PFb, three re-checks, P3, P4Y, P4L, PF2, PF2b, PR2. 2.R: R0, R1, R1b, four sign-offs, R1d, R1j, pf_r, four re-signs, R2, three cross-reviews, R4, three re-checks, rfinal, two confirmations, rlabels, rrecord. 2.L: L0, L0b, L1, three cross-reviews, L2d, L3, three re-checks, L5d, L6d, L7, M1 confirmation, three confirmations, L9, two final confirmations, lrecord.

**Causes.**

| # | Cause | Kind | Evidence | Process change |
|---|---|---|---|---|
| P-1 | Picks that add moving mass were ruled before their masses existed; W was restated four times (74.22, 76.08, 78.88, 82.51 kg) and each time Sean re-ruled race, N5, rapid threshold, retract mu limit and current band (Design Note 46 addendum (b); 47 addenda (c), (j), (n)); batch 5 went stale and batch 6 was drafted | system | Design Note 46 addendum (d) "to be massed at 2.R"; strut end fittings filed 0.25 kg against about 1.91 kg (47 addendum 2 (h)) | An option sheet whose options move W states each option's mass (estimate, tagged) before the stop; ruled W-dependent numbers are stated as slopes, re-ruled once at acceptance |
| P-2 | Free-text literals in specs and the record went stale: s6_spec stock row (LF2RX-2a, class repeat), S2 hanger text (Designer N1), B16 reason 279, record preamble, R2-2 42 mm, R2-17a retired clearance | system | rrecheck, resign, rfinal Progress rows; Correction 5 | Same class as 1.5 reason_lint. A text token that quotes a key value is read from the key, or the record's free text joins X2-6 |
| P-3 | Branches without a B (K4-B107 SW-2 class; S2-9 no-vertical-leg and S2-11 F2, F4, F7, F8) reached the orchestrator's A.4 path twice | system | Design Note 47 addendum 2; Progress l.810 | Recurring since 1.0. The red-first table lists one B per branch marker before the sign-off is requested |
| P-4 | The D3 selection was built by hand: L1 omitted eight full-only families; L7 then ran 1066 controls of about 1137 (94 percent, DERIVED) | system | lcontrols section 6; L7 table | Use the selector (`--controls --changed FILE ...`) against the touched files and list its output; a selection over about 80 percent is a full run in all but name and goes to Sean under D3 |
| P-5 | ORCH-R run 1 stopped: Sean ruled three labels visual-only NOTEs, but `--accept` refuses a record with a failing K4 | system | Design Note 49 addendum | A ruling that leaves a check red names how the record passes (spec change or waiver mechanism) before acceptance |
| P-6 | Status lines and Design Notes 13 rows not written at ORCH-R and ORCH-L | system | Corrections 3, 4 | ORCH save-point checklist: Current step, Steps row, Design Notes 13 rows, Open Questions values, Echo rows touched |
| P-7 | S4 re-run as r8 (S4 deps read s3_spec) | system, known | Design Note 50 addendum 3; deps rule since 1.4 | none; step (i) worked as designed |
| P-8 | 2.L opened after the record was accepted (Sean, Design Note 48) | one-off scope addition | 22 returns, about one day | none |
| P-9 | L5d found no bolted carrier pattern on the 42 block; Sean kept the bolted carrier and the block grew to 56 x 42 | one-off design iteration | Design Note 50 addendum | see section 9 |

**Runs against D3.** No full `--controls` in Step 2 (every Engineer and Software Engineer return states the selection; no run of record; MEASURED by grep and Progress rows). Selected runs: 2.R selA 798 controls 1510 s, rfinal 246 controls 700 s, rlabels 747 then 20; 2.L L1 842 controls 1591 s, L3 886 controls 1428.6 s, L7 935 + 131 controls 1241.8 + 606.8 s, L9 927 controls 1278.2 s; `--fast` at every acceptance. The rule held in form. At L7 the selection covered about 94 percent of the manifest (P-4). Full-only families reached: SCRIPT, CUTC, HDEP, SUBNOTE, LAT, FREE, YLAB, LWITH, KEYMARK, BLOCK, DETT, S6-VERD (L7, L9). Manifest at close: 1133 controls (289 Z, 839 B, 5 smoke, MEASURED by count of `{id:` rows).

## 9. Manufacturability: parts and operations Step 2 added (Sean's concern)

Against S1 r14 / S2 r14 / S3 r12 / S4 r6 / S6 r5. Jig mass at load 170.78 kg (r14), 190.96 kg (r15), 195.29 kg (r16): +24.52 kg (MEASURED, s1_mass_report r14, r15, r16; DERIVED difference). W 71.33 to 82.51 kg (+11.18).

| # | Part or operation (qty) | Block | Cause | Simpler build at Step 3 or 4 (ruling reopened) |
|---|---|---|---|---|
| 1 | Hexapod struts 48.3 x 4 (6; replaced 42.4 x 4 stand-in, 17.06 kg) | 2.R | R2-14, Design Note 46 D9 B; A12 stiffness gate | none on file; 48.3 x 5 puts the race at 1.011 |
| 2 | Strut end fittings: 12 slotted tube ends, 12 tabs fillet-welded, 12 seal caps, 24 clevis cheeks, 3 node blocks, 12 M16 10.9 friction-grip bolts preloaded 94.1 kN (6.41 kg in W) | 2.R | Design Note 47 addendum 4 (m), S6-12 at 22.5 N/um | **candidate.** Pinned joints give 18.22 N/um against 22.5; if Quinn's 22.5 excludes ring and stabilizer flex (B6-1) the requirement on the hexapod may fall; -3.63 kg W and no preload procedure (reopens 47 addendum 4 (m)) |
| 3 | Roller carriers to chevron r 82 to 110.3; 6 reamed ISO 7379 seats from below the ring, 1.5 wall to the bore | 2.R | strut OD clearance (47 addenda 2 (h), 3 (l)) | ring_id 196 for a 3.5 wall (Designer R1d); the 1.5 wall is a machining risk |
| 4 | Descent pad sets b, c (pad, post, arm, cleat) and shim packs a, b, c, faces coplanar to 0.05 | 2.R | R2-10 three pads (46 D5 B), shim tolerance (46 addendum 2 (h)) | keep pads (one pad yields the screws); relax shims to 0.1 (reopens 46 addendum 2 (h), S1-8 threshold) |
| 5 | Foot plates a, b 210 x 90 x 10 welded, 8 x M8 each into slot-8 T-nuts | 2.R | pad moment, 47 addendum (a) | 4 x M8 SF 1.82 static, 0.88 elastic at the one-pad bound (reopens 47 addendum 2 (f), S6-13) |
| 6 | Foot plate c 220 x 130 x 10 bridging the column notch, 12 x M8 | 2.R | 47 addendum 3 (i) | 8 x M8, c excluded from the one-pad bound (R_c 142 N) (reopens 3 (i)) |
| 7 | Column tubes cut to 1965.40 (from 1975.40 / 1987.40) | 2.R | follows 5, 6 | none |
| 8 | Park pin set: lug on ring (2 x M8 tapped), welded block 20 x 35 x 40, D16 pin, spring plunger, knob and two-colour flag, collar, cam neck, positive-opening switch through a block slot | 2.R | R2-11, 46 D6 C; 47 addendum 2 (g) | **candidate.** The self-locking lead already holds W (R2-11 reason). Lead only with an enable lamp drops every part; costs the visible locked state and the interlock at load (reopens 46 D6, R2-16b) |
| 9 | Gear guard: 3 PC segments (band, lid, bays, return walls), steel end angles with 2 x M4 tapped into each of Quinn's support-box side plates, 3 coded magnetic interlocks (0.80 kg in W) | 2.R | R2-15a, 46 D10 A; K7 relief 47 addendum (b) | **candidate.** Lid-only guard (Designer R0 option 2C) or a tool-removable fixed guard without switches: drops 3 controller inputs and the tapped holes in Quinn's boxes (reopens 46 D10 for R2-15a) |
| 10 | NEMA 23 strike hood (1), U-hood 1.5 steel, foam, stripe | 2.R | R2-15c | foam pad and stripe only; small gain |
| 11 | Coupling sleeves (3) 42 x 42 x 1 wrap on the M3 standoffs | 2.R | R2-15b | bought spiral wrap; small gain |
| 12 | End-of-cut camera and mount holes (1) | 2.R | R2-15f, Design Note 37 A13 | keep (only F6 sight path) |
| 13 | Controller inputs: pin switch, 3 guard interlocks; firmware modes (full-current homing, retract current limit, full-current landing) | 2.R | R2-1, R2-16i, 47 addendum (d) | drop with items 8, 9 |
| 14 | Anchor block and cover 42 to 56 x 42; per block +1 flank setup, +4 blind M4 taps (12 taps, 3 setups) | 2.L | Design Note 50 addendum ("Bolted, move the block") | **candidate.** One-piece carrier and block (L5d option, refused by Sean) trades parts for a harder machining |
| 15 | Load-cell carriers (3): steel web 56 x 10 x 53, pad, foot; 4 x 4.5 and 2 x 6.6 holes; 4 x M4 x 20 each (1.137 kg) | 2.L | Design Note 48 addendum | dropping the provision restores the 30-6060 stub arms (reopens 48) |
| 16 | Fillers 6061 130 x 30 x 22 with 4 x M6 tapped (3) and 6 mm end spacers (6) | 2.L | 48 (2); fillers are now structural in the default build | none while the provision stands |
| 17 | Machined L seats S355J2 or C45 (3), 2 x M8 tapped and 2 x 6.6 holes each | 2.L | 48 addendum D2 B | see 18 |
| 18 | Column clamp per column: 2 x 9.0 coaxial through both walls from a drill jig, near wall opened to 14.2, 2 crush sleeves faced 0.1 to 0.3 proud, 2 x M8 x 80 at 20 N m, bare faces (12 wall holes, 6 sleeves, 6 bolts) | 2.L | 48 addendum D2 B "clamped, M8", no welding (basis: columns finished) | **candidate.** The block-out cuts the columns and has not fabricated them; welding the seat block at column fabrication (D2 A, the L0 form) drops 12 wall holes, 6 sleeves, 6 bolts and the drill jig (reopens 48 addendum D2) |
| 19 | Cell bolts: 2 x M6 x 40 and 2 x M6 x 30 per set | 2.L | 48 (3) | none |
| 20 | Transmitter box placeholder and 2 x M4 tapped into the base plate | 2.L | 48 addendum D3 | none |
| 21 | Debris tray (Quinn's part): 3 notches and hole opened r 81.2 to 103 | 2.L exposed (S2-10); notches caused by the 2.R foot plates, r 103 by a receiver-shoulder overlap that predates Step 2 | 50 addendum 2 (d), B6-11 | with Quinn |

Removed by Step 2: hexapod stand-in 42.4 x 4 struts; M6 fitted shoulder screws of the old roller carriers; `frame_upper.member_length_rail`; three 30-6060 stub arms with their fastenings (2.L).

**Reading for Sean.** The 2.R additions follow from three of Sean's safety and stiffness picks (three pads, park pin, guards) and from the hanger gate; the 2.L additions follow from the decision not to weld. Four candidates carry most of the part and operation count without a check depending on their form: items 2 (if B6-1 relaxes 22.5), 8 and 9 (the lead holds; the guard and pin add five controller inputs and tapped holes in Quinn's boxes) and 18 (weld the seat while the columns are uncut). Decision D3.

## 10. Block-out package against 2.L; W

- **Cut list** (`docs/blockout/blockout_2026-12-04.md` rows 1 to 9: columns 3 x 1965.40, stubs 3 x 40, tie flanges 2, inner and outer webs, foot plates a, b and c, base plate 644 x 608 x 12, hexapod struts 6 x 48.3 x 4 at 750.47): **2.L moves none.** s6_members_stock is the same text at S6 r6 and r7; the cut-list keys (`frame_upper.top_tie_z` 1987.4, tie keys, `foot_plate_*`, `foot_c_plate_*`, `hanger.strut_*`) are unchanged in the overlay; shop note 2 W 82.51 kg equals S6 r7 and s1_mass_report_r16 (MEASURED).
- **Hold list rows 2.L releases:** l.31 column holes (seat clamp 2 x M8 per column at s 262, z_A 836.5 / 896.5, holes 9.0 through, near wall 14.2; the carrier bolts are 4 x M4 tapped into the anchor block, not column holes); l.32 load-cell carriers, seats, fillers, box (cable T-slot route retired to text, nothing to cut). l.38 stays held on the motor model, with the anchor block now 56 x 42 and its cover 56 x 42 x 7. l.33 gains 2 x M4 base-plate taps for the box; held for shop drawings. If Sean takes candidate 18, l.31 changes from holes to a welded seat block.
- **W history:** 71.33 kg (S6 r5, 1.5 close) → 74.22 (STOP S2-A picks, DERIVED) → 76.08 (2.R R0) → 78.88 (R1d) → 82.51 kg (R1j, accepted S6 r6; S6 r7 unchanged, 2.L adds frame-side mass only).

## 11. Record edits (E1, for the orchestrator to spawn)

Engineer, one pass on `research/sean/cr_scratch/step2_lift_decision.md`, values from the accepted records and Design Notes 47 to 50:
1. Preamble l.3: accepted state S1 r16, S2 r16, S3 r14, S4 r8, S6 r7; Design Notes 45 to 50.
2. Rows with Due "2.R" (R2-1, R2-6a, R2-7a, R2-8, R2-9, R2-10, R2-11, R2-14, R2-15a, b, c, e, f, R2-16i, R2-16o, R2-17a to g, i, j, R2-18a to d): Choice to the drawn or ruled outcome with its revision and Design Note; Owner and Due emptied where closed. Sean rows (R2-6a, R2-7a, R2-8, R2-9, R2-16i): new due per decision D2. R2-17e: owner Step 4c (detail T top, path arrows).
3. R2-2: block 56 x 42 (Design Note 50 addendum). R2-5, R2-8, R2-9, R2-13, R2-14: values at W 82.51 kg (race 0.986, rapid 0.486 N m, mu limit 0.174, band 0.542 to 0.6 N m, N5 2037.72 N record value, hexapod 24.95 N/um).
4. Section 4 at W 82.51 kg with the batch 6 item beside each batch 5 item; B6-11 for the tray.
5. Remove the ORCH-L "supersede" header lines once the rows are restated.
Then step2_check.py on the record (green, X2-3 deferred) and the Systems Engineer checklist item "every row has a choice, or an owner and a due step" on the restated rows.

## 12. Accumulator

Entries appended to `research/sean/accumulator.md` for The Manager, The Engineer, The Software Engineer, The Systems Engineer, The Designer, The Loftsman and The Topologist (Cycle 2); header date set to 2026-12-05.

## 13. Decisions for Sean

- **D1. Quinn batches 5 and 6** (figures: `s6_ring_gear_r7.png` for race, hanger and pads; `s2_plan_r16.png` for the tray notches). Batch 5 is unsent since 12-03; batch 6 supersedes its W values and adds the stiffness scope (B6-1, B6-2) and the tray (B6-11). The race sits at 0.986 with about 2.4 kg of ring-side headroom; B6-3 is the question that bounds every ring-mounted change.
  - **A.** Send both now, batch 6 marked as superseding the batch 5 values it names. (Rec.)
  - **B.** Merge into one batch (batch 5 rows not superseded: B5-5 question, B5-7) and send.
  - **C.** Hold to Step 3.
- **D2. Sean's past-due inputs** (figure: `s3_jackscrew_section_r14.png`): NEMA 17 lift model with pull-out at 150 and 500 rpm (R2-7a, R2-8, R2-9, R2-16i: the model is read against 0.6 N m holding, 0.486 N m rapid pull-out and the 0.542 to 0.6 N m band at W 82.51 kg) and the Tr14x3 vendor and bar length (R2-6a; bar 911.00 drawn). Both were due at 2.R.
  - **A.** Due Step 3 (before 4a); the record carries Sean as owner. (Rec.)
  - **B.** Due 1.6 (S5 does not read them).
  - **C.** Provide now.
- **D3. Manufacturability candidates** (figures: `s6_ring_gear_r7.png` items 2, 8, 9; `s3_jackscrew_section_r14.png` and `s2_plan_r16.png` item 18):
  - **A.** Put the four candidates (welded load-cell seat, lid-only or switchless gear guard, lead-only hold with enable lamp, pinned hexapod joints if B6-1 allows) on the Step 4a list as simplifications, each with the ruling it reopens; nothing changes in the accepted sketches now. (Rec.)
  - **B.** Reopen the welded seat now (columns are uncut; one S3 / S1 / S2 / S6 revision before S5 maps the column holes).
  - **C.** Keep all as built.
- **D4. --fast budget** (no figure; harness). Close runs: wall 177.6, 178.7, 180.9 s (one of three 0.9 s over 180); control-seconds 1488.0, 1511.3, 1508.1 against 1400 (section 2). Both caps are reported values with no control (check_sketch.py l.1082).
  - **A.** Re-base the control-seconds budget to 1660 (close median 1508.1 plus 10 percent) and keep the 180 s wall, recording run 3 as variance; review at the 1.6 close. (Rec.)
  - **B.** Move S1-FULL (80 s) to full_only, as S4-FULL is; about -80 control-seconds and wall margin back, at the cost of S1 build coverage in every --fast.
- **D5. Verdict items E1 and E2** (figures: none; record and gameplan text).
  - **A.** Orchestrator applies E2 at the close save point and spawns the E1 Engineer pass; Sean confirms the restated record at this gate. (Rec.)
  - **B.** Accept the record with the ORCH-L header lines; E1 at Step 3.
- **D6. TMP entry `system-commandline-sentinel-files`** (not from a harness run).
  - **A.** Delete it. (Rec.)
  - **B.** Leave it.

## 14. Gameplan lines to change

Every Old below was copied from research/sean/gameplan.md as it stands at 394ca2e (2026-12-05). Items 1 to 13 and 15 apply at the close save point (E2). Items 4, 10 and 11 name the due step of decision D2 A; the orchestrator rewrites them if Sean rules D2 B or C.

1. Header, l.43 (Current step).
Old:
```
**Current step:** 2 (lift decision record) opened by Manager 2026-12-03 (research/sean/cr_scratch/step2_manager_open.md); record accepted by Sean at STOP S2-B 2026-12-03 (Design Note 47); 2.R revision batch open on S1, S2, S3, S4, S6, then P6 Manager close; Step 1.5 approved by Sean 2026-12-02 (gate decisions D1 to D5, Design Note 44)
```
New:
```
**Current step:** 2 (lift decision record) closed by Manager 2026-12-05, NOT READY, 2 items (research/sean/cr_scratch/step2_manager_close.md: E1 record rows due 2.R restated, E2 close edits; DC 9 of 13 met, 4 partly; decisions D1 to D6); record accepted by Sean at STOP S2-B 2026-12-03 (Design Note 47); 2.R accepted 2026-12-04 (Design Note 49) and 2.L accepted 2026-12-05 (Design Note 50): S1 r16, S2 r16, S3 r14, S4 r8, S6 r7; next after the gate: 1.6 (S5)
```

2. Steps row 2, Status cell (fragment).
Old:
```
; 2.R open on S1, S2, S3, S4, S6 |
```
New:
```
; 2.R accepted 2026-12-04 (S1 r15, S2 r15, S3 r13, S4 r7, S6 r6; Design Note 49); 2.L load-cell provision accepted 2026-12-05 (S1 r16, S2 r16, S3 r14, S4 r8, S6 r7; Design Note 50); W 82.51 kg; closed by Manager 2026-12-05, NOT READY, 2 items (research/sean/cr_scratch/step2_manager_close.md) |
```

3. Detail 2, insert after the Output line (l.466).
Insert after:
```
Output: `research/sean/cr_scratch/step2_lift_decision.md` (table: item, options, choice, reason, sketch revision, check ID or source, owner if open).
```
New:
```
Record at the Step 2 close (Manager, 2026-12-05; research/sean/cr_scratch/step2_manager_close.md): rows R2-1 to R2-18 (R2-18a to d added at PF2), drawn and accepted at 2.R and 2.L (Design Notes 47 addenda 1 to 4, 49, 50): three descent pads on members a, b, c with S6 landing chains (R2-10); park pin with visible flag and a latched-out enable switch on the self-locking Tr14x3 lead (R2-11); hexapod 48.3 x 4 with friction-grip M16 joints, 24.95 N/um DERIVED against 22.5 (R2-14); gear guard with three interlocks, NEMA 23 strike hood, coupling sleeves, end-of-cut camera, shop hoist hook at 3.31 m or higher (R2-15); foot plates 8 x M8 (a, b) and 12 x M8 bridging (c); homing at full current and a retract current limit (R2-1, R2-16i); load-cell mounting provision under the anchor blocks (Design Note 48; block 56 x 42, carrier 4 x M4); W 82.51 kg (809.41 N). Open at close: R2-5 and R2-13 with Quinn (Step 3; batches 5 and 6 unsent); R2-6a, R2-7a, R2-8, R2-9, R2-16i with Sean (motor model and screw vendor, Step 3); R2-16a to o to the Step 4 list; X2-3 S5 branch at the 1.6 close.
```

4. Open Questions, Q8 row (fragment).
Old:
```
at 0.437 N m or more at W 74.22 kg (0.420 N m at the accepted W)
```
New:
```
at 0.486 N m or more at W 82.51 kg (Design Note 47 addendum 4 (n); 0.437 N m at the STOP S2-A W 74.22 kg)
```
and in the same row, Owner cell:
Old:
```
| Sean, 2.R |
```
New:
```
| Sean (R2-7a model and curve), Step 3 |
```

5. Design Notes 13, insert after the S6-r5 row (l.886).
Insert after:
```
| S6-r5 | 2026-12-02 | STOP M2, Step 1.5: "Accept all five" (Design Note 43): S6-r5 accepted; carried: detail T nut-housing top not drawn, weight, torque and lateral paths without arrows | accepted |
```
New:
```
| S1-r15 | 2026-12-04 | STOP M2-R, Step 2 2.R: "Accept all five (Rec.)" (Design Note 49 (d)) after the short fix pass (a); ring and stabilizer_ring labels null (Design Note 49 addendum, "Drop the 3 labels (Rec.)"); carried: park pin drawn engaged at every pose, strut band 30 mm jog, K8 side predicates, TP2R-19 | accepted (record set with s1_mass_report_r15.json; superseded by r16) |
| S2-r15 | 2026-12-04 | STOP M2-R, Step 2 2.R: "Accept all five (Rec.)" (Design Note 49 (d)); screw_b label null (49 addendum) | accepted (superseded by r16) |
| S3-r13 | 2026-12-04 | STOP M2-R, Step 2 2.R: "Accept all five (Rec.)" (Design Note 49 (d)) | accepted (superseded by r14) |
| S4-r7 | 2026-12-04 | STOP M2-R, Step 2 2.R: "Accept all five (Rec.)" (Design Note 49 (d)) | accepted (superseded by r8) |
| S6-r6 | 2026-12-04 | STOP M2-R, Step 2 2.R: "Accept all five (Rec.)" (Design Note 49 (d)); node-cut struts in the plan inset only ("NOTE, inset only (Rec.)", 49 (c)); M16 joint hardware, member c bolt bound and guard-1 beyond rows not drawn (NOTEs) | accepted (superseded by r7) |
| S1-r16 | 2026-12-05 | STOP M2-L, Step 2 2.L: "Short fix pass (Rec.)" then accept (Design Note 50 (a), addenda 1, 2 (e)): load-cell carriers, seats, fillers, box; anchor block 56 x 42 | accepted (record set with s1_mass_report_r16.json) |
| S2-r16 | 2026-12-05 | STOP M2-L, Step 2 2.L (Design Note 50 (a), (b) "Text route only (Rec.)", addendum 2 (c) "Assembly-order note (Rec.)"): cable as a text route, S2-9 retired | accepted |
| S3-r14 | 2026-12-05 | STOP M2-L, Step 2 2.L (Design Note 50 (a), addenda): anchor stack on the carrier, mount stiffness requirement 5.49e6 N mm/rad on the figure | accepted |
| S4-r8 | 2026-12-05 | Design Note 50 addendum 3, "Re-run S4 as r8 (Rec.)": no spec change, figures pixel-identical to r7, no review round | accepted |
| S6-r7 | 2026-12-05 | STOP M2-L, Step 2 2.L (Design Note 50 (a), addendum 2 (e)): carrier foot clearance to descent arm a 10.14 (z) / 8.96 (plan); S6-VERD to full_only | accepted |
```

6. Design Notes 25, insert after the "Status at the Step 2 open" line (fragment).
Insert after:
```
Design Notes 38 R1, 39 and 43 drawing NOTEs: folded into any 2.R revision of their sketch, else Step 4c. TP-n: every M1.
```
New:
```
Status at the Step 2 close (Manager, 2026-12-05; `research/sean/cr_scratch/step2_manager_close.md` sections 4, 5). T2-a, T2-c, T2-d closed by R2-15f, R2-11, R2-15 (drawn S1 r15, S2 r15, S6 r6); T2-b and LF1.1-11 re-measured for three pads (R2-17a; descent arm a to the carrier foot 10.14 z, 8.96 plan at S6 r7); nut fill over the stabilizer ring not seen at S1 r15; S6 detail T nut-housing top and path arrows carried to Step 4c (R2-17e). Carried: three null labels (Design Note 49 addendum) and the six labels moved in 2.R R2 to the Designer's convention at the next S1 / S2 revision; Topologist K8 side predicates, TP2R-19, S2-11 F11 empty pass, anchor cover screw pattern; Loftsman N5 frame sway, F12 and F13 at zero margin; BUDGET-B4 re-count at the next S1 label move; B16 reason literal 279 and the dead stand-in code (SWE FIX 2) to 1.6 step 0; the strut band jog and node-cut struts with the designed-hanger tube-section harness work. TP-n: every M1.
```

7. Echo Site Registry, Moving mass row (fragment).
Old:
```
Moving mass **W 71.32 kg** (699.70 N at g 9.81; per screw 233.23; accepted records) and
```
New:
```
Moving mass **W 82.51 kg** (809.41 N; S6 r6 and r7 `s6_W` 82.508, s1_mass_report_r16 `load.W_kg` 82.5082, MEASURED; Design Note 47 addendum 4 (n); 2.L adds no W) after **78.88 kg** at 2.R R1d (Design Note 47 addendum 3 (j)); history: **W 71.32 kg** (699.70 N at g 9.81; per screw 233.23; 1.5 accepted records) and
```

8. Echo Site Registry, Footprint row (fragment).
Old:
```
S2 r14 reported (MEASURED): drawn parts x -322.00 to 322.00, y -310.00 to 333.83; parts above the plate x -310.09 to 310.00, y -310.00 to 333.83
```
New:
```
S2 r16 reported (MEASURED): drawn parts x -322.00 to 322.00, y -310.00 to 348.33; parts above the plate x -310.09 to 310.09, y -310.00 to 348.33
```

9. Echo Site Registry, Footprint row (fragment).
Old:
```
S1 unbolted tip force at COM 364 to 582 N over lever 304, 221 to 243 N at the frame top (S1 r14 mass report: load 423, start 444, capture_end 582, park 364 N)
```
New:
```
S1 unbolted tip force at COM 430 to 679 N over lever 304, 256 to 278 N at the frame top (S1 r16 mass report: load 489, start 514, capture_end 679, park 430 N; jig 195.29 kg at load)
```

10. Open Questions, DN23-a row, Owner cell.
Old:
```
| Sean (owns the motors), 2.R |
```
New:
```
| Sean (owns the motors; model and pull-out curve), Step 3 |
```

11. Open Questions, N5 row (fragment).
Old:
```
Accepted provisionally by Sean 2026-12-03 at 1956.38 N at W 74.22 kg with no rating check (Design Note 46 D8, held at the new W by the addendum (b); 1928.02 N at the accepted W; Step 2 R2-13); batch 5 B5-8 asks Quinn to confirm.
```
New:
```
Accepted provisionally by Sean 2026-12-03 (Design Note 46 D8), restated at each W with no rating check: 1956.38 N at 74.22 kg, 1974.37 N at 76.08, 2002.10 N at 78.88, 2037.73 N at W 82.51 kg (Design Note 47 addendum 4 (n); 2037.72 N on S3 r14 and S4 r8 kept_axial, MEASURED; Step 2 R2-13); batch 6 B6-10 (superseding B5-8) asks Quinn to confirm; batches 5 and 6 unsent at the Step 2 close.
```
and in the same row:
Old:
```
| Quinn (confirmation, batch 5 B5-8), Step 3 |
```
New:
```
| Quinn (confirmation, batch 6 B6-10), Step 3 |
```

12. Open Questions, N7 row (two fragments).
Old:
```
azimuths and landing-loop chains at 2.R
```
New:
```
drawn at 2.R (pads at theta 4, 176, 296, S6 landing chains; S1 r15, S2 r15, S6 r6, carried into r16 / r7)
```
Old:
```
S2/S1 draw one descent-stop pad until 2.R | The Designer and The Engineer, 2.R; Quinn consulted (batch 5 B5-2, B5-3) |
```
New:
```
S1, S2 and S6 draw three pads and the park pin since 2.R (accepted S1 r16, S2 r16, S6 r7) | Quinn consulted (batch 6 B6-5, B6-6, superseding B5-2, B5-3; unsent at the Step 2 close), Step 3 |
```

13. Echo Site Registry, Bracket arms row (fragment) and Design Note 48 addendum (fragment).
Old:
```
10.00 clear of bracket_anchor_a |
```
New:
```
10.14 (z) and 8.96 (plan) clear of the load-cell carrier foot a (S6 r7 s6_clearances; bracket_anchor_a retired at 2.L) |
```
Old:
```
anchor_bearing_z, bar 911.00, L_min, L_t and W unchanged; about 2.6 kg fixed mass.
```
New:
```
anchor_bearing_z, bar 911.00, L_min, L_t and W unchanged; fixed mass 4.34 kg (below).
```

14. Echo Site Registry, insert after the Bracket arms row (fragment of that row).
Insert after:
```
| Bracket arms **r 226 to 244** (18 long;
```
(the row this fragment opens)
New:
```
| Load-cell provision **three cells or three fillers 130 x 30 x 22 under the anchors; anchor block 56 x 42 x 30; carrier 4 x M4 x 20; fixed mass 4.34 kg outside W; mount stiffness at least 5.49e6 N mm/rad (estimate 3.02e7 with cells)** (Design Notes 48 addendum, 50 and addenda) | overlay `loadcell.*` (`loadcell.fixed_mass_total`, `loadcell.mount_stiffness_min`, `loadcell.mount_stiffness_est`), `jackscrew.anchor_block_length`, `jackscrew.anchor_block_width` | ASSUMED / DERIVED (Designer 2.L L0, L0b, L2d, L6d); drawn S1 r16, S2 r16, S3 r14, S6 r7; cell selection is the user's |
```

15. Progress Log, insert after the 2.L L0 row (fragment), the missing L0b row.
Insert after:
```
Software Engineer on new controls, fresh M1, STOP M2-L, accept; then P6 Manager close. |
```
New:
```
| 2 | 2026-12-04 | 2.L L0b Designer values (`step2_designer_loadcell_values.md`): load notes corrected for the user's cell selection and the clamped-seat values; with Sean's L0 picks D1 A, D2 B, D3 A, D4 (Design Note 48 addendum). Row added at the Step 2 Manager close (no row at the time). |
```

16. Progress Log, insert after the last Step 2 row (fragment).
Insert after:
```
Next: P6 Manager close of Step 2. |
```
New:
```
| 2 | 2026-12-05 | P6 Manager close (`research/sean/cr_scratch/step2_manager_close.md`): NOT READY, 2 items (E1 decision record rows due 2.R restated to the 2.R and 2.L outcomes, 28 of 51; E2 close edits). DC 9 of 13 met, 4 partly (DC2-5 batch 5 unsent, DC2-6, DC2-10 S2 r16 and S3 r14 pixels after the last independent look, DC2-11). Re-runs: step2_check.py controls Z 8/8, B 25/25; record X2-1, 2, 4, 5, 6 pass, X2-3 deferred; --stale 5 records, 0 differences; S1 r16 20/20, S2 r16 22/22, S3 r14 16/16, S4 r8 14/14, S6 r7 28/28, records equal; --fast x3 wall 177.6 / 178.7 / 180.9 s, 1488.0 / 1511.3 / 1508.1 control-seconds; L9 selection 927 controls Z 216/216, B 706/706, 1286.7 s; committed files unchanged except the accumulator (SHA-256); TMP 2 / 2; C: free 5.48 GB. Gameplan items audited: 96 over 66 returns, 0 missing, 0 duplicate, 19 superseded; status-line misses (header, Steps row 2, ten Design Notes 13 rows, Open Questions, Echo) repaired by the close items. Manufacturability: 21 part or operation lines added by Step 2, four candidates for a simpler build. Accumulator entries for seven personas. Decisions D1 to D6 for Sean. |
```
