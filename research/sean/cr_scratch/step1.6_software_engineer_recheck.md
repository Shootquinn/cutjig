# Step 1.6 (c) The Software Engineer: raiser re-check of the Engineer's PF2 fix pass (sean, 2026-12-05, spawn p5, PR2)

Re-checked: research/sean/cr_scratch/step1.6_engineer_fixes2.md (commit 7cc1821) against my FIX 1 to 5 and the H-S5-2 ruling (research/sean/cr_scratch/step1.6_software_engineer_redfirst_check.md).

Diffs are against the PF2 pre-change copies (D:\Unleashed Robotics\_scratch\cutjig\open3\pf2\pre\). Those copies carry the SHA-256 prefixes I checked at P5: check_sketch.py f54b720f67f6, checks_s5.py 204c99646221, check_stack.py 99175f1e4777, sketch_common.py d442aded84fd, s5_spec.yaml 16a1b869d6f2, s5_stub.py 867202530639, s5_fixtures.py 45fcfe2fed16, manifest.yaml 1456c211197d (MEASURED). The live files match PF2's "after" column (MEASURED).

## Corrections to the brief

1. **attach_allocation is part of FIX 3, not a separate change.** It is the single place where the record gets its allocation list, used by both run_sketch and the ALLOC fixtures. My FIX 3 edit left the fixtures judging a dict they built themselves, so the gap closes only with this function (PF2 correction 1, confirmed in section 2).
2. **The check_stack.py and sketch_common.py edits match the ruled text, plus one addition.** check_stack.py has 2 added lines. sketch_common.py has 1 changed line in label_text, the FIGURE_LAYOUTS["s5"] entry, and table_axes, table_axes_issues and K3_TABLE_OFF (31 lines) with 5 lines of K3 wiring. The addition beyond the ruled text is K3_TABLE_OFF, the deletion switch used to show K3-T-Z red (MEASURED, diff).

## 1 Status per item

| Item | Status | Measurement (MEASURED unless tagged) |
|---|---|---|
| FIX 1: 19 branches without a B | **CLOSED** | All 9 new Bs match on live code, with planted counts 1, 2, 2, 1, 1, 3, 1, 5, 2 (p5/re/chk.py). PF2 rf2.log shows 16 of 16 branch deletions red. Of the original 19, FIX 2 removes U4 and FIX 3 (b) cuts U20 and U21; the 9 Bs cover the other 16. S5-2-B4 to B7 carry reads_live. None was added to fast.yaml |
| FIX 2: copied row ids in no_row_members | **CLOSED** | The spec now uses `k_from` / `h_from`, and checks_s5.s5_2 derives the members from the accepted spec rows. The prefix-row branch is gone; "prefix row" survives only in a comment on l.286. An S6 copy with a seventh hanger now fails 1: "no-row member hanger_90_99/end_fittings maps to no allocation entry". S5-2-Z passes with 65 scope rows to 76 entries. Designer re-sign due (spec field) |
| FIX 3 (a): ALLOC judged on the record as written | **CLOSED** | In run_sketch, ALLOC is appended after `rec` is built and judged on `rec`. The hook block keeps only the error row. Two deletion checks: (1) with the copy line inside attach_allocation deleted, ALLOC-Z fires (red), ALLOC-B2 and B3 give the wrong reason or count (red), and ALLOC-B1 still matches (its plant is the missing list). (2) With the `attach_allocation(rec, hook)` call deleted from run_sketch, s5 r0 in-process gives ALLOC fail, "carries no allocation list", allocation 0; on live code it is ALLOC pass with 76 (p5/re/rs.py, 23.6 s). That makes the S5 stub guard red |
| FIX 3 (b): two ceremony branches cut | **CLOSED** | The "not a spec allocation member" and "listed {n} times" branches are deleted from alloc_check. The no-list, lacks member or stock, and absent branches remain |
| FIX 4: H-S5-1 (a), (b), (c) | **CLOSED** | The edits are the ruled text. checks_s5._ev is now `float(check_stack.eval_expr(str(expr), P, {}))` behind its guards, and `_SUBS` is deleted. K4-S5-Z is clean ("27 label(s) carry their key value"). K4-S5-B fires 1 ("unused 1504 (mm) ... = 1540"). The stub gives K4 fail, cause content, and `--baseline s5` shows run 2 at 12/12 (PF2) |
| FIX 5: callout_kerf leaders_to | **CLOSED** | `leaders_to: [oh_728_1]` is on the callout_kerf row (s5_spec.yaml l.308), and K4-S5-Z is clean with it. Designer re-sign due |
| H-S5-2: table Axes | **CLOSED** | FIGURE_LAYOUTS["s5"] is in place; the rectangles are ASSUMED and go to the Designer. table_axes applies only to an inset with `table: true`, and K3 judges it for title view, Axes id and overlap with the main Axes. K3-T-Z is clean and fires with K3_TABLE_OFF (red). K3-T-B fires 1, "overlaps the main Axes", and goes clean with the overlap branch deleted (red). The stub passes `layout=spec["sketch"]`, and its K3 guard passes in a fresh s5 r0 run |
| Fixture temp folders (note 5) | **CLOSED** | `_own_dir` creates each folder with mkdtemp and removes it with weakref.finalize. TMP held 2 entries before and after every run here, outside the runner as well |

## 2 Defects introduced by the fix pass: none found

- **attach_allocation.** The deletion checks in section 1 show it is covered both ways: the ALLOC controls catch a deleted copy line, and the S5 stub guard catches a deleted call in run_sketch. The ALLOC gate (`hasattr(smod, "allocation") or spec.get("allocation")`) is unchanged, so S1 to S4 and S6 records gain no field or row. PF2's fresh s4 r8 equals P4's post-change record except `timestamp`.
- **check_stack.eval_expr.** The new branch fires only on a string-constant subscript, and before this pass that input raised an error. No accepted spec uses the form (0 hits at P5). Covered by K4-S5-Z and K4-S5-B, plus every --fast control that reads an expression.
- **sketch_common.label_text.** The change takes effect only on a label with no key that carries an expr or value_from, which raised KeyError before. Accepted specs hold 0 such labels (P5). Covered by K4-S5-Z and K4-S5-B.
- **sketch_common FIGURE_LAYOUTS, table_axes, K3 wiring.**
  - The new layout key is s5 only, and no accepted spec declares a `table:` inset (grep over s1 to s4 and s6: 0).
  - Covered by K3-T-Z and K3-T-B, plus the K3 family on the S3 and S6 inset figures.
  - Run here: `--controls --only "K3,K4-S5*"` gave Z 6/6 and B 13/13, sibling_lint 0 over 236 pairs, wall 35.6 s, 163.2 control-s. Partial written to wip/fixtures/controls_results_partial_20261205T102749Z_16308_b13cac.json.
- **Accepted records.**
  - `--stale` (run here, 20.5 s): 5 records, 0 differences; deps 5, 0 exempt, 0 differences; X1 pass on 137 rows.
  - No accepted record reads s5_spec.yaml or s5_stub.py.
  - Each harness edit changes results only on S5-only inputs, as listed above. The accepted S1 to S4 and S6 verdicts therefore stand (DERIVED). The next run of record re-confirms them (orchestrator).
- **checks_s5._ev.** It now has one code path. All S5 and ALLOC controls match on live code (p5/re/chk.py; PF2 --only: 68 controls, Z 18/18, B 50/50).

## 3 Runs

| Run | Result | Time (MEASURED) |
|---|---|---|
| p5/re/chk.py: 18 live controls; attach_allocation copy deleted; K3_TABLE_OFF; overlap deleted; seventh-hanger case | 18/18 match live; every deletion red (ALLOC-B1 excepted, as its plant is the missing list) | 28.2 s |
| p5/re/rs.py: run_sketch s5 r0, live and with the attach_allocation call deleted | ALLOC pass 76; ALLOC fail 0 | 23.6 s |
| `--stale` | 0 differences | 20.5 s |
| `--controls --only "K3,K4-S5*"` (19) | Z 6/6, B 13/13 | wall 35.6 s, 163.2 control-s |

PF2's `--controls --fast` (1427.9 control-s against 1660; 170.3 s wall against 180) covers the fast tier for these files. No full `--controls`.

TMP (D:\Unleashed Robotics\_scratch\cutjig\tmp): 2 entries before, 2 after (mpl, system-commandline-sentinel-files). No .pyc under docs/sketches.

## 4 Signature

**SIGNED** for 1.6 (c): the S5 checks S5-1 to S5-4, the allocation hook (record_allocation, attach_allocation, alloc_check on the written record), and the harness items H-S5-1 and H-S5-2. Still due, outside this signature: the Designer's re-sign of s5_spec.yaml (no_row_members, callout_kerf leaders_to) and the FIGURE_LAYOUTS["s5"] rectangles. The run of record is the full set at the orchestrator's next run.

## Gameplan lines to change

none. Items 1 to 6 of step1.6_software_engineer_redfirst_check.md describe the state after PF2. step1.6_engineer_fixes2.md item 1 supersedes my item 7, and I accept its text.
