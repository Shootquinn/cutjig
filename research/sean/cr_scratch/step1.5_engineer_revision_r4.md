## Corrections to the brief

1. R1: the r4 renderer already split the 90-150 strut at the barrel face. It used clip regions, the hidden interval started at u 76.20, z_S 390.47, and HDEP was clean (MEASURED, logs\dry_s6_split0.log). The fault was in the pixels. The dashed copy ran node to node with its dash phase counted from the top node, so the run opened on ink at the face. Its two 6.25 px gaps fell inside the drill_tube hatch. The fix (item 1) draws each hidden run as its own Line2D from the face, opening on its gap. The new check reads the saved pixels.
2. R2: the stabilizer ring was drawn r 100 to 165 in every pose. At start the lift-motor grey fill (drawn later) covered x 147.84 to 165, so the visible ink ended at x +-147.50 (MEASURED). The ring is the nearer body: its front lies at y <= 0 over that band, the motors at y >= 72.80. The fix draws the ring on top and dashes the motor's hidden edge.
3. K7 on S1 r14 at start reads liftmotor_a, _b | stabilizer_ring as "undeclared:plan-separated", distance 10.274 (circumscribed footprint). The gate's 19 mm is the true square.

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p9r4\, with pre\ (live sources before P9r4), pre_tree\ (live tree on pre\ sources plus the new fixture file), dev\ (S2, S3, S4 drawn at rev 90), acc\ (scratch acceptance copy), crops\, py\ and logs\. TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp, with PYTHONDONTWRITEBYTECODE=1, MPLBACKEND=Agg and python -B. Nothing was written to C:. No --accept was run in the live tree and git was not used. No python process is left running (MEASURED, tasklist 0).

## 1 Items

| # | Item | Dry run (MEASURED) | Fix | Control | Class scope |
|---|---|---|---|---|---|
| 1 | R1, S6 F1, hanger_90_150 | **r4 form** (STRUT_SPLIT False; logs\dry_s6_split0.log): HDEP clean; HDPX fires 4 times: on each of 90-150 and 210-270 the hidden run opens on ink at its break, 1.5 to 4.5 px past it; 3 solid cap pixels at each hidden node end. **Live** (dry_s6_split1.log): HDPX, HDEP and NODE clean on section_full. The solid run ends at the face (u 76.20, z 390.47), then a 6.25 px gap, then dashes to the node (crops\s6_9150_split1.png, \_sol.png, \_cp.png). K4, K5 and K9 pass on S6 r5 | sketch_common.depth_split, strut branch, flag `STRUT_SPLIT`: one dashed Line2D per hidden interval from its break with a visible run to its far end. Style `strut_hidden_style` = STRUT_HIDDEN_LS with offset equal to the dash length, so the run opens on its gap. A hidden node end's clip quad extends HDEP_BAND past the node, which removes the solid end cap. The visible centreline stays one node-to-node Line2D (stand-in admission, NODE and HDEP unchanged) | HDPX, new K8 clause `strut_px_issues`, run on every section Axes: the strut's Line2Ds are rendered alone at the figure dpi. (p1) No solid-style pixel projects into a hidden interval, which is recomputed by the depth rule, more than 1.5 px past its ends. (p2) The first 1.5 to 4.5 px of a hidden run past its break carry no ink. HDPX-Z (live S6) clean. HDPX-B: solid Line2D over the far 3/4 of the 210-270 hidden run, fires 1. HDPX-B2: solid 1 mm Line2D (about 2.5 px) at the middle of the 90-150 run inside the barrel, fires 1 (12 px). HDPX-B3: the r4 form, fires 2. HDPX-PRE-Z: B with HDPX_CHECK False, clean | every stand-in strut in every section Axes (depth_rows, kind strut). Struts are drawn only in S6 section_full; S2 and the S6 inset draw strips in plan, which take no depth split |
| 2 | R2, S1 F1, stabilizer_ring | **r13 form** (SIDE_RESTACK False; logs\dry_s1_restack0.log): visible extent of stabilizer_ring per pose: load, capture_end and park -165.00 to 165.00, start -147.50 to 147.50. SIDEXT fires 1 (start). **Live** (dry_s1_restack1.log): -165.00 to 165.00 in all four poses; SIDEXT clean. The only splits made are liftmotor_a and _b under stabilizer_ring at start. K5, K7 and K9 pass on S1 r14 (K7 start pair: crop under Correction 3). Ring on top, motor edge dashed behind it (crops\s1_start_restack1.png, s1_start_diff.png) | sketch_common.side_restack (flag `SIDE_RESTACK`), called by s1_side_poses before finish_axes. For a solid area T and an opaque fill O of another row drawn above it that overlap, where T is nearer at every x of the overlap, O is clipped outside T, a dashed unfilled copy of O draws inside T, and T is drawn after O. Front depth: round footprint y_c - sqrt(R^2 - (x - x_c)^2), else the low end of the depth band; viewer at -Y. Scope filter: T and O differ in spec `moves`. Without the filter the same rule also split nut_a/_b under ring and motor_shaft_a/_b under motor23_a/_b in every pose (MEASURED, first restack1 run). Those pairs do not change by pose and were left out | SIDEXT, new K8 clause `side_extent_issues`, side views with more than one pose figure: a row whose projected x band is equal in every pose has an equal visible drawn x extent (edge samples inside its own clip and under no opaque fill drawn above). SIDEXT-Z (live S1) clean. SIDEXT-B: the r13 form at start, fires 1. SIDEXT-B2: ring drawn to x +-146 at load, fires 1. SIDEXT-PRE-Z: B2 with SIDEXT_CHECK False, clean | every part whose drawn extent changes by pose: every row of a multi-pose side view (S1, four poses). Renderer: pairs in relative motion |
| 3 | Redraw | below | S6 r5, S1 r14. s1_mass_report r14 is byte-identical to r13 (cmp), so S2 is not redrawn. S2 r14, S3 r12 and S4 r6 (both figures) drawn at rev 90 from the live tree are byte-identical to the wip PNGs (logs\cmp_s234.log) | | |
| 4 | Runs | section 4 | | | |

Pre-change red (logs\red_pre.log, all nine new fixtures on pre_tree): every control errors with AttributeError (strut_px_issues, HDPX_CHECK, side_extent_issues and SIDEXT_CHECK do not exist). Pre-change drawings against the new checks: the r4 form fires HDPX (p2) and the r13 form fires SIDEXT. These are the dry runs above, and HDPX-B3 and SIDEXT-B reproduce them on the live copy.

## 2 Control and record changes

| Row | Change | Reason |
|---|---|---|
| HDPX-Z, -B, -B2, -B3, -PRE-Z; SIDEXT-Z, -B, -B2, -PRE-Z | new (9), fixtures\step15r4_fixtures.py | items 1, 2 |
| fast.yaml | HDPX and SIDEXT in full_only (least-time Z needs a live S6 or S1 build; HDPX-Z 104.8 s alone, SIDEXT-Z 77.6 s alone) | FAST-Z rule |
| FAST-B4 | planted 41 to 45; desc 40 to 44 issues | two new full_only families |
| fixtures\s6_verd_issues.json | regenerated with `write_s6_verd_issues`: 4 lines added, the HDPX firings of the faithful fixture drawing (both struts: solid pixels on the hidden run, no opening gap). Its strut hidden runs already fire HDEP in the record | 22 S6-VERD family rows read the record (logs\green1.log; matched after, green2.log) |
| RST-B2 | planted 3 to 6 | HDPX fires 3 on the same plant (hanger_210_150 drawn whole: solid pixels and two breaks with no gap) |

## 3 Records per sketch (live wip, MEASURED)

| Sketch | Pixels | Record | Result |
|---|---|---|---|
| S6 r5 | 128 px differ from r4, bbox x 1021 to 1501, y 2016 to 3801 (the two strut hidden runs; logs\s6_diff.log) | s6_ring_gear_r5.png 17:58:09; s6_checks_r5.json, s6_summary_r5.md 18:00:39 | 19/24. Not passing: S6-3 to S6-7, stale certifiers (as r4). K4, K5, K8, K9, S6-9, S6-11 pass |
| S1 r14 | start: 1900 px differ, bbox x 462 to 961, y 1860 to 1893 (ring ends and motor edges); load, capture_end, park byte-identical to r13 (logs\s1_diff.log) | s1_pose_*_r14.png 17:57:30 to 17:57:37; s1_checks_r14.json, s1_summary_r14.md 17:59:52; s1_mass_report_r14.json | 19/19 |
| S1 mass report | s1_mass_report_r14.json byte-identical to r13 (cmp) | | S2 not redrawn |
| S2 r14, S3 r12, S4 r6 | byte-identical (cmp, rev 90 dev draw) | unchanged | |

## 4 Runs (MEASURED; no other agent running controls)

| Run | Result | Log |
|---|---|---|
| New fixtures on pre_tree (pre-change code) | 9/9 error (check absent) | logs\red_pre.log |
| New fixtures on the live tree (probe) | Z 4/4 clean, B 4/4 fire. HDPX-B was re-planted after this run (see the next row) | logs\green_probe.log |
| `--only HDPX,SIDEXT,HDEP,NODE,K8,K5SI,S6-VERD,S6-11,DEPS,ALL,FAST,H1`, 12 jobs | 251 controls: 227 matched; 24 mismatched: 22 S6-VERD family rows (+4 HDPX issues on the fixture drawing), FAST-B4 (45 against 41), RST-B2. Sibling lint flagged HDPX-B / B2 same_firing as stale. 523.4 s, 5384.4 control-seconds | logs\green1.log |
| After the record regeneration, FAST-B4 re-plant and HDPX-B on 210-270 (same_firing dropped): `--only S6-VERD,HDPX,FAST` | 35 controls: Z 4/4, B 30/31 (RST-B2 6 against 3); sibling_lint 0 over 532 pairs; 184.7 s | logs\green2.log |
| `--only RST-*,HDPX` after the RST-B2 re-plant | Z 2/2, B 6/6; sibling_lint 0 over 72 pairs; 118.3 s | logs\green3.log |
| `--controls --fast`, 12 jobs | 214 controls: Z 104/104, B 106/106, smoke 4/4, 0 mismatches (DRAW-Z2 match). Wall 145.0 s against 180; 1227.8 control-seconds against 1400. Gate met | logs\fast.log |
| Scratch acceptance (acc\: S2 r14, S3 r12, S4 r6 force-accepted with force_accept.py, none forced past a check; `--accept s1 --rev 14` in the copy; then `check_sketch.py s6 --rev 5`) | S1 r14 accepted in the copy. S6 r5 24/24: S6-3 27, S6-4 44, S6-5 42, S6-6 10, S6-7 29, S6-9 18 links; S6-8 0.263 against 0.30 | logs\force.log, acc_s1.log, dry_s6_acc.log |

No full `--controls` and no `--stale` were run.

Live files changed: sketch_common.py (STRUT_SPLIT, strut_hidden_style, depth_split strut branch; HDPX block; side-view stacking block; two k8 calls), s1_side_poses.py (one call), fixtures\step15r4_fixtures.py (new), fixtures\manifest.yaml, fixtures\fast.yaml, fixtures\s6_verd_issues.json. All are LF. New wip files: s6_*_r5.*, s1_*_r14.*, plus partial control results.

## 5 Sign-off

| Item | Evidence | Signer |
|---|---|---|
| S6 r5: strut hidden run per interval, opening on its gap at the face (R1) | item 1; crops\s6_9150_split1*.png | Designer (spawn A) |
| S1 r14: ring on top of the lift motors at start, motor hidden edge dashed; restack scope to pairs in relative motion (R2) | item 2; crops\s1_start_restack1.png | Designer (spawn A) |
| depth_split strut branch (HDEP renderer) and the node-end clip extension | item 1; HDEP-Z, HDEP-B, NODE-Z/-B match (green1) | Topologist |
| HDPX (p1, p2) and SIDEXT rules, their Z/B/PRE-Z, full_only entries, FAST-B4, RST-B2 re-plants, s6_verd_issues.json regeneration | sections 1, 2, 4 | Software Engineer |

| 1.5 | 2026-12-02 | P9r4 (Engineer, `step1.5_engineer_revision_r4.md`): Design Note 41 R1 (S6 F1): each strut hidden run drawn as its own long-dashed Line2D from the occluder face, opening on its gap; node-end cap clipped; new K8 pixel clause HDPX (no solid strut pixel on a hidden run; gap at the break), HDPX-Z, -B, -B2 (1 mm solid plant inside the barrel), -B3 (r4 form), -PRE-Z. R2 (S1 F1): `side_restack` draws the nearer of two parts in relative motion on top and dashes the hidden part (ring over the lift motors at start, extent +-165 in all four poses, was +-147.50 at start); new K8 clause SIDEXT (equal visible x extent by pose), SIDEXT-Z, -B (r13 form), -B2 (ring short at load), -PRE-Z. New checks absent on the pre-change code (9/9 error); r4 and r13 forms fire them. S6 r5 19/24 (stale certifiers), S1 r14 19/19; s1_mass_report r14 = r13 (cmp), S2 not redrawn; S2 r14, S3 r12, S4 r6 byte-identical. Re-plants FAST-B4 41 to 45, RST-B2 3 to 6; s6_verd_issues.json +4 HDPX lines. `--fast` 145.0 s, 1227.8 control-seconds, 0 mismatches; touched `--only` runs matched; scratch acceptance S6 r5 24/24, S1 r14 accepted. Next: Designer A sign-off (Topologist on the HDEP renderer, Software Engineer on HDPX and SIDEXT), M1 re-check S6 and S1, run of record. |
