## Motor acceptance

Bases: drill 23HS30-3004S (12.1a); lift 17HS19-2004S1 (`liftmotor.model`); iris NEMA 17, no part-number basis, sized here on the 17HS19-2004S1 numbers used in 12.1a. HARD = reject on failure. MARGIN = changes margin only; the motor is accepted inside the threshold. Every motor in a set is the same model (one STEP train per set, equal load share at eta 0.90; 12.1a section 6).

### Motor register

| Motor | Set | Basis | Gearbox | Found model / label | Accept or reject |
|---|---|---|---|---|---|
| D1 | Drill | 23HS30-3004S | none | in hand, model not yet read | |
| D2 | Drill | 23HS30-3004S | none | | |
| D3 | Drill | 23HS30-3004S | none | | |
| I1 | Iris | NEMA 17 (17HS19-2004S1 numbers) | none | | |
| I2 | Iris | NEMA 17 (17HS19-2004S1 numbers) | none | | |
| I3 | Iris | NEMA 17 (17HS19-2004S1 numbers) | none | | |
| L1 | Lift | 17HS19-2004S1 | none | | |
| L2 | Lift | 17HS19-2004S1 | none | | |
| L3 | Lift | 17HS19-2004S1 | none | | |

### Drill

| Field | Basis value | Accept threshold | Reject condition | Source | Kind; margin at threshold |
|---|---|---|---|---|---|
| Frame (NEMA size, bolt pattern, pilot) | NEMA 23: flange 57 square, 4 holes on 47.14 square, pilot 38.1 x 1.6 | flange 56 to 58 square, hole centres 47.1 +-0.3, pilot 38.1 | any other frame (NEMA 17 42.3, NEMA 24 60 square / 50 holes) | step12.1a_motor_designer_speed.md section 1; proposed_params.yaml `pinion.motor_body` 57.2 | HARD: motor plate and pinion axis |
| Holding torque | 1.9 N m | >= 1.2 N m (120 N cm, 170 oz-in, 12.2 kg cm) | < 1.2 N m | step12.1a_motor_designer_speed.md section 1 | MARGIN above the hard floor 0.56 N m (10 N m at the drill / (3 x 6)). At 1.2: full-current hold at the drill 21.6 N m against the 10 N m cap (2.16); basis A load/pull-out 0.73 (fails A, passes B); under the R4 cap the cut torque left is 3.15 N m at any accepted motor |
| Rated phase current | 3.0 A | record; 1.0 to 4.2 A typical | none (information only) | step12.1a_motor_designer_speed.md section 1 | information; driver cap 1.24 A peak at the 23HS30 k_t (recheck r6) |
| Phase resistance | 1.12 ohm | 0.4 to 2.5 ohm per phase, both phases within 10 % | open phase; either phase to case reads anything but open; outside 0.4 to 2.5 | step12.1a_motor_designer_speed.md section 1 | HARD for open/short/unequal; MARGIN for value |
| Inductance (if readable) | 4.8 mH | <= 9.6 mH | > 9.6 mH | step12.1a_motor_designer_speed.md section 1; recheck_r6 H9 | MARGIN: capped-current knee 746 x 4.8/9.6 = 373 rpm against 180 rpm needed (2.07) |
| Step angle | 1.8 deg | 1.8 deg (200 steps/rev) | 0.9 deg, 7.5 deg or 15 deg | step12.1a_motor_designer_recheck_r6.md sync | HARD: common STEP train, i_i = i_d = 6 |
| Body length | 76 mm | <= 77 mm, flange face to back cover | > 77 mm | proposed_params.yaml `pinion.motor_length` 76 (ASSUMED, no source) | HARD: 76 is the only fitted length; 1 mm maker spread |
| Shaft diameter | 8 mm | 8.0 or 6.35 mm, all three equal | 10 mm or other; mixed diameters in the set | proposed_params.yaml `pinion.motor_shaft_od` 8 (ASSUMED) | HARD for equality; the jaw-coupling bore follows the motor found |
| Shaft flat or key | flat (ASSUMED) | single flat, round, or keyed | double flat ground off-centre, damaged or bent | proposed_params.yaml `pinion.motor_shaft_od` | MARGIN: set screw on the flat or key in the hub |
| Shaft length | 21 mm from flange face | >= 21 mm | < 18 mm | proposed_params.yaml `pinion.motor_shaft_length` 21 | HARD below 18 (hub engagement 11); 18 to 21 MARGIN, engagement 11 to 14 |
| Lead count | 4 | 4, 6 or 8 | 5 (common joined inside) | step12.1a_motor_designer_speed.md section 1 | HARD for 5; 6 lead: one half-coil per phase; 8 lead: parallel |
| Bearings and detent | smooth, even detent | even clicks, no play | grinding, notchy, radial or end play felt | bench check B3 | HARD |

### Iris

| Field | Basis value | Accept threshold | Reject condition | Source | Kind; margin at threshold |
|---|---|---|---|---|---|
| Frame (NEMA size, bolt pattern, pilot) | NEMA 17: flange 42.3 square, M3 on 31.0 square, pilot 22 x 2 | flange 42 to 42.5, hole centres 31.0 +-0.2, pilot 22 | any other frame | proposed_params.yaml `pinion.iris_motor_body` 42.3; params.yaml `liftmotor.bolt_pattern` | HARD |
| Holding torque | 0.59 N m | 0.40 to 0.65 N m (40 to 65 N cm, 57 to 92 oz-in) | < 0.40 or > 0.65 N m | step12.1a_motor_designer_speed.md section 4 | MARGIN: iris demand has no source (sync only, 12.1a handoff R9). At 0.40 the spider hold is 57.3 x 0.40/0.59 = 38.8 N m. At 0.65 the 12.1b member loads rise 10 % (braking 63.7 to 70.2 N m) and the rod torque on the capped drill set rises (recheck_r6 correction 3) |
| Rated phase current | 2.0 A | record; 1.0 to 2.5 A typical | none (information only) | step12.1a_motor_designer_speed.md section 1 | information; step-stick drivers at Vref about 0.75 V (12.1a handoff line 78) |
| Phase resistance | 1.4 ohm | 0.8 to 4.0 ohm per phase, both phases within 10 % | open phase; phase to case; outside 0.8 to 4.0 | step12.1a_motor_designer_speed.md section 1 | HARD for open/short/unequal; MARGIN for value |
| Inductance (if readable) | 3.0 mH | <= 6.0 mH | > 6.0 mH | step12.1a_motor_designer_speed.md section 1 | MARGIN: 17HS19 flat past 800 rpm at 48 V; at 2x L about 400 rpm against 180 needed (2.2) |
| Step angle | 1.8 deg | 1.8 deg | 0.9, 7.5 or 15 deg | step12.1_feasibility.md kinematics (0.050 deg per full step) | HARD: common STEP train with the drill set |
| Body length | 48 mm | <= 48 mm | > 48 mm | proposed_params.yaml `pinion.iris_motor_length` 48 | HARD: 48 is the only fitted length |
| Shaft diameter | 5 mm | 5.0 mm | 6.35, 8 or other | proposed_params.yaml `pinion.iris_motor_shaft_od` 5 | HARD: jaw-coupling bore 5 |
| Shaft flat or key | D-flat | D-flat or round | damaged or bent | params.yaml `liftmotor.shaft_od` (17HS19 D-flat 4.5) | MARGIN |
| Shaft length | 21 mm usable | >= 21 mm from flange face | < 18 mm | proposed_params.yaml `pinion.iris_motor_shaft_length` 21 (14 hub + 6 plate + 1 gap) | HARD below 18; 18 to 21 MARGIN, hub engagement 11 to 14 |
| Lead count | 4 | 4, 6 or 8 | 5 | step12.1a_motor_designer_speed.md section 1 | HARD for 5 |
| Bearings and detent | smooth, even detent | even clicks, no play | grinding, notchy, play | bench check B3 | HARD |

### Lift

| Field | Basis value | Accept threshold | Reject condition | Source | Kind; margin at threshold |
|---|---|---|---|---|---|
| Frame (NEMA size, bolt pattern, pilot) | NEMA 17: 42.3 square, M3 on 31.0 square, pilot 22 x 2 | flange 42 to 42.5, M3 holes on 31.0 +-0.2 | any other frame | params.yaml `liftmotor.body`, `bolt_pattern`, `pilot` | HARD: four M3 x 36 standoffs |
| Holding torque | 0.59 N m | >= 0.57 N m (57 N cm, 81 oz-in, 5.8 kg cm) | < 0.57 N m | params.yaml `liftmotor.holding_torque` | HARD. Demand 0.355 N m at 150 rpm (84.5 % of 0.42) and 0.375 at the 450 rpm rapid. With the basis curve scaled to 0.57: 150 rpm use 87.5 %, rapid use 99.5 % |
| Rated phase current | 2.0 A | record; 1.5 to 2.5 A typical | none (information only) | params.yaml `liftmotor.rated_current` | information; pull-out curve taken at 2 A, 24 V |
| Phase resistance | 1.6 ohm | 0.8 to 2.4 ohm per phase, both within 10 % | open; phase to case; > 2.4 ohm | params.yaml `liftmotor.model` | HARD for open/short/unequal; MARGIN for value, proxy for inductance |
| Inductance (if readable) | 3.0 mH | <= 3.6 mH | > 3.6 mH | params.yaml `liftmotor.model` | MARGIN: rapid at 99.5 % has no room for a lower knee; above 3.6 the 450 rpm rapid cap drops (Sean S2) |
| Step angle | 1.8 deg | 1.8 deg | 0.9, 7.5 or 15 deg | params.yaml `liftmotor.model` | HARD: 0.9 deg halves the speed at the same step rate and has less torque at speed |
| Body length | 48 mm | <= 60 mm with rear plug; <= 75 mm with side or flying leads (95 keep-out) | > 60 mm with rear plug, or body + plug + 20 cable bend > 95 mm | params.yaml `liftmotor.rear_keepout` 95, `liftmotor.length` 48 | HARD; margin 0 at threshold, 12 mm at the basis |
| Shaft diameter | 5 mm | 5.0 mm | 6.35, 8 or other | params.yaml `liftmotor.shaft_od`; release/bom.md coupling 5 to 8 | HARD: coupling bore 5 |
| Shaft flat or key | D-flat 4.5 | D-flat or round | damaged or bent | params.yaml `liftmotor.shaft_od` | MARGIN |
| Shaft length | 24 mm | 21 to 25 mm from flange face | < 19 mm or > 25 mm | params.yaml `liftmotor.coupling_length` 36 (shaft 24, gap 1) | HARD: engagement (L - 5)/2 = 8.0 at 21; > 25 strikes the D8 screw end |
| Lead count | 4 | 4, 6 or 8 | 5 | params.yaml `liftmotor.model` | HARD for 5 |
| Bearings and detent | smooth, even detent | even clicks, no play | grinding, notchy, play | bench check B3 | HARD |

### Gearbox ruling

| Set | Ruling | Deciding number |
|---|---|---|
| Drill | rejected (R9 permits a gearbox only if fitted and carried by its housing; none is fitted) | i_d g >= 5.57 is met at g = 1 by the bevel i_d = 6; a gearbox adds about 60 mm on a 76 mm fitted length and about 1 deg backlash between drill and iris bevels |
| Iris | rejected | i_i = i_d = 6 on one STEP train gives 0 commanded mismatch; any g other than 1 breaks it (one tooth off gives 1.28e-2, 138 deg/min of iris drift) |
| Lift | rejected | direct drive uses 84.5 % at 150 rpm; a 5:1 head needs 2250 motor rpm for the 450 rpm screw rapid, past the curve (0.37 N m already at 500 rpm), and adds about 30 mm against the 95 mm keep-out |

A found geared NEMA 17 is rejected for iris and lift. A found geared NEMA 23 is rejected for the drill. No set uses a gearbox; geared NEMA 17s are not needed.

### Substitutes

| Cross-use | Allowed | Deciding number |
|---|---|---|
| NEMA 23 into an iris or lift slot | no | flange 57 against 42.3; holes 47.14 against 31.0 |
| NEMA 17 into a drill slot | no | frame 42.3 against 57; and running at the drill 3 x 0.41 x 6 x 0.9 = 6.64 N m, below the 7.43 N m iris rod torque that pulls the drill set out of step (recheck_r6 correction 3) |
| Lift-accepted NEMA 17 into iris | yes, if body <= 48 and holding <= 0.65 | 17HS19-2004S1 passes both sets |
| Iris-accepted NEMA 17 into lift | only if holding >= 0.57 | lift floor 0.57 N m |

Fill the lift set first with the strongest motors (>= 0.57, <= 60 body); give the iris set the rest (0.40 to 0.65, <= 48 body).

### Part-number reading

| Label | Frame | Body mm | Holding N m | Current A | Set it fits | Status |
|---|---|---|---|---|---|---|
| 23HS30-3004S | 23 | 76 | 1.9 | 3.0 | drill | on record |
| 23HS22-2804S | 23 | 56 | 1.26 | 2.8 | drill | catalog, UNVERIFIED |
| 23HS45-4204S | 23 | 112 | 3.0 | 4.2 | none (body > 77) | catalog, UNVERIFIED |
| 17HS19-2004S1 | 17 | 48 | 0.59 | 2.0 | lift or iris | on record |
| 17HS24-2104S | 17 | 60 | 0.65 | 2.1 | lift | catalog, UNVERIFIED |
| 17HS8401 | 17 | 48 | 0.52 | 1.8 | iris | catalog, UNVERIFIED |
| 17HS4401 | 17 | 40 | 0.40 | 1.7 | iris | catalog, UNVERIFIED |
| 17HS13-0404S | 17 | 34 | 0.28 | 0.4 | none | catalog, UNVERIFIED |

StepperOnline-style numbers: first two digits = frame; after the dash, first three digits = current x 100 (200 = 2.00 A), last digit = lead count. UNVERIFIED rows: confirm with bench checks.

### Bench checks

- B1 Phase pairs: meter on ohms; two leads that read a few ohms are one phase; leads that read open are different phases. Four leads give two pairs; six leads give two groups of three (centre lead reads half); eight leads give four pairs.
- B2 Resistance: both phases within 10 % of each other and inside the set's range (drill 0.4 to 2.5, iris 0.8 to 4.0, lift 0.8 to 2.4 ohm); any lead to the metal case must read open.
- B3 Detent: turn the shaft by hand unpowered; 200 even light clicks per turn, no grinding, no play when rocked sideways or pushed end to end.
- B4 Pair confirm: twist the two leads of one pair together; the shaft turns noticeably stiffer.
- B5 Frame: caliper across the flange (42 = NEMA 17, 57 = NEMA 23) and between hole centres (31 or 47).
- B6 Body length: flange face to back cover, plug excluded; note whether the cable leaves from a rear plug or the side.
- B7 Shaft: caliper diameter (5, 6.35 or 8) and length from the flange face; check for a flat.

## Motors and electrical

### Drill motor checklist

Need 3, all the same model.
- [ ] Label reads 23HS30-3004S: accept; skip the rest except bench checks 2 and 3.
- [ ] Flange about 57 mm square, hole centres about 47 mm.
- [ ] Holding torque 1.2 N m or more (120 N cm, 170 oz-in, 12.2 kg cm).
- [ ] Step angle 1.8 degrees (200 steps per turn).
- [ ] Body 77 mm or shorter, flange face to back.
- [ ] Shaft 8 mm or 6.35 mm, same on all three; 21 mm or longer from the flange face.
- [ ] Four, six or eight wires; reject five.
- [ ] Each wire pair reads 0.4 to 2.5 ohm, both pairs within 10 %; no wire connects to the case.
- [ ] Shaft turns with even clicks, no grind, no play.
- [ ] No gearbox on the front.

### Iris motor checklist

Need 3, all the same model.
- [ ] Label reads 17HS19-2004S1: accept; do bench checks 2 and 3.
- [ ] Flange about 42 mm square, hole centres about 31 mm.
- [ ] Holding torque 0.40 to 0.65 N m (40 to 65 N cm, 57 to 92 oz-in).
- [ ] Step angle 1.8 degrees.
- [ ] Body 48 mm or shorter.
- [ ] Shaft 5 mm, 21 mm or longer from the flange face.
- [ ] Four, six or eight wires; reject five.
- [ ] Each wire pair reads 0.8 to 4.0 ohm, both pairs within 10 %; no wire connects to the case.
- [ ] Shaft turns with even clicks, no grind, no play.
- [ ] No gearbox on the front.

### Lift motor checklist

Need 3, all the same model. Pick these first, from the strongest motors.
- [ ] Label reads 17HS19-2004S1: accept; do bench checks 2 and 3.
- [ ] Flange about 42 mm square, hole centres about 31 mm.
- [ ] Holding torque 0.57 N m or more (57 N cm, 81 oz-in, 5.8 kg cm).
- [ ] Step angle 1.8 degrees.
- [ ] Body 60 mm or shorter with a plug on the back; 75 mm or shorter with the cable out the side.
- [ ] Shaft 5 mm, 21 to 25 mm long from the flange face.
- [ ] Four, six or eight wires; reject five.
- [ ] Each wire pair reads 0.8 to 2.4 ohm, both pairs within 10 %; no wire connects to the case.
- [ ] Shaft turns with even clicks, no grind, no play.
- [ ] No gearbox on the front.

## Legend

- NEMA 17: motor frame with a 42 mm square flange.
- NEMA 23: motor frame with a 57 mm square flange.
- 23HS30-3004S: drill basis motor label, 1.9 N m, 76 mm body.
- 17HS19-2004S1: lift basis motor label, 0.59 N m, 48 mm body.
- N m: newton metre of torque; 1 N m = 100 N cm = 142 oz-in = 10.2 kg cm.

## Findings

| No | Finding | Owner |
|---|---|---|
| 1 | Drill and iris body lengths (76, 48) are the only fitted lengths; `pinion.motor_length` 76 has no source and no outboard clearance past the motor back is on record. A longer found motor cannot be judged | Quinn |
| 2 | Iris torque demand has no source; the 0.40 floor sets the spider hold at 38.8 N m against an unsourced need | Quinn |
| 3 | Lift rapid at 450 rpm runs at 96 % of pull-out on the basis motor and 99.5 % at the 0.57 floor | Sean |
| 4 | D1 in hand: label not yet read into the register | human |

Words (excluding table cells): 889
