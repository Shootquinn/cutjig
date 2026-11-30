## Corrections to the brief

None. Controls of this re-check (MEASURED, D:\Unleashed Robotics\_scratch\cutjig\open15\p5ry\sel.log, fast.log): `--controls --only "S6-3-*,S6-4-*,S6-6-*,S6-7-*,S6-9-*,LINT-*,S3-1-*,S3-3-*" --jobs 12`: Z 8/8, B 57/57, 0 mismatches, 50.9 s. `--controls --fast --jobs 12`: Z 66/66, B 67/67, smoke 5/5, 0 mismatches, 83.6 s.

## 1 Findings

| FIX | Verdict | Control or measurement |
|---|---|---|
| 1 F2 roller stud | OPEN | Not applied; values with The Designer. Live s6_spec l.2625 still reads roller_c\|roller_carrier_c fastened, 3.00 apart in section_full (Engineer, MEASURED); S6-7-Z runs on spec_fixes F2. Same finding, not a repeat. |
| 2 F3 NEMA 17 shaft | CLOSED | motor17_shaft_c row; iris chain l.2652-2653 stator-to-shaft declared + shaft-to-coupling fastened; motor/coupling neighbours G, g_min 6 (Designer value, accepted). S6-9-B5 fires, 1/1 (MEASURED). |
| 3 NEMA 23 form | CLOSED | Torque l.2515-2516, iris l.2666-2667 route through motor_shaft_c; neighbours G 6. S6-3-B3 fires 1/1 (MEASURED). |
| 4 anchor split | CLOSED on c; OPEN, class repeat, on a and b | c path: four S3 record links in weight l.2548-2551, stall_up l.2616-2619, lateral moment l.2645-2648; S6-6-B4 fires 1/1 (MEASURED). The weight parallels keep the collapsed link: screw_a\|anchor_a (l.2557) and screw_b\|anchor_b (l.2564), face_record, certifier "S3 record anchor_c\|anchor_bearing_c (SYM)". In S3 that pair is the cover-underside face, stall-down sense (s3_spec l.204, DECLARED); weight loads the screw shoulder, the upper inner race and the block shoulder, and the a, b links never read anchor_bearing_c\|screw_c. Same class as FIX 4. My FIX 4 named the c path only. Orchestrator rules. |
| 5 declared + record certifier | CLOSED | Lint in checks_s6.chain_spec_issues l.115-117; core_750\|collet declared text (l.2500, 2637); core_100\|carrier, carrier\|collet face_record (l.2502-2503, 2639-2640). LINT-B5 1/1, S6-3-B4 2/2 (MEASURED). |
| 6 S3-1 case-flag lint | CLOSED | checks_s3.case_flag_issues l.168-193: four branches, static_lateral on loads tension_per_screw. S3-1-Bt1, Bt2 (couple 1 N, below W / 3), Bt3 fire 1/1 each (MEASURED). |
| 7 S3-3 form | CLOSED | checks_s3.s3_3 l.431-432: form other than local_segment is a spec error; docstring reads stall-down. S3-3-Bform 1/1 (MEASURED). |

New findings from the fix pass: none.

## 2 Signatures

- F3 link form (FIX 2, 3): SIGNED.
- Anchor segment (FIX 4): SIGNED on the c path; NOT SIGNED on the weight a, b parallels (class repeat above).
- Declared-kind lint (FIX 5): SIGNED.
- S3-1 (DN37 A4), as coded: SIGNED.
- S3-3 (DN37 B1), as coded: SIGNED.
- F2 link form (FIX 1): NOT SIGNED until the roller_stud_c row lands.
- S6-6, S6-9 chains: SIGNED. S6-7 chain: NOT SIGNED until FIX 1. S6-4 (weight): NOT SIGNED until the a, b ruling.
- TP1.5c-7 link text: SIGNED with one amendment. The flange_bolts neighbour on drill_flange is the head contact "M6 heads on the flange top" (s6_spec l.376), so the fastened link names it. Weight l.2531 note, Old `12 x M6 in tension`, New `12 x M6 in tension, heads on the flange top`. The stall_down link l.2600 (flange underside on the cap, M6 unloaded) is the opposite sense and agrees.

## Gameplan lines to change

1. Detail 1.5, insertion after line 376. Supersedes research/sean/cr_scratch/step1.5_systems_engineer_redfirst_check.md item 1.
Insert after:
```
Check rows S6-1 to S6-5 above are the pre-12.1 set and are rewritten at 1.5 (b) per STOP S6-A item 5
```
New:
```
1.5 (c) Systems Engineer check (research/sean/cr_scratch/step1.5_systems_engineer_redfirst_check.md; re-check step1.5_systems_engineer_p5_recheck.md): a load link through an in-plane part not drawn is drawn as a row (motor17_shaft_c; motor_shaft_c joins the torque and iris chains; roller_stud_c open with The Designer), each motor a stator row, a shaft row and one declared rotor-to-stator link; the anchor segment is four S3 record links in weight, stall_up and lateral moment on the c path (weight a, b parallels: class repeat to the orchestrator); a declared-kind link carries no record certifier (lint); S3-1 case-flag lint one B per branch, static_lateral on loads tension_per_screw; S3-3 fails on a missing form.
```
