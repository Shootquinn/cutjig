# Step 1.6 (c) The Engineer: S5 checks, fixtures, allocation hook, red-first (sean, 2026-12-05, spawn p4)

## Corrections to the brief

1. **The S5-x key branches were already written.** checks_s5.py carried S5-1 to S5-4 at the (c) open: key branches complete, drawn branches failing closed (1.6 (b), step1.6_engineer_spec.md section 3). Run on the pre-change checks_s5.py, every new S5-x B already fires and matches (MEASURED, section 3). So every S5-x B is shown red by branch deletion, one deletion per branch. The ALLOC controls are red on the pre-change check_sketch.py, which has no hook.
2. **S5-1's count branch never fires alone.** A fifth bar of a length must be a bar row whose piece number is above the on-hand qty. That trips the range branch and the pieces-per-entry branch as well as the "bars used" count. The spec's B (sources oh_1540_1 to oh_1540_5 plus bar row oh_1540_5) therefore plants 3 issues, not 1. Each of the three deletions turns the B red (MEASURED).
3. **K4 errors on every S5 run (H-S5-1, still open).** `--baseline s5` matches 11 of 12. The K4 row is "error" where STUB_EXPECT wants red (content) (MEASURED). See section 2 item 4.
4. **Run 1 of `--baseline s5` reads the last full controls record** (wip/fixtures/controls_results.json, 2026-12-02T21:32:49; Z 276/276, B 782/782). It holds no S5-x or ALLOC row. The 16 new controls enter run 1 at the next full run.
5. **The brief's "fast tier" limit.** fast.yaml takes 10 of the 16 new ids. Its rule is one least-time Z and one least-time B per family, and S5-1, S5-2, S5-3, S5-4 and ALLOC are five families.
6. **Accepted s4_checks_r8.json against a fresh s4 --rev 8 run.** They differ in `checks.1.reason` (K2 overlay leaf count) and `files_sha256.proposed_params.yaml` (MEASURED). The cause is the 1.6 (b) `stockmap` overlay append. This pass does not cause it: the pre-change and post-change runs are equal except `timestamp` (section 2). `--stale` reads keys_read and shows 0 differences.

## 1 Checks written

Files (LF, 0 CR; SHA-256 prefix MEASURED):

| File | Lines | SHA-256 | Change |
|---|---|---|---|
| docs/sketches/check_sketch.py | 2264 | f54b720f67f6 (was 245e182a9186) | 51 lines added: `K_SOURCES["ALLOC"]`; `ALLOC_B`; `record_allocation(rec, smod, ctx)`; `alloc_check(spec, rec)`; run_sketch wiring (section 2) |
| docs/sketches/checks_s5.py | 559 | 204c99646221 (was e0c94d689d6d) | `accepted_specs` names each record it resolves in `ctx.certifiers` (record deps); STUB_EXPECT guard adds ALLOC; docstring. S5-1 to S5-4 bodies unchanged |
| docs/sketches/fixtures/s5_fixtures.py | 263 | 45fcfe2fed16 | new: faithful S5 drawing from the keys; 13 S5-x fixtures; 3 ALLOC fixtures |
| docs/sketches/fixtures/manifest.yaml | 1379 | 1456c211197d | 16 entries appended (1149 ids, unique; reason_lint 0 issues) |
| docs/sketches/fixtures/fast.yaml | 292 | 0744a5294b7d | 10 ids appended |
| docs/sketches/s5_spec.yaml | 309 | 16a1b869d6f2 | unchanged (signed at eeeb058) |

Check rules (from the signed spec, s5_checks block):

| ID | Key branch | Drawn branch (fails closed, cause absent, on the stub) |
|---|---|---|
| S5-1 | every bar row resolves to a stock.on_hand entry and a piece from 1 to qty; every on-hand piece has its bar row; distinct bars used per length at most qty | every bar row drawn from x 0 to its length, within 0.05 |
| S5-2 | covers every scope row of the latest accepted S1, S2, S3, S6 specs (24 anchored patterns), every piece of base_frame and top_tie_plate, and every no-row member with its prefix row; covers every R2-4 member of step2_lift_decision.md (the X2-3 regex); no member twice; no member outside scope; the one-tube premise on frame_upper_a/_b/_c (S2 z_rules) | every on_hand member has its segment row drawn |
| S5-3 | per bar, cuts + kerfs at most the length (a whole length takes no kerf); each cut at most its bar; agree premises within 0.05; rip at most profile.height - kerf; bought tube plans against stockmap.tube_length | every segment row at its from and cut; the leftover row at its length |
| S5-4 | bought_table bo_1 to bo_9 against sheet rows 1 to 9: part and stock text equal; qty = count of allocation entries naming the row; size and stock numbers within half a unit of the printed last digit | one inset text per bought_table entry |

Fixture drawing (s5_fixtures.draw_s5, DECLARED as the stand-in for the 1.6 (d) script):
- Axes `main` holds the 17 bars at pitch `stockmap` bar_pitch (90, DERIVED), the 9 segments, the leftover, the rip offcut, the kerf callout and the `oh_728_1:ticks` sub-artist.
- Axes `bought_table` holds 18 texts with gid `note:bought_table:<id>`.

Live Z values (MEASURED, live-code run):
- S5-1: 7 of 17 on-hand bars assigned.
- S5-2: 65 scope rows map to 76 allocation entries; the one-tube premise holds on 3 columns.
- S5-3: 728 #1 leaves 665.0.
- S5-4: rows 1 to 9 equal the sheet.

## 2 Allocation hook

**Interface (one, as named in step1.6_engineer_spec.md section 3):** `checks_s5.allocation(ctx)` returns a list of dicts {member, class, stock, source, cut_mm, qty, rows, table, flag, hold_line, specs, source_length_mm, rip_mm, agree_mm, size_mm}.

**Writer.** `check_sketch.record_allocation(rec, smod, ctx)` sets `rec["allocation"]` when the checks module defines `allocation`, unless `ALLOC_B` is set. `run_sketch` calls it on a hook dict after RPT, then copies the field to the record as top-level `allocation`. It runs only when the checks module defines `allocation` or the spec declares an `allocation` block, so S1, S2, S3, S4 and S6 are untouched.

**Judge.** `check_sketch.alloc_check(spec, rec)` is check ALLOC, a guard on the S5 stub. It requires an allocation list, member and stock on every entry, every spec member present, no member outside the spec, and no member twice.

**Evidence (MEASURED):**
1. `check_sketch.py s5 --rev 0` wrote docs/sketches/wip/s5_checks_r0.json with `allocation`: 76 entries. rail_c (bought_component, cut_mm 851.4), carriage_c ("bought HGH15CA") and ring_ear_c ("ring body (upper assembly), outside the stock map") are among them. ALLOC passes.
2. step2_check.x2_3 (unedited, fe3cfc79) was run in-process on that record, held as accepted in memory only (scratch p4/x23_live.py):

   | Record | X2-3 result |
   |---|---|
   | as written by the hook | pass, branches s6 pass, s5 pass |
   | `allocation` removed | fail, s5_format: "s5_checks_r0.json carries no allocation list ..." |
   | carriage_c dropped | fail, absent_s5: "R2-4 member carriage_c is not allocated in s5_checks_r0.json" |

3. **Every other sketch's record is unchanged.** `s4 --rev 8` was run on the pre-change and the post-change code into scratch wip folders (p4/s4pre, p4/s4post). The two s4_checks_r8.json files differ in `timestamp` only. Field set: accepted, checks, deps, files_sha256, frame, keys_read, reported, reported_drawn, reported_items, rev, script, sketch, spec, spec_status, timestamp. No `allocation` field and no ALLOC row.
4. **Record deps.** S5-2 now names the accepted records it resolves as certifiers. The r0 record carries `deps.certifiers` s1_checks_r16.json, s2_checks_r16.json, s3_checks_r14.json and s6_checks_r7.json with SHA-256, and `deps.spec_read` s1, s2, s3 and s6_spec.yaml. `stale_deps` therefore reports an S5 record when any of those records is superseded or edited. Once S5 is accepted, every later S1, S2, S3 or S6 acceptance makes it stale until it is re-run.

**Harness items carried from P2 and PF.** None is resolved here except the accepted-record part of item 3. Each is listed for The Software Engineer's P5 ruling.

| Item | Status | Recommendation |
|---|---|---|
| H-S5-1 (a) `check_stack.eval_expr` string subscripts | open; K4 errors on every S5 run ("unsupported expression node Constant in \"stock.on_hand[0]['length']\"") | Accept `ast.Subscript` with a str Constant on a mapping value in eval_expr. The change is additive: the node raises today. Z: K4 on a label `stock.on_hand[0]['length']` printing 1540. B: the same label printing 1504. check_stack.py is read by every control, so the selected re-run is the full set: a run of record at P5. |
| H-S5-1 (b) `sketch_common.label_text` KeyError on an `expr` label with no `key` | open; 25 S5 rows; blocks the 1.6 (d) script | Compose expr labels through `label_value` (as K4 does). Z: label text of `rip_oh_728_1` "rip offcut, scrap, height 27 (mm)". B: an expr label with no key raises today. The function feeds every drawing script, so the same full-set run applies. |
| H-S5-2 table Axes (FIGURE_LAYOUTS["s5"], K3 on `table: true`) | open | A rectangle for `bought_table` left of or below the bars, plus a K3 ruling that a `table: true` Axes is judged for title and declared id only. K3 passed on the stub's empty inset (MEASURED). |
| Record deps, files outside docs/sketches (block-out sheet, step2_lift_decision.md) | accepted records and specs: done (item 4 above). Sheet and Step 2 record: open | `record_deps` keeps only the file name for a path outside docs/sketches. Add a `files_read` field {path relative to the project root, sha256}, filled from `ctx.files_read`, and check it in `stale_deps`, with a DEPS Z and B. S5-2 and S5-4 then add the two files. DEPS controls only. |
| keys_read scope (60 keys incl. drill-stack) | open; r0 record keys_read 60 (MEASURED) | Skip the `evaluate_spec` stack and `check_stack.reported` reads for a spec with no pose (view `stock`), with a KRS Z and B. Keep the global_vars reads behind the rail `from_row`: rail length depends on park_tip. Until then, an S5 record goes stale on a drill-stack key change, and `write_summary` prints drill-stack lines in the S5 summary. |

## 3 Control table

Planted counts and reasons are from manifest.yaml. "Red on pre-change code" is from p4/rf.py: (1) the pre-change checks_s5.py from p4/pre, and check_sketch.py without the hook functions, which equals p4/pre/check_sketch.py for these fixtures; (2) one branch deleted per row. Result columns: the `--only` run, then the `--fast` run.

| ID | Planted | Reason substrings | Red on pre-change code | Result |
|---|---|---|---|---|
| S5-1-Z | 0 | | n/a (pre-change: clean) | clean / clean |
| S5-1-B1 | 3 | "bar row oh_1540_5: entry 0 piece 5 outside stock.on_hand"; "bar rows carry pieces [1, 2, 3, 4, 5]"; "5 bars used, 4 on hand" | pre-change: fires, match (key branch since (b)). Deleted range branch: 2 issues, red. Deleted pieces branch: 2, red. Deleted count branch: 2, red | fires 3 / fires 3 |
| S5-1-B2 | 1 | "oh_644_1: drawn x" | pre-change: fires. Deleted drawn length branch: clean, red | fires 1 / not in fast |
| S5-2-Z | 0 | (reads_live) | n/a | clean / clean |
| S5-2-B1 | 1 | "bracket_guide_c (s2, s3, s6) maps to no allocation entry" | pre-change: fires. Deleted scope-row branch: clean, red | fires 1 / fires 1 |
| S5-2-B2 | 1 | "Step 2 record member rail_d (R2-4) is not allocated" | pre-change: fires. Deleted Step 2 branch: clean, red | fires 1 / not in fast |
| S5-2-B3 | 1 | "one-tube premise frame_upper_a: rows sum"; "!= stockmap.column_length + stockmap.kerf" | pre-change: fires. Deleted sum branch: clean, red | fires 1 / not in fast |
| S5-3-Z | 0 | | n/a | clean / clean |
| S5-3-B1 | 2 | "plant_1000: cut"; "from oh_980_1 length"; "oh_980_1: cuts"; "kerfs exceed" | pre-change: fires. Deleted cut > bar branch: 1 issue, red. Deleted cuts + kerfs branch: 1, red | fires 2 / fires 2 |
| S5-3-B2 | 1 | "seg_bracket_guide_b: drawn" | pre-change: fires. Deleted segment drawn branch: clean, red | fires 1 / not in fast |
| S5-4-Z | 0 | | n/a | clean / clean |
| S5-4-B1 | 1 | "row 1 size: sheet 1975.40" (1975.40: plant); "vs stockmap.column_length" | pre-change: fires. Deleted size branch: clean, red | fires 1 / fires 1 |
| S5-4-B2 | 1 | "bought_table row hld_l34 not drawn" | pre-change: fires. Deleted table-row branch: clean, red | fires 1 / not in fast |
| ALLOC-Z | 0 | | pre-change: error (no hook), red | clean / clean |
| ALLOC-B1 | 1 | "s5_checks_r0.json carries no allocation list" | pre-change: error, red. Deleted no-list branch: clean, red | fires 1 / fires 1 |
| ALLOC-B2 | 1 | "spec allocation member bracket_guide_c absent from the s5_checks_r0.json allocation" | pre-change: error, red. Deleted absent branch: clean, red | fires 1 / not in fast |

New controls: 16 (5 Z, 11 B). On the live code all 16 match. Every B is red on the pre-change code or by deletion: 11 of 11 by deletion, plus 3 ALLOC controls red by error on the pre-change code. Every S5-x Z is green on the pre-change checks_s5.py, so no check went green on the stub-free fixture without its branch.

One harness finding on the first `--only` run: ALLOC-B1 came back clean. The fixture set `ALLOC_B` on a `check_sketch` entry in `sys.modules` that was not the module object the worker's hook reads. The fixture now sets the flag in `record_allocation.__globals__` and resolves `check_sketch` by its live file path. Re-run: ALLOC-B1 fires, and so does the full selection.

## 4 s5 r0 reds by cause

`check_sketch.py s5 --rev 0` wrote docs/sketches/wip/s5_checks_r0.json and s5_summary_r0.md at 2026-12-05T04:39:24 (18 s wall, MEASURED).

| Check | Result | Cause | Note |
|---|---|---|---|
| K1, K2, K3, X1 | pass | guard | as P2 and PF |
| ALLOC | pass | guard | 76 entries, one per spec member |
| K4 | error | H-S5-1 | "unsupported expression node Constant in \"stock.on_hand[0]['length']\"" (STUB_EXPECT red content: baseline mismatch) |
| K9 | fail | content | 28 spec rows with no patch |
| S5-1 | fail | absent | "oh_1540_2 not drawn" (key branch passes) |
| S5-2 | fail | absent | "seg_base_frame_rail_1 not drawn" (key branch passes) |
| S5-3 | fail | absent | "seg_base_frame_rail_1 not drawn" (key branch passes) |
| S5-4 | fail | absent | "bought_table inset holds no table row" (key branch passes) |
| RPT | fail | absent | s5_drawn_bars has no value (needs drawing) |

`--baseline s5` wrote wip/baseline_red.json. Run 2 matched 11 of 12; the mismatch is K4. Run 1 is the 2026-12-02 full record, with 0 mismatches.

## 5 X2-3 controls

`research/sean/cr_scratch/step2_check.py --controls`, unedited. SHA-256 fe3cfc79bbf33e0d... before and after (MEASURED). rc 0, 164 s wall; Z 8/8 clean, B 25/25 fired.

| Control | Result | Reason |
|---|---|---|
| X2-3-Z1 | MATCH, deferred | "S5 branch deferred to 1.6 close" (no accepted S5 record) |
| X2-3-Z2 | MATCH, pass | clean (fixture S5 record with the R2-4 members) |
| X2-3-B2 | MATCH, absent_s5 1 | "R2-4 member ring_ear_c is not allocated in s5_checks_r1.json" |
| X2-3-B5 | MATCH, s5_format 1 | "s5_checks_r1.json carries no allocation list (Step 2 interface ASSUMED: allocation [{member, stock}])" |

These controls write their own S5 record fixture (`write_s5`). The live hook output is judged by X2-3 in section 2: pass, plus fails on removal and on a drop.

## 6 Runs with selection and times

TMP (D:\Unleashed Robotics\_scratch\cutjig\tmp) entries: 2 before (mpl, system-commandline-sentinel-files). 16 directories were left by my in-process scratch runs (try.py, rf.py: `s5_2_b2_*`, `s5_4_b1_*`) and deleted. 2 after. Under the harness, S5-2-B2 and S5-4-B1 each leave 1 temp entry, which the runner removes, as the DEPS family does. No .pyc was written under docs/sketches.

**Selection, controls:**
- the new families S5-1, S5-2, S5-3, S5-4 and ALLOC (16);
- the DEPS family (check DEPS, 24 controls incl. CERT-B), because run_sketch is the code DEPS-Z2, Z4, Z5 and CERT-B run through, and S5-2 now writes certifiers;
- no K family: no K code was edited.

| Run | Result | Time (MEASURED) |
|---|---|---|
| pre-change `s5 --rev 0`, scratch p4/s5pre | as P2 and PF; no ALLOC row | 17.8 s |
| pre-change `s4 --rev 8`, scratch p4/s4pre | 14 checks as accepted r8 | 62.1 s |
| p4/rf.py: pre-change code, branch deletion, live code | 13 S5-x pre-change match; 3 ALLOC error; 14 deletions red; 16 live match | about 40 s |
| `--controls --only "S5-*,ALLOC*,DEPS"` (40 controls), first run | Z 12/12, B 27/28 (ALLOC-B1, section 3), sibling_lint 0 over 284 pairs | wall 144.5 s, 410.4 control-s |
| same, after the fixture fix | Z 12/12, B 28/28, rc 0, sibling_lint 0 over 284 pairs; wip/fixtures/controls_results_partial_20261205T093313Z_11500_c74dc3.json | wall 143.4 s, 408.0 control-s |
| `--controls --fast` (252 controls) | Z 122/122, B 126/126, smoke 4/4, rc 0, FAST-Z clean; sibling_lint 0 over 796 pairs (5 same_firing pairs untested); wip/fixtures/controls_results_partial_20261205T093602Z_10384_a216af.json | wall 167.1 s against 180; 1431.9 control-s against 1660 |
| `s5 --rev 0` (docs/sketches/wip) | section 4 | 18 s |
| post-change `s4 --rev 8`, scratch p4/s4post | equal to pre except timestamp | about 60 s |
| `--baseline s5` | run 2 11/12 (K4) | under 10 s |
| `--stale` | 5 records, 0 differences; deps 5, 0 exempt, 0 differences; X1 pass, 137 rows | 20 s |
| step2_check.py --controls | section 5 | 164 s |

New-control times in the `--fast` run (control-s, MEASURED):

| Family | Z | B |
|---|---|---|
| S5-1 | S5-1-Z 1.1 | S5-1-B1 6.9 |
| S5-2 | S5-2-Z 11.2 | S5-2-B1 15.3 |
| S5-3 | S5-3-Z 0.3 | S5-3-B1 0.3 |
| S5-4 | S5-4-Z 0.2 | S5-4-B1 0.2 |
| ALLOC | ALLOC-Z 0.1 | ALLOC-B1 0.05 |

S5-2 globs and reads all 25 s1/s2/s3/s6 record files to find the accepted ones. Hence reads_live, and the 25 names in `live_reads`.

**Harness fingerprint.** check_sketch.py, checks_s5.py, manifest.yaml, fast.yaml and fixtures/s5_fixtures.py changed. The committed controls_results.json is no longer current for these files, so the next run of record is the full set (orchestrator).

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open3\p4\. It holds pre/ (pre-change copies), rf.py, rf.log, rf/ (deleted-branch modules), entries.yaml, try.py, x23_live.py, only.txt, fast.txt, baseline.txt, stale.txt, x2.txt, s5r0.txt, s4pre/, s4post/ and s5pre/.

## 7 Gameplan lines to change

1. Detail 1.6 check table, row S5-1 (l.437).
Old:
```
| S5-1 | Per stock length, assigned pieces at most the on-hand quantity | Base allocation only | One 1540 assigned five times | `stock.on_hand` DECLARED |
```
New:
```
| S5-1 | Per stock length, assigned pieces at most the on-hand quantity (distinct bars used per stock.on_hand entry at most qty; every bar row resolves to an entry and a piece 1 to qty); drawn: every bar at its length | S5-1-Z: signed spec, 7 of 17 bars assigned (fixtures/s5_fixtures.py, 1.6 (c)) | S5-1-B1: one 1540 assigned five times (sources oh_1540_1 to _5 and bar row oh_1540_5; 3 issues); S5-1-B2: bar oh_644_1 drawn 10 short | `stock.on_hand` DECLARED |
```

2. Detail 1.6 check table, row S5-2 (l.438).
Old:
```
| S5-2 | Every frame member in the accepted S1, S2, S3 and S6 specs and the Step 2 record maps to a stock length or to the extra-cut table | Fixture from the specs | One member unmapped | specs |
```
New:
```
| S5-2 | Every member in scope of the accepted S1, S2, S3 and S6 specs (latest accepted record's spec) and the Step 2 record maps to a stock length, a bought line, a held row or the extra-cut table; one-tube premise on the three columns; drawn: every on_hand member's segment | S5-2-Z: live accepted specs and R2-4 (reads_live), 65 scope rows to 76 entries | S5-2-B1: spec row bracket_guide_c unmapped; S5-2-B2: Step 2 record member rail_d unmapped; S5-2-B3: frame_upper_a premise length one kerf over its rows | specs; step2_lift_decision.md R2-4 |
```

3. Detail 1.6 check table, row S5-3 (l.439).
Old:
```
| S5-3 | Each member's cut length at most its source length | Fixture from the specs | A 1000 mm member from a 980 | `stock.on_hand` DECLARED |
```
New:
```
| S5-3 | Each member's cut length at most its source length, kerf included (`stockmap.kerf` ASSUMED; a whole length takes no kerf); agree premises; rip; bought tube plans; drawn: segments and leftover at their lengths | S5-3-Z: signed spec, 728 #1 leaves 665.0 | S5-3-B1: a 1000 mm member from a 980 (2 issues); S5-3-B2: seg_bracket_guide_b drawn 5 long | `stock.on_hand` DECLARED; `stockmap.kerf` ASSUMED |
```

4. Detail 1.6 check table, row S5-4 (l.440).
Old:
```
| S5-4 | Each raw-stock row of the bought table equals the block-out cut list rows 1 to 9 (part, quantity, stock, finished size within print rounding), sizes evaluated from the keys | The issued sheet `docs/blockout/blockout_2026-12-04.md` | Column a at 1975.40 | block-out sheet; overlay keys |
```
New:
```
| S5-4 | Each raw-stock row of the bought table equals the block-out cut list rows 1 to 9 (part, quantity, stock, finished size within print rounding), sizes evaluated from the keys; drawn: every bought_table row in the inset | S5-4-Z: the issued sheet `docs/blockout/blockout_2026-12-04.md` | S5-4-B1: column a at 1975.40 (sheet copy); S5-4-B2: table row hld_l34 not written | block-out sheet; overlay keys |
```

5. Detail 1.6 check table: insert the ALLOC row after the S5-4 row (l.440).
Insert after:
```
| S5-4 | Each raw-stock row of the bought table equals the block-out cut list rows 1 to 9
```
New:
```
| ALLOC | The record of a sketch whose spec declares an allocation block carries `allocation`, one {member, stock, ...} entry per spec member, none missing, none extra, none twice (check_sketch.alloc_check; guard on the S5 stub) | ALLOC-Z: live spec through check_sketch.record_allocation, 76 entries | ALLOC-B1: hook call deleted (ALLOC_B), record without allocation; ALLOC-B2: bracket_guide_c dropped from the hook list | STOP S5-0 item 4 (Design Note 53 (4)) |
```

6. Detail 1.6, Record interface line (l.433), fragment. Supersedes step1.6_engineer_spec.md item 2.
Old:
```
written by the record writer from `checks_s5.py` (hook added at 1.6 (c) with its own Z and B)
```
New:
```
written by `check_sketch.record_allocation` from `checks_s5.allocation(ctx)` (one dict per spec allocation entry {member, class, stock, source, cut_mm, qty, rows, table, flag, hold_line, specs, source_length_mm, rip_mm, agree_mm, size_mm}; only when the checks module defines allocation(), so S1 to S4 and S6 records are unchanged; judged by ALLOC, controls ALLOC-Z, B1, B2 at 1.6 (c), research/sean/cr_scratch/step1.6_engineer_redfirst.md); S5-2 names the accepted S1, S2, S3, S6 records it reads in deps.certifiers; the block-out sheet and step2_lift_decision.md wait on a `files_read` deps field (P5)
```

7. Detail 1.6, row 1.6 (S5) of the step table (l.129), fragment.
Old:
```
checks K1 to K4, K9, S5-1 to S5-3 (S5-4 if ruled at STOP S5-0), allocation record field,
```
New:
```
checks K1 to K4, K9, S5-1 to S5-4 (S5-4 ruled at STOP S5-0, Design Note 53 (3)), allocation record field (ALLOC),
```
