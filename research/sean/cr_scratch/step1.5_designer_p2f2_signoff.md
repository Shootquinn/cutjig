# Step 1.5 P2f2 sign-off: Designer items and the returned tie-plate sizing (The Designer, spawn A, 2026-11-30)

Read: `research/sean/cr_scratch/step1.5_designer_p2_recheck.md`, `step1.5_engineer_spec_fixes2.md`; live `docs/sketches/s6_spec.yaml` (iris_bevel l.490 to 530, hatch_alt l.40, figure_note l.161, s6_clearances l.141, strut neighbours l.777 to 782, callout_iris l.2306, S6-8 l.2411 to 2423), `s3_spec.yaml` (home_switch_c l.1577 to 1588, load_cases l.130 to 133), `proposed_params.yaml` (frame_upper, stabilizer, hanger). Scripts and logs: `D:\Unleashed Robotics\_scratch\cutjig\open15\p2sa\` (tie3d.py, box.py, final.py, floor.py; final.log, floor.log). The live tree was not edited.

## Corrections to the brief

1. **The drawn 10 mm plate is softer than the 1.07e7 estimate.** Modelled as a ring of 36 beam segments, with out-of-plane bending and torsion, on the three columns: lateral term **0.634** at park, equivalent top restraint **7.62e6** N mm/rad (MEASURED, tie3d.py). The 2 x 4EI/l estimate (1.07e7, 0.613, DERIVED) ignores arc twist and far-end rotation. The S6-8 B "drawn plate" fires either way.
2. **No flat plate is practical.** At a rigid joint (MEASURED, tie3d.py):
   - 6061 at 30 thick reads 0.321, equivalent 1.85e8, 14.28 kg.
   - S355 at 20 thick reads 0.329, equivalent 1.66e8, 27.67 kg.

   Both fail 2.47e8. The arcs need a closed section.
3. **Engineer corrections 1, 4 and 5 accepted.** W 71.325 kg at g 9.81 (699.70 N, 233.23 N per screw). Six-DOF 28.37 N/µm at r 140, which supersedes my "26.3 at r 125". home_switch_c \| bracket_guide_c moves from C to G 10, measured 20.56. azimuth replaces mirror_about_radial on all three switches.

## 1 Findings

| Item | Status | Control or measurement |
|---|---|---|
| R1 nodes, carriers, W | CLOSED | Strut sweep 14.30 / 14.30 / 14.33 to the lift motors, 22.93 anchors, 20.15 arm, 21.21 pad and post; B r 145 reads 9.40 (Engineer, MEASURED, strutsweep.py). Strut to carrier z gap 10.00, plan 3.11. K2: 68 expr agree. W 71.325 kg |
| R2 home switch | CLOSED | switch c to housing c 11.12, to sleeve c 11.12, guide block 15.12, bracket arm 20.56, member c 37.96; lever 15.09 to 17.56 (Engineer, MEASURED). s3_spec l.1585 G 10, l.1588 azimuth at screw angle −11 (MEASURED, read) |
| R3 pad and arm | CLOSED | pad to ear a 14.43, housing a 46.62; arm to bracket_anchor_a 10.00, rail a z gap 10.00 (Engineer, MEASURED). `stop_pad_theta` 176 (overlay l.313) |
| R4 Tr14x3 nut | CLOSED (K2); K7 nut \| housing at the S3 r10 run | `nut_body_od` 24 (overlay l.249); flank 1.09 MPa (DERIVED) |
| FIX 9 iris ledge and rim | CLOSED (class repeat resolved) | `iris_bevel.section` carries two pieces: ledge r 114 to 137, z_F 15.91 to 23.91, and rim r 137 to 168.32, z_F 15.91 to 27.91. These match the shape text (s6_spec l.524 to 526, MEASURED, read). The K7 ledge contact runs at (d) |
| FIX 13 (h) callout_iris | CLOSED (class repeat resolved) | Shape "with a leader to the back-cap PSRU block" equals `leaders_to: [back_cap]` (l.2306) |
| FIX 15 hatch legend | CLOSED (class repeat resolved) | `hatch_alt` has 6 distinct values, with brass "//" and bronze "xx" (l.40). The figure note lists all six (l.161). K5 runs at (d) |
| FIX 17 reported text | CLOSED (class repeat resolved) | `s6_clearances` reads "tie-plate clearance 10.00 at the stop, 15.00 at park" (l.141) |
| N1 struts past fixed rows | CLOSED | Nine inset rows are in `inset_plan`. G 10 to liftmotor_a/_b/_c and anchor_a/_b/_c is on the struts (l.777 to 782). X1 92 shared rows pass. The K7 swept reader runs at (d) |
| N2 pad against ear a | CLOSED | 14.43 at theta 176 |

Open: none. Class repeats: none remaining.

## 2 Rule signatures

| Rule | Landed | Signature |
|---|---|---|
| S6 inset swept rows (N1) | strut neighbours l.777 to 782; nine X1-shared inset rows | SIGNED. Z 14.30, B r 145 at 9.40, both measured by the dry-run sweep. B red on the K7 code due at (d) |
| S6-6, S6-8 premise 1, S6-10 | as signed at the P2 re-check | stand |

## 3 New findings from the fix pass

None.

## 4 Returned item: tie and column-top joint sized to 2.47e8 N mm/rad per top

**R5. A box tie ring replaces the flat tie plate (values to the Engineer).**

Form:
- An S355 welded box ring in the same annulus, r 200 to 310, 50 high overall (ASSUMED).
- Bottom flange: a laser-cut annulus 5 thick, which replaces the 10 mm 6061 plate. Its underside stays at `frame_upper.top_tie_z` 1987.40 z_A, so the clearances 10.00 at the stop and 15.00 at park are unchanged.
- Top flange: the same annulus, 5 thick.
- Webs: 3 mm rolled strip, inner at r 200 to 203 and outer at r 307 to 310, continuous fillet welds (closed section).
- The opening stays D400, so the drill install path is unchanged.

Section and mass (DERIVED):
- I out of plane 5.91e5 mm⁴, J (Bredt) 1.27e6 mm⁴, I in plane 6.8e6 mm⁴.
- Mass **16.85 kg** against 4.76 for the plate (+12.09 kg). The ring is fixed and outside W.

Top joint:
- Each column is butt-welded all round to the bottom-flange underside. A 60 x 60 x 4 stub, 40 long, sits inside the box over the column and is welded to both flanges.
- Column lengths are unchanged (a, b 1975.40; c 1987.40), so one 6 m length still serves. The three stubs, 120 mm in total, are a separate offcut.
- Joint stiffness estimate: each flange carries the couple in plane at about E·t_f per flange, lever h/2. S_j = 2 · E t_f (h/2)² = E t_f h² / 2 = **1.25e9** N mm/rad (ASSUMED estimate).

Frame top: box top at 2037.40 z_A, **2097.40 z_S**, 40 above the 2057.40 of Design Note 37. This is under the "about 2111 z_S" overrun Sean took at B2. Reported.

Stiffness calculation:
- A 3D frame FE (tie3d.py, box.py) with three fixed-base 60 x 60 x 4 steel columns (A 896, I 470699, J 702464).
- The ring is rigid in plan and tied tangentially at the park ring height a 1806.34. The column top is L 1987.40.
- The tie ring is 36 box segments at r 255, rigidly offset to the column tops at r 274, with joint springs S_j about both horizontal axes.
- The load is 100 N at the ring, and the result is independent of direction (0, 30 and 90 deg give the same value, MEASURED).
- The equivalent per-top restraint is the value that gives the same lateral term in the S6-8 FE (`p2f2/work/s68b.py` `solve`). It is reported as kt_eq and is the quantity the premise names.

Dry run (MEASURED, final.log, floor.log):

| Tie and joint | Lateral term at park | kt_eq per top | Mass |
|---|---|---|---|
| drawn 6061 plate 10, rigid joint | 0.634 | 7.62e6 | 4.76 |
| S355 box 50, 5 / 3, S_j 1.25e9 (**pick**) | **0.263** | **5.12e8** | 16.85 |
| same, rigid joint | 0.247 | 8.71e8 | 16.85 |
| same, S_j 3.47e8 (joint floor) | 0.300 | 2.47e8 | 16.85 |
| S355 box 40, 5 / 3, S_j 8.0e8 | 0.281 | 3.40e8 | 16.10 |
| S355 box 60, 5 / 3, S_j 1.8e9 | 0.253 | 6.96e8 | 17.61 |
| rigid tie, rigid joint (column axial limit) | 0.228 | 3.59e9 | n/a |

- s68b.solve(5.12e8) reads 0.2632, equal to the 3D value.
- The pick gives 2.07x the premise on kt_eq and 3.6x the joint floor on S_j.
- Rule quantity beside it (reported, not gated): 0.263 + 0.058 = 0.321 (DERIVED).

Premise Z and B for S6-8 premise 2 (Engineer to restate):
- Z: the box ring at kt_eq 5.12e8, 0.263.
- B: the drawn 10 mm plate, 7.62e6, 0.634.
- B: joint S_j 2e8 on the box, 0.331, kt_eq 1.62e8 (MEASURED, floor.log).

Overlay and spec changes to the Engineer:
- New keys:
  - `frame_upper.tie_box_height` 50
  - `tie_flange_thickness` 5
  - `tie_web_thickness` 3
  - `tie_material` "S355 welded box"
  - `tie_joint_stiffness` 1.25e9
- `tie_plate_thickness` retires, or reads the flange.
- `top_restraint_plate` 1.07e7 becomes **5.12e8**, with the source "3D FE, box ring and joint, step1.5_designer_p2f2_signoff.md R5".
- S1, S2 and S6 `top_tie_plate` rows become the 50-high box.
- `s6_highest` frame top 2097.40.
- `s6_members_stock`: tie ring 16.85 kg, plus three stubs.
- S6-8 premise text and B as above.
- Operator task: the hoist clears the frame top at 2097.40 z_S.

## Gameplan lines to change

1. Echo Site Registry, guide-rod top tie row, line 925.
Old:
```
| Guide rod top tie **30-6060, z_A 1165 to 1225** on the top-guide arm, rod top 1212 in the tie, end at the member's near corner (125.69 x 60) | overlay `guide.top_support`, `jackscrew.top_guide_z`, `profile.*`, `frame_upper.radius` | ASSUMED (Designer 1.2 (b) sign-off FIX 1; Step 2 decides) |
```
New:
```
| Column top tie **S355 welded box ring r 200 to 310, 50 high (flanges 5, webs 3), underside 1987.40 z_A, frame top 2097.40 z_S, 16.85 kg**; columns butt-welded to the bottom flange with a 60 x 60 x 4 stub inside the box (joint S_j 1.25e9 N mm/rad, ASSUMED); per-top restraint 5.12e8 N mm/rad against the S6-8 premise 2.47e8, lateral term 0.263 mm at park (the drawn 10 mm 6061 plate: 7.62e6, 0.634) | overlay `frame_upper.top_tie_z`, `tie_plate_r_in`, `tie_plate_r_out`, `tie_box_height`, `tie_flange_thickness`, `tie_web_thickness`, `tie_joint_stiffness`, `top_restraint_min`, `top_restraint_plate` | ASSUMED / DERIVED (Design Note 37 addenda after P2r and P2f2; research/sean/cr_scratch/step1.5_designer_p2f2_signoff.md R5; was the 30-6060 rod tie, Designer 1.2 (b) sign-off FIX 1) |
```

2. Detail 1 common, Operator tasks table, insertion after line 224. Supersedes research/sean/cr_scratch/step1.5_designer_p2_recheck.md item 1.
Insert after:
```
| Change a collet beside the lift motors and couplings | load | S3 | kneel in the sector, hands at r <= 115 | couplings at screws a, b at the sector edges | couplings at 1013.5 to 1033.5 z_S (r 195.5 to 214.5), 0.8 m above the hand zone: knee-height hazard gone; lift motors at chest height when standing | V10 |
```
New:
```
| Install or remove the drill | park, drivers locked out | S6, S1 | drill 35.16 kg (26.51 CF-PC) on a hoist, lowered along the axis through the tie-ring opening D400 (flange D336.6, 31.7 a side), the ring bore D260 (cap D236) and the stabilizer bore D200 (head D177.8, 11.1 a side), with the three support boxes and the three roller carriers off; boxes slid in radially on their lobes at theta 90 / 210 / 330 between the members and dowelled, then the drill lowered onto the drill pinions and the carriers set back straight down past the hanger struts (3.11 plan clearance) on their fitted shoulder screws | flange to pinions from the sector | overhead lift of 35 kg through the frame top at 2097.40 z_S (box tie ring; hoist, Step 2 row); the bevels cannot pass the iris pinions vertically (toe r 137.72 against r 168.32), so the boxes go in after the drill; hanger top nodes on their own bolts | V10 |
| Set the stabilizer rollers | park, drill unpowered, drivers locked out | S6 | stand in the sector; rollers at 1101.34 to 1115.34 z_S, r 92.2, theta 30 / 150 / 270, carriers on the ring top beside the hanger node blocks | rollers through the hanger struts | eccentric studs (±0.5) set with the tip indicated (12.1b); 30 and 150 from the sector edges, 270 from the rear | V10 |
```
