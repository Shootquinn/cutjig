# Step 2, block 2.R, R4: The Engineer's revision of the wip redraw (S1 r15, S2 r15, S3 r13, S4 r7, S6 r6)

## Corrections to the brief

1. **(C) "withdrawn at the non-park poses".** Load is a parked pose: tip_z is park_tip and the ring is held. Under option (b) the pin is engaged at load and park and withdrawn at start and capture_end only. The dry run failed on the K7 one-figure premise, so the pin stays engaged at every pose (item C below).
2. **(E) "descent arm b over the head" (S1 M1 r15 F1).** The arm drawn over the head at load is descent_arm_c: pad c at theta 296, x 30 to 111, z 1025.64 to 1045.64 (MEASURED, r4 dbg_head). Arm c, post c, pad c and the camera are in side_hidden_rows with arm b.
3. **SWE FIX 2 code.** I removed the call sites: the stand-in admission in the K5 helper, and the strut_px_issues and node_issues calls in K8. The functions stand_in_issue, node_issues, strut_px_issues, stand_in_x, stand_in_class and the flag STAND_IN_CENTRELINE are still in sketch_common.py.
   - stand_in_x and stand_in_class are still called by the converse (l.10858) and by the not_drawn class rule (l.11190, l.11290). They return None on rows with no stand_in field, and S6-12 refuses that field on all six strut rows.
   - Deleting them means editing those three functions. That is a cleanup item for the R4 re-check (item 5.9). No retired control reaches them.
4. **(F) dry runs.** My first label dry runs (lab_ring1, lab_ring2, lab_stab2, lab_stab3) built the K4 context without script_paths. That skipped the text rules (i1 to i4) and reported K4 pass for S1 ring {x -60, dz 0} and stabilizer_ring {x -120, dz -158}.
   - The full S1 run then failed both points on i3 and i4: ring text over the hanger_90_30 and 90_150 lines; stabilizer text crossed by a liftmotor_a line. S1 K4 went to 36 issues (MEASURED, fin1_s1.log).
   - The dry-run tool now sets script_paths, and every dry run after that has the text rules on. Both points are reverted (item F).
5. **S6_VERDICTS K7.** The S6-VERD verdict table had K7 "fail". That fail came from the fixture's r 262 ring disk.
   - With the inset ring drawn as s6_ring_gear.py draws it, fixture K7 passes: all 51 recorded K7 issues are gone (MEASURED, s6verd_diff.log). s6_ring_gear r6 K7 passes too.
   - The table now reads K7 "pass", and the identity record holds K7 0. This is wider than the one 46.582 line that ruling (C) names.
   - Every S6-VERD plant that makes the fixture K7 fail now also carries "K7: fail against pass". Ten S6-VERD rows were re-counted by +1, and VERDF-B by +2 (section 4).
6. **SIDEHID on fixture drawings.** At selection A the new K8 SIDEHID check fired on the builders' S1 drawing, which has no renderer: K8-Z5, K8-B15, B16, B17, B24, B28 and SIDEHID-B were off (MEASURED, selA.log).
   - side_hidden_issues now runs on a drawing of record only (ctx.script_paths set), the same premise as the text rules (i). The SIDEHID fixture passes the s1_side_poses script path.
   - The six K8 rows match after the change (MEASURED, selB.log).

## 1 FIX table

| Raiser | FIX | Dry run | Change | Control | Status |
|---|---|---|---|---|---|
| Loftsman | LF2RX-1 | hand.py values reproduced by the re-run: com_height load 1196.2, start 1137.4, capture_end 856.5, park 1254.9; tip at CoM 476 / 501 / 665 / 417 N (MEASURED, mass_r15b.log; Loftsman hand 1196.17 / 1137.37 / 856.52 / 1254.89, DERIVED) | s1_mass_report.py: zh = mid(hanger_90_30); top node at ring z_min - hanger.node_block_height / 2, row "hanger top-node blocks and clevis cheeks"; foot_plate_c fallback mid(foot_plate_a) | none (reported values; S1 RPT) | closed; Loftsman confirms |
| Loftsman | LF2RX-2 | 1987.40 - 12 - 10 = 1965.40; x 3 = 5896.20 <= 6000 (DERIVED) | checks_s6 s6_members_stock: each column top_tie_z - base.plate_thickness - frame_upper.foot_plate_thickness; total 3 x that; basis names the foot-plate key | none (reported) | closed; S6 reports 1965.40 each (MEASURED) |
| Loftsman | LF2RX-3 (referral, A.4 (B)) | text only | S1 strut neighbour sources x6 and shape texts x6; S6 neighbour sources x6, shape texts x6, verdict line l.128: "designed struts meet at a shared node (M16 joint heads, nuts and cheeks not drawn in 2.R, carried to STOP M2-R)"; S1 shape "projected tube band, dashed by depth (SIDEHID)"; S6 shape "drawn in the plan inset; section_full form deferred" | none | closed; Loftsman confirms |
| Loftsman | LF2RX-4 (referral, A.4 (B)) | text only | s6_spec node_block_30 / 150 / 270 shape: "block to the carrier apex 9.70 (Designer 2.R R1d 3)" | none | closed |
| Topologist | FIX 1 (A.4 (H)) | split vertices (s 195 to 274, t -40 to -60) and (s 195 to 225, t -60 to -80) (DECLARED keys); PLANCVX on S1, S2, S6: 0 non-convex pieces (MEASURED); K7, K8 green in S1, S2, S6 (MEASURED) | park_pin_lug plan_poly as two convex rectangles (leg, foot) in s1, s2, s6 specs; S2 and S6 projection rectangle; new lint sketch_common.plan_convex_issues in K2 (PLAN_CONVEX_LINT) | PLANCVX-Z (clean), PLANCVX-B (filed 6-vertex L, planted 1, reason "park_pin_lug plan piece 0 not convex at", "split it in the spec, PLANCVX"); red on pre-change code: error (no lint); live: both match (selA) | closed |
| Topologist | FIX 2 (A.4 (C)) | fixture inset ring as Annulus to r_base: ring\|park_pin line gone; all 51 K7 lines gone (MEASURED) | s6_fixtures draw_plan_row draws the ring annulus (RING_DISK False); S6_VERDICTS K7 pass; s6_verd_issues.json rewritten (K4 24, K5 0, K6 0, K7 0, K8 394, MEASURED) | RINGI-Z (clean), RINGI-B (RING_DISK True, planted 1, reason "swept capture_end..park/ring\|park_pin F", "state overlap"); red: error on pre-change fixtures; live: both match (selA) | closed (line removed); pin option (b) see item C |
| Topologist | FIX 3 (A.4 (B)) | descent.pad_theta [4, 176, 296] (MEASURED, overlay) | pad b, c texts in s2_spec and s6_spec read 4 and 296; S2 label text "descent stop pad r" x3 | none (S2-7 pass, 3 pads at 4 / 176 / 296, MEASURED) | closed; raiser confirms |
| SWE | FIX 1 (A.4 (A)) | live pass 0; B12 plant (clear -3) fires 1, window 3.00; B15 plant (lug + 5, clear 3) fires 1, window 2.00 (MEASURED, probe_pin.log) | s6_14_spec_issues: trip = lug_s_out + switch_withdrawn_clear against the drawn lug band; withdrawn-tip branch reads max(band[1], lug_s_out); messages name the keys | S6-14-B15 new (planted 1, reason "enable trip s", "+ park_pin.switch_withdrawn_clear 3) inside the drawn lug band"); red: pre-change code passes 0. B12 re-based (reason "... -3) inside the drawn lug band"); red: reason mismatch on pre-change code. The old B12 row still matches the live tree (its substrings are a subset). Live: B12 and B15 match (selA) | closed; SWE confirms |
| SWE | FIX 2 (A.4 (I)) | rows measured clean or erroring at sel9 / selX (SWE) | 14 rows retired to r4/retired/R4_retired.yaml: K5SI-Z, K5SI-B1 to B3, RST-B1, RST-B3, NODE-Z, NODE-B, NODE-PRE-Z, HDPX-Z, HDPX-B, B2, B3, HDPX-PRE-Z; call sites removed | retired | closed in part (functions remain, Correction 3) |
| SWE | FIX 3 (A.4 (I)) | hanger_90_30 axes [section_full, inset_plan]: fires 1 (MEASURED, selA) | _strut_issue section_full branch returns "strut in section_full has no tube section form" | S6-7-B7 new (planted 1, reason "hanger_90_30: strut in section_full has no tube section form"); red: pre-change code passes 0; live: match (selA) | closed |
| SWE | FIX 4 | live fires 1 (MEASURED) | HDEP-B planted 1, reason re-based | HDEP-B; old row on the live tree: 1 against planted 3, reason mismatch (red, MEASURED) | closed |
| SWE | FIX 5 | CALL-B1 2; CALL-B3 1 with callout_cutter_joint; STUB-B, B2 1 each (MEASURED) | _two_targets retargeted; rows re-based | old rows on the live tree: CALL-B1 2 against 3, CALL-B3 reason mismatch, STUB-B and B2 1 against 2 (red, MEASURED) | closed |
| SWE | FIX 6 | counts at selA (section 4) | RCV1-B 11, RSP-B3 128, K8-B54 176, K4-B26 5 (then re-counted at R4, section 4) | old rows red on the live tree: RCV1-B 11 against 6, RSP-B3 129 against 122, K8-B54 176 against 166, K4-B26 5 against 4 (MEASURED) | closed; added rows listed in section 4 |
| SWE | FIX 7 | K7-B13 1; K7-B20 52 (MEASURED) | K7-B13 reason "load/frame_upper_a\|foot_plate_a C"; K7-B20 planted 52 | old rows red: K7-B13 reason mismatch, K7-B20 52 against 35 (MEASURED) | closed |
| SWE | FIX 8 | BUDGET-B3 4; BUDGET-B5 fires 1 on the first free label with a text (MEASURED) | B3 planted 4. B5 fixture takes the first free_space label with a text, poses in figure order. At R4 the load record holds only ring and stabilizer_ring, both without a text, so B5 now fires at start/guide_b; reason re-based to "budget label flagged free, not at its free_space text". B4 not re-based | old rows red: B3 reason mismatch, B5 error (MEASURED); live: B3 and B5 match (selA, selC) | B3, B5 closed; B4 open (reads 3 against planted 10, waits for the label picks, item 5.4) |
| SWE | FIX 9 | premise filter: LWITH-Z 0, LPOSES-Z 0, LWITH-B 6 (MEASURED) | LWITH-Z, -B filtered to frame_upper_b, tie_post_b, descent_stop, descent_stop_post (word-bounded); LPOSES-Z to guide_b | LWITH, LPOSES families green (section 4) | closed |
| SWE | FIX 10 | selection run (section 4) | families listed in section 4 | | closed |
| SWE | NOTE 1 | none | B8, B9, B11 plants left as literals (not required for sign-off) | none | NOTE carried |
| M1 S1 r15 | F1 (A.4 (E)) | SIDEHID 0 issues at load, start, capture_end, park (MEASURED, probe_s1); with the renderer off at load: fires (MEASURED) | sketch_common SIDEHID block: depth split of each listed row against every occluding partner, dashed copy of the hidden part; s1_side_poses calls side_hidden_render after side_restack; s1_spec side_hidden_rows (6 struts, arms b and c, post c, pad c, camera); K8 calls side_hidden_issues | SIDEHID-Z (load, capture_end clean), SIDEHID-B (SIDE_HIDDEN False at load, planted 22, reason "edge sample(s) hidden drawn solid (side depth, SIDEHID", "behind descent_arm_b", "behind descent_arm_c"); red: error on pre-change code; live: both match (selC) | closed; M1 judges |
| M1 S1 r15 | F2 / rdraw 4.4 (A.4 (F)) | 5 ring points and 11 stabilizer points dry-run (item F); none passes K4 at every pose | none kept (both label_at reverted) | none | **returned** to the Designer (item 5.4) |
| M1 S2 r15 | F1 (A.4 (E)) | PHC on the live S2 fixture: 0; strips restyled black "--": 2 (MEASURED) | hanger_90_30, 90_150 plan_style phantom with phantom_reason; s2_plan and builders draw PHANTOM_STYLES in the legend brown; cover_issues exempts phantom rows with a reason; PHC colour lint | PHC-Z, PHC-B (planted 2, reason "phantom-style row drawn #000000", "not the legend phantom brown"); red: pre-change code clean 0; live: both match (selA) | closed; M1 judges |
| M1 S2 r15 | F2 (A.4 (F)) | screw_b: R2 position plus 6 label_at points, all unplaceable (item F) | none | none | **returned** to the Designer (item 5.4) |
| M1 S6 r6 | F1 / rdraw 4.2 (A.4 (D)) | struts 90_150 and 210_270 drawn in section_full as beyond tube bands: K5 5, K7 11, K8 6 (MEASURED, dry_s6b.log) | none; the struts stay in the plan inset; s6_spec not_drawn reason carries the measurement | none (no form to control) | **to Sean** as a STOP M2-R NOTE (item 5.1) |
| rdraw 4.3 | park pin option (b) (A.4 (C)) | pose-scoped withdrawn pin: K7 premise "park_pin: plan outline at start differs from load by 32.00 mm; one plan figure needs pose-invariant plan positions" (MEASURED, probe_ring) | reverted; pin engaged at every pose | none | kept engaged; measurement to Sean (item 5.2) |
| rdraw 4.1, 4.5, 4.6 | (A.4 (G)) | none | deferred not_drawn entries kept with cause | none | to Sean as NOTEs (item 5.3) |

## 2 Per-sketch results and change list

Tallies are from the wip records (MEASURED).

| Sketch | Record | Checks | Open check and cause |
|---|---|---|---|
| S1 | s1_checks_r15.json | 19 / 20 | K4: 10 issues. ring unplaceable at 4 poses (2792 candidates), stabilizer_ring unplaceable at load (2408), plus 5 leader-rule issues on the fallback routes. R2 had 14 (item F) |
| S2 | s2_checks_r15.json | 18 / 19 | K4: 3 issues, as R2. screw_b unplaceable (1408 candidates), the screw_b / descent_stop_b leader cross, leader 0.11 mm from a foot_bolt_b vertex (item F) |
| S3 | s3_checks_r13.json | 16 / 16 | none |
| S4 | s4_checks_r7.json | 14 / 14 | none |
| S6 | s6_checks_r6.json | 28 / 28 | none (docs-dir r4/acc, the dry-run accept folder) |

K2 and X1 pass in every sketch (X1: 121 shared rows, skipped 5; MEASURED). PNGs re-rendered: s1_pose_{load,start,capture_end,park}_r15, s2_plan_r15, s3_jackscrew_section_r13, s4_base_section_r7, s4_liner_section_r7, s6_ring_gear_r6.

**Change list (parts whose pixels changed since R2):**

- **S1.**
  - The six hanger struts, descent arms b and c, post c, pad c and the camera are drawn with their hidden runs dashed. The cut is by depth against the barrel, core, head, lift motors and screws (SIDEHID).
  - park_pin_lug is drawn as two pieces, leg and foot.
  - The ring and stabilizer_ring labels come from the placer's fallback route, as in R2.
  - Strut texts and neighbour sources changed text only (no pixels).
- **S2.**
  - hanger_90_30 and hanger_90_150 are drawn in the legend phantom brown, replacing black dashed.
  - park_pin_lug is drawn as two rectangles (the seam at t -60 shows).
  - The three pad labels read "descent stop pad r 200".
- **S3, S4.** No spec row changed. The harness changes leave the checks and the reported values as in R2 (MEASURED, repdiff: no difference).
- **S6.**
  - The inset park_pin_lug is drawn as two rectangles.
  - Members-stock and S6-14 texts changed in the summary only.
  - The script's inset ring was already the annulus, so the fixture change moves no S6 pixels.

## 3 Moved reported values

| Sketch | Item | Old (R2) | New (R4) | Tag |
|---|---|---|---|---|
| S1 | com_height load / start / capture_end / park (z_S) | 1194.8 / 1136.0 / 855.1 / 1253.4 | 1196.2 / 1137.4 / 856.5 / 1254.9 | MEASURED |
| S1 | tip force at the CoM, load / start / capture_end / park (N) | 477 / 501 / 666 / 417 | 476 / 501 / 665 / 417 | MEASURED |
| S1 | tip force at the frame top (N) | 272 / 272 / 272 / 249 | unchanged | MEASURED |
| S6 | s6_members_stock columns | a, b 1975.40 and c 1987.40 | a, b, c 1965.40 each, total 5896.20 | MEASURED |
| S6 | s6_members_stock basis | top_tie_z, plate_thickness, ... | adds frame_upper.foot_plate_thickness | MEASURED |
| S6 | S6-14 text | "enable trip s 284.00 against the lug band s 195.00 to 274.00, window 0" | "enable trip s 284.00 (park_pin.lug_s_out + park_pin.switch_withdrawn_clear) against the drawn lug band s 195.00 to 274.00, window 0" | MEASURED |

S1 mass 190.96 / 175.36 kg and W 82.51 kg do not move (MEASURED). S2, S3 and S4 reported values do not move (MEASURED).

## 4 Runs

Logs are in D:\Unleashed Robotics\_scratch\cutjig\open2\r4\logs\. All values MEASURED.

**Sketch runs (final, after the last harness edit).**

| Run | Result | Wall |
|---|---|---|
| check_sketch.py s1 --rev 15 (fin3_s1) | 19 / 20, K4 open | 469 s |
| check_sketch.py s2 --rev 15 (fin3_s2) | 18 / 19, K4 open | 486 s |
| check_sketch.py s3 --rev 13 (fin3_s3) | 16 / 16 | 121 s |
| check_sketch.py s4 --rev 7 (fin3_s4) | 14 / 14 | 69 s |
| check_sketch.py s6 --rev 6 --docs-dir r4/acc --wip-dir docs/sketches/wip (fin3_s6) | 28 / 28 | 159 s |
| s1_mass_report.py --rev 15 (mass_r15c) | exit 0, values in section 3 | |
| PNG mains (s1_side_poses 15, s2_plan 15, s3_jackscrew_section 13, s4_base_section 7, s6_ring_gear 6) | exit 0 each | |
| K2, X1 | pass in each sketch; X1 121 shared rows, skipped 5 | |
| check_sketch.py --stale | 5 records, 23 key differences; deps 5 records, 0 exempt, 18 differences; X1 pass | 18 s |

All --stale differences are against the accepted 1.5 records (s1 r14, s2 r14, s3 r12, s4 r6, s6 r5): 2.R keys (hanger.strut_od 48.3, stop_pad_count 3, carrier geometry, masses) and spec and script hashes. The wip revisions supersede those records at acceptance.

**Red-first.**

- redfirst.log: the 24 new and re-based rows on a red tree (live specs and fixtures with pre-R4 sketch_common, checks_s6, s1_side_poses, s2_plan, s6_fixtures and builders).
  - New Bs not firing as filed: PLANCVX-B, RINGI-B, SIDEHID-B error; S6-14-B15, S6-7-B7, PHC-B clean.
  - New Zs: PLANCVX-Z, RINGI-Z, SIDEHID-Z error; PHC-Z clean.
  - S6-14-B12 (new reason): reason mismatch.
- redfirst_old_rows.log: the pre-R4 rows of the re-based controls on the live tree. These are mismatches: HDEP-B, CALL-B1, CALL-B3, STUB-B, STUB-B2, RCV1-B, RSP-B3, K8-B54, K4-B26, K7-B13, K7-B20, BUDGET-B3, BUDGET-B5, RST-B2.
  - Old S6-14-B12, LWITH and LPOSES rows match the live tree. Their red is the Software Engineer's sel9.log, since the fix lives in the fixture.
- The selection A rows re-counted after it (S6-VERD-B, S6-VERD-B2, VERDF-B, RSP-B1, RSP-B3, HULL-B1, HULL-B2, RHN-B, RPK-B1, RPK-B2, SIDEHID-B) and FAST-B4 were mismatches on their old rows in the runs below.

**Controls selection (Design Note 44 D3; no full --controls run).**

- Families selected:
  - The K checks my changes reach: K2 (PLANCVX), K4, K5, K7, K8 (PHC, SIDEHID, removed calls), K9, with K4UNPL, K5ADM, K5REF, K8AZ.
  - X1, H1, SYM, SYM-P, SCALE, S2-6, S2-7, S3-1 to S3-3, S6-1 to S6-15, S6-VERD, CALL, STUB, STUBE, N1, N1F, NF, OWNCALL, RCV2, TXA, TXCL.
  - The new families: PHC, PLANCVX, RINGI, SIDEHID.
  - Every full_only family: DET, SCORE, BUDGET, CUTC, RHUB, S4-3, SCRIPT, SUBH, ONEB, SUBP, WFRAC, FREE, YLAB, LAT, LWITH, LPOSES, KEYMARK, BLOCK, DETT, HDEP, SUBNOTE, SIDEXT.
- The SWE FIX 10 families are included: HDPX and NODE are retired, plus STUB, N1, NF, OWNCALL.
- grep over fixtures/*.py and manifest reasons for hanger_, callout_hanger, gear_guard_1, park_pin, foot_plate_ and anchor_ gives 33 families, all inside the list above. The selection is in logs/selection.txt.

| Run | Controls | Result | Wall |
|---|---|---|---|
| selA (the selection) | 798 | Z 177 / 179, B 598 / 619, 23 mismatches | 1510 s |
| selB (K2, K7, K8, K7R, SIDEHID, S6-VERD, BUDGET, PLANCVX after the fixes) | 265 | Z 52 / 52, B 210 / 213, 3 mismatches | 857 s |
| selC (VERDF-B, SIDEHID-Z, SIDEHID-B, BUDGET-B5) | 4 | 4 / 4 | 274 s |
| FAST family | 6 | 5 / 6, then FAST-B4 re-based | 10 s |
| --controls --fast | 238 | Z 115 / 115, B 119 / 119, smoke 4 / 4, 0 mismatches; sibling_lint 0 | 177 s |

**The 23 selA mismatches and their disposition.**

| Rows | Cause | Change | Now |
|---|---|---|---|
| K8-Z5, K8-B15, B16, B17, B24, B28 | SIDEHID fired on the builders' fixture S1 drawing (Correction 6) | SIDEHID runs on a drawing of record only | match (selB) |
| K7R-Z, K7R-B1, B2, B3 | AttributeError: the K7R fixture context has no stack; my PLANCVX call in K2 read ctx.stack | call reads getattr(ctx, "stack", None) | match (selB) |
| S6-VERD-B 7 to 8, S6-VERD-B2 6 to 7, RSP-B1 5 to 6, RSP-B3 128 to 129, HULL-B1 10 to 11, HULL-B2 1 to 2, RHN-B 1 to 2, RPK-B1 19 to 20, RPK-B2 80 to 81 | S6_VERDICTS K7 pass: each plant's K7 fail adds "K7: fail against pass" | planted re-based | match (selB) |
| VERDF-B 12 to 14 | as above, plus the inset_plan K7 passing-Axes summary; "K6: new issue [section_full]" fell past the 6-issue summary | planted 14, reason ["K6: new issue [inset_plan]", "K6: new issue [detail_t]"] | match (selC) |
| SIDEHID-B | planted 1 (unset) against 22; the hanger substrings fell past the 6-issue summary | planted 22, reason re-based | match (selC) |
| BUDGET-B5 | StopIteration: no free label with a text at load | fixture scans poses; reason re-based | match (selC) |
| BUDGET-B4 | reads 3 against 10; SWE FIX 8 re-bases it after the label picks | none | **open** (item 5.4) |

**--fast.** The first --fast refused to run because fast.yaml listed the retired K5SI-Z and K5SI-B1. Both were removed from the fast list.

FAST-Z and FAST-B1 then fired. The cause: full_only listed the retired NODE and HDPX families, and the new families had no Z or B in the tier. The fix:
- NODE and HDPX are out of full_only.
- PHC, PLANCVX and RINGI Z and B are in the fast list.
- SIDEHID is full_only (two live S1 pose builds).
- FAST-B4 is re-counted from 45 to 43 (NODE and HDPX out, SIDEHID in).

**Remaining mismatch.** BUDGET-B4 (open, waits for the label picks).

**Moved planted counts, SWE FIX 6 rows.** All MEASURED.
- RCV1-B reads 11 and RST-B2 reads 6; both match.
- RSP-B3 moved 122 to 128 (SWE) and to 129 here (the K7 verdict line). Against the r2/pre tree, the live RSP-B3 issue list gains 3 issues and loses 82. The gains are the K7 verdict line plus pinion_c\|gear_guard_2 and iris_pinion_c\|gear_guard_2. The losses are the hanger, foot-bolt, foot-plate, descent and park-pin rows that the 2.R record carries and the plant no longer reports as new.
- K8-B54 at 176: it gains one wingnut issue and loses one wingnut and one gear_guard_1 issue against the r2/pre tree (iss/pre_*.json, live_*.json). The r2/pre tree is not the 166 baseline, so the full SWE-to-R4 row list for K8-B54 is not recoverable from a stored issue list.

**TMP** D:\Unleashed Robotics\_scratch\cutjig\tmp: 2 entries before (mpl, system-commandline-sentinel-files), 2 after.

**Processes.** I stopped three of my own runs by PID or task: a duplicate freecell run (PID 2864), the first S2 screw_b dry run (PID 12788, text rules off), and one shell waiting on stdin.

## 5 Items to Sean (NOTEs for STOP M2-R included)

1. **NOTE (A.4 (D)), S6 node-cut strut section form.** Struts 90_150 and 210_270 drawn in section_full as beyond tube bands (dry run, dryS6) give:
   - K5 5: "strut drawn as polygon, spec projection line".
   - K7 11: 90_30 and 330_270 untestable; back_cap\|hanger_210_270 undeclared overlap 510.163 mm2.
   - K8 6: HDEP "beyond piece partly behind a cut part", 47 of 1414 and 84 of 5729 samples; "beyond row reaches in front of the plane", x up to 19.46 and 2.65; projected_extent off by 9.24 and 0.13.
   - S6-7: 4 struts not drawn.
   - All values MEASURED, dry_s6b.log.
   - Cause: the section renderer has no cut-end form at the node and no depth split of a strut outline. The six struts stay in the plan inset, and the s6_spec not_drawn reason records this.
2. **NOTE (A.4 (C)), park pin option (b).** Withdrawn at start and capture_end (s 286 to 336) and engaged at load and park (s 254 to 304). K7 refuses the figure: "park_pin: plan outline at start differs from load by 32.00 mm; one plan figure needs pose-invariant plan positions" (MEASURED). The swept pairs cannot be tested on one plan figure, so the pin stays engaged at every pose. S6-14 reads the withdrawn tip from the keys: 12 outside the drawn lug, 2 into the block (MEASURED).
3. **NOTEs (A.4 (G)), not drawn in 2.R; deferred not_drawn entries kept with cause.**
   - M16 strut-joint heads, nuts and cheeks (rdraw 4.6).
   - Member c bolt bound (rdraw 4.5).
   - Guard-1 beyond rows behind sloped edges (rdraw 4.1).
4. **NOTE (A.4 (F)), labels returned to the Designer.** Every number below is MEASURED.
   - **S1 ring (all four poses).** 5 points dry-run.
     - Text-clear free cells at (x -70 to -10, dz +160 to +175 above the ring underside) are common to all four poses: 677 cells, box 246 x 16 px, 12 px clear. Each is unplaceable at every pose: 1396 candidates fail the leader rules.
     - Leader-clear points sit inside the strut field. {x -60, dz 0} puts the text over hanger_90_30 and hanger_90_150 (i3, i4).
   - **S1 stabilizer_ring.** 11 points dry-run. {x -130, dz -378} passes K4 at load, start and park. At capture_end it is unplaceable (1218 candidates), and its fallback leader runs through the core_750 text (i1). label_poses cannot scope it, because the row moves.
   - **S2 screw_b.** The R2 position and 6 label_at points are all unplaceable (726 to 1408 candidates). In the tally at {x 340, z 150}, 539 of 726 candidates fail "anchor on hidden ink (e1)" and 187 fail the leader rules. Screw b's visible ink is too small to land a leader from the right side.
   - Both reviewer fixes need a Designer convention: swap the right-column slots, or land the leader on the housing.
   - **Designer's sign.** These picks and the six labels moved in R2 go to STOP M2-R. BUDGET-B4 is re-based after the picks.
5. **NOTE (A.4 (B) raisers).** The Loftsman and the Topologist confirm the text corrections at the R4 re-check.
6. **NOTE, Loftsman N2.** Re-run S2 r15 tip_force_footprint after S1 r15 is accepted (S2 reads s1_mass_report_r14.json; gameplan l.387 order).
7. **NOTE, Topologist.** Add K8 side predicates: hood_23c sign +1; camera, gear_guard_2 (S6, S3), coupling_sleeve_c and foot_plate_c sign -1. TP2R-19: the S1 strut outline end clip is not a containing outline at the ends (end-disc half-extent R sqrt(1 - u_x^2)). Neither is applied in R4.
8. **NOTE, SWE NOTE 1.** S6-14 plants B8, B9 and B11 are literals sized against the live keys. A Designer change to stroke or to the block bounds can silence them.
9. **NOTE, SWE FIX 2 remainder.** The retired stand-in and strut depth functions are still in sketch_common.py (Correction 3). They are dead code for every valid spec.

None of these changes a design value or a ruled pick.

## 6 Gameplan lines to change

none
