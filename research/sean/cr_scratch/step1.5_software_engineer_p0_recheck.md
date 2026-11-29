# Step 1.5 P0S-b re-check, The Software Engineer (FIX 1 to 6 of step1.5_software_engineer_step0_check.md)

Scratch: `D:\Unleashed Robotics\_scratch\cutjig\open15\p0sbr\`.
- `live\` is a byte copy of `docs/sketches/` (wip/ and `__pycache__` excluded) with `params.yaml` one level up.
- `probe.py` is the guard probe.
- Fix-pass evidence read: `open15\p0f\del_summary.txt`, `deltrees.py`, `prered_rows.txt`, `sel_run.json`, `fast_run.json`.

TMP and TEMP were set to `D:\Unleashed Robotics\_scratch\cutjig\tmp` in every process. No `--controls` run this pass. Probes only: `disk_status` on the scratch copy, `record_set_issues` on the scratch copy, and `controls_current` imported read-only from the live tree with bytecode writes off.

## Corrections to the brief

none

## 1 Findings

| Finding | Status | Control or measurement |
|---|---|---|
| FIX 1 (a) constant guard | **OPEN, class repeat** (DRAW guard class, FIX 1) | DRAW-B3 fires. It is red on pre-change ("miss") and red by deletion (`draw_const`: NO). Probe: `sc.LEADER_SHRINK_PT = 0` gives "bypass: patched sketch_common.LEADER_SHRINK_PT". The open part is in section 2 (MEASURED). |
| FIX 1 (b) `.failed` exit | CLOSED | DRAW-B4 "built here: lock holder failed". It errors on pre-change (no `wait=`) and is red by deletion (`draw_failed`: NO). The log separates "lock holder failed" from "lock wait timed out" (code read). |
| FIX 2 SEL-B5, SEL-B6 | CLOSED | SEL-B5 is red by deletion (`sel_isfile`: NO). SEL-B6 errors with the ValueError branch deleted (`sel_valerr`). Both were red on the branch that existed (MEASURED). |
| FIX 3 six K4 branches | CLOSED | K4-B91 (`olater`), K4-B95 (`premb`), K4-B96 (`premc`), K4-B82 (`ppatch`), K4-B80 (`n2line`): each NO with its branch deleted. K4-Z24 fires with the own-end exception deleted (`n2own`: NO). Each deletion text is exact and occurs once (`deltrees.py`). K4-B82 holds at 0.5 mm against the new `NP_OTHER_MM` 0.75 (MEASURED). |
| FIX 4 record set against downstream deps | CLOSED | ACC-B3 is red on pre-change (accept exit 0) and refused now. On the live records, `record_set_issues` for the 1.5 batch (S1 r11, S2 r12, S3 r10, S4 r3, S6 r1) refuses no downstream side file. Checks records are not counted as side files. The S1 hits are `s1_mass_report_r10/r8.json`, which match the declared pattern. The only issue is "s1_mass_report_r11.json absent", which is correct before an S1 r11 exists (MEASURED). |
| FIX 5 currency by reads | CLOSED | FPR-B2 is red on pre-change (copied True). `controls_current` on `p0f\sel_run.json` (185 rows) and `fast_run.json` (100 rows) against the live tree: both current, with recorded reads unchanged (MEASURED). No row recorded a read outside the project root, so the test does not go permanently false. |
| FIX 6 redraw and key lint | CLOSED | M1C-B8 to B13 are each red by deletion. `m1redraw`, `m1n`, `m1range`, `m1tok` and `m1exp` give NO. `m1role` gives an error (`del_summary.txt`, MEASURED). |
| NOTE 1 selector scope | no action | — |

## 2 FIX 1 (a): what is still open

`patched_constants` skips every value that is not int, float, str, bytes, bool, tuple, frozenset or None (`builders.py` l.2127, "lists and dicts are process state or tables").

Measured on the scratch copy (MEASURED):
- `sketch_common` and `check_stack` hold 20 list, dict or set constants that the source assigns as literals. At import, every one equals its literal, so none is process state there.
- Drawing-relevant names among them: FIGSIZE, VIEW_NORMAL, VIEW_LABELS, VIEW_AXES, HATCH, SECTION_LOOK, DIRS, NP_HATCH_DIRS.
- `sc.VIEW_NORMAL["__probe__"] = 1` gives `disk_status("script s4")` "miss".
- `sc.K7_TEST_FIELDS = []` gives "miss".
- A fixture of the form `sc.FIGSIZE = {...}` is the LEADER_SHRINK_PT form, and it would write a patched drawing into the shared blob.
- Today no fixture patches a list or dict constant. The grep over `fixtures/*.py` for `<module>.<UPPER> =`, item assignment and `.update/.append/...` finds only `sc.LEADER_SHRINK_PT` and `cs.DEPS_EXEMPT` / `cs.PROJECT_ROOT`. `cs` is check_sketch, which is not a drawing module.

The process-state names the comment protects are `builders.DRAW_LOG` and `builders.BUILD_SECONDS`.

The remedy is about one line:
- Compare list, dict and set values against `_source_consts` like the immutable ones, which already parse them through `literal_eval`.
- Skip the builders module's process-state names.
- DRAW-B5: `sc.FIGSIZE` reassigned, then `disk_status` reports bypass. Show it red with the mutable branch deleted.
- Dry run: one full `DRAW-*` run, where DRAW-Z must stay clean, plus a count of "bypass" lines in DRAW_LOG across the run of record equal to the patched controls only.

The orchestrator rules (A.4): fix it at the step-0 close, or narrow the gameplan wording to immutable constants.

Snapshot-at-first-sight (non-literal immutable names) covers 4 sc names, 1 check_stack name (INF) and 9 s2_plan Z_* names. Each is exact unless a worker's first guard call happens while the name is already patched. No fixture patches them today (MEASURED, grep). NOTE only.

## 3 Signatures

| Rule (fix-pass gameplan item) | Signature |
|---|---|
| Item 5, accept record set against downstream deps (ACC-B3) | SIGNED |
| Item 6, `--accept` currency by harness SHA-256 and recorded reads (FPR-B2) | SIGNED |
| Item 7, drawing cache bypass on a patched function or module-level constant, failed-marker exit (DRAW-B3, B4) | NOT SIGNED. The text says "module-level constant", and the code covers immutable constants only (section 2). It is signable after the DRAW-B5 fix, or with the wording "an immutable module-level constant" if the orchestrator rules the scope narrow. |
| Item 8, selector SEL-B5, B6 | SIGNED |
| Item 9, M1 key lint and redraw (M1C-B8 to B13) | SIGNED |

## 4 New findings from the fix pass

None in the code beyond section 2.

**Runtime against 200 s** (my profile and pruning brief):
- The 45 new controls take 200.7 control-seconds, 71.1 s of it build. The longest are K4-Z25 at 45.7 s (29.1 s build) and K4-Z29 at 44.1 s (0 build, judging over live S1 four poses and S2) (MEASURED, `sel_run.json`).
- On the 140 old rows common to my P0S-b full run, judge-only seconds went from 502.4 to 546.1, and K4 alone from 444.4 to 491.4. That is the (o2) clause and the clip tests (MEASURED; two runs at 12 jobs on differing loads).
- Projected full set: about 3690 control-seconds, a wall of about 310 to 330 s at 12 jobs (DERIVED: 3449.7 + 43.7 + 200.7, divided by 12, times the 1.06 overhead ratio of my P0S-b run).
- The step-0-close run of record measures it.

**Pruning ruling: 0 pruned.**
- No two new controls hit the same branch on the same reason.
- Cutting K4-Z29 saves about 3.7 s of wall (DERIVED). The wall is over 200 s either way (STOP S6-W).

**Fast tier:**
- It stays at 100, with no new family. No new B undercuts its family's fast member by more than 0.06 s (MEASURED: ACC-B2 0.069 against ACC-B1 0.079; M1C-B10 0.011 against M1C-B1 0.029).
- M1C-Z (3.27 s) against M1C-Z3 (0.019 s) predates the fix pass. It does not move the fast wall, which is set by S4-FULL.

## 5 Runs this pass (Quinn's note 1)

- No `--controls` selection was run. Every closure above is read from the fix pass's `prered\`, `del\` and `sel_run` rows.
- Probes: `probe.py` (`disk_status` with constant patches) on `live\`, `record_set_issues` for s1, s2, s3, s4 and s6 on `live\`, and `controls_current` on two P0F results files.

## 6 Gameplan lines to change

none
