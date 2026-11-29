# Corrections to the brief

1. **K4-Z18 as re-planted has no material near the n2 value.** With core_seat and washer removed, the nearest n2 distance left on the remedied S4 carrier is 2.74 mm (16.2 px). That is holder to the washer corner and receiver to the spigot corner, read with NP_VERTEX_MM opened to 3.0 in a scratch run (MEASURED, `p0dr\z18.txt`). The Z passes, but it would also pass at any n2 value up to 2.7 mm. Finding P0R-2.
2. **The (o2) premise lint runs per Axes, not per figure.** `leader_drawn_issues` judges each `AxesFig` (one Axes of a real figure). S3 capture_end is one real figure with two Axes, section and inset_plan (MEASURED, `p0dr\m_s3.txt`). Two different leader strokes, one in each of those Axes, would pass. My O-1 text said "between leaders of one figure". There is no live consequence: S3 has one stroke, 0.35 grey at 0.4 pt, over both Axes (MEASURED), and all 129 live leaders share that stroke (P0D Correction 3). Finding P0R-1.
3. **K4-Z29's S1 half covers fills only.** The fixture docstring says "S1 leaders cross hatched parts". With the (o2) thresholds opened (grey 1.01, hatch 90 deg), S1 gives 2 runs, both fill: guide_b over motor23_b at grey difference 0.45. It gives 0 hatch runs of 2.0756 mm or more. S2 gives 21 runs: 20 fill (base_plate 0.54, plus gear, ring, operator_sector, motor23_b, frame_upper_b) and 1 hatch, screw_b over frame_upper_b 'xx' at 24.0 deg (MEASURED, `p0dr\z29.txt`). The Z therefore holds at 0.05 above the grey value and 9 deg above the hatch value. It has material.
4. Scratch tree: `D:\Unleashed Robotics\_scratch\cutjig\open15\p0dr\tree\` is a byte copy of docs/sketches (no wip/) plus params.yaml. Constants were patched in-process only. No harness file was edited. TMP and TEMP were on D:.

## 1 Findings from P0D

| Finding | Status | Evidence |
|---|---|---|
| N1-1 n1 scope side_xz, side_yz | CLOSED | `NP_N1_VIEWS` = section_yz, section_xz, side_xz, side_yz (sketch_common l.2999); the message names the view. K4-B77 S1 r10 screw_a fires (sel_run). It was clean on pre-change (prered) and clean on the n1side deletion tree. K4-B78 side_yz behaves the same way. K4-Z23 is planted, not the live Z I named. The live B already exercises the branch, so I accept it. |
| N2-1 n2 1.0 mm, own-end radius NP_OTHER_MM | CLOSED | `NP_VERTEX_MM` 1.0; `own = mm(NP_OTHER_MM)` (l.3342). K4-B79 S4 r2 core_seat as drawn fires at 0.56 mm and was clean on pre-change. K4-Z24 own end is clean and fires on the n2own deletion tree. Its Z form is open as P0R-2 (section 3). |
| N3-1 n3 band 8.0 mm | CLOSED | Per run: the median distance of the run samples to the edge segment (l.3409 to 3416). K4-Z25 (S2 drill_head, 49.2 mm) clean. K4-B81 at 7.5 mm fires. K4-Z26 at 8.5 mm clean. Z25 and Z26 fire on pre-change and on the n3band deletion tree. K4-B72 re-planted at 2.30 mm inside the band. n3 count as drawn: 40, equal to my P0D section 5. |
| O-1 (o2) clause and premise | CLOSED (premise scope: P0R-1) | Grey composited over white (`_grey`, l.3248). Hatch table per my text. The run counts the topmost area below the leader from another row. K4-B83 fires on S3 r9 load_comp_c: motor23_c fill at grey difference 0.25 and pinion_c '++' (the 0.25 matches my P0D reading). K4-B84, B85, B86 and B87 fire; K4-Z28 and Z29 are clean; all were clean on pre-change. o2 count as drawn: 13, equal to my prototype. |
| P-1 p other line 0.75 mm | CLOSED | `NP_OTHER_MM` 0.75. K4-Z27 (S1 r10 tube OD at shrink 0, keep-out 0.89 mm) clean; it fired on pre-change at 1.0. K4-B70 still fires (2 issues). |

Selected run: 185/185 match. Every row named above reads "match yes" in `p0f\sel_run.txt` (MEASURED). Class repeats: none.

## 2 Signatures

| Rule | Verdict |
|---|---|
| (n1) 0.5 mm over section_yz, section_xz, side_xz, side_yz | SIGNED |
| (n2) 1.0 mm, corner 30 deg, own end NP_OTHER_MM | SIGNED, with Z P0R-2 to land |
| (n3) 5 deg, 2.0756 mm, straight-edge rule, band 8.0 mm per run | SIGNED |
| (o) step 0.25 mm, opaque fill or hatch above, later Axes | SIGNED (TP1.5-8 ruling below) |
| (o2) grey 0.40, hatch 15 deg, direction table | SIGNED. Premise NOT SIGNED until P0R-1 lands. |
| (p) end 0.5 mm, other line 0.75 mm | SIGNED |

## 3 Rulings on the items returned to me

**K4-Z18 form.** Confirmed: the remedied S4 carrier with core_seat and washer removed. Both firings are true; the P0D crops `s4_corestop_n2_0555.png` and `s4_washer_n2_0731.png` show the leader touching the corner. P6 routes for S4 r3:
- core_seat ends on the core stop face from the u < 0 side, at least 1.0 mm from the receiver_spigot corners (40, 60) and (80, 72) and from the base_plate corner (80.2, 72.0);
- washer clears the wingnut corner (-68.0, 206.4) by at least 1.0 mm.

No control has to hold these. s4_checks_r3.json is not exempt (K4-B76), so K4 n2 judges both routes on the drawing of record.

**P0R-2 (FIX, introduced by the re-plant).** K4-Z18 now sits 2.74 mm from the nearest vertex and does not test the value. Add two planted controls at the edge:
- K4-Z34, a planted plan leader 1.05 paper mm from another row's corner, clean;
- K4-B97, the same leader at 0.95 mm, firing "(K4 n2, least 1.0 mm". Pre-change at 0.5 it is clean, so it is red there.

The live evidence for the clean side is S1 r10 capture_end anchor_b to bracket_anchor_b at 1.08 mm (6.4 px), which reads as separate in `s1_anchorb_n2_1083.png` (MEASURED, `p0dr\m_s1.txt`). A live Z on it would need a row filter, because the same leader fires on guide_bushing_a at 0.61 mm. That is why the planted pair is the form. The FIX sets no value, so no dry run is needed. The control IDs are the Engineer's to assign.

**K4-Z29 in place of the routed-S3 (o2) Z.** Accepted as the step-0 Z of record for O-1. Correction 3 shows it holds near both values. The routed-S3 case will not get a fixture: s3_checks_r10.json is not in K4NP_EXEMPT, so the drawing of record carries it, and S3 r10 must show 0 o2 firings on load_comp_c, nut_c, load_tension_c and anchor_c. The same applies to the five S4 liner leaders at S4 r3. The K4-Z29 docstring should drop the S1 hatch claim (Correction 3).

**TP1.5-8 (hatch above the leader in (o)).** Ruling: (o) keeps the hatch. The clause enforces draw order: the renderer convention puts label leaders at LEADER_ZORDER above every part. A hatched or opaque area of another row drawn above a leader breaks that convention, whether or not the hatch leaves 0.96 of the samples visible. Legibility belongs to (o2). Nothing changes in code or wording. K4-B89 already holds the hatch branch, and live (o) firings are 0. TP1.5-8 is CLOSED by this ruling.

**P0R-1 (FIX, introduced by the O-1 implementation).** Group the (o2) stroke premise by `real_figure(fig)` across every `AxesFig`, not by Axes. Add one control:
- K4-B98: a planted two-Axes figure, the main leader 0.35 grey at 0.4 pt, an inset leader black at 0.8 pt, firing "leader strokes in one figure";
- on pre-change (per-Axes) it is clean, so it is red there.

This is a scope change. The live count stays at 0 (S3 one stroke over both Axes, MEASURED). The hatch-character half of the premise runs per artist and needs no change.

## 4 NOTE

- **NOTE P0R-3.** S1 r10 capture_end/guide_b passes guide_tie_a's corner at between 1.000 and 1.010 mm. It does not fire at 1.0 and does fire at 1.01 (MEASURED, `p0dr\meas3.py`). The same leader fires n2 in load, park and start (0.22 to 0.90 mm), so S1 r11 reroutes it anyway. M1 reads the r11 result.

## Gameplan lines to change

1. K table, K4 row (line 169), Z column end. Supersedes step1.5_engineer_step0_fixes.md item 3.
Old:
```
K4-Z21 premise, K4-Z22 S4 r2 exempt |
```
New:
```
K4-Z21 premise, K4-Z22 S4 r2 exempt; step 0 fix pass: K4-Z18 re-planted (remedied carrier with core stop and washer removed, their n2 firings true at 1.0 mm; form confirmed at P0r, Designer `step1.5_designer_p0_recheck.md`; P6 routes both at 1.0 mm or more from every corner, judged on s4_checks_r3.json), K4-Z23 planted side_xz near-side leader (n1), K4-Z24 corner at the own end (n2), K4-Z25 S2 r11 drill_head in base_plate 49.2 mm (n3 band), K4-Z26 planted run 8.5 mm (n3 band edge), K4-Z27 S1 r10 load tube OD at shrink 0, keep-out 0.89 mm (p), K4-Z28 planted 0.87 tint (o2), K4-Z29 live S1 and S2 (o2; the Z of record for O-1, the routed S3 and S4 leaders judged on s3_checks_r10.json and s4_checks_r3.json), K4-Z30 equal zorder drawn earlier (o), K4-Z31 Polygon clip path away from the leader (o), K4-Z32 alpha 0.2 fill (o), K4-Z33 fill past the Axes limit over a margin leader (o, Axes clip box); P0r FIX P0R-2: K4-Z34 planted vertex 1.05 mm (n2 clean edge) with K4-B97 at 0.95 mm; P0r FIX P0R-1: K4-B98 two leader strokes in two Axes of one figure (o2 premise per figure) |
```
2. Open-items table, after the TP1.4 row (line 797). Supersedes step1.5_engineer_step0_fixes.md item 11.
Insert after:
```
| TP1.4-6 to -8, TP1.4r2-3 to -5 (Topologist NOTEs, step1.4_topologist_crossreview.md, step1.4_topologist_recheck_r2.md) | Closed and signed at 1.4: TP1.4-3, -4, -5 (clause (6c) over four artist kinds per DN35 R4, K8-B125 to B128), TP1.4r2-1, TP1.4r2-2 (K1-B3); signed R1 12 px rule (K4-B61 to B64), placer rules, cut-body outline checks (K8-Z23, B120 to B124). Open NOTEs: TP1.4-6 far-side bore edges (Designer at M1), TP1.4-7 placer empty-side IndexError (sketch_common l.1474), TP1.4-8 r8-era section fields in plan_outline, TP1.4r2-3 non-coaxial partial front (live pairs coaxial), TP1.4r2-4 rcParams savefig.dpi key-valued assignment unlinted, TP1.4r2-5 K4 12 px boundary pair (11.5 / 12.5 px; threshold The Designer's) | as named; next harness pass | The Engineer; The Topologist re-checks |
```
New:
```
| TP1.5-1 to -10 (Topologist 1.5 step 0, step1.5_topologist_step0_check.md); P0D FIX N1-1 to P-1, O-1 (step1.5_designer_step0_signoff.md); SE P0S-b FIX 1 to 6 (step1.5_software_engineer_step0_check.md); P0r FIX P0R-1, P0R-2 (step1.5_designer_p0_recheck.md) | Closed at the step 0 fix pass (step1.5_engineer_step0_fixes.md): TP1.5-1 to -5, N1-1, N2-1, N3-1, O-1, P-1, SE FIX 1 to 6; Designer P0r signed n1, n2, n3, o, o2 values, p; ruled the K4-Z18 form (confirmed; P6 routes core stop and washer 1.0 mm or more from every corner), K4-Z29 as the O-1 Z of record (routed S3 r10 and S4 r3 leaders judged on their records), TP1.5-8 closed ((o) is the draw-order clause; a hatch above a leader fires). Open: P0R-1 (o2) stroke premise per real figure, not per Axes (K4-B98); P0R-2 n2 value-edge pair K4-Z34 1.05 mm, K4-B97 0.95 mm; (o2) rule form and TP1.5-3 (b) runtime form (Topologist at P0r). NOTEs: P0R-3 S1 capture_end guide_b 1.000 to 1.010 mm from guide_tie_a (rerouted at S1 r11); TP1.5-6 face_rises cannot state a teeth-up bevel (S6 face_sense); TP1.5-7 S6 face rise from the pitch cone (tan 16/96, 9.46 deg); TP1.5-9 straight_edges arc merge above 720 vertices per turn; TP1.5-10 K4NP_EXEMPT unbound to the accepted PNG SHA-256. S6 tick admission (Topologist section 3) | P0R-1, P0R-2 at the next harness pass before the step-0 close run of record; NOTEs at S6 spec | The Engineer; The Designer signs the o2 premise on P0R-1; The Topologist |
```
