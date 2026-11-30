# Step 1.5 step 0 residual sign-off, The Topologist (P0F2)

Scratch: `D:\Unleashed Robotics\_scratch\cutjig\open15\p0ts\`. Files: `sel_run.txt` (selected controls), `t_alpha.py` / `t_alpha.txt` (premise (d) against saved pixels). TMP and TEMP set to `D:\Unleashed Robotics\_scratch\cutjig\tmp`; MPLCONFIGDIR in the scratch folder. No edit to docs/sketches/ beyond the runner's `wip/fixtures/controls_results_partial.json`.

Result: TP1.5r-1 CLOSED, (o2) face rule SIGNED. TP1.5r-2 CLOSED on its two measured cases; premise (d) NOT SIGNED: TP1.5r2-1, class repeat (TP1.5-1, TP1.5r-2), goes to Sean. The hole is in the formula I wrote in TP1.5r-2; the fix pass implemented that formula as written.

## Corrections to the brief

none

## 1 Findings

| Finding | Status | Control or measurement |
|---|---|---|
| TP1.5r-1 (o2) reads the topmost area's own face | CLOSED | Code read, sketch_common l.3497 to 3542: grey composited bottom up from `_paper_grey` (paper, figure patch, Axes patch) over every area below the leader at `fill_alpha` (hatch-only adds 0); fill judged against the topmost filled area of another row above the first opaque area; a hatch fires from any area of another row above the first opaque area, its own hatch included. `--only` run: K4-B99, B100, B101 fire, K4-Z35, Z36, Z37 clean, 6/6 match (MEASURED, `sel_run.txt`). Red on pre-change: B99, B100, B101 clean in `prered.txt`; by deletion: `o2comp` clears B99 and B101, `o2mix` clears B99 and B100 (MEASURED, Engineer `del_summary.txt`). Live o2 13 / 13, identical text (DECLARED, Engineer `dry_counts.txt`). |
| TP1.5r-2 premise (d) reads the artist alpha | CLOSED on its measured cases | `leader_piece_issue` l.3052 to 3062 refuses edge alpha 0 under artist alpha None, line style 'None', and a dash pattern with no ink; `drawn_leader` returns None on refusal (l.3071). K4-B102, B103 fire, K4-Z21 clean, 3/3 match (MEASURED, `sel_run.txt`); both B clean in `prered.txt`, cleared by `dalpha` and `dstyle` (MEASURED). Remainder: TP1.5r2-1. |

Selected run: `check_sketch.py --controls --only "K4-B99,K4-B100,K4-B101,K4-Z35,K4-Z36,K4-Z37,K4-B102,K4-B103,K4-Z21"`, Z 4/4, B 5/5, 17.6 s at 9 jobs (MEASURED).

## 2 Signatures

| Rule | Signature | Reason |
|---|---|---|
| (o2) face rule: composited grey, topmost filled area of another row with no opaque area above it; hatch not covered by an opaque fill | SIGNED | Controls above; Z and B red on pre-change and by deletion. |
| Premise (d), rendered stroke | NOT SIGNED | TP1.5r2-1. |

## 3 TP1.5r2-1 FIX (class repeat: TP1.5-1, TP1.5r-2; to Sean): premise (d) takes the artist alpha ahead of the edge colour

matplotlib folds a set artist alpha into the edge colour, except for an edge colour 'none', which stays (0, 0, 0, 0) at any artist alpha. `fill_alpha` (l.491) already reads the face colour for that reason. `leader_piece_issue` reads `ap.get_alpha()` first, so an arrow with edge colour 'none' and artist alpha 0.5 passes and K4 judges a stroke that does not render. Planted annotation, leader at grey 0.35 (MEASURED, `t_alpha.txt`):

| Arrow | artist alpha | `get_edgecolor()` alpha | Premise (d) | `drawn_leader` | Darkest pixel at the midpoint |
|---|---|---|---|---|---|
| as drawn | None | 1.0 | pass | path | 89 |
| edgecolor 'none', alpha 0.5 | 0.5 | 0.0 | **pass** | path | 255 (paper) |
| edgecolor (0.35, 0.35, 0.35, 0), alpha 0.5 | 0.5 | 0.5 | pass | path | 171 |
| alpha 0 | 0.0 | 0.0 | refuses | None | 255 |

Live: 0 (the four annotate sites draw grey 0.35 at alpha 1, P0r `t_piece.txt`). The formula "artist alpha, else edge-colour alpha" is mine (TP1.5r-2 Fix line).

Fix: the rendered alpha is `ap.get_edgecolor()[3]` alone, the rule `fill_alpha` uses for the face. B: edgecolor 'none', alpha 0.5 (passes the current lint, row 2). Z: K4-Z21; K4-B102 stays a B.

## Gameplan lines to change

1. Open-items table, after the TP1.4 row (line 801). Supersedes step1.5_engineer_step0_fixes2.md item 6 (its New text with the Topologist P0F2 signatures and TP1.5r2-1 added after "0 live firings changed.").
Insert after:
```
| TP1.4-6 to -8, TP1.4r2-3 to -5 (Topologist NOTEs, step1.4_topologist_crossreview.md, step1.4_topologist_recheck_r2.md) | Closed and signed at 1.4: TP1.4-3, -4, -5 (clause (6c) over four artist kinds per DN35 R4, K8-B125 to B128), TP1.4r2-1, TP1.4r2-2 (K1-B3); signed R1 12 px rule (K4-B61 to B64), placer rules, cut-body outline checks (K8-Z23, B120 to B124). Open NOTEs: TP1.4-6 far-side bore edges (Designer at M1), TP1.4-7 placer empty-side IndexError (sketch_common l.1474), TP1.4-8 r8-era section fields in plan_outline, TP1.4r2-3 non-coaxial partial front (live pairs coaxial), TP1.4r2-4 rcParams savefig.dpi key-valued assignment unlinted, TP1.4r2-5 K4 12 px boundary pair (11.5 / 12.5 px; threshold The Designer's) | as named; next harness pass | The Engineer; The Topologist re-checks |
```
New:
```
| TP1.5-1 to -10 (Topologist 1.5 step 0, step1.5_topologist_step0_check.md); TP1.5r-1 to -3 (step1.5_topologist_p0_recheck.md); TP1.5r2-1 (step1.5_topologist_p0f2_signoff.md); P0D FIX N1-1 to P-1, O-1 (step1.5_designer_step0_signoff.md); P0r FIX P0R-1, P0R-2, NOTE P0R-3 (step1.5_designer_p0_recheck.md); SE P0S-b FIX 1 to 6 (step1.5_software_engineer_step0_check.md, P0r step1.5_software_engineer_p0_recheck.md) | Closed at the step 0 fix pass (step1.5_engineer_step0_fixes.md): TP1.5-1 to -5, N1-1, N2-1, N3-1, O-1, P-1, SE FIX 1 (b) to 6; signed at P0r: Designer n1, n2, n3, o, o2 values, p, the K4-Z18 form (P6 routes core stop and washer 1.0 mm or more from every corner), K4-Z29 as the O-1 Z of record (routed S3 r10 and S4 r3 leaders judged on their records), TP1.5-8 closed ((o) is the draw-order clause); Topologist TP1.5-2, -3 (a), -3 (b) runtime form (K4-Z33), -4, -5, (o2) premise, Z and B; SE items 5, 6, 8, 9. Closed at the residual pass P0F2 under orchestrator rulings A.4 (step1.5_engineer_step0_fixes2.md): SE FIX 1 (a) guard over every module-level constant, mutable included (DRAW-B5, B6); P0R-1 (o2) stroke premise per real figure (K4-B98); P0R-2 n2 value-edge pair (K4-Z34 1.05 mm, K4-B97 0.95 mm); TP1.5r-1 (o2) judges the colour composited in draw order (K4-B99 to B101, K4-Z35 to Z37); TP1.5r-2 premise (d) refuses a stroke that does not render (K4-B102, B103); 0 live firings changed. Topologist P0F2 (step1.5_topologist_p0f2_signoff.md): (o2) face rule SIGNED; premise (d) NOT SIGNED, TP1.5r2-1 class repeat for Sean (0 live): the lint takes the artist alpha ahead of the edge colour, so edge colour 'none' with artist alpha 0.5 passes and renders nothing; fix: rendered alpha = edge-colour alpha alone, as fill_alpha reads the face. Raisers sign from the P0F2 dry-run table; a further repeat in these classes goes to Sean. Open: K4-Z29 docstring drops the S1 hatch claim (Designer P0r Correction 3; text only). NOTEs: P0R-3 S1 capture_end guide_b 1.000 to 1.010 mm from guide_tie_a (rerouted at S1 r11; M1 reads r11); TP1.5r-3 K1 helper lint skips sequence and callee defaults (extend when S6 adds helpers); TP1.5-6 face_rises cannot state a teeth-up bevel (S6 face_sense); TP1.5-7 S6 face rise from the pitch cone (tan 16/96, 9.46 deg); TP1.5-9 straight_edges arc merge above 720 vertices per turn; TP1.5-10 K4NP_EXEMPT unbound to the accepted PNG SHA-256; FIX 1 (a) a non-literal name patched before a worker's first guard call passes (none today); bypass count per control not in the controls rows. S6 tick admission (Topologist step 0 section 3) | Sean on TP1.5r2-1; raiser signatures on P0F2 before the step-0 close run of record; P0R-3, TP1.5r-3 at P6 and M2; other NOTEs at S6 spec | The Designer, The Topologist, The Software Engineer sign; The Engineer |
```
2. K table, K4 row (line 169), B column, the 1.5 step 0 clause text. Supersedes step1.5_engineer_step0_fixes2.md item 1 in one fragment only, applied after that item: in its New text, replace the fragment below.
Old:
```
artist alpha or else edge-colour alpha > 0
```
New:
```
artist alpha or else edge-colour alpha > 0 (NOT SIGNED, TP1.5r2-1: edge colour 'none' under artist alpha 0.5 passes; Sean rules)
```
