## Corrections to the brief

1. The fix pass gives SIBL-B1 and SIBL-B2 red as "errors (rf)". An import error on the pre-change tree shows the lint is absent; it shows no branch red. The red evidence used here is in section 1: R2 for SIBL-B1 (the P5f3 manifest gives 108 issues) and R3 for SIBL-B2 (branch deletion).
2. Hashes match the fix pass "After" column: check_sketch.py ac4ecbbfa66d, manifest.yaml c088ccb013f7, fast.yaml 8b78ddcba554, step15f5_fixtures.py 3798b1edeb82, sketch_common.py bf6e327d5990 (MEASURED).

## 1 Runs (MEASURED)

Scratch: `D:\Unleashed Robotics\_scratch\cutjig\open15\p5is\`. `live\` is a byte copy of docs/ and params.yaml. TMP and TEMP point at the D: tmp folder in every process. The C: Temp entry count is the same before and after (100). Nothing under docs/sketches was written.

| # | Run | Result |
|---|---|---|
| R1 | work\probe.py: sibling_lint on the live manifest against the record firings (wip controls_results.json) | 0 issues over 37081 pairs; reason_lint 0 |
| R2 | sibling_lint on the P5f3 manifest (p5f4\pre), same firings | 108 issues on 77 rows over 37123 pairs |
| R3 | SIBL-B2's plant (K6-B2 same_firing K6-B2b), run with the premise branch (line 1065) deleted | real lint 1 issue; branch deleted 0 issues |
| R4 | Live manifest with every same_firing stripped | 42 cross-matches surface. Each is one of the 42 admitted pairs: every admission covers a real collision, and no admission is spare |
| R5 | Premise per admitted pair | 42/42 contained at an equal count. 38 are equal text; 4 are prefix-contained (K9-B1 > B3, K7-B36 > B37 and B38, K7-B38 > B37) |
| R6 | `--controls --only "SIBL-*,RSN-*,K6-*,S1-1-*,S2-3-*" --jobs 12` | 30 controls; Z 10/10, B 20/20; 25.9 s wall; 155.1 control-seconds. work\sel.log |
| R7 | `--controls --manifest` with p5f4 swap\manifest.yaml (22 entries on sibling fixtures) | 0/22 pass on the wrong plant; 44.3 s. work\swap.log |

## 2 Findings

| # | Finding | Status | Measurement |
|---|---|---|---|
| NEW 1 | The split weakened the B match | **CLOSED** | SIBL-Z is clean over 37081 pairs (R1, R6). The pre-change manifest gives 108 issues (R2). The swap passes 0/22 on the sibling plant (R7). The 33 same_firing rows are exempt by declaration, each pair at its premise (R4, R5). |
| NEW 2 | Integer residue under the limit | **CLOSED** | K8-B118, B119, B109, K4-B29 and K8-B37 carry no count token (R1 print). K8-B37 keeps "outline has 4 vertices", the plant. |

NOTE 1. Two branches have no B: a same_firing id that is not a sibling B (line 1058), and a sibling with no firing (line 1063). Deleting either one is harmless. A mistyped id exempts nothing, because the exemption at line 1069 matches the real id, so the cross-match still fires. A B for each would be ceremony.

NOTE 2. When the entry's own row is missing from the record (line 1061), the admission is skipped unchecked and the sibling stays exempt. SIBL-Z reads the full record, which carries every B row, so this does not arise on a run of record. No action.

NOTE 3. SIBL-Z reads firings from the last full record (wip first). A reason edit is therefore tested against the firings of the previous run of record. The lag is one run of record, and the next full run catches it. This is the mutable-record dependency missed at 1.4 for DEPS. It is accepted here because firings are the lint's input by design. No action.

## 3 Signatures

| Item | Signature |
|---|---|
| sibling_lint, SIBL-Z, SIBL-B1, SIBL-B2 | SIGNED. SIBL-B1 red: R2. SIBL-B2 red: R3 (branch deletion). |
| `same_firing` admission (rule (h): premise, Z, B) | SIGNED. Premise: the entry's own firing is contained in the sibling's at an equal count. It is enforced at line 1065, and SIBL-B2 fails when that branch is removed (R3). All 42 pairs meet it (R5), and all 42 cover a real collision (R4). |
| Live-coupled plant tags (21 rows, fix pass section 2) | SIGNED as a declared cost. A key edit turns these rows red loudly; the alternative is a silent pass on a sibling plant, which is the SW-2 failure. On K4-B79, K5-B54, S1-4-B2, S4-2-B2 and S6-2-B3 the "plant" tag names an as-drawn value. The register of these rows is fix pass section 2. A key edit that turns one of them red has its cause there. |
| Rewrite of the 200 B rows (carried from P5f3, NOT SIGNED on NEW 1) | SIGNED. NEW 1 is closed. |
| Pruning | No control pruned. |

## 4 Gameplan lines to change

1. Detail 1.5, insertion after the Cross-review line (line 377 as read today). Apply after research/sean/cr_scratch/step1.5_engineer_redfirst_fixes4.md item 2.
Insert after:
```
Cross-review: The Loftsman (bevel apex, gear ratio arithmetic, pinion force resolution), The Topologist (pinion side and spin sense; up-thrust and torque loop order).
```
New:
```
1.5 (c) Software Engineer P5f4 sign-off (research/sean/cr_scratch/step1.5_software_engineer_p5f4_signoff.md): NEW 1 and NEW 2 closed; sibling_lint (SIBL-Z, B1, B2), the same_firing admission (42 pairs on 33 rows, premise met on all, SIBL-B2 red by branch deletion), the 21 live-coupled plant tags (declared cost) and the 200-row rewrite signed. Selected 30 controls, 30/30; swap 0/22 on the sibling plant.
```
