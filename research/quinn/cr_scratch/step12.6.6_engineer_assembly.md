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

## Second pass: rulings R-S6-1, R-S6-2, R-S6-3

### R-S6-3 re-pin to Sean 8.75.18 (cb97201)

- Pins found: `build_parts/te_assemble.py` docstring line 8 only (266 links, 6515b67), now 271 links at 8.75.18, cb97201. The tests and both probes carry no link-count or sha pin; the clash probe reads Sean's sha from `git log` at run time (MEASURED, grep).
- te_assemble 22:29:05 to 22:30:47, exit 0, PREFLIGHT match, TE_ASM_OK 291 links, join_dz 1832.390 against Sean N5 1832.41 (DECLARED, his 8.75 outline S-5), -0.020; drill_ring z min 1744.39 unchanged (MEASURED); jig_with_topend 271 + 291 links; ring underside worst 0.000000 over 5 poses; 100.6 s (MEASURED). Log `research/quinn/cr_scratch/step12.6.6_asm/logs/te_assemble_s6_r3.log`.

TE_ASM_DONE 22:30:47

### R-S6-1 and R-S6-2 applied, controls red first

- R-S6-1, `tests/probes/probe_topend_clash.py` `revolved_envelope`: an empty section is retried at insets 1e-3 and 1e-2, each step's midpoint is sampled too, and a null shape or empty profile raises a ValueError with the instance id (`name`, passed from `main` through `revolved_envelope_about`).
- R-S6-2, `tests/probes/probe_topend.py`: new `link_bbox` (optimalBoundingBox(True, False)) for the recorded link bbox. `bbox` (Shape.BoundBox) stays the prefilter box.
- Control builder `tests/probes/make_topend_controls.py`: `s6_env_thin` (cache te_thrust_washer_in_hi_c and _in_hi_b, a synthetic 1 mm washer r 50 to 70, an empty shape) and `s6_link_bbox` (NURBS sphere r 40, record basis optimalBoundingBox(True, False)).
- Tests `tests/test_topend.py`: `test_ctrl_TE_K1_thin_part_envelope`, `test_ctrl_TE_A5_tight_link_bbox`.
- Red first, before the probe edits (MEASURED):
  - K1 control: in_hi_c IndexError, synthetic 1 mm washer IndexError, empty shape OverflowError.
  - A5 control: the NURBS sphere's loose box is 40.000 out (BoundBox x -80.0 against the tight -40.0); TE-A5 fires "off the record plus the join by 40.000".
- After the edits: 2 passed (MEASURED).
  - in_hi_c 15075.614 against in_hi_b 15076.794 mm3 (MEASURED).
  - The synthetic washer is 7539.822 against the exact 7539.822 (MEASURED).
  - The empty shape raises ValueError naming `empty_shape`.
  - The moved sphere fires at 0.050.
  - Sibling tolerance 5 mm3 (DERIVED: discretize deflection 0.01 x 2 pi x 70 x 1 mm = 4.4 mm3). The first try at 1.0 mm3 read 1.18.

### Clash rerun

| Run | Start | PID | Log | Expected finish | Exit | Sentinel |
|---|---|---|---|---|---|---|
| probe_topend_clash r2 | 22:33:07 | win 27692 | `research/quinn/cr_scratch/step12.6.6_asm/logs/clash_s6_r2.log` | 23:45 to 01:00 (DERIVED: 40 min envelope stage at the first run, midpoint sampling about doubles it, plus pairs) | | |

Stops as before; watchdog log `research/quinn/cr_scratch/step12.6.6_asm/logs/clash_s6_r2_watch.log`.

Progress (MEASURED): 00:54 still running; envelope stage done about 23:56; log grew to 111 kB by 00:44 (pair stage, OCC 'hasher mismatch' warnings); CPU 18257 s, 0.7 GB. Revised expected finish before the 02:33 4 h stop.

R-S6-4 (01:55): the 4 h stop moved to 8 h (06:33). The watchdog was restarted with the new deadline; the clash process kept running (win 27692, CPU 47861 s at 01:55:13, 0.7 GB, MEASURED). The other stops are unchanged: 30 min with no CPU growth, 40 GB. Partial results: the probe writes `results/topend/clash.json` only at the end (TOPEND_CLASH_OK) or on a crash (TOPEND_CLASH_FAIL with the traceback). It writes no partial pair results and prints no stage lines (MEASURED, probe_topend_clash.py main).

### Clash r2 stopped at 8 h

- 06:33:19 the watchdog killed win 27692 at the 8 h stop (R-S6-4). CPU 197057 s, 0.71 GB, no stall (MEASURED).
- The log stopped growing at 00:44, so the run was in the pair stages.
- No clash.json was written; `results/topend/clash.json` is still the 22:20 TOPEND_CLASH_FAIL file. No pair results exist from r2.
- The driver had no stage lines, so where the time went is not known.

### R-S6-5 stage lines, checkpoint, resume

- Patch `C:/Users/Quinn Morley/AppData/Local/Temp/claude/s/548801345784/scratchpad/patch_rs65.py`, written during r2 and applied after the kill.
- `probe_topend_clash.py`:
  - TOPEND_CLASH_STAGE lines with elapsed seconds: after the load, per pose, per top-end instance at each pose, per top-end instance between poses, and after access.
  - `Ckpt` writes JSON lines to TOPEND_CLASH_CKPT (default `<out>.ckpt.jsonl`). The header fingerprints join_dz, pose dz, floors, the te and Sean id lists, the te FCStd and Sean assembly mtimes, and the cache and assembly paths.
  - Every exact pose pair and every between-pose row is appended and flushed as it lands. Box-skipped pairs are recomputed.
  - `--skip-done` or TOPEND_CLASH_SKIP_DONE=1 reuses rows under a matching header. A torn last line is dropped.
  - clash.json gets a `checkpoint` block: reused and new rows.
  - TOPEND_CLASH_DIE_AFTER=N calls os._exit(3) after N new rows. It is used by the control only.
- Control `test_ctrl_TE_K_clash_resume_matches` in `tests/test_topend.py`:
  - Subset: te_rod, te_dowel_barrel and te_backcap_plate in a tmp cache.
  - Runs: uninterrupted; killed after 5 rows; resumed.
  - Pass: the killed run is not OK, the resumed run reused at least 5 rows, and its clash.json equals the uninterrupted one. Run time, timing, the checkpoint block and the cache path are left out of the comparison.
- Control red first (MEASURED): against the unpatched probe, "the killed run finished: no kill happened" (183.8 s). Patched: 1 passed (207.8 s).

### Clash r3 (R-S6-5 probe)

| Run | Start | PID | Log | Expected finish | Stops |
|---|---|---|---|---|---|
| probe_topend_clash r3 (TOPEND_CLASH_SKIP_DONE=1, checkpoint `results/topend/clash.json.ckpt.jsonl`) | 06:40:20 | win 20368 | `research/quinn/cr_scratch/step12.6.6_asm/logs/clash_s6_r3.log` | unknown; r2 ran 8 h without finishing; stage lines give the rate | 30 min without a stage line (log mtime), 40 GB, 8 h (14:40); watchdog `clash_s6_r3_watch.log` |
- r3 stopped 07:31:34 by the watchdog's 30 min stage-line rule (log age 30.9 min, CPU 4060 s, 0.55 GB) during the envelope load, which printed no stage line. Watchdog setup error, Engineer. No checkpoint rows existed yet.
- Fix: stage lines added per top-end instance as it loads, and before the Sean load.

| Run | Start | PID | Log | Expected finish | Stops |
|---|---|---|---|---|---|
| probe_topend_clash r4 | 07:31:52 | win 38840 | `research/quinn/cr_scratch/step12.6.6_asm/logs/clash_s6_r4.log` | load about 80 min (r2), pairs unknown | 30 min without a stage line, 40 GB, 8 h (15:31); watchdog `clash_s6_r4_watch.log` |
- R-S6-6 (08:13): the r4 watchdog was restarted without restarting r4.
  - While the last stage line is a "load te ... envelope" line, the stop is 30 min with no CPU growth; otherwise 30 min of log age.
  - 40 GB and 8 h are unchanged.
  - The first restart read the log with ReadAllText, which the shell's open redirect locks. The read fell back to the log-age rule. It was corrected to Get-Content -Raw within 1 min (MEASURED: envelope True at 08:13:10).
  - Envelope rate (MEASURED): te_planet_in about 7 min per instance (te_planet_in_090 at 1657.0 s, _162 at 2068.8 s).
  - If r4 dies: compute one envelope per (part, axis) and reuse it for instances at the same radius about z (R-S6-6). Not applied mid-run.
- r4 progress (MEASURED): envelope load done at 10209.9 s (planets about 7 to 12 min each; rings 10 to 12 min; sun shaft about 55 min). Sean load 13 s. Pose 'load' at 118 of 291 te instances in 90 s; checkpoint 1040 rows.
- r4 between-pose stage (MEASURED):
  - Each of the 12 box-bolt heads and 12 box nuts took about 6 min. te_drill_flange took 306 s. Most other instances took under 4 s.
  - te_nut_n23_090_0 started at 19241 s. It reached 148 of 152 fixed Sean rows at 13:13, with the tower rows at 774 measured samples each, and printed no stage line for 21 min.
- Watchdog change at 13:14, Engineer, outside any ruling; for the orchestrator to confirm or reverse.
  - A checkpoint row written to `results/topend/clash.json.ckpt.jsonl` now counts as progress, as a stage line does.
  - Reason: each row is a finished pair. Killing a run that is writing rows costs the 2 h 50 min envelope reload on resume, and gains nothing.
  - 40 GB and 8 h (15:31) are unchanged.
- R-S6-6 envelope reuse is staged at `C:/Users/Quinn Morley/AppData/Local/Temp/claude/s/548801345784/scratchpad/patch_rs66.py`; not applied mid-run.
  - It keeps one envelope per (part, spin axis, rotation-invariant key: volume, axial and radial vertex extents).
  - It caches each envelope as `<ckpt>.env/*.brep`, rebuilt when the part FCStd is newer.
- Projection at 13:24:
  - te_nut_n23_090_0 took 1409 s between poses (MEASURED). The 24 motor-box fasteners and 12 n17 heads remain; time goes to Sean's tower rows, 774 measured samples each.
  - At about 23 min each, the motor fasteners need about 11 h (DERIVED).
  - The 8 h stop (15:31) ends r4 after about 6 more. The resume then needs the envelope reload: about 1.5 h with R-S6-6 reuse, 2.8 h without (DERIVED). The remaining fasteners after that need about 9 h.
  - Orchestrator decision: let it run, or rule on the between-pose cost for the motor fasteners against Sean's tower.
- r4 stopped at 15:32:38 by the 8 h stop (CPU 176218 s, 0.67 GB). Last stage: between te te_head_n23_090_2 at 27376 s. Checkpoint 22,623 rows (MEASURED).
- R-S6-6 applied after the kill (patch_rs66.py).
  - First check: the resume control went red. "resumed clash.json differs in ['findings', 'pairs']": the resumed run read envelopes back from BREP, while the fresh run used the in-memory shape.
  - Fix: the freshly built envelope is also read back from its BREP before use. Control green (1 passed, 171.7 s); K1 thin-part control green (MEASURED).
  - Caveat: r4's checkpoint rows for rotating parts were computed with in-memory envelopes, and r5 reuses them. The envelope geometry is the same; only BREP round-trip noise differs.

| Run | Start | PID | Log | Expected finish | Stops |
|---|---|---|---|---|---|
| probe_topend_clash r5 (resume, R-S6-6) | 15:39:50 | win 44788 | `research/quinn/cr_scratch/step12.6.6_asm/logs/clash_s6_r5.log` | envelopes about 1.5 h, then about 30 motor fasteners at 23 to 33 min each, then the rest: about 15 to 18 h (DERIVED); the 8 h stop at 23:39 ends it first | 30 min without a stage line or checkpoint row (CPU rule during envelopes), 40 GB, 8 h; watchdog `clash_s6_r5_watch.log` |

- Another FreeCAD job not started by the Engineer is running: win 31432 `build_parts/pd_top_ring.py`, started 15:37:26, parent 36320. Left alone.

### r5 stopped by the Engineer: Sean's assembly moved

- Envelope load 4347 s with R-S6-6 reuse; it was 10210 s in r4 (MEASURED).
- r5 loaded Sean's assembly at 16:52 with 274 Sean instances: assembly file 11:40, Sean commit 6bdb0a6, legs (MEASURED, checkpoint header).
- r4's checkpoint header held 271 (8.75.18, cb97201, the R-S6-3 pin). The header mismatch made `Ckpt` start a new file. r4's 22,623 rows were overwritten. Design flaw, Engineer: a mismatched checkpoint should be moved aside.
- 17:00: Sean's `output/step8/jig_assembly.FCStd`, `parts_cache/step8/*` and `results/probes/step8_assembly.json` were rewritten again. The probe now lists 279 links (MEASURED). Sean commit b690fda: stand saddle 2.
- r5 (win 44788) was stopped at 17:12. Its results would be against a superseded Sean state that also differs from the 271-link te_assemble ledger and `jig_with_topend.FCStd`.
- r5's 16,524 rows are saved as `results/topend/clash_r5_sean274.ckpt.jsonl` (Sean 274 state); they cannot be reused against 279.
- Other FreeCAD jobs not started by the Engineer were running: win 31432 `build_parts/pd_top_ring.py` (15:37), and win 3864 and win 45196 (16:52).
- Not run yet: probe_topend with R-S6-2 `link_bbox`, `-m s4`, `-m s6`.

### Clash cost (MEASURED)

| Stage | Time |
|---|---|
| Envelopes | 4347 s (R-S6-6 reuse, BREP cache) |
| 5 poses | about 650 s in all |
| Between poses, most instances | under 4 s each |
| te_drill_flange | 306 s |
| 12 box heads and 12 box nuts | about 6 min each |
| Motor-box fasteners (n23 heads and nuts) | 23 to 33 min each against Sean's tower rows (774 measured samples per tower instance) |

Full run, fresh, by sum: about 15 to 18 h (DERIVED). The envelope BREP cache now exists in `results/topend/clash.json.ckpt.jsonl.env/`, so a later run skips most of the 4347 s.

### Needed from the orchestrator

1. Re-pin to Sean's current assembly (279 links, b690fda) and confirm it is stable, then rerun te_assemble (join_dz against N5) and the clash sweep from zero.
2. A ruling on the run length: about 15 to 18 h with 8 h stops and resume. Alternatively, a cheaper between-pose rule for the motor fasteners against Sean's tower.
3. Confirm or reverse the 13:14 watchdog change (checkpoint rows count as progress).
4. Approve moving a mismatched checkpoint aside instead of overwriting it.

### R-S6-7, R-S6-8, R-S6-9 (code only; no te_assemble, no clash run)

- R-S6-7, `probe_topend_clash.py`:
  - New `swept_bound`: one distToShape against the instance at both stroke ends plus every face extruded over the stroke. It returns None when the fixed part's box lies inside the swept box, and the pair is then sampled.
  - `between(..., floor=G_MIN)` skips sampling when the bound is at or over the floor; the driver passes `floor=g_min`.
  - Control `test_ctrl_TE_K3_swept_bound`, with builder entry `s6_swept_bound`. Red first: "between() got an unexpected keyword argument 'floor'". Then green.
  - Green results: the clear pair reads min 30.0 with 0 samples. The pairs at 9 and on the path match the old sweep in min, dz_at_min, measured, coarse samples and overlap.
- R-S6-8: checkpoint rows count as watchdog progress. Confirms the 13:14 change; the watchdog scripts are scratch files.
- R-S6-9: `Ckpt` moves a checkpoint it does not reuse to `<name>.aside-<time>-<k>`; it never overwrites one. Control `test_ctrl_TE_K_checkpoint_mismatch_moved_aside`: red first (0 files moved aside), then green. Both new controls: 2 passed, 43.9 s (MEASURED).
- The full `-m s6 -k ctrl` regression run was stopped unfinished when the cancellation arrived.
- No FreeCAD job of the Engineer's is running; win 3864 `build_parts/pd_top_ring.py` is not the Engineer's. No watchdog is running.

clash sweep cancelled by Quinn 2026-12-11
