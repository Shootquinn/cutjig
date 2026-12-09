# Step 12.5 gaps: top end and interfaces (The Systems Engineer, 2026-12-09)

Sources: `release/` at 9f00b2c (draft under Sean ruling 20), `research/quinn/step12.1_feasibility.md`, `research/quinn/cr_scratch/step12.1a_s6_handoff.md` (weight path (A), "Sean draws" row), `research/quinn/cr_scratch/step12.1b_engineer_back_cap.md` (member table), the two 12.1a Motor Designer files, `params.yaml` `ring`, `w`, `liftload`, `liftmotor`, `research/sean/gameplan.md` rulings 15, 19 and DN 60 (d) D2 (line 272).

Framing: the top end has two owners and no release. Under (A) the handoff assigns the support boxes, bushings, stub shafts, jaw couplings and motor plates to Sean; Sean's DN 60 (d) D2 defers them to a drive-top-end step after 8.6 that has no row in his step table. Quinn's 12.1 scope (bevels, race, pinions, rod, back cap to the output spider) ends in values, not drawings, and no Quinn step after 12.5 turns them into a shop release. The only top-end feature in Sean's release is the 12 working-value support-box holes R34 to R45 in the drill ring. Nothing on the top end can be cut tomorrow; the jig find list is not blocked.

## Gap list

| Part | Released by Sean | Released by Quinn | Buy line needed | Owner | Release path | Consequence for tomorrow's sourcing |
|---|---|---|---|---|---|---|
| NEMA 23 mount: support box x3 (inner and outer bushing plates, motor plate, side plates) | NO (handoff (A) "Sean draws"; Sean gameplan line 272, DN 60 (d) D2, deferred) | NO (envelope only: step12.1b_engineer_back_cap.md member table, plates r 178.83 to 257.83, z_F -76 to 84.06) | Y | Sean | Sean drive-top-end step after 8.6 (DN 60 (d) D2); not in his step table; after 8.75 P-4 | Pick up 6061 flat as ASSUMED blank stock (section 2); no cut |
| Drill pinion x3 (16T, m 3.5, OD 65.99) | NO | NO (values: step12.1_feasibility.md Numbers for Sean, Bevels row; 4140 QT) | Y | Quinn | Quinn top-end release step (none exists after 12.5); gear cutting FLAG | Pick up 4140 round blank only, ASSUMED |
| Drill bevel ring, integral with the drill flange (96T, m 3.5, OD 337.15) | NO | NO (values: step12.1_feasibility.md Bevels, Bevel material rows; handoff H1, H8) | Y | Quinn | Quinn top-end release step; gear cutting and hard anodize FLAG; printed bevel allowed for fit mock-up only | 6061 plate 25 thick blank, ASSUMED; printed mock-up needs filament beyond the 10-spool line |
| Iris bevel ring and iris flange (96T teeth up; flange OD 252) | NO | NO (values: step12.1_feasibility.md Bevels row; handoff H2) | Y | Quinn | Quinn top-end release step | As drill bevel; flange blank 6061 plate 16 to 20 thick |
| Race: 74 x 12.7 52100 balls, V and arc hardened insert rings | NO | NO (values: step12.1_feasibility.md Race, Insert recesses rows) | Y | Quinn | Quinn top-end release step; insert rings need lathe and heat treat FLAG | Balls are a buy (82 with spares); inserts have no stock source |
| Iris drive: 3 NEMA 17, 3 iris pinions, Ø8 rod, stub shafts | NO (iris NEMA 17 not in bom.md; bom.md line 22 is the lift set only) | NO (values: step12.1_feasibility.md Kinematics, Rod rows; handoff H6, H10) | Y | Quinn | Quinn top-end release (pinions, rod); support box half in Sean's step | Motors: find per Motor Designer checklist; rod blank Ø10 steel |
| Back cap: cup, bottom plate, spacers, sun shaft, planet pins, PSRU prints | NO | NO (envelope and order: step12.1_feasibility.md Back cap row; step12.1b_engineer_back_cap.md) | Y | Quinn | Quinn top-end release step; cup needs a lathe FLAG | Bottom plate can come from the drill_ring D260 bore drop-out (12 thick 6061-T6); cup blank ASSUMED |
| Stub shafts x6, flanged bronze bushings x12, jaw couplings x6 | NO (handoff (A) "Sean draws") | NO (Ø12 stub shafts r 137.72 to 230.83: step12.1b_engineer_back_cap.md) | Y | Sean | Sean drive-top-end step (DN 60 (d) D2) | Ø12 ground rod, bushings and couplings are buys unless found, ASSUMED sizes |
| Motor wiring and harness, 9 motors on the moving ring (travel 625) | NO (assembly_order.md step 22 routes load-cell leads only) | NO | Y | NONE | No step; drivers and controller out of 12.5 scope | Cable is a buy unless found, ASSUMED length |
| Lockable isolator for the driver lock-out | NO (assembly_order.md L1 line 40 requires it; no bom.md row) | NO | Y | NONE | Sean release revision (his load and unload text) | Buy unless found, ASSUMED rating |
| Interface: support box bolt pattern on the drill ring lobes | YES as working value: drilling_templates.md R34 to R45 (lines 115 to 126); params.yaml ring.support_box_holes (line 882) ASSUMED | NO | N | Sean | Fixed in Sean's drive-top-end step before the 12 holes are drilled (DN 60 (d) D2) | None for stock; hold R34 to R45 at the bench |
| Interface: datum, z_F frame to the jig (ring underside z_F -88 = tip + 840.5) | YES: params.yaml ring.position_above_tip (line 888) | YES: step12.1a_s6_handoff.md configuration (A) table | N | Sean | Carried; stop sleeve clearance 11.68 to the drill bevel (Sean ruling 19) has no bom.md row | None |
| Interface: mass hung on the ring gear (W 63.668 kg) | YES: params.yaml w.moving_mass (line 855); top-end items ASSUMED (support boxes 3.252, NEMA 23 3 x 1.0, iris NEMA 17 1.05, pinions 3.0, ring 2.97) | YES: step12.1_feasibility.md Drill mass row 35.16 / 26.51 kg | N | Sean | Re-roll W with the found motor masses and the drill_ring solid mass | Weigh every motor found; lift is 84.5 % used at mu 0.15 |
| Interface: top-end CF-PC prints against the 300 h budget | NO (print_list.md 297.1 h is jig only) | NO (PSRU parts named CF-PC in step12.1b_engineer_back_cap.md; no print plan) | Y | Quinn | Quinn top-end release step with a print plan | Filament beyond the 10 + 1 spools, ASSUMED 2 spools |
| Barrels, iris head, output-spider interface | NO | NO (R14: "interface: other developer") | N | NONE | Other developer | None tomorrow; working test needs them, dry run (step 23) does not |

## Parts nobody releases

Stock and hardware to pick up tomorrow regardless. All sizes ASSUMED from the 12.1 envelopes; none is a cut dimension.

- 6061 plate 25 thick, two pieces at least 345 x 345 (drill and iris bevels, OD 337.15, 22.5 thick). ASSUMED.
- 6061 plate 16 to 20 thick, at least 255 x 255 (iris flange OD 252). ASSUMED.
- 6061 round Ø240 to 250 x 135 to 140, or tube OD 240 or more with wall 14 or more (back cap cup OD 236 x 128.5). ASSUMED.
- 6061 flat 60 x 10, 1000 mm; 6061 flat 60 x 6, 500 mm; 6061 flat 80 x 6, 1000 mm (support box plates, 3 boxes). ASSUMED.
- 4140 or other alloy steel round Ø70, 300 mm (6 pinions). ASSUMED.
- Steel round Ø12 ground (drill rod or silver steel), 700 mm (6 stub shafts of about 93). ASSUMED.
- Steel round Ø26, 120 mm (sun shaft); Ø20, 300 mm and Ø15, 300 mm (planet pins); Ø10, 100 mm (rod). ASSUMED.
- Steel balls 12.7 mm (1/2 in), 52100 chrome, 82 (74 plus spares). ASSUMED grade G25.
- Flanged bronze bushings ID 12, length 10 to 12, 14 (12 plus spares). ASSUMED.
- Jaw couplings: 3 with 6.35 to 8 mm to 12 mm bores (NEMA 23), 3 with 5 mm to 12 mm (iris NEMA 17); bores to suit the motors found. ASSUMED.
- Dowel pins Ø4, 20 or more; Ø3, 2. ASSUMED.
- PTFE sheet 2 thick, 100 x 100; steel shim stock 0.05 to 0.2. ASSUMED.
- M6 x 20 to 25 SHCS 12.9, 14 (flange to cap); M6 x 30 to 40 SHCS with nuts, 14 (support box to lobe); M5 x 12 to 16, 14 (NEMA 23 faces); M3 x 8 to 10, 14 (iris NEMA 17 faces). ASSUMED.
- Motor cable, flexible 4-core: 18 AWG 8 m (NEMA 23), 20 AWG 16 m (lift and iris NEMA 17); 9 four-pin connector pairs; strain reliefs. ASSUMED 2.5 m per motor.
- Lockable isolator, DC rated 60 V or more. ASSUMED.
- CF-PC filament, 2 spools over bom.md line 64. ASSUMED: PSRU prints about 1.64 kg solid, about 66 h at the release's 20 cm3/h (DERIVED from 35.16 - 26.51 kg at densities 7.85 and 1.25, ASSUMED).

## Findings

| No | Finding | Owner |
|---|---|---|
| 1 | The drive-top-end step promised in DN 60 (d) D2 has no row in the step table; support boxes, 12 bushings, 6 stub shafts, 6 jaw couplings and 3 motor plates (handoff (A) "Sean draws") have no release. | Sean |
| 2 | drilling_templates.md R34 to R45 are working values (ring.support_box_holes ASSUMED); drill the ring without them, add them when the support box is drawn. | Sean |
| 3 | W 63.668 kg carries ASSUMED top-end masses (NEMA 23 1.0 kg each, support boxes 3.252, ring 2.97) and the +1.64 kg link not re-rolled; capture lift is 84.5 % used at mu 0.15; headroom about 13 kg on the gravity term alone (0.0048 N m per kg, DERIVED). Re-roll with weighed motors and the drill_ring solid mass. | Sean |
| 4 | The lockable isolator required by load and unload L1 has no bom.md row. | Sean |
| 5 | Ruling 19's stop sleeve (11.68 to the drill bevel) has no bom.md row or part. | Sean |
| 6 | Cable route for 9 motors on the moving ring is in no assembly step; step 22 covers load-cell leads only. | Sean |
| 7 | No step turns 12.1 values into a shop release for the bevels, pinions, race inserts, back cap, sun shaft and rod; open one. | Quinn |
| 8 | Bevel and pinion teeth (m 3.5) need gear cutting; race inserts need hardening; back cap cup needs a lathe. None is on the tool list. FLAG. | Quinn |
| 9 | PSRU prints (about 66 h, DERIVED) sit outside Sean's 297.1 of 300 h and the 10-spool filament line. | Quinn |
| 10 | Barrels and iris head are the other developer's (R14); the working test needs them and no one schedules them. | Quinn |
| 11 | Tomorrow, take top-end stock only as blanks per section 2; weigh each motor found and write the mass on the list. | human |

Words (prose, excluding table rows): 569 (`grep -v '^|' | wc -w`).
