## Corrections to the brief

None. The fix pass's Correction 2 holds: the Designer's heel-edge text (R + a_p sin(gamma_p) against the heel edge) and my expression (heel edge - a_p sin(gamma_p) against R) are one inequality, with one term moved across it.

Runs (TMP and TEMP on D:; scratch D:\Unleashed Robotics\_scratch\cutjig\open15\p5rl):
- live.
- rf = a copy of docs/sketches with checks_s2.py and s2_spec.yaml taken from the pre-change copy (p5f\pre). Every other file is live. checks_s6.py, s6_spec.yaml, proposed_params.yaml, manifest.yaml and s6_fixtures.py are byte-identical to live.
- Logs: live_s23.log, rf_s23.log, rf_s6.log.

## 1 Findings

| Finding | Status | Evidence |
|---|---|---|
| FIX 1, S2-3 premise and expression | **CLOSED** | See section 2. |
| FIX 2 (a), S6-8 `drawn_box_ring` text | **CLOSED** | s6_spec l.2450 reads "torque term 0.071, rule sum 0.335, reported; FE = Loftsman closed form, 1.5 (c)". S6-8-Z reason: "lateral term 0.263 ... torque term 0.071, sum 0.335 (reported)" (MEASURED, rf_s6.log). |
| FIX 2 (b), `designer_steel_tube` text | **CLOSED** | l.2449 reads "torque term 0.059 / 0.061 ... (FE at fixed tops, L 1975.40 / 1987.40; sum 0.277 / 0.282)". This matches my table: 0.0593 / 0.0605, sum 0.2772 / 0.2824 (DERIVED). |
| FIX 2 (c), S6-8 B[1] text | **CLOSED** | l.2454 reads "30-6060 columns (lateral term 1.054 at the box ring 5.12e8 against 0.30)". S6-8-B2 reason: "lateral term 1.054 mm at park" (MEASURED). |
| FIX 2, the s6_guide_deflection and top_restraint_min texts | **CLOSED** | l.135 and overlay l.326 read 0.071 / 0.335 at the box ring and 0.059 / 0.061 at fixed tops. |
| FIX 3, S6-2 B[2] text | **CLOSED** | l.2400 reads "tip-line apex miss 5.71 on the drawn corners". S6-2-B3 reason: apex 1147.05 against 1141.340, miss 5.71 (MEASURED). |
| NOTE 1, `apex_estimates` (iii) | **CLOSED** | l.2401: "(iii) reads the apex key through pinion.axis_above_ring_top (design identity, pinion axis = apex) and tests the drawn pinion pitch line". |
| NOTE 2, torque basis (10 N m core hold against 20.1 N m running) | **OPEN** (a note, no gate) | The S6-8 rule names delta_rot(10 N m). The premise does not record that the rule uses the core holding torque and not Quinn's running torque of 20.1 N m. At 20.1 the term is 0.1435 and the sum 0.407 (DERIVED). The note went to the Systems Engineer and the fix pass carries no line for it. It is not a class repeat, because it is a reported quantity and no rule was raised. |
| NOTE 3, one column height | Informational | No action asked. |

S6-8 at the premise floor: S6-8-Z2 reads lateral 0.300 and torque 0.081 at 2.47e8 (MEASURED). My table gives 0.3000 / 0.0813 (DERIVED). **Agree.**

## 2 S2-3 rule as written (orchestrator note)

Spec, s2_spec l.78: six pinions (pinion_a to c, iris_pinion_a to c), `pitch_r: "gear.pitch_diameter / 2"`, `heel_offset: "pinion.addendum * sind(pinion.pitch_angle)"`, tol 0.05.

Code, checks_s2.s2_3 l.133 and l.148: `off` is evaluated from the spec, and `r = math.hypot(*hp) - off`. This is my expression.

The docstring, module text and SOURCES carry the Designer's geometry (heel edge = Gleason blank back face at R + a_p sin(gamma_p)). CRLF is kept.

Hand arithmetic (DERIVED):
- pinion.pitch_angle = 90 - atan(96/16) = 9.462 deg. sin 9.462 = 0.16440. Back-cone offset = 5.064 x 0.16440 = **0.8325**.
- Z: the heel edge sits at pinion.r_heel 168.832. 168.832 - 0.8325 = **167.9995**, which reads 168.000.
- B1: the heel edge sits at gear.od / 2 = 168.3185. 168.3185 - 0.8325 = **167.486** (167.49), off -0.51.
- B2: the heel edge sits at gear.pitch_diameter / 2 = 168.000. 168.000 - 0.8325 = **167.1675** (167.17), off -0.83.

| Control | Live (MEASURED, live_s23.log) | Pre-change checks_s2 + s2_spec (rf_s23.log) |
|---|---|---|
| S2-3-Z | clean: all six pitch points at 168.000, within 0.000 | fires: three pinions at 168.83, off +0.83 |
| S2-3-B1 | fires 6 of 6 (planted 6), reason 167.49 | fires 3, at 168.32; reason lacks |
| S2-3-B2 | fires 6 of 6 (planted 6), reason 167.17 (off -0.83) | **clean, 0 issues: red** |

All six pinions are covered. The iris pinion rows (s2_spec l.1261 ff.) place r_in pinion.r_toe_tip and r_out pinion.r_heel + hub, so they share the trapezoid and the heel key. S2-3-Z reads iris_pinion_a to c at 168.000.

B2 is registered in fast.yaml (l.54) beside B1. The builder is step15cf_fixtures.s2_3_b2 (`pinion.r_heel` = gear.pitch_diameter / 2), as I wrote it. My FIX 1 named builders.py. The builder body is the one I wrote.

The fix pass's gameplan item 1 supersedes my item 1. Its row text agrees with the rule as coded. **Accepted.**

**NOTE 4.** The iris pinions mesh with the iris bevel, but S2-3 checks them against `gear: drill_bevel` (presence only) and `gear.pitch_diameter`. Both bevels share the gear keys today: `gear.heel_tip_r` reads "both bevels", and the iris apex is the only separate key. If the iris bevel is ever given its own pitch key, S2-3 must read it for the iris pinions. No action at this revision.

## 3 Signatures

- **S2-3 corrected premise and expression: SIGNED.**
  - The rule is in the spec and the code as I raised it, with six pinions.
  - Z is green on the live tree.
  - The new B2 fires 6 of 6 live and is clean on the pre-change checks_s2.py and s2_spec.yaml (red-first shown).
- **S6-8 torque term and sum (text to the FE basis): SIGNED.**
- **S6-2 (FIX 3 text, NOTE 1 text): SIGNED.**

New findings from the fix pass: none.

Runs: `--only "S2-3-*"` live gave Z 1/1, B 2/2 in 39.6 s. `--only "S6-2-*,S6-8-*"` on rf (S6 files identical to live) gave Z 4/4, B 10/10 in 26.3 s (MEASURED).

The live `--only` run writes docs/sketches/wip/fixtures/controls_results_partial.json, which is shared by every concurrent run. A later run by another agent overwrote it (MEASURED). The console log is the evidence of record for my live run.

## Gameplan lines to change

1. Detail 1.2 table, row S2-3 (line 295 as read today). Concurs with research/sean/cr_scratch/step1.5_engineer_redfirst_fixes.md item 1, which supersedes research/sean/cr_scratch/step1.5_loftsman_redfirst_check.md item 1. No new text.

Items 2 and 3 of research/sean/cr_scratch/step1.5_loftsman_redfirst_check.md (Design Note 37 torque-term and box-ring fragments, now line 877 as read today) stand unchanged. Their Old fragments still match.
