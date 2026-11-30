# Step 1.5 P0F2 sign-off, The Software Engineer (FIX 1 (a), item 7)

Scope: FIX 1 (a) (DRAW-B5, DRAW-B6) and item 7 of `step1.5_software_engineer_p0_recheck.md`, against `step1.5_engineer_step0_fixes2.md`. TMP and TEMP set to `D:\Unleashed Robotics\_scratch\cutjig\tmp`, PYTHONDONTWRITEBYTECODE=1. Run log: `D:\Unleashed Robotics\_scratch\cutjig\open15\p0sbs\draw_run.txt`.

## Corrections to the brief

none

## 1 Finding

| Finding | Status | Control or measurement |
|---|---|---|
| FIX 1 (a) constant guard over mutable constants | **CLOSED** | Code read, `fixtures/builders.py` `patched_constants` (l.2114): the immutable-type skip is gone. Every UPPER_CASE value that is not callable or a module is judged: a literal name by type and equality against `_source_consts`, list, dict and set included; any other name by the SHA-256 of its repr at first sight. `_PROCESS_STATE` (DRAW_LOG, BUILD_SECONDS) is skipped only for builders' own file. `--controls --only "DRAW-*"`: Z 1/1 clean, B 6/6 fire, all match; DRAW-B5 and DRAW-B6 fire on "bypass: patched sketch_common.FIGSIZE" and "...WING_VIEW_PLANE"; wall 32.7 s, 48.4 control-seconds at 12 jobs (MEASURED). Red on pre-change ("miss") and red by deletion (`draw_mut`: B5 NO, B6 NO, B3 still fires) per the P0F2 dry-run table and `p0f2\del_summary.txt` (MEASURED by the fix pass, read here). The deletion text restores the exact old skip line (`deltrees2.py`). |

The bypass count over the full run of record is not in the controls rows (fix pass section 5, NOTE 4). It was 0 over the 255 selected and fast controls on the instrumented copy, which matches the 0 controls there that patch a drawing constant (MEASURED by the fix pass). The first-sight residual for non-literal names stays a NOTE: no fixture patches one before first sight, and DRAW-B6 primes the guard before patching.

## 2 Signature

| Rule | Signature |
|---|---|
| Item 7, drawing cache bypass on a patched function or module-level constant, failed-marker exit (DRAW-B3 to B6), as worded in P0F2 gameplan item 4 | SIGNED. The wording ("every value, list, dict and set included: a literal against its source literal, any other against the SHA-256 of its repr at first sight; builders' process counters DRAW_LOG and BUILD_SECONDS excepted") matches the code. The Old text of item 4 still stands at gameplan line 155 (MEASURED, grep). |

## 3 New findings from the fix pass

none

## 4 Runs this pass (Quinn's note 1)

`check_sketch.py --controls --only "DRAW-*"` (7 controls, PARTIAL, written to `docs/sketches/wip/fixtures/controls_results_partial.json`). No fast tier run: P0F2 ran it at 100/100, and this pass changed no code.

## 5 Gameplan lines to change

none
