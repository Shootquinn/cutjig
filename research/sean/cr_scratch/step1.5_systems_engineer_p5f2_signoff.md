## Corrections to the brief

None. Controls of this sign-off (MEASURED, D:\Unleashed Robotics\_scratch\cutjig\open15\p5gy\sel.log; wip\fixtures\controls_results_partial_20261130T130336Z_18028_fc2aad.json): `--controls --only "S6-4-*,S6-7-*" --jobs 12`: Z 2/2, B 13/13, 0 mismatches, wall 30.9 s. Red evidence for the two new Bs is taken from the P5f2 dry-run tables (rfs tree, pre s6_spec), as the orchestrator directs.

## 1 Findings

| Item | Verdict | Control or measurement |
|---|---|---|
| FIX 4 a, b (weight parallels, class repeat at P5) | CLOSED | s6_spec l.2588-2589 and l.2596-2597: screw_x\|anchor_bearing_x on "S3 record anchor_bearing_c\|screw_c (SYM)", anchor_bearing_x\|anchor_x on "anchor_bearing_c\|anchor_c (SYM)" (DECLARED). The collapsed cover-face links are gone from the weight chain. S6-4-Z clean, 43 links, a and b paths listed (MEASURED). S6-4-B6 fires 3 of 3: c link and both SYM parallels "not certified (pair anchor_bearing_c\|screw_c absent)" (MEASURED); on the pre spec it fires 1 (P5f2 table, MEASURED by The Engineer). The stall_down a, b links (l.2611, 2618) keep the S3-3 segment certifier; that is the cover face in its own sense, correct. |
| l.2531 note | CLOSED | Now l.2562: "12 x M6 in tension, heads on the flange top" (DECLARED), matching the flange_bolts neighbour (l.376, l.587). |
| FIX 1 (F2 roller stud) | CLOSED | roller_stud_c row (l.735), D12 shank tip + 81.5 to 108.5, lock nut AF 19 x 8 (Designer V1, ASSUMED). Lateral chain l.2658-2659: roller_c\|roller_stud_c journal, roller_stud_c\|roller_carrier_c fastened. spec_fixes / s6_fixed absent from fixtures (grep, MEASURED). S6-7-Z on s6_live clean, 28 links (MEASURED). S6-7-B6 fires 2 of 2, both stud links "not both drawn" (MEASURED). |

Class repeats: none open. New findings from the fix pass: none.

## 2 Signatures

- Anchor segment (FIX 4), all three paths: SIGNED.
- F2 link form (FIX 1): SIGNED.
- S6-4 (weight) chain: SIGNED.
- S6-7 (lateral) chain: SIGNED.
- TP1.5c-7 link text with the l.2531 amendment: SIGNED.

## Gameplan lines to change

1. Detail 1.5, insertion after line 376. Supersedes research/sean/cr_scratch/step1.5_systems_engineer_p5_recheck.md item 1.
Insert after:
```
Check rows S6-1 to S6-5 above are the pre-12.1 set and are rewritten at 1.5 (b) per STOP S6-A item 5
```
New:
```
1.5 (c) Systems Engineer check (research/sean/cr_scratch/step1.5_systems_engineer_redfirst_check.md; re-check step1.5_systems_engineer_p5_recheck.md; sign-off step1.5_systems_engineer_p5f2_signoff.md): a load link through an in-plane part not drawn is drawn as a row (motor17_shaft_c; motor_shaft_c joins the torque and iris chains; roller_stud_c carries the lateral chain, S6-7-B6), each motor a stator row, a shaft row and one declared rotor-to-stator link; the anchor segment is four S3 record links in weight (c path and the a, b SYM parallels, S6-4-B6), stall_up and lateral moment; a declared-kind link carries no record certifier (lint); S3-1 case-flag lint one B per branch, static_lateral on loads tension_per_screw; S3-3 fails on a missing form. S6-4, S6-6, S6-7 and S6-9 chains signed.
```
