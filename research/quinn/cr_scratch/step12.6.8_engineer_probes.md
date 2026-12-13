# Step 12.6.8 probe Engineer: sub-step 1b (TE-B11)

The Engineer, 2026-12-13. Scope per orchestrator rulings 2026-12-13: 1b only. 1a cancelled (R2/R3: probe_topend and probe_topend_6a inputs unchanged, results stand). 1c cancelled (R1: no STEP re-export, no P1 rerun; TE-B10 goes to the Software Engineer through STEP_INVARIANT_PARTS).

## Corrections to the brief

1. The open (5.1, 1b) says "the parent builders' apply_6a calls stay", and the drill flange 6a docstring said "Called from build_parts/pd_te_drill_flange.py main()". No builder calls apply_6a or the 6a modules (MEASURED: grep `_6a` in pd_te_drill_flange.py and pd_te_spider_out.py, 0 hits). The 6a passes run only through their own `__main__`. Docstring corrected.
2. A 6a `main()` that only preflights and then opens the saved FCStd stays red. F-14 (`f14_closed`, tests/test_topend.py line 1738) counts only `newDocument`, closed over the module's own functions, as document creation. `openDocument` does not count, so such a main() reports "main() never creates a document" (MEASURED, line 1751). Each 6a `main()` therefore has a working no-FCStd path: the parent builder's full build in a new document, then the passes. For te_spider_out, the parent's inline full build moved into `full_part()` / `build_full(pb, d)` in pd_te_spider_out.py with the same statements in the same order. Its `main()` calls them after its preflight.

## Builder edits

| File | Change |
|---|---|
| build_parts/te_6a_common.py | `saved_expect(part)`: preflight kwargs from parts_cache/topend/<part>.json (exact feature labels, volume rel 1e-5, optimalBoundingBox extents tol 2e-3 because the record is rounded to 1e-3 at both ends, `params_lookup=pd.params_now`). No reference shape and no xor (R-6A-1); the Body's stored RefVolume / RefCog / RefMin and ParamsSlice carry the edited and params-changed checks. `preflight_line(rep)`: one-line report. `load_parent(name)`: imports a parent builder under another module name so its `__main__` guard stays off. |
| pd_te_backcap.py, pd_te_psru_housing.py | `main()`: if the FCStd exists, `common.preflight_check` runs first (housing: before the ring cutters are read). On a match without STEP8_PD_REBUILD it prints `PREFLIGHT <part>: match ...` and returns. A divergence without REBUILD raises (pd.run prints STEP8_PD_DIVERGED). With REBUILD it rebuilds. The old "exists" RuntimeError is gone. |
| pd_te_drill_flange_6a.py | New `main()`: preflight the saved FCStd, then `apply()`. With no FCStd it calls parent `prepare_gear("drill")`, local `new_doc(ctx)`, parent `make_gear(ctx)`, then `apply()`. `__main__` calls `pd.run(main)`. |
| pd_te_spider_out_6a.py | New `main()`: preflight the saved FCStd, then `apply()`. With no FCStd it calls parent `full_part()`, local `new_doc(pb)`, parent `build_full(pb, d)`, then `apply()`. `__main__` calls `pd.run(main)`. |
| pd_te_spider_out.py | Full build factored into `full_part()` and `build_full(pb, d)` (correction 2). |

F-14 on the edited sources (MEASURED, `f14_closed`): [] for all six files, including the two parents. `te_b11()`: [].

The no-FCStd paths have not been run: every FCStd exists, and the rulings allow no rebuild.

## Preflight runs (no rebuild)

freecadcmd on each builder, no STEP8_PD_REBUILD. Logs: research/quinn/cr_scratch/step12.6.8_probes/logs/preflight_<part>.log. All MEASURED. The runs were foreground in one background script (each under 30 s), so there is no per-run PID.

| Job | Start | End | Duration | Sentinel / result |
|---|---|---|---|---|
| pd_te_backcap.py | 01:12:30 | 01:12:33 | 3 s | PREFLIGHT match: 7 features, volume 1777616.978, bbox 236.0 x 236.0 x 217.0, params_changed [], fcstd_edited False |
| pd_te_drill_flange_6a.py | 01:12:33 | 01:12:42 | 9 s | PREFLIGHT match: 19 features, volume 1117665.294, bbox 336.5358 x 336.5358 x 36.0, params_changed [], fcstd_edited False; STEP8_PD_OK style features present, nothing to do |
| pd_te_spider_out_6a.py | 01:12:42 | 01:12:44 | 2 s | PREFLIGHT match: 14 features, volume 401581.190, bbox 184.0 x 184.0 x 61.9, params_changed [], fcstd_edited False; STEP8_PD_OK nothing to do |
| pd_te_psru_housing.py | 01:12:44 | 01:12:50 | 6 s | PREFLIGHT match: 4 features, volume 464999.960, bbox 220.0 x 220.0 x 76.3, params_changed [], fcstd_edited False (no xor) |

No STEP8_PD_DIVERGED or STEP8_PD_FAIL lines. The mtimes of the four FCStds and four records match their pre-run values (MEASURED, stat diff against preflight_mtimes_before.txt).

## Tests

`python -m pytest tests/test_topend.py -m s5 -q` (log research/quinn/cr_scratch/step12.6.8_probes/logs/pytest_s5.log): **10 passed**, 145 deselected, 1.20 s (MEASURED). TE-B9, TE-B10, TE-B11 passed. The s5 count rose from 9 to 10 and the suite from 154 to 155 because the working tree now holds the Software Engineer's uncommitted R1 edit to tests/test_topend.py (new control `test_ctrl_TE_B10_r1_style_pass_com_limit`). TE-B10 is green under that edit. The open's "154 passed" done criterion now reads 155.

Files edited: build_parts/te_6a_common.py, pd_te_backcap.py, pd_te_psru_housing.py, pd_te_drill_flange_6a.py, pd_te_spider_out_6a.py, pd_te_spider_out.py. Not committed.
