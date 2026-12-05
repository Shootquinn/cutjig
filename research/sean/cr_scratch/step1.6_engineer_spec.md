# Step 1.6 (b) The Engineer: S5 spec, checks skeleton, stub and stockmap keys (sean, 2026-12-05, spawn p2)

## Corrections to the brief

1. The block-out sheet changed after the Designer's review. Hold-list l.31 and l.32 now read "accepted 2026-12-05", and a new l.41 names the top stop sleeves, descent-stop posts and home-switch brackets (MEASURED, docs/blockout/blockout_2026-12-04.md l.31, l.32, l.41). Designer 1.6 (a) correction 4 ("no hold-list line names them") no longer holds. The spec cites l.41 for those nine pieces.
2. The Designer table puts the home-switch "bracket, `not_drawn` in S3" against `home_switch_a/_b/_c`. S3 holds rows `home_switch_a/_b/_c` for the switch bodies, and the bracket is an S3 `not_drawn` entry (MEASURED, s3_spec.yaml l.1776 and not_drawn). The spec maps the brackets as `home_switch_<k>/bracket` (held, l.41) and lists the switch bodies in `not_drawn` as bought.
3. "The stub through the loader" ran as `check_sketch.py s5 --rev 0 --wip-dir <spawn scratch>/wip`. No S5 record exists in docs/sketches/wip/. The red-first record of rev 0 is a 1.6 (c) run.
4. The spec's label numbers use the string-subscript form `stock.on_hand[i]['length']` and `frame.members[i]['cut_mm']`. `check_stack.eval_expr` reads integer subscripts only, so K4 errors on the stub (MEASURED: "unsupported expression node Constant"). This is harness item H-S5-1 (section 5). checks_s5.py resolves the form itself (`_ev`).

## 1 Overlay keys added

Appended namespace `stockmap` to docs/sketches/proposed_params.yaml (lines 696 to 703; the Designer's dry-run block verbatim, plus a header comment). No other line moved (MEASURED: `diff` against the pre-edit copy shows the append only; SHA-256 557fdc7c... before, c38246f8... after).

| Key | Value | Status | expr |
|---|---|---|---|
| `stockmap.kerf` | 3.0 mm | ASSUMED | none |
| `stockmap.tube_length` | 6000 mm | ASSUMED | none |
| `stockmap.column_length` | 1965.4 mm | DERIVED | `frame_upper.top_tie_z - base.plate_thickness - frame_upper.foot_plate_thickness` |
| `stockmap.stub_length` | 40 mm | DERIVED | `frame_upper.tie_box_height - 2 * frame_upper.tie_flange_thickness` |
| `stockmap.arm_length` | 18 mm | DERIVED | `frame_upper.radius - profile.width / 2 - jackscrew.pitch_radius - jackscrew.nut_flange_od / 2` |

K2 on the live overlay passes: 614 leaves, no shadow, 94 expr leaves agree within 0.05 (MEASURED, S5 rev 0 K2 row).

## 2 s5_spec summary

File docs/sketches/s5_spec.yaml, 308 lines. Fields: `question` (detail 1.6), `view: stock`, `script: s5_stock_map.py`, `stock_figure` (bar height `profile.height`, pitch `profile.height + profile.height / 2`), one inset `bought_table` (view stock, `table: true`).

**Feature rows (29).**
- 17 bar rows `oh_<len>_<n>`, one per on-hand piece. Each has `bar: {entry, piece}` into `stock.on_hand`, and its label number comes from `stock.on_hand[i]['length']`. 13 carry `unused: true`.
- 9 segment rows: `seg_base_frame_{rail,end,plate_support}_{1,2}` (whole, cut `frame.members[i]['cut_mm']`) and `seg_bracket_guide_{a,b,c}` (cut `stockmap.arm_length`, from `k * (stockmap.arm_length + stockmap.kerf)`, height `jackscrew.guide_allowance`).
- `left_oh_728_1` (length `stock.on_hand[3]['length'] - jackscrew.count * (stockmap.arm_length + stockmap.kerf)` = 665.00, DERIVED).
- `rip_oh_728_1` (height `profile.height - jackscrew.guide_allowance - stockmap.kerf` = 27, DERIVED).
- `callout_kerf` (key `stockmap.kerf`).
- Cut ticks are sub-artist `oh_728_1:ticks`, count `jackscrew.count`.
- The segment field is `bar_row:`. The first draft used `on:`, which the loader refused (YAML 1.1 reads `on` as true; SW-1 class, caught by `load_spec` on the first run).

**Allocation entries (76),** STOP S5-0 item 4, keyed by source row id:

| Class | Entries | Members |
|---|---|---|
| on_hand | 9 | `base_frame/rail_1, _2`, `base_frame/end_1, _2`, `base_frame/plate_support_1, _2` (whole), `bracket_guide_a, _b, _c` (728 #1, cut + rip, flag `simpler_arm`) |
| bought_raw | 20 | `frame_upper_a, _b, _c` (rows frame_upper_k + tie_post_k), `top_tie_plate/stub_a, _b, _c`, `top_tie_plate/flange_top, _bottom`, `top_tie_plate/web_inner, _outer`, `foot_plate_a, _b, _c`, `base_plate`, six `hanger_*` |
| bought_component | 6 | `rail_a, _b, _c` (length from s6_spec.yaml rail_k z_rule, `from_row`), `carriage_a, _b, _c` ("bought HGH15CA") |
| outside | 3 | `ring_ear_a, _b, _c` ("ring body (upper assembly), outside the stock map") |
| held | 38 | anchor and guide blocks (l.38); stop sleeves, descent posts, `home_switch_<k>/bracket` (l.41); carriers, seats, fillers, box (l.32); pads and arms (l.36; arms flag `simpler_cleat`); `park_pin_block` (l.40); six `hanger_*/end_fittings` (l.34) |

Evaluated cuts (DERIVED, `evaluate_allocation`, MEASURED from the run): base_frame/end_1 488.0, bracket_guide_a 18.0, frame_upper_c 1965.4, top_tie_plate/web_inner 1266.062, hanger_90_30 750.473, rail_c 851.4; carriage_c and ring_ear_c have no cut. X2-3 finds `rail_c`, `carriage_c` and `ring_ear_c` among the members.

**Bought table (18 rows).**
- `bo_1` to `bo_9` carry the sheet's part and stock text. Their size and stock numbers are expressions, and qty is the count of allocation entries naming the row.
- `bc_rail`, `bc_carriage`, `out_ear`.
- Six held rows `hld_l32`, `l34`, `l36`, `l38`, `l40`, `l41`.

**s5_checks.**
- S5-1: bars per length at most `stock.on_hand` qty; every piece has its bar row.
- S5-2: scope patterns over the accepted S1, S2, S3, S6 specs, pieces of `base_frame` (from `frame.members`) and `top_tie_plate`, no-row members, and Step 2 record R2-4 (X2-3 regex). It also carries the one-tube premise on the three columns from the S2 z_rules.
- S5-3: per bar cuts + kerfs at most the length (a whole length takes no kerf); `agree` premises (rail = `icd.footprint_x`, end = `icd.footprint_y - 2 * profile.width`); tube plans against `stockmap.tube_length`.
- S5-4 (Design Note 53 (3)): sheet `docs/blockout/blockout_2026-12-04.md`, section "## 1 Cut list", rows 1 to 9; part, qty, stock and size compared, numbers within half a unit of the printed last digit.
- Each check has a drawn branch that fails closed on the stub.

**reported_items (7):** `s5_leftovers`, `s5_cut_whole`, `s5_1540`, `s5_tube_plan`, `s5_stock_lines`, `s5_simpler_stock`, `s5_drawn_bars` (needs_drawing). Values from the stub run (DERIVED):
- 728 #1 left 665.00. The jig uses 3254.00 + 9.00 kerf of 15688.00, and 12425.00 stays with the shared stock.
- 6 whole and 3 cut on-hand pieces, 3 rips. Bought raw: 14 saw cuts and 6 blanks; 3 vendor cuts.
- 0 of the 1540s assigned.
- Columns leave 94.80; the stubs need 129.00, 2 fit in the remnant.
- 9 stock lines.

**not_drawn (7):** ring-mounted upper parts; lead screws and nuts; lift motors, couplings and coupling sleeves; park pin set; load cells; fasteners; home switch bodies. `figure_note` names each head and states that no 1540 is used. `part_list` has 9 lines.

## 3 Skeleton and stub

docs/sketches/checks_s5.py (551 lines):
- `STUB_EXPECT`: guard K1, K2, K3, X1; red K4, K9, S5-1 to S5-4, RPT.
- `STUB_CAUSE`: S5-x and RPT absent. K4 and K9 are red by content on the stub, as S4.
- `SOURCES` for S5-1 to S5-4. `RECORD_SET = ()`. No `K_CHECKS` (K_BY_SKETCH s5 applies).
- Check bodies `s5_1` to `s5_4` (key branch written, drawn branch reads `sc.pieces` / the inset texts `note:bought_table:<id>`) and `reported(ctx)`.

**Allocation hook interface (1.6 (c)).** `checks_s5.allocation(ctx)` returns a list of dicts, one per spec allocation entry. Each dict holds `member, class, stock, source, cut_mm, qty, rows, table, flag, hold_line, specs, source_length_mm, rip_mm, agree_mm, size_mm`. In `run_sketch`, when the checks module defines `allocation`, the record writer sets `rec["allocation"] = smod.allocation(ctx)`. `step2_check.x2_3` reads `member` and `stock`. Z: the live record carries 76 entries including rail_c, carriage_c and ring_ear_c. B: with the hook call deleted, X2-3 reports `s5_format`; with one entry dropped, S5-2 and X2-3 report `absent_s5`.

docs/sketches/stubs/s5_stub.py (18 lines): `setup_figure("stock", insets=spec insets)`, then the first bar row's outline at its `stock.on_hand` length, keyed by `stock_figure.name`.

## 4 Runs

TMP entries: 2 before, 2 after (mpl, system-commandline-sentinel-files). One `checks_s5.cpython-312.pyc` written by a worker into docs/sketches/__pycache__ was deleted.

| Run | Result | Time |
|---|---|---|
| `check_sketch.py s5 --rev 0 --wip-dir <p2>/wip` | K1, K2, K3, X1 pass (guard). K4 error (H-S5-1). K9 fail (content: 28 rows without a patch). S5-1, S5-2, S5-3, S5-4 fail with cause absent (the key branches pass, then each drawn branch finds no row). RPT fail with cause absent (`s5_drawn_bars`) | about 18 s |
| Key branches with no figure, plus four planted B (informal, `dry_b.py`; the B fixtures are (c) work) | Z: every key branch passes, then absent. B S5-1 five 1540s: fires ("5 bars used, 4"). B S5-2 without bracket_guide_c: fires. B S5-3 a 1000 from a 980: fires (left -23.00). B S5-4 sheet row 1 at 1975.40: fires | under 30 s |
| `--stale` | 5 records, 0 differences; deps 5, 0 exempt, 0 differences; X1 pass, 137 shared rows | 19 s |
| `--controls --only "K2*"` (overlay edit) | Z clean 2/2, B fired 8/8; sibling_lint 0 over 104 pairs | wall 11.9 s, 44.8 control-s |
| `--controls --fast` | Z clean 117/117, B fired 121/121, smoke 4/4, rc 0; sibling_lint 0 over 790 pairs | wall 165.0 s, 1416.6 control-s (budget 180 s / 1660) |

Controls selection: the K2 family (the overlay changed). No S5-x or allocation-hook controls exist yet, and no K-family code was edited. The partial results files are docs/sketches/wip/fixtures/controls_results_partial_20261205T090307Z_4472_b2b516.json and ..._20261205T090328Z_8428_807115.json. Scratch outputs are in D:\Unleashed Robotics\_scratch\cutjig\open3\p2\ (wip/s5_checks_r0.json, wip/s5_summary_r0.md, fast.txt, dry_b.py, proposed_params.before.yaml).

## 5 Open items for the sign-off

1. **H-S5-1 (The Software Engineer, (c)).** `check_stack.eval_expr` needs string-constant subscripts (`key[i]['field']`), with a Z and a B. Until then K4 errors on every S5 run, and label numbers on the bar, base-frame and leftover rows go unjudged.
2. **H-S5-2 (The Software Engineer, (c)).** The table inset has no `FIGURE_LAYOUTS["s5"]` rectangle, so INSET_RECT puts it over the bars. K3 passed on the empty inset but will judge the table Axes for grids, equal aspect and (mm) labels. It needs a rectangle and a ruling on `table: true`.
3. **Allocation hook in `run_sketch` (c):** the interface is in section 3. Record deps must also carry the files S5 reads outside docs/sketches: the block-out sheet, research/sean/cr_scratch/step2_lift_decision.md and the accepted S1/S2/S3/S6 records (S5-2 resolves their specs through `ctx.specs_read`; `_rel_here` keeps only the name for an outside path). Otherwise `--stale` cannot see a sheet edit.
4. **S5 keys_read** carries the drill-stack keys (stop.*, holder.*, collar.*, upper.*; 60 keys, MEASURED). They come from `evaluate_spec` and `check_stack.reported` on a spec with no pose, and from `global_vars` for the rail `from_row`. The rail lengths depend on park_tip, so part of this is real. The pose-free stack and reported reads are not: an S5 record would go stale on a drill-stack key change. Ruling at (c): skip the stack and reported reads for view `stock`, or accept them. `write_summary` also prints the drill-stack reported lines into the S5 summary.
5. **Designer sign-off items:**
   - home-switch bodies are `not_drawn` as bought;
   - hexapod end fittings are six held no-row members `hanger_*/end_fittings` (Designer section 1 row 29 has them, section 5 does not);
   - the stop sleeves, posts and switch brackets cite hold l.41;
   - bracket arm and descent cleat flags are as in Designer section 7.

## 6 Gameplan lines to change

1. Detail 1.6, Params keys line (l.431), fragment. Supersedes step1.6_designer_params_review.md item 1.
Old:
```
new S5 keys (kerf) in their own overlay namespace (1.6 (a)).
```
New:
```
new S5 keys in the overlay namespace `stockmap` (set at 1.6 (a), research/sean/cr_scratch/step1.6_designer_params_review.md section 3; written at 1.6 (b), research/sean/cr_scratch/step1.6_engineer_spec.md section 1): `stockmap.kerf` 3.0 and `stockmap.tube_length` 6000 (ASSUMED), `stockmap.column_length`, `stockmap.stub_length`, `stockmap.arm_length` (DERIVED, expr on each); spec docs/sketches/s5_spec.yaml (29 rows, 76 allocation entries, 18 bought-table rows).
```

2. Detail 1.6, Record interface line (l.433), fragment.
Old:
```
written by the record writer from `checks_s5.py` (hook added at 1.6 (c) with its own Z and B)
```
New:
```
written by the record writer from `checks_s5.allocation(ctx)` (the evaluated spec `allocation` block, one dict per entry {member, class, stock, source, cut_mm, qty, rows, table, flag, hold_line, specs, source_length_mm, rip_mm, agree_mm, size_mm}; classes on_hand, bought_raw, bought_component, outside, held; stored as rec["allocation"] when the checks module defines allocation(); hook added at 1.6 (c) with its own Z and B; record deps to carry the block-out sheet, step2_lift_decision.md and the accepted records S5-2 reads)
```

3. Detail 1.6, Reported line (l.442), fragment. Supersedes step1.6_designer_params_review.md item 2.
Old:
```
leftovers per length after kerfs (kerf ASSUMED, key set at 1.6 (a))
```
New:
```
leftovers per length after kerfs (`stockmap.kerf` 3.0, ASSUMED, set at 1.6 (a)); the bought-tube plan (columns from one `stockmap.tube_length`, stubs from a second length)
```

4. Detail 1.6, Reported line (l.442), fragment.
Old:
```
distinct stock lines; members a simpler stock choice would remove (flag only, to the Step 4a list; Design Note 51 (D3)).
```
New:
```
distinct stock lines; members a simpler stock choice would remove (flag only, to the Step 4a list; Design Note 51 (D3)); RPT ids s5_leftovers, s5_cut_whole, s5_1540, s5_tube_plan, s5_stock_lines, s5_simpler_stock, s5_drawn_bars (s5_spec.yaml reported_items).
```
