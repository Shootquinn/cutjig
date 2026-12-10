# Step 12.6.0 materials r2: printed race, PETG parts, printed-part FBD (The Loftsman, 2026-12-10)

Basis: human rulings 2026-12-10 (Design Notes 32 (a), (b); race and load-math ruling quoted by the coordinator). Sources: LR6 = `step12.1a_loftsman/bevel_race_r6.json` and `step12.1a_loftsman_gears_race_r6.md`; CD = `step12.1_engineer_cad_intake.md` section 3 (CD Bearing STEPs at the repo root); LO = `step12.6.0_loftsman_review.md`; BC = `step12.1b_engineer_back_cap.md`; HO = `step12.1a_s6_handoff.md`. Frame z_F, +Z aft (up).

## 1. Race, integral in the CF-PC bevels

Basis: the human's printed PC bearing (CD Bearing races) carried a heavier drill for months: DECLARED (human, proven in use). Ball and groove form carry over; the grooves are cut into the solid bevel bodies. No inserts, no recesses.

Both bevels print teeth up, so both race faces lie on the bed (DECLARED, print orientation). The CD outer-race arc puts its contact at the crown in this axial layout (LR6 4), and on the bed face that crown is the unsupported bridge (r 146.47 to 155.53, where the arc is flatter than 45 deg; DERIVED). The CD inner-race V prints self-supporting at 45 deg. Both grooves are therefore the CD 90 deg V. Each ball has four 45 deg contacts and centres itself radially both ways.

| Key | Value | Tag, source |
|---|---|---|
| te_race.ball_d | 12.70, steel ball, bought | DECLARED (CD ball, human) |
| te_race.n_balls, pitch dia | 74 full complement on Ø302.00 (r 151.00); chord gap +0.117 per pitch | DECLARED (H5); DERIVED (2R sin(π/n) - d) |
| Groove form, both sides | 90 deg included V, 45 deg flanks | MEASURED (CD inner race, 45.00 deg cone) |
| Lower V, te_drill_flange back face (faces +Z) | apex r 151.00, z_F 4.50; depth 7.50 from z_F 12.00; width 15.00 at the face (r 143.50 to 158.50) | DERIVED (LR6 4, unchanged) |
| Upper V, te_iris_bevel underside (faces -Z) | apex r 151.00, z_F 22.46; depth 6.55 from z_F 15.91; width 13.10 at the face (r 144.45 to 157.55) | DERIVED (ball centre + 6.35 √2) |
| Ball centre | r 151.00, z_F 13.48 | DERIVED (4.50 + 6.35 √2; LR6 unchanged) |
| Contacts | r 146.51 and 155.49 at z_F 8.99 (lower) and 17.97 (upper) | DERIVED |
| Face gap | 3.91 (z_F 12.00 to 15.91) | DERIVED (LR6, unchanged) |
| te_race.web_min, drill side | 6.05 at r 151.00 (V apex to the root cone through apex z_F -32.00, heel root r 167.05 z_F 1.69) | DERIVED (LO 8 root cone); replaces 2.03 |
| Web, iris side | 7.00 at r 151.00 (V apex to the root cone through apex z_F +59.91) | DERIVED |
| te_drill_flange blank | 22.50, z_F -10.50 to 12.00 | DERIVED (BC, unchanged) |
| te_iris_bevel blank | 22.50, z_F 15.91 to 38.41 | DERIVED (H2, unchanged) |
| z stack | unchanged from LR6 section 3: bevel apexes, pinion axes, motors, iris flange z_F 23.91 to 31.91 | DERIVED |
| Mass | insert rings deleted: drill 1.47 kg lighter than MAT correction 4 | DERIVED (MAT) |

Assembly unchanged: balls drop into the drill-bevel V, the iris bevel lowers on top (LR6 4).

## 2. Materials

- CF-PC: te_drill_flange, te_iris_bevel (96T), te_pinion_drill x 3, te_pinion_iris x 3 (16T). DECLARED (DN 32 (b)).
- PETG, every other printed part: te_iris_flange; te_support_box x 3; te_backcap_cup, te_backcap_plate, te_ring_spacer_lower, te_ring_spacer_mid; te_psru suns, planets, rings (12); te_spider_in, te_spider_out (with posts, F4); te_carrier_out_top (new, F4); te_sun_shaft (with both suns, F6). DECLARED (DN 32 (b), human ruling 2026-12-10).
- Steel, unchanged: te_stub_shaft, te_rod, pins, dowels, balls, fasteners.

## 3. Printed-part free-body read

Arms are distances between the load line and the reacting support that the printed attachment adds beyond the problem's own FBD.

| # | Part | Real load path | Load the print design adds | Extra arm | Fix |
|---|---|---|---|---|---|
| F1 | te_backcap_cup, te_drill_flange | drill hangs: cup side wall (r 103 to 118) → flange → drill pinions at mean r 153.2 | 12 x M6 on PCD 142.01 (r 71.01) into heat-set inserts in the aft wall: hang load turns inward through the aft wall to r 71 and back out through the flange; inserts pulled along Z, across layers | 39.5 (r 110.5 to 71.0), in the aft wall and again in the flange | 12 x M6 on PCD 221.0 (side-wall centreline, wall r 103 to 118 above the shoulder z_F -40.20), 0 + 30n deg. Heads counterbored flush at z_F 12.00 (iris bevel bore r 114 above z_F 15.91). Bolt passes the aft wall into an M6 hex nut in a radial pocket opening at the cup OD, z_F -25; the nut bears up on the wall above it (compression). 12 inserts deleted. Arm 0 |
| F2 | te_support_box base | lift-stall fault: iris stub pushes its bushings up at r 183.83 and 213.83; ring pulls the box down | base bolted only at Sean's holes r 238 and 252 (±25) into heat-set inserts: the inner end lifts off the hub; inserts pulled across layers | 54.2 (r 183.83 to 238) | M6 from under the lobe into hex nuts in pockets in the base pad (bolt pulls the nut onto pad material below it, compression). Inner-end pair at r 190, ±25 through the ring hub: new holes in Sean's drill_ring, to the human and Sean before drilling; `ring.support_box_holes` keeps BASE_SHA until then. Arm 54.2 → 6.2 |
| F3 | te_support_box bushing seats | pinion axial thrust (toward the heel, +r) through the hub face (r 177.33) onto the inner bushing flange | separate inner and outer bushing plates (Sean's metal plate layout): thrust loads the inner plate out of its plane; the iris seat sits 135.91 above the base | 30 (bushing axis to side walls at x ±30) | one bushing tube per stub, r 178.83 to 218.83, both bushings in one bore, fused to both side walls by a horizontal rib on the stub axis: thrust runs along the tube into the rib in plane. Print the box on a side wall (build Z = tangential x): mesh loads (z) and thrust (r) lie in the layer plane. Arm 0 |
| F4 | te_spider_out, output planets | planet tooth load at mid-face z_F -80.30 to the output spider | planet pins Ø16 shanked 10 into a 12 spider, cantilevered, tops held by printed-era retainers; pin moment (and the 5.58 N m helical couple, MAT 1) taken as edge bearing at the bore lips across the spider thickness | 22.0 (z_F -80.30 to spider top -102.30) | straddle: te_carrier_out_top PETG ring r 30 to 92, z_F -71.10 to -66.10, holds the three pin tops (replaces 3 retainers + M5); 3 posts Ø16 at r 80, midway between planets, printed integral with te_spider_out (z_F -102.30 to -71.10); ring held by 3 countersunk M5 into nuts in side pockets in the posts, heads flush. Pins run to z_F -66.10. Clearances: post to planet tip 22, post to ring-gear tip 9.5, ring top to input retainers 2.70 (DERIVED, LO 3 centres r 60 / 80). Arm 0 |
| F5 | te_iris_flange on te_iris_bevel | rod torque 10.62 N m from the bevel ledge (r 114 to 126) to the disc and hub | disc rests on the ledge; no torque fastener in the plan (fastener list carries none) | load path open | 6 x Ø4 x 12 dowels vertical on r 120 at 30 + 60n deg, through the disc into the ledge 6 deep: torque in shear on the joint plane, bearing tangential in the layers of both parts. Arm 0 |
| F6 | te_sun_shaft, output sun 20T, input sun 60T | rod hex → socket (z_F -51.33 to -27.20) → shaft → output sun teeth | printed suns joined to a printed shaft by bond plus Ø3 cross pin (output) and bond (input) | none; two joints | print shaft and both suns as one PETG part (Ø124 x 94, inside the 360 cube); bond and cross pin deleted; BC assembly step 3 unchanged (suns already ride the shaft) |
| F7 | te_backcap_plate, barrel joint | barrel hangs through bond and 6 radial Ø4 dowels at z_F -123.5 into plate and cup wall | dowels in direct shear at both interfaces | none | none |
| F8 | te_ring_spacer_lower, _mid; PSRU rings | ring axial ±209.2 N through spacers in compression; ring torque 53.1 N m through radial Ø4 pins (BC) | pin load tangential, in the layer plane | none | ring pin z moves with the ring mid-face only if ring geometry changes; none |
| F9 | te_spider_in, input planets | sun thrust +Z through the bushing flange and spider onto the aft PTFE washer, compression; input stage drag only | input pins cantilever down from the spider; load is drag only | 15.5 (planet body mid z_F -41.70 to spider underside -26.20), drag load | none |
| F10 | te_drill_flange, te_iris_bevel | race at r 151.00 over the mesh at mean r 153.2, co-linear within 2.2 | tooth bending runs across layers when the ring prints flat; the flat print is the only orientation that fits Ø336.64 whole | none | none |
| F11 | te_pinion x 6 | mesh load to the stub through a Ø3 cross pin; thrust through the hub face onto the bushing flange | pinion prints axis on build Z: cross-pin bearing and tooth bending in the layer plane; overhang 30.63 is configuration (A) geometry (HO H12) | none | none |
| F12 | te_iris_flange hub boss | torque only (rod slip joint axially free, LR6 5a) | boss hangs 8 below the disc; torsion on its own axis | none | none |

## 4. Replacement text

### Detail 12.6 (`research/quinn/gameplan.md`)

| Line | Current text (names) | Replacement |
|---|---|---|
| 439 | "Bevels (OD 336.64) and pinions print in CF-PC: bending ≤ 0.284 of allowable; printed runout term 0.78 inside the 0.79 allowance (DERIVED, MAT 2); tooth creep under the drill weight is a tooth-thickness drop of the same class as the wear drop R9 accepts." | "Bevels (OD 336.64) and pinions print in CF-PC (DN 32 (b)). Every other printed part prints in PETG." (rest of the bullet stands) |
| 440 | "Race inserts hardened steel: CF-PC groove 2.77, 6061 1.20 (DERIVED, MAT 3)." | "Race grooves integral in the CF-PC bevel bodies, no inserts, no recesses: CD bearing 90 deg V form on both sides (lower apex z_F 4.50, upper apex z_F 22.46, r 151.00), 74 x 12.7 steel balls on Ø302 (DECLARED, human, proven in use; LR2 1)." |
| 441 | "Back cap cup CF-PC (Ø236, round, HR); M6 heat-set inserts for the flange bolts." | "Back cap cup PETG (Ø236, round, HR). Flange bolts 12 x M6 on PCD 221.0 through the cup wall into hex nuts in radial pockets at z_F -25; heads flush at z_F 12.00 (LR2 F1)." |
| 444 | "M6 from under the lobe into heat-set inserts in a base pad ±36 (lobe ±40). Values move only if the box rating fails, once, after 12.6.6." | "M6 from under the lobe into hex nuts in base-pad pockets, pad ±36 (lobe ±40). Inner-end pair r 190, ±25 through the ring hub goes to the human and Sean before drilling (LR2 F2). Bushing seats: one tube per stub; box prints on a side wall (LR2 F3)." |
| 451 | te_drill_flange row, Keys "te_bevel, te_flange" | Size basis adds "V groove integral, apex z_F 4.50, r 151.00 (LR2 1)"; Keys "te_bevel, te_flange, te_race" |
| 452 | te_iris_bevel row, Keys "te_bevel" | Size basis adds "V groove integral, apex z_F 22.46, r 151.00; ledge with 6 x Ø4 dowel holes on r 120 (LR2 1, F5)"; Keys "te_bevel, te_race" |
| 453 | te_iris_flange, Material "CF-PC" | Material "PETG"; Size basis adds "6 x Ø4 dowels on r 120 (LR2 F5)" |
| 454 | "te_race_v_insert, te_race_arc_insert \| 1 + 1 \| 52100 / O1, 58 to 62 HRC \| outside: turn, harden, grind (contact stress) \| ..." | delete row |
| 455 | te_race_ball "52100 G25" | "steel ball, grade G25 \| bought \| Ø12.7 on Ø302 DECLARED (CD ball, H5)" |
| 460 | te_support_box, Material "CF-PC" | "PETG"; make route "print on a side wall, 79 x 72 x 160.06"; Size basis adds "bushing tube r 178.83 to 218.83 per stub; nut pockets (LR2 F2, F3)" |
| 461 | te_backcap_cup, _plate, spacers, Material "CF-PC" | "PETG"; Size basis "BC DECLARED; cup: 12 radial M6 nut pockets at z_F -25, bolt holes on PCD 221.0 (LR2 F1)" |
| 462 | te_psru, Material "CF-PC", Make route "print (0.952, MAT 1)" | Material "PETG"; Make route "print"; Qty 10 (suns move to te_sun_shaft, LR2 F6) |
| 463 | te_spider_in, te_spider_out, Material "CF-PC" | "PETG"; te_spider_out with 3 integral posts Ø16 at r 80; new row "te_carrier_out_top \| 1 \| PETG \| print \| r 30 to 92, z_F -71.10 to -66.10 (LR2 F4) \| te_psru.carrier_*" |
| 464 | te_sun_shaft, Material "CF-PC" | "PETG"; Size basis "socket as above; output sun 20T and input sun 60T integral (LR2 F6)" |
| 465 | te_planet_pin_out "Ø20 x 40" | "Ø20, top at z_F -66.10 in te_carrier_out_top, length set in 12.6.2 (LR2 F4)" |
| 469 | "24 M6 inserts" | "24 M6 hex nuts (pocketed); 6 Ø4 x 12 dowels (iris flange); 3 M5 countersunk + nuts (carrier)" |
| 476 | "inserts 20 x 9.5, 16 x 6.92;" | delete |
| 476 | "Ratings: iris hex pocket 10.62 N m (R15); cup ring-pin bearing; flange-insert pull-out; box bushing seats 110.2 N (HO (A)) and 311 N (MAT); box-base inserts. A failing part is redesigned here." | "FBD fixes as keys: LR2 F1 to F6 (flange bolt circle and nut pockets, box nut pockets and bushing tube, carrier ring and posts, iris flange dowels, one-piece sun shaft)." |
| 476 | Done "TE-R1"; Outputs "`results/topend/ratings.json`" | Done "TE-F1" (below); Outputs: drop ratings.json |
| 481 | "Race: V 90 (apex z_F 4.5), arc R 6.40 (centre z_F 13.43), revolved in the recesses; te_race.web_min from the root cone (2.03, LO 8)." | "Race: V 90 lower (apex z_F 4.50) and V 90 upper (apex z_F 22.46), revolved into the bevel bodies; te_race.web_min from the root cone, 6.05 drill side, 7.00 iris side (LR2 1)." |
| 487 | "insert bores" | "nut pockets, dowel holes" |

### Tests (`step12.6.0_software_engineer_tests.md`)

| Test | Current text (names) | Replacement |
|---|---|---|
| TE-P5 | "V and arc insert sections" | "race groove keys (lower and upper V apex z, ball d, n)" |
| TE-P6 | "insert sections from radii" | "race web_min from the root cone and V apex" |
| TE-R1 | ratings.json rows, "each ratio ≤ 1.0" | becomes **TE-F1 FBD fixes present**: params carry `te_backcap.bolt_pcd` on the cup side-wall centreline (r 103 to 118), `te_backcap.nut_z`, `te_box.nut_pockets`, `te_box.bushing_tube`, `te_psru.carrier_*`, `te_iris_flange.dowel_*`, and no te_ key names an insert; every input names a te_ key present. Control: bolt PCD 142.01 fires; a key `*insert*` fires. Green 12.6.2 |
| TE-G8 | "V flanks ±45° through apex key; arc radius and centre keys"; source "MAT R 6.40" | "both grooves V 90, flanks ±45° through their apex keys (z_F 4.50, 22.46)"; source "CD (MEASURED, 45.00 deg cone); LR2 1" |
| TE-G10 | "insert recess and web: each groove profile inside its insert section with wall ≥ te_race wall key; least web from the root cone to the recess floor ... web_min 2.03"; control "V insert r_in 145 fires; web_min 4.21 (MAT value) fires" | "race web: least web from the root cone to each groove surface recomputes to `te_race.web_min` within 0.01 and web_min > 0 (6.05 drill side, 7.00 iris side, LR2 1)"; control "lower apex at z_F -2.0 fires; web_min 2.03 (old recess value) fires" |
| TE-B6 | required labels "recess, groove" | "groove" (recess dropped); add "nut pocket", "dowel hole" |
| TE-M5 | "each ball within 0.01 of both inserts" | "each ball within 0.01 of both V groove surfaces (te_drill_flange, te_iris_bevel)" |
| TE-L5 | "every non-CF-PC built row carries a reason" | "every built row that is not PETG carries a reason (bevels and pinions CF-PC, DN 32 (b); steel parts by route)" |
| Section A 12.6.2 quote | "ratings file has every member at ≤ 1.0" | struck; the 12.6.2 Done line reads TE-F1 for TE-R1 |
| Amendments, TE-G10 row | "control: MAT 4.21 fires" | "control: web_min 2.03 fires" |

Count unchanged at 63 (TE-R1 → TE-F1).
