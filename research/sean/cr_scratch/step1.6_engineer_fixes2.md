# Step 1.6 (c) The Engineer: fix pass on the Software Engineer check (sean, 2026-12-05, spawn pf2)

## Corrections to the brief

1. **FIX 3 needs one more harness function.** As written, edit (a) moves ALLOC onto the record in run_sketch, but ALLOC-Z, B1 and B2 still judge a dict the fixture builds. Deleting the record copy line in run_sketch would leave all three green. The copy now lives in `check_sketch.attach_allocation(rec, hook)`, used by both run_sketch and the ALLOC fixtures. Deleting its copy line turns ALLOC-Z and ALLOC-B2 red (MEASURED), and so does the S5 stub run (ALLOC guard fail, MEASURED).
2. **H-S5-2 also needs a stub edit.** With FIGURE_LAYOUTS["s5"] in place, the stub still drew the table at INSET_RECT, because it called setup_figure without a layout. That is over the bars, so the new K3 overlap branch would fail the K3 guard. stubs/s5_stub.py now passes `layout=spec["sketch"]` (1 line).
3. **FIX 2 red on the pre-change code is an error.** Run on the live spec, which carries the new `<var>_from` form, the pre-change checks_s5.py raises StopIteration on S5-2-B4 to B7. Every FIX 1 B is red by deleting each branch it covers (section 1). FIX 2 itself is shown by the seventh-hanger dry run: pre-change pass, post-change fail 1.
4. **Two s5_spec.yaml changes go to the Designer for re-sign:** FIX 2 (`no_row_members`) and FIX 5 (`callout_kerf` `leaders_to`). The header comment and `status` changed as text only. No accepted record reads s5_spec.yaml; `--stale` shows 0 differences.
5. **The FIGURE_LAYOUTS["s5"] rectangles are working values (ASSUMED).** main (0.05, 0.42, 0.92, 0.52) and bought_table (0.05, 0.03, 0.92, 0.33): bars across the top, table full width below. The ruling assigns rectangles to the Designer; they go there with the re-sign.

## FIX table

Files changed (LF, 0 CR; SHA-256 prefix before and after, MEASURED):
- check_sketch.py: f54b720f67f6 to 6e8e149c9b0f
- checks_s5.py: 204c99646221 to ecb09aef51bf
- check_stack.py: 99175f1e4777 to 029f6b0f1247
- sketch_common.py: d442aded84fd to a30b681b5e4a
- s5_spec.yaml: 16a1b869d6f2 to 9b97f75371d9
- stubs/s5_stub.py: 867202530639 to 63ff192cd0cd
- fixtures/s5_fixtures.py: 45fcfe2fed16 to 4eef431c1564
- fixtures/manifest.yaml: 1456c211197d to 1f54911e40f2 (1162 ids, unique; reason_lint 0)
- fixtures/fast.yaml: unchanged

| FIX | Dry run (predicate that judges it) | Change | Evidence (MEASURED; scratch pf2/rf2.log unless named) | Status |
|---|---|---|---|---|
| 1: 19 branches without a B | Each B on live code, then once per covered branch deleted (rf2.py section 2) | 9 Bs in s5_fixtures.py and manifest.yaml: S5-1-B3 (U1), S5-2-B4 (U2, U6), S5-2-B5 (U3, U5), S5-2-B6 (U8), S5-2-B7 (U9), S5-3-B3 (U10, U11, U12), S5-3-B4 (U13; `left_dx` plant in draw_s5), S5-4-B3 (U15 to U18), ALLOC-B3 (U19). S5-2 entries carry reads_live. None in fast.yaml. U4 is removed by FIX 2; U20 and U21 are cut by FIX 3 (b) | Live: 9/9 match. Planted 1, 2, 2, 1, 1, 3, 1, 5, 2. Deletions: 16 of 16 red. Each multi-plant B drops one issue per deleted branch, and each single-plant B goes clean | closed |
| 2: copied row ids in no_row_members | S5-2 on an accepted S6 copy with a seventh hanger row hanger_90_99 plus its allocation entry (rf2.py section 3) | s5_spec.yaml: `{member: "{k}/bracket", k_from: "^home_switch_[a-z]$", spec: s3}` and `{member: "{h}/end_fittings", h_from: "^hanger_\\d+_\\d+$", spec: s6}`. checks_s5.s5_2 derives the values from the accepted spec rows; the prefix-row branch (U4) is deleted | Pre-change: pass, "66 scope rows ... 77 allocation entries". Post-change: fail 1, "no-row member hanger_90_99/end_fittings maps to no allocation entry". Live Z: pass, 65 scope rows to 76 entries (unchanged). S5-2-B5 covers U5 | closed; spec field to the Designer |
| 3 (a): ALLOC judges the hook dict | run_sketch s5 r0 in-process with the copy deleted (pf2/run/) | run_sketch: ALLOC is appended after the record is built, judged on `rec`, with z_result, b_result and source; the hook block keeps the error row. New `attach_allocation(rec, hook)` is the one copy site for run_sketch and the ALLOC fixtures (correction 1) | Copy deleted, run_sketch: record without `allocation`; ALLOC fail, "s5_checks_r0.json carries no allocation list (spec allocation block, 76 entries)". Copy deleted, controls: ALLOC-Z fires (red), ALLOC-B2 wrong reason (red). Live: ALLOC pass, 76 entries | closed |
| 3 (b): two ceremony branches | none (deletion) | alloc_check: the "is not a spec allocation member" and "listed {n} times" branches are deleted. Kept: no list (B1), entry lacks member or stock (B3), member absent (B2) | ALLOC-Z, B1, B2, B3 match | closed |
| 4: H-S5-1 (a), (b), (c) | K4 on the stub; K4-S5-Z and B, a draw_s5 figure with `labels=True` | check_stack.eval_expr reads str-Constant subscripts. sketch_common.label_text: `v` read only when `key` is set. checks_s5._ev is now `float(check_stack.eval_expr(...))` behind its guards, with `_SUBS` deleted. Docstring and spec header form (1) updated. New controls K4-S5-Z and K4-S5-B (check K4) | Pre-change: K4-S5-Z and B both error, "KeyError: 'key'" (red). Live: K4-S5-Z clean, "27 label(s) carry their key value ..."; K4-S5-B fires 1, "label '30-6060 #1, unused 1504 (mm)' number differs from expr stock.on_hand[0]['length'] = 1540". Stub K4: fail, cause content, 28 ("no annotation label:oh_1540_1 ..."), as STUB_EXPECT wants | closed |
| 5: callout_kerf leaders_to | K4 on the labelled fixture, three forms (pf2/fix5.py) | s5_spec.yaml callout_kerf: `leaders_to: [oh_728_1]` | No leaders_to (signed form): fail 1, "own leader (18.00, -750.00) to (21.00, -720.00) has no end on the ink of a leaders_to row". [oh_728_1]: pass. [seg_bracket_guide_a]: fail 1 | closed; spec field to the Designer |
| H-S5-2 table Axes | K3 on draw_s5 at the s5 layout and at INSET_RECT | sketch_common: FIGURE_LAYOUTS["s5"] (correction 5); `table_axes(ctx)` and `table_axes_issues` judge a `table: true` inset for title view, Axes id and no overlap with the main Axes; the rest of K3 is skipped for it. `K3_TABLE_OFF` is the deletion form. draw_s5 draws the table as a table (axis off, no grids, no labels, auto aspect). Stub passes its layout (correction 2). New controls K3-T-Z and K3-T-B (check K3) | Pre-change: K3-T-Z fires (table judged as a drawing Axes, red); K3-T-B fires 5 issues, not 1 (red). Rule deleted: K3-T-Z fires (red). Overlap branch deleted: K3-T-B clean (red). Live: K3-T-Z clean; K3-T-B fires 1, "table Axes bought_table overlaps the main Axes". Stub K3 guard: pass, "[bought_table] ... table Axes bought_table, title with view stock, Axes id, clear of the main Axes" | closed; rectangles to the Designer |
| Fixture temp folders | s5_2_b2, s5_4_b1 and s5_4_b3 run in-process 29 times outside the runner (pf2/try.py, rf2.py) | `_own_dir(owner, prefix)`: mkdtemp plus `weakref.finalize(ctx, shutil.rmtree, ...)`. The folder goes when the context is released, inside or outside the runner | TMP: 2 entries before and after every in-process run (mpl, system-commandline-sentinel-files) | closed |

**New Bs shown red:**
- 9 FIX 1 Bs, by deletion: 16 of 16.
- K4-S5-B (pre-change error) and K3-T-B (pre-change: 5 issues, not 1; overlap deleted: clean).
- New Zs: K4-S5-Z (pre-change error) and K3-T-Z (rule deleted: fires).
- ALLOC-Z and ALLOC-B2 go red on the FIX 3 copy deletion.

**Unchanged records:**
- A fresh `s4 --rev 8` record equals the P4 post-change record except `timestamp` (MEASURED).
- No accepted spec holds a `table: true` inset, a string subscript, or an expr label with no key. The K3 and K4 edits change no other sketch's result: the K3 family is 9/9 in the selected run, and `--fast` is green.

Designer re-sign list (s5_spec.yaml at 9b97f75371d9):
1. S5-2 `no_row_members` (l.207 to 209), FIX 2.
2. `callout_kerf` `leaders_to: [oh_728_1]` (l.308), FIX 5.
3. FIGURE_LAYOUTS["s5"] rectangles in sketch_common.py (ASSUMED).

## Runs

TMP (D:\Unleashed Robotics\_scratch\cutjig\tmp): 2 entries before, 2 after. No .pyc under docs/sketches.

**Controls selection:**
- the S5-x and ALLOC families (checks_s5.py, alloc_check, attach_allocation, fixtures);
- DEPS (run_sketch);
- K3 (k3 and FIGURE_LAYOUTS);
- K4-S5-* (label_text, eval_expr).

The other K4 controls were not run, per the Software Engineer ruling (section 5): the edits only replace a raise. sibling_lint over the manifest, against the last full results plus this partial: 0 issues over 38396 pairs (MEASURED).

| Run | Result | Time (MEASURED) |
|---|---|---|
| pf2/rf2.py: pre-change; 19 deletions plus the K3 rule flag; FIX 2 dry run; live, all 29 S5/ALLOC and 4 harness controls | section above; live 33/33 match | about 60 s |
| pf2/fix5.py: K4 on the callout_kerf forms | fail 1, pass, fail 1 | under 15 s |
| run_sketch s5 r0 in-process with attach_allocation deleted (pf2/run) | ALLOC fail, no `allocation` field | 19 s |
| `--controls --only "S5-*,ALLOC*,DEPS,K3,K4-S5*"` (68) | Z 18/18, B 50/50, rc 0, sibling_lint 0 over 578 pairs; wip/fixtures/controls_results_partial_20261205T101403Z_8344_65ce91.json | wall 147.9 s, 572.8 control-s |
| `--controls --fast` (252) | Z 122/122, B 126/126, smoke 4/4, rc 0; sibling_lint 0 over 808 pairs; wip/fixtures/controls_results_partial_20261205T101705Z_12860_b9a6a8.json | wall 170.3 s against 180; 1427.9 control-s against 1660 |
| `s5 --rev 0` (docs/sketches/wip) | K1, K2, K3, X1, ALLOC pass (guard); K4 fail, content (28); K9 fail, content (28); S5-1 to S5-4 absent; RPT absent; 76 allocation entries; certifiers s1 r16, s2 r16, s3 r14, s6 r7 | 19 s |
| `--baseline s5` | run 2 12/12 (was 11/12) | under 10 s |
| `s4 --rev 8`, scratch pf2/s4post | equal to the P4 post-change record except timestamp | about 60 s |
| `--stale` | 5 records, 0 differences; deps 5, 0 exempt, 0 differences; X1 pass, 137 rows | about 20 s |

**Harness fingerprint.** check_stack.py, sketch_common.py, check_sketch.py, checks_s5.py, stubs/s5_stub.py, manifest.yaml and fixtures/s5_fixtures.py changed. The next run of record is the full set (orchestrator).

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open3\pf2\. It holds pre/ (pre-change copies), entries.yaml, try.py, rf2.py, rf2.log, rf/, fix5.py, run/, s4post/, only.txt, fast.txt, s5r0.txt, baseline.txt and stale.txt.

## Gameplan lines to change

Items 1 to 6 of step1.6_software_engineer_redfirst_check.md describe the state after this pass, and they supersede step1.6_engineer_redfirst.md items 1 to 6.

1. Detail 1.6: insert the harness line after the Record interface line (l.433). Supersedes step1.6_software_engineer_redfirst_check.md item 7.
Insert after:
```
X2-3 fails on a record without it and on a missing `rail_c`, `carriage_c` or `ring_ear_c`.
```
New:
```
Harness at 1.6 (c) (Software Engineer rulings, research/sean/cr_scratch/step1.6_software_engineer_redfirst_check.md section 5; applied in research/sean/cr_scratch/step1.6_engineer_fixes2.md): H-S5-1 `check_stack.eval_expr` string subscripts and `sketch_common.label_text` expr labels with no key (K4-S5-Z, K4-S5-B); callout_kerf `leaders_to: [oh_728_1]` (Designer re-sign due); H-S5-2 FIGURE_LAYOUTS s5 (bars across the top, table full width below; rectangles ASSUMED, to the Designer) and K3 on a `table: true` Axes (title, Axes id, rectangle clear of the main Axes; K3-T-Z, K3-T-B). keys_read scope (drill-stack keys in the S5 record) and record `files_read`: to the Step 4c sketch pass (Design Note 53 (5)).
```
