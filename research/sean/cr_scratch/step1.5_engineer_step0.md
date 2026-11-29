# Step 1.5 step 0, The Engineer: harness work R1 to R9

Scratch: `D:\Unleashed Robotics\_scratch\cutjig\open15\p0\` (pre-change copy `pre\`, pre-change red run `prered\`, branch-deletion trees `del_*\`, R9 copy `r9\`, dry runs `dry_np*.json`, logs `final2_*.txt`). TMP and TEMP set to `D:\Unleashed Robotics\_scratch\cutjig\tmp` in every process. Nothing written to C:. No git, no `--accept`.

## Corrections to the brief

1. **(o) does not fire on S3 r9 "compression per screw" as worded.** The leader (zorder 100) renders above `pinion_c` and `motor23_c` (zorder 1; ranks (1, 82), (1, 84) against the leader's (100, 175), MEASURED). The accepted PNG shows the 0.4 pt grey-0.35 leader at 0.47 grey over the motor's 0.47 grey fill (pixel read along the drawn path, MEASURED). F1 is a contrast loss, not an occlusion. The section B for (o) is planted (motor23_c raised to zorder 200, K4-B69). A contrast clause needs a Designer ruling.
2. **(n2) does not fire on S4 r2 "core stop" at 0.5 mm.** The drawn leader passes 0.555 mm (3.3 px) from the spigot corner (u 40, z 60) (MEASURED). The gate's "within 0.2 mm" does not reproduce on the drawn path in paper mm. K4-B66 is planted: the text moved so the leader passes 0.25 mm (1.5 px) from that corner. The threshold goes to The Designer.
3. **The S4 "core stop" label is row `core_seat`; the S3 "S3-2 span" label is `span_lt`; "compression per screw" is `load_comp_c`; S4 figure 1 is pose `carrier`** (spec and dry run, MEASURED).
4. **R8 changes two drawing scripts.** For draw_gear_section to take the face slope as an argument, `s1_side_poses.py` and `s3_jackscrew_section.py` must pass it. They now pass `(z1 - z0) / 2` in the call. The PNGs are byte-equal (R9). `--stale` deps therefore reports 2 differences: the script SHA-256 of S1 r10 and S3 r9 (MEASURED). This clears when S1 r11 and S3 r10 are accepted. Until then it is a ruling for the orchestrator.
5. **R7: the 28 keys are not all incidental.** 24 come only through `checks_s3._records`, which runs `cs.stale_diffs` on the shared Params (the S3-3 certifier staleness test). 4 also come through K2 `expr_agreement_issues`: carrier.diameter, liner.collet_d, liner.od_offset, liner.wall. After the fix the s3 r9 re-run records 260 keys against 272 recorded: 0 added, 12 removed. The 12 removed keys were certifier-only keys that r9 already carried from the S1 r8 and S2 r9 records (MEASURED). The K2 keys no longer appear either: K2 reads them only after the record set is closed. Section 8 has the detail.
6. **The S2 RPT path through `accepted_s1_mass_report` is read by no control.** No control runs s2 RPT on the live tree; DEPS-Z4 runs it on the frozen tree. The live S3-3 certifier resolution is read by S3-FULL only (MEASURED, census).
7. **`check_sketch.py sN --rev k` writes no PNG.** Each script's own `--rev` run saves the PNGs. R9 ran both.
8. **n1 is defined for section views only.** The "planted B per clause in plan view" for n1 is a Z: a plan leader crossing x = 0 reads clean (K4-Z16). This is for The Designer.
9. **(n3) as worded fires on every S2 plan leader that runs along a base plate or base frame edge.** Every part lies inside the plate in plan, so 21 of the 53 S2 firings are (n3) on base_plate or base_frame (dry run). The scope ("at any distance") goes to The Designer.
10. **TMP holds 143 entries before and after the run of record.** They predate this pass: the P0S-a runs and Step 1.4. The C: folders listed in P0S-a Correction 4 are untouched.
11. **R7-B fires on the pre-change code by construction.** It plants the pre-1.5 call. Its red-on-change is R7-Z, which fires on the pre-change code.

## 1 Files changed

All under `docs/sketches/`:
- `check_sketch.py`
- `sketch_common.py`
- `checks_s1.py`, `checks_s2.py`, `checks_s3.py`, `checks_s4.py`
- `s1_side_poses.py`, `s3_jackscrew_section.py` (R8 call sites only)
- `fixtures/builders.py`, `fixtures/s3_fixtures.py`, `fixtures/s4_fixtures.py`, `fixtures/step0_fixtures.py`, `fixtures/step14_fixtures.py`, `fixtures/step14r2_fixtures.py`, `fixtures/deps_frozen_fixtures.py`
- `fixtures/manifest.yaml`, `fixtures/fast.yaml`

New:
- `fixtures/step15_fixtures.py`
- `fixtures/record_tree/` (byte copies of `s1_checks_r4.json`, `s1_checks_r7.json`, `s2_checks_r5.json`)

## 2 R1 rulings applied, wall

| P0S-a 6 item | Applied |
|---|---|
| 1 b1 (i) | `check_sketch.builders_module()`: `fixtures/builders.py` is loaded once and registered as `sys.modules["builders"]` and `["fixture_builders"]`, so there is one `_DRAW_CACHE` per worker. |
| 1 b1 (ii) | Disk cache under the run's temporary root (`CUTJIG_DRAW_CACHE`), removed with it. Key (`builders.disk_key`): the cache name; the SHA-256 of params, overlay and the cache's files; and the source SHA-256 of sketch_common, check_stack, builders and each drawing module. One builder per key, under an O_EXCL lock. |
| 1 b1 (iii) | Patch guard `builders.patched_callables`. For each top-level function: (name, `__module__`, `__qualname__`, code digest) against the module source compiled fresh; a decorator is unwrapped. A differing set bypasses the disk (`DRAW_LOG` "bypass: patched ..."). |
| 1 b1 (iv) | `PREBUILD_KEYS` (7 keys), one prebuild task each, submitted first on a record run. A worker that finds the lock held waits for the blob. It builds itself only on a `.failed` marker or after 1200 s. |
| 2 b2 | `place_plan_labels.col_fail`: per-line box and direction computed once, the row filter cached per row, and a box-gap reject before the angle and `seg_distance` tests. `angled_candidates`: the thin-face search is box-filtered. All of these are exact skips. (iii), numpy sampling in `_run_near_vis`, is not applied: float order could move a threshold, so it is left open. Gate: the 8 accepted PNGs re-render byte-equal (R9), and the 596 old rows are equal (below). Placer wall: S2 script build 57.0 s with b1 only, 38.2 s with b1 and b2 (prebuild timings, MEASURED). `s2 --rev 11` 63.9 s against 73.9 s at P10f (MEASURED). |
| 3 b3 | Rows carry `build_seconds` (`builders.BUILD_SECONDS`, time inside drawing builds). `prior_seconds` orders by seconds minus build_seconds. Neither field is in CONTROL_EQ_FIELDS. |
| 4 | `eq_norm` and `row_diffs`: H1-B5 temporary path written `<TMP>`, K1-B3 pid removed. The K1-B3 copy moved to a temporary folder, fixed name `s4_savefig_dpi.py`. |
| 5 | DEPS-Z7 (deps_frozen_fixtures), red with the swap deleted (section 10). |
| 6 | Selector `--controls --changed [FILE ...]` (`select_changed`). Rows record `reads`: every open under the project root, plus import-time reads and the sources of loaded project modules; wip/, temporary roots and `__pycache__` are excluded. Fails closed (exit 1, or exit 2 for a FILE outside the root). Controls SEL-Z, Z2, B1 to B4. |
| 8 | No control deleted. |

**Run of record** (final harness, default jobs 12; MEASURED):
- 642/642: Z 149, B 489, smoke 4.
- Wall 289.7 s. Control-seconds 3272.5.
- P10f: 596, 471.5 s, 5242.9 control-seconds.
- `--fast`: 100/100, 39.8 s.

**Row equality** against P10f (`cmp.py`, CONTROL_EQ_FIELDS, eq_norm): of the 596 old rows, 591 are equal. 5 differ, as planned:
- H1-Z1: message count 4 to 5, the record-set copy of R4.
- FAST-Z: tier count 86 to 100.
- M1C-Z, M1C-Z2, M1C-B4: count-free reasons (R6; n varies per run).

DRAW-Z: rows equal with the disk cache off and on.

**Per family**, control-seconds P10f against now (MEASURED):

| Family | P10f | Now |
|---|---|---|
| K8 | 2164.6 | 1421.8 |
| K4 | 1887.4 | 684.5 |
| K7 | 289.5 | 273.7 |
| DEPS | 163.2 | 154.2 |
| S3-3 | 159.7 | 162.3 |
| S4-3 | 143.2 | 140.2 |
| K5 | 124.3 | 111.1 |
| ALL | 112.2 | 106.9 |

The intermediate run with b1 only (596 controls, scratch `run1\`): 345.9 s, 3943.1 control-seconds.

**Selected runs during work** (Quinn's note 1). Families touched: RUN, H1, RPT, DEPS, M1C, K1, K4, K8, S3-3, and the new families.
- `--only "K1-Z,K1-B3,H1-B5,DEPS-Z6,DEPS-B15,RUN-Z,M1C-Z,K6-B4,K3-B9"`
- `--only "H1-B5,DEPS-Z6,DEPS-B15,RUN-Z,M1C-Z"`
- `--only "DRAW-*,DEPS-*,SEL-*,K4-Z15..Z22,K4-B65..B76,TMP-*,ACC-*,LIVE-*,FPR-*,M1C-*,R7-*,K1-*,H1-*,RPT-*,RUN-*,S3-3-*,S3-FULL,FAST-*"` (133 controls)
- `--only "DRAW-Z,SEL-B3,K4-Z17"`
- `--only "K8-B5,K8-B10,K8-B14,K8-Z,K4-Z,K5-Z"`
- The full run on scratch `run1\` (b1 only, used for the live-read census).
- Two full runs of record on the live tree. The first was red on K8-B5, B10, B14: R8 had broken the planted six-argument gear drawers. Fixed, and the second is the record.

## 3 R2: K4 (n) to (p)

**Code** (`sketch_common`):
- `drawn_leader`: the FancyArrowPatch path after `update_positions` and the shrink, in display coordinates at the figure dpi, mapped to data.
- `leader_drawn_issues`: clauses n1, n2, n3, o, p, in every Axes of the context.
- `leader_premise_issues`: the premise.
- `k4_np`: called from `k4`.
- `K4NP_EXEMPT`: the exemption.
- `LEADER_SHRINK_PT = None`: the remedy hook at the four annotate sites. With None, arrowprops are unchanged; P6 sets it to 0.

The clauses run on every sketch run (run_sketch sets `ctx.record_name`) and on a control context that sets `leader_drawn`. The 78 pre-1.5 K4 controls keep their counts.

**Thresholds** (DECLARED by the gate findings; paper mm at 150 dpi, 5.906 px/mm; for Designer signature at P0D):

| Clause | Value | px |
|---|---|---|
| n1 reach past u = 0 | 0.5 mm | 3.0 |
| n2 vertex distance (corner turn ≥ 30 deg) | 0.5 mm | 3.0 |
| n3 angle | 5 deg | — |
| n3 least inside run | 2.0756 mm (rule (l) R) | 12.3 |
| n3 straight edge | end turn ≥ 15 deg after merging edges collinear within 0.5 deg | — |
| o sample step | 0.25 mm | 1.5 |
| p end to own ink | 0.5 mm | 3.0 |
| p other row's line | 1.0 mm | 5.9 |

**Scope:**
- n1: section views.
- n2, n3, o, p: every view and every declared Axes.
- o also counts Axes drawn after the leader's Axes: their background, and their filled or hatched artists.

**Premise lint (rule h):** a non-text artist with a `label:` or `leader:` gid is refused; a `label:` text must be an annotation; an annotation whose text stands off its anchor must draw its leader. Limit: a bare Line2D leader drawn with no gid is not detected. K5 refuses untagged artists.

**Controls**: Z per clause on a remedied live figure, the planted clean plan figure, and B per clause per view family. Section 10.

**Dry run** on the drawings of S1 r10, S2 r11, S3 r9 and S4 r2 (live scripts, fresh builds; full list in `dry_np.json`; MEASURED):

| Sketch | Axes / poses | Firings | n1 | n2 | n3 | o | p |
|---|---|---|---|---|---|---|---|
| S1 r10 | main; load, start, capture_end, park | 173 | — | 21 | 42 | 0 | 110 |
| S2 r11 | main; load | 53 | — | 5 | 21 | 0 | 27 |
| S3 r9 | section 52, inset_plan 3 | 55 | 11 | 7 | 11 | 0 | 26 |
| S4 r2 | section; carrier, liner | 78 | 7 | 1 | 32 | 0 | 38 |
| **with shrink 0** | | S1 115, S2 43, S3 31, S4 51 | unchanged | unchanged | unchanged | 0 | S1 52, S2 17, S3 2, S4 11 |

Named cases (sketch, Axes, row, clause, measure):
- S4 section carrier `collet` n1: u -144.1 to 56.3, 77.0 mm (455 px) past u = 0.
- S4 carrier `core_seat` n2: 0.555 mm (3.3 px) from receiver_spigot (40, 60). Does not fire.
- S4 carrier `receiver_spigot` n3: 67.8 mm (400 px) inside base_plate, 0.0 deg.
- S3 section `span_lt` n3: 63.0 mm (372 px) inside drill_top_block, 0.0 deg.
- S3 section `load_comp_c` o: does not fire. The leader renders above motor23_c and pinion_c.
- S1 main load `drill_tube` p: the end is 0.68 mm (4.0 px) off the tube, and 0.21 mm (1.2 px) from the keepout line.

Before the remedy, p fires on every leader of every sketch at 0.70 mm: the 2 pt default shrink.

**Exemption list** (`K4NP_EXEMPT`): s1_checks_r10.json, s2_checks_r11.json, s3_checks_r9.json, s4_checks_r2.json, each "accepted before K4 (n) to (p)". K4 reads exempt on those names and lists the firings in `k4_np_exempt`. B: K4-B76, s4_checks_r3.json is judged.

## 4 R3: temporary folders

- `controls()` creates one root (`tempfile.mkdtemp(prefix="cutjig_run_")` under TMP) and removes it at the end. Pool workers take it as TMP, TEMP and `tempfile.tempdir` (`_worker_init`).
- Each control's tempfile root is `<root>/<id>_<pid>`. Entries left there are counted (`temp_left`), printed as "temp left by <id>: n", and removed. Every mkdtemp site (step14 `_tmp`, s3 `_new_tmp`, builders k6_b4 and k3_b9, the K1-B3 copy) roots there.
- Z, MEASURED: TMP 143 entries before and 143 after the run of record, with no new name (list diff empty). TMP-Z: a nested `controls()` leaves no new entry.
- B: TMP-B. 68 controls reported temp left in the run of record; all were removed by the runner.

## 5 R4: accept record set

- `checks_sN.py RECORD_SET`: S1 `("s1_mass_report_r{rev}.json",)`; S2, S3, S4 `()`.
- `record_set_issues` runs in `accept` before any write. A declared file absent at rev k in the source dir is refused. With no declaration, any downstream deps entry naming a side file of the sketch is refused; the entries are read from records in docs/, wip/ and DEPS_EXEMPT.
- `revision_outputs` copies the declared set.
- Controls: ACC-Z, ACC-B1 (the ORCH-B case), ACC-B2.
- step0 `_write` writes the record set with a template record, so the H1 controls stay on their branches.

## 6 R5: live-record reads, fingerprint

**Guard.** The `check_sketch` audit hook logs every open. `control_row` fails a row whose control opened a LIVE_RECORD_RE file at the top of docs/sketches/, unless its entry carries `reads_live`. Opens made during a module import (module-level loads such as DEPS_EXEMPT) are recorded as reads, not judged. The runner's own hashing is excluded. Limit (P0S-a NOTE 1): opens only, never `glob`, `exists` or `stat`.

**Census** on the pre-disposition run (MEASURED): 36 controls read live records.

| Controls | Live file | Disposition |
|---|---|---|
| H1-Z1 to Z3, H1-B1 to B9, RPT-Z3, RPT-B6 (14) | s1_checks_r4.json (step0 `_template`) | frozen: `fixtures/record_tree/` |
| S3-3-Z, S3-3-B1 to B17 (18) | s1_checks_r7.json, s2_checks_r5.json (s3 `_records_dir`) | frozen: `fixtures/record_tree/` |
| RUN-B4, RUN-B5 (2) | the same, through the nested runner hashing its reads | fixed: hashing excluded from the log |
| S3-FULL | all 14 live records (S3-3 certifier resolution) | reads_live: smoke, expected runs reads no verdict |
| DEPS-B15 | s3_checks_r7.json | reads_live: the open is the plant |

New controls marked reads_live: LIVE-Z, LIVE-B, SEL-B3. That gives 5 reads_live controls in the run of record and 0 unmarked.

**Fingerprint.** Results carry `harness_sha256`, a SHA-256 over (path, SHA-256) of the manifest, fast.yaml, `fixtures/*.py`, check_sketch, sketch_common, sketch_loader, check_stack and `checks_s*.py`, plus `harness_files`. `controls_current`: `--accept` reads and copies the wip/ results only when they are current. Otherwise it prints "controls record not current; copies nothing". The run of record is `4def57c38a4ef5cd...`. Controls: FPR-Z, FPR-B.

## 7 R6: composition per round

- `m1_composition`: n from {4, 5, 6} by `secrets.SystemRandom`; kind and verdict drawn per figure; redrawn without a side, a plan, a pass and a fail.
- `M1_ROLE` maps (kind, verdict) to the four roles.
- Key: {n, counts, figures}. `m1_key_issues` is the key lint. Refusals are unchanged.
- 40 runs of `--m1-controls` into scratch (MEASURED): 27 distinct compositions; n = 4 in 14 runs, n = 5 in 11, n = 6 in 15; 0 runs off the Z conditions.
- M1C-Z re-written to R6 Z. M1C-Z3: at least 5 of 40. M1C-B6: fixed generator, 1 of 40. M1C-B7: counts disagree with the roles.

## 8 R7: s3 keys_read

Paths of the 28 keys:
- (a) `checks_s3._records`, S3-3's premise that its certifier records are not stale. It calls `cs.stale_diffs(ctx.P, ...)`, which reads every key of the S1 and S2 records on the shared Params. These reads are not S3 inputs: they reach S3 through `deps.certifiers` (SHA-256 and superseded) and the certifier's own keys_read. **Excluded**: P.accessed is restored around the call.
- (b) K2 `expr_agreement_issues` reads carrier.diameter, liner.collet_d, liner.od_offset, liner.wall. These are inputs to the S3 K2 row. Kept.

After the change the re-run reads 260 keys: the 272 recorded minus 12 certifier-only keys that r9 itself had carried. Those are frame_upper.stop_pad_count, gear.tooth_count, guide.bushing_length, bushing_od, bushing_type, top_support, icd.datum_b, operator.hand_band, ring.material_form, upper.drill_advance_500core, upper.metal_stop, wingnut.wing_height. 0 keys added (MEASURED). No re-record. Controls: R7-Z, R7-B.

## 9 R8: draw_gear_section

- `draw_gear_section(ax, fid, r_in, r_out, z0, z1, rise, **kw)`: every geometric parameter is an argument, and `rise` has no default. The callers pass `(z1 - z0) / 2`: the S1 and S3 scripts and the builders and s3_fixtures gear drawers.
- K1 premise `helper_default_issues` (GEOM_HELPERS): a geometric parameter of a helper the script calls must have no default.
- Controls: K1-Z2 (S1 and S3 scripts clean) and K1-B4 (the literal default re-planted). The PNGs are byte-equal (R9).

## 10 Control table (new controls)

Red on pre-change: the observed result in `prered\` (pre-change tree plus the new fixtures and manifest entries), or by branch deletion in `del_*\` where noted. Result: the run of record.

| ID | Planted | Reason substring | Red on pre-change code | Result |
|---|---|---|---|---|
| DRAW-Z | S4-1-Z, K5-Z8 at --jobs 2, cache off and on | — | fires (no --no-draw-cache: run without results) | clean |
| DRAW-B1 | s2_plan._style_visible patched | bypass: patched s2_plan._style_visible | error (no disk_status); guard deleted: "miss" | fires |
| DRAW-B2 | s2_plan.py copy, one comment byte | copy with one comment byte changed: miss | error; source SHA dropped: "hit" | fires |
| DEPS-Z7 | cs.DEPS_EXEMPT = {} then DEPS-Z3 | — | clean (Z); swap deleted: fires "deps not recorded" ×3 | clean |
| SEL-Z | synthetic reads at live SHA | — | error | clean |
| SEL-Z2 | FILE s4_spec.yaml | — | error | clean |
| SEL-B1 | s2_spec.yaml byte changed, temp root | K4-B19: sha changed docs/sketches/s2_spec.yaml | error | fires |
| SEL-B2 | K4-B19 reads removed | K4-B19: unrecorded | error; branch (c) deleted: not selected | fires |
| SEL-B3 | deps_exempt.json changed, import-time read | recorded ...deps_exempt.json: True; sha changed | error; import-time set deleted: not recorded | fires |
| SEL-B4 | no results file | exit 1; no record of reads | clean (exit 0) | fires |
| K4-Z15 | planted clean plan | — | error | clean |
| K4-Z16 | plan leader crossing x = 0 | — | error | clean |
| K4-Z17 | live S4, shrink 0, u > 0 routes | — | error | clean |
| K4-Z18 | live S4 carrier, shrink 0 (n2) | — | error | clean |
| K4-Z19 | live S4, shrink 0 (o) | — | error | clean |
| K4-Z20 | live S3 inset_plan, shrink 0 (n3, p) | — | error | clean |
| K4-Z21 | live S4 premise | — | error | clean |
| K4-Z22 | live S4 as s4_checks_r2.json | — | error | clean |
| K4-B65 | S4 r2 carrier collet (n1) | carrier/collet: drawn leader crosses u = 0 | error | fires |
| K4-B66 | S4 r2 core_seat text moved, 0.25 mm from the spigot corner (n2) | from a drawn vertex of receiver_spigot | error | fires |
| K4-B67 | S4 r2 receiver_spigot in base_plate (n3) | inside the part of base_plate | error | fires |
| K4-B68 | S3 r9 span_lt in drill_top_block (n3) | inside the part of drill_top_block | error | fires |
| K4-B69 | S3 r9 motor23_c zorder 200 (o) | load_comp_c: drawn leader runs under motor23_c | error | fires |
| K4-B70 | S1 r10 load drill_tube (p), 2 issues | ends ... off its part; from a drawn line of keepout | error | fires |
| K4-B71 | plan: tab corner 0.3 data mm off (n2) | from a drawn vertex of tab | error | fires |
| K4-B72 | plan: leader along the plate (n3) | inside the part of plate | error | fires |
| K4-B73 | plan: cover zorder 200 (o) | runs under cover | error | fires |
| K4-B74 | plan: default 2 pt shrink (p) | ends ... off its part | error | fires |
| K4-B75 | bare Line2D label:core_stop_bare | leader drawn as a bare Line2D | error | fires |
| K4-B76 | live S4 as s4_checks_r3.json | s4_checks_r3.json not exempt | error | fires |
| TMP-Z | nested controls() on K1-Z | — | clean | clean |
| TMP-B | fixture leaves a mkdtemp | temp left by TMP-PLANT: 1 entry | clean (no report) | fires |
| ACC-Z | S1 r4 with mass report | — | clean | clean |
| ACC-B1 | S1 r4 without mass report | refused: record set of s1 r4 | clean (accept exit 0) | fires |
| ACC-B2 | s7 no RECORD_SET, s8 deps names s7_side_r1.json | refused: s7 declares no record set | clean (accept exit 0) | fires |
| LIVE-Z | live opener with reads_live | — | clean | clean |
| LIVE-B | live opener without the mark | read the live record set without reads_live: s2_checks_r11.json | clean | fires |
| FPR-Z | current results file | — | error | clean |
| FPR-B | results stamped 0…0, one mismatched row | controls record not current; copied False | clean (refused on the row, exit 1) | fires |
| M1C-Z3 | 40 compositions | — | error | clean |
| M1C-B6 | fixed composition | 1 distinct composition(s) in 40 runs | error | fires |
| M1C-B7 | key counts against roles | disagree with the roles | error | fires |
| R7-Z | certifier lists witness.tick_width | — | fires (leak) | clean |
| R7-B | stale_diffs on shared Params | P.accessed holds certifier-only key witness.tick_width | fires (plants the pre-1.5 call; Correction 11) | fires |
| K1-Z2 | S1 and S3 scripts | — | clean | clean |
| K1-B4 | old draw_gear_section default | draw_gear_section() parameter rise defaults to None | clean | fires |

Re-worded existing controls: M1C-B4 reason substring "token sets overlap:" (was "...: 4 shared"); M1C-Z desc.

## 11 R9: runs and record diffs

The scratch copy `r9\docs\sketches`, with its own wip/. The live wip/ was untouched for R9. Wall and diffs MEASURED.

| Sketch | Checks | Wall (check_sketch) | PNGs against accepted | K4 (n) to (p) | Fields differing from the accepted record |
|---|---|---|---|---|---|
| s1 r10 | 19/19 pass | 44.9 s | 4 byte-equal | exempt, 173 firings listed | accepted, accepted_at, accepted_note (unflagged re-run); timestamp; K1 b_result (tally); K4 reason and `k4_np_exempt` (added); deps.script.sha256 (R8). Mass report: 0 fields differ |
| s2 r11 | 18/18 pass | 63.9 s | 1 byte-equal | exempt, 53 | accepted fields; timestamp; K4 reason, `k4_np_exempt` |
| s3 r9 | 16/16 pass | 42.3 s | 1 byte-equal | exempt, 55 (section 52, inset 3) | accepted fields; timestamp; K4 reason (per Axes; the per_axes merge drops `k4_np_exempt`); deps.script.sha256 (R8); keys_read 12 removed (R7) |
| s4 r2 | 14/14 pass | 46.7 s | 2 byte-equal | exempt, 78 | accepted fields; timestamp; K4 reason |

The script runs, which write the PNGs: s1 16.4 s, s2 32.4 s, s3 18.3 s, s4 18.5 s.

`--stale`:
- 4 records, 0 key differences.
- deps: 2 differences (S1 r10, S3 r9 script SHA-256; Correction 4).
- X1: pass.

## 12 SHA-256

Before: 121 committed files. After: 125. Full lists in `sha_before.txt` and `sha_after.txt`.

Changed, all edited on purpose (before → after, first 12 hex):

| File | Before | After |
|---|---|---|
| check_sketch.py | 347856e310e0 | fd80c8b0a83f |
| sketch_common.py | 490fe2d43144 | 17b2c2d2e36d |
| checks_s1.py | 51b562c675fe | a5cdc78fac8a |
| checks_s2.py | e7638b5cee0e | dd55eefe8d27 |
| checks_s3.py | 08eef561b7ad | 8f7a14693184 |
| checks_s4.py | e8b96d2e34cf | 1d7a03103ba9 |
| s1_side_poses.py | 011dc400b8e4 | bb7889a5006a |
| s3_jackscrew_section.py | 51f6660599ea | fd24f8e066a8 |
| fixtures/builders.py | 9f589c14597a | 3cdc7405fa9b |
| fixtures/deps_frozen_fixtures.py | 18e42b8e96cb | 4fa656debdce |
| fixtures/fast.yaml | 59ff225dd7cf | 777fb3eeafe5 |
| fixtures/manifest.yaml | 07baa7647fd7 | 4fad1162a890 |
| fixtures/s3_fixtures.py | 13ce09bf75f2 | 566f78d866fd |
| fixtures/s4_fixtures.py | c25160a66f74 | 019a1ac2f3a1 |
| fixtures/step0_fixtures.py | 886e3d8b75d3 | 463c644ccfa8 |
| fixtures/step14_fixtures.py | 9f93b84de963 | 671fa7f1512e |
| fixtures/step14r2_fixtures.py | 5d755fc5eb37 | 46d676d32c9d |

New:

| File | SHA-256 (first 12 hex) |
|---|---|
| fixtures/step15_fixtures.py | a5334c21895d |
| fixtures/record_tree/s1_checks_r4.json | 2443eb47ac57 (byte copy) |
| fixtures/record_tree/s1_checks_r7.json | 72864a843d86 (byte copy) |
| fixtures/record_tree/s2_checks_r5.json | 9fc47741f7fe (byte copy) |

Every other file, every accepted record, PNG and `fixtures/controls_results.json` among them, is unchanged. Unexpected differences: 0.

## 13 Open items

1. **The Designer (P0D)** signs the R2 thresholds. Questions to rule on:
   - n2 at 0.5 mm misses the S4 core stop case (0.555 mm).
   - n3 "at any distance" fires on every plan leader inside the base plate (S2: 21).
   - (o) does not catch the S3 F1 contrast loss; a contrast clause is needed if F1 is to be a K4 rule.
   - n1 has no plan meaning.
2. **`--stale` deps reports 2 differences** from R8's script edits (S1 r10, S3 r9 script SHA-256). They clear at the S1 r11 and S3 r10 accepts. Orchestrator ruling until then.
3. **b2 item (iii)** (numpy `_run_near_vis`) is not applied: bitwise placement equality is not shown. With b1 and b2 (i), (ii), (iv), the wall is 289.7 s against the 200 s target. STOP S6-W option B, per P0S-a section 4.
4. **The live-record guard and the selector see `open` events only** (P0S-a NOTE 1). A bare Line2D leader without a gid is outside the premise lint.
5. **At P6:** set `LEADER_SHRINK_PT = 0` and move the routes. The four exempt records then leave the exemption as S1 r11, S2 r12, S3 r10 and S4 r3 are drawn. Turn (n) to (p) on in the control default after the redraw.
6. **The per_axes merge drops `k4_np_exempt`** from section-view records (S3, S4). The firings are in the per-Axes reason only.

## 14 Gameplan lines to change

1. Detail 1.0, `check_sketch.py` bullet (line 155): append after the sentence ending "and the committed `docs/sketches/fixtures/figs/` is deleted."
Old:
```
`--controls` and `--accept` write and copy no control figure, and the committed `docs/sketches/fixtures/figs/` is deleted.
```
New:
```
`--controls` and `--accept` write and copy no control figure, and the committed `docs/sketches/fixtures/figs/` is deleted. 1.5 step 0 (`research/sean/cr_scratch/step1.5_engineer_step0.md`): `--accept sN --rev k` refuses when a file of the sketch's declared record set (`checks_sN.py RECORD_SET`; S1 `s1_mass_report_r<k>.json`, S2 to S4 none) is absent at rev k, or when the sketch declares none and a downstream deps entry names a side file of it (ACC-Z, ACC-B1, ACC-B2); every control runs under a live-record guard (an audit hook on file opens; a control that opens a file of the live record set at the top of docs/sketches/ fails unless its manifest entry carries `reads_live: <reason>`; opens only; template and certifier records for H1, RPT and S3-3 fixtures come from `fixtures/record_tree/`; reads_live on S3-FULL, DEPS-B15, LIVE-Z, LIVE-B, SEL-B3) (LIVE-Z, LIVE-B); controls results carry `harness_sha256` over the manifest, fast.yaml, every fixture module, check_sketch, sketch_common, sketch_loader, check_stack and `checks_s*.py`, and `--accept` reads and copies a results file only when it equals the live tree's, else prints "controls record not current" and copies nothing (FPR-Z, FPR-B); `--controls` creates one temporary root per run (TMP of every worker, each control's tempfile root a folder under it; entries left are reported "temp left by <id>" and removed; TMP-Z, TMP-B), shares drawings across workers through a disk cache under that root (key: cache name, data SHA-256, source SHA-256 of sketch_common, check_stack, builders and the drawing module; a patched module bypasses it; prebuild tasks first; DRAW-Z, DRAW-B1, DRAW-B2), orders submission by seconds minus build_seconds, records per row `reads` (file, SHA-256), and `--controls --changed [FILE ...]` selects by them (SEL-Z, SEL-Z2, SEL-B1 to B4); `--m1-controls` draws n figures, n from {4, 5, 6} by `secrets.SystemRandom`, kind and verdict drawn per figure, redrawn without a side, a plan, a pass and a fail; the key records n, the counts and per token its role, criterion and expected verdict, and a key lint refuses counts that disagree with the roles (M1C-Z, M1C-Z3, M1C-B6, M1C-B7).
```
2. Detail 1 common, M1 controls paragraph (line 229).
Old:
```
in a count and mix that varies per round and is recorded only in the round's key (Sean, Step 1.4 gate D4; harness at 1.5 step 0)
```
New:
```
in a count and mix that varies per round and is recorded only in the round's key (Sean, Step 1.4 gate D4; harness at 1.5 step 0: 4 to 6 figures, kind and verdict drawn per figure, every round holding a side, a plan, a pass and a fail; 27 distinct compositions in 40 runs)
```
3. K table, K4 row (line 169), Z column: insert before the final "|" of the Z cell, after "K4-Z11 re-planted (quad width 2 D + 1), K4-Z13 on the r10 slot_line_c form".
Old:
```
K4-Z11 re-planted (quad width 2 D + 1), K4-Z13 on the r10 slot_line_c form |
```
New:
```
K4-Z11 re-planted (quad width 2 D + 1), K4-Z13 on the r10 slot_line_c form; 1.5 step 0 (n) to (p): K4-Z15 planted clean plan figure, K4-Z16 plan leader across x = 0 (n1 section only), K4-Z17 live S4 with shrink 0 and u > 0 routes (n1), K4-Z18 live S4 carrier with shrink 0 (n2), K4-Z19 live S4 with shrink 0 (o), K4-Z20 live S3 inset with shrink 0 (n3, p), K4-Z21 premise, K4-Z22 S4 r2 exempt |
```
4. K table, K4 row (line 169), B column end.
Old:
```
K4-B53 to B56 on the r10 slot_line_c form; re-counts K4-B6, B8 to B10, B14, B17 to B19, B23, B28, B30, B32 to B36, B43, B54, B55 |
```
New:
```
K4-B53 to B56 on the r10 slot_line_c form; re-counts K4-B6, B8 to B10, B14, B17 to B19, B23, B28, B30, B32 to B36, B43, B54, B55; 1.5 step 0 (Step 1.4 gate D3 A): K4 reads the drawn leader (the FancyArrowPatch path after shrink, display coordinates of the saved figure, artists as drawn): (n1) section views: a leader crosses u = 0 (reaches 0.5 mm past it); (n2) a leader passes within 0.5 mm of a drawn vertex (corner turn 30 deg or more, or a line end) of another row, its own end excepted; (n3) a leader runs inside a drawn part of another row over 2.0756 mm or more within 5 deg of one of that part's straight edges, at any distance; (o) a sample of the drawn leader lies under a filled or hatched artist of another row that renders above it, or under a later Axes; (p) the drawn end lies within 0.5 mm of its row's ink and no other row's drawn line within 1.0 mm of it; thresholds in paper mm at the figure dpi, px printed (DECLARED, Designer to sign at P0D); premise lint: every leader is an annotation K4 reads (a label: or leader: gid on a non-text artist refused); s1_checks_r10.json, s2_checks_r11.json, s3_checks_r9.json, s4_checks_r2.json read exempt by record name (K4NP_EXEMPT); K4-B65 S4 collet d 100 (n1), K4-B66 S4 core stop leader moved to 0.25 mm of the spigot corner (n2; as drawn 0.555 mm), K4-B67 S4 spigot OD 160 (n3), K4-B68 S3 S3-2 span (n3), K4-B69 S3 compression per screw under motor23_c raised to zorder 200 (o; as drawn the leader renders above), K4-B70 S1 r10 load tube OD (p, 2), K4-B71 to B74 planted plan n2, n3, o, p, K4-B75 bare Line2D leader (premise), K4-B76 s4_checks_r3.json not exempt |
```
5. K table, K1 row (line 164), B column: append R8.
Old:
```
| K1 | Literals and soft keys: AST scan of the sketch script for numeric literals outside {0, 1, -1, 2, 0.5};
```
New:
```
| K1 | Literals and soft keys (1.5 step 0 R8: every geometric parameter of a drawing helper the script calls, draw_gear_section's face rise included, is an argument with no default, K1-Z2, K1-B4): AST scan of the sketch script for numeric literals outside {0, 1, -1, 2, 0.5};
```
6. K table control pointer (line 178), end of line.
Old:
```
and took the DEPS temporary tree from `fixtures/deps_tree/` (565 controls: Z 127, B 434, smoke 4, all match; 176.7 s at --jobs 12).
```
New:
```
and took the DEPS temporary tree from `fixtures/deps_tree/` (565 controls: Z 127, B 434, smoke 4, all match; 176.7 s at --jobs 12). Step 1.5 step 0 (`research/sean/cr_scratch/step1.5_engineer_step0.md`) added DRAW-Z, B1, B2, DEPS-Z7, SEL-Z, Z2, B1 to B4, K4-Z15 to Z22, K4-B65 to B76, TMP-Z, B, ACC-Z, B1, B2, LIVE-Z, B, FPR-Z, B, M1C-Z3, B6, B7, R7-Z, B, K1-Z2, K1-B4, re-wrote M1C-Z and the M1C-B4 reason (642 controls: Z 149, B 489, smoke 4, all match; 289.7 s, 3272.5 control-seconds at --jobs 12; fast tier 100 controls, 39.8 s).
```
7. Notes from Quinn item 1 (line 7).
Old:
```
Run the full suite (`check_sketch.py --controls`, 596 controls, 471.5 s at the Step 1.4 close) only at major design reviews.
```
New:
```
Run the full suite (`check_sketch.py --controls`, 642 controls, 289.7 s at 1.5 step 0) only at major design reviews.
```
