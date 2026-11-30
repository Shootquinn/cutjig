# Step 1.5 (d) Software Engineer inputs to the S6 r1 iteration, round 3 (P6k-swe)

## Corrections to the brief

1. **Eight of the eleven controls over 60 s waited on one S6 build or were one S6 build.** Warm, on a cached copy, STUB-Z takes 0.03 s, K4UNPL-Z 2.72 s, K4UNPL-B 2.81 s, CALL-Z 0.22 s, PLC-Z 1.3 s, ARROWV-Z 1.45 s and RHUB-Z 0.01 s (MEASURED, logs\try_b2.log). Their recorded seconds are a wait on another worker's S6 build, which build_seconds does not count. CALL-B3, STUB-B, PLC-B, ARROWV-B and RHUB-B each make their own S6 build (`_s6_build` or `fresh="build"`).
2. **BUDGET-Z and BUDGET-B1 are S2 judge-on builds.** The cheap record drawing ("script s2") is built with NP_PLACER False and carries no budget flags, so it cannot serve as the BUDGET Z.
3. **The S4 bore column as given fails its premise on 2 of the 3 labels it places** (item 2).
4. **The machine was shared during my first runs** (p6kdes and p6ktop processes). It was idle for fast_c, bore_on2 and the verd re-run (no other python.exe, MEASURED).

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p6kswe\ tree (items 1 and 3), treeB (item 2), pre (live copy), tools\ (fast_tier.patch, bore_column.patch, emul_prior.py, bore_dry.py, verd.py), logs\. TMP and TEMP were on D:, and PYTHONDONTWRITEBYTECODE=1 for every process.

## 1 Fast tier (257.7 s, 1909.9 control-seconds)

| # | Value or rule | Dry run (tree, 12 jobs, MEASURED) | Engineer applies |
|---|---|---|---|
| 1.1 | **BUDGET: full_only.** Reason: the least-time Z needs a judge-on S2 or S1 build (BUDGET-Z 139.8 s at 12 jobs; BUDGET-Z2 is S1 94 s alone). The flags move only when the plan-placer code changes. The family runs at the runs of record. FAST-B4 is re-planted to 4 ("BUDGET has no Z / no B" added). | FAST-Z clean; FAST-B4 4/4; FAST-B5 1/1. | fast.yaml `full_only.BUDGET`; drop BUDGET-Z, BUDGET-B1 from fast; manifest FAST-B4 planted 4, reason + the two BUDGET texts. |
| 1.2 | **Build-time S6 Bs off the fast list.** The fast tier gets copy plants on the cached S6 drawing (`s6_script(fresh=True)`), which judge the same check branch. CALL: CALL-B2 (an existing B, a cached copy) in place of CALL-B3. New: STUB-B2 (every `_sc_stub_at` point +10 u; 3, same_firing with STUB-B both ways, identical firing), ARROWV-B2 (load_stall_down in section_full +400 u, both ends out; planted 2), RHUB-B2 (pinion_c `vertices.hub_h` + 1.5 on the copy's spec; 3, "in Axes section_full against vertices.hub_h"), PLC-B2 (first score-0 section label's xy to the view corner; 1, "drawn leader ends" / "off its part (K4 p"). STUB-B, ARROWV-B, RHUB-B, PLC-B and CALL-B3 stay in the full set. | Warm: 0.24 to 2.17 s each. Branch deletion: ARROWV-B2 0 with ARROW_VIEW_OFF, RHUB-B2 0 with HUB_LINT_OFF (logs\red_del.log). `--only` on the ten STUB, ARROWV, RHUB, PLC and CALL Bs plus FAST-Z, B4, B5 and RSN-Z: 14/14 match, sibling_lint 0 over 18 pairs (logs\sibl_only2.log). | step15e_fixtures: stub_b2, arrowv_b2, rhub_b2, plc_b2 as in tools\fast_tier.patch; four manifest rows; fast.yaml swaps. |
| 1.3 | **A wait counts as build.** `_disk_blob`: the time a worker waits on another worker's lock is added to BUILD_SECONDS. prior_seconds (seconds − build_seconds) then submits the warm S6 controls last. PREBUILD_KEYS gains "s6 script" (builders.prebuild calls step15d_fixtures.s6_script), and prebuild runs on --fast as well as on the record run. | fast_a (1.1 and 1.2 only): 192.0 s, 1608.3. fast_b (1.3, order from the P6c full record): 204.8 s, 1468.5. fast_c (order from a record carrying fast_b's wait-inclusive build_seconds, emulated by tools\emul_prior.py): **177.8 s, 1184.9**, Z 92/92, B 94/94, smoke 5/5, sibling_lint 0. Over 60 s: CUTC-Z 114.5 (83.9 waiting on S6), RHUB-Z 67.8 (67.3 waiting). | check_sketch PREBUILD_KEYS and the prebuild condition; builders._disk_blob wait accounting and prebuild "s6 script". The first --fast after landing runs at about fast_b until the pre-M2 run of record rewrites build_seconds. |
| 1.4 | **Budget.** Control-seconds ≤ 1400 holds (1184.9). The wall floor is the S6 script prebuild (97.6 s at 12 jobs; 67.5 s and 95.2 s alone, MEASURED) plus its dependents. Wall budget 180 s at 12 jobs until the S6 build is ≤ 60 s alone. That is a placer-speed item (judge per-call cost; P6b measured 37.7 s), not a tier move. | 177.8 ≤ 180. | fast.yaml header and FAST_WALL_MAX 180. |

Disposition of the 11 controls: BUDGET-B1, BUDGET-Z full_only (1.1). CALL-B3, STUB-B, PLC-B, ARROWV-B, RHUB-B out of fast, replaced by copy plants (1.2). K4UNPL-Z, K4UNPL-B, STUB-Z and CUTC-Z stay, since warm they run 0.03 to 30.7 s (1.3).

## 2 S4 bore column (Designer P6j-des 1.11)

| Value or rule | Dry run (treeB, carrier figure, MEASURED, logs\bore_off.log, bore_on2.log) | Engineer applies |
|---|---|---|
| `place_plan_labels(bore=)`: a third column from `section_figures[].bore_column {u_text, z, rows}`. Text ha left at u_text, stacked in z. Candidates are the "right" anchors with u < u_text, offered first. Values: u_text −45, z_S 105 to 170, rows collet, slits, collar, washer, core_seat. | S4 K4 30 to 27. Placed in the column: collet (no longer unplaceable), collar and core_seat (still unplaceable, at the least score). slits and washer take no column candidate. Premise (text box inside u −45 to −5, ≥ one line 2.17 mm from part ink): collet holds (u −45.0 to −33.9, 5.50 mm). core_seat (box to u +1.1) and collar (to u +4.0) cross the box edge and u = 0; their texts are 46 and 49 mm against a 40 mm column. | Not landed. Returned to the Designer: shorter label texts for collar and core_seat, or a box with u_text and width set from the measured text widths. On a passing box: the column (tools\bore_column.patch) with a premise check BORE-Z / BORE-B (text box inside the declared box, ≥ one line from part ink), and the liner figure's box. |

## 3 fixtures/s6_verd_issues.json

Signed. Re-recorded from the live tree to scratch (tools\verd.py, logs\s6_verd_rerec.json): byte-equal to the live file (bb485bc50ae2). K4 22, K5 0, K6 0, K7 50, K8 332; new 0, gone 0 (MEASURED). Against P6b: −1 K4 (drill_bush_in_c label null, Designer 1.1); +1 K8 (carrier_screw_c inside roller_stud_c, section_full), a fixture shortcut under the K8 verdict comment ("renderer conventions"). S6-VERD and S6-VERD-B match in fast_a, fast_b and fast_c.

## 4 P6c harness against my r1b text

| Item | Status |
|---|---|
| N1F (1.1) | As written. judge `only=`; `_n1f_issues(stop_first)`; N1F-B builds before N1F_FLIP. |
| CALL (4.1 to 4.4) | As written, with the Designer's stub_at first in the anchor list. The leg fallback is cands[0] at score 1000 when every candidate fails an existing rule or crosses a placed leader, which is rule 1.5. CALL-B1 fires 3 (three callouts), where r1b expected 1. Correct: every callout lost its own artist. |
| HELP-Z (3.1 to 3.3) | As written. Spec rectangles, u ≥ 0, capture_end, tip-relative, coordinate compression, HELP_TOL 1e-6; B1 and B2 counts equal r1b. |
| SIBL (5.1 to 5.3) | As written. Run post-pass, exit 1 on an issue, partial-run skip counted untested, frozen K6 rows, SIBL-RUN-B full tier only. |
| K4 (b) unplaceable legs | As written (Designer C1). The fallback leg of an unplaceable label, callout legs included (`@` partition), joins the crossing test; K4B_SKIP_UNPL restores the skip. |

## Gameplan lines to change

1. Detail 1.5, after the line beginning "1.5 (c) Software Engineer P5f4 sign-off" (line 400; after the P6i-swe, P6, P6b, P6j and P6c lines once applied).
Insert after:
```
1.5 (c) Software Engineer P5f4 sign-off (research/sean/cr_scratch/step1.5_software_engineer_p5f4_signoff.md): NEW 1 and NEW 2 closed; sibling_lint (SIBL-Z, B1, B2), the same_firing admission (42 pairs on 33 rows, premise met on all, SIBL-B2 red by branch deletion), the 21 live-coupled plant tags (declared cost) and the 200-row rewrite signed. Selected 30 controls, 30/30; swap 0/22 on the sibling plant.
```
New:
```
1.5 (d) Software Engineer inputs round 3 (research/sean/cr_scratch/step1.5_software_engineer_draw_r1c_inputs.md): fast tier 257.7 s was one S6 build waited on by 4 controls, 5 build-time S6 Bs and 2 S2 judge builds; BUDGET full_only, copy-plant Bs STUB-B2, ARROWV-B2, RHUB-B2, PLC-B2 and CALL-B2 in fast, lock waits counted as build, s6 script prebuilt on --fast: dry run 177.8 s, 1184.9 control-seconds, all match; wall budget 180 s until the S6 build is under 60 s. S4 bore column dry run K4 30 to 27, premise fails on collar and core_seat (text wider than the 40 mm box): returned to the Designer. s6_verd_issues.json signed (re-record byte-equal). P6c harness matches r1b on N1F, CALL, HELP-Z, SIBL, K4 (b).
```
