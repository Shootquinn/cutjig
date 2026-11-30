## Corrections to the brief

1. `sketch_common.py` is no longer at the fix-pass "After" hash. It reads bf6e327d5990, not eaabc4286731 (MEASURED). The difference is the Topologist's flip, `STAND_IN_R1 = "co-signed Topologist P5f3"`, at line 4430. check_sketch.py (a9ad8d3cfc35) and manifest.yaml (6ea37f0035c6) match the fix pass (MEASURED).
2. The fix pass says each split piece "cannot change the match status". That holds for the control's own firing. On 22 rows it is not true against sibling plants (NEW 1).

## 1 Runs (MEASURED)

Scratch is `D:\Unleashed Robotics\_scratch\cutjig\open15\p5hs\`. `live\` is a byte copy of docs/sketches and params.yaml. TMP and TEMP were set to the D: tmp folder in every process. C: Temp held 67 tmp/sel/lock entries before and after, so this pass added none. Nothing under docs/sketches was written.

| # | Run | Result |
|---|---|---|
| H1 | `--controls --only "RSN-*,K6-*,S1-1-*,S2-3-*,S4-2-*" --jobs 12` on `live\` | 33 controls; Z 10/10, B 23/23; 26.3 s wall; 170.6 control-seconds. work\sel.log |
| H2 | `--controls --manifest manifest_swap.yaml`: K6-B2's entry run on K6-B2b's fixture (core 100 low), once with the P5f3 reason and once with the P5f2 reason, "off 60.00" tagged plant | P5f3 reason: match **yes**. P5f2 reason: match NO. Observed text: "... off 100.00". work\swap.log |
| H3 | work\xm.py: each of the 200 rewritten B reasons tested against the observed text of every other B in its check (P5f2 full run, wip controls_results.json) | 22 rows now match a sibling's firing; under the P5f2 reasons 18 of them matched none. work\xm.log |
| H4 | work\lint_probe.py on the live manifest | 648 B rows, every reason a list. Decimal tokens the lint regex skips: 14, all inside finding ids (TP1.1-9, TP1.4-x). Integer tokens: 159 on 126 rows. work\probe_live.log |

## 2 Findings

| # | Finding | Status | Measurement |
|---|---|---|---|
| FIX 5 | Live absolute values in B reasons | **CLOSED** | RSN-Z is clean on the live manifest, and RSN-B1 and RSN-B2 match (H1). GROOVE-B3, K7-B20, GROOVE-B and S6-5-B6 now carry relative text. H4 finds no untagged decimal measurement. |
| NEW 1 | The split weakened the B match | **OPEN** (class SW-2, 1.0: a B matches its reason and planted count; this is a new instance, and the orchestrator rules) | In 22 rewritten rows the reason now matches a sibling plant's firing (H3): K6-B2 / B2b ("core_500" only), S1-1-B1 / B2 ("mm against ["), S2-3-B1 / B2, S4-2-B2, S1-4-B2, S6-2-B3, S6-8-B2, B4, B5, K4-B62, K4-B79, K5-B12, B54, B60, B69 to B71, K8-B27 and K8-B40. H2 shows the cost: K6-B2 now passes on the 100-low plant it was written to tell apart from. The remedy keeps one distinguishing piece per row: the plant delta tagged plant (for example "off 60.00" and "off 100.00"), a key name, or a branch label. Each restored row is re-run against its sibling's fixture, as in H2. |
| NEW 2 | Integer residue under the limit | **OPEN**, minor, folds into NEW 1 | Five B reasons carry live integer counts that a geometry edit moves: K8-B118 "203 of 203 samples", K8-B119 "19 of 53 samples", K8-B109 "18 of 18 samples", K4-B29 "210 candidate(s)", K8-B37 "the union boundary 12". |

NOTE 1. The regex skips a decimal number followed by a letter or a full stop, such as "3.130mm" or "3.130.". No format spec in the harness emits either form. A grep for a `:.Nf/g` field followed by a letter or a dot finds 0 hits (MEASURED). No action.

## 3 Signatures

| Item | Signature |
|---|---|
| reason_lint rule (premise: no live absolute measurement in a B reason) | SIGNED |
| Tag set: plant, threshold, frozen | SIGNED. Tags are self-declared, and checking a plant tag against the fixture is ceremony. I spot-read all 17 threshold tags (check constants and gated limits) and all 25 frozen tags (synthetic fixture geometry, and the H1-B3 r4 record). Every one is what its tag says. |
| Exit-2 refusal | SIGNED. `controls()` is the only reader of the manifest (check_sketch.py lines 1030 to 1036). The lint runs before the --changed, --only and --fast selection, so every run kind is refused. |
| RSN-Z, RSN-B1, RSN-B2 | SIGNED. The red evidence is p5f3 red_rf.log. |
| Rewrite of the 200 B rows (rewrite_report.json) | NOT SIGNED: NEW 1. The other 178 rows and every tag are accepted. |
| Integer-token limit | SIGNED as a declared limit. The integer tokens are mostly theta values, design-note numbers, key values (940, 1350) and plant counts, so linting all 159 is ceremony. The five live counts in NEW 2 are rewritten with NEW 1. |
| Pruning | No control pruned. |

## 4 Gameplan lines to change

1. Detail 1.5, insertion after the Cross-review line (line 377 as read today). Apply after research/sean/cr_scratch/step1.5_engineer_redfirst_fixes3.md item 3.
Insert after:
```
Cross-review: The Loftsman (bevel apex, gear ratio arithmetic, pinion force resolution), The Topologist (pinion side and spin sense; up-thrust and torque loop order).
```
New:
```
1.5 (c) Software Engineer P5f3 sign-off (research/sean/cr_scratch/step1.5_software_engineer_p5f3_signoff.md): FIX 5 closed; reason_lint, tag set (plant / threshold / frozen), exit-2 refusal, RSN-Z, B1, B2 and the integer-token limit signed. Rewrite of the 200 B rows not signed: 22 rewritten reasons also match a sibling plant's firing (K6-B2 passes on K6-B2b's plant), open in class SW-2 for the orchestrator's ruling; five live integer counts (K8-B118, B119, B109, K4-B29, K8-B37) ride with it. Selected 33 controls, 33/33.
```
