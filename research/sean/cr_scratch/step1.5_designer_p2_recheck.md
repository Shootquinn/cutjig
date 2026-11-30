# Step 1.5 P2 re-check: Designer (b) sign-off against the Engineer fix pass (The Designer, spawn A, 2026-11-30)

Read: `research/sean/cr_scratch/step1.5_designer_spec_signoff.md`, `step1.5_engineer_spec_fixes.md`; live `docs/sketches/proposed_params.yaml`, `s1_spec.yaml`, `s2_spec.yaml`, `s3_spec.yaml`, `s6_spec.yaml`; the fix-pass scripts in `D:\Unleashed Robotics\_scratch\cutjig\open15\p2f\work\`. Dry runs were made on a scratch copy of docs/sketches at `D:\Unleashed Robotics\_scratch\cutjig\open15\p2ra\tree\`, and the edit and measure scripts are in `...\p2ra\` (edit_arm.py, edit_hanger.py, sweep.py, strutsweep.py, carrier.py, lever.py, arm.py, calc.py). Logs are s6_r0c.log and s6_r0d.log. The live tree was not edited.

## Corrections to the brief

1. **Strut against carrier (FIX 1 return).** Moving the bottom node outward does not clear it. At node r 150 the carrier clears in plan (3.30, MEASURED), but the swept strut clearance to the lift motors falls to 4.56 (MEASURED). At the live r 145 that clearance is already **9.40** (MEASURED), under G 10. No check sees it: the struts exist only in S6 and the lift motors only in S1 and S2. This is new finding N1, and my FIX 1 node move from r 125 caused it.
2. **The ruled pad azimuth 168 fails against ring ear a.** Pad to ear a measures **7.40** in plan with z contact at capture_end (MEASURED, S1 and S2). It comes from two fix-pass edits together: FIX 5 ears and the FIX 6 width. The Engineer's dry run measured housing a only. This is new finding N2.
3. **FIX 9 is marked applied but is absent.** The `iris_bevel` row carries no `section` pieces (MEASURED, s6_spec.yaml lines 484 to 517). The guard at `apply_s6b.py` line 118 skips the insert when the block contains "section:". That substring already sits in `projection_by_axes: {section: trapezoid, ...}`.
4. **My 1.5 (a) 2.2 home-switch shift put the switch body into column c.** The body at r 235 to 255 overlaps member c (r 244 to 304) by **66.00 mm²** in plan, with z overlap (MEASURED, S3 at park). The fix pass did not introduce this. The R2 relocation below clears it.
5. **My FIX 7 toe expression was unscaled.** The Engineer's correction 4 is accepted, and `pinion.r_toe_tip` 137.72 (Loftsman) governs. Two sources still quote my value. `iris_pinion_c|iris_flange` reads "11.58"; the measured value is 11.72 (DERIVED, Engineer table).

## 1 Findings

| FIX | Status | Control or measurement |
|---|---|---|
| 1 Stabilizer, carriers, nodes | OPEN, ruled R1 | Stabilizer parts pass: roller to pocket 3.80, carrier to barrel 5.80, bore to barrel 23.80 (Engineer, DERIVED). Strut \| carrier overlaps 4.44 mm² in plan, all six (MEASURED). Values in R1 |
| 2 Top stop sleeve | sleeve CLOSED; lever OPEN, ruled R2 | Sleeve rows in S1, S2, S3, S6; K2 `top_stop_overtravel` 5; support box to tie plate 10.00 at the stop (Engineer, MEASURED). Lever 0.06 from the sleeve corner (Engineer, DERIVED); switch body in column c (correction 4) |
| 3 Tie plate | CLOSED | Chord rows 0 in S1, S2, S6; `top_tie_plate` present (MEASURED by grep); K2 `top_tie_z` 1987.40 |
| 4 Steel-tube columns | CLOSED | `member_I` 470699, `member_E` 200000; S6-8 B list carries "column base pinned" (MEASURED, s6_spec.yaml line 2199) |
| 5 Ears, rail sides, flexure | CLOSED | ear \| rail 13.00, ear \| carriage C 0.00, ear \| column 28.00 (Engineer, MEASURED); S6-10 B "flexure removed" (line 2217). Pad interaction is N2, ruled in R3 |
| 6 Descent pad and arm | width CLOSED; azimuth and arm OPEN, ruled R3 | Width 40 in the overlay (MEASURED). Arm \| bracket_anchor_a 17.94 mm² at 168 (Engineer, MEASURED); pad \| ear a 7.40 (correction 2) |
| 7 Gleason basis | CLOSED | `gear.od` 336.637, `gear.addendum` 1.936 (MEASURED); toe 137.72 governs (correction 5) |
| 8 Race grooves | OPEN (harness, not a class repeat) | Keys `race.v_floor_above_tip` 933.0 and `race.arc_r` 6.4 are entered. `section_poly` / `section_arc` are declared (lines 437, 483), but the harness draws rectangles only; the drawing waits on the (c) item |
| 9 Iris bevel ledge and rim | **OPEN, class repeat** | The row draws the trapezoid only and its shape names a ledge and a rim (correction 3). Same class as FIX 13: a shape names geometry its row does not draw |
| 10 Bushings, plate holes, side plates | CLOSED | Bushing `section_u` pieces present; `supportbox.motor23_pilot_d` 38.1 and `motor17_pilot_d` 22 read by 4 pieces; side-plate not_drawn entry present (MEASURED) |
| 11 K7 g_min | CLOSED | head \| stabilizer G 8, heels \| inner plate G 10, iris pinion \| flange G 10, inner barrel \| cap G 0.5 (MEASURED). Source text fix per correction 5 |
| 12 Cap bore | CLOSED | `drill.cap_plate_bore` 141 (MEASURED) |
| 13 S6 part list | **OPEN (h), class repeat**; (a) to (g) CLOSED | `load_stall_down` row present; not_drawn (b), (e), (f) present (MEASURED). `callout_iris` has `leaders_to: [back_cap]`, but its shape still names leaders "to the inner barrel top and the iris flange", and the flange is not in section_full (line 2084) |
| 14 Pre-12.1 literals | CLOSED | The literal set has 0 hits on shape fields. The remaining hits sit in a comment (s1 l.98), a reported text (s3 l.245) and neighbour sources (s3 l.795, 864, 892) (MEASURED) |
| 15 Hatch and legend | **OPEN, class repeat** | `hatch_alt` gives bronze "xx" and brass 'xx' (s6_spec.yaml line 37, MEASURED). The legend cannot tell the brass nut from the bronze bushings, both in Axes 1 |
| 16 S2 and S3 text | CLOSED | "34.00" 0 hits in s2; LM20UU part line gone; race inserts in the S2 and S3 part lists (MEASURED) |
| 17 S6 reported text | **OPEN, class repeat** | `s6_clearances` reads "tie-plate clearance at the stop 5.00 over the support boxes (10.00 at park)". The fix pass measured 10.00 at the stop and 15.00 at park (Engineer FIX 3 row) |
| 18 Operator rows | CLOSED (carried) | Still pending at the save point. Superseded below for the R1 carrier fastening |
| 19 Hanger top-node text | CLOSED | "bolted through the lobe with the box feet" 0 hits (MEASURED) |

Fixes for the class repeats, for the orchestrator's ruling:
- FIX 9: insert the two `section` pieces from FIX 9 into `iris_bevel` by block position, with no substring guard. Dry run: K7 iris_flange \| iris_bevel C on the ledge top z_F 23.91.
- FIX 13 (h): the `callout_iris` shape becomes "callout '...' with a leader to the back-cap PSRU block".
- FIX 15: brass "//" (unused in every spec, MEASURED). Dry run: K5 legend agreement, and every `hatch_alt` value distinct.
- FIX 17: "tie-plate clearance 10.00 at the stop, 15.00 at park". Pad, W and hanger text per R1 and R3.

## 2 New findings from the fix pass

**N1. Hanger struts sweep past the lift motors with no check.** The strut plan strip, swept over the stroke, against the S1 / S2 fixed rows (MEASURED, strutsweep.py):

| Bottom node r | liftmotor a, b, c | anchor a, b, c | descent arm | pad / post |
|---|---|---|---|---|
| 145 (live) | 9.40 / 9.40 / 9.42 | 17.99 | 12.86 | n/a (theta 168) |
| 150 | 4.56 / 4.56 / 4.53 | 13.07 | 8.93 | n/a |
| 140 (R1) | 14.30 / 14.30 / 14.33 | 22.93 | 20.15 | 21.21 |

Closed by R1. The rule scope is every fixed row a strut sweeps past. The S6 inset takes `liftmotor_a/_b/_c`, `anchor_a/_b/_c`, `descent_arm`, `descent_stop_post` and `descent_stop` (X1 shared with S1 / S2). The existing K7 plan swept case then judges struts against them at every pose. Dry run: K7 inset swept, 14.30 against G 10 passes. B: `hanger.bottom_node_r` 145 reads 9.40 and fails.

**N2. Descent pad against ring ear a, 7.40 at z contact.** Closed by R3 (theta 176, 14.43).

## 3 Rulings on the returned items (values to the Engineer, one residual pass)

**R1. Hanger bottom nodes and roller carriers (FIX 1).**
- `hanger.bottom_node_r` 145 to **140**.
- New key `hanger.node_block_height` **20** (ASSUMED): a steel node block 30 x 40 x 20 under each bottom-node clevis, on the stabilizer-ring top.
- `hanger.drop` expr gains `- hanger.node_block_height`, giving 722.0. The six strut rows read `+ hanger.node_block_height` in `z_rule.z_min` and `ends.bottom`, and list the key in `keys`.
- Expr values (DERIVED, calc.py): `strut_horizontal` 204.756, `strut_length` 750.473, `mass` 17.057 kg, `stiffness_struts` **28.72** N/µm against 22.5. Strut tilt is 15.83 deg.
- Carriers: `stabilizer.carrier_r_out` 122 to **112** and `carrier_width` 40 to **64** (ASSUMED). Each is held and located by 2 x M6 fitted shoulder screws at r 106, t ±25, in ring material at |t| 18 to 32 (no dowels). It bears on the ring at |t| 18 to 32, r 100 to 112: 336 mm² (DERIVED).
- A carrier now lifts straight off past the struts: 3.11 plan clearance (MEASURED). That holds with the drill in place, which FIX 18's refit step needs.
- `stabilizer.mass` 3.85 to **4.17** (ring 2.85, carriers 0.45, rollers 0.30, node blocks 0.57; the 0.30 of clevis lugs is replaced, DERIVED / ASSUMED).
- **W 71.32 kg, 699.44 N, 233.15 N per screw** (DERIVED: 71.45 − 0.441 hanger + 0.315 stabilizer). The S3 load table, the S3-2 margins, s6_W and the WOB and stall bands at fix-pass items 2, 7, 9 and 10 are restated at this W in the residual pass. Stall-down plus W reads 1699.42 to 1927.77 N (DERIVED).
- Neighbour source text for strut \| carrier: "z gap 10.00 to the carrier top (node blocks 20), plan 3.11".
- Dry run on the scratch tree (MEASURED):
  - K2 pass (384 leaves, 67 expr agree); X1 pass (92 rows); SYM pass; evaluate_spec on s1, s2, s3, s4, s6.
  - Strut \| carrier, all six: z gap **10.00** (G 5 by the K7 z-separated rule), plan 3.11. Carrier \| barrel 5.80, roller \| ring z 3.00.
  - Struts swept against the S1 / S2 fixed rows as in the N1 table.
  - Strut \| back_cap plan 0.07 with a z overlap of 40.5: plan projection only. In that z band the strut is within 11.5 of its top node, at r ≥ 223 (DERIVED). It is a moving–moving undeclared pair, outside K7.

**R2. Home switch and lever (FIX 2 dry-run item, correction 4).**
- New key `liftsync.switch_theta_offset` **−11 deg** (ASSUMED; clockwise of each screw radial, all three).
- `switch_r_in` 235 to **190**, `switch_r_out` 255 to **210**, `lever_r_tip` 227 to **218**. Switch z unchanged (1832.50 to 1845.50 z_A).
- The rows `home_switch_a/_b/_c` place at `jackscrew.angle[i] + liftsync.switch_theta_offset`. The `mirror_about_radial` sense on home_switch_c becomes `azimuth` with that expr.
- Lever (sub-artist) runs from (`switch_r_out`, switch bottom 1832.50) to (`lever_r_tip`, `park_tip + ring.position_above_tip + ring.thickness + liftsync.lever_free_gap` = 1813.50 z_A). Its tip lands on the **ring top**, outside the sleeve footprint. Length 20.62 (DERIVED).
- At the stop the lever is driven 3.84 past contact. The switch class is a hinge roller lever with at least 5 mm travel at the roller from free (ASSUMED catalogue class).
- Mount: a 3 mm steel angle on the guide block's clockwise face, added to not_drawn as "home-switch bracket".
- In S3 section A-A the switch sits beyond the plane (x −36 to −42, DERIVED), hidden behind the cut sleeve; `section_class: beyond`.
- Dry run (MEASURED, sweep.py, S3 at park):
  - switch c \| housing c 11.12 plan (z gap 11.16 at park, 6.16 at the stop); switch c \| sleeve c 11.12.
  - Guide block, bracket arm, column c, nut screws ≥ 15. Switches a, b \| housings 11.13.
  - Lever to the sleeve and housing OD 15.09 to 17.56; ring top at the stop to the switch bottom 15.16 (DERIVED, lever.py).
  - K2 and X1 pass.

**R3. Descent pad azimuth and arm (FIX 6, N2; Sean: Designer sets azimuth and arm).**
- `frame_upper.stop_pad_theta` 168 to **176** (ASSUMED). Measured (S2 capture_end) for each azimuth:

  | theta | pad \| ear a | pad \| housing a |
  |---|---|---|
  | 168 | 7.40 | 18.66 |
  | 170 | 6.87 | 25.67 |
  | 172 | 8.16 | 32.66 |
  | 174 | 10.45 | 39.65 |
  | 176 | **14.43** | **46.62** |

  174 clears G 10 by 0.45. I pick 176.
- `descent_arm` (S1, S2; X1 shared) is a two-piece steel flat bar 40 x 20, in member-a coordinates (s radial, t counter-clockwise, `jackscrew.angle[1]`):
  - Cleat: strip from (s `frame_upper.radius`, t `profile.width / 2`) to (s `frame_upper.radius`, t t_c − `descent_arm_width / 2` + 10), half width `descent_arm_width / 2`.
  - Arm: strip from (s `frame_upper.radius + profile.width / 2 − 10`, t t_c) to (s `stop_pad_r_in * cosd(stop_pad_theta − jackscrew.angle[1]) − 6`, t t_c), same half width.
  - t_c = `(stop_pad_r_in + stop_pad_r_out) / 2 * sind(stop_pad_theta − jackscrew.angle[1])` = 90.96 (DERIVED).
  - `z_max` = rail-a z_min − `descent_arm_gap`, and `z_min` = z_max − `descent_arm_thickness`: 965.64 to 985.64 z_A.
  - `descent_stop_post` z_min = arm z_max.
  - The exact expressions are in `...\p2ra\edit_arm.py`, with the global form s·cosd(A) − t·sind(A), s·sind(A) + t·cosd(A).
- Dry run (MEASURED, sweep.py, S1 and S2 at load, start, capture_end, park):
  - arm \| bracket_anchor_a 10.00 plan (fixed pair); arm \| anchor_a 29.41; arm \| liftmotor_a 27.78.
  - arm \| rail_a z gap 10.00; arm \| carriage_a z gap 15.00 at capture_end.
  - pad \| ear a 14.43 at z contact; pad \| housing a 46.62.
  - Struts swept 20.15 (arm) and 21.21 (pad, post) at r 140. X1 pass.
- Strength at 1927.77 N (stall-down at T 0.6 plus W, DERIVED, arm.py): arm 48.8 MPa; cleat von Mises 86.3 MPa, 2.72 on S235 yield.
- The pad departs from the ruled C3 value of 168 by 8 deg. This goes to Sean with the reason: ear a at 7.40.

**R4. Tr14x3 nut, anchor journal and locknut (Sean 2E).**
- Thread: ISO 2904 Tr14x3, d 14, P 3, d2 12.5, d3 10.5, D1 11, D4 14.5 (DECLARED standard).
- `jackscrew.nut_body_od` 22 to **24** (ASSUMED). Brass wall over D4 is 4.75, the Tr12x3 wall. Housing bore D25 at `ring.nut_float` 0.5. `nut_flange_od` 42, `nut_flange_thickness` 8 and `nut_length` 30 are kept (ASSUMED catalogue form).
  - Flank pressure at 642.6 N per screw (stall-down plus W over three) is 1.09 MPa (DERIVED: π·12.5·1.5·10 = 589 mm²).
  - Shoulder-screw shoulder (r 13) to nut body (r 12) is 1.0. The M5 tap to the housing bore is 1.0 (DERIVED; 2.0 at Tr12x3).
  - Shoulder-screw heads to sleeve bore stay at 1.5.
- `jackscrew.journal_d` **10 kept**, source rewritten: turned on the unthreaded Ø14 screw end, abutment shoulder Ø14 (2.0 radial, above the 7000 d_a min 12.5, ASSUMED catalogue). The thread runs out before the shoulder. The 0.25 step to d3 noted by the Engineer is not the shoulder.
  - 7000-class pair 10 x 26 x 8 kept; top-guide journal the same.
  - The screw Ø14 passes `anchor_cover_bore` 16 with 1.0 radial (DERIVED).
- Locknut: KM 0 class, M10x0.75 (thread text M10x1 to M10x0.75), `locknut_od` 18 kept, `locknut_thickness` 6 kept as the envelope (nut 4 + MB 0 washer 1 + 1, ASSUMED catalogue). `anchor_allowance` 30 unchanged.
- Dry run (MEASURED): K2 pass with `nut_body_od` 24; X1 pass; S3 evaluate_spec. The S3 K7 nut \| housing F and screw \| housing F run at the S3 r10 run.

## 4 Rule signatures

| Rule (raised by me) | Landed | Signature |
|---|---|---|
| S6-6 tie-plate premise (FIX 3, rule (h)) | S6-6 B "tie-plate underside at 1981.25 z_A" (line 2179) | SIGNED on the text and Z / B as declared; B red on the pre-change code due with the (c) code |
| S6-8 base fixity premise (FIX 4) | B "column base pinned" (line 2199) | SIGNED, same basis |
| S6-10 radial-flexure release (FIX 5) | B "flexure removed: redundancy unnamed" (line 2217) | SIGNED, same basis |
| S6 inset swept rows (N1) | new | to land in the residual pass; Z 14.30, B r 145 at 9.40 |

## 5 Part-list delta (S6)

| Part | Row, or not_drawn reason |
|---|---|
| roller carriers r 82 to 112, 64 wide, fitted shoulder screws | roller_carrier_a/_b/_c (R1); screws not_drawn with the studs |
| hanger node blocks 30 x 40 x 20 | not_drawn: stand-in, detail at the designed-hanger revision (A12), entry text adds "node blocks 20" |
| lift motors, anchors, descent arm, post, pad | inset rows (N1, X1 shared) |
| home-switch bracket | not_drawn in S3 (R2) |

## Gameplan lines to change

1. Detail 1 common, Operator tasks table, insertion after line 224. Supersedes research/sean/cr_scratch/step1.5_designer_spec_signoff.md item 1.
Insert after:
```
| Change a collet beside the lift motors and couplings | load | S3 | kneel in the sector, hands at r <= 115 | couplings at screws a, b at the sector edges | couplings at 1013.5 to 1033.5 z_S (r 195.5 to 214.5), 0.8 m above the hand zone: knee-height hazard gone; lift motors at chest height when standing | V10 |
```
New:
```
| Install or remove the drill | park, drivers locked out | S6, S1 | drill 35.16 kg (26.51 CF-PC) on a hoist, lowered along the axis through the tie-plate opening D400 (flange D336.6, 31.7 a side), the ring bore D260 (cap D236) and the stabilizer bore D200 (head D177.8, 11.1 a side), with the three support boxes and the three roller carriers off; boxes slid in radially on their lobes at theta 90 / 210 / 330 between the members and dowelled, then the drill lowered onto the drill pinions and the carriers set back straight down past the hanger struts (3.11 plan clearance) on their fitted shoulder screws | flange to pinions from the sector | overhead lift of 35 kg through the frame top at 2057.40 z_S (hoist, Step 2 row); the bevels cannot pass the iris pinions vertically (toe r 137.72 against r 168.32), so the boxes go in after the drill; hanger top nodes on their own bolts | V10 |
| Set the stabilizer rollers | park, drill unpowered, drivers locked out | S6 | stand in the sector; rollers at 1101.34 to 1115.34 z_S, r 92.2, theta 30 / 150 / 270, carriers on the ring top beside the hanger node blocks | rollers through the hanger struts | eccentric studs (±0.5) set with the tip indicated (12.1b); 30 and 150 from the sector edges, 270 from the rear | V10 |
```

2. Echo Site Registry, moving mass row, line 900. Supersedes research/sean/cr_scratch/step1.5_engineer_spec_fixes.md item 1.
Old:
```
| Moving mass **W 26.25 kg** (257.51 N; per screw 85.84) with the drill top-end block (24.25 kg without it, Designer 1.3 (a)) | overlay ring, drill, drill.top_block_mass, gear, pinion, bearing, jackscrew nut, guide bushing masses | ASSUMED; S3 r7 load table and loads() (Loftsman LF1.3-2, Designer r2 pick 7) |
```
New:
```
| Moving mass **W 71.32 kg** (699.44 N; per screw 233.15) with the 17.06 kg hexapod hanger (drop 722 to the node blocks, bottom nodes r 140) and the 4.17 kg stabilizer ring with carriers, rollers and node blocks (50.10 kg without them; drill 35.16 kg steel PSRU) | S3 r10 load_cases.W_kg (overlay drill, ring, supportbox, pinion, motors, nuts, carriages, stub shafts, bushings, couplings, stabilizer, hanger) | ASSUMED / DERIVED; Design Note 37 A2, B3; Loftsman 1.5 (a) 2.1; research/sean/cr_scratch/step1.5_engineer_spec_fixes.md correction 1; research/sean/cr_scratch/step1.5_designer_p2_recheck.md R1 |
```

3. Echo Site Registry, bracket arms row, line 918. Supersedes research/sean/cr_scratch/step1.5_engineer_spec_fixes.md item 5.
Old:
```
| Bracket arms **r 181 to 244** (63 long) at frame_upper.radius 274; one descent-stop pad r 200 to 215 at jackscrew.angle[1] | overlay `frame_upper.radius`, `frame_upper.stop_pad_*`, `jackscrew.*` | ASSUMED (S1 r5, S2); accepted in S1 r7 and S2 r5, Design Notes 13) |
```
New:
```
| Bracket arms **r 226 to 244** (18 long) at frame_upper.radius 274, screws at r 205; one descent-stop pad r 200 to 215, 40 wide, at **theta 176** (`frame_upper.stop_pad_theta`; 14.43 clear of ring ear a at capture_end, 46.62 of nut housing a; 168 read 7.40 to the ear) on a steel flat bar 40 x 20 in two pieces, a cleat on member a's counter-clockwise face and an arm parallel to the member radial at t 90.96, 965.64 to 985.64 z_A (10 below rail a), 10.00 clear of bracket_anchor_a | overlay `frame_upper.radius`, `frame_upper.stop_pad_*`, `frame_upper.descent_arm_*`, `jackscrew.*` | ASSUMED (Design Note 37 C3 with the addendum "Designer sets azimuth + arm"; research/sean/cr_scratch/step1.5_designer_p2_recheck.md R3) |
```

4. Detail 1.5, Reported line, hanger fragment. Supersedes research/sean/cr_scratch/step1.5_engineer_spec_fixes.md item 13; apply after research/sean/cr_scratch/step1.5_engineer_spec.md item 8.
Old:
```
hanger stiffness struts only 25.4 and Loftsman 13.0 N/µm against 22.5
```
New:
```
hanger stiffness on the drawn stand-in (drop 722 to 20 mm node blocks, bottom nodes r 140), struts only 28.72 N/µm, six-DOF 26.3 at r 125, Loftsman 1.5 (a) geometry 13.0, against 22.5
```

5. Echo Site Registry, nut mounting row, line 905.
Old:
```
| Nut mounting **floating** brass flange nut on three shoulder screws d 6 / M5, PCD 32, 0.5 radial float, 0.05 axial play | overlay `ring.nut_*`, `jackscrew.nut_*`; Design Notes 31 | DECLARED pick (Sean, S3 M2); sets S3-2 K 0.7 on L_t 870. The overlay leaf `ring.nut_mounting` value text still names a retaining ring and an anti-rotation pin (pre-ruling form); text fix at S4 step 0 under (i) |
```
New:
```
| Nut mounting **floating** brass Tr14x3 flange nut (body D24, flange D42 x 8, length 30) on three shoulder screws d 6 / M5, PCD 32, 0.5 radial float, 0.05 axial play; screw ends turned to journal 10 on the unthreaded D14 end (shoulder D14) for the 7000-class pair, KM 0 locknut M10x0.75 | overlay `ring.nut_*`, `jackscrew.nut_*`, `jackscrew.journal_d`, `jackscrew.locknut_*`; Design Notes 31; Design Note 37 addendum 2E | DECLARED pick (Sean, S3 M2; screw size 2E); sizes ASSUMED catalogue form (research/sean/cr_scratch/step1.5_designer_p2_recheck.md R4); sets S3-2 K 0.7 on L_t 870. The overlay leaf `ring.nut_mounting` value text still names a retaining ring and an anti-rotation pin (pre-ruling form); text fix at S4 step 0 under (i) |
```

6. Echo Site Registry, sync row, line 903.
Old:
```
| Sync **one controller, three drivers, home switch per screw at park, no belt** | overlay `liftsync.*`; Design Notes 31 M2 pick | DECLARED (Sean, S3 M2 "Adopt all four"); step-loss handling to the Step 2 sync row |
```
New:
```
| Sync **one controller, three drivers, home switch per screw at park, no belt**; switches r 190 to 210 at each screw angle - 11 deg (clockwise), lever tip on the ring top, tripping about 2 above park, the top stop 5 above park | overlay `liftsync.*` (`switch_theta_offset`); Design Notes 31 M2 pick | DECLARED (Sean, S3 M2 "Adopt all four"); switch position ASSUMED (research/sean/cr_scratch/step1.5_designer_p2_recheck.md R2); step-loss handling to the Step 2 sync row |
```
