# Step 1.5 step 0 fix pass, The Engineer (P0F)

Scratch: `D:\Unleashed Robotics\_scratch\cutjig\open15\p0f\`.
- `pre\` holds the pre-change copy of docs/sketches and params.yaml.
- `prered\` is that copy plus the new fixtures and manifest rows. Its log is `prered.txt`, its rows `prered_rows.txt`.
- `del\<name>\` holds the branch-deletion trees (built by `deltrees.py`, summary `del_summary.txt`, logs `del\<name>.txt`).
- `dry_np*.txt` / `.json` are the dry runs. `sel_run.*` and `fast_run.*` are the selected and fast runs.
- `srun\` is the sN re-run copy. `stale.txt`, `sha_before.txt` and `sha_after.txt` are as named.

TMP and TEMP were set to `D:\Unleashed Robotics\_scratch\cutjig\tmp` in every process. Nothing was written to C:. No git, no `--accept`.

## Corrections to the brief

1. **The Designer's K4-Z18 form fails at the signed n2 value.** The form is "K4-Z18 re-run at 1.0 mm on the remedied S4 carrier". At shrink 0 the carrier fires n2 twice (MEASURED):
   - core_seat, 0.56 mm (3.3 px) from the receiver_spigot corner (40, 60);
   - washer, 0.73 mm (4.3 px) from the wingnut corner (-68.0, 206.4).

   With the u > 0 routes of K4-Z17, core_seat still passes 0.65 mm from the receiver and spigot corner (80, 72) and 0.84 mm from the base_plate corner (80.2, 72.0) (MEASURED). These are the true firings the P0D crops read as "touches". The value stands (orchestrator: signed). K4-Z18 is re-planted with those two leaders removed. The Z form goes back to The Designer (section 5).
2. **A Rectangle clip path is a clip box in matplotlib 3.11.** `set_clip_path(Rectangle)` sets `clipbox` and leaves `get_clip_path()` None, so `drawn_region` cannot see it. The TP1.5-3 (b) clip-box test catches this case too. K4-Z31 uses a Polygon clip path so that it exercises the clip-path relief (MEASURED, `prered` K4-Z31 first form).
3. **TP1.5-3 (b) is applied in runtime form, inside K4 only.** The (n2) vertices, (n3), (o), (o2) and (p) tests require the point inside the artist's Axes clip box when clipping is on. `in_drawn`, which K8 also uses, is unchanged. The Topologist's "B: the margin case" is therefore a Z in this form (K4-Z33): clean now, and it fires on the pre-change code.
4. **The Designer's O-1 Z "live S3 with the four fan leaders routed above the gear" is not built.** Choosing those routes sets drawing coordinates, which is P6 work. K4-Z29 stands in for it: live S1 (four poses) and S2 as drawn, 0 o2 firings over hatched and tinted parts (MEASURED).
5. **K4-B81 (n3 at 7.5 mm, inside the band) fires on the pre-change code too.** There the clause has no band. The band branch is red through K4-Z25 and K4-Z26, which fire on the pre-change code and on the band-deletion tree.
6. **Patching `builders.PREBUILD_WAIT` trips the new constant guard** (first DRAW-B4 form: "bypass: patched builders.PREBUILD_WAIT"). `_disk_blob` takes `wait=` instead.
7. **TMP held 144 entries before and after this pass, with identical names** (MEASURED). P0 counted 143. The extra entry predates this pass.

## 1 FIX table

Dry runs (rule (h)) use the Engineer's `dryrun_np.py` on the live S1 r10, S2 r11, S3 r9 and S4 r2 scripts, every Axes, as drawn and at shrink 0 (MEASURED, `dry_np.txt`, `dry_np0.txt`). For each value FIX, the clause counts equal the Designer's P0D section 5 table and the o2 prototype:

| Sketch | As drawn | Of which o2 | Shrink 0 | Of which o2 |
|---|---|---|---|---|
| S1 | 159 | 0 | 91 | 0 |
| S2 | 41 | 0 | 29 | 0 |
| S3 | 57 | 8 | 33 | 8 |
| S4 | 62 | 5 | 33 | 5 |

Clause totals as drawn: n1 22, n2 51, n3 40, o 0, o2 13, p 193; premise 0.

| Raiser | FIX | Dry run | Change | Controls | Status |
|---|---|---|---|---|---|
| SE | FIX 1 (a) constant guard | n/a (harness) | `builders.patched_constants`: UPPER_CASE names against the literal their source assigns, else against the repr taken at first sight; immutable values only. `patched_callables` includes them. `draw_cache` bypasses the process cache on a patched constant. | DRAW-B3 | closed |
| SE | FIX 1 (b) `.failed` exit | n/a | `_disk_blob(..., wait=None)`. The log separates "lock holder failed" from "lock wait timed out". | DRAW-B4 | closed |
| SE | FIX 2 | n/a | none (branches existed) | SEL-B5, SEL-B6 | closed |
| SE | FIX 3 (six branches) | n/a | none (branches existed) | K4-B91 (o later Axes), K4-B95 (premise b), K4-B96 (premise c), K4-B82 (p Patch edge), K4-B80 (n2 Line2D), K4-Z24 (n2 own end) | closed |
| SE | FIX 4 | n/a | `record_set_issues` always reads the downstream deps. A side file that matches no declared pattern (any rev) is refused, with or without a declaration. | ACC-B3 | closed |
| SE | FIX 5 | live tree: the 642-row results file has 0 changed reads (SE P0S-b) | `controls_current(path, root)` requires (1) the harness SHA-256 and (2) every recorded read at its SHA-256. Live-record reads of rows carrying `live_reads` are skipped. | FPR-B2 | closed |
| SE | FIX 6 | n/a | none (branches existed) | M1C-B8 to B13 | closed |
| Designer | N1-1 = TP1.5-4 | S1 +4 n1 (screw_a, four poses, 11.08 mm, 65.4 px past x = 0) | `NP_N1_VIEWS` = section_yz, section_xz, side_xz, side_yz. The message names the view. | K4-B77, K4-Z23, K4-B78 | closed |
| Designer | N2-1 | n2 34 to 51. core_seat fires at 0.56 mm. | `NP_VERTEX_MM` 1.0; own-end radius `NP_OTHER_MM` | K4-B79. K4-Z18 re-planted (Correction 1). K4-B66, B71 re-run. | closed; Z form returned (section 5) |
| Designer | N3-1 | n3 106 to 40 (S1 20, S2 5, S3 5, S4 10). Per-run median distance. | `NP_EDGE_BAND_MM` 8.0, per run. The message prints the distance. | K4-Z25, K4-B81, K4-Z26; K4-B72 re-planted (4 data mm, 2.30 mm on paper) | closed |
| Designer | O-1 | 13: S3 8 (load_comp_c, nut_c, load_tension_c, anchor_c), S4 5 (liner `--`) | (o2) fill and hatch, `NP_O2_GREY` 0.40, `NP_O2_HATCH_DEG` 15, `NP_HATCH_DIRS`, every Axes. Premise: one leader stroke per figure; hatch characters from the table. | K4-B83, B84, B85, Z28, Z29, B86, B87 | closed; rule form to the Topologist at P0r |
| Designer | P-1 | S1 load drill_tube at shrink 0: no p (keep-out 0.89 mm). K4-B70 still 0.21 mm. | `NP_OTHER_MM` 0.75 | K4-Z27; K4-B70 re-run | closed |
| Topologist | TP1.5-1 | live premise 0 firings | premise (d) `leader_piece_issue`: arrowstyle '-', Arc3 or Angle with rad 0, visible, line width > 0, alpha > 0. `drawn_leader` returns None otherwise. | K4-B88 (Z: K4-Z21) | closed |
| Topologist | TP1.5-2 | n/a | none (branches existed) | K4-B89 hatch, K4-B90 equal zorder later, K4-B91 later Axes background, K4-B92 later Axes artist, K4-Z30 equal zorder earlier, K4-Z31 clip relief | closed |
| Topologist | TP1.5-3 (a) | o 0 on the four sketches | (o) hides on `is_opaque` or hatch. Premise: a fill of rendered alpha in (0.5, 0.75) above a leader sample. | K4-Z32, K4-B93, K4-B94 | closed |
| Topologist | TP1.5-3 (b) | 0 tagged artists past the limits (Topologist) | `_clip_ok` and `_np_drawn` in K4 (Correction 3) | K4-Z33 | closed |
| Topologist | TP1.5-5 | four scripts: 26 called sc functions, 3 numeric defaults, all exempt | `helper_default_issues` covers every sc function in the call set; `HELPER_DEFAULT_EXEMPT` holds poly_chord tol, union_boundary tol and sector_boundary step. | K1-Z3, K1-B5 | closed |

The 16 FIXes give 15 closed items: N1-1 and TP1.5-4 are one FIX. Returned: none; the K4-Z18 form goes back to The Designer (Correction 1, section 5).

## 2 Controls added

"Red on pre-change" is the observed row in `prered\` (pre-change code with the new fixtures and manifest rows). "Red by deletion" is the observed row in `del\<name>\`. Every deletion tree gave NO on its controls (MEASURED, `del_summary.txt`).

| ID | Planted | Reason substring | Red on pre-change | Red by deletion |
|---|---|---|---|---|
| K4-B77 | S1 r10 load screw_a, live | load/screw_a: drawn leader crosses u = 0; (K4 n1, side_xz) | clean | n1side: clean |
| K4-Z23 | planted side_xz, near-side leader | — | clean (Z) | — |
| K4-B78 | planted side_yz, far-instance leader | side/post: drawn leader crosses u = 0; (K4 n1, side_yz) | clean | n1side: clean |
| K4-B79 | S4 r2 carrier core_seat as drawn | carrier/core_seat: drawn leader passes 0.56 mm; (K4 n2, least 1.0 mm | clean | — (value) |
| K4-B80 | planted open Line2D corner 0.3 data mm off | from a drawn vertex of rail | fires (branch existed) | n2line: clean |
| K4-Z24 | another row's corner at the own end | — | clean | n2own: fires |
| K4-Z25 | S2 r11 drill_head in base_plate, 49.2 mm | — | fires | n3band: fires |
| K4-B81 | planted run 7.5 mm from the plate edge | (K4 n3, 5 deg, band 8 mm) | fires, reason lacks band | — (Correction 5) |
| K4-Z26 | planted run 8.5 mm from the edge | — | fires | n3band: fires |
| K4-Z27 | S1 r10 load, shrink 0, drill_tube | — | fires (0.89 mm at 1.0) | — (value) |
| K4-B82 | end 0.5 mm from an unfilled Rectangle edge | drawn leader end 0.50 mm; from a drawn line of tab; (K4 p, least 0.75 mm | fires, reason lacks 0.75 | ppatch: clean |
| K4-B83 | S3 r9 load_comp_c as drawn (2 issues) | over the fill of motor23_c at grey difference 0.25; over the hatch '++' of pinion_c | clean | — (new clause) |
| K4-B84 | planted leader over a 0.6 face below it | over the fill of pad; (K4 o2, fill, least 0.4) | clean | — |
| K4-B85 | planted leader 10 deg off a // hatch | over the hatch '//' of pad within 10.0 deg | clean | — |
| K4-Z28 | planted leader over a 0.87 tint | — | clean | — |
| K4-Z29 | live S1 (four poses), S2 | — | clean | — |
| K4-B86 | second leader black, 0.8 pt | 2 leader strokes in one figure; (K4 premise of (o2)) | clean | — |
| K4-B87 | hatch "~" | outside the (o2) hatch table | clean | — |
| K4-B88 | label leader '->' | leader not one open piece: arrowstyle CurveB | clean | — |
| K4-B89 | unfilled // cover, zorder 200 | runs under cover; (K4 o) | fires (branch existed) | ohatch: clean |
| K4-B90 | filled cover, equal zorder, added later | runs under cover | fires | otie: clean |
| K4-Z30 | the same cover added earlier | — | clean | otie: clean (a deletion of the tie cannot make it fire) |
| K4-Z31 | cover with a Polygon clip path away from the leader | — | clean | oclip: fires |
| K4-B91 | later Axes, white background | runs under later Axes background | fires | olater: clean |
| K4-B92 | later Axes, no background, filled lid | runs under lid (later) | fires | olater: clean |
| K4-Z32 | alpha 0.2 fill above | — | fires | oopaque: fires |
| K4-B93 | alpha 0.95 fill above | runs under cover; (K4 o) | fires (branch existed) | — |
| K4-B94 | alpha 0.6 fill above | a fill of cover at rendered alpha 0.60 renders above the drawn leader | clean | obandprem: clean |
| K4-Z33 | cover past the Axes x limit, margin leader | — | fires | oclipbox: fires |
| K4-B95 | label: Text by ax.text | label drawn as a bare Text | fires (branch existed) | premb: clean |
| K4-B96 | annotation off its anchor, no arrow | label off its anchor without a drawn leader | fires | premc: clean |
| K1-Z3 | four live scripts, helper lint | — | clean | — |
| K1-B5 | planted draw_bevel(rise=3.0) | draw_bevel() parameter rise defaults to 3.0 | clean | — |
| DRAW-B3 | sc.LEADER_SHRINK_PT = 0, disk_status s4 | bypass: patched sketch_common.LEADER_SHRINK_PT | clean ("miss") | draw_const: clean |
| DRAW-B4 | lock and failed marker, wait 2 s | built here: lock holder failed | error (no `wait`) | draw_failed: clean |
| SEL-B5 | recorded read absent in the tree | K4-B19: sha changed docs/sketches/planted_absent.yaml | fires (branch existed) | sel_isfile: clean |
| SEL-B6 | --changed FILE outside the root | exit 2; outside the project root | fires | sel_valerr: error |
| ACC-B3 | s7 RECORD_SET = (), s8 deps names s7_side_r1.json | refused: s8_checks_r1.json deps names side file s7_side_r1.json of s7, outside its declared record set | clean (accept exit 0) | — |
| FPR-B2 | harness current, s2_spec.yaml read changed (temporary root) | controls record not current; copied False | clean (copied True) | — |
| M1C-B8 | first draw four (side, PASS) | composition redrawn: 2 draw(s) | fires (branch existed) | m1redraw: clean |
| M1C-B9 | n 5, four figures | key: n 5 against 4 figure(s) | fires | m1n: clean |
| M1C-B10 | seven figures | 7 figure(s), not in [4, 5, 6] | fires | m1range: clean |
| M1C-B11 | tokens a, b, a, c | key: tokens not distinct | fires | m1tok: clean |
| M1C-B12 | role plan_upside_down | unknown role | fires | m1role: error |
| M1C-B13 | side_correct expected FAIL | expected verdict disagrees with its role | fires | m1exp: clean |

Re-planted or re-worded existing controls:
- K4-Z18: the remedied carrier with core_seat and washer removed (Correction 1).
- K4-B72: the leader 4 data mm below the plate's top edge, 2.30 mm on paper. At 80 data mm it lay outside the band.
- K4-B65: reason "(K4 n1, section_yz)".
- `step15_fixtures._np_select`: the clause tag must end at ")" or ",". Before this, "(K4 o" matched "(K4 o2"; K4-Z19 read the o2 liner firings until the change.

Manifest: 687 controls (DERIVED: Z 161, B 522, smoke 4). fast.yaml is unchanged at 100: no new family.

## 3 Runs

Selection (Quinn's note 1), by the families whose code this pass touched:
- K4 (sketch_common clauses);
- K1 (helper lint);
- DRAW (builders guard and draw_cache);
- SEL and FPR (check_sketch selector and currency);
- ACC and H1 (`record_set_issues`, accept);
- M1C.

| Run | Controls | Result | Wall | Control-seconds |
|---|---|---|---|---|
| `--only "K4-*,K1-*,DRAW-*,SEL-*,ACC-*,FPR-*,M1C-*,H1-*"` | 185 | Z 47/47, B 138/138 | 96.8 s | 1039.5 |
| `--controls --fast` | 100 | Z 48/48, B 48/48, smoke 4/4 | 42.5 s | 352.9 |

All rows are MEASURED, harness_sha256 `a855eb1e0182ece4`. The 45 new controls take 200.7 control-seconds; the longest are K4-Z25 45.7 s and K4-Z29 44.1 s (MEASURED).

**Row equality**, against the 642-row results file of the step 0 run of record, on CONTROL_EQ_FIELDS: 140 old rows compared, 8 differ. All 8 are planned reason text:
- K4-B65 to B68, B70, B71: the new threshold and tag text;
- K4-B72: re-planted;
- K4-B76: "78" to "62 K4 (n) to (p) issue(s) judged".

Intermediate runs: `run_new1.txt` to `run_new3.txt` (the new controls while the fixtures were being written), `prered.txt`, and the 24 deletion trees (2 jobs each).

**sN runs** (scratch `srun\`, its own wip/; the live wip/ was not written; run concurrently, so wall times are not comparable and not reported):

| Sketch | Checks | K4 (n) to (p) | Fields differing from the accepted record |
|---|---|---|---|
| s1 r10 | 19/19 pass | exempt, 159 firings listed | accepted fields; timestamp; K4 reason, `k4_np_exempt`; K1 b_result; deps.script.sha256 (R8) |
| s2 r11 | 18/18 pass | exempt, 41 | accepted fields; timestamp; K4 reason, `k4_np_exempt` |
| s3 r9 | 16/16 pass | exempt (per-Axes reason) | accepted fields; timestamp; K4 reason; deps.script.sha256 (R8); keys_read 12 removed (R7) |
| s4 r2 | 14/14 pass | exempt (per-Axes reason) | accepted fields; timestamp; K4 reason |

These field differences are the same set as step 0 R9. No PNG was written (`check_sketch.py sN` writes none).

**`--stale`** (live): 4 records, 0 key differences. Deps: 2 differences, the S1 r10 and S3 r9 script SHA-256, which stand by orchestrator ruling. X1 passes. There is no other difference (MEASURED).

**TMP**: 144 entries before the first run and 144 after the last, with identical names (MEASURED, `tmp_before.txt`, `tmp_after.txt`).

## 4 SHA-256

Before: 125 committed files under docs/sketches/ (wip/ and `__pycache__` excluded). After: 126 (MEASURED). Lists: `sha_before.txt`, `sha_after.txt`.

| File | Before | After |
|---|---|---|
| sketch_common.py | 17b2c2d2e36d | 5416b14d485b |
| check_sketch.py | fd80c8b0a83f | 3c13d5da594b |
| fixtures/builders.py | 3cdc7405fa9b | 8670e0224359 |
| fixtures/step15_fixtures.py | a5334c21895d | 1e890aadef1e |
| fixtures/manifest.yaml | 4fad1162a890 | f416365a19f6 |
| fixtures/step15f_fixtures.py (new) | — | b29bb5e9856b |

Every other file is unchanged, including every accepted record and PNG, the specs, the scripts, fast.yaml and `fixtures/controls_results.json`. Unexpected differences: 0. Line endings stay CRLF.

## 5 Items returned or sent to Sean

1. **To The Designer: the K4-Z18 form for N2-1** (Correction 1). At 1.0 mm the remedied S4 carrier fires n2 on core_seat (0.56 mm) and washer (0.73 mm), and on core_seat again after the u > 0 routes (0.65 and 0.84 mm at (80, 72)). K4-Z18 now judges the carrier with those two leaders removed. The Designer confirms that form, or names the routes P6 draws.
2. **To The Designer: the O-1 routed-S3 Z** (Correction 4). It waits for the P6 routes. K4-Z29 stands in for it.
3. **To The Designer: TP1.5-8 remains open.** (o) still counts a hatch above the leader as hiding (TP1.5-3 wording). (o2) covers a hatch below the leader.
4. **To The Topologist at P0r:** signature on the (o2) rule form (orchestrator note), and on TP1.5-3 (b) in runtime form with K4-Z33 as a Z (Correction 3).
5. **To Sean:** none. The 200 s wall goes to STOP S6-W, outside this pass.

## 6 Gameplan lines to change

1. K table, K4 row (line 169), B column, the 1.5 step 0 clause text. Supersedes step1.5_designer_step0_signoff.md item 1 and step1.5_topologist_step0_check.md item 1.
Old:
```
(n1) section views: a leader crosses u = 0 (reaches 0.5 mm past it); (n2) a leader passes within 0.5 mm of a drawn vertex (corner turn 30 deg or more, or a line end) of another row, its own end excepted; (n3) a leader runs inside a drawn part of another row over 2.0756 mm or more within 5 deg of one of that part's straight edges, at any distance; (o) a sample of the drawn leader lies under a filled or hatched artist of another row that renders above it, or under a later Axes; (p) the drawn end lies within 0.5 mm of its row's ink and no other row's drawn line within 1.0 mm of it; thresholds in paper mm at the figure dpi, px printed (DECLARED, Designer to sign at P0D); premise lint: every leader is an annotation K4 reads (a label: or leader: gid on a non-text artist refused);
```
New:
```
(n1) section and side views (section_yz, section_xz, side_xz, side_yz; P0D FIX N1-1, TP1.5-4): a leader crosses u = 0 (reaches 0.5 mm past it); (n2) a leader passes within 1.0 mm of a drawn vertex (corner turn 30 deg or more, or a line end) of another row, a vertex within 0.75 mm of its own end excepted (P0D FIX N2-1); (n3) a leader runs inside a drawn part of another row over 2.0756 mm or more within 5 deg of one of that part's straight edges, the run's median distance to that edge segment 8.0 mm or less (P0D FIX N3-1); (o) a sample of the drawn leader lies, inside the artist's drawn region (clip path and Axes clip box), under an opaque fill (rendered alpha 0.75 or more) or a hatch of another row that renders above it (zorder, then child order), or under a later Axes (its background or such an artist of it) (TP1.5-2, TP1.5-3); (o2) over 2.0756 mm or more the topmost area below the leader, of another row, has a face grey (0.299 R + 0.587 G + 0.114 B, alpha over white) within 0.40 of the leader stroke grey, or a hatch direction (/ 45, \ 135, | 90, - 0, + 0 and 90, x 45 and 135; dot hatches none) within 15 deg of the leader (P0D FIX O-1); (p) the drawn end lies within 0.5 mm of its row's ink and no other row's drawn line within 0.75 mm of it (P0D FIX P-1); thresholds in paper mm at the figure dpi (150 dpi on S1 to S4, 5.906 px per mm), px printed (Designer P0D `step1.5_designer_step0_signoff.md`: n1 0.5 mm, n2 corner 30 deg, n3 5 deg, 2.0756 mm and the straight-edge rule, o step 0.25 mm, p end 0.5 mm SIGNED; N1-1, N2-1, N3-1, O-1, P-1 applied at the fix pass `step1.5_engineer_step0_fixes.md`); premise lint: every leader is an annotation K4 reads (a label: or leader: gid on a non-text artist refused, a label: Text that is not an annotation refused, an annotation off its anchor draws its leader), its arrow one open piece (arrowstyle '-', straight or polyline, visible, line width and alpha > 0; TP1.5-1), no fill of rendered alpha in (0.5, 0.75) above a leader (TP1.5-3), one leader stroke per figure and hatch characters from the (o2) table (O-1);
```
2. K table, K4 row (line 169), B column end.
Old:
```
K4-B76 s4_checks_r3.json not exempt |
```
New:
```
K4-B76 s4_checks_r3.json not exempt; step 0 fix pass (`step1.5_engineer_step0_fixes.md`): K4-B77 S1 r10 load screw_a (n1 side_xz), K4-B78 planted side_yz (n1), K4-B79 S4 r2 core stop as drawn 0.56 mm (n2), K4-B80 planted Line2D corner (n2), K4-B81 planted run 7.5 mm from the edge (n3 band), K4-B82 planted end 0.5 mm from a Rectangle edge (p), K4-B83 S3 r9 compression per screw over motor23_c and pinion_c ++ (o2, 2), K4-B84 planted 0.6 face (o2 fill), K4-B85 planted // hatch 10 deg (o2 hatch), K4-B86 two leader strokes (o2 premise), K4-B87 hatch character outside the table (o2 premise), K4-B88 leader drawn '->' (premise d), K4-B89 hatch above (o), K4-B90 equal zorder drawn later (o), K4-B91 later Axes background (o), K4-B92 later Axes artist (o), K4-B93 alpha 0.95 fill (o), K4-B94 alpha 0.6 fill (o premise), K4-B95 label as ax.text (premise b), K4-B96 annotation off its anchor without an arrow (premise c); K4-B72 re-planted 4 data mm below the plate edge (inside the band) |
```
3. K table, K4 row (line 169), Z column end.
Old:
```
K4-Z21 premise, K4-Z22 S4 r2 exempt |
```
New:
```
K4-Z21 premise, K4-Z22 S4 r2 exempt; step 0 fix pass: K4-Z18 re-planted (remedied carrier with core stop and washer removed, their n2 firings true at 1.0 mm), K4-Z23 planted side_xz near-side leader (n1), K4-Z24 corner at the own end (n2), K4-Z25 S2 r11 drill_head in base_plate 49.2 mm (n3 band), K4-Z26 planted run 8.5 mm (n3 band edge), K4-Z27 S1 r10 load tube OD at shrink 0, keep-out 0.89 mm (p), K4-Z28 planted 0.87 tint (o2), K4-Z29 live S1 and S2 (o2), K4-Z30 equal zorder drawn earlier (o), K4-Z31 Polygon clip path away from the leader (o), K4-Z32 alpha 0.2 fill (o), K4-Z33 fill past the Axes limit over a margin leader (o, Axes clip box) |
```
4. K table, K1 row (line 166). Supersedes step1.5_topologist_step0_check.md item 2.
Old:
```
| K1 | Literals and soft keys (1.5 step 0 R8: every geometric parameter of a drawing helper the script calls, draw_gear_section's face rise included, is an argument with no default, K1-Z2, K1-B4):
```
New:
```
| K1 | Literals and soft keys (1.5 step 0 R8: every geometric parameter of a drawing helper the script calls, draw_gear_section's face rise included, is an argument with no default, K1-Z2, K1-B4; step 0 fix pass TP1.5-5: every sketch_common function in the script's call set carries no numeric default outside HELPER_DEFAULT_EXEMPT (poly_chord tol, union_boundary tol, sector_boundary step), K1-Z3 the four live scripts, K1-B5 a planted draw_bevel with rise=3.0):
```
5. Detail 1.0, `check_sketch.py` bullet (line 155), accept record set.
Old:
```
or when the sketch declares none and a downstream deps entry names a side file of it (ACC-Z, ACC-B1, ACC-B2)
```
New:
```
or when a downstream deps entry names a side file of the sketch that matches no pattern of its declared record set, with or without a declaration (ACC-Z, ACC-B1, ACC-B2, ACC-B3)
```
6. Detail 1.0, `check_sketch.py` bullet (line 155), fingerprint.
Old:
```
and `--accept` reads and copies a results file only when it equals the live tree's, else prints "controls record not current" and copies nothing (FPR-Z, FPR-B)
```
New:
```
and `--accept` reads and copies a results file only when it equals the live tree's and every read a row recorded (path, SHA-256) is unchanged under the project root (live-record reads of reads_live rows excepted), else prints "controls record not current" and copies nothing (FPR-Z, FPR-B, FPR-B2)
```
7. Detail 1.0, `check_sketch.py` bullet (line 155), drawing cache.
Old:
```
a patched module bypasses it; prebuild tasks first; DRAW-Z, DRAW-B1, DRAW-B2)
```
New:
```
a patched module function or module-level constant bypasses it; prebuild tasks first; a worker finding the lock held builds at once on a failed marker; DRAW-Z, DRAW-B1 to B4)
```
8. Detail 1.0, `check_sketch.py` bullet (line 155), selector.
Old:
```
(SEL-Z, SEL-Z2, SEL-B1 to B4)
```
New:
```
(SEL-Z, SEL-Z2, SEL-B1 to B6)
```
9. Detail 1.0, `check_sketch.py` bullet (line 155), M1 key lint.
Old:
```
disagree with the roles (M1C-Z, M1C-Z3, M1C-B6, M1C-B7).
```
New:
```
disagree with the roles, n against the figure count, n outside {4, 5, 6}, tokens not distinct, an unknown role or an expected verdict against its role (M1C-Z, M1C-Z3, M1C-B6 to B13; M1C-B8 the redraw).
```
10. K table control pointer (line 178), end of line.
Old:
```
fast tier 100 controls, 39.8 s).
```
New:
```
fast tier 100 controls, 39.8 s). The step 0 fix pass (`research/sean/cr_scratch/step1.5_engineer_step0_fixes.md`) added K4-Z23 to Z33, K4-B77 to B96, K1-Z3, K1-B5, DRAW-B3, B4, SEL-B5, B6, ACC-B3, FPR-B2, M1C-B8 to B13, re-planted K4-Z18 and K4-B72 (687 controls: Z 161, B 522, smoke 4; selected run 185/185 and fast tier 100/100, 42.5 s; full run at the step-0 close).
```
11. Open-items table, after the TP1.4 row (line 797). Supersedes step1.5_topologist_step0_check.md item 3.
Insert after:
```
| TP1.4-6 to -8, TP1.4r2-3 to -5 (Topologist NOTEs, step1.4_topologist_crossreview.md, step1.4_topologist_recheck_r2.md) | Closed and signed at 1.4: TP1.4-3, -4, -5 (clause (6c) over four artist kinds per DN35 R4, K8-B125 to B128), TP1.4r2-1, TP1.4r2-2 (K1-B3); signed R1 12 px rule (K4-B61 to B64), placer rules, cut-body outline checks (K8-Z23, B120 to B124). Open NOTEs: TP1.4-6 far-side bore edges (Designer at M1), TP1.4-7 placer empty-side IndexError (sketch_common l.1474), TP1.4-8 r8-era section fields in plan_outline, TP1.4r2-3 non-coaxial partial front (live pairs coaxial), TP1.4r2-4 rcParams savefig.dpi key-valued assignment unlinted, TP1.4r2-5 K4 12 px boundary pair (11.5 / 12.5 px; threshold The Designer's) | as named; next harness pass | The Engineer; The Topologist re-checks |
```
New:
```
| TP1.5-1 to -10 (Topologist 1.5 step 0, step1.5_topologist_step0_check.md); P0D FIX N1-1 to P-1, O-1 (step1.5_designer_step0_signoff.md); SE P0S-b FIX 1 to 6 (step1.5_software_engineer_step0_check.md) | Closed at the step 0 fix pass (step1.5_engineer_step0_fixes.md): TP1.5-1 to -5, N1-1, N2-1, N3-1, O-1, P-1, SE FIX 1 to 6. Open: the K4-Z18 form at n2 1.0 mm (remedied carrier fires core stop 0.56 mm, washer 0.73 mm; Designer); the routed-S3 (o2) Z (P6 routes; Designer); TP1.5-8 hatch above the leader in (o) (Designer); (o2) rule form and TP1.5-3 (b) runtime form (Topologist at P0r). NOTEs: TP1.5-6 face_rises cannot state a teeth-up bevel (S6 face_sense); TP1.5-7 S6 face rise from the pitch cone (tan 16/96, 9.46 deg); TP1.5-9 straight_edges arc merge above 720 vertices per turn; TP1.5-10 K4NP_EXEMPT unbound to the accepted PNG SHA-256. S6 tick admission (Topologist section 3) | as named; S6 spec and P0r | The Designer; The Topologist |
```
