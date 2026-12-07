## Corrections to the brief

1. **No decisions section exists in the report.** research/sean/cr_scratch/step8.4_engineer_work_order.md has no heading for Sean's decisions. The four items sit in Correction 2 and section 4 (G2), Correction 5 (drive top end), Correction 6 (tray and plug), and Correction 14 with section 2 (keep-out). Correction 5 cites "section 5, item 4", which does not exist (section 5 is the gameplan lines). Corrections run 1 to 11, 13, 14, 12.
2. **One file.** research/sean/cr_scratch/step84_work_order.md does not exist (MEASURED, wc). The 31 rows are section 1.2 of the Engineer's report: 30 suite rows plus the carrier stock row.
3. **Lift motor.** The brief and the report agree: frame DECLARED to NEMA ICS 16 (42.3 face, M3 on 31.0, pilot 22.0 x 2.0, shaft 5), body length open, keep-out 95 ASSUMED (W11).

Sources read: the Engineer's report; tests/test_step8_parts.py `PARTS`; params.yaml and docs/sketches/proposed_params.yaml (groups receiver, thread, collet, chain, cone, stop, holder, nut, wingnut, base, bottom_bracket, top_bracket, printed, ring, liftmotor, jackscrew, descent, frame_upper, loadcell, tray, plug); research/quinn/sketch3d/placeholders.md; design_12.4.yaml (descent_arm); step12.4_engineer_layout.md (bottom-bracket term table); step12.2_manager_close.md (G2); step_replan_manager_open.md F-4; step2_lift_decision.md 6.1 R2-13, 6.3 G-1, G-2; gameplan Notes from Quinn 2026-12-07 (both blocks).

## 1 Part rows: complete, gaps, or envelope

Legend: **C** complete enough to build (every load, locate, fasten and print feature has a key or rule); **G** gaps (named keys missing); **E** placeholder envelope dressed as a design.

| # | Part | Grade | Missing keys or rules |
|---|---|---|---|
| 1, 2 | star members | C | none |
| 3, 4 | node wedges | C | none (`base.node_brackets` text gives walls 5, web, T-nut stations 30 and 80, DECLARED) |
| 5 | foot_gusset | G | leg and web thickness (`base.foot_gusset_wall`); crush sleeve for the 2 x M8 through the 4 mm tube wall (the load-cell seat needs `loadcell.sleeve` [14, 8.5, 56] for the same joint, DECLARED); rule for M-2: z holes on the mid-t plane, no t-asymmetric feature |
| 6 | stand_node_pad | G | screw length or blind rule for the tapped stand holes (what lies under the pad at each tapped hole is not stated) |
| 7 | stand_receiver | **E** | See 1.1. Present: `stand.envelope_r` 80, `stand.height_max` 250, `stand.form` as text (all ASSUMED), plus the 32 mm-collet `receiver.*` set. Missing: flange thickness, wall at the thread root, floor thickness (pad top z_A 8 to floor z_A 28 leaves 20, DERIVED), stand-side bolt holes and head seats, drain path, and the rule that carries `collet.length` into the receiver chain |
| 8 | collet | **E** | See 1.2. `collet.length` [96, 128] ASSUMED is a range with no rule for cone length or angle, slit length, relief-hole stations or web strain at the new length. `collet.slit_length` 25.0 is DERIVED from a 32 collet (32 - 3 - 4) |
| 9 | holder | G | `holder.length` 88.0 and `receiver.register_depth` 48.0 are DERIVED from the 32 chain (`chain.H` 30); no rule for the longer collet |
| 10 | wingnut | G | "geometry change not expected" holds only if `cone.alpha` and `chain.H` stay put (1.2). Span not settled: Quinn's model 190.28 MEASURED against S1 230.00 DECLARED, "Sean says which governs" (placeholders.md `wingnut`); no work-order line. Hand clearance under the wings to the star and pad (`wingnut.hand_clearance` 50 ASSUMED) is not tested; W2 tests g_min 10 only |
| 11 | washer | C | none |
| 12 | loadcell_box | G | lamp hole diameter and cable gland (`loadcell.lamp_hole_d`); W1 counts the hole (1) with no size |
| 13 | carrier | C | slice arithmetic only |
| 14 | column | G | rail seat: straightness and alignment rule for an HGR15 on a 60 x 60 x 4 tube face (no reference shoulder; no flatness key); 4 x M8 per column for the foot gussets (2 through the tube, 2 through the foot-plate overhang); top_guide and descent-arm cleat holes (section 4); weld sequence and fixture rule (M-7 and M-8, section 2) |
| 15 | tie_ring | G | weld sequence: `frame_upper.top_support` (DECLARED) welds the column tops to the bottom flange and the 40 stub inside the box to both flanges, so the top flange closes last over the three columns |
| 16 | rail | C | catalogue P 60, E 20 ASSUMED, not fetched (W10 carries it) |
| 17 | drill_ring | G | `ring.material` (2.97 kg on a 12 plate r 130 to 230 fits 6061, not steel, DERIVED: 6061 annulus 3.66 kg before cut-outs, steel 10.6 kg); `ring.material_form` still reads "plate (options: plate, printed, 30-6060 triangle)"; screw and nut pass-through hole with the 0.5 float; dispositions for stale keys: `ring.ear_*` (ear_s_out 291.0 DERIVED against `ring.r_max_at_rail` 235; the top bracket foot replaces the carriage ear), `ring.guide_lug_*`, `ring.guide_interface` (rods deleted with the rails), `ring.od` 420 (NO ROLE); `ring.nut_housing_height` 30 under M-3 (section 2); top-bracket M5 holes; support-box hole pattern on the lobes (section 3, D2) |
| 18 | top_bracket | G | washer plate on the ring top (size, thickness): `top_bracket.form` names it, no key |
| 19 | bottom_bracket | G | washer plate on the stabilizer top, same gap; `box_up` per section 3 D1 |
| 20 | stabilizer_ring | G | bottom-bracket M5 holes (8 per bracket) have no W4 entry on this row |
| 21 | roller_carrier | C | none |
| 22 | anchor_block, cover | G | `liftmotor.pilot` 22.0 x 2.0 is listed as an anchor-block read, but the motor face sits 36 below the block on M3 standoffs (`liftmotor.coupling_length` 36, `liftmotor.standoff`), so the pilot has no seat (section 4) |
| 23, 24 | load-cell carrier, seat | C | none (bolts, engagement, sleeves, torque all keyed) |
| 25 | top_guide | G | attachment to the column: bolt count, size, sleeve; G-7 rates it at 409.44 N up per screw (DERIVED) with no fastener keys on either side |
| 26 | descent_arm | G | cleat-to-column joint: no keys on either side. It carries N5 1852.90 N (DERIVED, one-pad bound) at `descent.pad_member_offset` 126.22 (DERIVED): 233.9 N m at the column (DERIVED, upper bound) |
| 27 | descent_pad | G | pad-to-post fasteners; shim stock set for the 0.05 coplanarity (`descent.pad_coplanar_tol`, ASSUMED) |
| 28 | jackscrew | C | none |
| 29 | coupling_sleeve | C | none |
| 30 | liftmotor | C | frame DECLARED; keep-out per D1 |
| 31 | link_rod | C | none |

Count: C 13 rows, G 16, E 2 (DERIVED from the table). The two E rows are the stand_receiver and the collet: the part the jig exists to hold the core with. The rest of the work order is detailed; the centre of it is an envelope.

### 1.1 stand_receiver

- **Bolt pattern collides with the receiver bore.** `stand.bolt_pattern` 4 x M6 on a square 90 puts the bolts at r 63.64 (DERIVED). ISO 4762 M6 head d 10 (DECLARED, ISO 4762) reaches r 68.64, counterbore 11 to r 69.14 (DERIVED). The register bore is r 67.29 (DERIVED, `receiver.register_bore_radius`) and the collet foot ring seats at r 63.79 to 66.99 (DERIVED, `collet.foot_ring_width` source). A flange outside the thread cannot hold M6 heads inside `stand.envelope_r` 80: thread major r 74.79 (DERIVED) plus a head needs r 81 or more on a 120 pad (DECLARED). The pattern was chosen from the pad side only.
- **Fix that also drains it.** Keep the square 90 and put the four heads in four side pockets in the plinth between the pad top (z_A 8) and the floor (z_A 28): flange 6, pocket 8 (DIN 7984 M6 head 4, DECLARED), floor 6 (all ASSUMED). The pockets open into the space under the `receiver.floor_hole_dia` 80 hole. Today that hole drains onto a solid steel pad and member C (pad bolts at x +-15, y +-40 leave no room for a matching pad hole, DERIVED), so cuttings collect in the cup. One feature does both jobs: hex-key access to the heads and a debris exit. New keys: `stand.flange_thickness`, `stand.floor_thickness`, `stand.bolt_pocket` (count, width, height), `stand.bolt_clear` (6.6, as `foot.m6_hole`).
- **The bolts locate; they do not carry N5.** N5 is compression through collet foot, floor, wall and flange into the pad. Wall stress at the thread root annulus r 67.29 to 72.29: 2193 mm2, 0.84 MPa (DERIVED) against `printed.yield_z` 20 MPa (ASSUMED, TDS), factor 23.7 (DERIVED). Printed-flange preload loss (`printed.preload_loss_month` 0.195, ASSUMED) does not matter for a locating joint. State that in `stand.form`.

### 1.2 Collet length drives the receiver chain

`thread.major` 149.58 (DERIVED) comes from D_T = B_f + 2 t_c + 2 H tan(alpha) - Delta + ..., with `chain.H` 30 (ASSUMED) as the cone height. `collet.length` [96, 128] has no rule that says whether the cone runs the full length.

- Cone over the full length at `cone.alpha` 10 deg: thread major grows 2 (L - 30) tan 10 = 23.27 at L 96 and 34.56 at L 128 (DERIVED), to 172.85 and 184.14 (DERIVED). The receiver breaks `stand.envelope_r` 80, and the wingnut (`wingnut.body_od` 166.28, DERIVED), the holder flange and the nut seat all re-derive.
- Same radial growth at the full length: alpha 3.15 deg at L 96, 2.37 deg at L 128 (DERIVED, atan(30 tan 10 / L)). Axial clamp stroke scales by tan 10 / tan alpha: x3.2 and x4.3 (DERIVED). That changes `wingnut.turns_to_clamp` 4.45 and the thread run. tan 2.37 = 0.041 (DERIVED) against `cone.alpha` source mu_k,min 0.25 (ASSUMED): the collet self-locks hard and needs a push-off at release.
- Height is not the limit. Floor z_A 28 to rim z_A 116.5 (DERIVED, 28 + `receiver.rim_above_floor` 88.5) is a 108.5 part today (DERIVED); +64 to +96 for the longer collet gives 172.5 to 204.5 (DERIVED), inside `printed.envelope_max` 300 (ASSUMED) and `stand.height_max` 250 (ASSUMED).

A rule is missing: `collet.cone_length` and which of `cone.alpha` or `chain.H` moves with `collet.length`. It goes to Sean at the 8.4 gate; `stand.envelope_r` cannot be set until it is ruled.

## 2 Merges M-1 to M-9

| ID | Real simplification | Basis |
|---|---|---|
| M-1 | **Yes, keep, printed.** Removes the stand, spigot, D200 shoulder and 4 x M5 shoulder bolts. Sound: compression only at 0.84 MPa (DERIVED, 1.1); lateral 100 N at a tip about 0.3 m up gives about 30 N m at the flange, 0.38 MPa bending on a 150 x 5 tube section (DERIVED, Z 79,900 mm3). Printable: 108.5 tall today, at most 204.5 with the longer collet, OD at most 160 (DERIVED) against 300. Axis-vertical printing puts the thread in the best orientation and N5 across the layers in compression. Make method stands. Fix the bolt pattern and drain (1.1) and the chain rule (1.2) | 1.1, 1.2 |
| M-2 | Yes, with a rule | Quinn's print orientation (web face on the bed, 50 along Z) makes the gusset an extruded s-z profile, mirror-symmetric in t, so l = r. It holds only if every z hole sits on the mid-t plane |
| M-3 | **Yes, only as a flat plate.** One profile cut (water-jet or laser) plus drill and tap. An integral 30-tall nut housing (`ring.nut_housing_height` 30, ASSUMED) on a 12 plate needs 30+ stock and pocketing: harder, not simpler | Write `ring.nut_housing_height` VOID (the nut floats on its shoulder screws under the plate) and re-derive `top_bracket.blade_height` 19.0, whose expr reads `ring.nut_housing_height / 2` |
| M-4 | Fewer parts (12 to 3); harder process | One 6061 block holding the bearing bore, a 2.5-wall stop sleeve (`jackscrew.stop_sleeve_od` 50, `_id` 45, DECLARED), the stop face and a switch mount is a multi-setup CNC part. Keep it if the shop has CNC; otherwise split the sleeve out as tube stock. Attachment keys missing (row 25) |
| M-5 | **Not yet.** The weldment has no joint to the column | Arm, cleat and post as one weldment is fine (welding is already in the process list through M-7). The cleat-to-column joint carries 233.9 N m (DERIVED) into a 4 mm tube wall with no keys. Through-bolts with crush sleeves, matching `loadcell.seat_attach`, keep it bolted. Welding the arm to the column puts heat near the lower rail run (the arm sits 10 below the rail-a bottom end, design_12.4.yaml `descent_arm`), so reject it |
| M-6 | Yes | one hole in a bought lid |
| M-7, M-8 | Yes as weldments, but they are **one** weldment | `frame_upper.top_support`: columns welded to the tie-ring bottom flange, stubs welded to both flanges inside the box. The upper frame is three 1965.4 columns (DERIVED) and the ring in one fixture, top flange last. Add a weld-sequence and fixture rule, and fit the rails after welding against a straightness check (row 14) |
| M-9 | Yes | symmetric profile, identical mitre |

## 3 Decisions for Sean

**D1 Keep-out against the bottom bracket: the pick is right.** Lowering the torsion-box top 37.0 (`bottom_bracket.box_up` 81.2 to 44.2, DERIVED) costs little. Box height 213.3 to 176.3 (DERIVED). Closed-section J on the gross 107-wide section falls to 0.772 (DERIVED, 4 A^2 t / perimeter). `bottom_bracket.k_crank` 3664.9 (ASSUMED) goes to 2829 nominal (DERIVED). With F-4's one-block bracket at 223 N/mm nominal and 114 low (DERIVED, step_replan_manager_open.md F-4), the bracket falls about 1.8 % at both ends (DERIVED), to 219 and 112. The path moves less than that (bracket share x1.5 path factor among frame terms). Put this figure in the decision now. The report defers it to 8.6, which leaves Sean picking without it. The rejected alternatives stay rejected.

**D2 Drive top end without a step: give it a step.** placeholders.md names Sean as owner of `drill_bevel`, `iris_bevel`, `pinion_*` and `iris_pinion_*` ("detail CAD after the handoff"). Classing them as Quinn's bought parts contradicts that record. Open a step after 8.6 for the drive top end. Before the drill ring is cut at 8.6, fix one key: the support-box hole pattern on the lobes (`ring.lobe_*` at `pinion.angle`, support box 60 wide, DECLARED by Quinn 12.1). The ring is the shared part. Machining it twice is the manufacturability cost.

**D3 Tray and drain plug: settle at 8.5 with the stand drain, and delete both.** `tray.*` describes a 560 x 520 x 25 debris tray (ASSUMED) with a drain and a knob plug. It cannot be printed in one piece at 300 (DERIVED) and has no seat on the star. With the plinth drain pockets (1.1), cuttings fall onto member C and the loose plywood and get swept. Two parts and a sheet-forming operation go away. If Sean runs wet, a bought drip tray on the plywood replaces it with nothing to design. Holding it to 8.7 separates it from the feature that decides it.

**D4 G2 flange pocket: close the sketch item; carry the feature.** G2 is a drawing defect in the frozen S3 ("Sean: S3 section only", step12.2_manager_close.md), so closing it with the freeze is right for the sketch. The insert pocket is a real feature of the drill flange that holds the S6 v_insert. Carry it as a line in the D2 drive-top-end step so it is not lost.

**Two more for the gate:** the collet chain rule (1.2) and the wingnut span 190.28 against 230 (row 10).

## 4 Interfaces defined on one side only

| # | Mating feature | Defined on | Missing on |
|---|---|---|---|
| I-1 | Stand flange 4 x M6 | pad (tapped, `mate="stand_receiver"`) | stand_receiver: no hole entry, no clearance or head-seat key; pattern collides (1.1) |
| I-2 | Foot gusset 2 x M8 through the tube, 2 x M8 through the foot plate | foot_gusset (`mate="column_{x}"`) | column row: foot-plate holes list only the 8 slot-line M8 |
| I-3 | Top bracket 2 x M5 per foot | top_bracket (`mate="drill_ring"`) | drill_ring row holes: links and nut screws only |
| I-4 | Bottom bracket 4 x M5 per foot | bottom_bracket (`mate="stabilizer_ring"`) | stabilizer_ring row: link holes only |
| I-5 | Motor pilot 22.0 x 2.0 | liftmotor (DECLARED) | anchor block: the face is 36 below the block on standoffs, so there is no seat. Write the rule "pilot unseated; M3 standoffs on 31.0 locate; the beam coupling takes the offset" and drop the pilot from the anchor-block reads |
| I-6 | top_guide to column (Quinn column at r 290) | neither | both |
| I-7 | Descent cleat to column | neither | both (233.9 N m, DERIVED) |
| I-8 | Support box to ring lobe | neither | both (D2) |
| I-9 | HGR15 to column face | column (P 60, E 20, M4 tapped, ASSUMED) | the seat: no straightness or alignment rule on a tube face |

Checked and two-sided: HGH15CA 4 x M4 on 26 x 26 (DECLARED catalogue) to both brackets; load-cell seat 2 x M8 to column (`loadcell.hole_near` 14.2, `hole_far` 9.0); foot plate 8 x M8 to the star slots (`frame_upper.foot_bolts_*`); links to ring (M8 tapped blind, Quinn) and stabilizer (D9).

## 5 Document

The report builds the right model for the 8.6 hardware. The reader loses it at three points: the decisions are spread across corrections and sections (Correction 1 above), one cross-reference is dead, and correction numbers run out of order. A "Decisions for Sean" section with the six items in section 3, each with its pick, fixes all three.

## Verdict: FIX

1. **stand_receiver bolt pattern and drain.** Basis 1.1: heads at r 68.64 cut the r 67.29 bore and the collet foot seat; the floor hole drains onto solid steel. Edit: keep square 90, add plinth side pockets (flange 6, pocket 8, floor 6, ASSUMED), new keys `stand.flange_thickness`, `stand.floor_thickness`, `stand.bolt_pocket`, `stand.bolt_clear`; add the stand-side W4 hole entry (I-1); `stand.form` text states the bolts locate only.
2. **Collet chain rule.** Basis 1.2: `collet.length` has no rule into `chain.H` or `cone.alpha`; the full-length cone at 10 deg makes thread major 172.85 to 184.14. Edit: add `collet.cone_length` and the ruling of which key moves, as a Sean decision at the 8.4 gate; hold `stand.envelope_r` until ruled; add the rule for `collet.slit_length`, `holder.length` and `receiver.register_depth` to rows 8, 9 and 7.
3. **Descent arm joint.** Basis row 26: 233.9 N m into a 4 mm wall, no keys. Edit: M-5 stays bolted; add `descent.cleat_bolts` (through-bolts with crush sleeves, as `loadcell.seat_attach`) and the column-side holes (I-7); add W9 coverage of the joint under descent_pad_post_arm.
4. **Drill ring key dispositions and M-3 form.** Basis row 17, M-3. Edit: VOID `ring.ear_*`, `ring.guide_lug_*`, `ring.guide_interface`, `ring.nut_housing_height` (re-derive `top_bracket.blade_height`); add `ring.material`, `ring.screw_pass_hole`; set `ring.material_form` to flat plate, profile-cut; add the top-bracket M5 holes (I-3) and the support-box pattern (D2, I-8).
5. **Missing interface holes.** Basis section 4, I-2, I-4, I-6. Edit: add W4 entries for the gusset holes on the column row, the bracket holes on the stabilizer row, and top_guide attachment keys on both sides.
6. **Pilot rule.** Basis I-5. Edit: drop `liftmotor.pilot` from the anchor_block reads; write the unseated-pilot rule in `liftmotor.standoff`.
7. **Weldment and rail seat.** Basis M-7, M-8, I-9. Edit: record that columns and tie ring are one weldment (top flange last), add a weld-sequence and fixture rule and a rail-seat straightness rule checked after welding.
8. **Small keys.** Basis rows 5, 12, 18, 19, 27. Edit: `base.foot_gusset_wall` and M8 crush sleeve; `loadcell.lamp_hole_d`; washer plates for both brackets; descent pad fasteners and shim set.
9. **Decisions section.** Basis Correction 1, section 3. Edit: add "Decisions for Sean" with D1 (keep the pick, add the 1.8 % figure), D2 (step the drive top end; fix the lobe pattern before 8.6), D3 (delete tray and plug at 8.5), D4 (close G2 as a sketch item, carry the pocket to D2), the collet chain rule and the wingnut span; fix the "section 5, item 4" reference and the correction order.

## Gameplan lines to change

1. Progress Log, insert after the 8.4 Engineer line (the Engineer's proposed line 5, beginning `| 8.4 | 2026-12-07 | Engineer work order and suite`):
```
| 8.4 | 2026-12-07 | Designer review (`step8.4_designer_review.md`): FIX 9. stand_receiver and collet graded envelope (stand bolt square 90 cuts the r 67.29 bore; no collet-length rule into chain.H / cone.alpha, full-length cone gives thread major 172.85 to 184.14); descent-arm cleat joint 233.9 N m unkeyed; ring stale keys and M-3 as flat plate; interface holes one-sided (I-1 to I-9). M-1 kept printed (0.84 MPa, at most 204.5 tall). Decisions: keep-out pick right (bracket -1.8 %); drive top end gets its own step; tray and plug deleted at 8.5; G2 closes as a sketch item, pocket carried. |
```

## Re-check (2026-12-07)

### Corrections to the brief (re-check)

1. **The work order is still one file.** research/sean/cr_scratch/step84_work_order.md does not exist (MEASURED). The fix pass is section 6 of research/sean/cr_scratch/step8.4_engineer_work_order.md, and Correction 6.0.1 there says the same.
2. **My FIX 1 had a defect, and the fix pass carried it.** An 8-high side pocket (`stand.bolt_pocket` [4, 14, 8], ASSUMED) leaves 4 above a DIN 7984 head (head height 4, DECLARED). A hex key cannot engage a vertical socket from the side, and the short arm of an L-key needs about 20 or more above the head (ASSUMED, common 5 mm key). The pocket is also too narrow for a spanner to swing on a hex head. Re-check item R-1 below covers this.

### FIX items

| FIX | Status | Evidence |
|---|---|---|
| 1 stand bolts and drain | **OPEN** | Applied as written (6.1 D 1, 6.2 row 7, 6.4; suite carries `stand.bolt_clear` and `stand.bolt_pocket`, MEASURED grep). It cannot be assembled: the heads in the pockets cannot be driven (Correction 2), and the pad's own T-nut bolts at x +-15, y +-40 (`base.stand_node_bolts`, ASSUMED) sit at r 42.7 (DERIVED), under the stand floor annulus (r 40 to 67.29). Once the stand is on the pad nothing reaches them, and the stand cannot be fitted while they are loose. See R-1 |
| 2 collet chain rule | CLOSED | `collet.cone_length` NEW; D5 with three options and numbers; `stand.envelope_r` held; rows 7, 8, 9 re-derive from it (6.2) |
| 3 descent cleat joint | CLOSED | `descent.cleat_bolts` [2, 14.2, 9.0], `descent.cleat_moment` 233.9 N m (DERIVED); W4 both sides; W9 `descent_cleat_joint` in N m (Correction 6.0.3). Its own rating id is correct; my wording ("under descent_pad_post_arm") mixed units |
| 4 drill ring | CLOSED | VOID list (6.4); `ring.material` 6061-T6; `ring.screw_pass_hole` 25 (DERIVED, 24 + 2 x 0.5); `ring.material_form` flat plate, profile-cut; `top_bracket.blade_height` 19.0 kept as a value with the expr dropped; I-3 and I-8 W4 entries |
| 5 interface holes | CLOSED | I-2, I-4, I-6 W4 entries (6.1 D 5); `top_guide.column_bolts` [2, 9.0, 9.0]. Heat-set inserts in the brackets with clearance holes in the metal rings (Correction 6.0.4) put the heads on metal and separate the two groups by diameter. Good change |
| 6 pilot | CLOSED | dropped from the anchor_block reads; unseated-pilot rule in `liftmotor.standoff` (6.2 row 22) |
| 7 weldment, rail seat | CLOSED | `frame_upper.weld_sequence` (ASSUMED); `guide.rail_seat_straightness` 0.283 (DERIVED, allocation [2]); W1 column datum (3 grep hits, MEASURED) |
| 8 small keys | CLOSED | `base.foot_gusset_wall` 5, `base.foot_gusset_sleeve` [14, 8.5, 56], `loadcell.lamp_hole_d` 16, both washer plates [3, 40, 40], `descent.pad_bolts` [2, 6.6], `descent.shim_set` [0.1, 0.2, 0.5] (all ASSUMED) |
| 9 decisions section | CLOSED | 6.3 D1 to D7, each leading with its pick; correction order fixed; dead reference repointed (6.1 D 9) |

### R-1 Stand to pad to member C: one bolt set, from above, through the floor hole

Pick: four M6 through the stand flange and the pad into roll-in T-nuts in C's two top slots, at x +-15, y +-25. Heads sit in the plinth's central cavity under the `receiver.floor_hole_dia` 80 hole. A long hex key reaches them straight down the receiver bore with the collet out.

- Head reach: bolt r 29.15 (DERIVED); ISO 4762 M6 head d 10 (DECLARED) to r 34.15 (DERIVED), inside the r 40 floor hole by 5.85 (DERIVED).
- Stack: flange 6 (z_A 8 to 14), cavity 8 (14 to 22, ISO 4762 head height 6, DECLARED), floor 6 (22 to 28) (ASSUMED, as the fix pass).
- Fewer operations: the pad is drilled 4 x 6.6 clearance (`foot.m6_hole`) and never tapped, so `stand.bolt_tap_drill` goes VOID. One bolt set replaces two. The A and B slot bolts drop, because C carries the location: N5 is compression, and the bolts take only the lateral and torque case (about 30 N m, Designer M-1).
- The four side pockets stay as drain exits from the cavity. They hold no bolt heads.
- Rejected alternatives: screws from below the pad into captive nuts in the pockets (needs a bench pre-assembly and still buries the pad's T-nut bolts); heads counterbored in the floor at r 63.64 (cuts the bore and the collet seat, 1.1).

### Decisions D1 to D7

| D | Pick right | Numbers | Simplest to build |
|---|---|---|---|
| D1 box top down 37.0 | Yes | 0.772 J, k_crank 2829, bracket -1.8 % (DERIVED), as in 3 D1 | Yes: the bracket gets smaller and the print margin grows |
| D2 drive top end own step, lobe holes before 8.6 | Yes | n/a | Yes: the ring is machined once |
| D3 delete tray and plug | Yes | 560 x 520 over 300 (DERIVED) | Yes: two parts and a sheet operation gone |
| D4 G2 as sketch item, pocket carried | Yes | n/a | Yes |
| D5 collet B, full-length 10 deg cone, L 96 | **Yes** | Checked: thread major 149.58 + 2 x 66 x tan 10 = 172.85 (DERIVED); wingnut body 166.28 + 23.27 = 189.55 (DERIVED); stroke and 4.45 turns unchanged (alpha kept); part 172.5 tall (DERIVED) against 300. Holder length 88 + 64 = 152 (DERIVED); collar top 147.84 + 64 = 211.84 against `stop.height_z` - `stop.g_stop` = 297.84 (DERIVED), margin 86.0. Collet wall at the big end about 5 + 96 x tan 10 = 21.9 (DERIVED): more filament, same print. `stand.envelope_r` 100 (ASSUMED) is the plinth; the receiver OD is the thread major, r 86.43 (DERIVED), with no wall outside it. A plinth of r 100 overhangs the 120 pad and stands 8 above the member and wedge tops (DERIVED, pad 8 DECLARED); W2 and W3 cover it | Yes. A breaks Quinn's receiver note item 5. C self-locks at tan 0.055 / 0.041 and needs 14 to 19 turns (DERIVED). B keeps hand release and the turn count. L 96 is 3 x 32, inside Quinn's 3 to 4 x |
| D6 T-032 at 8.7 | Yes | n/a | Yes |
| D7 wingnut span 230 | **Yes, with its cost stated** | 230 is a ceiling: `bottom_bracket.body_s` starts at 125 = wingnut r 115 + g 10 (params source, DERIVED), so a wider span reopens the bracket at park. Within 230 the wing arm falls from 31.86 to (230 - 189.55) / 2 = 20.23 (DERIVED); `nut.arrow_length` 21.86 re-derives to 10.23 (DERIVED, arm - 2 x 5). A 20 mm wing spins the nut. Clamp torque comes from the tommy bar (`nut.tommy_bar_length` 122, 4 holes, ASSUMED). 190.28 leaves 0.37 a side (DERIVED) and is unusable | Yes. Add one line to D7: "wing arm 20.23; torque by the tommy bar; arrow glyph re-derives". The `wingnut.hand_clearance` 50 W2 pair at 8.5 stands |

### Final verdict: FIX

1. **R-1 stand bolting (FIX 1 OPEN).** Basis: Correction 2 and the FIX 1 row above. Edit in section 1.4 and 6.4:

Old:
```
| `base.stand_node_bolts` | 4 x M6 at x +-15, y +-40 (C top slots); A, B slot holes set at 8.5 | ASSUMED | `base.stand_node` text | 8.5 |
```
New:
```
| `base.stand_node_bolts` | 4 x M6 ISO 4762 at x +-15, y +-25 through the stand flange and the pad into roll-in T-nuts in C's top slots (one set; no A, B slot bolts); heads in the plinth cavity, driven through the receiver floor hole with the collet out | ASSUMED | Designer re-check R-1 (head r 34.15 inside the r 40 floor hole, DERIVED) | 8.5 |
```
Old:
```
| `stand.bolt_pocket` | [4, 14, 8] (count, width, height) mm | ASSUMED | Designer 1.1; DIN 7984 M6 head height 4 (DECLARED) plus key access | 8.5 |
```
New:
```
| `stand.drain_pocket` | [4, 14, 8] (count, width, height) mm, open from the plinth cavity to the outside; no bolt heads | ASSUMED | Designer re-check R-1 | 8.5 |
```
VOID `stand.bolt_pattern` and `stand.bolt_tap_drill` (the pad is drilled clearance, `foot.m6_hole` 6.6). Suite: the stand_node_pad W4 entry "M6 tapped for the stand flange" becomes "4 x M6 clearance, coaxial with stand_receiver and the C slot lines"; the stand_receiver W4 entry keeps 4 x 6.6 at the `base.stand_node_bolts` points.

2. **D7 cost line.** Basis: D7 row. Edit in 6.3 D7, after "no grip.":

Old:
```
no grip. Rejected alternative:
```
New:
```
no grip. At 230 the wing arm is 20.23 (DERIVED, was 31.86): the wings spin the nut and the tommy bar gives the clamp torque; `nut.arrow_length` re-derives to 10.23. 230 is the ceiling: `bottom_bracket.body_s` starts at wingnut r 115 + g 10. Rejected alternative:
```

## Gameplan lines to change (re-check)

1. Progress Log, insert after the Engineer's 8.4 line (6.6 line 2, beginning `| 8.4 | 2026-12-07 | Engineer work order, suite and fix pass`):
```
| 8.4 | 2026-12-07 | Designer re-check (`step8.4_designer_review.md` Re-check): FIX 2 to 9 CLOSED; FIX 1 OPEN as R-1 (pocketed M6 heads cannot be driven and the pad T-nut bolts sit under the stand floor; one M6 set at x +-15, y +-25 through flange and pad into C, driven through the floor hole); D1 to D7 picks right; D5 numbers check (thread major 172.85, collar margin 86.0); D7 adds the 20.23 wing-arm cost and the 230 ceiling. |
```
