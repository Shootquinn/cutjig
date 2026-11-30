# Step 1.5 P2f2 residual pass: the three (b) re-checks closed in one pass (The Engineer, 2026-11-30)

## Corrections to the brief

1. **W 71.32 holds, but the Designer's newtons do not.** Rebuilt term by term, W is 50.098 + stabilizer 4.17 + hanger 17.057 = **71.325 kg, 699.70 N, 233.23 N per screw** at g 9.81, the S3 `load_cases.g` (DERIVED, work/calc2.py). The Designer's 699.44 / 233.15 N comes from g 9.80665. The Loftsman's 71.45 kg (700.89 N) rests on stabilizer 3.85 and hanger 17.50, and R1 supersedes both. The geometry is the Designer's (R1) and the arithmetic is the Loftsman's form at g 9.81. The S3 table and every restated band use 71.325 kg. Stall-down plus W: **1699.68 to 1928.01 N** (Designer 1699.42 to 1927.77 at g 9.80665).
2. **Sean's 2.4e8 N mm/rad does not deliver 0.30 at S6-8.** In the Systems Engineer's three-column FE (p2rs/s68.py, re-run as work/s68b.py), a top restraint of 2.4e8 per column gives a lateral term of **0.302** at park (MEASURED by solve). 0.300 needs **2.47e8**. The S6-8 rule quantity is the lateral term plus the torque term (Loftsman FIX 8, 0.058 at park). For the rule quantity to reach 0.30, each top needs **1.11e9** (DERIVED). The overlay carries `frame_upper.top_restraint_min` 2.47e8, which is "about 2.4e8" on the lateral-term basis Sean quoted. Which quantity gates goes to Sean (section 5, item 2).
3. **The drawn tie plate is about 23x too soft for the premise.** Two plate arcs, 2 x 4 E I / l = **1.066e7 N mm/rad** per top (E 69000, I 9167, chord 474.6), give a lateral term of **0.613 mm** at park against 0.30 (DERIVED). The Designer's re-check gives no tie-plate or top-joint sizing. Per the brief, the drawn restraint is reported and the item is returned (section 5, item 1).
4. **The six-DOF hanger value moves again.** At the R1 geometry (bottom nodes r 140, drop 722) the six-DOF solve reads **28.37 N/µm**, and struts-only reads 28.72 (DERIVED). The Loftsman's 26.28 belongs to r 145 / drop 742, and the Designer's gameplan item 4 still cites "six-DOF 26.3 at r 125".
5. **Two consequences of R2 that the ruling does not state.** (a) At r 190 to 210 the switch no longer sits under the top-guide arm (r 226 to 244), so the C pair `home_switch_c | bracket_guide_c` "switch body top on the arm underside" cannot hold. It is now G 10, measured at 20.56 in plan, and the switch hangs on the not-drawn bracket that R2 names. (b) The `mirror_about_radial` sense was on all three switches. It was replaced on a, b and c, since the class scope covers every row of the class.
6. **A stale sense outside the re-checks.** The S2 `descent_stop` carried `azimuth jackscrew.angle[1]` (150) after C3 moved the pad to 168. At the S2 r12 run, K8 would have failed it. It now reads `frame_upper.stop_pad_theta` (176). S1 `descent_stop` has no sense.
7. **The continuity lint cannot see a lumped nut.** A parallel with `nut_housing_b | screw_b` in place of the two nut links is still one connected path, so the lint passes it (tested: 0 issues). The nut-as-own-link form is held by the spec text and the S3 SYM certifiers. It is not a lint B.

## Dry-run table

All values are MEASURED on the scratch tree `D:\Unleashed Robotics\_scratch\cutjig\open15\p2f2\tree` (backup and edits applied by work/apply_all.sh), then on the live tree after the copy, unless tagged otherwise. Plan pairs use the Designer's p2ra scripts (plan_pairs.py, sweep.py, strutsweep.py, carrier.py) pointed at the P2f2 tree.

| Raiser | Item | Value or rule | Dry run | Result |
|---|---|---|---|---|
| Designer | R1 bottom nodes | `hanger.bottom_node_r` 140, `node_block_height` 20, drop 722 | strutsweep, S2, poses load / start / capture_end / park: lift motors 14.30 / 14.30 / 14.33, anchors 22.93, descent arm 20.15, pad and post 21.21 (all poses equal) | pass G 10 |
| Designer | R1 B | r 145 | same sweep: lift motors 9.40 / 9.40 / 9.42 | fails G 10 (B red) |
| Designer | R1 strut to carrier | node block 20 | S6 evaluate, capture_end: strut z_min 363.34 to carrier z_max 353.34 z_S, gap 10.00; plan 3.11 (carrier.py, r 82 to 112, ±32) | pass G 5 (z-separated) |
| Designer | R1 carriers, mass | `carrier_r_out` 112, `carrier_width` 64, `stabilizer.mass` 4.17 | K2: 719 spec keys, 388 leaves, 68 expr agree; W 71.325 kg (calc2.py) | pass |
| Designer | R1 hanger exprs | strut_horizontal 204.756, length 750.473, mass 17.057, k 28.72 | K2 expr agreement within 0.05 | pass |
| Designer | R2 home switch | r 190 to 210, theta screw - 11, lever tip 218 | sweep / plan_pairs, S3 park: switch c to housing c 11.12 (z gap 11.16), to sleeve c 11.12, guide block 15.12, nut screws 15.12, bracket arm 20.56, member c 37.96 | pass G 10 |
| Designer | R2 lever | from (r 210, 1832.50) to (r 218, 1813.50 z_A) | p2ra/lever.py re-run: 15.09 to 17.56 to the sleeve and housing OD; length 20.62 (DERIVED) | pass (line, outside K7) |
| Designer | R3 pad | `stop_pad_theta` 176 | plan_pairs, S2 capture_end: pad to ear a 14.43, to housing a 46.62 | pass G 10 |
| Designer | R3 arm | two-piece flat bar, t_c 90.96, 965.64 to 985.64 z_A | sweep S1, S2 at 4 poses: arm to bracket_anchor_a 10.00 (plan), rail a z gap 10.00, anchor_a 29.41, liftmotor_a 27.78, screw_a 50.46; geometry identical to p2ra/tree | pass |
| Designer | R3 strength | 1928.01 N | arm 48.8 MPa; cleat von Mises 86.3 MPa, 2.72 on S235 (calc2.py, p2ra/arm.py form) | DERIVED |
| Designer | R4 nut | `nut_body_od` 24; journal 10; KM 0 M10x0.75 | K2 pass; flank 1.09 MPa at 642.67 N per screw (DERIVED); S3 K7 nut / housing at the S3 r10 run | pass (K2) |
| Designer | FIX 9 | two `section` pieces inserted by block position | s6 block carries `section:` (2 pieces); evaluate_spec s6, 97 rows | applied; K7 ledge contact at (d) |
| Designer | FIX 13 (h) | shape "with a leader to the back-cap PSRU block" | text equals `leaders_to: [back_cap]` | text |
| Designer | FIX 15 | brass "//" | `hatch_alt` 6 values, 6 distinct | pass |
| Designer | FIX 17 | tie plate 10.00 at the stop, 15.00 at park | text (fix-pass measurement) | text |
| Designer | N1 | nine X1-shared inset rows, G 10 on six struts | X1 pass, 92 shared rows; strutsweep above | pass |
| Designer | correction 5 | 11.72 | 137.72 - 126 (DERIVED) | text |
| Loftsman | FIX 3 (ii) | gear pitch heel from the drawn heel corner, apex not read | heel r 168.002, z_F -4.000 (drill) / 31.910 (iris); apex -32.000 / 59.910; miss 0.000; tan 6.0002 | pass; independent of the apex key |
| Loftsman | FIX 3 (ii) B | `gear.heel_tip_above_tip` + 1 | apex moves 1.00 against 0.5 | fires |
| Loftsman | FIX 3 (iii) | pinion pitch blocks from pinion keys | apex z_F -31.999 / 59.909, miss 0.001 | pass |
| Loftsman | FIX 3 (i) | tip line through the corners | -31.967 / 59.877, miss 0.033 | pass |
| Loftsman | FIX 6 | arc centre `tip + ball_centre + ball_d / 2 - arc_r` | centre z_F 13.43, crown 19.83 = ball top 19.83 (distance 0.000) | pass |
| Loftsman | FIX 7 | strut to carrier | superseded by R1 (z gap 10.00) | closed by R1 |
| Loftsman | FIX 8 | rule quantity 0.275 / 0.280 | loader reads `member_E` 200000, `member_I` 470699 after the dedupe; FE lateral term 0.222 at fixed top | text; values load |
| Loftsman | FIX 9 | carriage share text (up to 56 percent at park) | text | text |
| Loftsman | FIX 11 | stale coordinates | grep "137.83", "11.58", "u 95.22", "1110.84", "1115.39", "r 181", "theta 168", "r 82 to 122": 0 hits in s1, s2, s3, s6 | pass |
| Loftsman | FIX 12 | descent arm | as R3 | pass |
| Loftsman | N1 | duplicate `frame_upper` triple deleted | p2rs/dupkeys.py: 3 duplicates before, 0 after; Params member_E 200000, member_I 470699, member_I_designer 260000 | pass |
| Loftsman | N2 | six-DOF on the drawn geometry | 28.37 N/µm at r 140, drop 722 (calc2.py) | DERIVED |
| Loftsman | N3 | 933 N text | 921.24 band top, 11.76 above | text |
| Systems Engineer | FIX 1, 2 | parallels from ring\|nut_housing, nut its own link; route and parallel separated; both ends linted | lint Z 0 issues; B1 to B4 fire (section 2); the pre-change spec reads 5 issues under the new code | pass |
| Systems Engineer | FIX 7 | lateral force branch to the head through base, receiver, collet, core routes; moment branch to the base frame | lint Z 0; chain_closure lateral closed | pass |
| Systems Engineer | N1 | 933 N statement | text in s3 header, `wob_max`, s6 `s6_race_fault` | text |
| Systems Engineer | N2 | as Loftsman N1 | as above | pass |
| Systems Engineer | N3 | S6-8 premise 2 (top rotation fixed by the tie) | FE: fixed 0.222, 2.4e8 0.302, 2.47e8 0.300, plate 1.066e7 0.613, 1.6e7 0.580, free 0.700; rule quantity needs 1.11e9 | premise entered; plate fails: returned |
| Systems Engineer | N4 | S3-2 `cap_key` present and below holding | work/capkey.py: Z 0.45 pass; B1 key absent fires "stall_up cap"; B2 0.6 fires; margin-only test on B1 reads 7.76, passes (pre-change form not red) | pass |
| Systems Engineer | N5 | Tr12x3 and cut-case text | grep "Tr12x3" left only in history comments and the lead / starts / thread_* sources (kept per N5); "cut case" left only in the retired-case text | pass |
| Systems Engineer | loaded lift | `liftload.lift_speed_loaded` 7.5, `lift_rpm_loaded` expr | K2 expr agreement (150) | pass |
| Sean | Accept 176 | pad and arm at theta 176 | as R3 | pass |
| Sean | Gate top restraint | S6-8 premise 2 with its own Z and B | as N3 | premise in; sizing returned |

## 1 FIX table

| Raiser | FIX id | Dry run | Change | Control | Status |
|---|---|---|---|---|---|
| Designer | R1 (FIX 1) | table rows R1 | overlay hanger `bottom_node_r`, `node_block_height`, `drop` expr, cascade values; stabilizer `mass`, `carrier_*`; S6 six strut rows (z_min, ends.bottom, keys, shape, carrier neighbour text), carrier shapes, stabilizer shape, fastening text in neighbours and lateral chain; S1, S2, S3 stabilizer shapes | strut sweep Z / B (G 10 neighbours on the struts; K7 swept reader in S6 at (d)) | closed |
| Designer | R2 (FIX 2 lever) | table rows R2 | overlay `switch_r_in` 190, `switch_r_out` 210, `lever_r_tip` 218, `switch_theta_offset` -11, `home_switch` text; S3 home_switch_a/_b/_c place theta, sense azimuth, keys, shape; home_switch_c lever endpoints, section_class beyond; bracket pair C to G (correction 5); not_drawn home-switch bracket; neighbour texts | none (G pairs judged by K7 at S3 r10) | closed |
| Designer | R3 (FIX 6, N2) | table rows R3 | overlay `stop_pad_theta` 176, arm key sources; S1, S2 descent_arm (two strips, z_rule, keys, shape), descent_stop_post (z_min, keys, shape), pad shapes; S2 pad sense (correction 6); S2 tight-spot text | none | closed |
| Designer | R4 (2E) | table row R4 | overlay `nut_body_od` 24, nut / journal / locknut sources, `anchor_bearing` text; S3 / S6 nut and housing shapes (D25 bore, D24 body); S3 anchor neighbour text | S3 K7 at r10 | closed |
| Designer | FIX 9 | table row | iris_bevel `section` pieces appended by block position | K7 at (d) | closed |
| Designer | FIX 13 (h) | text | callout_iris shape | K9 at (d) | closed |
| Designer | FIX 15 | distinct values | brass "//"; figure note legend lists the patterns | K5 legend at (d) | closed |
| Designer | FIX 17 | text | `s6_clearances`, `s6_W`, `s6_hanger_stiffness`, `s6_guide_deflection`, `s6_frame_sway`, `s6_pinion_forces`, `s6_race_fault` | RPT at (c) | closed |
| Designer | N1 | table row | S6 rows liftmotor_a/_b/_c, anchor_a/_b/_c, descent_arm, descent_stop_post, descent_stop (inset, X1 copies of S2); inset_plan row list; part list; G 10 on every strut | X1 pass; K7 swept at (d) | closed |
| Designer | correction 5 | text | iris_pinion_c \| iris_flange source 11.72 | none | closed |
| Loftsman | FIX 3 | table rows FIX 3 | drill_bevel / iris_bevel `pitch` blocks: heel from the drawn corner, `angle`, `check_against`; pitch blocks on pinion_c, iris_pinion_c; S6-2 apex_estimates text | S6-2 reader at (c); B (ii) shown by hand | closed |
| Loftsman | FIX 6 | table row | `section_arc.centre` z expr, note | reader at (c) | closed |
| Loftsman | FIX 7 | R1 | none beyond R1 | none | closed by R1 |
| Loftsman | FIX 8 | table row | S6-8 `models.designer_steel_tube` relabelled (rule quantity 0.275 / 0.280), `drawn_tie_plate` model added | S6-8 at (c) | closed |
| Loftsman | FIX 9 | text | S6-10 ring carriage note; `couple_per_screw` comment; "(weak)" tags to "(shared)" | none | closed |
| Loftsman | FIX 11 | grep 0 | S1 pinion_a/_b, S3 pinion_c and sense source, S3 guide / nut-screw sources, 13 "r 181" sources (S1 4, S2 6, S3 3), S6 pinion_c and iris_pinion_c | none | closed |
| Loftsman | FIX 12 | R3 | as R3 | none | closed |
| Loftsman | N1 | dupkeys 0 | deleted overlay lines 320 to 322 (second member_E, member_I_designer, member_I) | duplicate-key loader lint to the Software Engineer at (c) | closed |
| Loftsman | N2 | 28.37 | `hanger.stiffness_loftsman` source; `s6_hanger_stiffness`; callout_hanger shape | none | closed |
| Loftsman | N3 | text | s3 header, `wob_max`; s6 `s6_race_fault` | none | closed |
| Systems Engineer | FIX 1 | lint Z / B | checks_s6.chain_continuity_issues (called from chain_spec_issues); chains header; `chain_closure` | LINT-Z, LINT-B1 to B4 (section 2) | closed |
| Systems Engineer | FIX 2 | lint Z / B1 | weight and stall_down: parallels screw_a, screw_b from ring\|nut_housing_x, nut_housing_x\|nut_x, nut_x\|screw_x | LINT-B1 | closed |
| Systems Engineer | FIX 7 | lint Z / B2 to B4 | lateral chain rewritten: main drill_head to ring; force branch closes_on drill_head through base_plate\|receiver, receiver\|collet, core routes; moment branch through nut c, screw c, frame_upper_c to base_frame; S6-7 rule text | LINT-B2, B3, B4 | closed |
| Systems Engineer | N1 | text | as Loftsman N3 | none | closed |
| Systems Engineer | N2 | as Loftsman N1 | as Loftsman N1 | as Loftsman N1 | closed |
| Systems Engineer | N3 | FE | S6-8 premise (2), B "tie as a pin, 0.700" and "top restraint at the drawn plate, 0.613"; overlay `top_restraint_min` 2.47e8, `top_restraint_plate` 1.07e7 | S6-8 at (c) | premise closed; plate returned (section 5) |
| Systems Engineer | N4 | capkey.py | S3-2 `cap_key` block, rule clause, torque_note | reader at (c) | closed in spec; code at (c) |
| Systems Engineer | N5 | grep | S3 header, design_notes, labels "Tr14x3 screw L" (S1, S3), hold label and `hold.device`, S2 part list, `efficiency` source; capture_end pose purpose and z values (+710.5); cut-case face sides and seat texts to the stall-down fault; `tension_segment` | none | closed |
| Systems Engineer | loaded lift | K2 | overlay `lift_speed_loaded`, `lift_rpm_loaded`; S3 RPT `lift_pullout`; `lift_torque` and `s6_W` point to it; `rapid_speed` source | RPT at (c) | closed |
| Sean | Accept 176; Gate top restraint | as above | as R3, N3 | as above | applied; tie-plate sizing returned |

## 2 Controls added

Manifest and fixture files are outside this pass's scope (spec, overlay and checks_s6 only). The lint controls ran as a scratch fixture, work/lint_zb.py, on the live code and on the pre-change checks_s6.py (backup). They are registered at (c).

| ID | Planted | Reason substring (new code) | Pre-change code |
|---|---|---|---|
| LINT-Z | spec as fixed | 0 issues | 0 issues |
| LINT-B1 | weight parallel screw_a without ring\|nut_housing_a | "parallel screw_a joins the main path at one end only" (1 issue) | 0 issues (red) |
| LINT-B2 | lateral core routes without core\|drill_head | "route long_core joins the branch force at one end only", same for short_core, "closes_on drill_head, not reached" (3) | 0 (red) |
| LINT-B3 | lateral moment branch ends at screw_c, no closes_on | "branch moment of a closed chain ends at screw_c with no closes_on" (1) | 0 (red) |
| LINT-B4 | lateral force branch without closes_on | "closed chain does not return to its first member" and "branch force ... ends at collet" (2) | 0 (red) |
| (spec B) | pre-change s6_spec.yaml under the new code | weight and stall_down routes screw_a, screw_b "at one end only" (4); lateral "does not return to its first member" (1) | 0 |
| S3-2 cap_key Z / B1 / B2 | overlay; key absent; key 0.6 | "stall_up cap" | margin test reads 7.76 on B1 and passes (red) |
| S6-2 (ii) B | heel tip + 1 | apex miss 1.00 | (ii) read the apex key (circular) |

## 3 Runs

TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp in every process. Logs are in D:\Unleashed Robotics\_scratch\cutjig\open15\p2f2\.

1. **Dry runs on the scratch tree** (dryrun.log, s6_r0_tree.log, work/dry2.py, lint_zb.py, capkey.py, s68b.py, calc2.py): see the Dry-run table. evaluate_spec runs on s1 (71 rows), s2 (91), s3 (72), s4 (20) and s6 (97, +9 inset rows) (MEASURED).
2. **S6 stub guards on the live tree** (`check_sketch.py s6 --rev 0`, s6_r0_live.log): K1, K2, K3, K5, X1, SYM and SYM-P pass. K2 resolves 719 spec keys, 388 overlay leaves are sourced (+6: node_block_height, switch_theta_offset, lift_speed_loaded, lift_rpm_loaded, top_restraint_min, top_restraint_plate), and 68 expr leaves agree. X1 compares 92 shared rows, with the nine new S6 inset rows checked against their S1 / S2 copies. SYM compares 24 pairs. K4, K6 to K9, S6-1 to S6-11 and RPT are red as STUB_EXPECT states. Every verdict equals the P2f stub run. `chain_spec_issues` reads 0 (MEASURED).
3. **--stale** (stale.log, 6.9 s): 4 records, 93 key differences (S1 r10 24, S2 r11 25, S3 r9 41, S4 r2 3). Against P2f (91), the new differences are hold.device, jackscrew.anchor_bearing, jackscrew.nut_body_od and liftsync.home_switch. switch_r_in and switch_r_out now equal the S3 r9 record (190 / 210), so they drop out. Deps: 4 records, 0 exempt, 10 differences (the P2f set, live hashes updated). X1 passes, with section_true compared on 7 rows (MEASURED).
4. **Selected controls.** Command: `--controls --changed proposed_params.yaml s1_spec.yaml s2_spec.yaml s3_spec.yaml s6_spec.yaml checks_s6.py --jobs 12` (controls_changed.log, controls_changed_results.json). The selector picked **584 controls**: every control whose recorded reads include a changed file, plus the fast tier. Results: Z clean 104/137, B fired 252/443, smoke 3/4; wall 345.2 s, 3958.9 control-seconds (MEASURED). PARTIAL, not a record. The 225 mismatches match P2f family by family (K8 96, K4 62, K5 22, K7 15, S3-3 6, K3 4, S3-2 4, DEPS 2, K2 2, K6 2, S2-3 2, S3-1 2, H1 1, K9 1, S1-5b 1, S1-6 1, S2-5a 1, S3-FULL 1). Every ID listed in the P2f mismatch file is still a mismatch, and no family gained one. The causes are the four P2f causes: no static_lateral / stall_torque_up reader in checks_s3.loads; fixtures planting on retired rows (KeyError 'drill_top_block'); pre-1.5 numbers in reason substrings; accepted S1 r10 / S2 r11 / S3 r9 scripts drawing re-based specs (figure notes now also lack 'home-switch bracket'). None traces to a P2f2 value.
5. **--controls --fast** (controls_fast.log): 100 controls; Z clean 46/48, B fired 41/48, smoke 3/4; wall 41.8 s (MEASURED). The mismatch IDs equal P2f: S1-5b-B1, S1-6-B1, S2-3-Z, S2-3-B1, S2-5a-B1, S3-1-B2, S3-2-Z, S3-2-B2, S3-3-B3, S3-FULL.
6. Lint controls (section 2) ran as a scratch fixture against the live checks_s6.py and the pre-change copy.
7. The runner removed every temp entry it reported. No `tmp*` entry newer than this pass exists under C:\Users\UR\AppData\Local\Temp (MEASURED, 0).
8. No sN drawing run and no `--accept` (brief: draw nothing). S1 r11, S2 r12 and S3 r10 measure the new rows when they are drawn.

## 4 SHA-256

Lists: D:\Unleashed Robotics\_scratch\cutjig\open15\p2f2\sha_before.txt and sha_after.txt (155 files under docs/sketches, wip excluded). Six files changed, all intended (MEASURED). There are no unexpected differences. s4_spec.yaml is unchanged (3a911a9a15b6...). Every YAML file is LF (MEASURED, `file`).

| File | Before | After |
|---|---|---|
| proposed_params.yaml | ca57feb999b0e8e141709c84344d55eaad6ee4f423f85b8362b131c5ce9fed60 | 8d832efe165b1168cfa5f7bbc1fc38fd630b14a6ba09e83824a678a7afe1bcd1 |
| s1_spec.yaml | 14ccb6a9613272731750853a368ab9abbfe7fb214931b905aa20def23fd0c015 | 6df5394a835b7be6ff5d37b6b233bc602701f158cc170a8283bb2131168300ce |
| s2_spec.yaml | 2a294ea344947a289fd8262f19be0ddd6e407c6f983545206b272d1ca0553f64 | 9c26ac15d72d115d6969d3a82c7f2e1718291a08f53a2059b47635d28b68105a |
| s3_spec.yaml | bd45acbeae5ab942b8057f707fb74b0b43a3f0a77a525184ca33368bd1ee38d7 | f472a13cdf57b6d3c5f2b782de2cac16ef01970f1b19596706db1e34de1e1bdd |
| s6_spec.yaml | 72e285a88e3f4f6921803eda4050dac9c06f0a2176e372f0595acb13bdaa366a | c3934c93428b3f16e7bd5b8d1ef6d15349578b3f3d89a43b70990a97f1ea7362 |
| checks_s6.py | 62ae9260af2d79e9822732ba2a9703f24c4c6642c5932b4ca11fe0d5d5caf8e0 | 97f0780c6f3bb3afdc5f6854d3b104d5c1e5ba7dd6d9ae33d7b1f087b60e24d9 |

The edits are reproducible from D:\Unleashed Robotics\_scratch\cutjig\open15\p2f2\backup with work/apply_all.sh (apply_ov, apply_s12, apply_s3, apply_s6, apply_text); checks_s6.py is the tree copy.

## 5 Items returned or sent to Sean

1. **To the Designer (Sean's Gate top restraint): tie plate and top joint.** The drawn 10 mm 6061 plate gives 1.066e7 N mm/rad per column top and a lateral term of 0.613 mm at park, against `frame_upper.top_restraint_min` 2.47e8 (0.300). The re-check gives no sizing. The Designer sizes the plate and top joint with a dry run through the S6-8 FE (work/s68b.py). If no practical plate reaches the premise, the item goes to Sean per the addendum.
2. **To Sean (orchestrator): which quantity the restraint gates.** At 2.4e8 the lateral term alone reads 0.302. The S6-8 rule quantity (lateral plus the torque term 0.058, Loftsman FIX 8) needs 1.11e9 per top. The overlay carries 2.47e8 on the lateral-term basis of the ruling. Neither alternative is applied.
3. **To the Designer (confirm): R2 side effects.** home_switch_c \| bracket_guide_c changed from C to G 10 (20.56 in plan), because the switch no longer sits under the arm. mirror_about_radial was replaced by azimuth on all three switches (correction 5).
4. **To the Software Engineer ((c)):** manifest entries for LINT-Z and LINT-B1 to B4; the `cap_key` reader in checks_s3.s3_2 with its Z, B1, B2; the S6-2 pitch-block reader (`angle`, `check_against`, `frame`); the K7 plan swept case on the S6 inset rows; the duplicate-key mapping constructor in sketch_loader (Z: the six YAML files, B: the deleted triple restored).
5. **Open, carried:** the nut-as-own-link form is not lintable by continuity (correction 7); the race arc and V section pieces, the pinion `vertices` reader, the S6 stack certifier (fix pass section 5, item 6).

## 6 Gameplan lines to change

1. Echo Site Registry, moving mass row, line 902. Supersedes research/sean/cr_scratch/step1.5_engineer_spec_fixes.md item 1 and research/sean/cr_scratch/step1.5_designer_p2_recheck.md item 2.
Old:
```
| Moving mass **W 26.25 kg** (257.51 N; per screw 85.84) with the drill top-end block (24.25 kg without it, Designer 1.3 (a)) | overlay ring, drill, drill.top_block_mass, gear, pinion, bearing, jackscrew nut, guide bushing masses | ASSUMED; S3 r7 load table and loads() (Loftsman LF1.3-2, Designer r2 pick 7) |
```
New:
```
| Moving mass **W 71.32 kg** (699.70 N at g 9.81; per screw 233.23) with the 17.06 kg hexapod hanger (drop 722 to 20 mm node blocks, bottom nodes r 140) and the 4.17 kg stabilizer ring with carriers, rollers and node blocks (50.10 kg without them; drill 35.16 kg steel PSRU) | S3 r10 load_cases.W_kg (overlay drill, ring, supportbox, pinion, motors, nuts, carriages, stub shafts, bushings, couplings, stabilizer, hanger) | ASSUMED / DERIVED; Design Note 37 A2, B3; Loftsman 1.5 (a) 2.1; research/sean/cr_scratch/step1.5_designer_p2_recheck.md R1; research/sean/cr_scratch/step1.5_engineer_spec_fixes2.md correction 1 |
```

2. Echo Site Registry, WOB row, line 903. Supersedes research/sean/cr_scratch/step1.5_engineer_spec_fixes.md item 2, research/sean/cr_scratch/step1.5_systems_engineer_p2_recheck.md item 1 and research/sean/cr_scratch/step1.5_loftsman_p2_recheck.md item 4.
Old:
```
| Largest WOB at holding torque **F_stall + W**: 874 N at T8x8 (superseded); **1104.16 to 1287.05 N** at Tr12x3 (mu 0.20 to 0.15, W 26.25 kg); F_stall 846.64 to 1029.54 N total | overlay liftmotor.holding_torque, jackscrew.lead, jackscrew.thread_mu | DERIVED; S3 r7 reported wob_max, f_stall; kept-part force for N5 (B2-7) |
```
New:
```
| Stall-down force at holding torque **3 F_stall + W**: **1699.68 to 1928.01 N** at Tr14x3, T 0.6 N m (mu 0.20 to 0.15, W 71.32 kg); F_stall 999.98 to 1228.32 N total; stall-up at the 0.45 N m homing cap 749.99 to 921.24 N total; Quinn's 933 N (eta 0.33, T 0.45) lies 11.76 N above the stall-up band (eta 0.33 is mu 0.147 on Tr14x3); iris mesh and race 1354.76 to 1583.09 N | overlay liftmotor.holding_torque, liftmotor.stall_torque_up (Design Note 37 addendum 1A; S3-2 cap_key), jackscrew.* (2E Tr14x3), jackscrew.thread_mu | DERIVED; S3 r10 reported wob_max, f_stall, kept_axial; Systems Engineer 1.5 (b) re-check N1, N4 |
```

3. Echo Site Registry, axial design load row, line 901, fragment. Supersedes research/sean/cr_scratch/step1.5_systems_engineer_p2_recheck.md item 3.
Old:
```
the lift-stall fault (S3 load table governs: F_stall total 1029.54 N at mu 0.15, 846.64 N at mu 0.20, DERIVED; Quinn's 933 N is 3 x 311 at eta 0.33 ASSUMED, inside that band; kept parts and the metal stop see 3 F_stall + W, 1519.04 / 1336.14 N at W 49.90 kg (drill 35.16 kg, hanger excluded); the iris mesh and race see 3 F_stall + ring-side weight, 1174.12 / 991.22 N
```
New:
```
the lift-stall fault (S3 load table governs at Tr14x3, W 71.32 kg: stall-down at T 0.6 N m F_stall total 1228.32 N at mu 0.15, 999.98 N at mu 0.20; stall-up at the 0.45 N m homing cap 921.24 / 749.99 N, DERIVED; Quinn's 933 N is 3 x 311 at eta 0.33 ASSUMED, 11.76 N above the stall-up band and below the stall-down band (Systems Engineer 1.5 (b) re-check N1); kept parts see 3 F_stall + W, 1928.01 / 1699.68 N; the iris mesh and race see 3 F_stall + ring-side weight (36.17 kg), 1583.09 / 1354.76 N
```

4. Detail 1.3, Load cases, Static line, line 315. Supersedes research/sean/cr_scratch/step1.5_engineer_spec_fixes.md item 7.
Old:
```
- Static: W down, W = ring + drill + gear + three NEMA 23 + nuts + drill-to-ring bearing + three pinions + gear hub + two guide bushings with housings + the drill top-end block (drill.top_block_mass, moving; Loftsman 1.3 (e) LF1.3-2, Designer 1.3 (h) r2 pick 7) (overlay masses, ASSUMED until Q2, DN23-d and batch 2 B2-6 are answered; 24.25 kg at the 1.3 (a) values, Designer 1.3 (a) Correction 1; 26.25 kg with the block from S3 r3: WOB max 1287.05 N, S3-2 least margin 3.97 unchanged).
```
New:
```
- Static: W down, W = drill (35.16 kg steel PSRU) + lobed ring + three support boxes + three NEMA 23 + three NEMA 17 + six pinions + nuts + three rail carriages + six stub shafts + twelve bronze bushings + six jaw couplings + stabilizer ring with carriers, rollers and node blocks (4.17 kg) + hexapod hanger (17.06 kg, Design Note 37 B3) (S3 r10 load_cases.W_kg; 71.32 kg, 50.10 kg without stabilizer and hanger; overlay masses ASSUMED; Loftsman 1.5 (a) 2.1 term list; Designer 1.5 (b) re-check R1; research/sean/cr_scratch/step1.5_engineer_spec_fixes2.md correction 1).
```

5. Detail 1.3, Load cases, Stall thrust line, line 318. Supersedes research/sean/cr_scratch/step1.5_engineer_spec_fixes.md item 8, research/sean/cr_scratch/step1.5_systems_engineer_p2_recheck.md item 2 and research/sean/cr_scratch/step1.5_loftsman_p2_recheck.md item 3.
Old:
```
- Stall thrust: the axial force the three lift motors deliver at stall, F_stall = 3 x 2 pi T_hold eta / lead (NEMA 17 holding torque, `jackscrew.lead` and `jackscrew.efficiency` stated, all ASSUMED). It applies in both directions and is independent of the cut (a crash at the end of travel).
```
New:
```
- Stall thrust: the axial force the three lift motors deliver at stall, F_stall = 3 x 2 pi T eta / lead, eta from the thread friction at both ends of `jackscrew.thread_mu`; the S3 table governs at the torque each case runs at (Design Note 37 A9 with the addendum). Stall down (ring driven onto an obstruction under the tip, full current T 0.6 N m): screw below the nut in tension (S3-1), kept parts 3 F_stall + W, iris mesh and race 3 F_stall + ring-side weight; 999.98 to 1228.32 N total at Tr14x3. Stall up (homing into the top stop at the 0.45 N m cap, `liftmotor.stall_torque_up`, 1A; S3-2 asserts the cap key present and below holding): compression (S3-2), 749.99 to 921.24 N total; Quinn's 933 N (eta 0.33) lies 11.76 N above it, inside the Tr12x3 band 846.64 to 1029.54 only (Systems Engineer 1.5 (b) re-check N1, N4).
- Lateral: 100 N at the tip with W and T only (severing, Design Note 37 A8, load-case premise); the tilt couple 100 x 846.5 / (1.5 x 205) = 275.28 N adds to the worst screw and lifts the opposite one (W / 3 - couple = -42.05 N at W 71.32 kg) (case static_lateral, S3-2 and the S3-1 flag lint); screw force taken without the carriage share (conservative; carriage share up to 56 percent at park, Loftsman 1.5 (b) re-check FIX 9).
- Loaded lift: `liftload.lift_speed_loaded` 7.5 mm/s (150 rpm on Tr14x3, ASSUMED; Design Note 37 addendum after P2f), reported against the motor pull-out (S3 RPT lift_pullout: required 0.481 N m, 80.2 percent of holding, at mu 0.20, W 71.32 kg); the empty-ring rapid `liftload.rapid_speed` 25 mm/s needs 0.420 N m (70 percent) at mu 0.20; motor curve at both speeds before Step 2.
```

6. Detail 1.3, paragraph after the load cases, line 319. Supersedes research/sean/cr_scratch/step1.5_engineer_spec_fixes.md item 9.
Old:
```
Every lifting case (static, capture lift, retract, stall up at the top of travel) puts the screw below the nut in compression; S3-2 covers them. With the overlay T8x8 the cut case cannot be driven: the largest WOB at holding torque is F_stall + W = 874 N (Designer 1.3 (a) Correction 6).
```
New:
```
Every lifting case (static, capture lift, retract, static lateral, stall up) puts the screw below the nut in compression (flag s3_2, S3-2); the stall-down fault and the unloaded screw of static_lateral put it in tension (flag s3_1, S3-1); the case-flag lint works per screw at the worst azimuth (Design Note 37 A4; Systems Engineer 1.5 (b) FIX 11). On the P2f2 overlay (W 71.32 kg, Tr14x3, stall_up at 0.45 N m) S3-2 reads static 13.62, capture 11.88, retract 9.53, static_lateral 6.24, stall_up 10.34 against SF 3 (DERIVED; P_cr 3175.57 N), and asserts `liftmotor.stall_torque_up` present and below holding as its own condition (cap_key; the margin alone reads 7.76 at holding and cannot fire).
```

7. Detail 1.3, check row S3-1, line 323. Supersedes research/sean/cr_scratch/step1.5_engineer_spec_fixes.md item 10.
Old:
```
| S3-1 | Sign: the screw segment from nut to anchor is in tension in the cut case at every nut position from the S1 poses | Spec as drawn (bottom anchor) | Anchor moved to the top guide (screw hung from the top); cut arrow drawn -Z (1.3 P4: reads the drawn bearing line anchor_bearing_c:line, held by K5 M1 to M5, and the cut arrow by K8 points) | [DN23] |
```
New:
```
| S3-1 | Sign: the screw segment from nut to anchor is in tension in the stall-down fault at every nut position from the S1 poses (re-based from the retired cut case, Design Note 37 A4), plus the case-flag lint per screw at the worst azimuth: a case carries s3_2 when any screw is in compression and tension with s3_1 when any screw is in tension (static_lateral carries both: 508.52 N compression, 42.05 N tension at W 71.32 kg) | Spec as drawn (bottom anchor) | Anchor moved to the top guide; stall-down arrow drawn -Z; a load case with neither flag; static_lateral with s3_2 only while the couple exceeds W/3 (reads the drawn bearing line anchor_bearing_c:line and the arrow load_stall_down by K8 points) | [DN23]; Design Note 37 A4; Systems Engineer 1.5 (b) FIX 11 |
```

8. Detail 1.5, check row S6-7 fragment. Amends research/sean/cr_scratch/step1.5_systems_engineer_spec_signoff.md item 2 New, S6-7 row; apply after it.
Old:
```
force branch to the rails, members, base frame and base plate; moment branch to the screws (S3 case static_lateral); W and T only (A8) | Fixture from the spec | One roller removed; strut hanger_90_30 1 short of its bottom pin; hanger removed |
```
New:
```
force branch from the ring through the ears, carriages, rails, columns, base frame, base plate, receiver and collet to the core (both core routes) and back to the head; moment branch through housing c, nut c and screw c to the column and the base frame (S3 case static_lateral); the chain returns to its first member and every route and parallel joins at both ends (checks_s6.chain_continuity_issues; Systems Engineer 1.5 (b) re-check FIX 1, 2, 7); W and T only (A8) | Fixture from the spec | One roller removed; strut hanger_90_30 1 short of its bottom pin; hanger removed; force branch without its core return; moment branch ended at screw c |
```

9. Detail 1.5, check row S6-8 fragment. Amends research/sean/cr_scratch/step1.5_systems_engineer_spec_signoff.md item 2 New, S6-8 row. Supersedes research/sean/cr_scratch/step1.5_engineer_spec_fixes.md item 12, research/sean/cr_scratch/step1.5_loftsman_p2_recheck.md item 1 and research/sean/cr_scratch/step1.5_systems_engineer_p2_recheck.md item 4.
Old:
```
| S6-8 | Ring-guide displacement gate at the named pose (severing pose capture_end under A8, or every pose capture_end to park, per Sean's ruling on option 2A)
```
New:
```
| S6-8 | Ring-guide displacement gate at every pose capture_end to park, governing at park (Sean took 2E, not 2A); steel-tube 60 x 60 x 4 columns with fixed bases, tops tied by the plate: rule quantity at the park ring height 0.275 / 0.280 mm (lateral 0.217 / 0.221 + torque term 0.058 / 0.059) against 0.30 (member-top lateral 0.227 / 0.232; Designer 1.5 (b) sign-off FIX 4; Loftsman 1.5 (b) re-check FIX 8); premises with their own Z and B: (1) moment-fixed column base, B column base pinned; (2) column top rotation fixed by the tie, `frame_upper.top_restraint_min` 2.47e8 N mm/rad per top for the lateral term 0.300 (Sean addendum after P2r, Gate top restraint, "about 2.4e8"; 1.11e9 for the rule quantity, open to Sean), B tie as a pin 0.700, B the drawn 10 mm plate 1.07e7 at 0.613 (Systems Engineer 1.5 (b) re-check N3; tie plate and top joint returned to the Designer); the steel E and I load after the duplicate frame_upper keys were deleted (re-check N1, N2); 30-6060 models reported (1.117 / 1.208, Loftsman 1.5 (b) sign-off FIX 8)
```

10. Detail 1.5, Reported line, hanger fragment. Amends research/sean/cr_scratch/step1.5_engineer_spec.md item 8 New; apply after it. Supersedes research/sean/cr_scratch/step1.5_engineer_spec_fixes.md item 13, research/sean/cr_scratch/step1.5_designer_p2_recheck.md item 4 and research/sean/cr_scratch/step1.5_loftsman_p2_recheck.md item 2.
Old:
```
hanger stiffness struts only 25.4 and Loftsman 13.0 N/µm against 22.5
```
New:
```
hanger stiffness on the drawn stand-in (drop 722 to 20 mm node blocks, bottom nodes r 140), struts only 28.72 N/µm, six-DOF 28.37 on the drawn geometry, Loftsman 1.5 (a) geometry 13.0, against 22.5
```

Items standing unchanged from earlier files: research/sean/cr_scratch/step1.5_engineer_spec_fixes.md items 3, 4, 5 (superseded by research/sean/cr_scratch/step1.5_designer_p2_recheck.md item 3), 6, 11; research/sean/cr_scratch/step1.5_designer_p2_recheck.md items 1, 3, 5, 6.
