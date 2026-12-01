## Corrections to the brief

1. The 1070.0 / 542.3 N of TP1.5e-4 use the drawn pitch-line centre u 153.00 and the sleeve centres 183.83 / 213.83 (DERIVED). The force in RPT s6_pinion_forces acts at the mean point u 153.204 (168 - 15 sin 80.54 deg). On that basis the loads are 1066.4 / 538.7 N at mu 0.15, 3.6 N lower (DERIVED). Item 3 sets one basis.
2. checks_s6.support_sense_issue reads the drawn hull centres, flange included (183.08 / 213.08). That gives k +2.003 / -1.003, not 2.03 / -1.03. The signs are the same, so the sense verdict does not change (DERIVED, logs\lever.log).

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p9isys\. The dry tree is a fresh copy of docs/sketches and params.yaml, with hashes equal to live (MEASURED): s6_spec 39fd7507322d, checks_s6 6a22a646deb9, sketch_common a850ee134027, check_sketch 8aae2f97ae1a, s6_ring_gear ab1ffb6b2e0d. Run settings: TMP and TEMP set to D:/Unleashed Robotics/_scratch/cutjig/tmp, PYTHONDONTWRITEBYTECODE=1. No live file was edited.

## 1 SUPS link text, stall-down iris path: SIGNED

| Item | Value or rule | Dry run | Engineer applies |
|---|---|---|---|
| 1a | s6_spec l.2818: iris_stub_c\|iris_bush_in_c, face, z = iris axis + stub_d / 2, upper iris_bush_in_c, support {load iris_pinion_c:pitch, other iris_bush_out_c, load_sense up} | Lever k = (u_out - u_m) / (u_out - u_in): +2.028 on sleeve centres, +2.003 on hulls. F up, so k F > 0 and the stub bears up on the inner bore top: upper = bushing. Holds (DERIVED, lever.log). | nothing; landed |
| 1b | l.2819: iris_bush_in_c\|support_box_c one_body | path pinion, stub, inner bushing, box. The outer bushing's reaction (-1.03 F, stub on its bore bottom) closes inside the box, because both bushings are one body with support_box_c; no chain link is needed | nothing |
| 1c | weight drill_stub_c\|drill_bush_in_c, load_sense down, upper drill_stub_c | k +2.003, F down: k F < 0, so upper = stub. Holds (DERIVED) | nothing |
| 1d | load_sense values | declared, and consistent with the Topologist's 1.5 (e) table: the drill bevel teeth down push the pinion down (weight); the iris pinion pushes the bevel down, so the bevel pushes the pinion up (stall_down) | nothing |

## 2 S6-5 on the scratch acceptance: closes with 42 links

S1 r12, S2 r13, S3 r11 and S4 r4 were force-accepted past K4 in the copy (p6\dbg\force_accept.py; logs\force.log). Then `check_sketch.py s6 --rev 2` ran in 267 s (MEASURED, logs\dry_s6.log):
- S6-5 pass, 42 links. iris_stub_c\|iris_bush_in_c is certified by the S6 drawing (not listed as declared), so support_sense_issue returned clean.
- S6-3 27, S6-4 44, S6-6 10, S6-7 29, S6-9 18 links pass.
- S6-8 0.263 against 0.30.
- 23/24 checks pass; K4 alone fails.

These counts equal the Engineer's r2 dry run.

## 3 Bushing loads in RPT (TP1.5e-4): rule

| Item | Value or rule | Dry run | Engineer applies |
|---|---|---|---|
| 3a | Per-bushing load = k_lever x F, printed from one lever function. Inputs: u_m = the mean point used by s6_pinion_forces; u_k, u_j = pinion.bushing_r (sleeve centres, the journal length; the flange is the thrust face). support_sense_issue calls the same function (sign unchanged; see Correction 2). | mu 0.15: inner 1066.4 N, outer 538.7 N, 8.89 MPa on 120 mm². mu 0.20: 912.6 / 461.0 N, 7.60 MPa. Drill pinion static, F 114.97: 232.3 / 117.4 N (DERIVED, lever.log) | the function; RPT s6_pinion_forces prints both bushings per set |
| 3b | s6_race_fault text: replace "and the iris inner bushing (linear)" with "the iris inner bushing at k_lever x F (s6_pinion_forces)". The value is reported with no threshold; a bronze pressure limit is a value for Sean or the Designer. | text only | spec text; Designer re-sign |

## 4 Premise of the lever-sign clause: FIX SE1.5r2-1

The clause assumes:
- a rigid stub;
- exactly two journals;
- face.support.other is the shaft's other journal.

The code tests `len(_journals) >= 2` and never checks `other`. With a third journal, or with `other` naming a non-journal row, the k it computes has no meaning, and the verdict is silent.

- Rule: support_sense_issue returns a spec error when len(_journals(shaft)) != 2, or when face.support.other is not the journal of the shaft other than the named row.
- Dry run on the live spec (MEASURED, prem.py, logs\prem.log): drill_stub_c and iris_stub_c each have 2 journals; both support links name a journal as `other` and as the named row. Clean.
- The Engineer applies: the two tests, SUPSP-Z (live spec), SUPSP-B1 (other: support_box_c) and SUPSP-B2 (a third journal neighbour on iris_stub_c). Show each B red, by branch deletion. Class: every face link with face.support. I sign once both Bs are red.

## Selection

No control was run. One s6 check ran, in the copy. prem.py and lever.py were run as scripts.

## Gameplan lines to change

1. Detail 1.5, after line 400 (after the P6 to P9 r2 lines once applied).
Insert after:
```
1.5 (c) Software Engineer P5f4 sign-off (research/sean/cr_scratch/step1.5_software_engineer_p5f4_signoff.md): NEW 1 and NEW 2 closed; sibling_lint (SIBL-Z, B1, B2), the same_firing admission (42 pairs on 33 rows, premise met on all, SIBL-B2 red by branch deletion), the 21 live-coupled plant tags (declared cost) and the 200-row rewrite signed. Selected 30 controls, 30/30; swap 0/22 on the sibling plant.
```
New:
```
1.5 (h) Systems Engineer r2 inputs (research/sean/cr_scratch/step1.5_systems_engineer_r2_inputs.md): SUPS link text signed (stall_down iris_stub_c|iris_bush_in_c upper bushing, k +2.03, load up; weight drill_stub_c upper stub, k +2.00, load down); S6-5 42 links on the scratch acceptance (S6 r2 23/24, K4 only). Bushing loads printed from one lever function on the s6_pinion_forces mean point and pinion.bushing_r: iris 1066.4 / 538.7 N at mu 0.15 (8.89 MPa, reported, no threshold), drill 232.3 / 117.4 N. FIX SE1.5r2-1: support_sense_issue premise (exactly two journals, other is the shaft's other journal) with SUPSP-Z, B1, B2.
```
