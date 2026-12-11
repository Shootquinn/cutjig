# Step 12.6.6 Engineer: assembly join, clash sweep, `-m s6`

The Engineer, 2026-12-10. Status: NOT DONE. `-m s6` 29 passed, 6 failed. Two test-side defects block it; both need an orchestrator ruling. No Sean part and no top-end part is implicated.

## Run log

| Run | Start | PID | Log | Expected finish | Exit | Sentinel |
|---|---|---|---|---|---|---|
| te_assemble | 21:37:54 | foreground | `research/quinn/cr_scratch/step12.6.6_asm/logs/te_assemble_s6.log` | +50 s | 0 | PREFLIGHT match; TE_ASM_OK, 154.6 s (MEASURED) |
| probe_topend_clash | 21:40:48 | win 33976 | `research/quinn/cr_scratch/step12.6.6_asm/logs/clash_s6.log` | 22:00 to 22:40 (DERIVED from the dry-run rates) | 0 at 22:20:43 | TOPEND_CLASH_FAIL (IndexError) |
| env diagnostic (scratch) | 22:21 | foreground | `C:/Users/Quinn Morley/AppData/Local/Temp/claude/s/548801345784/scratchpad/diag/env_diag.log` | | 0 | ENV_DIAG_OK 270 instances, 275 s |
| thin-part envelope check (scratch) | 22:27 | foreground | `C:/Users/Quinn Morley/AppData/Local/Temp/claude/s/548801345784/scratchpad/diag/env_thin.log` | | 0 | THIN_DONE |
| `pytest tests/test_topend.py -m s6` | 22:30 | | `research/quinn/cr_scratch/step12.6.6_asm/logs/pytest_s6.log` | | | 29 passed, 6 failed, 39.1 s |

Clash run stops (DECLARED): 30 min with no CPU-time growth (the driver prints no stage lines), 40 GB private memory, 4 h. Watchdog log `research/quinn/cr_scratch/step12.6.6_asm/logs/clash_s6_watch.log`: CPU grew every minute, private memory peak about 1.1 GB (MEASURED). No stop fired.

Dry run: `results/topend/dryrun_clash.json` exists (02:26, synthetic cache, `step12.6.6_engineer_scaffold.md`).

## te_assemble

- PREFLIGHT `topend_assembly.FCStd: match`; TE_ASM_OK 291 links, 0 designs missing, join_dz 1832.390 (Sean N5 1832.41, -0.020), STEP 291 links, jig_with_topend 266 + 291 links, ring underside against the z_F -88.0 plane worst 0.000000 over 5 poses (MEASURED).
- Time 154.6 s (MEASURED); the brief expected about 50 s. The B6 run took 49.9 s.
- Rewritten: `output/topend/topend_assembly.FCStd` 21:38:53, `topend_assembly.step` 21:40:13 (119.9 MB), `jig_with_topend.FCStd` 21:40:28, `results/topend/assembly_ledger.json` 21:40:29 (MEASURED).
- Ledger diff against HEAD: 183 lines changed, all bbox fields, which now carry the tight record bbox (e.g. -169.342 to -168.268) (MEASURED). Ledger sha256 8273813e... The root copies (`jig_with_topend.FCStd`, `.step`) need the orchestrator refresh.

## Clash sweep: crashed in the top-end load, before any pair

Traceback (`results/topend/clash.json`, sentinel TOPEND_CLASH_FAIL): `main` line 374 `revolved_envelope_about` -> `revolved_envelope` line 135 `env = solids[0]`, IndexError. The run spent 40 min (MEASURED) building envelopes and crashed at the 1 mm thrust washers.

Cause (MEASURED, `env_thin.log`):
- `revolved_envelope` slices each 1 mm section at z clamped 1e-4 inside the shape's bbox. A part 1.0 mm thick gets exactly two samples: ZMin + 1e-4 and ZMax - 1e-4.
- `Part.slice` returns no wire at both of those z for `te_thrust_washer_in_hi_c` and `te_thrust_washer_in_hi_d` (z_F -27.2 to -26.2). The same part at the other three azimuths slices fine. Profile empty, so `solids` empty.
- At 0.1 to 0.9 of the span every one of the 270 rotating instances slices (`env_diag.json`, 5 of 5 nonempty) (MEASURED).
- `te_ptfe_washer_bottom` (2 mm) also returns no wire at both face samples; its middle sample carries it, envelope 7755.4 mm3 (MEASURED). The same miss on a larger part drops its end sections and the profile takes the neighbouring radius.

Owner: probe defect in `tests/probes/probe_topend_clash.py`. No part fix.

Clash pairs, poses, overlap and gap: none produced. TE-K1 to TE-K5 red on MISSING.

## `-m s6`

29 passed, 6 failed (MEASURED). Green: TE-A1 to TE-A4, TE-M1 to TE-M7, every s6 control. Red:

| Test | Cause |
|---|---|
| TE-A5 | 15 errors, bbox only. Placements match the ledger. |
| TE-K1 to TE-K5 | MISSING: clash.json holds TOPEND_CLASH_FAIL |

TE-A5 errors (MEASURED, `results/probes/topend.json` 20:33 link bbox minimum against record bbox + join_dz). The link bbox minimum sits below the record by:

| Instances | Offset |
|---|---|
| te_drill_flange, te_iris_bevel | 1.074 mm (x, y) |
| te_pinion_drill_* and te_pinion_iris_* (6) | 0.916 to 1.122 mm |
| te_planet_in_* (5) | 1.000 mm (z) |
| te_ring_in, te_ring_out | 1.000 mm (z) |

Cause: R-B6-7 moved the part records to the tight bbox. `probe_topend.py` records link bbox from `Shape.BoundBox`, the loose OCC box on the B-spline gear faces. TE-A5 compares the two at 0.01 mm. All 15 are the gear parts; the 276 other instances agree. Owner: test or probe side, consequence of R-B6-7. No part fix.

## Amendments proposed (not applied; for the orchestrator's ruling)

**AM-1 `revolved_envelope` empty section (probe_topend_clash.py).**
- Change: when a section returns no wire at its clamped z, retry at 1e-3 and then 1e-2 inside the bbox. Also sample the midpoint of every section interval, so a span of 1 step or less has an interior sample. An empty profile raises ValueError naming the instance; it never reaches `solids[0]`.
- Control, red first: `revolved_envelope` on `te_thrust_washer_in_hi_c` from `parts_cache/topend/te_thrust_washer.FCStd` raises IndexError today (MEASURED). Amended, it returns an envelope equal within 1 mm3 to `_in_hi_b`'s 15076.794 mm3 (MEASURED sibling value). Synthetic guard: a 1 mm washer still returns its annulus, and an empty shape raises ValueError with the id.
- Then: rerun the clash probe. The 40 min envelope stage (MEASURED) comes first, so expect more than 40 min in all.

**AM-2 TE-A5 bbox basis after R-B6-7.** Two options:
- (a) Preferred. `probe_topend.py` records link bbox with `Shape.optimalBoundingBox()`, the basis the builders use under R-B6-7. Rerun probe_topend (3386 s last run, MEASURED).
- (b) No probe rerun. TE-A5 keeps the 0.01 mm placement check and reads the bbox minimum from the ledger `world_bbox_min_start`. te_assemble now writes that field from the tight record bbox. This check is less independent: te_assemble checks itself.
- Control, red first: a syn_asm link with placement equal to the ledger and a loose bbox 1.0 mm under a tight record must pass. It fails today with "off the record plus the join by 1.000". The existing displaced-link control (0.5 mm) must still fire, and a link 0.05 mm off must fire.

## Next

1. Orchestrator rules on AM-1 and AM-2.
2. The Software Engineer applies them, controls red first.
3. If AM-2 (a): rerun probe_topend.
4. Rerun probe_topend_clash, then `-m s6`.
5. The orchestrator refreshes the root `jig_with_topend.FCStd` and `.step` from the 21:40 te_assemble outputs.
