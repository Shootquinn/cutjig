## Corrections to the brief

1. Item 3 lists six entry points for `label_rules`. Two of them, `place_labels` and `leader_issues`, set no rules before P9r3b. They read whatever an earlier call had left. Under the scope they read their own spec's rules. `_np_axes_judge` is not wrapped (it takes no spec). At rest the dicts are now `{}`, so a direct fixture call reads empty rules.
2. Item 9 expects S4 r6. The S4 r6 PNGs are byte-identical to r5 (MEASURED, cmp). r6 is a record revision only: the RPT `advance` value, the spec text and K2 (70 expr leaves) changed.
3. The touched-family `--only` runs turned up two K4 rows outside this pass. K4-B38 and K4-B52 mismatch on the pre-P9r3b tree too (MEASURED, logs\pre_k4b38.log). Since the P9r3 S3 label moves, the longest S3 leader is load_stall_down, not drill_tube. Both rows are re-planted (section 2). Seven s3_fixtures K4 rows (Z5, Z6, Z7, B20, B21, B22, B25) fired the new SUBNOTE clause. Their fixture drawing strips sub-artist labels but kept the P9r3 `note` key. The strip now removes `note` with `label` (s3_fixtures l.745, 834, 884).

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p9r3b\. It holds pre\ (live sources before P9r3b), pre_tree\ (live tree before P9r3b), dev\ (S1 to S3 redraw at rev 90), acc\ (scratch acceptance copy), crops\, py\ and logs\. TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp, with PYTHONDONTWRITEBYTECODE=1, python -B and MPLBACKEND=Agg. Nothing was written to C:. No --accept was run in the live tree, git was not used, and no python process was left running (MEASURED, tasklist 0).

TDD order. The fixtures and manifest rows landed first, on unchanged code, and `--only` ran on the live tree (logs\red_pre.log). The code changes landed after that run.

## 1 Items

| # | Item | Dry run (MEASURED) | Fix | Control | Class scope |
|---|---|---|---|---|---|
| 1 | SWE FIX 1, TXCL margin exemption | logs\txcl_sweep.log: margin plant (text in the right margin column, `_inside_axes` False; vertical rail 10 px left, inside the Axes) gives 0 issues live and 1 with `sc._inside_axes` always True | step15r2_fixtures `_txcl(margin=, inside_deleted=)`; `txcl_z2`, `txcl_b2` | TXCL-Z2 clean; TXCL-B2 fires 1 (by deletion). Pre-change run: Z2 clean, B2 1/1 (a fixture-only branch control on unchanged code). TXCL-B and TXCL-B2 declare same_firing (one reason text) | every label text in a margin column (the only exempt branch of TXCL) |
| 2 | SWE FIX 2, bracket 12 px | logs\txcl_sweep.log, rule-value sweep. Plant at 10 px fires for TEXT_LABEL_CLEAR_PX 10 to 20 and is silent at 9 and below. Plant at 14 px is silent up to 13.5 and fires from 14. The new pair pins the rule to 10 to 13.5 px; the old pair (6 / 20) admitted 6 to 19.5 | `txcl_b` gap 10.0 (was 6.0), `txcl_z` gap 14.0 (was 20.0), `txcl_pre_z` at 10.0; manifest descs | TXCL-B fires 1; TXCL-Z clean; TXCL-PRE-Z clean | TXCL |
| 3 | SWE FIX 3 / Design Note 40 R1, `label_rules(spec)` | Pre-change (logs\pre_probe1.log, red_pre.log): DRAW-Z3 fires 2 ("label rules left set: sketch_common.LABEL_WITH (1 entries; patch guard lists it)", same for LABEL_POSES); red | sketch_common: contextmanager `label_rules` (saves both dicts, `set_label_rules(spec)`, restores the saved contents in `finally`). Decorator `_scoped_label_rules` on place_plan_labels, place_labels, k4, k4_np, leader_drawn_issues and leader_issues (functools.wraps; the patch guard unwraps). The four inner `set_label_rules` calls are removed. step15r2b `_rules` uses `with sc.label_rules(...)`. `_PROCESS_STATE` unchanged | DRAW-Z3 (k4, k4_np, leader_drawn_issues and leader_issues on the live S1, S2 and S4 specs, place_labels with the S4 spec): clean live. DRAW-B7 (the same, then `set_label_rules(S4)` outside the scope): fires 2 pre and live. DRAW-Z2 matched in `--fast` (section 4) | every reader of LABEL_WITH / LABEL_POSES; SWE class search found no other module container left changed |
| 4 | Designer W1, sub-artist note reader | Pre-change (red_pre.log): SUBNOTE-B and SUBNOTE-B2 observed clean, 0 of 1 planted (red); SUBNOTE-PRE-Z error (the flag did not exist) | `label_rule_issues` (K4): for each sub-artist block with `note` whose sub-artist is drawn in the Axes, at a pose where its row applies and the figure note is drawn, the figure texts hold `label_template_text(note, P)` exactly once. Else "<pose>/<row>:<sub>: sub-artist note .. printed k time(s) in the figure texts, want once (K4 sub note)". Flag `SUBNOTE_ON` | SUBNOTE-Z (live S3, S4) clean; SUBNOTE-B (S3 append deleted) fires 1; SUBNOTE-B2 (S4 figure 2 line removed) fires 1; SUBNOTE-PRE-Z (SUBNOTE_ON False) clean | every `{note: {template, keys}}` sub-artist block (S3 and S4 wing today) |
| 5 | Designer K2, kerf follows the head | Pre-change: K2-B8 (overlay `drill.kerf_standoff_jig` 71) observed clean (red; logs\pre_probe1.log: "69 expr leaves agree"). Live: K2 fires "overlay drill.kerf_standoff_jig: value 71 .. expr drill.head_length .. 1.00 apart" | proposed_params.yaml `drill.kerf_standoff_jig`: `expr: "drill.head_length"` (value 70, ASSUMED); source text notes the kerf line is its only reader | K2-Z2 (live overlay) clean; K2-B8 fires 1. S4 r6 and S6 r4 records: K2 "70 expr leaves agree within 0.05" | the one overlay leaf that copied another (S4 kerf line) |
| 6 | Designer K1, Loftsman LF1.5r3-1, Design Note 40 R2 | Pre-change (P9r3 form): SLICE-Z fires 4 (red): kerf centre - pole 35.069, not 71.4375; three dish pairs inverted. After the change, slice_numbers returns the Loftsman's "106.369, fixed" column (lof_dry.log): least slice 76.44 axis / 56.02 at r 50; 0.75 m stub 177.27 / 197.69; 100 mm stub 17.27 / 37.69 (S4 r6 summary, MEASURED) | checks_s4.slice_numbers l.91 back to params `drill.kerf_standoff` (pole from params `drill.dome_pole_offset`; the `kc - iris.face_radius_core` form is not used); docstring. s4_spec l.127 advance text opens with "(slice arithmetic on the params kerf, drill.kerf_standoff 106.369 and drill.dome_pole_offset 34.93, until Step 4c; the figure's kerf line sits at the head top, drill.kerf_standoff_jig 70, Design Note 40 R2)"; source names `drill.kerf_standoff` again. The l.698 to 715 kerf-line rows were already right | SLICE-Z clean; SLICE-B (params kerf set to 70, pole kept: the P9r3 mixed form) fires 4. SLICE-Z and SLICE-B in fast.yaml | slice_numbers is the only reader of a kerf datum outside the S4 kerf line (grep) |
| 7 | Designer N2, S6 note row id | S6 r4 against r3: 4852 px differ, all in the box x 2885 to 3577, y 1629 to 1644 (one note line; logs\s6_diff.log, crops\s6_r4_note.png). The line reads "hanger strut (stand-in) 90-150 bottom node hidden behind the outer barrel at u 70.0, z_S 363.34" | s6_ring_gear.hidden_nodes prints the row `name` and the node angles from the row id (hanger_90_150 to 90-150) | visual only; K4, S6-9, S6-11 pass on S6 r4 | the hidden-node line (one row today) |
| 8 | Topologist TP1.5r3-1 | deferred to the designed-hanger revision | none | none | |

Every value change carries its premise, a dry run and the views it touches:
- 2 (TXCL gaps): premise rule (l) 12 px; plant only, no view.
- 5 (expr): premise "kerf at the head top", Design Note 38 R3. Views: S4 figures 1 and 2, pixels unchanged.
- 6 (source key): premise Design Note 40 R2. Views: RPT only; S4 pixels unchanged.

## 2 Control and record changes

| Row | Change | Reason |
|---|---|---|
| TXCL-Z2, TXCL-B2, SUBNOTE-Z, -B, -B2, -PRE-Z, DRAW-Z3, DRAW-B7, SLICE-Z, SLICE-B, K2-B8 | new (11) | items 1, 3, 4, 5, 6 |
| TXCL-Z, TXCL-B | gaps 14 / 10, descs; TXCL-B and TXCL-B2 `same_firing` | item 2; sibling_lint (one reason text) |
| FAST-B4 | planted 39 to 41; desc 38 to 40 issues | SUBNOTE in fast.yaml full_only (least-time Z 99.4 s, B 22.1 s after the cache: live S3 / S4 builds) |
| fast.yaml | SUBNOTE in full_only; SLICE-Z, SLICE-B in the fast list | FAST-Z rule (each family has a fast Z and B or is full_only) |
| K4-B38 | reason "227.1 mm along part edge of motor23_c", tag 227.1 plant (was 179.4) | pre-existing mismatch since P9r3 (pre-P9r3b tree: same observed reason) |
| K4-B52 | reason "capture_end/load_stall_down: label leader runs" (was drill_tube) | as K4-B38 |
| s3_fixtures `sm` (3 places) | strips `note` with `label` from sub-artist blocks | the fixture drawings draw no sub-artist note lines |

## 3 Records per sketch (live wip, MEASURED)

| Sketch | Pixels (cmp) | Record | Result |
|---|---|---|---|
| S1 r13 | dev redraw at rev 90 byte-identical to r13 in all four poses (logs\cmp_s123.log) | no redraw | |
| S2 r14 | rev 90 byte-identical to r14 | no redraw | |
| S3 r12 | rev 90 byte-identical to r12 | no redraw. SUBNOTE-Z clean on the live S3 build | |
| S4 r6 | s4_base_section_r6.png and s4_liner_section_r6.png byte-identical to r5 | s4_checks_r6.json, s4_summary_r6.md (14:58:55) | 14/14; K2 70 expr leaves; K4 pass; S4-2 6.29; RPT advance on the 106.369 basis (dish the right way round) |
| S6 r4 | one note line changed (item 7) | s6_ring_gear_r4.png 14:59:24; s6_checks_r4.json, s6_summary_r4.md 15:02:54 | 19/24; not passing: S6-3 to S6-7, stale certifiers (target, as r3) |

Record deps hold spec and script only, so S1 r13, S2 r14 and S3 r12 are not stale: their spec and script SHA-256 match (MEASURED). Walls: S4 draw 37 s and check 88 s; S6 draw 155 s and check 209 s, run in parallel (logs\redraw).

## 4 Runs (MEASURED; no other agent running controls)

| Run | Result | Log |
|---|---|---|
| `--only TXCL,SUBNOTE,DRAW-Z3,DRAW-B7,SLICE,K2-B8`, live tree, fixtures only (pre-change code) | Z 4/7, B 4/7. Red: SUBNOTE-B, -B2 clean; SUBNOTE-PRE-Z error; DRAW-Z3 fires; SLICE-Z fires; K2-B8 clean. 80.9 s | logs\red_pre.log |
| `--only TXCL,SUBNOTE,DRAW-Z2,DRAW-Z3,DRAW-B7,SLICE,K2,RPT,S4-*,LWITH,LPOSES,KEYMARK,LAT`, 12 jobs | 72 controls: Z 23/23, B 48/48, smoke 1/1; sibling_lint 0 over 242 pairs; 239.9 s | logs\green1.log |
| `--only` 32 K4 and placer families (BLOCK, M1PXK, TXL, TXA, FREE, WRAP, YLAB, PLC, DET, SCORE, BUDGET, HDEP, NODE, CALL, OWNCALL, STUB, STUBE, DETT, S6-VERD, K4UNPL, K5ADM, SUBH, SUBP, ONEB, WFRAC, S6-9, S6-11, X1, PREM, Q, POC, K4) | 280 controls: Z 77/80, B 194/200; the 9 mismatches are the rows in Correction 3; sibling_lint 0 over 11636 pairs; 639.3 s | logs\green2.log |
| `--only` K4-B38, K4-B52, K4-Z5, K4-B20 on pre_tree | B38 and B52 mismatch on the pre-change code; Z5 and B20 match | logs\pre_k4b38.log |
| `--only` the 9 rows plus K4-Z11, K4-B36, after the re-plant and the s3_fixtures strip | Z 4/4, B 7/7, sibling_lint 0 | logs\green3.log |
| `--only ALL,DEPS,H1,FAST,S3-*,S6-1,S6-8` | Z 18/18, B 69/69, smoke 5/5; sibling_lint 0 over 684 pairs; 132.8 s | logs\green4.log |
| `--controls --fast`, 12 jobs (first, before the fast.yaml rows) | 3 mismatches: FAST-Z, -B1, -B4 (SLICE and SUBNOTE without a fast Z / B); void | logs\fast.log |
| `--controls --fast`, 12 jobs | 214 controls: Z 104/104, B 106/106, smoke 4/4, 0 mismatches, DRAW-Z2 match. Wall 148.6 s against 180; 1254.5 control-seconds against 1400. Gate met | logs\fast2.log |
| Scratch acceptance (acc\: S1 r13, S2 r14, S3 r12, S4 r6 force-accepted with p6\dbg\force_accept.py, none forced past a check; then `check_sketch.py s6 --rev 4`) | S6 r4 24/24: S6-3 27, S6-4 44, S6-5 42, S6-6 10, S6-7 29, S6-9 18 links; S6-8 0.263 against 0.30 (torque term 0.071, sum 0.335) | logs\force.log, logs\dry_s6.log |

The full `--controls` and `--stale` were not run. "temp left by DRAW-Z2" (and the FPR, R7, SEL-Z3, ACC-B4, M1PX lines) also print in the P9r3 runs; the runner removes them.

Live files changed: sketch_common.py, checks_s4.py, s4_spec.yaml, s6_ring_gear.py, proposed_params.yaml, fixtures/step15r2_fixtures.py, fixtures/step15r2b_fixtures.py, fixtures/s3_fixtures.py, fixtures/manifest.yaml, fixtures/fast.yaml. All are LF. The new wip files are s4_*_r6.* and s6_*_r4.*, plus partial control results.

## 5 Sign-off

| Item | Evidence | Signer |
|---|---|---|
| TXCL-Z2 / B2 (FIX 1), TXCL-B 10 / TXCL-Z 14 (FIX 2) | items 1, 2; sweep | Software Engineer |
| `label_rules` scope, DRAW-Z3 / DRAW-B7, DRAW-Z2 in `--fast` (FIX 3, Design Note 40 R1) | item 3; red_pre, green1, fast2 | Software Engineer |
| Re-plants K4-B38, K4-B52, FAST-B4; s3_fixtures note strip; SUBNOTE full_only | section 2 | Software Engineer |
| SUBNOTE (W1); sub-artist note form | item 4 | Designer |
| `drill.kerf_standoff_jig` expr (K2), K2-B8 | item 5 | Designer |
| S4 advance text and source (K1); S6 hidden-node wording (N2) | items 6, 7; S4 r6, S6 r4 | Designer |
| slice_numbers on the params kerf and pole, SLICE-Z / SLICE-B (LF1.5r3-1, Design Note 40 R2) | item 6 | Loftsman |
| TP1.5r3-1 | deferred | Topologist (no action) |

| 1.5 | 2026-12-02 | P9r3b (Engineer, `step1.5_engineer_revision_r3b.md`): SWE FIX 1 (TXCL-Z2, TXCL-B2 by deletion of the `_inside_axes` exemption), FIX 2 (TXCL-B 10 px, TXCL-Z 14 px; sweep pins the rule to 10 to 13.5), FIX 3 / Design Note 40 R1 (`label_rules(spec)` scopes LABEL_WITH and LABEL_POSES on place_plan_labels, place_labels, k4, k4_np, leader_drawn_issues, leader_issues; DRAW-Z3 red pre-change, DRAW-B7); Designer W1 (K4 sub note, SUBNOTE-Z, -B, -B2, -PRE-Z; red pre-change), K2 (`drill.kerf_standoff_jig` expr `drill.head_length`, K2-B8 red pre-change), K1 and LF1.5r3-1 / Design Note 40 R2 (slice_numbers back on params kerf and pole, advance text says so; SLICE-Z red pre-change, SLICE-B), N2 (S6 note names "hanger strut (stand-in) 90-150"). TP1.5r3-1 deferred. Re-planted K4-B38, K4-B52 (pre-existing since P9r3), FAST-B4 39 to 41. S4 r6 14/14 (pixels = r5), S6 r4 19/24 (stale certifiers; one note line changed); S1 r13, S2 r14, S3 r12 pixels unchanged (cmp), not redrawn. `--fast` 148.6 s, 1254.5 control-seconds, 0 mismatches; touched `--only` runs matched; scratch acceptance S6 r4 24/24. Next: sign-offs (SWE, Designer, Loftsman), run of record. |
