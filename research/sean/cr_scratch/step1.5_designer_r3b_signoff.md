## Corrections to the brief

1. The brief says to verify each new B red "on the pre-change tree (p9r3b scratch holds it)". The P9r3b fixtures call `sc.label_rules` (P9r3b item 3), so on p9r3b\pre_tree with the new fixtures copied in, SUBNOTE-Z, -B, -B2 and -PRE-Z end in "module 'sketch_common' has no attribute 'label_rules'" (MEASURED, logs\pre.log). On pre_tree, K2-B8 is clean (red) and SLICE-Z fires (red). To show SUBNOTE and K2-B8 red, I deleted the branch on a copy of the live tree: the `if SUBNOTE_ON and noted:` clause set to `if False:`, and the `expr` removed from `drill.kerf_standoff_jig` (logs\del_sketch_common.diff, logs\del_proposed_params.diff).

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p9r3bdes\ holds logs\pre.log, logs\post.log, logs\del.log, the two deletion diffs and s6_r4_note.png (a crop of the live wip\s6_ring_gear_r4.png, rows 1560 to 1700, columns 2600 to 3900). TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp, with PYTHONDONTWRITEBYTECODE=1, python -B and MPLBACKEND=Agg. The three tree copies were removed after the runs. No live file was written except this sheet, and git was not run. Python PID 11280, which was running when I finished, is not from these runs and was left alone.

Runs (6 jobs, `--only`; no full `--controls`):
- Live copy: `--only SUBNOTE,K2-B8,K2-Z2,SLICE,RPT` gave Z 7/7, B 10/10, sibling_lint 0 over 40 pairs, 97.3 s (MEASURED, logs\post.log).
- Branch-deleted copy: `--only SUBNOTE,K2-B8,K2-Z2` gave Z 3/3. SUBNOTE-B, SUBNOTE-B2 and K2-B8 were each clean, 0 of 1 planted (red) (MEASURED, logs\del.log).
- pre_tree: K2-B8 clean (red). SLICE-Z fires. SLICE-B fires 4 of 4 on the pre-change code, so SLICE-Z is the pair's red control (MEASURED, logs\pre.log).

## 1 Findings

| Finding | State | Evidence |
|---|---|---|
| FIX W1, sub-artist note form has no reader | **CLOSED** | sketch_common.label_rule_issues l.770 to 784: for each sub-artist block with `note` that is drawn, at a pose where its row applies and the figure note is drawn, `label_template_text(note, P)` must appear exactly once in the figure texts. SUBNOTE-Z is clean on live S3 r12 and S4 r6. SUBNOTE-B (S3 note line removed) fires 1. SUBNOTE-B2 (S4 liner figure only) fires 1. SUBNOTE-PRE-Z is clean (MEASURED, post.log). With the branch deleted, B and B2 are clean (MEASURED, del.log). |
| FIX K1, S4 `advance` text contradicts its value | **CLOSED** under Design Note 40 R2 (which replaced my no-numbers text) | The s4_spec l.127 text opens with the params-kerf basis (106.369, pole 34.93, "until Step 4c") and names the jig kerf line at 70. wip\s4_summary_r6.md l.38 (value) and l.57 (text) agree on every number: least slice 76.44 / 56.02; 0.75 m stub 177.27 / 197.69; carrier 379.77, 226.68, 2 slices, 160.00; 100 mm stub 17.27 / 37.69 (MEASURED). Each stub is larger at the surface than on the axis, so the dish is the right way round. checks_s4.slice_numbers l.91 and 93 read params `drill.kerf_standoff` and `drill.dome_pole_offset` only. SLICE-Z is clean and SLICE-B fires 4 (MEASURED, post.log). The S4 kerf line (s4_spec l.698 to 705) still reads `drill.kerf_standoff_jig`. |
| FIX K2, `drill.kerf_standoff_jig` copies `drill.head_length` | **CLOSED** | proposed_params.yaml l.16 carries `expr: "drill.head_length"`, value 70, ASSUMED. K2-Z2 is clean and K2-B8 (value 71) fires with "1.00 apart" (MEASURED, post.log). Without the expr, K2-B8 is clean (MEASURED, del.log and pre.log). |
| N2, hidden-node line prints the row id | **CLOSED** | My crop of live s6_ring_gear_r4.png reads "hanger strut (stand-in) 90-150 bottom node hidden behind the outer barrel at u 70.0, z_S 363.34" (MEASURED, s6_r4_note.png). s6_ring_gear.hidden_nodes l.224 and 225 build it from the row `name` and the angles in the row id. |
| N1, kerf arithmetic (to the Loftsman) | Ruled by Design Note 40 R2 | Not re-argued. The face-radius conflict goes to M2 and Quinn's batch 4. |

No class repeats.

### New findings introduced by P9r3b

None at FIX level.

**N3 (NOTE, to Step 4c).** Under Design Note 40 R2 the `advance` text repeats the slice numbers that slice_numbers computes. No check holds the text equal to the value: RPT checks only that a value exists. Today the two agree (above). When Step 4c re-bases the kerf, the text keeps the 106.369 numbers until someone edits it by hand. That is the K1 class again, so it belongs on the Step 4c re-base list.

**N4 (NOTE).** The SUBNOTE clause fires for k != 1, but its B controls plant only k = 0. A doubled note line (k = 2) has no B. Today S3 and S4 append the line once per pose, so the case does not arise. Add a doubled plant (SUBNOTE-B3) at the next touch of the family. The run of record does not need it.

## 2 Signatures

| Rule / item | Signature |
|---|---|
| SUBNOTE clause of K4 (W1), controls SUBNOTE-Z, -B, -B2, -PRE-Z, SUBNOTE full_only in fast.yaml | **SIGNED** (B red by branch deletion, MEASURED) |
| Sub-artist note form (`note {template, keys}`, `sub_note_lines`) for S3 F5 and S4 F2, withheld at r3 | **SIGNED**. It now has its reader. |
| `drill.kerf_standoff_jig` expr `drill.head_length`, K2-B8 | **SIGNED** |
| S4 `advance` text and source on the params kerf (K1, Design Note 40 R2); S4 r6 record (pixels = r5) | **SIGNED**, with N3 to Step 4c |
| S6 hidden-node wording (N2), S6 r4 note line | **SIGNED** |
| slice_numbers basis, SLICE-Z / SLICE-B | Loftsman signs. From the values side: consistent with the S4 r6 text. |

## Gameplan lines to change

1. Progress Log, insert after line 708.
Insert after:
```
| 1.5 | 2026-12-02 | P9r3b (Engineer, `step1.5_engineer_revision_r3b.md`): SWE FIX 1 (TXCL-Z2, TXCL-B2 by deletion of the `_inside_axes` exemption), FIX 2 (TXCL-B 10 px, TXCL-Z 14 px; sweep pins the rule to 10 to 13.5), FIX 3 / Design Note 40 R1 (`label_rules(spec)` scopes LABEL_WITH and LABEL_POSES on place_plan_labels, place_labels, k4, k4_np, leader_drawn_issues, leader_issues; DRAW-Z3 red pre-change, DRAW-B7); Designer W1 (K4 sub note, SUBNOTE-Z, -B, -B2, -PRE-Z; red pre-change), K2 (`drill.kerf_standoff_jig` expr `drill.head_length`, K2-B8 red pre-change), K1 and LF1.5r3-1 / Design Note 40 R2 (slice_numbers back on params kerf and pole, advance text says so; SLICE-Z red pre-change, SLICE-B), N2 (S6 note names "hanger strut (stand-in) 90-150"). TP1.5r3-1 deferred. Re-planted K4-B38, K4-B52 (pre-existing since P9r3), FAST-B4 39 to 41. S4 r6 14/14 (pixels = r5), S6 r4 19/24 (stale certifiers; one note line changed); S1 r13, S2 r14, S3 r12 pixels unchanged (cmp), not redrawn. `--fast` 148.6 s, 1254.5 control-seconds, 0 mismatches; touched `--only` runs matched; scratch acceptance S6 r4 24/24. Next: sign-offs (SWE, Designer, Loftsman), run of record. |
```
New:
```
| 1.5 | 2026-12-02 | P9r3b Designer A re-check (`step1.5_designer_r3b_signoff.md`): closed W1 (SUBNOTE; B, B2 red by branch deletion), K1 (S4 advance text and value agree on the 106.369 basis, Design Note 40 R2), K2 (K2-B8 red without the expr), N2 (S6 r4 note line); no class repeats, no FIX. Signed the SUBNOTE clause, the sub-artist note form, the kerf_standoff_jig expr, the S4 advance text, the S6 hidden-node wording. NOTE N3: the advance text repeats slice_numbers values with no equality check (to the Step 4c re-base list); N4: SUBNOTE has no doubled-line B (SUBNOTE-B3 at the next touch). `--only SUBNOTE,K2,SLICE,RPT` Z 7/7, B 10/10. |
```
