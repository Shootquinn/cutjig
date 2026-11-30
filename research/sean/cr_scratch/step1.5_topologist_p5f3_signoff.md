## Corrections to the brief

None. Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p5ht\ (flip.py, sketch_common.pre.py, sel.log). TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp.

## 1 Findings

| Finding | Verdict | Control or measurement (MEASURED) |
|---|---|---|
| TP-P5f2-1 (stand-in line count) | CLOSED | `stand_in_issue` counts Line2D under the row id in the Axes after the two-point test; text as raised. K5SI-B3 fires 2 (planted 2), one per line. K5SI-Z clean, B1 1, B2 6. Red on pre-change code: 0 (fixes3 rf). |
| TP-P5f2-2 (body_of entry tied to the body) | CLOSED | `body_axes_issues` compares theta, r, z, t of the hidden entry with `place.theta`, `[r_in, r_out]`, `[z_min, z_max]`, `half_width`. BODYAX-B4 (z - 300) fires 1 on ['z']. BODYAX-Z clean, B1 to B3 fire 1 each. Red on pre-change code: 0. |

The TOL_Z value form is not implemented. Expression equality alone is stricter than my text: it rejects an entry with equal values written differently and admits nothing my text rejects. BODYAX-Z is clean, so no live entry depends on the value form. Accepted as landed; `ba_shrink` (r, z) also differs by expression and is caught by the same test.

No class repeats. No new findings.

## 2 Signatures

| Rule | Verdict | Reason |
|---|---|---|
| Designer R1 stand-in strut admission (K5SI-Z, B1 to B3) | CO-SIGNED | One-centreline clause enforced (K5SI-B3 matches). `sc.STAND_IN_R1` flipped to "co-signed Topologist P5f3"; the two docstring and comment mentions of "pending" updated with it. No reader branches on the constant. |
| body_axes premise (BODYAX-Z, B1 to B4) | SIGNED | Only-main-Axes, omit-hidden and body-in-left-out-Axes clauses fire (B1, B3; B2 K8 text kept); entry tied to the row's place and z_rule (B4). |

## 3 Runs (MEASURED)

| Run | Result |
|---|---|
| `--controls --only "K5SI-*,BODYAX-*,K5REF-*" --jobs 9`, after the flip | 11 controls: Z 3/3, B 8/8, 0 mismatches; 30.6 s wall, 109.9 control-seconds. PARTIAL, not a record (wip/fixtures/controls_results_partial_20261130T141621Z_13628_0af38b.json) |

Repo edit: docs/sketches/sketch_common.py, three strings (constant at line 4430, docstring line 4434, comment line 4465). SHA-256 first 12: eaabc4286731 before, bf6e327d5990 after (MEASURED). LF kept (0 CR). No spec, key or drawing changed: no --stale or sN run.

## 4 Gameplan lines to change

1. Section "Harness checks", K5 row (line 170 as read today), fragment. Supersedes research/sean/cr_scratch/step1.5_engineer_redfirst_fixes3.md item 1.
Old:
```
a Line2D or Collection under the row's own id fails (TP1.1-9; Topologist P0T FIX 1);
```
New:
```
a Line2D or Collection under the row's own id fails (TP1.1-9; Topologist P0T FIX 1); 1.5 (c) R1, co-signed by the Topologist at P5f3 (STAND_IN_R1): a strut row carrying stand_in {callout, owner, retires} admits exactly one two-point Line2D per Axes (its node-to-node centreline; a second Line2D under the id fails each, Topologist TP-P5f2-1), premise the named row is a callout declared in that Axes leading to a stand-in strut, retired at the designed-hanger revision (Design Note 37 A12) (K5SI-Z, K5SI-B1 to B3); K5 on a section context whose record is not reflected returns one issue (Topologist 1.5 (c) N1, signed; K5REF-Z, B); a row's body_axes leave its body out of the main Axes only, with a not_drawn omit: hidden body_of entry whose theta, r, z and t expressions equal the row's place.theta, [r_in, r_out], [z_rule.z_min, z_max] and half_width (Designer 1.5 (c) N1; Topologist TP-P5f2-2, signed P5f3; BODYAX-B1 to B4);
```
