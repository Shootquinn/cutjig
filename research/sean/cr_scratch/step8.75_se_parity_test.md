Corrections to the brief

- The JSON "instances" list holds dicts {id, valid, solids, volume_mm3, bbox [x0,y0,z0,x1,y1,z1]}; field names used: volume_mm3, bbox, solids (MEASURED, read from parts_cache/step8/*.json).
- The 34 part designs hold 266 instances in total (MEASURED, pytest collection: 1412 cases = 34 FP-1 + 34 FP-2 + 5 x 266 + FP-8 + 13 controls). FP-3 to FP-7 are per instance, FP-1 and FP-2 per part design.
- tests/probes/probe_lib.py (open_shape, finish) writes sentinel PROBE_OK and opens the "Body" object; the new probe follows probe_step8_parts.py instead and prints STEP8_FCSTD_PROBE_OK, as briefed.
- Controls are built in D:/Unleashed Robotics/_scratch/cutjig/m875_w1_parity/ctrl by tests/probes/make_step8_fcstd_controls.py (a repo file, so the build is repeatable); the control probe result is copied to results/probes/step8_fcstd_controls.json, which the control tests read. The tests default the control folder to that scratch path (env STEP8_FCSTD_CTRL_DIR overrides it).
- "Tip feature count" is recorded as n_features = PartDesign::Feature objects in the Body Group (sketches excluded) plus the Tip name (DECLARED here).

FP rows

| Row | Check | Granularity |
|---|---|---|
| FP-1 | parts_cache/step8/<part>.FCStd exists | part design (34) |
| FP-2 | every JSON instance id has an object with that Label | part design (34) |
| FP-3 | PartDesign::Body, or App::Link whose LinkedObject is a Body; Part::Feature only for fastener_heads, fastener_heads_mov, motor_keepout | instance |
| FP-4 | Body (or linked Body) has n_features >= 1 and a Tip; allowlisted Part::Feature skipped | instance |
| FP-5 | abs(volume - JSON volume_mm3) <= 0.1 % of JSON | instance |
| FP-6 | each of the 6 bbox values within 0.1 % of the JSON extent on its axis + 0.01 mm (optimalBoundingBox of the global shape, Part.getShape) | instance |
| FP-7 | isValid and solid count == JSON solids | instance |
| FP-8 | results/probes/step8_fcstd.json carries the sentinel and is newer than every FCStd it reports | one test |

Red-run summary

Baseline (no part FCStd under parts_cache/step8/):
- Probe: `STEP8_FCSTD_PROBE_OK 34 parts, 0 FCStd found 0.0 s` (log: D:/Unleashed Robotics/_scratch/cutjig/m875_w1_parity/red_probe.log).
- pytest: `1398 failed, 14 passed in 46.50s` (log: D:/Unleashed Robotics/_scratch/cutjig/m875_w1_parity/red_pytest.log).
- The 1398 failures are all per-part and per-instance discriminators: FP-1 34/34 red ("FCStd MISSING"), FP-2 34/34, FP-3 to FP-7 266 each.
- The 14 passes: FP-8 (vacuous with no FCStd) and 13 controls.
- Control subset only (`-k "FP1 or FP8 or control"`): 34 failed (the FP-1 parts), 14 passed.

Control results (all pass at baseline)

- ctrl_zero (10 x 10 x 10 Body, matching record): FP-1 to FP-7 clean. Measured volume 1000.000, bbox 0..10.
- ctrl_link (App::Link to a Body): FP-1 to FP-7 clean.
- Allowlist control: Part::Feature in a part not on the list fires FP-3; the same record under fastener_heads, fastener_heads_mov and motor_keepout passes.
- Known-bad, each matched on its reason text: ctrl_nofile fires FP-1 (no FCStd); ctrl_missing fires FP-2 (id c_absent); ctrl_type fires FP-3 (Part::Feature); ctrl_badlink fires FP-3 (Link to Part::Feature); ctrl_nofeat fires FP-4 (empty Body); ctrl_vol fires FP-5 (JSON volume 1.0 % off); ctrl_bbox fires FP-6 (xmax 0.5 mm off, limit 0.020); ctrl_solids fires FP-7 (2 solids expected, 1 found).
- Isolation: ctrl_vol fires FP-5 only (FP-6, FP-7 silent); ctrl_bbox fires FP-6 only (FP-5 silent).
- FP-8 control: probe newer than FCStd passes; FCStd newer than probe fires "stale probe"; missing probe fires.
- Open: the FP-8 control mtimes are set with os.utime in tmp_path; the full-probe FP-8 case is vacuous until FCStd files exist.
- Open: a part FCStd probe takes one openDocument per part; no timing exists yet for 34 real files.

How to run

From D:/Unleashed Robotics/cutjig, with TMP and TEMP set to D:/Unleashed Robotics/_scratch/cutjig/tmp and PYTHONDONTWRITEBYTECODE=1:

1. Probe (real parts):
   `"D:/Program Files (x86)/bin/freecadcmd.exe" tests/probes/probe_step8_fcstd.py`
   Success: log line `STEP8_FCSTD_PROBE_OK <n> parts, <m> FCStd found` and a fresh results/probes/step8_fcstd.json.
2. Test:
   `"D:/Unleashed Robotics/_scratch/cutjig/venv/Scripts/python.exe" -m pytest tests/test_step8_fcstd_parity.py -q`
3. Rebuild the controls (only if the control FCStd or probe change):
   `STEP8_FCSTD_CACHE="D:/Unleashed Robotics/_scratch/cutjig/m875_w1_parity/ctrl" STEP8_FCSTD_OUT="D:/Unleashed Robotics/cutjig/results/probes/step8_fcstd_controls.json" "D:/Program Files (x86)/bin/freecadcmd.exe" tests/probes/make_step8_fcstd_controls.py`
   Success: `STEP8_FCSTD_PROBE_OK 10 parts, 9 FCStd found`.

Files: tests/probes/probe_step8_fcstd.py, tests/probes/make_step8_fcstd_controls.py, tests/test_step8_fcstd_parity.py, results/probes/step8_fcstd.json, results/probes/step8_fcstd_controls.json.
