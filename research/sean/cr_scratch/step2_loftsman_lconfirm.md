# Corrections to the brief

1. The brief reads "bolt SF 5.0" as a margin of the joint. It is the M4 8.8 proof load over the prying tension at the 39.4 N m torsion bound: 5092.4 / 1016.05 = 5.01 (DERIVED). At the S3 two-screw bound, 21.26 N m, the tension is 548.2 N and the proof margin is 9.29 (DERIVED).
2. L6d states the seat wall as hypot(23.5, 8) - 13 - 1.65 = 10.17. That is a lower bound. The nearest point of the drill end disk to the screw axis is (21.85, 8), which gives 10.27 (DERIVED). The 118 deg drill point runs 0.99 past t 8 on the bolt axis and is 11.52 from the seat there (DERIVED). F11's 10.17 is the conservative value.

Frame as in my re-check: s radial at jackscrew.angle [30, 150, 270] (b, a, c), t on the cell side, z in z_A. Hand values are taken against docs/sketches/proposed_params.yaml (overlay), wip/s2_checks_r16.json and wip/s1_mass_report_r16.json (MEASURED reads). The dry run is hv.py in D:/Unleashed Robotics/_scratch/cutjig/open2/l8l/, with its output in hv_out.txt.

## 1 Items

| Item | Status | Basis |
|---|---|---|
| LF2L-R2, carrier bolts against the bearing seat and the M3 standoffs | **CLOSED** | The pattern is 4 x M4 at s 205 +- 23.5, z 980.5 / 993.5, in the 56 x 42 block (overlay carrier_bolt_s, _z, anchor_block_length, MEASURED). **M3 wall:** 23.5 - 2.0 - 15.5 - 1.5 = **4.50**; 5.10 at the tap drills 3.3 / 2.5 (DERIVED). The value holds at any M3 hole depth, so the 2.0 depth limit in my R2 part 2 no longer applies. **Seat wall:** **10.17** at the drill end (lower bound, Correction 2) and 10.95 at the thread end (t 11, major) against 8.0 (DERIVED). **End wall:** 28 - 23.5 - 2.0 = **2.50** (DERIVED). S2-11 reports 10.17 / 4.50 / 2.50 (MEASURED, s2_checks_r16 S2-11 reason), so hand and record agree. **Bolt:** As 8.78 x 580 = 5092.4 N (DECLARED standard). Tension per outer-row bolt is M x 18 / (2 (5² + 18²)): 548.2 N at 21.26 N m and 1016.05 N at 39.4 N m. SF **5.01** (DERIVED). **Slip:** 4 x 0.7 x 5092.4 x 0.20 / 817.63 = **3.49** (DERIVED). **Thread:** 8 engaged = 2d in 6061; strip 9.95 kN is 9.8 x 1016 (L6d value, tau ASSUMED; the ratio checks). **Block end to columns:** column inner face 274 - 30 = 244; block end 205 + 28 = 233; gap **11.00** against g_min 10 (DERIVED). The 42 block sits inside the 60 column width in t, so the radial gap governs. K7 passes in S1 r16, S2 r16 and S6 r7 (MEASURED). **Masses:** carrier 56 x 10 x 53 + 56 x 2 x 23 + 16080 = 48336 mm³, x 7.85e-6 = 0.3794 kg, x 3 = **1.137** (DERIVED). The mass-report row reads 1.137 (MEASURED). The holes not deducted come to 0.006 kg for four (DERIVED). fixed_mass_total 3 x 1.363 + 0.25 = **4.339** (DERIVED); overlay 4.34. Block growth 14 x 42 x 30 x 2.70e-6 = 0.0476 kg each, cover included in the 30 (DERIVED), outside the report and the total. **W** 82.5082 kg at all four poses (MEASURED), unchanged; the carriers and blocks are frame-side. Mass at load 195.294; CoM 1190.04 against hand 1190.04; tip at CoM 9.81 x 195.294 x 304 / 1190.04 = 489.41 N; tip at frame top / 2097.4 = 277.68 N (DERIVED; record 489.41 / 277.68, MEASURED). **Stiffness:** web 3.50e7 x 56 / 42 = 4.667e7; series with 9.6e7 and 7.74e8 gives **3.018e7**, 5.497 x 5.49e6 (DERIVED); overlay 30200000. The fix pass introduced the finding in section 2. |
| LF2L-R1, cable routes (closed by retirement, Design Note 50 (b)) | **CLOSED** | No reader of cable_route_*, cable_face, cable_off_footprint, loadcell_cable or _cable_note remains in docs/sketches/*.py or *.yaml outside wip (grep, MEASURED). The one overlay hit is loadcell.cable, which holds text. s2_spec not_drawn carries "load-cell cables" (l.130), and plan_figure.cable_note carries the text route (l.21). In s2_plan_r16.png the note block is present and no cable polyline is drawn (visual). S1 (l.190, 195), S3 (l.307) and S6 (l.158, 185) state "cables not drawn in any sketch / text route in the S2 note". S2 runs 22 checks with S2-9 retired (MEASURED). |

## 2 New findings

**FIX LF2L-C1. The inner carrier-bolt heads (s 181.5) stand inside the free-end M6 withdrawal column that S2-8 declares at s 186, |t| 39.5.**

The L6d heads stand on the web face at |t| 33 to 35.8 (DIN 7984 M4 dk 7, k 2.8, DECLARED standard). The L2d M6 heads sat 0.5 under the face in counterbores. S2-8 sets a free-end access column D10 (end_bolt_head[0]) at s = s_in + hole_from_end = 186 and 199, |t| 39.5 / 47 / 54.5. It runs from the foot top z 955.5 up 30 + 6 to z 991.5 (checks_s2.s2_8, overlay end_bolt_len, end_bolt_head, MEASURED). The column at (186, 39.5) has its edge at |t| 34.5, and web_t 33 was set to clear it by 1.50 (L2d).

| Head | z band in the column | Least plan distance, head to column axis | Intrusion into r 5 |
|---|---|---|---|
| Inner lower, s 181.5, z 980.5 | 977.0 to 984.0 (whole head) | 3.83 at (185.0, 35.8), z 980.5 | **1.17** (DERIVED) |
| Inner upper, s 181.5, z 993.5 | 990.0 to 991.5 | 4.04 at z 991.5 | **0.96** (DERIVED) |
| Outer heads, s 228.5 | in band | 29.6 or more to the s 199 column | clear |

A D10 M6 x 30 head lifted the full bolt length meets the lower M4 head at z 977. Hex-key access (5 AF at the axis, |t| 37 to 42) clears the M4 head (t 35.8). The fault is in the withdrawal column. Neither the M4 heads nor any other carrier-bolt feature is a drawn row, so S2-8 passes at 1.50 (MEASURED) without seeing them. The L6d clearance table lists heads to the column, struts, arms and carriages. It does not list the S2-8 column.

The inner bolt cannot move inboard. Clearing the column needs a head edge at s 182.6 or less, which puts the bolt at s 179.1 or less, and the block end wall then drops to -0.1 (DERIVED). Options for the Designer:
- counterbore the two inner holes 3 deep in the web (grip 9, M4 x 16 for 7 engaged, or M4 x 20 with 3.0 to the free length re-checked);
- a countersunk or flush head on the inner pair;
- declare the free-end holes on the centre line (|t| 47, column edge 42, clear of 35.8 by 6.2) and retire the |t| 39.5 case in S2-8, a Sean ruling on the Design Note 48 hole reading;
- show that the M6 needs only 14 of lift (thread engagement) with the spacer retained, and shorten the S2-8 column to z 975.5 (head top). The lower head at 977.0 then clears by 1.5.

Required: the Designer picks one and states the clearance. S2-8 or an S2-11 clause tests the head band against the column, with a B shown red on the r16 tree. Dry run: hv.py on the restated keys reports no intrusion.

NOTEs:
- N1. F12 (4.50 against 4.5) and F13 (2.50 against 2.5) are design identities at zero margin. The Engineer's proposed minimums 4.0 and 2.0 would give 0.50 each (L7 item 5.1). The pick is the Designer's.
- N2. The cable-note lengths are the L2d route lengths plus 10 %: a 2024 x 1.1 = 2.23, b 1.59, c 1.43 m (DERIVED). The note reads a 2.2, which is under its own estimate by 0.03 m. The text route down the column is a different path from the L2d polyline, so these lengths are estimates in either case.

Manufacturability: the fix pass added no part or machining operation beyond the Engineer's L7 item 5.8 list (longer block and cover, +1 flank setup, +4 blind M4 tapped holes per anchor, 4 plain 4.5 holes per carrier, -4 counterbores). The first two FIX LF2L-C1 options would add 2 counterbores or 2 countersinks per carrier.

## Verdict

**NOT SIGNED.** CLOSED: LF2L-R2 (walls 4.50 / 10.17 / 2.50, bolt SF 5.01, slip 3.49, column gap 11.00, carriers 1.137 kg, fixed total 4.34, W 82.51 unchanged, series 3.02e7) and LF2L-R1 (no drawn cable; S2 cable note carries the text route). OPEN: none of the raised items. NEW: FIX LF2L-C1, the inner M4 heads intrude 1.17 (lower) and 0.96 (upper) into the S2-8 free-end M6 withdrawal column at s 186, |t| 39.5.

Scratch: D:/Unleashed Robotics/_scratch/cutjig/open2/l8l/ (hv.py, hv_out.txt). No check_sketch run. TMP D:/Unleashed Robotics/_scratch/cutjig/tmp: 2 entries before, 2 after (MEASURED).

## Gameplan lines to change

none
