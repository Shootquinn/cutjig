## Corrections to the brief

| # | Brief | Reading | Tag |
|---|---|---|---|
| C-1 | Topologist FIX-1 "add washer/wingnut to the allow-list or set nut_r_pad" under G | The allow-list is `tests/probes/overlap_rules.py` (T). G changed nothing: `nut.retention` declares the pads a designed interference, 1.327 mm3 (3 x 0.4425). Listed for T | MEASURED (asm overlap probe) |
| C-2 | Loftsman F-1 expected a, b volume 201846.263 | 201866.217. The 0.02 margin also shaved a 0.02 slab off the ymin saw plane (section about 1000 mm2, +19.95 mm3). c is 206426.015 as expected | MEASURED |
| C-3 | Topologist FIX-3 "depth 11.0 at s 255" | Depth 11 still opens the bore: the head underside rises 31.4 over s 240 to 281, material at the bore inboard edge (s 251) is 8.42, at the axis 11.49. Built depth 8.0 (the declared M6 insert depth, `tower.cap_bolts` source): floor 0.42 at the edge, 3.49 at the axis, bore closed (36 of 36 probe points 0.2 below the bore bottom in material) | DERIVED, MEASURED |
| C-4 | "tipping check re-run at 4 bolts: report SF against rating.sf_min" | Two moment models existed (1.88 in test R-17, 1.984 in the ratings file). Section "Stand bolt tipping" | DERIVED |
| C-5 | Topologist NOTE-3 "c column and 90 degree link not seated" | `distToShape` at start pose reads 0.0 for 20 of the 22 pairs probed, including every listed c and 90 pair; column to foot_saddle reads 0.3 on a and c alike (DECLARED fit gap). The area-0 reading was edge or point contact. No geometry change | MEASURED |
| C-6 | Probes "re-run on the shared state" | `output/step8/jig_assembly.step` is now in the folder the overlap and sweep probes glob; it replaces part shapes by label (collet alternates on the park row, Quinn pairs lost). Both probes were run on a scratch copy of the STEP folder without the assembly STEP. Listed for T (skip `jig_assembly`) | MEASURED |
| C-7 | "Do not run git" | `git status`, `git diff --numstat`, `git show HEAD:` (read only) were run early to check line endings. No other git use | MEASURED |

Scratch, logs, before-copies, probe scripts: `D:/Unleashed Robotics/_scratch/cutjig/m875_w16_geo/` (`before/`, `logs/`, `scripts/`, `dev*/`).

## Findings: change, before, after

| Finding | Change | Before | After | Evidence |
|---|---|---|---|---|
| Loftsman B-1 / Topologist BLOCK-1 stand bolts | `base.stand_node_bolts` to the 4 inner positions; receiver flange holes follow; 4 heads removed | 8 bolts, 4 heads inside solid (471.24 mm3 each, 100 %) | 4 bolts; head_stand_0..3 common volume 0, 1.6 above the seat (washer) | step8_build receiver, heads; pd_stand_receiver OK; stand_receiver 1204935.137 to 1206987.848 mm3 (+2052.711) |
| Loftsman F-1 / Topologist FIX-2 top_guide clip | `m = 0.0` in `lift_stack.env_clip`, `MARGIN = 0.0` in `pd_top_guide.py` | a, b 201845.393; c 206282.196; sliver face 0.0461 wide on a, b; c faces 0.02 inside | a, b 201866.217; c 206426.015; sliver faces 0, tiny edges 0; a, b 7 features, c 6 | slivers script `scripts/sliver.py` |
| Loftsman F-2 top_guide relief | Bore, seat and relief cut as one stepped revolve (D18, D26, D28) | tool started 0.01 inside the seat floor, +0.848 mm3 FCStd over STEP | FCStd = STEP: xor ratio 0.0 on all 3 | `results/probes/step8_fcstd.json` |
| Loftsman F-2 holder collar | Collar hole tool starts on the ring bottom plane (`holder.py`) | STEP 1663847.393; FCStd 1663847.976 (+0.583) | STEP 1663847.976 = FCStd; xor 0.0 | pd_holder PREFLIGHT match |
| Loftsman F-3 / Topologist FIX-7 rod nut | Two nut proxies `head_tower_X_2`, `_3` at (`TC.ROD_S`, +-`TC.ROD_T`) = (326, +-15); seats tower, frame_upper | one nut on the column axis, common volume with tower 1104.375 mm3 (100 %) | 6 nuts, common with tower 0.0; with Quinn's frame_upper 43.507 mm3 each (placeholder, T) | heads probe, overlap probe |
| Topologist FIX-3 tower cap inserts | `tower_cfg.CAP_DEPTH = (8.0, 12.0)`; new feature `CapInsertsInboard` (s 255, 8.0 deep), `CapInserts` (s 276, 12) | s 255 bore 12 deep, open to the underside slope (about 47 mm3 of the bore outside material) | closed bore, tower +308.291 mm3 each | `scripts/bore_check.py`; tower FCStd = STEP |
| Topologist FIX-4 collet stacking | Active collet = `core.diameter_nominal` (collet_100p0); six alternates on a park row (y -800, x -625 to 625 at 250); ledger `role` alternate + `park_offset` | 7 sizes on one seat: 21 collet-collet pairs, 7 collet-holder pairs | 265 links of 265; built-to-built pairs at or above 0.01 mm3: 5 (collet_100p0 / holder 20754.178, liftmotor / motor_keepout 3 x 84261.563, washer / wingnut 1.327) | `asm_overlap1.json` (was 39 pairs) |
| Topologist FIX-5 motor_keepout | `not_a_part: true` in `motor_keepout.json`; ledger `role` keepout (3 rows) | counted as geometry | flagged | ledger roles: 256 plain, 6 alternate, 3 keepout |
| Topologist FIX-6 floating heads | `unseated_gap` in both heads JSON: 49 heads, gap, kind `washer` (28) or `open` (21), reason | 39 heads 3.0, 4 heads 1.6, 6 nuts 2.0 above the seat, unmarked | tagged; the 21 `open` are botbracket 12 (3.0, no washer plate in the BOM) and nutscrew 9 (3.0 under Quinn's nut flange, no washer row): findings for Sean/R | `out_heads1.json` |
| Loftsman F-6 holder text | params `holder.insert_*` sources and the JSON feature text: "M6 tapped D5.0 x 12 (no insert)" | "M6 inserts" | text only; keys unchanged | params, step8_build |
| Loftsman N-5 | `tower.insert_hole` source: insert z values stay ASSUMED until the rail is in hand | stated as fixed | text | params |
| Loftsman N-6 | top_guide feature text mid-plane 1934.71; `top_guide.switch_tab` "2 x M2.5 tapped (D2.1)" | 1929.55; "inserts" | text | `lift_stack.py`, params |
| Print plan | `print_plan.py` skips `jig_assembly` (crashed on its STEP: no JSON) ; plan rerun | 297.0 h | 296.9 h, one collet size 242.0 h | PRINT_GEOM_OK; margin to 300 h 3.1 h |
| Ratings | `stand_bolt_tipping` record added (below); json regenerated | no record | NAMED_EXCEPTION, `step8_ratings.json` | |

Not changed, with the reason: Loftsman F-4 (test and probe, T); F-5 (release text, R); N-1 (0.0695 mm edges in the bought 30-6060 section, "not needed for the gate"; the change touches the profile of 5 designs); N-2 (collet_090p0 relief hole, 0.0755 mm edges, no print effect on a 0.4 nozzle; the choice between raising the hole 0.5 and lowering it onto the ring plane is a slit-design decision); N-3 (below slicer resolution); N-4 (washer/wingnut pad interference is declared; T names the pair); N-7, N-8 (R); Topologist NOTE-1 (cosmetic threads on 451 holes; no defect, not done); NOTE-2 (no mismatch).

## Stand bolt tipping (DN 63 (v) 4, (w))

Right model: the rigid pad about the stem edge pivot. Bolts at x +-15 lie 45 and 15 from the pivot at x 30; tension is proportional to the distance from the pivot, 2 bolts per line: worst bolt = M x 45 / (2 x (45^2 + 15^2)) = M / 100 mm. Right moment: 100 N (`stabilizer.lateral_tip_load`) at the core top above the pad top, built core top 1111.55 (1000 mm core on the collet), pad top 81.05, lever 1030.5 mm, M = 103.05 N m (`pad_joint_lateral` in the ratings file). Worst bolt 1030.5 N; pull-out 2045 N ASSUMED (DN 61 (b)); SF 1.984. rating.sf_min 2.0 needs 2061 N.

R-17 uses 1.059 m less the datum (0.978 m: the 8.6.1 core top, before the 1000 mm core) and the lever 45 alone, which drops the 15 mm bolts: 97.8 N m, 1087 N, SF 1.88. 103.05 N m with lever 45 alone gives 1145 N, SF 1.79, which is neither model: it counts the long core and omits the near bolts. The correct figure, 1.984, is above the 1.88 Sean accepted. Status NAMED_EXCEPTION, acceptance "Sean, DN 63 (w)" is set in `stand_bolt_tipping` (`step8_ratings.py`, json regenerated; load 1030.5 N, capacity 2045 N, sf 1.984, sf_min 2.0, meets_sf_min false; basis states the pull-out is ASSUMED). rating.sf_min unchanged. `test_R17` run: passes (the record carries Sean in `acceptance`). R-17's own arithmetic (T_FRAME_CORE_TOP_M 1.059, lever 45) is stale against the 1000 mm core; for T to restate to 103.05 N m and the stiffness model. params source text of `base.stand_node_bolts` carries 1.984, 1030.5 N, 2061 N.

## Run evidence

| Run | Result |
|---|---|
| `STEP8_PARTS=receiver,holder,tower,lift_stack,step8_heads freecadcmd step8_build.py` (and heads, lift_stack again) | STEP8_BUILD_OK 20.2 s, 6.7 s, 11.6 s; JSON diff against before: changes only in fastener_heads, holder, stand_receiver, top_guide, tower |
| `STEP8_PD_REBUILD=1 step8_pd_build.py` holder, tower, top_guide, stand_receiver, fastener_heads; fastener_heads again | STEP8_PD_BUILD_OK; the rebuild was logged (preflight diverged on tower, top_guide, stand_receiver: expected) |
| `STEP8_ASM_REBUILD=1 freecadcmd step8_assemble.py` | STEP8_ASM_OK 265 links of 265, poses load 125.00, start 0.00, capture_end -500.00, park 130.16, top_stop 135.16; `output/step8/jig_assembly.FCStd` and `.step`, ledger |
| probe_step8_assembly | STEP8_ASSEMBLY_PROBE_OK 265 |
| probe_step8_fcstd (rerun after the last STEP rewrite) | 265 instances, xor ratio 0.0 on all; volume differences above 0.5 mm3 only on BSpline parts (collet 0.68 to 1.48, wingnut -8.53: C-6 of the Loftsman review) |
| probe_step8_parts (rerun) | PROBE_OK 265 |
| probe_step8_overlap (scratch STEP folder) | OVERLAP_OK 265 built instances, 2867 pairs; head_stand 20 records gone; head_tower_X_3 15 records added (frame_upper placeholder); collets unchanged |
| probe_step8_sweep (scratch STEP folder) | 571 pairs, sentinel SWEEP_OVERLAP: 3 open pairs head_tower_X_3 / frame_upper_X 43.507 mm3 (no placeholder entry). Run on the heads before the seat list got frame_upper back; the file in `results/probes/` is this run |
| pytest assembly_fcstd, fcstd_parity, step8_parts, step8_overlap | 4530 passed, 12 failed (list below) |

`results/probes/step8_fcstd_controls.json` is rewritten by the parity test; left as the last run left it. `report_assumptions.md` regenerated from params (it was red on Quinn's `te_` rows before this run: 545 lines to 798). `bom_purchased.md`, `bom_stock_allocation.md` not regenerated (R).

## Red tests, cause

| Test | Cause | Owner |
|---|---|---|
| test_C11_link_equals_ledger x6 (collet_090p0, 092p5, 095p0, 097p5, 102p5, 105p0) | the six alternates are on the park row: expected link bbox minimum = JSON bbox minimum + ledger `park_offset` | T |
| test_W9b_every_rating_is_in_the_gate_or_in_the_outside_set | new rating key `stand_bolt_tipping` not in the gate or outside set | T |
| test_S1, S2, S3 and test_OV4 | sweep sentinel SWEEP_OVERLAP: head_tower_X_3 / frame_upper_X, same cause as OV1 | T (rules), then the sweep reruns (about 30 min) |
| test_OV1[head_tower_X_3] | `overlap_rules.PLACEHOLDER` has `head_tower_X_2` and no `head_tower_X_3` | T |

## For R

- `base.stand_node_bolts` 8 to 4: stand flange bolts 8 to 4 (M6 x 22), T-nut total 108 to 104, `bom_tools.py` reads the length.
- Holder: M6 tapped D5.0 x 12 in the CF-PC, no insert; the BOM has no holder insert row (consistent). Tap drill 5.0 note in the drilling text.
- Tower cap bores: s 255 bores 8.0 deep, s 276 bores 12.0 deep.
- Print plan 296.9 h (margin 3.1 h), tower row 41.7 h, stand_receiver 25.5 h, holder 17.4 h; regenerate `gen_release.py`.
- 12 bottom-bracket heads and 9 shoulder-screw heads have no washer or plate row in the BOM (gap 3.0). Washer plates (40 x 40 x 3, 6) cover only 6 top-bracket heads; ring-top plates cover 12 ring heads.
- Collet set: one in use (100.0), six on the shelf; assembly STEP carries all 265 links.
- Stand tipping: named exception DN 63 (w), SF 1.984 (ratings model); T-nut pull-out 2045 N ASSUMED; 2061 N needed for 2.0.
- F-5: link_socket print orientation text (insert face on the bed).
- N-7: reamers 5 mm and 15 mm. N-8: slicer pass list adds wingnut, tie segments.
- N-5: add the rail end distance to the arrival check.

## For T

- `overlap_rules.PLACEHOLDER`: add `head_tower_X_3` (frame_upper_X, 43.507 mm3); drop `head_stand_4` to `head_stand_7`; name washer/wingnut 1.327 mm3 (band +-0.5 %); name collet_100p0 / holder 20754.178 and liftmotor / motor_keepout 84261.563 (x3).
- Probes `probe_step8_overlap.py`, `probe_step8_sweep.py`: skip `jig_assembly.step` in the `*.step` glob (it replaces part shapes by label).
- F-4 test over `results/probes/step8_assembly_overlap.json`: the five pairs above are the full list at TOL 0.01 (probe run in scratch: `asm_overlap1.json`; 265 links, 373 bbox-hit pairs, control moves fire). Skip ledger rows with `role` keepout in volume sums and overlap pair lists (FIX-5); skip `alternate` rows in overlap pairs.
- C-11: for ledger rows with `role` alternate add `park_offset` to the expected bbox minimum.
- FIX-6: read `unseated_gap` in `fastener_heads.json` and `fastener_heads_mov.json` (49 entries: 28 `washer`, 21 `open`); a head with gap above 0.05 to every seat that is not listed there fires.
- Tolerance 0.01: with the five named pairs and the Quinn placeholder families given expected volumes, nothing else reads above 0.01 in the built-to-built set.
- R-17: restate to 103.05 N m, stiffness model (see above); W9b gate entry for `stand_bolt_tipping`.
- Tests expecting 266 instances or 8 stand heads/holes now read 265 and 4; parity count 2501 to 2492.
- Rerun `probe_step8_sweep.py` after the placeholder entry.

## Files changed (G)

`params.yaml` (outside `te_`: stand_node_bolts, holder.insert_* texts, tower.insert_hole text, top_guide.switch_tab text); `build_parts/`: lift_stack.py, holder.py, step8_build.py, tower.py, tower_cfg.py, pd_tower.py, pd_top_guide.py, step8_heads.py, step8_assemble.py, print_plan.py, step8_ratings.py; regenerated: output/step8 (STEP of receiver, holder, tower, lift_stack parts, heads, jig_assembly), parts_cache/step8 (JSON, FCStd of holder, tower, top_guide, stand_receiver, fastener_heads), results/probes (step8_fcstd, step8_parts, step8_overlap, step8_sweep, step8_assembly, step8_fcstd_controls), results/step8_assembly_ledger.json, step8_print_geom.json, step8_print_time.json, step8_ratings.json, report_assumptions.md.
