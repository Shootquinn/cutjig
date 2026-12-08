# Step 8.6 exploratory gate: the Designer (2026-12-08)

Inputs read: `research/sean/cr_scratch/step8.6_engineer_exploratory.md`, `results/probes/step8_parts.json` (PROBE_OK, 89 instances), `results/step8_ratings.json`, all six PNGs in `docs/renders/step8.6/`, work order rows 14 to 31 and merges M-3, M-4, M-5, M-7, M-8, `params.yaml` (ring, link, descent keys), `build_parts/ring.py`, `build_parts/lift_stack.py`, `build_parts/ring_brackets.py`. Column-frame hole positions were computed from the probe (s radial from the jig axis, t tangential, z_S).

Tags: MEASURED (probe, solid, render or document), DERIVED (computed here), DECLARED (catalogue or standard), ASSUMED (working value).

**Verdict: FIX** (8 items, section 6). Every 8.6 part is built, and the exploratory build will teach us what it needs to. Two parts are missing a functional feature: the link rod has no length engaged in either of its mates, and the column has no crush sleeves at the top-guide bolts. Two features are drawn but cannot be made: the ring nut-screw ligament and the Engineer's proposed cleat bolt positions. The renders hide the parts Sean most needs to judge: the nut at the stop and the carriage under each bracket.

## Corrections to the brief

1. **Option (d) as written does not cover the short case.** The brief says "cap capture speed with a 2.2 A driver". The Engineer's text says "capture runs at 450 rpm max with a 2.2 A driver". The capture lift that is 3.7 percent short runs at 150 rpm (DERIVED, Engineer section 1). 450 rpm is the rapid case. Capping speed at 450 does nothing for capture at 150, and 2.2 A is above the motor's 2.0 A rating (DECLARED). Section 3(d) covers it.
2. **The proposed full-face cleat bolts (s 268 / 312) cannot be built on a 60 x 60 x 4 tube.** Section 3(a).
3. **The link rod in the model does not reach its mates.** The rod runs z_S 1002.39 to 1744.39 (MEASURED, probe bbox), which is stabilizer top to ring underside. The Engineer lists "link rods in the ring inserts (0.15)" as a designed contact. It is a 0.15 radial gap at a face, and nothing engages.
4. **Cut length disagrees.** Work order row 31 says "cut 742". `link.mass` uses rods 791.5 long (DERIVED, params). 742 is `link.length`, the clear span (DERIVED, expr in params), and it is not a cut length.

## 1 Completeness per part (LLM-PLM 7.6 Pass 1)

The mates check uses probe hole centres moved into each column's frame (MEASURED). The three columns carry the same 8.5 gusset, seat, cleat and top-guide positions in s and z (MEASURED).

| Part | Load path | Location / mates, holes both sides | Retention, welds, print | Result |
|---|---|---|---|---|
| column (3) | foot weld a4, foot rating sf 5.01 | 25 x M4 tap 3.3 matches 12 + 13 rail holes at pitch 60; gusset 8.5 at s 290, t +-28, z 121 / 161 on both walls; seat 14.2 near / 9.0 far at s 278, z 985 / 1045; cleat 14.2 / 9.0 at s 280 / 300, z 1125.5; top guide 4 x 9.0 at s 262 / 318, t +-15, z 1929.5 (all MEASURED) | foot weld a4 called; **top-guide bolts have no crush sleeve**: the near wall is drilled 9.0 where the seat and cleat use 14.2 for the same job | **FAIL** (FIX 2) |
| column handedness | - | near-wall side: a +28 seat / +28 cleat, b -28 / -28, c -28 seat / +28 cleat (MEASURED). That is three drilling patterns, where M-7 asked for "one part design for 9 pieces" | needs a / b / c marks and one drill template per face | pass, production note P-1 |
| tie_ring (1) | welded box, stubs over the columns | r 200 to 326, 50 tall; support box 10.0 (MEASURED) | welds and sequence in features; 3 x D6 vents | pass; manufacturability, section 4 |
| rail (6) | M4 into the column | D4.5 / cbore 7.5 x 5.3, pitch 60, end 20 (DECLARED, HIWIN HGR15) | - | pass; the cut end sets E, see P-2 |
| drill_ring (1) | nut flange bears on the plate underside | link 3 x 8.3, pass 3 x D25, nut 9 x M5 tap 4.2 on PCD 32, bracket 12 x 5.5, support box 12 x 6.6 (MEASURED) | **M5 tap at PCD 32 next to the D25 pass hole leaves 1.4 to the tap drill and 1.0 to the thread major** (DERIVED: 16.0 - 12.5 - 2.5) | **FAIL** (FIX 3) |
| link_rod (3) | ring to stabilizer, tension and compression | **does not enter the ring insert or the stabilizer D9** (MEASURED bbox, section 0 item 3) | insert, lock nut, DIN 6319 C/D pair, nut and jam nut are in the features text only | **FAIL** (FIX 4) |
| top_bracket (3) | ring to HGH15CA | 4 x 4.5 on 26 x 26 matches carriage M4 at x +-13, z 1681.7 / 1707.7; 4 x 6.4 inserts under ring 5.5 at +-47.4, s 198 / 214 (MEASURED) | flange face on the bed; washer slot | pass |
| bottom_bracket (3) | stabilizer to one HGH15CA, sf 4.07 | 4 x 4.5 to stab carriage; 8 x 6.4 inserts under stabilizer 24 x 5.5 (8 per bracket); 12 x D10 driver access (MEASURED) | flange face on the bed; feet contact the stabilizer 0.00 (MEASURED) | pass |
| stabilizer_ring (1) | brackets, links, carriers | 24 x 5.5, 3 x D9 link, 6 x D5 shoulder (MEASURED) | - | pass; R2-17f open |
| roller_carrier (3) | KRE32 stud | D12 stud, 2 x M4 tap 3.3 | - | pass; R2-17f collar open |
| anchor_block / cover (3 + 3) | 7000 pair in D26 x 16, shoulder D20 | 4 x M4 cover, 4 x M4 carrier, 4 x M3 standoff taps 2.5 (MEASURED) | M3 standoffs are bought and not drawn | pass; add standoffs to the BOM |
| loadcell_carrier (3) | anchor to load cell | 4 x 4.5 to anchor M4, 2 x 6.6 cell (MEASURED) | 6.28 to the motor, static | pass |
| loadcell_seat (3) | M8 from the far wall into leg taps 6.8 | mates the column 14.2 / 9.0 at z 985 / 1045 | upper hole sits on the zone edge (Engineer 6.7) | pass |
| top_guide (3) | stall up 402.61 N, sf 2.94 | 2 x 9.0 radial at t +-15 match the column; 6000 seat D26; D18 bore on D14 (2.0 radial); boss bottom 1895.39 (MEASURED) | home-switch tab, 2 x M2.5 (2.05) at s 192 / 202, pitch 10 (MEASURED). The switch and its trip point are not modeled | pass; P-5 |
| descent_arm (3) | N5 at the pad, arm sf 4.05 | cleat 2 x 9.0 match the column 14.2 / 9.0; post 2 x M6 tap 5.0 match the pad 6.6 (MEASURED) | weld a6 called; **cleat joint sf 1.68** | **FAIL** (FIX 1) |
| descent_pad (3) | bearing on the post | 2 x 6.6 | shims 0.1 / 0.2 / 0.5 | pass |
| jackscrew (3) | nut to anchor pair | D8 coupling end, D10 journal, D10 top journal (bores 10, DECLARED 7000 / 6000) | locknut M10x0.75 is named in the features text and not drawn. It carries stall-up 402.61 N into the anchor pair | pass for exploratory; P-4 |
| coupling_sleeve (3) | guard only | clipped over the standoffs | bent 1 mm box | pass; section 4 |
| liftmotor (3) | face 1087.99, M3 on 31.0, pilot 22 x 2 (DECLARED, NEMA ICS 16) | keep-out 95, box top 10.00 at top_stop (MEASURED) | - | pass; motor pick 3(d) |

Not modeled and not required here: enable lamp wiring path (lamp is at the load-cell box, 8.5), driver lock-out (rule, Design Note 55 (8)).

## 2 Renders for Sean's M2 check

| Render | What Sean judges | View / up | Readable alone? | Edit |
|---|---|---|---|---|
| V1 ring plan | ring inside r 235 at the rails; lobes; holes | -z / +y, labeled | Mostly. Five hole classes are unlabeled, so Sean cannot tell link from nut from bracket from support box. The lobes cross the red r 235 circle between the columns, which reads as a violation until you know the limit applies only at the rails | R-1 |
| V2 bracket / keep-out | box top 10.00 below the keep-out at top_stop | -t / +z, labeled; **no horizontal axis label** | **No, needs a walkthrough.** The lower rail and the HGH15CA are not drawn. The bracket feet are out of plane, so the bracket body stops 40 below the stabilizer and looks disconnected (bracket top z_S 1072 at t = 0; feet reach 1112.39, contact 0.00, MEASURED) | R-2, R-3 |
| V3 top guide / stop | the stop and the 9.0 gap | -t / +z, labeled; no horizontal axis label | **No, misleading.** The stop is the nut against the boss, and the nut is not drawn. The page shows a boss, a ring 9.0 below it and no contact. The top bracket also floats about 19 below the ring because its bars are out of plane | R-2, R-4 |
| V4 column / tie ring | column top in the box; foot | right panel -t / +z; **left panel has no view or up label** | Left needs a walkthrough: the column stubs, the box webs and the 3 mm sliver at s 320 to 323 are not named. No weld marks on the box | R-5 |
| V5 descent arm | arm, cleat, post, pad | left -z / +y, right -t / +z, labeled | **Left, no.** A section at the bolt plane cuts the cleat into three strips and opens gaps in the column walls, so it reads as broken parts. It is drawn in world xy at 150 deg. The right legend lists drill_ring with no ring drawn. The pose that matters for the pad is capture_end (ring on the pad), but the note says top_stop | R-6 |
| V6 lift stack | the whole stack along the screw | -t / +z, labeled; no horizontal axis label | Yes, except that the nut, the 7000 pair and the locknut (Quinn solids) are absent from a lift-stack section | R-2, R-4 |

Missing views: none of the six shows the **rail, carriage, bracket and ring stack** (G-3, R2-4), or the **stabilizer plan** (links, 8 bolts per bracket, roller carriers, the R2-17f collar). Add R-7.

Render edits (each in `build_parts/step86_render.py`):
- R-1: one callout per hole class in V1 (D8.3 link, D25 pass, M5 nut, D5.5 bracket, D6.6 support box). Relabel the red circle "r 235 limit at the rail azimuths only".
- R-2: label the horizontal axis in V2, V3 and V6: "s, radial from the jig axis (mm)".
- R-3: in V2, draw rail_lower_a and stab_carriage_a (Quinn solid, translated to top_stop) and add a second panel at the feet plane, showing the feet on the stabilizer.
- R-4: in V3 and V6, draw nut_a, the 7000 pair and the locknut as hatched ghost outlines from `jig3d_start.step`, translated per pose and labeled "Quinn". In V3, mark nut-top-to-boss contact 0.00 and ring-top-to-boss 9.0.
- R-5: in V4 left, add view / up, and label "column stub", "inner web", "outer web" and the weld runs.
- R-6: redraw V5 left as an outline plan in the column frame (s, t), not a section, with "cleat", "arm", "post", "pad" and the bolt axes labeled. In V5 right, draw the ring at capture_end resting on the pad, or drop it from the legend.
- R-7: two new renders. V7 is a section on the top-bracket bolt plane (t = +13), with rail, HGH15CA, washer plate, bracket flange, ring, and the M4 and M5 bolts. V8 is the stabilizer plan.

## 3 The Engineer's open items, with picks

### (a) Descent cleat joint: pick a vertical cleat plate, bolts on the tube centreline

**Pick.** Weld a vertical plate, 12 thick and 40 wide (s 270 to 310) by 80 tall (z_S 1085.5 to 1165.5), to the arm end. Bolt it to the column side face with 2 x M8 8.8 at s 290, z_S 1100.5 and 1150.5 (pitch 50 in z). Keep the 14 OD crush sleeves: 14.2 in the near wall, 9.0 in the far wall. This works: sf 3.88 (DERIVED, the Engineer's interaction method):
- In-plane twist 191.8 N m over a pitch of 50 gives 3836 N per bolt. Direct shear is 926 N per bolt. Worst shear is 4762 N against Vy 19315 N.
- The out-of-plane 113.0 N m is taken in tension about the plate's lower edge, with a lever of 65 to the top bolt (ASSUMED, prying not counted): 1738 N against Ty 23424 N.
- Interaction gives (0.247^2 + 0.074^2)^0.5 = 0.258, so sf 3.88.

The holes sit on the flat at the tube centreline, the same line as the gusset bolts. The bolts drop from M8 x 150 to about M8 x 90. This removes the two 9 mm holes about 80 deep through the present cleat block (DERIVED from the M8 x 150 note in V5 and the arm bbox t 30 to 112, MEASURED). Clearances: the seat shelf top is 1059.99, 25.5 below the plate. The rail taps on the s 260 wall start at z_S 1179 (DERIVED, 1159 + 20). The top and bottom brackets stay at s <= 232 (MEASURED).

**Rejected alternatives.**
- **Full-face cleat s 262 to 318, bolts s 268 / 312, sf 2.74.** It cannot be built. The tube cavity runs s 264 to 316. A 14 OD sleeve on s 268 spans 261 to 275, which puts 3 mm of sleeve inside the s 260 to 264 wall. The 14.2 near-wall hole edge at s 260.9 cuts into the outer corner radius, 6.4 to 9.6 for t 4 (DECLARED, EN 10219-2, 1.6t to 2.4t). The flat starts at s 266.4 to 269.6.
- **Bolts on the flat at s 274 / 306** (pitch 32). Gives sf 2.32 (DERIVED), but the sleeve ends ride the inner fillet, and it keeps the 80-deep drilling.
- **3 bolts at pitch 20** (the Engineer's own rejection).

Cleat slip stays. Friction grip of 2 x 3000 N is below the N5 bolt shear (ASSUMED preload 15 kN, mu 0.2). After any full-stall stop, re-check the pads for coplanarity at 0.05 (fitting rule, written into the 8.7 inspection list).

### (b) W4 column a / b: test defect

The geometry is right. In the column frame, the gusset through-bolt holes are identical on a, b and c: 8.5 at s 290, t +-28, z_S 121.05 and 161.05, axis t (MEASURED, probe). On a and b, the world AABB of foot_gusset_l spans 137.6 in x (MEASURED: -322.7 to -185.2 on a), which takes in both tube walls. On c the box spans t -80 to -30 and takes in only the near wall. **Edit (test):** in `tests/test_step8_parts.py` `zone_filter`, rotate hole centres by -theta into the column frame before the zone test, as the Engineer proposes. No part change.

### (c) Drill ring 9.0 under the stop boss at top_stop: a clearance, keep it

This is not an interference. At top_stop, the nut body top (Quinn's nut, 9 above the plate) bears on the boss at 1895.39. The ring top sits at 1886.39 (MEASURED, 1756.39 + 130). The gap is set by a rigid part at a hard stop and cannot close. Its floor is 9.0 less the axial play of 0.05, so 8.95 (DERIVED, `ring.nut_mounting`). g_min 10 is the rule for free-moving pairs. **Edit (test):** add (drill_ring, top_guide_x) to the suite as a stop-set pair with minimum 8.9 at top_stop and this basis. No geometry change. Quinn's nut, the stop plane and the pose offsets stay as they are.

Rejected alternatives: lowering the nut 1 on its shoulder screws (changes Quinn's nut seat); shortening the boss (moves the stop face, which is Quinn's top_stop). If Sean wants 10.0 on the drawing anyway, the only change that leaves Quinn's items alone is a 1.0 relief faced on the boss bottom outside D26. The nut contact face inside D26 stays at 1895.39.

### (d) Motor shortfall: pick the 0.65 N m, 60-long NEMA 17

**Pick.** Buy the 60-long 0.65 N m body of the same frame (StepperOnline 17HS24-2104S class, 2.1 A; DECLARED values to be read from its sheet). It is a drop-in:
- Face, M3 on 31.0, pilot 22 x 2 and shaft 5 are unchanged (DECLARED, NEMA ICS 16).
- The body runs 60 behind a 95 keep-out (ASSUMED keep-out; no body-length cap).
- No new rule for Sean to keep.

Holding torque scales 0.65 / 0.59 = 1.10 (DERIVED). Pull-out at 150 rpm scaled by that ratio is 0.46 N m (ASSUMED) against 0.436 demand, but the scaling is not a curve read. **Gate on the sheet:** pull-out at 150 rpm >= 0.48 N m (10 percent over mu 0.20) and >= 0.41 at 500 rpm. If the sheet falls short, use the mu 0.15 hold below.

**Rejected alternatives.**
- **Run capture at mu 0.15.** This holds only while the bronze nut stays lubricated and clean. The jig makes cutting dust, so mu 0.15 is a maintenance rule with no margin at 0.20 (84.5 percent used at 0.15, 103.8 percent at 0.20, DERIVED, Engineer section 1). Keep it as the fallback, with a grease interval on the 8.7 maintenance card.
- **2.2 A driver, capped at 450 rpm.** It addresses the rapid case, not capture (correction 1), and runs 10 percent over the rated current.

Either way, keep every ramp clear of the 60 rpm dip (0.30 N m, MEASURED curve).

## 4 Manufacturability (Sean's concern)

| Part | Make as built | Concern | Simpler way | Disposition |
|---|---|---|---|---|
| tie_ring | welded box: two 5 mm annuli OD 652 / ID 400, two 3 mm strips rolled to r 200 and r 326, 3 stubs, then three 2 m columns welded in one fixture, top flange last | The hardest operation in the build. Rolling 3 mm strip to r 200 needs a slip roll. Weld heat on 5 mm annuli pulls them out of flat, and the three column axes are set by that weld | One laser-cut flat ring, 10 to 12 thick, bolted to a top plate welded on each column. Each column becomes tube + foot plate + top plate, drilled on its own; the rails are dialed and shimmed at the bolted joint. Cost: lower torsional stiffness than the box, needs a rating | Sean rules; P-3 |
| column (3) | tube 60 x 60 x 4, foot plate 210 x 210 x 10, a4 all round; 25 M4 taps, 20 x D9, 4 x D14.2, 4 x D8.5 | Three handed hole patterns; foot plate distorts at the weld | Drill templates per face (printed); transfer-punch the rail taps from each cut rail; face or shim the foot after welding | P-1, P-2 |
| descent_arm (3) | flat weldment with an 80-deep drilled cleat block | Deep drilling in a weldment; M8 x 150 bolts | Vertical cleat plate, 2 bolts M8 x 90 (pick 3(a)) | FIX 1 |
| drill_ring | 6061 plate 12, profile-cut, drilled and tapped | Fine. Support-box holes are working values; Design Note 60 D2 says they are fixed before the ring is cut | - | prerequisite |
| top_guide (3) | 6061 one body: bearing seat, boss, radial bolts, switch tab along t | 3 setups; acceptable for a machined part | - | pass |
| coupling_sleeve (3) | 1 mm sheet bent to a 42 x 42 box, 36 tall | Four bends on a 42 square need a finger brake; it is a guard only | Print it in the bracket material, clipped over the standoffs | P-6 |
| bottom_bracket (3) | printed CF-PC, 1.42 kg each, 240 x 119.4 x 107 | Long prints (4.3 kg of CF-PC for three); inserts and driver access through three walls | Acceptable as Sean prints; no change at 8.6 | note |
| rails (6) | HGR15 1200 cut to 701.4 / 762.8, one piece per bar | 701.4 + 762.8 = 1464.2 > 1200, so there is no nesting; off-cuts 498.6 / 437.2 (DERIVED) | - | as ruled (DN 55 (1)) |
| link_rod (3) | M8 class 4.6 rod | cut length (FIX 4) | - | FIX 4 |

## 5 Findings the production pass must address, per part

- **P-1 column:** stamp a / b / c on each foot plate. One drill template per face per column, since the three near-wall patterns differ (section 1). Face the foot plate flat after welding, or state the shim allowance.
- **P-2 rail / column:** the end hole distance on a cut HGR15 is set by the cut and the bar's factory E. Transfer-punch the column M4 taps from each cut rail, then tap. Leave `guide.rail_bolt_end` 20 as the drawing value only for the factory end.
- **P-3 tie_ring:** rate a flat bolted tie ring against the box, then Sean picks (section 4).
- **P-4 jackscrew:** draw the M10x0.75 locknut thread and its length on the lower journal, plus the lock-washer slot if a KM0 / MB0 is used. Stall-up 402.61 N reaches the 7000 pair through it.
- **P-5 top_guide:** declare the home switch (model, hole pitch). Pitch 10 here does not match the common 9.5 subminiature pattern (ASSUMED class, sheet not read). Show the trip at park (+125) and the 5 overtravel to top_stop (+130) in a render (DERIVED offsets).
- **P-6 coupling_sleeve:** print it, or delete it under the drivers-locked-out rule as the gear guard was (Design Note 55 (8)). Sean picks.
- **P-7 anchor:** add the 4 x M3 standoffs (length 36, DERIVED, 1123.99 - 1087.99) to the BOM.
- **P-8 loadcell_seat:** move the upper clamp hole 0.5 inside its W4 zone, or widen the zone by 0.5 (Engineer 6.7).
- **P-9 roller_carrier:** R2-17f, read the INA KRE32 sheet before the carrier is cut.
- **P-10 descent:** add "re-shim pads after any full-stall stop" to the 8.7 inspection list (cleat slip, section 3(a)).

## 6 Verdict: FIX

1. **Descent cleat joint (descent_arm).** Basis: sf 1.68 < 2.0 (MEASURED, ratings). The proposed s 268 / 312 bolts clash with the tube walls and corners (3(a)). Edit: `build_parts/lift_stack.py` cleat becomes a vertical plate 12 x 40 x 80 at s 270 to 310, z_S 1085.5 to 1165.5. Bolts 2 x M8 at s 290, z_S 1100.5 / 1150.5. `descent.cleat_bolts` source names the plate. Column cleat holes in `frame_upper.py` move to s 290, z_S 1100.5 / 1150.5 (14.2 near, 9.0 far). `step8_ratings.py` descent_cleat_joint uses the z pitch of 50 and the plate-edge lever of 65; target sf >= 2.0 (expect 3.88).
2. **Top-guide crush sleeves (column, top_guide).** Basis: M8 preload through an unsleeved 4 mm wall crushes it; the seat and cleat already use 14.2 sleeve holes (MEASURED). Edit: `top_guide.column_bolts` [2, 9.0, 9.0] becomes [2, 14.2, 9.0]. Column near-wall holes at s 262, t +-15 go to D14.2, and 14 OD sleeves 52 long are added to the BOM. Rating basis drops the "outside this rating" note.
3. **Nut-screw ligament (drill_ring).** Basis: M5 at PCD 32 beside the D25 pass hole leaves 1.0 to the thread major (DERIVED from MEASURED centres: 16.0 - 12.5 - 2.5). The thread breaks into the bore. Edit: read the vendor Tr14x3 flange-nut drawing (R2-17d). Set `ring.nut_screw_pcd` and the thread to the vendor's flange, with ligament >= 2.5 to the thread major. If the vendor PCD is 32, use M4 shoulder screws on a nut whose flange holes allow it, or pick a nut with PCD >= 38 for M5. Quinn's nut-top height (the stop face) stays.
4. **Link rod engagement and cut length (link_rod).** Basis: the rod ends at both faces (MEASURED bbox 1002.39 to 1744.39). The work order cut length of 742 disagrees with `link.mass` at 791.5 (DERIVED). Edit: in `build_parts/ring.py` `build_links`, draw the rod from the insert depth in the ring (12) down through the stabilizer (20) plus the DIN 6319 pair, nut and jam nut. Write `link.cut_length` (DERIVED stack sum) and change work order row 31 "cut 742" to that key.
5. **W4 zone test (column a / b).** Basis: section 3(b). Edit: `zone_filter` works in the column frame.
6. **Stop-set pair (suite).** Basis: section 3(c). Edit: add drill_ring to top_guide_x at top_stop, minimum 8.9, as a stop-set clearance.
7. **Renders (V2, V3, V5, V6 and two new).** Basis: section 2. V3 omits the part that makes the stop, V2 and V3 show brackets disconnected from their mates, and V5 left needs a walkthrough. Edit: R-1 to R-7.
8. **Motor (liftmotor).** Basis: capture lift is short by 3.7 percent at mu 0.20 (DERIVED, Engineer). Edit: `liftmotor.model` becomes the 60-long 0.65 N m body, with its curve values DECLARED from the sheet against the gate in 3(d). Sean confirms the buy. If the sheet fails, `liftload` capture runs at mu 0.15 with a grease interval.

## 7 Gameplan lines to change

1.
```
Old: | 8.6 | Rings, columns and rail hardware package: ring within r 235 at the rails, link holes, one-block stabilizer bracket, top bracket, rail mounting, tie ring box at r 326, anchor and load-cell carrier, descent arms, hold per Decision 7, G1, R2-17a/b/f, R2-18c; top stop and top-guide block rated to stall up 409.44 N per screw; controller I/O list (R2-1); rail straightness and parallelism against coaxiality entries [2] 0.283 and [3] 0.15; pad, post, arm and foot ratings and foot moments written back to `stop.rated_load`, `icd.column_foot_moment` | as 8.5 | as 8.5 | Not started |
New: | 8.6 | Rings, columns and rail hardware package: ring within r 235 at the rails, link holes, one-block stabilizer bracket, top bracket, rail mounting, tie ring box at r 326, anchor and load-cell carrier, descent arms, hold per Decision 7, G1, R2-17a/b/f, R2-18c; top stop and top-guide block rated to stall up 402.61 N per screw (17HS19-2004S1, T 0.59 N m); controller I/O list (R2-1); rail straightness and parallelism against coaxiality entries [2] 0.283 and [3] 0.15; pad, post, arm and foot ratings and foot moments written back to `stop.rated_load`, `icd.column_foot_moment` (255.3 N m) | as 8.5 | as 8.5 | Exploratory pass built (step8.6_engineer_exploratory.md), 176 / 179 green; Designer gate FIX 1 to 8 (step8.6_designer_exploratory_gate.md): vertical cleat plate, top-guide crush sleeves, nut-screw ligament, link rod length, W4 zone, stop-set pair, renders, motor 0.65 N m body |
```
