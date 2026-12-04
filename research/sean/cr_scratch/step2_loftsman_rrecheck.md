## Corrections to the brief

1. TMP (D:\Unleashed Robotics\_scratch\cutjig\tmp): 2 entries (mpl, system-commandline-sentinel-files) after my runs (MEASURED). I did not list it before my first run. My runs were five read-only `python -B -c` reads of wip JSON with PYTHONDONTWRITEBYTECODE set. They opened no temp folder. The cutjig_run_2wotfpdp root seen at R3 is gone. I ran no check_sketch.py of any tier, stopped no process and ran no git command.
2. The revision's S6 summary row s6_members_stock still carries the r14 numbers in its spec-text column. That column comes from s6_spec.yaml l.148, which the FIX did not name. See LF2RX-2 below.

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open2\r4r_lof\ (empty; no files needed).

## Verdict

**NOT SIGNED. One item is open, LF2RX-2a, a text residual of LF2RX-2. It is a class repeat (superseded numbers in text, class of LF2R-6 and LF2RX-4) and goes to the orchestrator for A.4.**

- **CLOSED:** LF2RX-1, LF2RX-2 (the reported value), LF2RX-3, LF2RX-4.
- **OPEN:** LF2RX-2a, text only. No key, gate or control reads it. If the orchestrator rules it text-only under A.4 (B), with the correction made at the save point, this sheet signs on that correction alone.
- **Section 5 NOTEs:** I agree that all nine are NOTEs (section 3).

## 1 FIX dispositions

### LF2RX-1 S1 mass report z placements: CLOSED

The fix is in s1_mass_report.py:
- l.61: zh = mid(feats["hanger_90_30"]).
- l.68: the top node sits at ring z_min - hanger.node_block_height / 2, on the row "hanger top-node blocks and clevis cheeks".
- l.92: the foot_plate_c fallback is mid(feats["foot_plate_a"]).

Items in wip/s1_mass_report_r15.json (MEASURED) against my hand values (DERIVED):

| Item, pose | JSON z_S | Hand |
|---|---|---|
| struts 19.678 kg and end fittings 5.546 kg, load and park | 1499.34 | (1138.34 + 1860.34) / 2 = 1499.34 |
| same, start | 1374.34 | 1499.34 - 125 = 1374.34 |
| same, capture_end | 724.34 | ring underside 1085.34 (ring top 1097.34 - 12), mid (363.34 + 1085.34) / 2 = 724.34 |
| top node 0.865 kg, load / start / capture_end | 1850.34 / 1725.34 / 1075.34 | ring underside - 10 at each pose |
| foot plates a, b (2.968 kg) and c (2.245 kg) | 77.0 | z_S 72 to 82, mid 77.0 |
| steel-tube columns | 41.472 kg | 5.8962 m x 7.0336 kg/m (896 mm2 x 7.85e-6) = 41.472 |

| Pose | com_z_S JSON | Hand (R3) | Tip at CoM JSON (N) | Hand (R3) |
|---|---|---|---|---|
| load | 1196.174 | 1196.17 | 476.080 | 476.08 |
| start | 1137.371 | 1137.37 | 500.694 | 500.70 |
| capture_end | 856.518 | 856.52 | 664.871 | 664.87 |
| park | 1254.890 | 1254.89 | 416.731 | 416.73 |

- Mass 190.955 / 175.355 kg, W 82.5082 kg and the frame-top tip forces 271.51 / 249.33 N do not move.
- The s1_summary_r15 RPT load row reads 1196.2, 476 and 272.
- No spec or script text still quotes the r14 CoM values 1194.8, 1135.99, 855.14 or 1253.39 (grep over docs/sketches/*.yaml and *.py, MEASURED).

### LF2RX-2 S6 members stock: CLOSED on the reported value; LF2RX-2a OPEN (class repeat)

**Code (closed).** checks_s6.py l.1548 sets _col = top_tie_z - base.plate_thickness - frame_upper.foot_plate_thickness. The wip S6 r6 summary l.95 reads "columns a, b, c 1965.40 long each ... columns 5896.20 from one 6 m length", with the foot-plate key in the basis (MEASURED). Hand: 1987.40 - 12 - 10 = 1965.40 each, and 3 x 1965.40 = 5896.20 <= 6000 (DERIVED).

**LF2RX-2a, the spec text (open).** s6_spec.yaml l.148 (row s6_members_stock, `text:`) still reads "a, b 1975.40 and c 1987.40 long, 5938.20 of column tube (41.8 kg ...) from one 6 m length (61.80 left before kerfs)". The wip summary prints it beside the corrected value in the same row (s6_summary_r6.md l.121, MEASURED). The source field still names frame_upper.member_length and member_length_rail, not the foot-plate key.

Correct values (DERIVED):
- each column 1965.40 on its foot plate;
- 5896.20 of column tube;
- 41.47 kg (5.8962 x 7.0336, matching the S1 r15 mass item 41.472);
- 103.80 left before kerfs (6000 - 5896.20).

Fix (text only): l.148 reads "Columns: steel tube 60 x 60 x 4, a, b, c 1965.40 long each on the foot plates (top_tie_z - base.plate_thickness - frame_upper.foot_plate_thickness), 5896.20 of column tube (41.47 kg, columns only; fixed frame, outside W) from one 6 m length (103.80 left before kerfs), ...", with the source adding frame_upper.foot_plate_thickness. The rest of the text is unchanged. Dry run: the arithmetic above. It is the same class as LF2R-6 and LF2RX-4 (superseded numbers left in text), so it is marked class repeat.

### LF2RX-3 stand-in text on the S1 and S6 strut rows (A.4 (B) referral): CLOSED

These checks were made on s1_spec.yaml and s6_spec.yaml (MEASURED):

- **No strut stand-in text remains.** grep for "stand-in", "stand_in" and "centreline in section_full" finds none on any strut row. The remaining hits are unrelated: the holder note, the Q9 core lengths, the stroke comment, the support-box "standing", and the S6-12 rule and B texts that test for the field.
- **Shape texts.**
  - S1 hanger_90_30 / 90_150 / 210_270 shape: "steel tube strut 48.3 x 4.0 ... length 750.5; ... drawn in the side views as its projected tube band ..., the runs behind a nearer part dashed by depth (side_hidden_rows, SIDEHID; 2.R R4); node joints not drawn (M16 heads, nuts and cheeks carried to STOP M2-R)". The length 750.5 against my hand value 750.473 (DERIVED).
  - S6 hanger_90_30 shape: "drawn in the plan inset as its projected strip; its section_full form ... is deferred (not_drawn, R2 item 4.2 ...)".
- **Neighbour sources.** These are S1 l.2211, 2212, 2252, 2292, 2333, 2374 and S6 l.960, 961, 1009, 1057, 1105, 1153. All read "designed struts meet at a shared node (plan strips cross there; the M16 joint heads, nuts and cheeks are not drawn in 2.R, carried to STOP M2-R, rdraw item 4.6)".
- **S6 verdict l.128.** It reads "the hanger struts read as the designed hexapod in the plan inset (callout_hanger; the section_full strut form deferred, R2 item 4.2)".

### LF2RX-4 node-block carrier text (A.4 (B) referral): CLOSED

The s6_spec.yaml shape texts at l.879, 901 and 923 read "block to the carrier apex 9.70 (Designer 2.R R1d 3)". The neighbour sources at l.891, 913 and 935 match. Hand: 120 - 110.3 = 9.70 (DERIVED). No "8.00" carrier text remains in s1, s2, s3 or s6 specs (grep, MEASURED).

## 2 New findings

The revision introduced no new numeric finding. LF2RX-2a is a residual of LF2RX-2, not new.

NOTE N5. This item is not a FIX, and the revision did not introduce it.
- s6_frame_sway prints "a 1806.34, L 1987.40": both measured from z_A 0, the base-plate underside. Since Design Note 47 addendum (a) and addendum 3 (i), the tubes are welded to foot plates at z_A 22.
- A fixed point at the foot-plate top gives L 1965.40 and a 1784.34. That gives a smaller lateral term than the gated 0.263 at the same restraint, so the print errs safe.
- The bolted foot joint is less than fully fixed, so the z_A 0 base stands as a conservative proxy. The Designer may state the basis.
- s6_spec.yaml l.3376 (designer_steel_tube, L 1975.40 / 1987.40) is a dated hand record and stays.

## 3 Section 5 items to Sean: NOTE or FIX

| Item | Agree NOTE | Reason |
|---|---|---|
| 5.1 S6 node-cut strut section form | Yes | Under A.4 (D) a NOTE with cause is allowed. The dry-run counts (K5 5, K7 11, K8 6) and the renderer cause are stated. No design value moves. |
| 5.2 park pin option (b) | Yes | The K7 one-figure premise refuses a 32.00 mm pose-variant plan outline. S6-14 reads the withdrawn tip from the keys, and my R3 hand values hold: 254 + 32 = 286, 12 outside the lug, 2 into the block, trip 284 <= 286, window 0. |
| 5.3 M16 hardware, member c bound, guard-1 beyond rows | Yes | Under A.4 (G). One caveat for the M2-R record: the 9.70 block-to-carrier clearance is to the block. Clearance from the cheeks and M16 heads to the carriers is untested until item 4.6 is drawn. |
| 5.4 labels returned to the Designer | Yes | Not geometry; no value moves. |
| 5.5 A.4 (B) raisers confirm | Yes | Confirmed above for LF2RX-3 and LF2RX-4. LF2RX-2a is separate. |
| 5.6 Loftsman N2 (S2 tip_force_footprint reads s1_mass_report_r14) | Yes | Cleared by the acceptance order. S2 must be re-run after S1 r15 is accepted, and S2 r15 must not be accepted as filed. |
| 5.7 Topologist K8 side predicates, TP2R-19 | Yes | Same geometry as my R3 N1: the end-disc half-extent is R sqrt(1 - u_x^2), and the plan-strip clip is not a containing outline. It hides no tested pair. |
| 5.8 SWE NOTE 1 literal plants | Yes | Control maintenance. |
| 5.9 SWE FIX 2 remainder (dead functions) | Yes | They return None for every row without a stand_in field, and S6-12 refuses that field. |

## Gameplan lines to change

none
