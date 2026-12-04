## Corrections to the brief

1. **S2-8 cost in L3 section 4.** The --fast times S2-8-Z 78.9 s and S2-8-B1 94.5 s include the worker's share of the S2 build. On a cached live context `checks_s2.s2_8` alone takes 54.0 s (Z), 52.7 s (B1 plant) and 54.5 s (B2 plant) (MEASURED, l4s/logs/probe.log, prune.log). The live S2 build takes 18.1 s (MEASURED).
2. **Where the time goes.** cProfile of one S2-8 run: 83.1 of 84.4 s in `sc.min_distance` at checks_s2.py l.552, the reported `least` distance, against high-vertex row pieces. The overlap gate (l.551) is not the cost (MEASURED, l4s/logs/prof.log).

Probes: l4s/probe.py, prof.py, prune.py, touch2.py, tray.py; logs in D:/Unleashed Robotics/_scratch/cutjig/open2/l4s/logs. They read docs/sketches and write nothing there. No check_sketch.py run. TMP D:\Unleashed Robotics\_scratch\cutjig\tmp: 2 entries before (mpl, system-commandline-sentinel-files), 2 after, same names (MEASURED).

## 1 Items raised in step2_software_engineer_lcontrols.md

| Item | Status | Evidence |
|---|---|---|
| FIX 1 (a) three hole readings | CLOSED | S2-8 live: 36 columns, \|t\| 39.5 / 47 / 54.5, least fixed 2.00, free 1.50 (MEASURED). This matches the L2d head table (1.50 at \|t\| 39.5, DERIVED). |
| FIX 1 (b) S2-8-B2 free-end band | CLOSED | Manifest l.1335, planted 12. Dry run gives 12 issues = 3 screws x 2 s x 2 readings (\|t\| 39.5, 47); the head at \|t\| 54.5 clears web_t 45 (MEASURED). Reason "a free M6 at s 186, \|t\|" occurs once in the manifest (MEASURED). Red-first: reason mismatch on pre-L3 (6 issues, old message; red_l3.log). |
| FIX 1 (c) hoist | CLOSED as written | `_lc_rows_at` runs once per end (l.543). One call costs 0.004 s (MEASURED). The cost moved to the `least` loop: new FIX 6. |
| FIX 2 (a) drop | CLOSED | Branches: drop line (B1), head (B5), first drop (B6) and footprint (B3). Each B fires its planted count, and each was red-first (red_l3.log). |
| FIX 2 (b) route against rows | OPEN, new class | The route branch exists (B4 foot_plate_c; B2 coupling square and anchor). Its touch exemptions skip whole rows, so a cable inside a touch row reads green. FIX 5. |
| FIX 2 (b) route against the tray footprint | OPEN | S2-9 has no tray test. Plant: cable b plate run moved to x 250, inside the tray's x +-280. S2-9 passes, least 14.14 (MEASURED, tray.log). Against the 560 x 520 rectangle, plate-level legs a and b read -2.50 at the foot-plate drops (x 277.94) and c reads 30.50 (MEASURED). The rectangle is not the tray outline, and L3 item 5.7 leaves the column cut-outs open (tray.relief [72, 19] DECLARED in params.yaml, not modelled). The branch waits on the Designer's tray outline. |
| FIX 2 (c) motor, coupling, anchor | CLOSED | L2d puts the exit leg 68.93 (c) and 77.04 (a, b) from the motor (DERIVED), so the branch can be reached. S2-9-B2 was re-planted on the route (cable b turned inboard through the coupling square and anchor b), planted 25. |
| FIX 3 S2-10-B2, B3 | CLOSED | Manifest l.1340, 1341. Reasons unique. Red-first: error, KeyError 'S2-10' (red_l1.log). Both are absent from fast.yaml (full tier). |
| FIX 4 HDEP-B3 | CLOSED by the revert | sketch_common l.9024 to 9027: HDEP_NZ 5, HDEP_DZ gone. Clause (iv) at the old sampling gives 0 depth issues in S3 r14 and S6 r7 (l3/logs/probe_s3.log, probe_s6dz.log, MEASURED by the Engineer, read). The motivating gap is closed at its cause, so no B has a live plant. S3 build 90.6 s against 123.2 s at HDEP_DZ 2.0 (MEASURED, two logs, one build each). |
| NOTE 1 swap pose | OPEN, carried | The pose appears only in the s2_8 docstring and the check reason ("clear at load"). s2_spec.yaml and wip/s2_summary_r16.md carry no "swapped with the ring raised" (MEASURED, grep). Belongs in the 2.L record text. |
| NOTE 2 shared z grid | OPEN, carried to P6 | Unchanged by the revert. |
| NOTE 3 --fast budget | OPEN, to P6 / Sean | 193.4 s / 1677.8 against 180 / 1400 (MEASURED by the Engineer). See FIX 6 for the S2-8 share. |
| NOTE 4 frozen records | CLOSED | record_tree s1_checks_r16, s2_checks_r16 and s3_checks_r14 are byte-identical to the wip records (MEASURED, cmp). The L3 selection ran RCV (3), RSP (3), HULL (2), RHN (1), PATT (3), RPK (2), RTK (2), RRB (1), S6-4 to S6-7 and S6-VERD (2) (sel.log, MEASURED counts). |
| NOTE 5 literal plants | CLOSED | S2-8-B1 re-counted 3 to 9; S2-9-B2 re-planted. |
| NOTE 6 selection | CLOSED | sel.log carries FREE 2, SUBNOTE 4, KEYMARK 4, BLOCK 6, DETT 2, YLAB 2, SCORE 2, DET 2, HDEP 5 (MEASURED). |

The 15 new controls have reasons unique in the manifest: 18 substrings, each count 1 (MEASURED, grep -cF). The fixtures plant against the live overlay (`_route`, `_s2_ctx(values=...)`) and read no accepted record. s6_verd_issues.json: K8 409, K4 24. 7 lines were swapped, the same seven rows with the 10-thick web sample counts, and none was added (MEASURED against l3/s6_verd_issues_pre.json). SIGNED.

## 2 New findings (L3 / L2d)

**FIX 5. S2-9 touch rows are skipped whole. A cable inside its own column, in the base plate or through the box reads green.**
- Measurement, each plant drawn faithfully through `step2l_fixtures._route_ctx` (MEASURED, probe.log):
  - T1: cable c S-return to (-25, -290, 828.5), down inside column c to z_A 30, out to the face. S2-9 pass, least 7.74.
  - T2: cable b plate run at z_A 5.0, inside the 12 mm base plate. S2-9 pass, least 6.00.
  - T3: cable b plate run continued to x 150, through loadcell_box. S2-9 pass, least 14.14.
- Which touch rows the signed routes need (touch list cut to the three cable rows, load pose; MEASURED, touch2.log):
  - Plan overlap 0.00 with the touch row (contact only): frame_upper_a, _b, _c (seg 3), foot_plate_c (c seg 3), own cell (seg 0).
  - Real overlap in the band model:
    - base_frame on the slot runs: a seg 11 2630.00 mm2, c seg 5 1250.00, wraps 23.80;
    - base_plate on the diagonal wraps: a seg 8, 14 and c seg 8, 12.50 mm2 each. A diagonal segment takes its whole z span as its band.
  - No overlap or contact at all: loadcell_box, foot_plate_a, foot_plate_b. Their exemptions cover nothing.
- Required:
  - (a) A touch row is judged by plan overlap where the z bands meet: contact passes, overlap > TOL_AREA fires. Skipping the row stops.
  - (b) base_frame is exempt only on the segments that lie in the slot (y band from the profile.* slot keys, or a declared per-cable segment list). base_plate is exempt only on the wrap segments.
  - (c) T1, T2, T3 become B7, B8, B9, each red on the present S2-9 (dry runs above: clean). Planted counts are re-counted after (a). Full tier.
- Owner: The Engineer; dry run with the counts.

**FIX 6. S2-8 breaks the fast-tier rule it is listed under.**
- fast.yaml l.9 sets the full_only bar: a family whose least-time Z or B exceeds 60 control-seconds. l.94 claims "each under 60 control-seconds". In fact S2-8-Z is 78.9 and S2-8-B1 is 94.5 (MEASURED by the Engineer). L3 item 5.9 proposes moving B1 alone to the full tier. That leaves the family in --fast with a Z and no B, and FAST-Z fails on a missing B.
- Measurement: a bounding-box lower bound before `min_distance` in the least loop, only for row pieces more than 50 mm off, gives the same result string and issues at 15.2 s (Z), 15.0 s (B1) and 15.3 s (B2), against 54.4, 52.7 and 54.5 (MEASURED, prune.log, one run each).
- Required: an exact prune in s2_8. Skip `min_distance` for a row whose box distance exceeds the current least for that end. Same issues, same least. The family then stays in --fast. Fast control-seconds fall by about 77 (DERIVED: two controls x about 38.5 s), to about 1600 against 1400. The rest of the overage stays with NOTE 3.
- Owner: The Engineer.

**Class repeat to the orchestrator (A.4): branches added at L3 with no B (the class of my FIX 3, SW rule "every branch of a check needs its own B").**
- S2-9 "no vertical leg in the route" (l.627) has no B. Dry run: cable b with every vertical leg offset 1.0 in x. 1 issue, "cable b: no vertical leg in the route" (MEASURED, probe.log).
- S2-11 F2, F4, F7 and F8 have no B. S2-11-B1 to B4 cover F1, F3, F5, F6, F9 and F10 (F10 inside the B1 and B2 planted counts). One combined plant covers the four: seat_shelf_z [890.5, 910.5], foot_s [180, 226], seat_leg_s [200, 272], spacer_hole_d 20. It gives exactly 4 issues: "flexure F2:", "flexure F4:", "flexure F7:", "flexure F8:" (MEASURED, prof.log). F8 alone at spacer_hole_d 20: 1 issue (MEASURED). That makes one control, not four. The keys are ASSUMED and the user's cell data replaces them, so F8 (the new spacer_hole_d) is the clause most likely to move.
- Proposed: S2-9-B10 and S2-11-B5 as above, full tier, red-first by error on the pre-L3 tree.

**NOTEs:**
- N7. **Footprint allowance per cable.** loadcell.cable_off_footprint 22.5 states "c only" (a and c wraps 5.0). S2-9 grants 22.5 to every cable on the -y edge. Plant: cable a wraps at y -320, edge 18.5 out. S2-9 passes (MEASURED, probe.log). Either a per-cable allowance key, or the record states the shared allowance.
- N8. **Stale control descriptions.** manifest l.1326 S2-8-Z reads "12 M6 access columns" (now 36). l.1328 S2-9-Z reads "drop at s 306 ... clear of lift motor, coupling sleeve and anchor" (now the route branches at s 324). No execution reads desc. Fix at the next manifest edit.
- N9. **Low-head carrier bolts are text only.** loadcell.carrier_bolts is a string. No key or check reads the counterbore D11 x 4.5 against the head k 4 (0.5 below the web face, DERIVED in L2d). S2-8 clears the free-end columns against web_t only. That holds while the heads stay inside the web. A web thinner than 4.5 + 0.5 would put the heads proud with every check green. Harness item for the redraw that makes the heads rows.
- N10. **mount_stiffness_est.** Hand value: 1 / (1/3.50e7 + 1/9.6e7 + 1/7.74e8) = 2.483e7; 2.483e7 / 5.49e6 = 4.52. The web term is 2.0e5 x 42 x 10^3 / 12 / 20 = 3.50e7 (DERIVED). This agrees with the overlay 24800000 and the S3 NOTE. The key is DERIVED with no expr: cell torsion and clamp are not keys. That stands as a reported value with no threshold.
- K8-B132, K8-B133: the azimuth senses read jackscrew.angle, web_t, web_pad, web_s, t_in, t_out, s_in and s_out, with no literals (s2_spec l.558 to 1175). Both are red-first clean on pre-L3. SIGNED.
- HDEP-B4: renderer off, check on. It covers both halves of clause (iv): if the check's branch broke, B4 reads clean; if the renderer's branch broke, the Z fires. SIGNED.

## Verdict

NOT SIGNED. Open:
- FIX 2 (b) tray footprint (waits on the Designer's tray outline, L3 item 5.7);
- FIX 5 S2-9 touch rows;
- FIX 6 S2-8 prune and the fast rule;
- the branch-coverage class repeat (S2-9 no-vertical-leg, S2-11 F2 / F4 / F7 / F8) to the orchestrator for A.4.

CLOSED: FIX 1, FIX 3, FIX 4, FIX 2 (a) and (c), NOTEs 4, 5, 6. Carried: NOTE 1 (record text), NOTE 2 (P6), NOTE 3 (P6 / Sean). SIGNED: the 15 new controls as registered, s6_verd_issues.json, record_tree refresh, HDEP_DZ revert, K8-B132 / B133, HDEP-B4.

## Gameplan lines to change

none
