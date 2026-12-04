## Corrections to the brief

1. **Cable route keys.** L2d section 5 gives one key `cable_route` as a map {b, a, c}. The overlay carries three list keys, loadcell.cable_route_a, _b, _c, each [[x, y, z_A], ...] (DERIVED). The S2 rows, S2-9, S2-11 F9 and the S2 note read them by index. K2 has no map leaf form. Item 5.2.
2. **spacer_hole_d is a new key.** S2-11 F8 needs the spacer hole radius. L2d section 3 gives r 3.3 in text only. The overlay carries loadcell.spacer_hole_d 6.6 mm (ASSUMED, M6 medium clearance). Item 5.1.
3. **web_s stays a list without expr.** L2d gives web_s as DERIVED with expr ["jackscrew.pitch_radius - 21", "jackscrew.pitch_radius + 21"]. K2's expr lint evaluates scalar exprs only. web_s carries status DERIVED with the two expressions in its source; the value [184, 226] is unchanged.
4. **HDEP_DZ reverted.** The brief (E, FIX 4) asks for HDEP-B3 under HDEP_DZ 1e9, or a revert. With clause (iv), S3 r14 at HDEP_DZ 1e9 draws the same pieces with the same hidden states as at 2.0, with 0 HDEP issues; S6 r7 likewise (MEASURED, l3/logs/probe_s3.log, probe_s6dz.log). The B has no live plant. sketch_common.depth_split is back to HDEP_NZ 5 samples per piece; HDEP-B3 is not registered.
5. **S2 F1 closes by a figure-note part key.** The brief (B) asks for a box label and a cell key mark. Each leader placement fails K4 at load (MEASURED, eight S2 builds, l3/logs/run_s2.log, run2_s2.log, k4s2_*.log):
   - key mark '2' on loadcell_b: the cell is wholly under the box tie ring (K4 (g) wants "under box tie ring" in a one-character mark), and its leader end sits 0.00 from seat b (K4 p);
   - the mark on loadcell_seat_b, loadcell_seat_leg_b, loadcell_foot_b or bracket_anchor_b: unplaceable (644 to 1610 candidates), the drawn leader 0.16 to 0.66 from seat, leg, foot bolt or cable b;
   - the box label (text or key mark '1', either column): its leader passes 0.12 to 0.94 from the cable a and b rise vertices at the east face and runs 33.0 inside the plate-edge band (K4 n2, n3, p);
   - label_budget 4096 on both makes descent_stop_c and the box unplaceable.
   The S2 figure carries a part key line instead (s2_plan._loadcell_key): the box by its corners from loadcell.box_xy, the sets by s range and flank. M1 F1 admits "a part-list key the figure carries". Item 5.4.
6. **Topologist FIX 1 dry run, S3 web c.** The Topologist marks the web "drawable dashed after FIX 1". In the S3 section (iv) reads it hidden over its whole extent, and a section omits hidden lines (S3 convention (3)). The not_drawn entry stays, with the owner text restated. Item 5.5.
7. **Cables in the sections.** Cables a and c cross the S3 plane in the y -304 rail outer T-slot (u -299.24; z_A -12 for a, -18 for c; DERIVED from the routes). S3 lists them as a deferred entry (cut circle form, as the seat clamp bolts c). In S6 the crossing is below Axes 2 (base parts entry).
8. **S1 S2 S3 S6 change-list wording (M1 S2 NOTE).** The L1 "coupling sleeve square" claim in S2 refers to the S2-9 code only. The S2-9 route branch keeps it (plan-only square of liftmotor.coupling_sleeve_side, not drawn in S2).
9. **S3 summary PNG size (M1 S3 NOTE).** L1 s3_jackscrew_section_r14.png measured 4064 x 5850 (MEASURED, l3/exp/s3_l1.png). The L3 r14 PNG is 4064 x 5903 (MEASURED); the loop note is three lines.
10. **S2-9 B plants.** The route plants change the point count of a route, so a fixture that plants a route also rebuilds that cable row's strips and z band over the planted indices (step2l_fixtures._route_ctx); the drawing stays faithful.
11. **S2-8 and the cable rows.** A cable row's one z band spans its whole route (z_A -14.5 to 931). S2-8-Z read cable a's slot strip at y -296.74 against cell c's fixed-end column: 0.56 mm2 at all three readings (MEASURED, l3/logs/dry1.log). S2-8, S2-9 and S2-11 F10 now read a cable row segment by segment (checks_s2._lc_cable_segs). K7 has no area on line rows.

## 1 Findings (closed or open, one line each)

- A Designer L2d section 5 keys: closed. web_t [23, 33], carrier bolts DIN 7984 in counterbores, end bolts ISO 4762 both ends, carrier_mass 0.316, box_mass 0.25, fixed_mass_total 4.15, cable_s 324 (expr), cable_d 5, cable_bend_r 15, cable_relief 5, cable_face [306.5, 25], cable routes, cable_off_footprint 22.5, flex_gap_min 2.0, mount_stiffness_est 24800000 (values and status tags as L2d section 5).
- A S3 NOTE and figure text: closed. Record NOTE "in series 2.48e+07 N mm/rad (loadcell.mount_stiffness_est), 4.5 x the requirement"; figure "estimate of 2.5e7"; K 0.7 stands (S3-2 5.83 against SF 3, MEASURED).
- A cables as polylines in S2 with off-footprint lengths in the note: closed. Three line rows loadcell_cable_a, _b, _c, green; note "a 2024 long, 67 of it off the plate edge (edge out by up to 5.0); b 1449 long, on the plate; c 1295 long, 1020 of it off the plate edge (edge out by up to 22.5)" (DERIVED from the route keys by s2_plan._cable_note).
- B S2 F1 (box and sets named): closed by a figure-note part key (Correction 5); open to M1 for acceptance.
- B S3 F1 (= Topologist FIX 1): closed. Clause (iv) in sketch_common; S3 r14 HDEP 0 issues.
- B S3 F2 (loop text): closed. s3_jackscrew_section.axial_loop_note builds the text from s3_spec chains c and section_figure.loop_names; KeyError on a chain row without a name.
- B NOTE S2 coupling-sleeve wording: closed (Correction 8).
- B NOTE S3 PNG size: closed (Correction 9).
- B NOTE S6 scope: closed. S6 figure note opens "Not drawn in the sections:".
- B NOTE S1 width: closed. S1 figure note one clause per line; S1 PNG widths 1968 to 2423 px against 5839 to 6160 at L1 (MEASURED).
- C Loftsman FIX 1 (free-end head vs web): closed by A; S2-8 least free 1.50, fixed 2.00 over 36 columns (MEASURED).
- C Loftsman FIX 2 (routes a, c through column c; c drop off the plate): closed by A; S2-9 route branch least 14.14 mm to rows, 70.74 mm to the coupling square, every pose (MEASURED).
- C Loftsman FIX 3 (3.54e7): superseded by 2.48e7 (A).
- D Topologist FIX 1 (closed-outline occluder): closed. HDEP-B4 fires 4 (red on pre-L3 code: error, flag absent).
- D Topologist FIX 2 (K8 senses): closed. S2 azimuth on loadcell_k and bracket_anchor_k (6), S1 sets a, b stack (8), S3 set c stack (3); K8-B132 and K8-B133 red first.
- D Topologist FIX 3 (flexure gate): closed. S2-11 F1 to F10; Z clean, B1 to B4 red first.
- E SWE FIX 1 (S2-8 readings, B2, hoist): closed. Three |t| readings 39.5, 47, 54.5; S2-8-B2 web_t [23, 45] fires 12; rows read once per end.
- E SWE FIX 2 (S2-9 route): closed. Drop, head, first-drop, footprint and route branches, each with a B (B1 to B6).
- E SWE FIX 3 (S2-10-B2, B3): closed. Full tier only.
- E SWE FIX 4 (HDEP-B3): closed by the revert (Correction 4).

## 2 Per-sketch results and change list

Results (wip records; S6 against the dry-run accept folder l3/acc: new S1 r16, S2 r16, S3 r14 records, accepted S4 r7, S1 mass report r16; MEASURED):

| Sketch | Checks | Open |
|---|---|---|
| S1 r16 (+ mass report r16) | 20 / 20 | none |
| S2 r16 | 23 / 23 (S2-11 new) | none |
| S3 r14 | 16 / 16 | none |
| S6 r7 | 28 / 28 | none |

Overlay (proposed_params.yaml, loadcell.*): the L2d section 5 rows (Corrections 1 to 3 for the form), plus spacer_hole_d. K2: 596 leaves sourced, 84 expr leaves agree within 0.05 (MEASURED).

S1 r16:
- s1_spec.yaml: carrier web text 12 thick at |t| 23 to 35 to 10 thick at |t| 23 to 33; carrier bolt texts DIN 7984 low-head in counterbores; free-end bolts ISO 4762; K8 senses on sets a, b (bracket_anchor below nut, foot above cell, cell above seat, leg below seat; 8); not_drawn box entry names the three cable rows and reads "drawn in S2".
- s1_side_poses.py: figure note one clause per line (split at "; " and ". ").
- s1_mass_report.py: transmitter box row (0.25 kg at the box centre, z_S 97.0); carrier row source cites L2d 4.2.

S2 r16:
- s2_spec.yaml: rows loadcell_cable_a, _b, _c (kind line, plan strips per non-vertical route segment, half-width cable_d / 2); S2-9 config (touch list, allow_edge -y); S2-11 config; azimuth senses on loadcell_k and bracket_anchor_k (the D1 A sign written in the expression); web, carrier-bolt, end-bolt and box texts; cable not_drawn entry removed; part_list cable row names the three rows; figure-note cable clause removed; loadcell_b and loadcell_box labels null with the K4 cause in the comment.
- s2_plan.py: cable style (green outline, base band); hidden-line legend "anchor blocks and webs, load cells"; part key note (box corners, set s range and flank); cable note (length, off-plate length and largest edge excursion per cable, allowance); R3 key-mark notes hook.
- checks_s2.py: S2-8 three |t| readings, rows read once per end; S2-9 drop, head, first-drop, footprint and route branches over loadcell.cable_route_*; S2-11 F1 to F10; cable rows by segment (_lc_cable_segs).

S3 r14:
- s3_spec.yaml: web, carrier-bolt, end-bolt texts; loadcell_mount item and figure note at 2.48e7 / 2.5e7; K8 senses on set c (3, axes section); section_figure.loop_names and loop_break; not_drawn: web c owner text (clause (iv)), the box entry alone, new deferred entry for cables a and c, figure note to match; screw_b label_budget 4096 (at 64 the placer chose unjudged and K4 n2 / q failed on the inset leader, MEASURED).
- s3_jackscrew_section.py: axial_loop_note from chains c.
- checks_s3.py: loadcell_mount NOTE reads loadcell.mount_stiffness_est.
- sketch_common.py: depth clause (iv) (exact_outlines, depth_outlines, _depth_hidden), flags HDEP_OUTLINE_SPLIT and HDEP_OUTLINE_CHECK; HDEP_DZ reverted.

S6 r7:
- s6_spec.yaml: web, carrier-bolt, end-bolt texts; figure note "Not drawn in the sections:"; web c owner text; legs, clamps, box entry reason (cables below Axes 2).

Fixtures:
- step2l_fixtures.py: 14 new builders (s2_8_free, s2_9_edge, s2_9_column, s2_9_head, s2_9_first, s2_10_edge, s2_10_tray, s2_11_gap, _foot, _shelf, _cable, k8_flank, k8_stack, hdep_b4); helpers _route_pt, _route, _route_ctx, _s3_fresh; s2_9_route re-planted.
- manifest.yaml: 15 new rows (S2-8-B2, S2-9-B3 to B6, S2-10-B2, B3, S2-11-Z, B1 to B4, K8-B132, K8-B133, HDEP-B4); S2-9-B2 re-planted; S2-8-B1 re-counted 3 to 9; K8-B77, K8-B78 re-counted 9 to 7; K8-B54 re-counted 182 to 181, reason split into contiguous substrings (the mirrored loadcell_c depth issue heads the summary).
- fast.yaml: S2-11-Z, S2-11-B4.
- record_tree: s1_checks_r16, s2_checks_r16, s3_checks_r14 refreshed from the L3 wip records.
- s6_verd_issues.json: rewritten (write_s6_verd_issues); 7 K8 inset cover texts swapped for the 10-thick web sample counts (K4 24, K8 409 entries).

## 3 Moved reported values (L1 wip to L3 wip, MEASURED by l3/scripts/compare.py)

| Sketch | Item | Old | New |
|---|---|---|---|
| S1 | mass, load / start / capture_end | 194.94 kg | 195.11 kg |
| S1 | mass, park | 179.34 kg | 179.51 kg |
| S1 | CoM z_S load / start / capture_end / park | 1191.5 / 1133.9 / 858.8 / 1248.5 | 1190.2 / 1132.6 / 857.8 / 1247.0 |
| S1 | tip force at the CoM, load / start / capture_end / park | 488 / 513 / 677 / 428 N | 489 / 514 / 678 / 429 N |
| S1 | tip force at the frame top | 277 N (255 park) | 277 N (255 park); 277.18 to 277.42 unrounded |
| S1 | mass rows | carriers x3 1.032 kg | carriers x3 0.948 kg; transmitter box 0.25 kg new; fixed load-cell rows 4.150 kg |
| S2 | S2-9 measured | 82.219 (2 mm stub, least to motor, coupling, anchor) | 14.143 (route polylines, least to rows, every pose) |
| S2 | S2-11 measured | none | 2.0 (flex box least) |
| S2 | S2-8 summary | 12 columns, least 2.00 | 36 columns, least fixed 2.00, free 1.50 |
| S3 | loadcell_mount NOTE | carrier web 6.05e7; in series 3.53e7 N mm/rad, 6.4 x | carrier web 3.50e7 (10 thick); in series 2.48e+07 N mm/rad (loadcell.mount_stiffness_est), 4.5 x |
| S6 | reported | 92 items | 0 moved |

W stays 82.51 kg (DERIVED); every load-cell part is fixed mass. S3-1 25.84, S3-2 5.83 and the S6 measures are unchanged.

## 4 Runs (MEASURED; logs in _scratch/cutjig/open2/l3/logs)

| Run | Result | Wall |
|---|---|---|
| Per-sketch, S1 r16, S2 r16, S3 r14 (wip) | 20 / 20, 23 / 23, 16 / 16 | |
| S6 r7, --docs-dir l3/acc | 28 / 28 | |
| --controls --only, 76 families (K1 to K9, X1, S1-*, S2-* incl. full-only S2-10, S3-*, S6-* incl. S6-VERD, HDEP and the harness families); 886 controls | Z clean 205 / 205; B fired 678 / 681 first pass; sibling lint 0 over 38340 pairs | 1428.6 s, 16509.6 control-s |
| re-run K8-B77, K8-B78 (re-counted) | 2 / 2 match | 48.0 s |
| re-run K8-B54 (reason) | 1 / 1 match; selection total B 681 / 681 | 36.4 s |
| K2 (10 controls), X1 (8 controls), inside the selection | all match | |
| --fast (246 controls) | Z 119 / 119, B 123 / 123, smoke 4 / 4; sibling lint 0 over 805 pairs | 193.4 s, 1677.8 control-s: over budget (180 s, 1400) |
| --stale | 5 records, 0 key differences; deps 14 differences (S1, S2, S3, S6 specs and scripts since the r15 / r13 / r7 / r6 records, pending acceptance); X1 pass, 137 shared rows | 21 s |

Red first (new Bs on the pre-L3 tree l3/red, MEASURED, red_l3.log): HDEP-B4 error (no HDEP_OUTLINE_SPLIT); S2-8-B2 reason mismatch (old message); S2-9-B3 to B6, S2-11-Z, B1 to B4 error (KeyError, no config) or clean; K8-B132, K8-B133 clean. S2-10-B2, B3 on the pre-L1 tree l3/red1: error (KeyError 'S2-10', red_l1.log).

Open: --fast over budget. Cause: S2-8 now reads 36 columns at three |t| readings; S2-8-B1 94.5 s, S2-8-Z 78.9 s, with S2-FULL 117.8, S1-FULL 80.5, S6-FULL 79.9, S6-VERD 78.1, S6-VERD-B 76.7 (each over 60 s). Fix candidates: move S2-8-B1 to the full tier, or cache the S2 build across S2-8 controls. Item 5.9.

TMP (D:/Unleashed Robotics/_scratch/cutjig/tmp): 2 entries before (mpl, system-commandline-sentinel-files), 2 after, same names (MEASURED); temp_left 0 in every control record.

## 5 Items to the Designer and Sean

1. **spacer_hole_d (Designer).** New key loadcell.spacer_hole_d, proposed 6.6 mm (M6 medium clearance, ISO 273; L2d F8 gives r 3.3 in text). ASSUMED. S2-11 F8 reads it.
2. **cable_route form (Designer).** Three keys cable_route_a, _b, _c (Correction 1), values as L2d section 2. Confirm the names; the S2 rows index them.
3. **S2-9 touch list (Designer).** The route branch excludes the rows a cable is tied to or lies on: the three cable rows, the own column (frame_upper_l), own foot plate, base plate, base frame (T-slot) and loadcell_box (east face); the own cell for segment 0 only. Proposed as written in s2_spec S2-9; confirm.
4. **S2 part key (Designer, M1).** The box and the load-cell sets are named by a figure-note part key; every leader form fails K4 at load (Correction 5). Accept the key, or name a row for a leader and the K4 relief.
5. **S3 web c (Designer, Topologist).** With (iv) the web is hidden over its whole extent in the S3 section; it stays omitted as hidden detail (Correction 6). A dashed web needs a section convention change.
6. **S3 cables a and c (Engineer harness item).** Cut square to their axis in the rail T-slot; deferred with the seat clamp bolts c (cut circle form).
7. **Tray (Designer, from L2d 4).** The 560 x 520 tray rectangle overlaps foot plates a, b (x +-282.3) and columns a, b (x +-278.3). S2-10 reads the tray footprint at the box only; the tray cut-outs round the columns are open with the Designer.
8. **Cable a, c off-plate length (Sean).** Cable c runs 1020 of its 1295 with its edge past the y -304 edge, cable a 67 of 2024 (DERIVED, S2 note). Both inside the L2d allowance 22.5 (largest 22.5 at the c exit, 5.0 on the drops and wraps).
9. **Fast tier budget (Sean).** --fast 193.4 s / 1677.8 control-s against 180 / 1400 (MEASURED). Move S2-8-B1 to the full tier (fast drops to about 1583 control-s, DERIVED) or accept a raised budget; decision with Sean.

## 6 Gameplan lines to change

These supersede step2_engineer_loadcell.md section 6 item 1, step2_loftsman_lcross.md "Gameplan lines to change" item 1, and step2_designer_loadcell_fixes.md section 6 items 1 and 2. step2_engineer_loadcell.md section 6 item 2 (Bracket arms row) stands.

1. Design Notes, 48 addendum (line 1083): the K 0.7 credit value.

Old:
```
the K 0.7 credit with cells (3.7e7 N mm/rad on an ASSUMED cell section) is an S3 NOTE
```
New:
```
the K 0.7 credit with cells (2.48e7 N mm/rad in series: carrier web 3.50e7 at 10 thick, cell torsion 9.6e7 on an ASSUMED section, seat clamp 7.74e8; 4.5 x the requirement; loadcell.mount_stiffness_est, Designer 2.L L2d 1) is an S3 NOTE
```

2. Design Notes, 48 addendum (line 1083): fixed mass.

Old:
```
fixed mass about 4.0 kg.
```
New:
```
fixed mass 4.15 kg (carriers 0.316 each at the 10 web, transmitter box 0.25 ASSUMED; Designer 2.L L2d 4; S1 mass report r16 rows sum 4.150).
```

3. Design Notes, 48 addendum (line 1083), D3: the cable route.

Old:
```
cables down each column flank and along the plate edge
```
New:
```
cables by route points (loadcell.cable_route_a, _b, _c; Designer 2.L L2d 2): out of each cell's fixed end, down at s 324, down the column outer face; b on the plate top to the box, a and c in the y -304 rail outer T-slot, rising over the plate edge to the box east face; c up to 22.5 outside the 608 footprint at its exit; drawn in S2, gated by S2-9
```
