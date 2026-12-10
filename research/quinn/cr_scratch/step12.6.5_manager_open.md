# Step 12.6.5 open (The Manager, 2026-12-10)

Basis: gameplan Current step, 12.6.4/12.6.5 entries, recipe row 746, progress rows "12.6.4 P4e ruling" to "sync with Sean"; step12.6.4_designer_completeness.md (PASS on recheck); step12.6.4_P4e_probe_speed.md (runs 1 to 9); accumulator (Software Engineer, Engineer); LLM-PLM 5.2.1, 7.6; tests/test_topend.py TE-B9 to TE-B11; build_parts/step8pd.py.

## 1. Scope and done

12.6.5: production build of the 35 top-end parts (fits, counterbores, chamfers, nut pockets, dowel holes, hole forms), one STEP per FCStd in `output/topend/`, preflight (5.2.1). By human direction the shared probes moved here from 12.6.4 and run first (Phase A).
Done (gameplan): `-m s5` green: TE-B9 (FP-5, FP-6 volume and bbox), TE-B10 (FP-9 STEP parity: xor ≤ 1e-5 of STEP volume, centre of mass and bbox min within 1e-3), TE-B11 (every `pd_te_*.py` and `te_assemble.py` call preflight before newDocument by AST; stored ParamsSha256 equals the current slice); `-m s4` rerun green on the production FCStds: TE-H2, TE-H3, TE-B1 to TE-B8, TE-B12, TE-B13, TE-B14, TE-B15. All `ctrl_` green. Outputs: production `parts_cache/topend/*.FCStd`, `output/topend/*.step`, fresh `results/probes/topend.json` and `topend_fcstd.json`.

## 2. Phase A (now): Software Engineer probe sequence

Order (one FreeCAD job at a time; nothing else in FreeCAD meanwhile; freecadcmd `C:\Users\Quinn Morley\AppData\Local\Programs\FreeCAD 1.1\bin\freecadcmd.exe`):
1. `make_topend_controls.py` (sentinel TOPEND_CONTROLS_OK), then `pytest tests/test_topend.py -k ctrl_`. All green, count stated (69 plus the mesh_c3 control).
2. `probe_topend.py` (P4e to P4g, 90 declared fits, guard 180 s) → `results/probes/topend.json`, sentinel TOPEND_PROBE_OK, TOPEND_STAGE lines.
3. Sean's `probe_step8_fcstd.py` with STEP8_FCSTD_CACHE=parts_cache/topend, STEP8_FCSTD_OUT=results/probes/topend_fcstd.json, STEP8_FCSTD_STEP=output/topend → sentinel STEP8_FCSTD_PROBE_OK. FP-9 reads MISSING (no STEP yet): expected.
4. `pytest -m s4`, then `pytest -m s5` (baseline red for Phase B).
5. C3 mesh source table: the 16 PSRU `mesh_c3` fits, each with source path, `c3_fits.json` mtime against both part FCStd mtimes, overlap, least flank, fresh yes/no.

Stop rules:
- Launch record per job, first in the run file: PID, log path, start time, expected finish.
- probe_topend: stop at no new TOPEND_STAGE line for 30 min (longest gap in run 9: 326 s at sweep start; guard 180 s), at 40 GB working set, or at 4 h wall. Exit without sentinel = crash.
- Sean's probe: no time cap (ruling 12.6.4); stop at 40 GB or zero CPU delta over 15 min; checkpoint note at 3 h. Exit without sentinel = crash.
- Liveness check every 10 to 15 min: last sentinel or stage line, log mtime, CPU seconds delta, working set.
- A guard timeout leaves the pair in `internal.unresolved`, named; no restart for it. Any restart, probe edit, test edit or fit-list edit: stop and return with the proposed amendment and its control. The orchestrator rules.
Expected wall time: probe_topend 1 to 2.5 h (run 9's six timeouts are now declared fits), Sean's probe 1 to 3 h (12.6.4: 60 min and 20.6 GB unfinished), pytest minutes. Total about 2.5 to 6 h.
Pass: controls green; both sentinels present; `topend.json` run_started_epoch later than the newest `parts_cache/topend/*.FCStd` mtime; stage `assembly` reached; `internal.over` empty; `internal.unresolved` empty or each pair named; all 90 fits within their stated gap; s4 and s5 read with every red named by test id, reason and owning lane. Reds are findings for the orchestrator; the SE fixes no part.
Writes: `research/quinn/cr_scratch/step12.6.5_se_probe.md` (launch records, run table continuing from run 10, stage times, s4/s5 tallies, mesh source table); logs in `research/quinn/cr_scratch/step12.6.5_probe/logs/` (controls, probe_topend, probe_fcstd, pytest_s4, pytest_s5); probe JSON at their default paths. No commit.
Returns: 10 lines or fewer: sentinels, wall times and peaks, over/unresolved counts, fit result, s4 and s5 pass/red counts with red ids, stale mesh_c3 pairs, any proposed amendment.

### Spawn prompt (send as-is; resume agent a6c8a3e29b25c243a if live, else spawn fresh)

> You are The Software Engineer (operational_guide A.12.3). Joe Friday rules from CLAUDE.md. Repo C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig. Do not edit CLAUDE.md, research/sean/, params.yaml, build_parts/, parts_cache/, tests/ or tests/probes/. Do not commit.
> SESSION HISTORY: You wrote the 12.6.0 top-end plan (63 tests, 0.01 mm3 gate, TE-K1 counted coverage) and the 12.6.1 red suite (126 collected), Amendments 12.6.1 A1 to A9 and 12.6.4 (probe Body fix, P4 rotates_axis, P4a spin_axis), P4d clipped gear commons, P4e GearTree leaves and stage log, P4f distance-first gear pairs, P4g declared fits (`tests/probes/topend_fits.json`, 90 fits, 16 PSRU meshes as mesh_c3 from `results/topend/c3_fits.json`). Runs 1 to 9 are in `research/quinn/cr_scratch/step12.6.4_P4e_probe_speed.md`; run 9 passed the pinion stretch and stopped at 2207 s on six planet_in mesh timeouts, now declared. Weakness on record: three tests placed parts without re-deriving from source (12.2 T3D-2, 12.4 T3D-4, 12.6.0 TE-M7); probe measurement positions caused most first-run failures at Step 6. Rule: review every amendment before the dependent run. Human rulings 2026-12-10: declared fits (stub shafts in pinion D bores, rings in the cup bore) are checked by diameter, not as clashes; overlap checks are low priority.
> TASK: Phase A of step 12.6.5 as written in `research/quinn/cr_scratch/step12.6.5_manager_open.md` section 2: order 1 to 5, the stop rules, pass criteria, the files to write and the 10-line return. Run every FreeCAD job in the background, one at a time, and log sentinel lines. If a probe, test or fit-list defect appears, stop and return the proposed amendment with its control; do not apply it.

## 3. Phase B (held for the human's go after Phase A returns)

Production features per lane (from the Designer notes and LLM-PLM 7.6):
- B1 (a9ddd14a7c4e750c5): te_support_box print-roof hole forms on the horizontal tube bores Ø16 and motor pilots Ø38.1 / Ø22; bushing press fit in the tube; lead-in chamfers; pad hole counterbore or nut-pocket clearance on the M6 and M5 A/F. te_stub_shaft: one make route for the Ø3 cross hole (record says shop, lane C2 says hand-drilled through hub and stub at assembly); the Engineer picks one and records it.
- B2 (aa673f54da256b4ea): te_iris_flange hex pocket fit on the 16 A/F rod, Ø4 dowel holes, Ø3 cross-pin hole; carrier_out_top countersinks hold; bought pins, dowels and proxies unchanged.
- C1 (ab461f9f1da5e4f4e): te_backcap_cup and _plate print-roof form on the horizontal Ø4 barrel-dowel holes (D-2); cup M6 nut pocket clearance; bed-face chamfers; spacers.
- C2 (aea320e6dc5137782): pinion D-bore fit (zero clearance on the stub, human 2026-12-10) and bore lead-in chamfer; drill flange counterbores Ø11 x 6 hold; bevel bed-face chamfers clear of the teeth.
- C3 (ade0ad4452ebb2ea5): planet bores on pins Ø20 / Ø16, spider pin holes, spider_out rim nut pockets, sun hex socket fit. Gear parts take only the features that change function, as 5.2.1 Additive edits on the existing FCStd with booleans clipped to the feature region; a gear with no needed feature keeps its FCStd (keeps `c3_fits.json` fresh, saves up to 4 h of builds at 15 to 45 GB).
Dowels and pins stay line-to-line press fits (project practice; no feature added).
Order:
1. Lanes author edits and write `step12.6.5_key_proposals_<lane>.md` in parallel (no FreeCAD, ≤ 9 agents). Params merge 8 by a77ada5c809c88599 (only params.yaml writer). Merge goes first: preflight stops on any divergence it cannot classify.
2. Serial FreeCAD queue: B2, C1, B1, C2, then C3 plain parts, then C3 gears one at a time alone (sun shaft last).
3. STEP export: `output/topend/<part>.step`, one solid per instance labelled with its id (FP-9 looks up instances by label; pattern `step8lib.export_part`). No top-end exporter exists; B2 owns a new `build_parts/te_export_step.py`. Gear STEPs one at a time.
4. SE: fit-list update where a declared gap changed; C3 clipped mesh check rerun if any C3 gear FCStd changed; Phase A sequence again (FP-9 xor on 19 gear instances is full-gear booleans: 40 GB cap holds); `-m s5`, `-m s4`.
5. Lanes write `step12.6.5_engineer_lane_<lane>.md` with free-body rows for any print-added arm.
Wave 2: the render requests (iris flange, cup, sun shaft, spider_out sections; box nut bosses; fastener heads) stay in 12.6.7, made from the production FCStds. Lanes re-render a part in 12.6.5 only where a production feature changes its picture (render mtime after FCStd mtime).

## 4. Risks and rule points

- R1 Phase A output goes stale when Phase B rewrites FCStds (TE-B12, FP-8). Phase A is worth the hours for the defects it finds before production and the first end-to-end probe; budget a second full run at the end of Phase B.
- R2 Gear rebuild cost (26 to 74 min, 15.6 to 44.5 GB each) and mesh_c3 staleness. Rule point: the orchestrator approves each gear FCStd change.
- R3 Sean's F-23 waits on `topend_assembly.step` (12.6.6); 12.6.5 is on his critical path. His C-14 TOL is 1.0 mm3 against our 0.01; the sweep stays at 0.01.
- R4 LLM-PLM 7.6 calls for a Designer production-quality gate; the 12.6.5 entry has none. Rule point: Wave 2 / TE-L8 at 12.6.7 serves as that gate, or a Designer pass closes 12.6.5.
- R5 A fit change moves a declared gap in `topend_fits.json`; TE-B8 reads it. The SE updates the list in the same amendment as the fit key.
Rule points for the orchestrator: (a) any probe restart, hang or crash in Phase A; (b) TE-B8 reds on undeclared unresolved pairs (declare or fix); (c) any proposed test or probe amendment; (d) the human's go for Phase B on the Phase A return; (e) each gear FCStd change; (f) Wave 2 as the production gate (R4); (g) the close: `-m s5` and `-m s4` green.
