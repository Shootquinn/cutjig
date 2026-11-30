## Corrections to the brief

1. **"Admission rule: none added" does not hold.** On the faithful S6 fixture (`s6_fixtures.s6_live`), K5 fails with 63 issues (MEASURED). The fixture draws no ticks, so the tick class was never exercised. A `drill_bevel:ticks` LineCollection drawn in the section Axes as the spec asks is refused: "tick sub-artist admitted only for a gear row with axis Z in plan_xy" (MEASURED). The admissions are TP1.5c-8 and TP1.5c-9.
2. **GROOVE-Z claims more than the check reads.** It is described as "tangent to both V flanks". `checks_s6.ball_seat_issue` reads only the least distance from the ball centre to the seat boundary. A ball touching one flank, or the wrong face of the insert, passes (TP1.5c-3).
3. **The face sense of the S6 chains is prose only.** Every S6 `face` link states its sense in `face.side` text. `checks_s6.face_issue` is orientation-free by its docstring ("Either row may be the upper one") (TP1.5c-6).
4. **The `face_rises: inward` value was not delivered at (c).** The s6_spec iris_bevel row reads "predicate value new at 1.5 (Z and B at (c))". No Z or B exists. On the faithful Z, K8 reads the value red (MEASURED, TP1.5c-1).
5. **`section_arc.open` is not read.** `sketch_common.groove_section_polys` always cuts the arc from the underside. With `open: top` the drawing and the seat verdict are unchanged (MEASURED, TP1.5c-4).

Every number below came from scripts in D:\Unleashed Robotics\_scratch\cutjig\open15\p5t\ (exp1 to exp8, dry.py, dry.log) on the live docs/sketches code and specs. TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp. No repo file was edited. The only repo write is the partial controls file written by `--only`.

## 1 Items

| # | Item | Verdict | Measurement |
|---|---|---|---|
| 1 | Drill bevel teeth down | PASS | Tooth corners z_F -10.50 (toe r 138.67) and -5.91 (heel r 168.32), below the body plane z_F 0. Face sign s = dz * d\|r\| = +4.59 * +29.65 > 0 (outward). K8 face_rises outward and taper down pass on Z. Tip-line apex z_F -31.967 (DERIVED); S6-2 (i) +0.033, (ii) +0.000, (iii) +0.001 (MEASURED). |
| 2 | Iris bevel teeth up | FIX TP1.5c-1, TP1.5c-2 | S6-2 passes on Z: (i) -0.033, (ii) -0.000, (iii) -0.001; corners z_F 38.41 / 33.82 above the rim top 27.91 (MEASURED). K8 on Z is red: "iris_bevel face_rises inward: piece 0: face from (168.32, 1201.25) to (138.67, 1201.25), dz +0.00" and "taper narrows up: piece 2: width at bottom 23.00, at top 23.00" (MEASURED). S6-2 depends on draw order (P1 below). |
| 3 | Race contact sense | FIX TP1.5c-3 | Z contacts on v_insert at u 146.51 / 155.49, both 4.49 below the ball centre; arc_insert crown 6.35 above (MEASURED). Plants P2 (ball under v_insert), P3 (ball on the arc_insert top face) and P4 (ball slid 1.0 along the outer flank, one contact): `ball_seat_issue` returns None for each (MEASURED). |
| 4 | Race-groove section-piece type: premise, Z, B | FIX TP1.5c-4 | Z GROOVE clean; B (plain rectangles) fires at 1.48 / 2.43 (MEASURED). Premise not enforced: the arc side ignores `open`, and the V notch end points on the top face are not asserted. K5 refuses both pieces: "cylinder axis Z in section_yz drawn as polygon, needs rectangle", 4 issues (MEASURED). The convex routines in `pair_measure` read the notched pieces consistently on the Z geometry: a square in the groove void has overlap 0.000 both ways and distance 4.94 (MEASURED); NOTE N1. |
| 5 | Pinion sides | PASS | Drill pinion axis 1141.34 z_S equals the drill apex 1141.340. Iris pinion axis 1233.25 equals the iris apex 1233.250 (shaft angle 90 deg: the pinion axis passes through the gear apex). Pitch contact at axis +28 (drill, above) and axis -28 (iris, below). Sign margins: drill pinion centre 26.75 below the drill bevel centre (DERIVED from the face z 1173.34 and the rim depth 10.50); iris pinion 1233.25 against the iris bevel centre 1200.50, 32.75 above (MEASURED). K8 `side` sign +1 holds (u > 0 at theta 90). Bs S6-4-B2, S6-5-B2, S6-11-B1 and S6-11-B2 fire (MEASURED). |
| 6 | Pinion spin | FIX TP1.5c-5 | No spec statement and no reader (grep: "spin" appears only in the question text). |
| 7 | Face-link load sense in the S6 chains | FIX TP1.5c-6 | P5: the stall-down iris stub face z sign flipped ("- pinion.stub_shaft_d / 2", stub resting on the bore bottom) leaves S6-5 passing, 42 links. P6: the weight drill stub face flipped leaves S6-4 passing, 37 links (MEASURED). Same class as TP1.3-10 (S3-3 contact certified without load sense), which S3-3 closed with `_face_issue(sense=True)`. |
| 8 | Weight chain back_cap\|drill_flange | FIX TP1.5c-7 | The link is kind face with the side text "cap hangs from the flange through the bolts". The flange is above the face (z_F 0..12) and the cap below it. Under W the flange pulls the cap up, so the face is in tension and opens. Load sign: F(cap on flange) . z = -W_below < 0 (DERIVED). |
| 9 | Chain order: torque, weight, stall_down, stall_up, lateral, iris | PASS (except item 8) | Senses walked link by link. Stall-down: the nut pushes the ring down; the screw is in tension above the anchor (S3-1); the box lifts off the lobe (M5 in tension); the iris stub bears up on the bore top; the race is in compression; the flange presses the cap down. Stall-up: the screw is in compression below the nut and the column is in tension between the anchor and the guide brackets. Weight: compression through the stub, box feet and screw below the nut. Lateral: the force and moment branches close (lint 0 issues). Iris: closed through the NEMA 23 hold. Continuity lint: 0 issues on the live spec (MEASURED). |
| 10 | S3-1, S3-3 re-based | PASS; NOTE N2 | S3-1: nut bottom above the anchor line (tension) and the stall-down arrow at +Z. Both are the stall-down sense. The S3-3 chain c face senses run in stall-down order: core on seat, collet on floor, receiver on plate, cover on outer race, inner race on locknut, nut flange on the counterbore shoulder. Each is x above, y below, x holding y down, which is right for the core reaction up on the cutter. |
| 11 | Admission rule (K5) | FIX TP1.5c-8, TP1.5c-9 | 63 K5 issues on Z: 50 are axis-X projection, on 13 rows (MEASURED). |
| 12 | K7 swept-row rule (N1) | PASS | The plan inset is the projection along Z. It is non-expansive, so the plan distance is a lower bound on the 3D clearance, and the rule is sufficient. The strut strips carry half_width strut_od / 2. The ring moves in pure Z translation, so the swept entries equal the single-pose ones. N1-Z: 270 tests, 54 swept, least 14.23. N1-B: 12 entries short at 9.39 (MEASURED). |
| 13 | Roller span (S6-7) | PASS | The unilateral roller normals positively span the plane when no gap reaches 180 deg. Rollers at 30 / 150 / 270 give gaps of 120. S6-7-B1 (240) fires. |
| 14 | Excluded pairs (S6-4, S6-5) | PASS | The evaluator fails an excluded pair named as a link. A path through other links is excluded by the chain lists themselves. Bs S6-4-B3 and S6-5-B3 fire. |

## 2 FIXes

**TP1.5c-1 (K8 tooth-face predicate on a teeth-up rim; class TP1.1-1).**
- **Defect.**
  - `sketch_common.face_rises_issue` takes the face from the lowest vertex. On a teeth-up trapezoid that is the body edge, so it reads dz 0 and fails both senses.
  - `taper_issue` runs on every piece of the row. The iris ledge and rim rectangles fail "narrows up".
- **Rule.** Each test runs on the four-vertex non-rectangular pieces only, which are the tooth rim.
  - face_rises reads the unique slanted edge (dz != 0 and d|x| != 0). The test is s = dz * d|x|: outward needs s > 0, inward needs s < 0.
  - The premise is that exactly one slanted edge exists, else an issue.
- **Z.** Faithful S6, iris and drill bevels: 0 issues.
- **B.** S6-2-B2 (iris rim mirrored teeth down) fires "face_rises inward: face dz -4.59 over d|x| -29.65" and "taper narrows up".
- **Dry run (dry.log).**
  - K8 sense issues on Z: current code 2, proposed 0.
  - The B fires on both codes, so the red-on-pre-change evidence is the Z, which the current code fails.
  - S3 and S4 rows with `face_rises` carry four-vertex pieces. Run their K8 controls at the fix pass.

**TP1.5c-2 (S6-2 tooth piece chosen by draw order).**
- **Defect.** `checks_s6._tooth_face` returns the first +u piece with two vertices on the body plane. The iris rim rectangle also qualifies, with its bottom corners below the plane.
- **Plant P1.** The iris trapezoid is drawn after the ledge and rim, with geometry unchanged. S6-2 fails: "iris_bevel: teeth not drawn up (tooth corners at z 1189.25, 1189.25 ...)" (MEASURED). This is a false red that depends on the drawer's artist order.
- **Rule.** The tooth piece is the piece whose off-plane corners include one at r = gear.toe_tip_r (within TOL_Z).
- **Z.** Faithful S6.
- **B.** P1, and S6-2-B2.
- **Dry run.**
  - Proposed code: Z pass, P1 pass, S6-2-B2 fail ("teeth not drawn up").
  - Current code: P1 fails, which is the B red on pre-change code for an order-free reader.

**TP1.5c-3 (race contact sense and the V two-point seat).**
- **Rule.** For each drawn ball and each seat piece, take the contact set: boundary points at distance r from the centre (within TOL_C).
  - The seat side s comes from the groove type: section_poly cut from the top gives s = -1; section_arc open underside gives s = +1.
  - Every contact c must satisfy sign((c - o) . z) = s.
  - A V seat must have contacts with (c - o) . r of both signs, one on each flank.
- **Premise.** The groove type gives the side (TP1.5c-4).
- **Z.** Faithful S6: V contacts at -4.49 on both flanks; arc crown at +6.35.
- **Bs.**
  - P2, ball under v_insert: "contact at z +6.35, seat side -" and "V seat contacts on 0 flank(s)".
  - P3, ball on the arc_insert top: "contact at z -6.35, seat side +".
  - P4, one flank: "V seat contacts on 1 flank(s)".
  - All three are clean on the current code, so each is red on pre-change code.
- **Dry run.** dry.log, FIX D rows (MEASURED). GROOVE-Z text: "two contacts, one per V flank, below the centre; arc contact above".

**TP1.5c-4 (race-groove section-piece type premise).**
- **Rule.**
  - `groove_section_polys` reads `section_arc.open` and raises on any value other than `underside` until a top-open drawer exists.
  - It asserts that the first and last `section_poly` points lie on the top face (z_rule z_max) within TOL_Z.
  - It returns the seat side that TP1.5c-3 reads.
- **Z.** Live spec.
- **Bs.** `open: top` on arc_insert (now MEASURED unchanged: same 37-vertex piece, z 1189.25 to 1196.17, seat verdict None). V points with the last end point 1.0 under the top face.
- **K5.** The two groove pieces need their admission: TP1.5c-9 (c).

**TP1.5c-5 (pinion spin sense, reported).**
- **Derivation.**
  - The pinion spins w_p about its outward radial axis r, and the gear spins w_g about +Z.
  - The pitch velocities at the contact are equal: w_g R t = w_p r x (dz z) = -w_p dz t.
  - So w_p / w_g = -R / dz, with dz = z_contact - z_pinion_axis.
  - Drill set: dz = +28.00, ratio -6. Iris set: dz = -28.00, ratio +6 (DERIVED from the drawn sides, item 5).
- **Consequence.** With every motor outboard (K8 `outboard` on motor23_a/b/c and motor17_a/b/c), holding the iris still relative to the drill means the NEMA 17 turns opposite to the NEMA 23 about the common radial direction. By C3 symmetry, the three motors of one set turn in the same sense about their own outward axes ("one step clock", S6-10).
- **Action.**
  - Add RPT item `s6_spin`, reported only, read from the drawn pinion sides: the sign of (z_pitch_contact - z_pinion_axis) per set, and the ratio.
  - Add one line to the S6-11 rule text. No gate, so rule (h) does not apply.
  - The motor firmware direction goes to Step 2.

**TP1.5c-6 (face load sense in the S6 chain evaluator; class TP1.3-10).**
- **Rule.**
  - Every S6 `face` link with a `face` block names `upper: <row>`. `_s6_cert` requires a bottom edge of `upper` and a top edge of the other row at the face z, overlapping in u above TOL_Z.
  - In the open chain `weight`, written load-side first, the upper row of each face link must be the load-side member `pair[0]`. That is the sign rule F(lower on upper) . z > 0 for support against gravity.
  - In the closed chains, `upper` is declared per link and its load sentence stays in `side`.
  - The lint fails a face link without `upper`.
- **Z.** Live spec with `upper` set from the side text: drill_stub_c, support_box_c (weight); drill_flange, iris_bush_out_c, back_cap (stall_down). S6-4 and S6-5 pass.
- **Bs.** P5 fires "iris_stub_c|iris_bush_out_c not certified (S6 section face sense: iris_bush_out_c not above / iris_stub_c not below the face z 1227.25)". P6 fires on drill_stub_c|drill_bush_in_c at 1147.34. Both are clean on the current code.
- **Dry run.** dry.log, FIX E rows (MEASURED).

**TP1.5c-7 (weight chain: the cap hangs on the bolts).**
- **Change.** Replace weight `[back_cap, drill_flange] kind face` with `[back_cap, flange_bolts] kind thread` (certifier "S6 back_cap|flange_bolts") and `[flange_bolts, drill_flange] kind fastened` (certifier "S6 drill_flange|flange_bolts", note "12 x M6 in tension").
- **Dry run.** S6-4 passes with 38 links; continuity lint 0 issues on chain weight (MEASURED).
- **B.** Under TP1.5c-6 (b), the current link fails the load-side rule (upper drill_flange is not pair[0] back_cap).
- **Owner.** The Systems Engineer signs the link text.

**TP1.5c-8 (K5 projection in section_yz: radial axis against normal X).**
- **Defect.**
  - `sketch_common.axis_parallel` tests |sin t| > |cos t|, with t = theta (+90 deg for axis Y). That is the normal-Y form.
  - VIEW_NORMAL["section_yz"] is X, and S6 and S3 both cut plane x = 0 with the viewer at +X.
  - A radial row at theta 90 has its axis along +Y, in the plane, and must be drawn as an outline. K5 demands a circle: 50 issues on 13 rows (pinion_c, iris_pinion_c, motors, stubs, bushings, couplings) (MEASURED).
  - S3 r9 passed only because `st_admitted` skips its true-section rows first.
- **Rule.** The axis is parallel to the normal when |a . n| > |a x n|, with a = (cos t, sin t) and n the view normal.
- **Z.** Faithful S6.
- **B.** A theta-0 radial row cut end-on (circle expected): pinion_c placed at theta 0 and drawn as a trapezoid. The proposed test reads "needs circle". The current test reads |sin 0| = 0, so it expects a trapezoid and stays clean, which is the B red on pre-change code (DERIVED from axis_parallel; run at the fix pass).
- **Dry run.** K5 on Z goes from 63 to 15 issues (MEASURED). The residue is TP1.5c-9.

**TP1.5c-9 (K5 admissions S6 needs; owner The Engineer, rules signed here).** The residual 15 K5 issues on Z, plus ticks, are listed below (MEASURED). Each admission carries its premise check with its own Z and B.
- **(a) `<gear>:pitch`.** One dashed two-vertex Line2D per side. Its heel end equals the spec pitch heel point and its slope equals the spec angle within TOL_Z. 4 issues.
- **(b) `iris_flange:pin`.** A Circle whose centre lies inside the drawn rod's u extent at the spec pin z. 1 issue.
- **(c) Groove pieces.** A v_insert or arc_insert polygon is admitted when it equals `groove_section_polys` output within TOL_Z. 4 issues.
- **(d) Gear `section` rectangles.** Rectangles listed in a gear row's `section` field (iris ledge and rim) are admitted as true-cut body pieces, as `st_admitted` does in side views. 4 issues.
- **(e) Pinion hub.** The pinion is drawn as one six-vertex polygon, but the spec shape says "four-vertex trapezoid ... hub to r 177.33". The fixture draws trapezoid + hub rectangle, and K5 applies the plan TP-13 hub rule in section. 2 issues.
- **(f) Section ticks.** `<row>:ticks` in a section Axes is admitted under a K8 `ticks_normal` predicate:
  - count as spec;
  - every tick foot on the tooth-face edge;
  - the tick direction d satisfies d . n_face > 0, with n_face the outward normal on the tooth side (down for drill_bevel, up for iris_bevel, toward the bevel for pinions);
  - length 2.2 * module, at least min_px.
  - Today the planted section ticks are refused (MEASURED).
- **(g) Race balls.**
  - Today the balls pass K5 only because the race row has no `section`. The fixture draws its place footprint as one rectangle u -157.35 to +157.35, z 1180.47 to 1193.17, across the drill axis, the rod and the iris flange (MEASURED). That rectangle is also the source of the K8 6a occlusion lines on drill_flange (803 samples), iris_bevel, rod and flange_bolts.
  - Rule: the race row draws no body piece. `:balls` is admitted by its premise check: centres at (+-balls.r, balls.z) and radius balls.d / 2 within TOL_Z.
  - Z: faithful balls. B: one ball off its circle by 1.0.

## 3 Notes

- **N1.** `pair_measure` (overlap_area by clipping, min_distance with `_inside`) is written for convex pieces, and `groove_section_polys` returns notched pieces. On the Z geometry, a 2 x 2 square in the V and arc voids reads overlap 0.000 and distance 4.94 both ways (MEASURED). The premise is unenforced for other geometry. A K7 test on a groove piece should use the hull for G pairs and `ball_seat_issue` for the rolling pairs. This is not a FIX at (c).
- **N2.** `checks_s3.s3_3` and `_face_issue` text still say "cut case" and "cut-case sense", and that wording appears in failure reasons of a stall-down check. Text only.
- **N3.** S6-2 (iii) reads the pinion pitch sub-artist, drawn from the spec pitch block, and never the drawn pinion polygon. The pinion polygon sense rests on K8 taper inward, `side` and `below` / `above`, which pass on Z. With TP1.5c-9 (a), the pitch line is tied to the spec heel point, and S6-2 (iii) stays a spec-arithmetic estimate.
- **Selected run** (controls_sel.log): `--controls --only "S6-2-*,S6-4-*,S6-5-*,S6-11-*,GROOVE-*,N1-*,S3-1-*,S3-3-*" --jobs 12`, 43 controls. Z clean 8/8, B fired 35/35. Wall 38.3 s, 325.3 control-seconds (MEASURED). PARTIAL, not a record.

## 4 Signatures

| Rule | Verdict | Reason |
|---|---|---|
| S6-2 sense branch (teeth down / up) and K8 face_rises / taper on bevel rims | NOT SIGNED | TP1.5c-1, TP1.5c-2 |
| Race contact sense (S6-4 iris_weight, S6-5 rolling links) and the race-groove section-piece type | NOT SIGNED | TP1.5c-3, TP1.5c-4 |
| Pinion sides (S6-4 / S6-5 extras, S6-11, K8 side) | SIGNED | |
| Pinion spin | NOT SIGNED | TP1.5c-5 (no statement or reader) |
| Chain evaluator face links and chain order (S6-3 to S6-7, S6-9) | NOT SIGNED | TP1.5c-6, TP1.5c-7 |
| Continuity lint (LINT), excluded pairs, roller span (S6-7) | SIGNED | |
| S3-1 sense and case-flag lint; S3-3 local segment senses | SIGNED | |
| K7 swept-row rule (N1) | SIGNED | |
| Admission rule (K5 projection in section_yz; sub-artist and piece admissions for S6) | NOT SIGNED | TP1.5c-8, TP1.5c-9 |

## 5 Gameplan lines to change

1. Detail 1.5, insertion after the note line that begins "Check rows S6-1 to S6-5 above are the pre-12.1 set" (line 376 as read today). Apply after research/sean/cr_scratch/step1.5_engineer_redfirst.md item 1 (place it after that inserted line).
Insert after:
```
Check rows S6-1 to S6-5 above are the pre-12.1 set and are rewritten at 1.5 (b) per STOP S6-A item 5
```
New:
```
1.5 (c) Topologist check (research/sean/cr_scratch/step1.5_topologist_redfirst_check.md): FIX TP1.5c-1 to -9: K8 face_rises / taper read the tooth-face slanted edge of the four-vertex rim (teeth-up false red on the faithful Z); S6-2 tooth piece by its toe corner (draw-order false red); race contact sense by sign((c - o) . z) = seat side with two V-flank contacts; groove type reads section_arc.open and asserts the V end points; RPT s6_spin (drill pinion -6, iris pinion +6 about the outward radial axis; NEMA 17 opposite to NEMA 23 for iris hold); face links name `upper`, weight face links load-side upper; weight back_cap|drill_flange through the 12 x M6 in tension (thread + fastened); K5 section_yz parallel test |a . n| > |a x n| (63 to 15 issues on Z); K5 admissions for pitch, pin, groove pieces, gear section rectangles, pinion hub, section ticks (ticks_normal) and race balls without a body piece. Signed: pinion sides, continuity lint, roller span, S3-1 / S3-3 senses, K7 swept rows.
```
2. Detail 1.5, Cross-review line (line 377 as read today).
Old:
```
Cross-review: The Loftsman (bevel apex, gear ratio arithmetic, pinion force resolution), The Topologist (pinion side and spin sense; up-thrust and torque loop order).
```
New:
```
Cross-review: The Loftsman (bevel apex, gear ratio arithmetic, pinion force resolution), The Topologist (pinion side and spin sense; race contact sense; face-link load sense; torque, weight, stall-fault and lateral loop order).
```
