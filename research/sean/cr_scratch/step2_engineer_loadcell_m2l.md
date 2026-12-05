# Corrections to the brief

1. **D, S3 F1 residual: the seat c inner corner was already dashed.** All seat c artists in the u -272 to -248 corner carried a dashed style in the pre-L7 drawing (MEASURED, l7/logs/probe_s3_pre.log). The solid look comes from coincident dashed edges drawn out of phase: the internal edge at u -272 between the two plan pieces of the seat, and the seat top against the cell envelope bottom. The fix merges abutting u spans into one rectangle per span in the plan_pieces branch of s3_jackscrew_section.py (`_u_union`). After the fix the top edge reads dashed and the internal vertical at u -272 is gone (l7/crop_pre.png against l7/crop_m1.png).
2. **D, S2 F1: a fill or hatch on the cell envelope fails K8 cover (1).** The cells and fillers are wholly hidden under the box tie ring. The renderer restyles a wholly hidden piece dashed with no fill and no hatch, and K8 cover (1) fails any solid artist whose every sample is hidden. The edge colour survives the restyle, so the cell or filler bar is drawn with a green outline. The carrier and seat beside it stay grey. The part key line names the colour.
3. **A: L6d section 3.2 says web c stays wholly behind block c in S3. It does not.** With the web at s 177 to 233, its ends below the block (s 177 to 184 and 226 to 233, z_A 955.5 to 975.5) stand past the coupling sleeve c (s 184 to 226) (DERIVED from the L6d keys). bracket_anchor_c is drawn in S3 section A-A as `section_class: beyond`, dashed where hidden. Its not_drawn entry is removed. S3 K7, K8, K9 and X1 pass with it (MEASURED).
4. **A, mass report: anchor blocks are omitted from the S1 mass report.** The report's omitted list includes "anchor and guide blocks". Only the carrier growth (+0.063 kg each, 3 carriers) moves the report. The block growth (+0.048 kg each) goes to the Designer as an anchor-block mass row (item 5.2). loadcell.fixed_mass_total (4.34 kg) also excludes it.
5. **A, S3 anchor_c label.** The L6d S3 label text (block length) did not fit the section. The 56 block and the newly drawn web c leave no leader end on the block face that clears the web's hidden edge, which lies on that face (K4 p, 208 of 958 candidates fail on it, MEASURED, l7/logs/plc_s3.log). The label now lands on the cover's outer face (label_anchor_frac 0.95, z_A 1004.0, above the web top at 998.5). The text is two lines, "fixed anchor, / block 56", keyed on jackscrew.anchor_block_length, at label_at u -150, z_S 1030. This is a drawing convention.

# 1 Items

| Item | Change | State |
|---|---|---|
| A.1 anchor block 56 x 42 | new key jackscrew.anchor_block_length 56 ASSUMED; anchor_block_width 42 now the tangential width only. Anchor `place` r_in / r_out read anchor_block_length / 2 in S1, S2, S3 (inset), S6. Shape texts read "56 (radial) x 42" | CLOSED: K2 608 leaves sourced, 91 expr agree (MEASURED); K6 and K7 pass in all four sketches |
| A.2 carrier web and pad s 177 to 233 | loadcell.web_s [177, 233] DERIVED; plan_poly rows follow it | CLOSED: K7, K8 pass; web c drawn beyond in S3 (Correction 3) |
| A.3 4 x M4 carrier bolts | loadcell.carrier_bolts text M4; carrier shape texts and neighbour sources "4 x M4 x 20 DIN 7984, heads on the web face (no counterbores), tapped 8 engaged, s 205 +- 23.5" in S1, S2, S3, S6 | CLOSED: text only; K2 pass |
| A.4 keys | carrier_bolt_s 23.5, carrier_bolt_z [980.5, 993.5], carrier_bolt_engage 8, carrier_bolt_runout 2 (ASSUMED, L6d 3.1). For the clauses: carrier_bolt_d 4, carrier_bolt_drill [3.3, 13], carrier_wall_min [8.0, 4.5, 2.5], liftmotor.standoff_thread_d 3 (ASSUMED, values read from L6d 1.1; item 5.1) | CLOSED: K2 pass |
| A.5 S3 anchor_c section_u | radial terms read anchor_block_length / 2 | CLOSED: S3 K6 62 z_rules match, K5 201 artists (MEASURED) |
| A.6 mass report r16 | loadcell.carrier_mass 0.379 DERIVED (was 0.316); fixed_mass_total 4.34 (was 4.15); mount_stiffness_est 3.02e7 (was 2.48e7) | CLOSED: report carriers 0.948 to 1.137 kg, +0.189 (MEASURED); W 82.51 kg unchanged (MEASURED) |
| B.1 tray outline (SWE FIX 2 (b)) | overlay section `tray:` with 8 *_jig keys from L5d 2, 4 (params tray.* unshadowed); S2-10 box branch reads the outline as 4 convex pieces; new tray-band branch: every row except base_plate whose z band meets tray z 12 to 37 at any pose is tested against the outline less the hole r 103 | CLOSED: S2-10 pass, box 10.00 mm to the outline (MEASURED); S2-10-B4, B5 fire 1 each, red on l7/red (error, KeyError on tray keys) |
| B.2 S2 cable figure-note text (L5d 3) | plan_figure.cable_note drawn as a note block; figure_note names "load-cell cables (text route, cable note)" | CLOSED: K4 figure-note clause pass; visual check of s2_plan_r16.png |
| C.1 drawn cable polylines | rows loadcell_cable_a, _b, _c and their part-list row removed from s2_spec; renderer style and `_cable_note` removed from s2_plan.py; new not_drawn entry "load-cell cables" | CLOSED: S2 K9 131 rows (was 134, MEASURED) |
| C.2 S2-9 and controls | s2_9 and the route helpers removed from checks_s2.py; S2-9-Z, B1 to B6 removed from manifest.yaml (reason in the comment above S2-11-B5; rows filed in l7/retired_controls.yaml); S2-9-Z, B1 removed from fast.yaml | CLOSED: S2 22 checks (was 23); FAST and SIBL families in the selected run (section 4) |
| C.3 keys | loadcell.cable_route_a, _b, _c, cable_face, cable_off_footprint removed; loadcell.cable text "text route"; cable_s source cites S2-11 F9 | CLOSED: K2 pass; no reader left (grep) |
| D.1 S2 F1 | cell or filler bar edge colour green; part key line "cell or filler bar: green outline (carrier and seat beside it in grey)"; "cables in at its east face" dropped from the key | CLOSED: K8 pass; s2_plan_r16.png shows green outlines, no cable (visual) |
| D.2 S3 F1 residual | `_u_union` merges abutting u spans in the plan_pieces branch | CLOSED: crop_m1.png; HDEP family in the selected run |
| E.1 SWE FIX 6 | exact bounding-box prune in s2_8: skip `min_distance` when the box gap exceeds the current least for that end by more than TOL_C | see section 4 for S2-8 times; same result string, 36 columns (MEASURED) |
| E.2 A.4 ruling | S2-11-B5 to B8, one per F2, F4, F7, F8, reasons "flexure F2:", "F4:", "F7:", "F8:" | CLOSED: fire 1 each live; red on the pre-L3 tree (error: KeyError 'S2-11', 'loadcell.spacer_hole_d') |
| E.3 Topologist NOTE 2 | counterbores removed (heads on the web face); lower bolt edge z_A 978.5, 3.0 above the free length top 975.5 (DERIVED) | CLOSED by L6d |
| E.4 Topologist carrier-hole clauses | S2-11 F11 (D26 seat wall), F12 (M3 standoff wall), F13 (block end wall) on the M4 pattern; S2-11-B9 to B11 | CLOSED: F11 10.17, F12 4.50, F13 2.50 mm (MEASURED); B9 to B11 fire 1 each; red on l7/red (B9 clean, B10, B11 error) |

Open: none of A to E. LINT-B3 (outside A to E, pre-existing) and the --fast control-second budget stay open (section 4, items 5.5, 5.6).

# 2 Per-sketch results and change list

Results (MEASURED, wip records, logs in _scratch/cutjig/open2/l7/logs):

| Sketch | Checks | Wall | Log |
|---|---|---|---|
| S1 r16 | 20 / 20 pass | 322 s | r3_s1.log; mass report r16 146 s, mass_s1.log |
| S2 r16 | 22 / 22 pass (S2-9 retired) | 433 s | r1_s2.log |
| S3 r14 | 16 / 16 pass | 128 s | r4_s3.log |
| S6 r7, --docs-dir l7/acc | 28 / 28 pass | 170 s | r1_s6.log |

l7/acc holds the wip S1 r16, S2 r16, S3 r14 records and the accepted S4 r7 record, each marked accepted (a dry run, not an acceptance), plus s1_mass_report_r16.json. PNGs were rewritten to wip for S1 r16 (4 poses), S2 r16, S3 r14 and S6 r7. fixtures/record_tree s1_checks_r16, s2_checks_r16 and s3_checks_r14 were refreshed from the new wip records.

Intermediate redraws (MEASURED): S1 r1 and r2 failed K4 on the anchor_b key mark. At r1 the 56 block sat within 12 px of the mark at z_S 1043, inner corner x 142.8 at theta 30 (DERIVED). At r2 the ring sat within 12 px of the mark at z_S 1081 at capture_end. S3 r1 to r3 failed K4 on the anchor_c label (Correction 5). Final placements: the S1 mark at label_at x 128, z_S 1012; the S3 label as in Correction 5.

Change list:

- **proposed_params.yaml.**
  - New keys: jackscrew.anchor_block_length 56; loadcell.carrier_bolt_s, _z, _engage, _runout, _d, _drill; loadcell.carrier_wall_min; liftmotor.standoff_thread_d; the tray: section (clear_jig, notch_ab_x_jig, notch_ab_y_jig, notch_c_x_jig, notch_c_y_jig, z_min_jig, z_max_jig, hole_r_jig).
  - Changed: anchor_block_width source; loadcell.web_s, carrier_bolts, carrier_mass, fixed_mass_total, mount_stiffness_est, cable, cable_s source.
  - Removed: loadcell.cable_face, cable_route_a, _b, _c, cable_off_footprint.
- **S1 (s1_spec.yaml).**
  - anchor_a, anchor_b: place r_in / r_out on anchor_block_length; keys; shape "56 (radial) x 42".
  - bracket_anchor_a, _b: carrier shape and neighbour texts for the M4 pattern.
  - Box not_drawn entry: rows_s2 [loadcell_box] only.
  - figure_note: "load-cell transmitter box (S2; cables: text route in the S2 note)".
  - anchor_b key mark label_at x 128, z_S 1012 (was 136, 1043).
- **S2 (s2_spec.yaml, s2_plan.py, checks_s2.py).**
  - s2_spec.yaml:
    - anchor rows on anchor_block_length;
    - carrier texts M4;
    - cable rows, cable part row and S2-9 config removed;
    - not_drawn "load-cell cables";
    - figure_note clause;
    - plan_figure.cable_note (L5d 3 text);
    - cell part row "green outline";
    - S2-10 and S2-11 config sources.
  - s2_plan.py:
    - cell colour CELL green;
    - cable style and `_cable_note` removed;
    - part key line;
    - cable note block.
  - checks_s2.py:
    - S2-9 and the route helpers removed;
    - S2-8 exact box prune;
    - S2-10 tray outline (tray_pieces) and tray-band branch;
    - S2-11 F9 reads cable_s >= s_out alone;
    - F11 to F13 added.
- **S3 (s3_spec.yaml, s3_jackscrew_section.py, checks_s3.py).**
  - s3_spec.yaml:
    - anchor_c section_u radial terms;
    - inset place;
    - label (two lines, label_anchor_frac 0.95, label_at u -150, z_S 1030);
    - bracket_anchor_c axes [section, inset_plan], section_class beyond; its not_drawn entry removed;
    - cable deferred entry and its figure-note clause removed;
    - loadcell_mount text 3.02e7, 5.5 x, web 4.67e7.
  - s3_jackscrew_section.py: `_u_union` in the plan_pieces branch.
  - checks_s3.py: loadcell_mount NOTE literal, web 4.67e7 (56 long).
- **S6 (s6_spec.yaml).**
  - anchor rows on anchor_block_length; carrier texts M4.
  - Web c merged into the set c deferred entry (owner S3 r14 section A-A).
  - Legs, clamps and box entry without cables; figure_note.
- **S1 mass report (s1_mass_report.py).** Carrier row source adds "56 long, L6d 3.1"; the mass is read from loadcell.carrier_mass.
- **Fixtures.**
  - step2l_fixtures.py: S2-9 builders removed. New builders: s2_11_fixed_spacer, s2_11_free_end, s2_11_leg, s2_11_hole, s2_11_seat_wall, s2_11_m3_wall, s2_11_end_wall, s2_10_notch, s2_10_hole.
  - manifest.yaml:
    - removed S2-9-Z, B1 to B6;
    - added S2-11-B5 to B11, S2-10-B4, B5;
    - re-counts: K7-B20 56 to 60, K8-B54 181 to 183, HDEP-B4 4 to 5, SCRIPT-B 16 to 15, S2-10-B3 1 to 2, N1-B 12 to 30 (and reason). Each cause is in the row desc.
  - fast.yaml: S2-9-Z, B1 removed.
  - s6_verd_issues.json: rewritten by write_s6_verd_issues. Issue identity is unchanged: K4 24, K8 178. Seven K8 inset_plan cover lines carry new sample counts for anchor_a, _b, _c, bracket_anchor_a, _b, _c and foot_plate_c (the 56 block); old copy in l7/s6_verd_issues_pre.json.

# 3 Moved reported values (MEASURED, l7/logs/compare.log, compare2.log; old = L3 wip records)

| Sketch | Value | Old | New |
|---|---|---|---|
| S1 | mass, load / start / capture_end | 195.11 kg | 195.29 kg |
| S1 | mass, park | 179.51 kg | 179.69 kg |
| S1 | CoM z_S, load / start / capture_end / park | 1190.2 / 1132.6 / 857.8 / 1247.0 | 1190.0 / 1132.5 / 857.9 / 1246.8 |
| S1 | tip force at CoM, load / start / capture_end / park | 489 / 514 / 678 / 429 N | 489 / 514 / 679 / 430 N |
| S1 | tip force at frame top, load-start-capture_end / park | 277 / 255 N | 278 / 256 N |
| S1 mass report | carriers row (3) | 0.948 kg | 1.137 kg |
| S1 | W | 82.51 kg | 82.51 kg (unchanged) |
| S2 | S2-9 measured | 14.143 mm | retired |
| S2 | S2-10 reason | "10.00 mm from the tray footprint" | "10.00 mm from the tray outline; rows in the tray band clear of the outline less the hole" |
| S2 | S2-11 reason | "F1 to F10 hold ..." | "F1 to F13 hold ...; carrier holes: seat wall 10.17, M3 wall 4.50, end wall 2.50 mm" |
| S3 | loadcell_mount (drawn) | web 3.50e7, in series 2.48e7 N mm/rad, 4.5 x | web 4.67e7 (56 long), in series 3.02e7 N mm/rad, 5.5 x |
| all | K2 | 596 leaves sourced, 84 expr agree | 608, 91 |

The `reported` blocks of S1, S2, S3 and S6 show 0 moves (104, 92, 104, 92 items). Artist and row counts moved with the drawn rows: S2 K9 134 to 131 rows; S3 K9 63 to 64; S3 K7 386 to 402 pair tests (MEASURED).

# 4 Runs (MEASURED; logs in _scratch/cutjig/open2/l7/logs)

| Run | Result | Wall |
|---|---|---|
| --controls --only, selection 1 (l7/sel.txt, 54 entries): K1 to K9, X1, RPT, HDEP, PLANCVX, SIDEHID, SIDEXT, RCV2, SUBNOTE, TXCL, TXL, TXA, LAT, KEYMARK, LPOSES, LWITH, YLAB, LEGEND, STUB, STUBE, H1, DEPS, SIBL, LINT, FAST, SEL, SPEC, NF, ALL (S1-FULL, S2-FULL, S3-FULL, S6-FULL smokes), S1-*, S2-*, S3-*, S6-* (incl. S6-VERD), BLOCK, DETT, SCRIPT, SYM, SYM-P, SYMOF, ZHULL, Q, LEG, PGAP, SUPS, SUPSP, TMP; 935 controls | Z 227 / 228, B 693 / 702, smoke 5 / 5; sibling lint 0 over 38228 pairs | 1241.8 s, 14394.2 control-s |
| re-run of the 10 mismatches after the re-counts and the s6_verd_issues rewrite (S6-VERD*, K7-B20, K8-B54, HDEP-B4, SCRIPT-B, S2-10-*, SIBL, LINT) | Z 4 / 4, B 20 / 21 (LINT-B3 open); sibling lint 0 over 281 | 144.2 s |
| --controls --only, selection 2 (l7/sel2.txt): N1, N1F, NARC, RINGI, K8AZ, K5ADM, K5REF, KRS, BODYAX, ARROWV, GROOVE, FACE, FPR, DRAW, PHC, PLC, POC, PREM, R7, RSN, SCALE, SLICE, WRAP, LAYOUT, CALL, H5, K4UNPL, M1C, M1PX, M1PXK, ACC, RUN, HALT, HELP, LIVE, CUTC (full-only); 131 controls, after the N1-B re-count | Z 49 / 49, B 82 / 82; sibling lint 0 over 326 | 606.8 s, 2727.7 control-s |
| K2 (10), X1 (8) inside selection 1 | 18 / 18 match | |
| --fast (244 controls), final | Z 118 / 118, B 122 / 122, smoke 4 / 4; sibling lint 0 over 809 | 171.4 s, 1483.5 control-s: wall inside 180, control-seconds over 1400 |
| --stale | 5 records, 0 key differences; deps 14 differences (S1, S2, S3, S6 specs and scripts since the r15 / r13 / r6 records, and S4 r7 reading s3_spec; pending acceptance, as at L3); X1 pass, 137 shared rows | 18 s |

First-pass mismatches in selection 1 and their causes:
- K7-B20, 60 against 56: anchor_a|frame_upper_a overlaps at the four poses, the 56 block against the turned member a. Measured by diffing the failing pairs on l7/red against live (k7_red.log, k7_live.log).
- K8-B54, 183 against 181, and HDEP-B4, 5 against 4: bracket_anchor_c is now drawn in S3 and heads both summaries.
- SCRIPT-B, 15 against 16: the S3 anchor_c label move.
- S2-10-B3, 2 against 1: the tray-band branch also fires on the planted box.
- S2-10-B4, 2 against 1: foot_bolt_c also falls inside the notch plant.
- S6-VERD, -B, -B2: the stale issue file; the sample counts in seven K8 lines moved.
- LINT-B3: the reason lacks "ends at frame_upper_c"; the lint names base_frame. The same mismatch occurs on the pre-L7 tree l7/red (lint_red.log), so L7 did not cause it. OPEN, item 5.5.

The --fast run before the N1-B re-count gave B 121 / 122, N1-B 30 against 12: the 56 blocks (inner face r 177) also stand within g_min of the planted r 145 struts.

S2-8 (SWE FIX 6): S2-8-Z 2.0 s, S2-8-B1 21.5 s, S2-8-B2 20.6 s in selection 1. In --fast: Z 1.9 s, B1 19.9 s. L3 measured Z 78.9 s and B1 94.5 s. The live S2-8 result is unchanged: 36 columns, same reason string (MEASURED). The family is under the 60 s bar.

Red first (new Bs, MEASURED):
- On l7/red, the pre-L7 tree with the new fixtures and manifest (red_l7.log): S2-11-B9 clean (reason lacks "flexure F11:"); B10, B11 error (KeyError liftmotor.standoff_thread_d, jackscrew.anchor_block_length); S2-10-B4, B5 error (KeyError tray.notch_c_x_jig, tray.hole_r_jig). S2-11-B5 to B8 fire there, because their branches date from L3.
- On l7/red3, the pre-L3 tree (red_l3.log): S2-11-B5 to B8 error (KeyError 'S2-11'; B8 KeyError loadcell.spacer_hole_d).

TMP (D:/Unleashed Robotics/_scratch/cutjig/tmp): 2 entries before (mpl, system-commandline-sentinel-files) and 2 after, same names (MEASURED).

# 5 Items to the Designer and Sean

1. **To the Designer: four keys applied ASSUMED so that F11 to F13 can run.** Values are read from L6d 1.1. Confirm or reset:
   - loadcell.carrier_bolt_d 4;
   - carrier_bolt_drill [3.3, 13];
   - carrier_wall_min [8.0, 4.5, 2.5] (seat: the accepted flank wall 21 - 13; M3 wall; end wall);
   - liftmotor.standoff_thread_d 3.

   F12 (4.50 against 4.5) and F13 (2.50 against 2.5) run at zero margin by construction (MEASURED). The minimums equal the L6d walls. Proposed minimums: 4.0 (1d, M4) for F12 and 2.0 for F13. At those values F12 and F13 carry 0.50 margin each (DERIVED).
2. **To the Designer: an anchor-block mass row.** Proposed: +0.048 kg each, 0.144 kg for three (L6d 3.3, DERIVED). It sits in no report: the S1 mass report omits anchor blocks, and loadcell.fixed_mass_total (4.34 kg) excludes it.
3. **To the Designer: L6d 3.2, web c in S3.** The web is partly visible below block c, so S3 draws it beyond (Correction 3).
4. **To the Designer: S3 anchor_c label convention.** The label is two lines on the cover face, keyed on anchor_block_length (Correction 5). The S1 anchor_b key mark moved below-left of the block, to x 128, z_S 1012.
5. **To Sean and the Software Engineer: LINT-B3.** The lint reports "ends at base_frame". The row expects "ends at frame_upper_c". The mismatch is identical on the pre-L7 tree, so L7 did not cause it. The row needs its reason re-based. L7 left it untouched.
6. **To Sean: --fast control-seconds 1483.5 against 1400 (wall 171.4 s inside 180).** S2-8 left the over-60 list. The remaining controls over 60 s are S1-FULL 78.5, S6-VERD 71.4, S6-VERD-B 70.3 and S6-FULL 70.2 s (MEASURED). This is the L3 NOTE 3 class.
7. **To Sean: s6_verd_issues.json was rewritten.** Issue identity is unchanged (K4 24, K8 178); seven K8 lines carry new sample counts. Its docstring asks for a signed K content change. The sign goes with the M2-L acceptance.
8. **To Sean, manufacturability (Design Note 50 addendum).** Drawing and check changes at L7 add no part.

   Per anchor, from the L6d pick, against the accepted 42 block:
   - block and cover 14 longer (56 x 42) from longer stock;
   - +1 flank setup;
   - +4 blind M4 tapped holes (3.3 drill x 13, thread 10);
   - carrier web and pad 14 longer, with 4 plain 4.5 through holes.

   Against the L2d design:
   - 4 counterbores removed per carrier;
   - screws M6 x 20 to M4 x 20, count unchanged.

   For three anchors (DERIVED): +3 setups and +12 tapped holes against the accepted block; -12 counterbores against L2d; 12 carrier screws.

# 6 Gameplan lines to change

These supersede step2_engineer_loadcell_rev.md section 6 items 1, 2 and 3, and step2_designer_loadcell_m2l.md section 5 item 1.

1. Design Notes, 48 addendum (line 1090): the K 0.7 credit value. Supersedes step2_engineer_loadcell_rev.md item 1.

Old:
```
the K 0.7 credit with cells (3.7e7 N mm/rad on an ASSUMED cell section) is an S3 NOTE
```
New:
```
the K 0.7 credit with cells (3.02e7 N mm/rad in series: carrier web 4.67e7 at 56 long and 10 thick, cell torsion 9.6e7 on an ASSUMED section, seat clamp 7.74e8; 5.5 x the requirement; loadcell.mount_stiffness_est, Designer 2.L L6d 1) is an S3 NOTE
```

2. Design Notes, 48 addendum (line 1090): fixed mass. Supersedes step2_engineer_loadcell_rev.md item 2.

Old:
```
fixed mass about 4.0 kg.
```
New:
```
fixed mass 4.34 kg (carriers 0.379 each at the 56 web, transmitter box 0.25 ASSUMED; Designer 2.L L6d 3.1; S1 mass report r16 carriers 1.137); the 56 anchor blocks add 0.048 kg each outside this total.
```

3. Design Notes, 48 addendum (line 1090), D3: the cable route. Supersedes step2_engineer_loadcell_rev.md item 3.

Old:
```
cables down each column flank and along the plate edge
```
New:
```
cables by text route (Design Note 50 (b)): from each cell's outer end down the column to the box, routed and tied by the user, base-frame rail upper outer T-slot available; not drawn, stated in the S2 cable note
```

4. Design Notes, 48 addendum (line 1090): carrier joint. Supersedes step2_designer_loadcell_m2l.md item 1.

Old:
```
stub arm replaced by a steel carrier bolted to the block flank (4 x M6);
```
New:
```
stub arm replaced by a steel carrier bolted to the block flank (4 x M4 x 20 DIN 7984 at s 205 +- 23.5, heads on the web face, tapped 8 into the anchor block, lengthened to 56 radial x 42; Designer 2.L L6d, Design Note 50 addendum);
```
