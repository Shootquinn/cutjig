# Step 1.5 P0S-a, The Software Engineer: P10f DEPS check, D5 profile and rulings, selector ruling

Scratch: `D:\Unleashed Robotics\_scratch\cutjig\open15\p0sa\`.
- `live\` is a byte copy of `docs/sketches/` with `params.yaml` one level up. Every run below ran from a scratch tree. Nothing under `docs/sketches/` was written.
- Accept simulation `accsim\`. Branch-deletion trees `del_hook_live\`, `del_swap_acc\`, `del_all_live\`, `del_all_acc\`. DEPS run logs `deps_<tree>.txt`, walls `deps_times.txt`.
- Profiles: `prof\` (cProfile) and `instr\` (wall per wrapped function, no profiler).
- Prototype `proto\` (shared drawing cache), runs `full_proto_cold.txt`, `full_proto_warm.txt`, results `proto_cold_results.json`, `proto_warm_results.json`. Baseline `full_live.txt`, `live_baseline_results.json`. Comparison script `cmp.py`.

## Corrections to the brief

1. **The 30 s+ cost of a live-S2 control is the drawing build, and most of it is the S2 placer.** A warm worker runs K4-B19 in 10.1 s and K8-B49 in 8.3 s (MEASURED, `prof\*_warm`), against 83.2 s and 77.7 s in the P10f run. S2's `place_plan_labels` takes 51.4 to 60.5 s per build (MEASURED, `instr\`). Most of that is the rule (l) candidate test (`col_fail`, `_run_near_vis`, `angled_candidates`). K4 rule (l) in the check is 1.3 s per S2 control (MEASURED). So the jump after Design Notes 35 R1 comes from the R1 placer rule. The check's own rule (l) sampling is a small share.
2. **`draw_cache` misses far more often than "one build per worker".** Two causes (MEASURED, code read and `proto\` runs):
   - (a) `run_control` loads `builders.py` as module `fixture_builders`. `step14_fixtures`, `step14r2_fixtures`, `s3_fixtures` and `s4_fixtures` `import builders`. That makes two module objects per worker, each with its own `_DRAW_CACHE`.
   - (b) `submit_order` puts the longest prior controls first. Those are the cold live-S2 controls, so all 12 workers build S2 at once.
   - The P10f run holds 25 controls of 50 s or more. Each carries one or two S2 builds.
3. **Per-control row equality between two runs fails on K1-B3 as well as H1-B5.** The K1-B3 reason carries `s4_savefig_dpi_<pid>.py` (`step14r2_fixtures.py` l.378). My baseline differs from P10f on exactly those two reasons (MEASURED, `cmp.py`). K1-B3 also writes one file per worker per run into `wip/fixtures/k1/`, which holds 5 files in `docs/sketches/wip/` today (MEASURED).
4. **C: still holds Step 1.1 to 1.4 fixture temp folders**: 69 `s3_*` and 78 `k6_*` in `C:\Users\UR\AppData\Local\Temp`, 92 MB in total, dated 2026-11-24 to 2026-11-27 (MEASURED, `du`). D1 deleted the `deps_*` folders only. None of them is from this pass.
5. **`_tmp()` leak, measured in this pass:** `D:\...\_scratch\cutjig\tmp` grew from 2 to 44 entries over six DEPS-only runs, and to 143 after three full runs (MEASURED). That is F5-11, P0 R3.
6. **The P10f run of record reproduces:** full `--controls` on my `live\` copy gives 596/596, 470.4 s wall, 5211.4 control-seconds (MEASURED). P10f recorded 471.5 s and 5242.9. Rows are equal to P10f except the two temporary names in item 3.

## 1 P10f DEPS check

**Runs** (`--controls --only DEPS --jobs 6` per tree, two trees at a time; MEASURED):

| Tree | Change | Result | Wall |
|---|---|---|---|
| `live\` | none | Z 6/6, B 16/16 | 101.6 s |
| `accsim\` | s1 r10, s2 r11, s3 r9 marked superseded_by 11, 12, 10; planted accepted r11, r12, r10 (copies, rev changed); live `deps_exempt.json` set to `{}` | Z 6/6, B 16/16 | 97.2 s |
| `del_hook_live\` | guard: the live-record hit branch removed (`if False:`) | B15 red (clean, 0 issues); others match | 106.1 s |
| `del_swap_acc\` | accept simulation; guard: the frozen-exemption swap removed | 15 red: Z, Z3, B1 to B13 (live empty exemption read: "deps not recorded", extra issues) | 105.2 s |
| `del_all_live\` | whole guard removed (`_frozen` returns fn) | Z6, B14 (23 issues: 22 unguarded plus BX), B15 red | 87.3 s |
| `del_all_acc\` | accept simulation, whole guard removed | 18 red: Z, Z3, Z6, B1 to B15 | 87.4 s |

**Per control** (plant; premise held by frozen tree F, guard G, lint L):

| ID | Plants | F | G | L |
|---|---|---|---|---|
| DEPS-Z | refreshed S3 r7 with deps in a temp tree, S1 r8 and S2 r9 exempt | yes | swap | — |
| DEPS-Z2 | live `s3` run with `--docs-dir` on frozen s1 r8, s2 r9; checks deps spec, script, spec_read, certifiers | yes | hook | — |
| DEPS-Z3 | S3 r7 without deps reads exempt through its entry's deps | yes | swap | — |
| DEPS-Z4 | live `s2` run on frozen records; certifier s1 r8 plus mass report file | yes | hook | — |
| DEPS-Z5 | live `s4` stub run, rev 0; `spec_read` holds `s3_spec.yaml` (spec SHA read live, a spec, not a record) | n/a | hook | — |
| DEPS-Z6 | lint on the live manifest and `deps_tree/` | yes | — | yes |
| DEPS-B1 | S1 r9 accepted over r8 (S3 with own deps): certifier superseded, 2 | yes | swap | — |
| DEPS-B2 | s1 r8 edited: certifier SHA, 2 | yes | swap | — |
| DEPS-B3 | `class: C` to `G` in temp s3 spec | yes | swap | — |
| DEPS-B4 | one comment byte in temp s3 script | yes | swap | — |
| DEPS-B5 | s4 r1 accepted without deps | yes | swap | — |
| DEPS-B6 | S1 r9 without deps, no S3 | yes | swap | — |
| DEPS-B7 | s1 r8 unaccepted: no certifier record, 2 | yes | swap | — |
| DEPS-B8 | s3 spec renamed | yes | swap | — |
| DEPS-B9 | S3 r8 over exempt r7, no deps | yes | swap | — |
| DEPS-B10 | S3 r7 exempt, S1 r9 over r8: exemption route, 2 | yes | swap | — |
| DEPS-B11 | nut_a theta index in s1 and s2 specs: spec_read, 4 | yes | swap | — |
| DEPS-B12 | mass report edited: certifier file, 1 | yes | swap | — |
| DEPS-B13 | S3 r7 exemption by name alone | yes | swap | — |
| DEPS-B14 | manifest plus an unguarded DEPS entry | — | — | yes |
| DEPS-B15 | guarded fixture opens live `s3_checks_r7.json` (the open is the plant) | — | hook | — |
| DEPS-B16 | frozen s1 r8 edited in a temp copy: 2 exemption SHA mismatches | — | — | yes |

- Every DEPS fixture takes its records from `deps_tree/`. Every SHA in the frozen exemption names a file that is in `FROZEN_RECORDS` or `FROZEN_INPUTS` (MEASURED).
- The frozen exemption is byte-equal to today's live one (MEASURED, `cmp`). So on the live tree the swap is a no-op.

**FIX 1 (the swap branch has no control red on today's tree).**
- Deleting the swap leaves all 22 DEPS controls matching on `live\`. They go red only in my accept simulation.
- The rule is that a branch needs a control red by deletion on the code as it stands, and the swap has none.
- Add DEPS-Z7, guarded: set `cs.DEPS_EXEMPT = {}` (a planted empty live exemption, the post-accept state), call the guarded `deps_z3_s3_exempt`, then restore. Expected clean.
- Show it red with the swap line deleted: it fires "s3_checks_r7.json: deps not recorded".

**NOTE 1.** The hook sees `open` events only. A DEPS fixture that branched on `Path.exists`, `stat` or `glob` of a live record would pass the guard. No fixture does that today (code read). P0 R5 (live-record guard over every control) should reuse this hook and state the same limit.

**NOTE 2.** DEPS-Z2, Z4 and Z5 print the whole sketch run into the controls log. That costs nothing, but it buries the control lines.

**Verdict: FIX 1** (DEPS-Z7). Everything else in P10f holds: 22/22 live, 22/22 accept simulation, guard deletion reds as tabled.

## 2 Profile tables

Source: P10f run of record, `docs/sketches/wip/fixtures/controls_results.json`, 596 controls, 5242.9 control-seconds (MEASURED).

**Per family** (families of 1 percent or more; the 33 others total 1.8 percent):

| Family | Controls | Z / B / smoke | Control-seconds | Share |
|---|---|---|---|---|
| K8 | 151 | 23 / 128 / 0 | 2164.6 | 41.3 % |
| K4 | 78 | 14 / 64 / 0 | 1887.4 | 36.0 % |
| K7 | 57 | 19 / 38 / 0 | 289.5 | 5.5 % |
| DEPS | 22 | 6 / 16 / 0 | 163.2 | 3.1 % |
| S3-3 | 18 | 1 / 17 / 0 | 159.7 | 3.0 % |
| S4-3 | 9 | 1 / 8 / 0 | 143.2 | 2.7 % |
| K5 | 85 | 9 / 76 / 0 | 124.3 | 2.4 % |
| ALL (smoke) | 4 | 0 / 0 / 4 | 112.2 | 2.1 % |

By fixture module: `builders.py` 258 controls 2016.0 s; `step14_fixtures.py` 75, 1140.1 s; `s3_fixtures.py` 127, 917.9 s; `step14r2_fixtures.py` 29, 629.6 s; `s4_fixtures.py` 75, 510.9 s. The distribution is 370 controls under 5 s, 83 at 5 to 10 s, 79 at 10 to 20 s, 39 at 20 to 50 s, 22 at 50 to 100 s and 3 at 100 s or more. The 64 controls of 20 s or more hold 3143 control-seconds, 60 percent (MEASURED).

**The 30 slowest** (P10f seconds, MEASURED):

| # | ID | Family | s | Fixture | Planted |
|---|---|---|---|---|---|
| 1 | K4-B18 | K4 | 170.4 | `k4_b18` | tie a label anchored on its phantom line under a planted nearer disk (row lid; spec_mut, second S2 build) |
| 2 | DEPS-Z4 | DEPS | 106.4 | `deps_run_s2` | live s2 run writes certifier s1 r8 with the mass report |
| 3 | K4-Z9 | K4 | 105.9 | `k4_l_live_edges_refs` | live S1, S2, S3: 0 reference-line, leader, premise firings |
| 4 | K4-Z13 | K4 | 87.7 | `k4_l_relief_live` | live S1 height_target and S2 slot_line_c relieved |
| 5 | K8-B35 | K8 | 84.0 | `k8_b35` | ties without plan_style stand_in (spec_mut) |
| 6 | K4-B19 | K4 | 83.2 | `k4_b19` | S2 r7 leaders on drill_tube, base_plate, drill_head |
| 7 | K4-B16 | K4 | 83.2 | `k4_b16` | gear outline as an open C |
| 8 | K4-B17 | K4 | 83.0 | `k4_b17` | ring label 0.028 outside tie a |
| 9 | K4-B35 | K4 | 82.8 | `k4_l_plan_edge` | plan part edge: ring quad beside frame_upper_c leader |
| 10 | K4-B12 | K4 | 82.8 | `k4_b12` | descent-stop label on the r4/r5 leader |
| 11 | K4-B63 | K4 | 82.2 | `r1_s2_b` | base_plate leader 8 px above a gridline |
| 12 | K4-B7 | K4 | 82.1 | `k4_b7` | sightline label at the r1 point |
| 13 | K4-B34 | K4 | 79.4 | `k4_l_plan_ref` | plan reference line beside frame_upper_c leader |
| 14 | K8-B51 | K8 | 79.3 | `k8_b51` | sector alpha 0.95 before the renderer (patched module) |
| 15 | K8-B34 | K8 | 78.8 | `k8_b34` | rail top in the +Y notch dashed only |
| 16 | K4-B15 | K4 | 78.5 | `k4_b15` | drill_head label without suffix (spec_mut) |
| 17 | K8-B41 | K8 | 77.8 | `k8_b41` | stand_in without owner (spec_mut) |
| 18 | K8-B42 | K8 | 77.8 | `k8_b42` | stand_in_owner tbd (spec_mut) |
| 19 | K8-B49 | K8 | 77.7 | `k8_b49` | sector fill alpha 0.95 |
| 20 | K8-B50 | K8 | 77.6 | `k8_b50` | sector fill alpha 0.6 |
| 21 | K4-B53 | K4 | 74.9 | `k4_l_relief_area` | slot_line_c declared an area row |
| 22 | K8-B48 | K8 | 61.3 | `k8_b48` | renderer bypassed for the ring |
| 23 | K4-B55 | K4 | 55.6 | `k4_l_relief_back` | slot_line_c leader back over its own ink |
| 24 | K4-B56 | K4 | 55.0 | `k4_l_relief_slant` | slot_line_c ink slanted |
| 25 | K4-B51 | K4 | 54.6 | `k4_l_leader_plan` | plan: second leader beside a leader |
| 26 | DEPS-Z2 | DEPS | 43.2 | `deps_run_s3` | live s3 run writes deps |
| 27 | K8-B116 | K8 | 39.0 | `occl_sign_s4_b` | S4 pre-change occluder test |
| 28 | K8-B127 | K8 | 36.6 | `converse_hatched_area_b` | S4 liner hatched pieces clipped past the outlines |
| 29 | S4-FULL | ALL | 35.2 | `full_draw` | S4 smoke |
| 30 | K8-B117 | K8 | 34.6 | `occl_sign_s3_b` | S3 pre-change occluder test |

**Where the time goes, the 5 slowest.** Each control ran in a fresh process, with no profiler, with wall measured per wrapped function, inclusive (MEASURED, `instr\`):

| Control | Wall | Drawing build | of which placer `place_plan_labels` | `angled_candidates` | `_run_near_vis` | Check(s) | YAML parse |
|---|---|---|---|---|---|---|---|
| K4-B18 | 163.2 | S2 x2: 154.9 | 145.6 | 51.5 | 38.1 | K4 6.6 | 2.4 |
| DEPS-Z4 | 97.3 | s2 run (script + K1 to K9 + S2-x) | 56.9 | 21.6 | 13.4 | K4 7.9, K7 5.1, K8 5.1 | 4.8 |
| K4-Z9 | 95.5 | S2 63.5, S3 18.9, S1 7.1 | 73.6 (S2, S3) + S1 `place_labels` 5.7 | 23.5 | 18.7 | rule (l) 1.7 | 4.2 |
| K4-Z13 | 72.5 | S2 57.9, S1 10.2 | 54.2 + S1 8.0 | 21.5 | 13.3 | rule (l) 1.4 | 3.1 |
| K8-B35 | 70.6 | S2 64.3 | 60.5 | 20.8 | 15.9 | K8 4.8 | 2.4 |
| K8-Z8 (reference, cold S2) | 60.0 | S2 54.9 | 51.4 | 19.8 | 11.7 | K8 3.5 | 2.4 |
| K4-B19 warm (S2 cached) | 10.1 | 0.07 (copy) | 0 | 0 | 0.2 | K4 6.0 (leader_issues 5.8, row_visibility 4.0, collinear 1.3) | — |
| K8-B49 warm | 8.3 | 0.2 | 0 | 0 | 0 | K8 8.1 (cover_issues 4.6) | — |

- **Drawing.** The S2 build is 55 to 64 s, and the placer is 88 to 94 percent of it. A cold S1 build is 9.4 s, S3 16.6 s and S4 14.5 s (MEASURED, `bt_*.txt`, 4 at once).
- **Placer.** In the cProfile tottime of K8-B35, the placer's rule (l) candidate test (`col_fail`) is 56.5 s cumulative (profiled), and `math.hypot` makes 4.18 M calls, `_pt_seg` 4.02 M and `_angle_off` 1.90 M. In `angled_candidates`, the thin-face search runs `_pt_seg` from each candidate anchor to every ink edge.
- **Rule (l) in the check.** 1.3 to 1.7 s per control.
- **Renderer** (`render_plan`, `region_split`): 3 to 8 s per build.
- **K8 clauses** (`cover_issues`): 2.8 to 4.6 s per S2 control. On S3 and S4 the K8 check is 13 to 17 s (K8-B68 16.6, S4-3-B4 13.4).
- **YAML.** 2 to 5 s once per worker (parse cached by SHA).
- **Imports.** 3.3 to 4.2 s once per worker.
- The cProfile files put about 49 s on one `get_text_width_height_descent` call. The unprofiled wall does not show it, so it is a profiler attribution artifact and is excluded.

**Prototype of a drawing cache shared across workers** (`proto\fixtures\builders.py`, scratch only):
- Blobs are files keyed by the cache name, the SHA-256 of the cache's files, and the bytes of `sketch_common.py`, `check_stack.py`, `builders.py` and the drawing modules.
- One builder per key, under an `O_EXCL` lock.
- A module holding a closure among its callables (the `k8_b51` patch) bypasses the disk cache.

| Run (12 jobs, MEASURED) | Matched | Control-seconds | Wall |
|---|---|---|---|
| baseline `live\` | 596/596 | 5211.4 | 470.4 s |
| prototype, cache empty at start (workers wait on the lock) | 596/596 | 3840.2 | 326.9 s |
| prototype, cache filled (steady state: one build per run done ahead) | 596/596 | 3347.4 | 285.5 s |

- Rows are equal to the baseline on id, expected, observed, reason and match, except the H1-B5 and K1-B3 temporary names (Corrections 3).
- K4 fell from 1942.8 to 626.6 control-seconds. K8 fell from 2039.5 to 1594.6.
- What remains above 50 s is the S2 rebuilds the cache cannot serve: K8-B35, B41, B42, K4-B15 and K4-B18 (spec_mut), K8-B51 (patched), plus DEPS-Z4 and DEPS-Z2.

## 3 Rulings

The prune test: a control whose plant hits the same defect on the same branch and fires on the same reason substring as another. I tested every B pair of a family whose reason substrings each appear in the other's observed reason with equal planted counts (22 pairs, `cmp` scan), plus the duplicate-reason groups.

**(a) Prune: 0 deleted.**

| Candidate | Ruling | Reason |
|---|---|---|
| K4-B53 / B54 / B55 / B56 | keep | FIX L3 relief terms 1 to 4: each B removes one conjunct of the relief |
| K4-B50 / B51 / B52 | keep | leader family in side, plan, section: rule scope by view |
| K4-B35 / K4-B48 | keep | plan part edge from a filled quad against an unfilled dashed clipped outline: artist-kind branch (Design Notes 35 R4, TP1.4-1) |
| K7-B36 / B37 / B38 | keep | side S1, section_xz S3, section_yz S4: separate view mappings |
| K5-B49 / K5-B63 | keep | untagged piece against named piece moved (poly_match premise) |
| K5-B60 / B69 / B70 | keep | body deleted, relief piece deleted, spec wing too wide: three terms |
| DEPS-B1 / DEPS-B10 | keep | S3 with its own deps against S3 through the exemption's deps |
| S4-3-B3 / S4-3-B8 | keep | B8 needs both offsets (between-order product) |
| K8-B41 / K8-B42 | keep | owner missing against owner 'tbd' (two lint branches) |
| P0S pairs (K7-B31/B34, RPT-B1/B5, S3-3-B2/B8, K7-B4/B8, K8-B1/B8, K3-B8/B9, K8-B39/B49) | keep | P0S reasons stand; K8-B49's 77.7 s is a cold build (8.3 s warm) |

Expected saving from pruning: 0 control-seconds. Deleting one member of every group above would cut 512 control-seconds at P10f prices, most of it cold-build time that b1 removes. After b1 it would be 160 (DERIVED: 21 controls summed from `p10f_controls_results.json` and `proto_warm_results.json`).

**(b) Speed up, rows equal.**

| # | Item | Expected saving (control-seconds) |
|---|---|---|
| b1 | One drawing build per run across workers, plus one `builders` module per worker, plus prebuild-first scheduling (section 6, item 1) | 1864 measured at steady state (5211.4 to 3347.4). 1371 measured with lock waits (to 3840.2). The ruling counts about 1750 (DERIVED, prebuild tasks overlap cheap controls) |
| b2 | S2 / S3 / S4 placer, same placements: (i) per-line bbox and direction precomputed once in `col_every`, bbox reject before `_angle_off` and `seg_distance`; (ii) the per-row line filter in `col_fail` cached per row, today `collinear_lines(every=...)` is called 1012 times a build; (iii) `_run_near_vis` sampled with numpy on the same `t = k / (n - 1)` grid; (iv) `angled_candidates` thin-face search restricted to edges whose bbox lies within 1e-6 of the anchor | Placer time left after b1: 6 S2 rebuilds about 330, S3 / S4 spec_mut rebuilds about 300, DEPS-Z2 / Z4 / Z5 about 75; total about 700 (DERIVED from `instr\`). At a 75 % cut (ASSUMED), about 525. It also cuts `s2 --rev 11` (73.9 s, placer about 57 s) and every selected run |
| b3 | `prior_seconds` orders by warm seconds (row field `build_seconds`, the time inside a drawing build, subtracted) so live-drawing controls stop leading the queue | in b1 (the 41 s gap between the cold and filled prototype runs) |

Rejected as (b):
- **Plants on reduced fixtures.** The live-S2 Bs plant on the drawing of record. A reduced figure changes D and R per Axes (`collinear_scale`), the measured runs and the reasons, so the rows stop being equal. That is a re-plant, and after b1 the warm cost is 8 to 10 s.
- **Memoised rule (l) geometry across B controls.** Each B mutates its copy. The unmutated geometry is 1.3 s per S2 control, and after b1 nothing is left to win.

**(c) Keep (no change):**
- DEPS-Z2, Z4 and Z5 run the full sketch run, because their premise is that a real run records deps. b2 cuts them.
- The fast tier (P0S rule) stands.
- The K7 cost on S1 (10 to 11 s per control) and the K8 cost on S3 and S4 (13 to 17 s per control) are the checks themselves. Making them cheaper means changing what they compute.

Counts: prune 0, speed up 3 (b1 to b3; b2 has four parts), keep 3 lines, covering 26 candidate controls in the table plus the P0S pairs.

## 4 Projection against 200 s

| Manifest | Control-seconds | Wall at 12 jobs |
|---|---|---|
| P10f, today | 5211.4 to 5242.9 (MEASURED) | 470.4 to 471.5 s (MEASURED) |
| today plus b1 | 3347.4 to 3840.2 (MEASURED, prototype) | 285.5 to 326.9 s (MEASURED); about 290 s with prebuild scheduling (DERIVED) |
| today plus b1, b2 | about 2950 (DERIVED: 3450 minus 525) | about 250 s (DERIVED: control-seconds / 12, plus about 5 s start-up) |
| plus step 0 K4 (n) to (p), plus S6 r1 and the four re-drawn revisions | about 3650 (DERIVED: S6 controls priced from S4 at 1.4, 88 controls 837 control-seconds at P10f prices, b1 scales them to about 600; step 0 about 100) | about 300 s (DERIVED) |

- **200 s at 12 jobs is not reachable on the current manifest with row-equal speedups** (about 250 s). With S6 added it is about 300 s.
- Reaching 2400 control-seconds would take cheaper K7 and K8 computation or re-plants on reduced drawings. Neither leaves rows equal.
- Pruning yields nothing (section 3).
- **What the target buys now.** Quinn's note 1 and Design Note 36 put full runs at three points per step: step-0 close, pre-M2, Manager close.
  - At 470 s that is about 24 minutes of full runs per step. At about 250 s it is about 12.5. At 200 s it would be 10.
  - The last 50 s buys 2.5 minutes per step. That is ceremony, and it does not justify re-plants or K7 / K8 rewrites.
  - b1 and b2 earn their keep anyway, because they also speed every selected run, the fast tier, the s2 sketch run and every spec_mut rebuild.
- **Recommendation for STOP S6-W:**
  - Land b1 and b2 at P0.
  - The orchestrator measures at ORCH-A.
  - If the wall is over 200 s, Sean takes option B: accept the measured wall, with full runs limited to the three runs of record.

## 5 Selector ruling

**Ruling: a selector earns its keep for data inputs, specs, params, overlay, records, frozen trees and scripts. It does not earn its keep for edits to shared harness code.** Reasons:
- Under Quinn's note 1, a selected run is the default for every run but three per step.
- Hand selection by `check` family fails exactly where inputs cross families. A spec edit reaches K3 to K9, S-x, RPT, X1, SYM and DEPS. An accept reached DEPS at 1.4: the N1 red that closed 1.4 NOT READY was a records change no family selection would have picked.
- P0 R5 already puts an audit hook on every control, so recording reads costs a few lines.
- `sketch_common.py` and `check_sketch.py` are read by nearly every control. An edit there selects almost the whole manifest. For those edits, hand selection by family stays the rule, and the selector says so in its output.

**Contract:** `check_sketch.py --controls --changed [FILE ...]`.
1. **Recording.** Every full run writes per row `reads`: a sorted list of {path relative to the project root, sha256} for every file under the project root opened during that control. The source is the P0 R5 audit hook, "open" events in any mode.
   - Each row also includes the worker's import-time reads, every file opened before the worker's first control (module sources and module-level loads such as `DEPS_EXEMPT`).
   - Excluded: `wip/`, the run's temporary root and `__pycache__`.
   - `reads` is not in `CONTROL_EQ_FIELDS`.
2. **Selection.** A control is selected when any of these holds:
   - (a) a FILE given is among its reads;
   - (b) with no FILE given, a recorded read's current SHA-256 differs or the file is absent;
   - (c) the control is absent from the last full results or was recorded without `reads`;
   - (d) it is in the fast tier.
3. **Output.** The run prints each selected id with its cause (file, sha changed, unrecorded, fast). It writes the partial destination (`controls_dst`, PARTIAL, not a record).
4. **Fails closed.** No readable full results file: exit 1, "no record of reads; run the full set or select by family". A FILE outside the project root: exit 2.

**Controls:**
- **SEL-Z:** unchanged tree, no FILE: exactly the fast tier is selected, each with cause "fast".
- **SEL-Z2:** FILE `s4_spec.yaml`: the selected set equals the union of the fast tier and the controls whose recorded reads hold `docs/sketches/s4_spec.yaml` (set compared with a scan of the results file).
- **SEL-B1:** temp tree with one byte of `s2_spec.yaml` changed: K4-B19 (live S2) is selected, cause "sha changed". Red with the recording deleted.
- **SEL-B2:** a results file with K4-B19's `reads` removed: K4-B19 selected, cause "unrecorded". Red with branch (c) deleted.
- **SEL-B3:** `deps_exempt.json` changed: every DEPS control and every control whose worker loaded `check_sketch` at import is selected through the import-time reads. Red with the import-time set deleted.
- **SEL-B4:** results file absent: exit 1 with the reason. Red with the fail-closed branch deleted.

## 6 Instructions to The Engineer for P0 R1

1. **b1, shared drawing cache.**
   - (i) One `builders` module per worker: `run_control` registers the module it loads from `fixtures/builders.py` as `sys.modules["builders"]`, or the fixture modules reach it through `cs.load_module`. Either way, one `_DRAW_CACHE` per worker.
   - (ii) Blobs on disk under the run's temporary root, the P0 R3 spawn-rooted folder, removed at run end. The key is the cache name, the SHA-256 of params, overlay and the cache's files, and the SHA-256 of the source of `sketch_common.py`, `check_stack.py`, `builders.py` and each drawing module. Fingerprints of callables by id() never cross a process.
   - (iii) The patch guard: each module's callables, recorded at its import as (name, `__module__`, `__qualname__`, code SHA). A call whose current set differs bypasses the disk cache (the `k8_b51` form).
   - (iv) Scheduling: one prebuild task per key used by the manifest, submitted first. Then the rest by warm seconds (b3). A worker that finds the lock held runs the build itself only after the prebuild task failed.
   - Controls:
     - **DRAW-Z:** full-run rows equal on `CONTROL_EQ_FIELDS` with the disk cache off and on.
     - **DRAW-B1:** a patched drawing module asks the cache. The cache reports "bypass: patched s2_plan._style_visible" (planted 1). Red with (iii) deleted.
     - **DRAW-B2:** a temp copy of `s2_plan.py` with one comment byte changed yields a new key, "miss". Red with the source SHA dropped from the key.
2. **b2, placer.** Items (i) to (iv) of section 3 in `sketch_common.place_plan_labels`, `angled_candidates` and `_run_near_vis` (the check's `collinear_issues` calls the same helper).
   - Gate: all 8 accepted PNGs re-rendered byte-equal; `s1 --rev 10`, `s2 --rev 11`, `s3 --rev 9` and `s4 --rev 2` records equal except timestamps; full control rows equal.
   - Report the placer wall per sketch before and after.
3. **b3.** `control_row` records `build_seconds`, the time inside a drawing build. `prior_seconds` orders by `seconds - build_seconds`. `seconds` stays out of `CONTROL_EQ_FIELDS`, and so does `build_seconds`.
4. **Equality fields.** Normalise the K1-B3 temporary script name the same way as the H1-B5 path before RUN-Z equality. Move the K1-B3 copy out of `wip/fixtures/k1/` into the run's temporary root (P0 R3 class).
5. **DEPS-Z7** (section 1 FIX 1), with the swap-deletion red shown.
6. **Selector** (section 5): `reads` recording on the R5 hook, `--changed`, SEL-Z, Z2 and SEL-B1 to B4.
7. **Measurements to report:**
   - full `--controls` wall and control-seconds at 12 jobs;
   - `--controls --fast` wall;
   - `s2 --rev 11` wall;
   - per family, before and after;
   - the selection list of every selected run, per Quinn's note 1.

   ORCH-A measures the run of record.
8. **No control is deleted** under D5.

## 7 Gameplan lines to change

none
