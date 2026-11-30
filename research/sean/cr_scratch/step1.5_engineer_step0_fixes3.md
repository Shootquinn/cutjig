# Step 1.5 step 0 single-item fix P0F3, The Engineer

Scratch: `D:\Unleashed Robotics\_scratch\cutjig\open15\p0f3\`.
- `pre\`: the pre-change copy of docs/sketches and params.yaml. `del\dalpha\`: the fixed tree with the edge-alpha read set to 1.0 (log `del_dalpha.txt`, `quick3.py`).
- `prered.txt`, `post_sel.txt`: the seven selected controls before and after the edit of sketch_common. `t_alpha.py`, `t_alpha_pre.txt`, `t_alpha_post.txt`: the Topologist's four planted arrows against the pre-change and fixed trees.
- `k4_run.*`, `fast_run.*`, `stale.txt`, `srun\`, `srun_s1.txt` to `srun_s4.txt`, `srun_cmp.txt`, `dry_pre*.json`, `dry_post*.json`, `dry_counts.txt` (P0F2 `dryrun_np.py`), `sha_before.txt`, `sha_after.txt`, `tmp_before.txt`, `tmp_after.txt`, `runall.sh`.

TMP and TEMP set to `D:\Unleashed Robotics\_scratch\cutjig\tmp` in every process, PYTHONDONTWRITEBYTECODE=1, MPLCONFIGDIR in the scratch folder. No git, no `--accept`.

Result: TP1.5r2-1 closed. 1 item: 1 closed, 0 returned, 0 to Sean.

## Corrections to the brief

none

## 1 Fix and dry-run table

| Raiser | FIX | Change | Control | Status |
|---|---|---|---|---|
| Topologist (Sean ruling "Fix now") | TP1.5r2-1 premise (d) reads the artist alpha ahead of the edge colour | `leader_piece_issue` (sketch_common l.3052 to 3054): the rendered alpha is `ap.get_edgecolor()[3]` alone (0 when the edge colour is None), the rule `fill_alpha` uses for the face. Reason text: "arrow stroke alpha 0 (edge colour alpha; nothing renders)". Line-width, line-style and dash tests unchanged. Docstring states the P0F3 rule. | K4-B104 (Z: K4-Z21) | closed |

Planted arrows, Topologist `t_alpha.py` (leader grey 0.35; MEASURED, `t_alpha_pre.txt`, `t_alpha_post.txt`):

| Arrow | artist alpha | `get_edgecolor()` alpha | Darkest pixel at the midpoint | Premise (d) pre-change | Premise (d) fixed |
|---|---|---|---|---|---|
| as drawn | None | 1.0 | 89 | pass | pass |
| edge colour 'none', alpha 0.5 | 0.5 | 0.0 | 255 (paper) | pass | refuses; `drawn_leader` None |
| edge colour (0.35, 0.35, 0.35, 0), alpha 0.5 | 0.5 | 0.5 | 171 | pass | pass |
| alpha 0 | 0.0 | 0.0 | 255 | refuses | refuses |

Dry-run table. "Pre-change" is the live tree with the fixture and manifest row added, before the edit of sketch_common (`prered.txt`). "Post-fix" is `post_sel.txt` and `k4_run.txt`. Deletion tree `dalpha` sets the edge-alpha read to 1.0 (`del_dalpha.txt`, fixtures called directly). All MEASURED.

| Control | Planted | Pre-change verdict | Post-fix verdict (expected) | dalpha | Live premise (d) firings before / after |
|---|---|---|---|---|---|
| K4-B104 (new) | label leader, `color` dropped, edgecolor 'none', facecolor 'none', artist alpha 0.5 | clean, 0 issues, match NO | fires, 1 issue "plan/label:boss: leader not one open piece: arrow stroke alpha 0 (edge colour alpha; nothing renders)" (fires) | clean | 0 / 0 |
| K4-B102 | leader colour (0.35, 0.35, 0.35, 0.0), artist alpha None | fires | fires (fires); reason "(artist alpha or edge colour; ...)" becomes "(edge colour alpha; ...)" | clean | — |
| K4-B103 | leader linestyle 'none' | fires | fires (fires) | fires | — |
| K4-Z21 | live S4 leaders | clean | clean (clean) | — | — |
| K4-Z35 | `\\` hatch over the 0.9 plate | clean | clean (clean) | — | — |
| K4-Z36 | white alpha 0.3 over the 0.9 plate | clean | clean (clean) | — | — |
| K4-Z37 | `//` hatch under an opaque 0.9 fill | clean | clean (clean) | — | — |

Live K4 (n) to (p) firings on S1 r10 (four poses), S2 r11, S3 r9, S4 r2, every Axes (MEASURED, `dry_counts.txt`):

| Tree | As drawn | Shrink 0 |
|---|---|---|
| pre-change | 319 (n1 22, n2 51, n3 40, o2 13, p 193) | 186 (n1 22, n2 51, n3 40, o2 13, p 60) |
| fixed | 319; text identical to pre-change and to P0F2 `dry_post.json` | 186; text identical to pre-change and to P0F2 `dry_post0.json` |

Control added: `docs/sketches/fixtures/step15f2_fixtures.py::k4f3_b_premise_ec_none_alpha`; manifest row K4-B104 (reason "plan/label:boss: leader not one open piece: arrow stroke alpha 0", finding "TP1.5r2-1 (Sean, fix now)"). Manifest: 701 controls (Z 165, B 532, smoke 4; DERIVED, grep). fast.yaml unchanged at 100.

## 2 Runs

| Run | Controls | Result | Wall | Control-seconds |
|---|---|---|---|---|
| `--controls --only "K4-*"` | 141 | Z 37/37, B 104/104 | 99.0 s | 1054.8 |
| `--controls --fast` | 100 | Z 48/48, B 48/48, smoke 4/4 | 43.9 s | 360.9 |

Both MEASURED, 12 jobs.

Row equality on CONTROL_EQ_FIELDS (id, expected, observed, reason, match) against P0F2 `sel_run.json` and `fast_run.json` (MEASURED):
- K4: 140 common rows, 1 differs: K4-B102's reason text (planned, section 1). K4-B104 new.
- fast tier: 100 common rows, 0 differ.

sN runs (scratch `srun\`, a copy of the fixed tree with its own wip/; MEASURED, `srun_cmp.txt`):

| Sketch | Checks | Against the P0F2 srun record | Against the accepted record |
|---|---|---|---|
| s1 r10 | 19/19 pass | timestamp only | every check result equal |
| s2 r11 | 18/18 pass | timestamp only | every check result equal |
| s3 r9 | 16/16 pass | timestamp only | every check result equal |
| s4 r2 | 14/14 pass | timestamp only | every check result equal |

`--stale` (live): 4 records, 0 key differences. Deps: 2 differences, the S1 r10 `s1_side_poses.py` and S3 r9 `s3_jackscrew_section.py` SHA-256 (the 2 ruled). X1 passes on 72 shared rows (MEASURED, `stale.txt`).

TMP: 144 entries before the first run and 144 after the last, identical names (MEASURED). The runner reports and removes the older temp folders listed at P0F2 (R7-B among them).

## 3 SHA-256

127 committed files under docs/sketches/ before and after (wip/ and `__pycache__` excluded; MEASURED, `sha_before.txt`, `sha_after.txt`). The before values equal the P0F2 after values.

| File | Before | After |
|---|---|---|
| sketch_common.py | e73c4b329b5b | 4cc03e41062b |
| fixtures/manifest.yaml | 66cf9b957a66 | 693d045601f9 |
| fixtures/step15f2_fixtures.py | 9637faaa3dee | 474dbcc88a22 |

Every other file unchanged. Unexpected differences: 0. Line endings CRLF. No `__pycache__` in the live tree. Live wip/ changed only in `fixtures/controls_results_partial.json` (last written by the fast run).

## 4 Gameplan lines to change

The P0F2 items (step1.5_engineer_step0_fixes2.md section 6) and the Topologist P0F2 items are not in research/sean/gameplan.md yet (grep: "artist alpha or else edge-colour alpha" absent). Each Old below is today's text, unique in gameplan.md (MEASURED); each New is the superseded item's New text with the P0F3 changes.

1. K table, K4 row (line 169), B column, the 1.5 step 0 clause text. Supersedes step1.5_engineer_step0_fixes2.md item 1 and step1.5_topologist_p0f2_signoff.md item 2.
Old:
```
(n1) section views: a leader crosses u = 0 (reaches 0.5 mm past it); (n2) a leader passes within 0.5 mm of a drawn vertex (corner turn 30 deg or more, or a line end) of another row, its own end excepted; (n3) a leader runs inside a drawn part of another row over 2.0756 mm or more within 5 deg of one of that part's straight edges, at any distance; (o) a sample of the drawn leader lies under a filled or hatched artist of another row that renders above it, or under a later Axes; (p) the drawn end lies within 0.5 mm of its row's ink and no other row's drawn line within 1.0 mm of it; thresholds in paper mm at the figure dpi, px printed (DECLARED, Designer to sign at P0D); premise lint: every leader is an annotation K4 reads (a label: or leader: gid on a non-text artist refused);
```
New:
```
(n1) section and side views (section_yz, section_xz, side_xz, side_yz; P0D FIX N1-1, TP1.5-4): a leader crosses u = 0 (reaches 0.5 mm past it); (n2) a leader passes within 1.0 mm of a drawn vertex (corner turn 30 deg or more, or a line end) of another row, a vertex within 0.75 mm of its own end excepted (P0D FIX N2-1); (n3) a leader runs inside a drawn part of another row over 2.0756 mm or more within 5 deg of one of that part's straight edges, the run's median distance to that edge segment 8.0 mm or less (P0D FIX N3-1); (o) a sample of the drawn leader lies, inside the artist's drawn region (clip path and Axes clip box), under an opaque fill (rendered alpha 0.75 or more) or a hatch of another row that renders above it (zorder, then child order), or under a later Axes (its background or such an artist of it) (TP1.5-2, TP1.5-3); (o2) over 2.0756 mm or more the colour under the leader merges with it: the face grey (0.299 R + 0.587 G + 0.114 B) composited in draw order from paper white, the figure and Axes backgrounds and every area below the leader at its rendered fill alpha (a hatch-only area adds alpha 0), judged against the topmost filled area of another row with no opaque area above it, lies within 0.40 of the leader stroke grey, or a hatch of another row not covered by an opaque fill above it runs within 15 deg of the leader (directions / 45, \ 135, | 90, - 0, + 0 and 90, x 45 and 135; dot hatches none) (P0D FIX O-1; P0F2 TP1.5r-1, DN35 R4); (p) the drawn end lies within 0.5 mm of its row's ink and no other row's drawn line within 0.75 mm of it (P0D FIX P-1); thresholds in paper mm at the figure dpi (150 dpi on S1 to S4, 5.906 px per mm), px printed (Designer P0D `step1.5_designer_step0_signoff.md`: n1 0.5 mm, n2 corner 30 deg, n3 5 deg, 2.0756 mm and the straight-edge rule, o step 0.25 mm, p end 0.5 mm SIGNED; N1-1, N2-1, N3-1, O-1, P-1 applied at the fix pass `step1.5_engineer_step0_fixes.md`; P0R-1, P0R-2, TP1.5r-1, TP1.5r-2 at `step1.5_engineer_step0_fixes2.md`; TP1.5r2-1 at `step1.5_engineer_step0_fixes3.md`); premise lint: every leader is an annotation K4 reads (a label: or leader: gid on a non-text artist refused, a label: Text that is not an annotation refused, an annotation off its anchor draws its leader), its arrow one open piece with a rendered stroke (arrowstyle '-', straight or polyline, visible, line width > 0, edge-colour alpha > 0 (an edge colour 'none' renders nothing at any artist alpha), line style not 'None', a dash pattern with ink; TP1.5-1, TP1.5r-2, TP1.5r2-1), no fill of rendered alpha in (0.5, 0.75) above a leader (TP1.5-3), one leader stroke per real figure over every Axes of it (P0R-1) and hatch characters from the (o2) table (O-1);
```
2. K table, K4 row (line 169), B column end. Supersedes step1.5_engineer_step0_fixes2.md item 2.
Old:
```
K4-B76 s4_checks_r3.json not exempt |
```
New:
```
K4-B76 s4_checks_r3.json not exempt; step 0 fix pass (`step1.5_engineer_step0_fixes.md`): K4-B77 S1 r10 load screw_a (n1 side_xz), K4-B78 planted side_yz (n1), K4-B79 S4 r2 core stop as drawn 0.56 mm (n2), K4-B80 planted Line2D corner (n2), K4-B81 planted run 7.5 mm from the edge (n3 band), K4-B82 planted end 0.5 mm from a Rectangle edge (p), K4-B83 S3 r9 compression per screw over motor23_c and pinion_c ++ (o2, 2), K4-B84 planted 0.6 face (o2 fill), K4-B85 planted // hatch 10 deg (o2 hatch), K4-B86 two leader strokes (o2 premise), K4-B87 hatch character outside the table (o2 premise), K4-B88 leader drawn '->' (premise d), K4-B89 hatch above (o), K4-B90 equal zorder drawn later (o), K4-B91 later Axes background (o), K4-B92 later Axes artist (o), K4-B93 alpha 0.95 fill (o), K4-B94 alpha 0.6 fill (o premise), K4-B95 label as ax.text (premise b), K4-B96 annotation off its anchor without an arrow (premise c); K4-B72 re-planted 4 data mm below the plate edge (inside the band); residual pass (`step1.5_engineer_step0_fixes2.md`): K4-B97 planted vertex 0.95 mm (n2 value edge, P0R-2), K4-B98 two leader strokes in two Axes of one figure (o2 premise per real figure, P0R-1), K4-B99 0.2 fill under an unfilled hatch, K4-B100 white alpha 0.3 over a 0.2 fill, K4-B101 // hatch seen through white alpha 0.3 (o2 composited colour, TP1.5r-1), K4-B102 leader edge alpha 0, K4-B103 leader linestyle none (premise d rendered stroke, TP1.5r-2); single-item pass P0F3 (`step1.5_engineer_step0_fixes3.md`): K4-B104 leader edge colour none under artist alpha 0.5 (premise d reads the edge-colour alpha alone, TP1.5r2-1) |
```
3. K table control pointer (line 178), end of line. Supersedes step1.5_engineer_step0_fixes2.md item 5.
Old:
```
fast tier 100 controls, 39.8 s).
```
New:
```
fast tier 100 controls, 39.8 s). The step 0 fix pass (`research/sean/cr_scratch/step1.5_engineer_step0_fixes.md`) added K4-Z23 to Z33, K4-B77 to B96, K1-Z3, K1-B5, DRAW-B3, B4, SEL-B5, B6, ACC-B3, FPR-B2, M1C-B8 to B13, re-planted K4-Z18 and K4-B72; the residual pass P0F2 (`research/sean/cr_scratch/step1.5_engineer_step0_fixes2.md`) added K4-Z34 to Z37, K4-B97 to B103, DRAW-B5, B6 (selected run K4, K1, DRAW 155/155 and fast tier 100/100, 42.6 s); the single-item pass P0F3 (`research/sean/cr_scratch/step1.5_engineer_step0_fixes3.md`) added K4-B104 (701 controls: Z 165, B 532, smoke 4; selected run K4 141/141, 99.0 s, and fast tier 100/100, 43.9 s; full run at the step-0 close).
```
4. Open-items table, after the TP1.4 row (line 803). Supersedes step1.5_engineer_step0_fixes2.md item 6 and step1.5_topologist_p0f2_signoff.md item 1.
Insert after:
```
| TP1.4-6 to -8, TP1.4r2-3 to -5 (Topologist NOTEs, step1.4_topologist_crossreview.md, step1.4_topologist_recheck_r2.md) | Closed and signed at 1.4: TP1.4-3, -4, -5 (clause (6c) over four artist kinds per DN35 R4, K8-B125 to B128), TP1.4r2-1, TP1.4r2-2 (K1-B3); signed R1 12 px rule (K4-B61 to B64), placer rules, cut-body outline checks (K8-Z23, B120 to B124). Open NOTEs: TP1.4-6 far-side bore edges (Designer at M1), TP1.4-7 placer empty-side IndexError (sketch_common l.1474), TP1.4-8 r8-era section fields in plan_outline, TP1.4r2-3 non-coaxial partial front (live pairs coaxial), TP1.4r2-4 rcParams savefig.dpi key-valued assignment unlinted, TP1.4r2-5 K4 12 px boundary pair (11.5 / 12.5 px; threshold The Designer's) | as named; next harness pass | The Engineer; The Topologist re-checks |
```
New:
```
| TP1.5-1 to -10 (Topologist 1.5 step 0, step1.5_topologist_step0_check.md); TP1.5r-1 to -3 (step1.5_topologist_p0_recheck.md); TP1.5r2-1 (step1.5_topologist_p0f2_signoff.md); P0D FIX N1-1 to P-1, O-1 (step1.5_designer_step0_signoff.md); P0r FIX P0R-1, P0R-2, NOTE P0R-3 (step1.5_designer_p0_recheck.md); SE P0S-b FIX 1 to 6 (step1.5_software_engineer_step0_check.md, P0r step1.5_software_engineer_p0_recheck.md) | Closed at the step 0 fix pass (step1.5_engineer_step0_fixes.md): TP1.5-1 to -5, N1-1, N2-1, N3-1, O-1, P-1, SE FIX 1 (b) to 6; signed at P0r: Designer n1, n2, n3, o, o2 values, p, the K4-Z18 form (P6 routes core stop and washer 1.0 mm or more from every corner), K4-Z29 as the O-1 Z of record (routed S3 r10 and S4 r3 leaders judged on their records), TP1.5-8 closed ((o) is the draw-order clause); Topologist TP1.5-2, -3 (a), -3 (b) runtime form (K4-Z33), -4, -5, (o2) premise, Z and B; SE items 5, 6, 8, 9. Closed at the residual pass P0F2 under orchestrator rulings A.4 (step1.5_engineer_step0_fixes2.md): SE FIX 1 (a) guard over every module-level constant, mutable included (DRAW-B5, B6); P0R-1 (o2) stroke premise per real figure (K4-B98); P0R-2 n2 value-edge pair (K4-Z34 1.05 mm, K4-B97 0.95 mm); TP1.5r-1 (o2) judges the colour composited in draw order (K4-B99 to B101, K4-Z35 to Z37); TP1.5r-2 premise (d) refuses a stroke that does not render (K4-B102, B103); 0 live firings changed. Topologist P0F2 (step1.5_topologist_p0f2_signoff.md): (o2) face rule SIGNED; premise (d) NOT SIGNED on TP1.5r2-1 (class repeat; edge colour 'none' with artist alpha 0.5 passed and rendered nothing). Closed at the single-item pass P0F3 under Sean's ruling "Fix now" (step1.5_engineer_step0_fixes3.md): TP1.5r2-1 premise (d) reads the rendered stroke alpha from the edge colour alone, as fill_alpha reads the face (K4-B104; K4-B102, B103 fire, K4-Z21 clean); 0 live firings changed; the Topologist signs premise (d) from K4-B104. Raisers sign from the P0F2 dry-run table; a further repeat in these classes goes to Sean. Open: K4-Z29 docstring drops the S1 hatch claim (Designer P0r Correction 3; text only). NOTEs: P0R-3 S1 capture_end guide_b 1.000 to 1.010 mm from guide_tie_a (rerouted at S1 r11; M1 reads r11); TP1.5r-3 K1 helper lint skips sequence and callee defaults (extend when S6 adds helpers); TP1.5-6 face_rises cannot state a teeth-up bevel (S6 face_sense); TP1.5-7 S6 face rise from the pitch cone (tan 16/96, 9.46 deg); TP1.5-9 straight_edges arc merge above 720 vertices per turn; TP1.5-10 K4NP_EXEMPT unbound to the accepted PNG SHA-256; FIX 1 (a) a non-literal name patched before a worker's first guard call passes (none today); bypass count per control not in the controls rows. S6 tick admission (Topologist step 0 section 3) | Topologist signature on premise (d) from K4-B104 and raiser signatures on P0F2 before the step-0 close run of record; P0R-3, TP1.5r-3 at P6 and M2; other NOTEs at S6 spec | The Designer, The Topologist, The Software Engineer sign; The Engineer |
```

step1.5_engineer_step0_fixes2.md items 3 (Z column end) and 4 (`check_sketch.py` bullet) stand as written.
