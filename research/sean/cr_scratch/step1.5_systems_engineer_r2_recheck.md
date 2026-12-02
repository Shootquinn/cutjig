## Corrections to the brief

1. RPT s6_pinion_forces prints k_lever +2.021 / -1.021 (load at u 153.20, sleeve centres 183.83 / 213.83; MEASURED, docs/sketches/wip/s6_checks_r2.json). The r2 inputs gameplan item 1 carried k +2.03 (pitch-line centre basis) and +2.00 (hull basis). The RPT basis is the one of record; item 1 below supersedes that line.

Run settings: TMP and TEMP D:/Unleashed Robotics/_scratch/cutjig/tmp, PYTHONDONTWRITEBYTECODE=1. Log: D:\Unleashed Robotics\_scratch\cutjig\open15\p7ry\only.log.

## Findings

| Item | Status | Control or measurement |
|---|---|---|
| FIX SE1.5r2-1 (lever-clause premise) | CLOSED | checks_s6.support_sense_issue l.621 to 627: spec error when len(_journals) != 2, or when other is not the shaft's other journal (named not in js, other not in js, other == named). SUPSP-Z clean, SUPSP-B1 fires 1/1 ("face.support.other 'support_box_c' is not the journal of iris_stub_c other than iris_bush_in_c"), SUPSP-B2 fires 1/1 ("3 journal supports"), SUPSP-PRE-Z clean (both plants silent with SUPSP_OFF True: red by branch deletion) (MEASURED, only.log) |
| 3a one k_lever function | CLOSED | checks_s6.k_lever l.596; support_sense_issue l.637 and RPT l.1212 both call it. SUPS-Z, B1, B2, PRE-Z match (MEASURED) |
| 3a RPT bushing loads | CLOSED | s6_checks_r2.json RPT: drill static inner 232.3 N, outer 117.4 N; iris stall-down mu 0.15 inner 1066.4 N (8.89 MPa on 120 mm²), outer 538.7 N; mu 0.20 912.6 / 461.0 N (7.60 MPa); "reported, no threshold" (MEASURED). Equal to the r2 inputs values (DERIVED there) |
| 3b s6_race_fault text | CLOSED | s6_spec.yaml l.140 reads "the iris inner bushing at k_lever x F (s6_pinion_forces)"; "(linear)" absent from s6_spec.yaml and checks_s6.py (MEASURED, grep). Designer re-sign is the Designer's item |
| 2 S6-5 on the scratch acceptance | CLOSED | p9c\logs\dry_s6.log: S6-5 pass, chain stall_down 42 links closed; iris_stub_c\|iris_bush_in_c not in the declared list (drawing-certified); S6 r2 24/24 (MEASURED). The live wip record s6_checks_r2.json is 19/24 on stale certifiers (S6-3 to S6-7); it goes green at the batch acceptance. S6-5-Z, B1 to B8, Bi, Bo, Bn: 12/12 match (MEASURED, only.log) |

Open: none. Class repeats: none.

## Signatures

- SUPSP rule (FIX SE1.5r2-1), class every face link with face.support: SIGNED. Premise check SUPSP-Z clean on the live spec; B1, B2 red on the pre-change code by SUPSP_OFF.
- One k_lever function for the sense verdict and the RPT bushing loads: SIGNED.

## New findings

None.

## Selection

`check_sketch.py --controls --jobs 12 --only "SUPSP*,SUPS-*,S6-5-*"`: 20 controls, Z 5/5, B 15/15, sibling_lint 0 over 114 pairs, wall 31.7 s, 222.6 control-seconds (MEASURED). Partial file wip\fixtures\controls_results_partial_20261202T151600Z_16704_268a2c.json. No fast tier, no full run.

## Gameplan lines to change

1. Detail 1.5, after line 400. Supersedes step1.5_systems_engineer_r2_inputs.md item 1.
Insert after:
```
1.5 (c) Software Engineer P5f4 sign-off (research/sean/cr_scratch/step1.5_software_engineer_p5f4_signoff.md): NEW 1 and NEW 2 closed; sibling_lint (SIBL-Z, B1, B2), the same_firing admission (42 pairs on 33 rows, premise met on all, SIBL-B2 red by branch deletion), the 21 live-coupled plant tags (declared cost) and the 200-row rewrite signed. Selected 30 controls, 30/30; swap 0/22 on the sibling plant.
```
New:
```
1.5 (h) Systems Engineer r2 inputs and re-check (research/sean/cr_scratch/step1.5_systems_engineer_r2_inputs.md, step1.5_systems_engineer_r2_recheck.md): SUPS link text signed (stall_down iris_stub_c|iris_bush_in_c upper bushing, load up; weight drill_stub_c upper stub, load down); S6-5 42 links on the scratch acceptance (S6 r2 24/24). One k_lever function (checks_s6) for the sense verdict and RPT s6_pinion_forces: k +2.021 / -1.021 at the mean point u 153.20 on pinion.bushing_r; iris 1066.4 / 538.7 N at mu 0.15 (8.89 MPa, reported, no threshold), drill 232.3 / 117.4 N; s6_race_fault text names k_lever x F. FIX SE1.5r2-1 closed and signed: support_sense_issue premise (exactly two journals, other is the shaft's other journal), SUPSP-Z, B1, B2, PRE-Z; --only 20/20.
```
