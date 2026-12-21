# check_ste.py: report_reporting_copy.md

FLAG total: 1. Locked-span flags: 31. Project words: 189 (ste_project.json).

| Rule | Count |
|---|---|
| NOTAPPROVED | 0 |
| UNLISTED | 1 |
| POS | 0 |
| ING | 0 |
| CONTRACTION | 0 |
| CLUSTER | 0 |
| SEMICOLON | 0 |
| LENGTH | 0 |
| PARAGRAPH | 0 |

## Unlisted words (fix, or squawk in step{N}_ste_squawks.md)

| Word | Count | First line |
|---|---|---|
| carrier | 1 | 108 |

## FLAG rows

| Line | Rule | Match | Sentence |
|---|---|---|---|
| 108 | UNLISTED | carrier | The output spider is the planet carrier of the output stage in the gearbox. |

## Locked-span flags

| Span | Line | Rule | Match | Sentence |
|---|---|---|---|---|
| L2 | 13 | ING | fixturing | The sled consists of custom fixturing to hold and actuate the drill and its core-severing iris mechanism. |
| L2 | 13 | ING | severing | The sled consists of custom fixturing to hold and actuate the drill and its core-severing iris mechanism. |
| L2 | 13 | PARAGRAPH | 11 sentences (max 6) | The core cutter test jig is built from 30-6060 aluminum extrusion and 3D-printed parts. |
| L4 | 25 | ING | standing | The frame consists of a free-standing base, three 1.5 m columns and three 1 m top bars that form the top triangle. |
| L7 | 42 | ING | cutting | The linear motion system lowers the sled and the drill into core-cutting position. |
| L11 | 64 | LENGTH | 28 words (max 25) | Six lengths of 3/4 in Schedule 40 PVC pipe connect the sled base to the drill mounting ring, an aluminum plate at the top of the sled. |
| L11 | 64 | ING | mounting | Six lengths of 3/4 in Schedule 40 PVC pipe connect the sled base to the drill mounting ring, an aluminum plate at the top of the sled. |
| L11 | 64 | LENGTH | 28 words (max 25) | The sled base also provides attachment locations for the lead nuts of the linear motion system and supports the stabilizer collar that limits drill runout during core capture. |
| L13 | 76 | LENGTH | 26 words (max 25) | The top end is the drive assembly at the head of the drill, with one drive for the drill and a separate drive for the iris. |
| L15 | 86 | ING | facing | The drill bevel is a 96-tooth ring gear with an integral flange, with the gear teeth facing down. |
| L17 | 96 | ING | connecting | Vertical reaction forces are carried by an integral ball bearing connecting the drill bevel gear and iris bevel gear. |
| L18 | 101 | LENGTH | 33 words (max 25) | The compound planetary gearbox in the back cap gives the iris drive a gear reduction ratio of 16 (in) to 1 (out), in addition to the 6-to-1 gearing from the ring and pinion. |
| L18 | 101 | ING | gearing | The compound planetary gearbox in the back cap gives the iris drive a gear reduction ratio of 16 (in) to 1 (out), in addition to the 6-to-1 gearing from the ring and pinion. |
| L19 | 106 | ING | using | This is achieved by using the iris motors to rotate the inner barrel at a different rate than the outer barrel. |
| L19 | 106 | LENGTH | 28 words (max 25) | The input sun turns relative to the back cap, and the output spider turns the inner barrel slowly against the outer barrel with a high amount of torque. |
| L20 | 112 | LENGTH | 27 words (max 25) | The outer and inner barrels are aluminum tubes of 6.0” and 5.5” OD with 1/8” walls and a PTFE sleeve in the interstitial space. |
| L21 | 119 | ING | using | The core holder takes cores from 90 to 105 mm in diameter, using an appropriately sized collet. |
| L22 | 124 | ING | clamping | A threaded wing nut drives a clamp sleeve down to compress the collet and apply an even clamping pressure to the core. |
| L24 | 136 | LENGTH | 34 words (max 25) | The jig uses PLA for most printed parts, CF-PC for gears and shaft supports, PTFE sheet for washers, aluminum plate for the drill mounting ring and 20 mm marine-grade plywood for the sled base. |
| L24 | 136 | ING | mounting | The jig uses PLA for most printed parts, CF-PC for gears and shaft supports, PTFE sheet for washers, aluminum plate for the drill mounting ring and 20 mm marine-grade plywood for the sled base. |
| L25 | 141 | CLUSTER | Every printed part fits | Every printed part fits the 360 mm build cube of the Prusa XL printer (Prusa Research, n.d.). |
| L29 | 163 | ING | wiring | One ULN2803A Darlington array drives the 18 DM556 opto inputs in common-anode wiring. |
| L33 | 183 | CLUSTER | its own column endstop | Marlin firmware homes each 100-to-1 geared lift motor to its own column endstop to level the sled. |
| L33 | 183 | POS | to level (level is approved as adj/n; verb: LEVEL (adj)) | Marlin firmware homes each 100-to-1 geared lift motor to its own column endstop to level the sled. |
| L35 | 193 | ING | wiring | Motor wiring schematic.* |
| L37 | 205 | LENGTH | 34 words (max 25) | A beam load cell on a 50 mm arm under the core holder measures the cut torque, and the logger integrates this torque over the drill rotation angle to get the load-cell cut energy. |
| L37 | 205 | POS | the cut (cut is approved as v) | A beam load cell on a 50 mm arm under the core holder measures the cut torque, and the logger integrates this torque over the drill rotation angle to get the load-cell cut energy. |
| L42 | 230 | LENGTH | 33 words (max 25) | The electrical cut energy is the 36 V trunk energy drawn during a core cut, minus the mean trunk energy of the air close before the cut and the air close after it. |
| L42 | 230 | POS | the cut (cut is approved as v) | The electrical cut energy is the 36 V trunk energy drawn during a core cut, minus the mean trunk energy of the air close before the cut and the air close after it. |
| L47 | 255 | ING | showing | Section through the iris leaves showing the spherical-shell kerf.* |
| L49 | 266 | ING | stepping | (2009). *User's manual for DM556 fully digital stepping driver* (Version 1.0). |
