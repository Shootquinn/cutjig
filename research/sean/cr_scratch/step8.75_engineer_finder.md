Corrections to the brief

| # | Brief | Reading | Tag |
|---|---|---|---|
| 1 | "No preflight_check exists anywhere in build_parts/" | Confirmed: none before this task | MEASURED |
| 2 | Record: common.py lines 20 to 36 | Lines 20 to 36 held `_FC_CANDIDATES` and `freecadcmd_path()`; no other file in build_parts/ or tests/ referenced either name (grep) | MEASURED |
| 3 | "the two other suites unchanged" | No pre-change run of test_params_bom.py or test_release_check.py was made. Post-change: 213 and 40 pass, 0 fail. The edit touches only the finder block and adds new names | MEASURED |
| 4 | F7 "Pad, Pocket, Revolution" and FreeCAD API | FreeCAD 1.1.4 sketches use `AttachmentSupport`, not `Support` (first fixture build failed on it; fixed in the test) | MEASURED |
| 5 | Red run F6/F7 | F6 failed (finder returned None); F7 rows ERROR at the fixture (finder returned None, no `preflight_check`) | MEASURED |
| 6 | `preflight_check` signature | One keyword added after the specified ones: `body=None` (the "named body" the brief mentions). Tolerances: volume relative; bbox relative to max(expected extent, 1 mm) | DECLARED |

Red run (baseline common.py, log `D:/Unleashed Robotics/_scratch/cutjig/m875_w1_finder/red.log`)

- `20 failed, 1 passed, 6 errors in 2.44s`
- The 1 pass is test_F3_old_candidates_stay (the two old candidates exist at baseline).
- F1, F2, F3 layouts, F4, F5, F6 failed (TypeError on the new keyword arguments, or no `FreeCADNotFound`); F7 x6 errored.

Green run (log `.../green_test_freecad_finder.log`)

- `27 passed in 13.27s`
- tests/test_params_bom.py: `213 passed in 210.14s` (`green_test_params_bom.log`)
- tests/test_release_check.py: `40 passed in 45.02s` (`green_test_release_check.log`)
- Finder via the D: install, FREECADCMD unset, PATH stripped (F6): `D:/Program Files (x86)\bin\freecadcmd.exe`; `--version` line: `FreeCAD 1.1.4 Revision: 20260928 (Git shallow)`.

Folders searched on this machine (defaults)

Order: FREECADCMD env (unset); PATH lookup `freecadcmd`, `FreeCADCmd` (no hit); `C:/Program Files/FreeCAD 1.1/bin/`; `%LOCALAPPDATA%/Programs/FreeCAD 1.1/bin/`; per existing drive letter C: onward: `<X>:/Program Files*/FreeCAD*/bin/`, `<X>:/Program Files*/bin/`; `%LOCALAPPDATA%/Programs/FreeCAD*/bin/`, `%LOCALAPPDATA%/Microsoft/WinGet/Packages/*FreeCAD*/**/bin/`, `%LOCALAPPDATA%/Microsoft/WinGet/Links/`. Hit: `D:/Program Files (x86)/bin/freecadcmd.exe` (flat layout pattern `Program Files*/bin/`). Version read from `--version` (1.1.4).

Changed in build_parts/common.py

- `_FC_CANDIDATES`: unchanged (both entries stay).
- New: `_FC_EXE_NAMES`, `_FC_ROOT_PATTERNS`, `_FC_LOCAL_PATTERNS`.
- New: `FreeCADNotFound(RuntimeError)`, `PreflightDivergence(RuntimeError)` with `.report`.
- New: `_drive_roots()` (stat of `C:` to `Z:` roots, read-only), `_probe_version(path)` (runs `--version`), `_vkey(v)`.
- Rewritten: `freecadcmd_path(env=None, which=None, roots=None, version_of=None)`. Order: FREECADCMD, PATH, old candidates, drive scan, LOCALAPPDATA scan; env and PATH hits win on first accepted version; scan hits sorted newest first; 0.x rejected and named; unreadable version rejected; a miss raises `FreeCADNotFound` listing every pattern, drive root and rejection. Never returns None.
- New: `preflight_check(fcstd_path, expected_volume=None, expected_features=None, expected_bbox=None, tol_volume=0.001, tol_bbox=0.001, body=None)`. `import FreeCAD` inside; opens with `App.openDocument`, closes without saving; reports status, divergences, mtime, volume, features, feature_types, bbox (`optimalBoundingBox`); raises `PreflightDivergence`.

Test file: tests/test_freecad_finder.py (27 tests: F1 x2, F2 x2, F3 x11 incl. 7 layouts, every-root, old-candidates, read-only scan, F4 x4, F5 x2, F6 x1, F7 x6 incl. match zero control, volume 1 percent off, missing feature, bbox off, mtime and bytes unchanged). Every test carries `discriminator` and `green_at_8`. Controls: known-good fake tree found; empty tree raises.
