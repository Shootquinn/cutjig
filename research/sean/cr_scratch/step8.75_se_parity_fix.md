Corrections to the brief

- Brief item 2 says the control JSON is regenerated "when missing or older than the make script". The test rebuilds the controls every session (MEASURED 2.3 to 3.1 s per build), because `crec()` reads the per-control instance JSONs from the control folder and that folder is removed after the session; a regenerate-when-stale rule would leave no instance records on a fresh run. results/probes/step8_fcstd_controls.json is rewritten by every build. DERIVED.
- Brief item 3 says no file under tests/ and build_parts/ written in 8.75 contains "_scratch". No git, so "written in 8.75" is a glob list (SCOPE_875 in the test): tests/test_freecad_finder.py, tests/*fcstd*.py, tests/probes/*fcstd*.py, tests/test_jig_*.py, build_parts/common.py, build_parts/*fcstd*.py, *partdesign*.py, convert_*.py. MEASURED: older files still name the folder (tests/cad_helpers.py, probes/probe_tilt.py, test_params_bom.py, test_step6_parts.py, test_step8_parts.py, test_thread_clamp.py; build_parts/assemble_report.py, collet_family.py, step6lib.py, step8lib.py). They predate 8.75 and are outside the scope; step8lib.py is edited by the holder rebuild (D-1), and a new "_scratch" there is not caught unless the pattern list gains it.
- The env var is STEP8_FCSTD_CTRL (brief); the old STEP8_FCSTD_CTRL_DIR is removed.

What changed

tests/test_step8_fcstd_parity.py
- Module-level `CP = load_probe(CTRL)` and the D: default folder are gone. `build_controls()` runs once per session: clears the folder, runs `common.freecadcmd_path()` on tests/probes/make_step8_fcstd_controls.py with STEP8_FCSTD_CACHE = the folder and STEP8_FCSTD_OUT = results/probes/step8_fcstd_controls.json, loads the probe, asserts the sentinel.
- Folder: STEP8_FCSTD_CTRL if set (kept), else results/probes/_ctrl_tmp, removed by a session-scoped autouse fixture `ctrl_cleanup`.
- `need_ctrl()` sets the globals `CP` and `CTRL_DIR`; the FP-1 to FP-8 control tests and KNOWN_BAD rows are unchanged.
- New row `test_no_tmp_folder_path_in_875_files` (grep test over SCOPE_875, requires at least 4 files matched).
- No D: literal in the file. The test never reads the scratch folder name; the needle is built as "_" + "scratch".

tests/probes/make_step8_fcstd_controls.py: unchanged (no D: literal; takes the folder from STEP8_FCSTD_CACHE). tests/probes/probe_step8_fcstd.py: untouched.

Runs (TMP and TEMP on D:, PYTHONDONTWRITEBYTECODE=1, venv python)

1. D: control folder m875_w1_parity/ctrl renamed away, results/probes/_ctrl_tmp absent, `pytest tests/test_step8_fcstd_parity.py -k "control or tmp_folder"`:
   `14 passed, 1399 deselected in 2.31s`; results/probes/_ctrl_tmp absent afterwards; step8_fcstd_controls.json rewritten. (13 control tests plus the grep row.) The folder was renamed back afterwards.
2. Whole parity file, same clean state:
   `1398 failed, 15 passed in 47.95s`. The failures are the per-part FP-1 to FP-8 cases (1398 = as in the Wave 1 report); 15 passed = 13 controls + grep row + FP-8 control row count as in the file. Controls green.
3. With STEP8_FCSTD_CTRL pointing to a folder under m875_w2_parity_fix: `-k control` 13 passed in 2.33 s.

Open: the pilot conversion, if it runs the parity file concurrently with a default (unset STEP8_FCSTD_CTRL) run, shares results/probes/_ctrl_tmp and step8_fcstd_controls.json; set STEP8_FCSTD_CTRL per runner to avoid a collision. The control JSON path itself is fixed by the brief.
