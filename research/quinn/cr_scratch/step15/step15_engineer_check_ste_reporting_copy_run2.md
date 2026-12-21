# check_ste.py: report_reporting_copy.md

FLAG total: 43. Locked-span flags: 176. Project words: 105 (ste_project.json).

| Rule | Count |
|---|---|
| NOTAPPROVED | 2 |
| UNLISTED | 37 |
| POS | 4 |
| ING | 0 |
| CONTRACTION | 0 |
| CLUSTER | 0 |
| SEMICOLON | 0 |
| LENGTH | 0 |
| PARAGRAPH | 0 |

## Unlisted words (fix, or squawk in step{N}_ste_squawks.md)

| Word | Count | First line |
|---|---|---|
| adapter | 2 | 192 |
| beam | 2 | 266 |
| cone | 2 | 142 |
| current | 1 | 310 |
| degrees | 2 | 104 |
| figure | 2 | 186 |
| force (technical-noun candidate) | 2 | 274 |
| half | 1 | 142 |
| helical | 1 | 116 |
| kg | 2 | 292 |
| module | 1 | 98 |
| peak | 1 | 310 |
| pins | 2 | 116 |
| radius | 2 | 316 |
| rod | 1 | 122 |
| screws | 2 | 116 |
| socket | 3 | 186 |
| sockets | 4 | 186 |
| steel | 1 | 59 |
| table | 1 | 304 |
| v | 1 | 165 |
| wheels | 1 | 165 |

## FLAG rows

| Line | Rule | Match | Sentence |
|---|---|---|---|
| 59 | POS | its lift (lift is approved as v) | Each leadscrew hangs from the top of its column, and its lift motor is below it on a steel L-bracket. |
| 59 | UNLISTED | steel | Each leadscrew hangs from the top of its column, and its lift motor is below it on a steel L-bracket. |
| 98 | UNLISTED | module | The drill bevel has a module of 3.5 and an OD of 336.5 mm. |
| 104 | UNLISTED | degrees | The 3 pinions engage the drill bevel from below, at intervals of 120 degrees. |
| 116 | UNLISTED | helical | The 2 stages have helical gears, and the 2 ring gears turn with the back cap and the outer barrel. |
| 116 | UNLISTED | pins | The input spider and its planet pins are 1 printed part, and M6 screws attach the 5 input planets to their pins. |
| 116 | UNLISTED | screws | The input spider and its planet pins are 1 printed part, and M6 screws attach the 5 input planets to their pins. |
| 116 | UNLISTED | pins | The input spider and its planet pins are 1 printed part, and M6 screws attach the 5 input planets to their pins. |
| 122 | UNLISTED | rod | The iris motors turn the iris bevel through pinions, and a rod connects the iris bevel to the input sun. |
| 128 | UNLISTED | screws | Radial M6 screws attach the outer barrel to the back cap and the inner barrel to the output spider. |
| 142 | UNLISTED | cone | The outer surface of the collet is a cone with a half-angle of 10 degrees. |
| 142 | UNLISTED | half | The outer surface of the collet is a cone with a half-angle of 10 degrees. |
| 142 | UNLISTED | degrees | The outer surface of the collet is a cone with a half-angle of 10 degrees. |
| 142 | UNLISTED | cone | When the wing nut turns, it pushes the clamp sleeve down the cone, and the collet decreases in diameter on the core. |
| 165 | UNLISTED | v | V-wheels |
| 165 | UNLISTED | wheels | V-wheels |
| 186 | UNLISTED | socket | The drill motors use socket X, the iris motors use socket Y, and the lift motors use sockets Z, E0 and E1. |
| 186 | UNLISTED | socket | The drill motors use socket X, the iris motors use socket Y, and the lift motors use sockets Z, E0 and E1. |
| 186 | POS | the lift (lift is approved as v) | The drill motors use socket X, the iris motors use socket Y, and the lift motors use sockets Z, E0 and E1. |
| 186 | UNLISTED | sockets | The drill motors use socket X, the iris motors use socket Y, and the lift motors use sockets Z, E0 and E1. |
| 186 | UNLISTED | figure | Figure A1 shows the electrical connections, and Table A1 gives the electrical parts. |
| 192 | UNLISTED | socket | Each group of 3 DM556 drivers connects to its RAMPS socket through 1 stepstick adapter. |
| 192 | UNLISTED | adapter | Each group of 3 DM556 drivers connects to its RAMPS socket through 1 stepstick adapter. |
| 222 | POS | the lift (lift is approved as v) | The lift drivers are in sockets Z, E0 and E1 of the RAMPS board. |
| 222 | UNLISTED | sockets | The lift drivers are in sockets Z, E0 and E1 of the RAMPS board. |
| 228 | POS | the lift (lift is approved as v) | After the lift motors home, the 3 lift motors move together. |
| 253 | UNLISTED | sockets | Lift drivers in RAMPS sockets Z, E0 and E1 |
| 254 | UNLISTED | adapter | HiLetgo stepstick adapter |
| 254 | UNLISTED | sockets | RAMPS sockets X and Y to the DM556 drivers |
| 266 | UNLISTED | beam | Beam load cell |
| 274 | UNLISTED | force (technical-noun candidate) | The torque is the force on the load cell times the 50 mm arm. |
| 292 | UNLISTED | kg | The calibration weights are 0.2, 1, 2, 4 and 8 kg. |
| 292 | NOTAPPROVED | force (use v: PUSH (v), FORCE (TN)) | The 5 points give a line that changes the HX711 output into force. |
| 304 | UNLISTED | table | Table B1 compares the 2 methods. |
| 310 | UNLISTED | current | The lowest current step of the DM556 is 2.1 A peak (Leadshine, 2009). |
| 310 | UNLISTED | peak | The lowest current step of the DM556 is 2.1 A peak (Leadshine, 2009). |
| 310 | UNLISTED | force (technical-noun candidate) | The 9.0 N m limit is a force of 180 N on the 50 mm arm. |
| 316 | UNLISTED | radius | The inner face of each leaf has a radius of 67.58 mm, and the outer face has a radius of 70.75 mm. |
| 316 | UNLISTED | radius | The inner face of each leaf has a radius of 67.58 mm, and the outer face has a radius of 70.75 mm. |
| 316 | UNLISTED | figure | Figure B1 shows the kerf. |
| 332 | NOTAPPROVED | force (use v: PUSH (v), FORCE (TN)) | Load cell force on the 50 mm arm, 80 samples/s |
| 334 | UNLISTED | kg | Weights of 0.2 to 8 kg on the 50 mm arm |
| 335 | UNLISTED | beam | Beam load cell, HX711 and logger |

## Locked-span flags

| Span | Line | Rule | Match | Sentence |
|---|---|---|---|---|
| L1 | 6 | UNLISTED | quinn | Quinn Morley, Sean Keppler, Nikki Froyd, Carlos Eytan Gary |
| L2 | 13 | CLUSTER | core cutter test jig | The core cutter test jig is built from 30-6060 aluminum extrusion and 3D-printed parts. |
| L2 | 13 | UNLISTED | built | The core cutter test jig is built from 30-6060 aluminum extrusion and 3D-printed parts. |
| L2 | 13 | UNLISTED | team | The team developed a collet holder and a family of collets to hold cores from 90 to 105 mm in diameter. |
| L2 | 13 | UNLISTED | developed | The team developed a collet holder and a family of collets to hold cores from 90 to 105 mm in diameter. |
| L2 | 13 | UNLISTED | family | The team developed a collet holder and a family of collets to hold cores from 90 to 105 mm in diameter. |
| L2 | 13 | UNLISTED | consists | The sled consists of custom fixturing to hold and actuate the drill and its core-severing iris mechanism. |
| L2 | 13 | UNLISTED | custom | The sled consists of custom fixturing to hold and actuate the drill and its core-severing iris mechanism. |
| L2 | 13 | ING | fixturing | The sled consists of custom fixturing to hold and actuate the drill and its core-severing iris mechanism. |
| L2 | 13 | NOTAPPROVED | actuate (use v: START (v), OPERATE (v), PUSH (v)) | The sled consists of custom fixturing to hold and actuate the drill and its core-severing iris mechanism. |
| L2 | 13 | ING | severing | The sled consists of custom fixturing to hold and actuate the drill and its core-severing iris mechanism. |
| L2 | 13 | UNLISTED | consists | The linear motion system consists of three linear rails and three geared NEMA 17 motors attached to 1-meter-long leadscrews. |
| L2 | 13 | UNLISTED | three | The linear motion system consists of three linear rails and three geared NEMA 17 motors attached to 1-meter-long leadscrews. |
| L2 | 13 | UNLISTED | three | The linear motion system consists of three linear rails and three geared NEMA 17 motors attached to 1-meter-long leadscrews. |
| L2 | 13 | UNLISTED | geared | The linear motion system consists of three linear rails and three geared NEMA 17 motors attached to 1-meter-long leadscrews. |
| L2 | 13 | UNLISTED | three | Three NEMA 23 motors turn the drill through pinions on a 96-tooth bevel ring. |
| L2 | 13 | UNLISTED | three | Three smaller NEMA 17 motors close the iris through a second bevel ring. |
| L2 | 13 | UNLISTED | second | Three smaller NEMA 17 motors close the iris through a second bevel ring. |
| L2 | 13 | UNLISTED | second | The second bevel ring transmits torque to a compound planetary gearbox attached to the inner drill barrel. |
| L2 | 13 | PARAGRAPH | 11 sentences (max 6) | The core cutter test jig is built from 30-6060 aluminum extrusion and 3D-printed parts. |
| L3 | 18 | UNLISTED | figure | *Figure 1. |
| L3 | 18 | UNLISTED | schematic | Schematic of the whole jig with the core holder, frame, linear motion system, sled and drill labelled.* |
| L3 | 18 | NOTAPPROVED | whole (use adj: FULL (adj), ALL (adj)) | Schematic of the whole jig with the core holder, frame, linear motion system, sled and drill labelled.* |
| L3 | 18 | UNLISTED | labelled | Schematic of the whole jig with the core holder, frame, linear motion system, sled and drill labelled.* |
| L4 | 25 | UNLISTED | consists | The frame consists of a free-standing base, three 1.5 m columns and three 1 m top bars that form the top triangle. |
| L4 | 25 | ING | standing | The frame consists of a free-standing base, three 1.5 m columns and three 1 m top bars that form the top triangle. |
| L4 | 25 | UNLISTED | three | The frame consists of a free-standing base, three 1.5 m columns and three 1 m top bars that form the top triangle. |
| L4 | 25 | UNLISTED | three | The frame consists of a free-standing base, three 1.5 m columns and three 1 m top bars that form the top triangle. |
| L4 | 25 | NOTAPPROVED | form (use n: SHAPE (n); v: BE (v)) | The frame consists of a free-standing base, three 1.5 m columns and three 1 m top bars that form the top triangle. |
| L5 | 31 | NOTAPPROVED | join (use v: BOND (v), ATTACH (v), CONNECT (v)) | 3D-printed brackets join the 30-6060 aluminum extrusion at frame joints. |
| L7 | 45 | ING | cutting | The linear motion system lowers the sled and the drill into core-cutting position. |
| L8 | 51 | UNLISTED | three | A linear rail attaches to each of the three vertical columns. |
| L9 | 57 | UNLISTED | three | Three 100-to-1 geared NEMA 17 lift motors turn the leadscrews and hold the sled when the power off. |
| L9 | 57 | UNLISTED | geared | Three 100-to-1 geared NEMA 17 lift motors turn the leadscrews and hold the sled when the power off. |
| L10 | 65 | UNLISTED | carries | The sled carries the drill on the linear motion system through a 500 mm capture stroke. |
| L10 | 65 | UNLISTED | capture | The sled carries the drill on the linear motion system through a 500 mm capture stroke. |
| L10 | 65 | NOTAPPROVED | stroke (use n: TRAVEL (n)) | The sled carries the drill on the linear motion system through a 500 mm capture stroke. |
| L11 | 71 | UNLISTED | six | The bottom of the sled is a plywood sled base on six brackets attached to the bearing blocks of the linear rails. |
| L11 | 71 | LENGTH | 28 words (max 25) | Six lengths of 3/4 in Schedule 40 PVC pipe connect the sled base to the drill mounting ring, an aluminum plate at the top of the sled. |
| L11 | 71 | UNLISTED | six | Six lengths of 3/4 in Schedule 40 PVC pipe connect the sled base to the drill mounting ring, an aluminum plate at the top of the sled. |
| L11 | 71 | LENGTH | 28 words (max 25) | The sled base also provides attachment locations for the lead nuts of the linear motion system and supports the stabilizer collar that limits drill runout during core capture. |
| L11 | 71 | UNLISTED | provides | The sled base also provides attachment locations for the lead nuts of the linear motion system and supports the stabilizer collar that limits drill runout during core capture. |
| L11 | 71 | NOTAPPROVED | attachment (use n: ATTACH (v)) | The sled base also provides attachment locations for the lead nuts of the linear motion system and supports the stabilizer collar that limits drill runout during core capture. |
| L11 | 71 | UNLISTED | supports | The sled base also provides attachment locations for the lead nuts of the linear motion system and supports the stabilizer collar that limits drill runout during core capture. |
| L11 | 71 | UNLISTED | capture | The sled base also provides attachment locations for the lead nuts of the linear motion system and supports the stabilizer collar that limits drill runout during core capture. |
| L12 | 77 | NOTAPPROVED | carry (use v: TRANSMIT (v), TRANSPORT (TN)) | The 12 mm pinion shafts carry most of the drill weight, while the stabilizer collar carries some of the load. |
| L12 | 77 | CLUSTER | mm pinion shafts carry | The 12 mm pinion shafts carry most of the drill weight, while the stabilizer collar carries some of the load. |
| L12 | 77 | UNLISTED | carries | The 12 mm pinion shafts carry most of the drill weight, while the stabilizer collar carries some of the load. |
| L12 | 77 | UNLISTED | load (technical-noun candidate) | The 12 mm pinion shafts carry most of the drill weight, while the stabilizer collar carries some of the load. |
| L13 | 84 | LENGTH | 26 words (max 25) | The top end is the drive assembly at the head of the drill, with one drive for the drill and a separate drive for the iris. |
| L13 | 84 | NOTAPPROVED | separate (use adj: ISOLATED (adj), DIFFERENT (adj), NOT CONNECTED, NOT ATTACHED; v: DISCONNECT (v), DIVIDE (v)) | The top end is the drive assembly at the head of the drill, with one drive for the drill and a separate drive for the iris. |
| L14 | 90 | NOTAPPROVED | within (use prep: IN (prep), IN ... OR LESS, IN LESS THAN) | The gearbox is contained within the back cap, and the bevel-gear flange bolts to the back cap. |
| L14 | 90 | UNLISTED | bolts | The gearbox is contained within the back cap, and the bevel-gear flange bolts to the back cap. |
| L15 | 96 | NOTAPPROVED | integral (use adj: PART (n)) | The drill bevel is a 96-tooth ring gear with an integral flange, with the gear teeth facing down. |
| L15 | 96 | ING | facing | The drill bevel is a 96-tooth ring gear with an integral flange, with the gear teeth facing down. |
| L16 | 102 | UNLISTED | three | Three NEMA 23 motors drive the drill bevel gear with 16-tooth pinion gears. |
| L17 | 108 | UNLISTED | second | The iris bevel gear is a second 96-tooth ring gear that faces up. |
| L17 | 108 | UNLISTED | forces | Vertical reaction forces are carried by an integral ball bearing connecting the drill bevel gear and iris bevel gear. |
| L17 | 108 | UNLISTED | carried | Vertical reaction forces are carried by an integral ball bearing connecting the drill bevel gear and iris bevel gear. |
| L17 | 108 | NOTAPPROVED | integral (use adj: PART (n)) | Vertical reaction forces are carried by an integral ball bearing connecting the drill bevel gear and iris bevel gear. |
| L17 | 108 | ING | connecting | Vertical reaction forces are carried by an integral ball bearing connecting the drill bevel gear and iris bevel gear. |
| L18 | 114 | LENGTH | 33 words (max 25) | The compound planetary gearbox in the back cap gives the iris drive a gear reduction ratio of 16 (in) to 1 (out), in addition to the 6-to-1 gearing from the ring and pinion. |
| L18 | 114 | UNLISTED | reduction | The compound planetary gearbox in the back cap gives the iris drive a gear reduction ratio of 16 (in) to 1 (out), in addition to the 6-to-1 gearing from the ring and pinion. |
| L18 | 114 | NOTAPPROVED | addition (use n: ADD (v)) | The compound planetary gearbox in the back cap gives the iris drive a gear reduction ratio of 16 (in) to 1 (out), in addition to the 6-to-1 gearing from the ring and pinion. |
| L18 | 114 | ING | gearing | The compound planetary gearbox in the back cap gives the iris drive a gear reduction ratio of 16 (in) to 1 (out), in addition to the 6-to-1 gearing from the ring and pinion. |
| L18 | 114 | UNLISTED | five | The input stage has a 60-tooth sun, five 20-tooth planets and a 100-tooth ring. |
| L18 | 114 | UNLISTED | three | The output stage has a 20-tooth sun, three 40-tooth planets and a 100-tooth ring. |
| L19 | 120 | UNLISTED | achieved | This is achieved by using the iris motors to rotate the inner barrel at a different rate than the outer barrel. |
| L19 | 120 | ING | using | This is achieved by using the iris motors to rotate the inner barrel at a different rate than the outer barrel. |
| L19 | 120 | NOTAPPROVED | rotate (use v: TURN (v)) | This is achieved by using the iris motors to rotate the inner barrel at a different rate than the outer barrel. |
| L19 | 120 | LENGTH | 28 words (max 25) | The input sun turns relative to the back cap, and the output spider turns the inner barrel slowly against the outer barrel with a high amount of torque. |
| L19 | 120 | UNLISTED | relative | The input sun turns relative to the back cap, and the output spider turns the inner barrel slowly against the outer barrel with a high amount of torque. |
| L19 | 120 | NOTAPPROVED | amount (use n: QUANTITY (n)) | The input sun turns relative to the back cap, and the output spider turns the inner barrel slowly against the outer barrel with a high amount of torque. |
| L20 | 126 | LENGTH | 27 words (max 25) | The outer and inner barrels are aluminum tubes of 6.0” and 5.5” OD with 1/8” walls and a PTFE sleeve in the interstitial space. |
| L20 | 126 | UNLISTED | interstitial | The outer and inner barrels are aluminum tubes of 6.0” and 5.5” OD with 1/8” walls and a PTFE sleeve in the interstitial space. |
| L21 | 134 | UNLISTED | takes | The core holder takes cores from 90 to 105 mm in diameter, using an appropriately sized collet. |
| L21 | 134 | CLUSTER | core holder takes cores | The core holder takes cores from 90 to 105 mm in diameter, using an appropriately sized collet. |
| L21 | 134 | ING | using | The core holder takes cores from 90 to 105 mm in diameter, using an appropriately sized collet. |
| L21 | 134 | UNLISTED | appropriately | The core holder takes cores from 90 to 105 mm in diameter, using an appropriately sized collet. |
| L21 | 134 | UNLISTED | sized | The core holder takes cores from 90 to 105 mm in diameter, using an appropriately sized collet. |
| L21 | 134 | UNLISTED | custom | Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments. |
| L21 | 134 | UNLISTED | fabricated | Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments. |
| L21 | 134 | UNLISTED | seven | Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments. |
| L21 | 134 | UNLISTED | been | Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments. |
| L21 | 134 | UNLISTED | designed | Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments. |
| L21 | 134 | NOTAPPROVED | already (use adv: IN PROGRESS (adv), NO OTHER, Frequently, an alternative for this word is not necessary.) | Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments. |
| L21 | 134 | NOTAPPROVED | cover (use v: INCLUDE (v), HAVE (v), COVER (TN)) | Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments. |
| L21 | 134 | NOTAPPROVED | size (use n: DIMENSION (n)) | Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments. |
| L21 | 134 | NOTAPPROVED | spread (use v: APPLY (v)) | Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments. |
| L22 | 140 | NOTAPPROVED | threaded (use adj: THREAD (TN)) | A threaded wing nut drives a clamp sleeve down to compress the collet and apply an even clamping pressure to core. |
| L22 | 140 | CLUSTER | threaded wing nut drives | A threaded wing nut drives a clamp sleeve down to compress the collet and apply an even clamping pressure to core. |
| L22 | 140 | NOTAPPROVED | even (use adj: SMOOTH (adj), SAME (adj), FLAT (adj), FLUSH (adj), LEVEL (adj)) | A threaded wing nut drives a clamp sleeve down to compress the collet and apply an even clamping pressure to core. |
| L22 | 140 | ING | clamping | A threaded wing nut drives a clamp sleeve down to compress the collet and apply an even clamping pressure to core. |
| L22 | 140 | UNLISTED | pressure | A threaded wing nut drives a clamp sleeve down to compress the collet and apply an even clamping pressure to core. |
| L23 | 148 | UNLISTED | table | *Table 1. |
| L23 | 148 | UNLISTED | bill | Bill of materials by class with counts, no fasteners.* |
| L23 | 148 | UNLISTED | class | Bill of materials by class with counts, no fasteners.* |
| L24 | 171 | LENGTH | 34 words (max 25) | The jig uses PLA for most printed parts, CF-PC for gears and shaft supports, PTFE sheet for washers, aluminum plate for the drill mounting ring and 20 mm marine-grade plywood for the sled base. |
| L24 | 171 | UNLISTED | supports | The jig uses PLA for most printed parts, CF-PC for gears and shaft supports, PTFE sheet for washers, aluminum plate for the drill mounting ring and 20 mm marine-grade plywood for the sled base. |
| L25 | 177 | NOTAPPROVED | every (use adj: ALL (adj), EACH (adj), INTERVAL (n)) | Every printed part fits the 360 mm build cube of the Prusa XL printer (Prusa Research, n.d.). |
| L25 | 177 | CLUSTER | Every printed part fits | Every printed part fits the 360 mm build cube of the Prusa XL printer (Prusa Research, n.d.). |
| L25 | 177 | NOTAPPROVED | build (use n: STRUCTURE (n); v: ASSEMBLE (v)) | Every printed part fits the 360 mm build cube of the Prusa XL printer (Prusa Research, n.d.). |
| L25 | 177 | UNLISTED | cube | Every printed part fits the 360 mm build cube of the Prusa XL printer (Prusa Research, n.d.). |
| L25 | 177 | UNLISTED | n | Every printed part fits the 360 mm build cube of the Prusa XL printer (Prusa Research, n.d.). |
| L25 | 177 | UNLISTED | d | Every printed part fits the 360 mm build cube of the Prusa XL printer (Prusa Research, n.d.). |
| L26 | 184 | UNLISTED | nine | Nine stepper motors run from one RAMPS 1.4 board on an Arduino Mega. |
| L26 | 184 | NOTAPPROVED | run (use v: OPERATE (v)) | Nine stepper motors run from one RAMPS 1.4 board on an Arduino Mega. |
| L26 | 184 | CLUSTER | Nine stepper motors run | Nine stepper motors run from one RAMPS 1.4 board on an Arduino Mega. |
| L27 | 190 | UNLISTED | six | Six DM556 drivers run the three NEMA 23 drill motors and the three NEMA 17 iris motors. |
| L27 | 190 | NOTAPPROVED | run (use v: OPERATE (v)) | Six DM556 drivers run the three NEMA 23 drill motors and the three NEMA 17 iris motors. |
| L27 | 190 | UNLISTED | three | Six DM556 drivers run the three NEMA 23 drill motors and the three NEMA 17 iris motors. |
| L27 | 190 | UNLISTED | three | Six DM556 drivers run the three NEMA 23 drill motors and the three NEMA 17 iris motors. |
| L28 | 196 | UNLISTED | three | The three drivers in each of the drill and iris groups share one step, direction and enable line. |
| L28 | 196 | UNLISTED | share | The three drivers in each of the drill and iris groups share one step, direction and enable line. |
| L28 | 196 | NOTAPPROVED | enable (use v: LET (v)) | The three drivers in each of the drill and iris groups share one step, direction and enable line. |
| L29 | 202 | NOTAPPROVED | common (use adj: SAME (adv)) | One ULN2803A Darlington array drives the 18 DM556 opto inputs in common-anode wiring. |
| L29 | 202 | UNLISTED | anode | One ULN2803A Darlington array drives the 18 DM556 opto inputs in common-anode wiring. |
| L29 | 202 | ING | wiring | One ULN2803A Darlington array drives the 18 DM556 opto inputs in common-anode wiring. |
| L30 | 208 | UNLISTED | draws | Each DM556 input draws 9.0 mA from +12 V through its own 680 ohm series resistor (Leadshine, 2009). |
| L30 | 208 | UNLISTED | own | Each DM556 input draws 9.0 mA from +12 V through its own 680 ohm series resistor (Leadshine, 2009). |
| L30 | 208 | UNLISTED | series | Each DM556 input draws 9.0 mA from +12 V through its own 680 ohm series resistor (Leadshine, 2009). |
| L31 | 214 | UNLISTED | feeds | A Mean Well LRS-350-36 supply feeds the six DM556 drivers at 36 V through shunt S1, distribution block DB1 and one fuse per driver. |
| L31 | 214 | UNLISTED | six | A Mean Well LRS-350-36 supply feeds the six DM556 drivers at 36 V through shunt S1, distribution block DB1 and one fuse per driver. |
| L31 | 214 | NOTAPPROVED | per (use prep: REFER (v)) | A Mean Well LRS-350-36 supply feeds the six DM556 drivers at 36 V through shunt S1, distribution block DB1 and one fuse per driver. |
| L32 | 220 | NOTAPPROVED | old (use adj: REMAINING (adj), USED (adj), EXPIRED (adj)) | The 12 V 30 A supply from the old Creality printer feeds the RAMPS board and the three lift stepstick drivers. |
| L32 | 220 | UNLISTED | feeds | The 12 V 30 A supply from the old Creality printer feeds the RAMPS board and the three lift stepstick drivers. |
| L32 | 220 | UNLISTED | three | The 12 V 30 A supply from the old Creality printer feeds the RAMPS board and the three lift stepstick drivers. |
| L33 | 226 | UNLISTED | marlin | Marlin firmware homes each 100-to-1 geared lift motor to its own column endstop to level the sled. |
| L33 | 226 | UNLISTED | geared | Marlin firmware homes each 100-to-1 geared lift motor to its own column endstop to level the sled. |
| L33 | 226 | UNLISTED | own | Marlin firmware homes each 100-to-1 geared lift motor to its own column endstop to level the sled. |
| L33 | 226 | CLUSTER | its own column endstop | Marlin firmware homes each 100-to-1 geared lift motor to its own column endstop to level the sled. |
| L33 | 226 | POS | to level (level is approved as adj/n; verb: LEVEL (adj)) | Marlin firmware homes each 100-to-1 geared lift motor to its own column endstop to level the sled. |
| L34 | 232 | NOTAPPROVED | both (use adj: THE TWO (TN)) | Both supplies, the RAMPS board and the logger share one ground with its star point at the -V terminal of the 36 V supply, PSU1. |
| L34 | 232 | UNLISTED | share | Both supplies, the RAMPS board and the logger share one ground with its star point at the -V terminal of the 36 V supply, PSU1. |
| L35 | 238 | UNLISTED | figure | *Figure A1. |
| L35 | 238 | ING | wiring | Motor wiring schematic.* |
| L35 | 238 | UNLISTED | schematic | Motor wiring schematic.* |
| L36 | 243 | UNLISTED | table | *Table A1. |
| L37 | 272 | LENGTH | 34 words (max 25) | A beam load cell on a 50 mm arm under the core holder measures the cut torque, and the logger integrates this torque over the drill rotation angle to get the load-cell cut energy. |
| L37 | 272 | UNLISTED | beam | A beam load cell on a 50 mm arm under the core holder measures the cut torque, and the logger integrates this torque over the drill rotation angle to get the load-cell cut energy. |
| L37 | 272 | NOTAPPROVED | under (use prep: BELOW (prep), IN (prep), LESS THAN) | A beam load cell on a 50 mm arm under the core holder measures the cut torque, and the logger integrates this torque over the drill rotation angle to get the load-cell cut energy. |
| L37 | 272 | UNLISTED | integrates | A beam load cell on a 50 mm arm under the core holder measures the cut torque, and the logger integrates this torque over the drill rotation angle to get the load-cell cut energy. |
| L37 | 272 | NOTAPPROVED | over (use prep: ABOVE (prep), ALONG (prep), ON (prep), MORE THAN, For movement above land or water, use a technical noun.) | A beam load cell on a 50 mm arm under the core holder measures the cut torque, and the logger integrates this torque over the drill rotation angle to get the load-cell cut energy. |
| L37 | 272 | NOTAPPROVED | rotation (use n: TURN (v)) | A beam load cell on a 50 mm arm under the core holder measures the cut torque, and the logger integrates this torque over the drill rotation angle to get the load-cell cut energy. |
| L38 | 278 | UNLISTED | n | An HX711 amplifier reads the load cell at 80 samples/s into the Raspberry Pi logger (Avia Semiconductor, n.d.). |
| L38 | 278 | UNLISTED | d | An HX711 amplifier reads the load cell at 80 samples/s into the Raspberry Pi logger (Avia Semiconductor, n.d.). |
| L39 | 284 | NOTAPPROVED | zero (use v: ZERO (TN)) | In an air close the iris closes with no core in the drill, and the core holder torque reads zero. |
| L40 | 290 | UNLISTED | dead | Dead weights on the 50 mm arm calibrate the load cell. |
| L41 | 296 | NOTAPPROVED | ahead (use adv: FORWARD (adv)) | An INA228 measures the 36 V trunk energy through a 10 mOhm high-side shunt ahead of all six fuses as the cross-check (Texas Instruments, 2022). |
| L41 | 296 | CLUSTER | mOhm high-side shunt ahead | An INA228 measures the 36 V trunk energy through a 10 mOhm high-side shunt ahead of all six fuses as the cross-check (Texas Instruments, 2022). |
| L41 | 296 | UNLISTED | six | An INA228 measures the 36 V trunk energy through a 10 mOhm high-side shunt ahead of all six fuses as the cross-check (Texas Instruments, 2022). |
| L41 | 296 | UNLISTED | cross (technical-noun candidate) | An INA228 measures the 36 V trunk energy through a 10 mOhm high-side shunt ahead of all six fuses as the cross-check (Texas Instruments, 2022). |
| L42 | 302 | LENGTH | 33 words (max 25) | The electrical cut energy is the 36 V trunk energy drawn during a core cut, minus the mean trunk energy of the air close before the cut and the air close after it. |
| L42 | 302 | UNLISTED | drawn | The electrical cut energy is the 36 V trunk energy drawn during a core cut, minus the mean trunk energy of the air close before the cut and the air close after it. |
| L42 | 302 | UNLISTED | mean | The electrical cut energy is the 36 V trunk energy drawn during a core cut, minus the mean trunk energy of the air close before the cut and the air close after it. |
| L43 | 308 | UNLISTED | reaches | The logger stops all motors when the core holder torque reaches 9.0 N m. |
| L44 | 314 | NOTAPPROVED | sweep (use v: SCAN (TN)) | The kerf is the 29,500 mm3 of spherical shell that the leaves sweep through. |
| L46 | 326 | UNLISTED | table | *Table B1. |
| L47 | 338 | UNLISTED | figure | *Figure B1. |
| L47 | 338 | UNLISTED | section | Section through the iris leaves showing the spherical-shell kerf.* |
| L47 | 338 | ING | showing | Section through the iris leaves showing the spherical-shell kerf.* |
| L48 | 345 | UNLISTED | avia | Avia Semiconductor. (n.d.). *HX711 24-bit analog-to-digital converter (ADC) for weigh scales* [Data sheet]. |
| L48 | 345 | UNLISTED | n | Avia Semiconductor. (n.d.). *HX711 24-bit analog-to-digital converter (ADC) for weigh scales* [Data sheet]. |
| L48 | 345 | UNLISTED | d | Avia Semiconductor. (n.d.). *HX711 24-bit analog-to-digital converter (ADC) for weigh scales* [Data sheet]. |
| L48 | 345 | UNLISTED | converter | Avia Semiconductor. (n.d.). *HX711 24-bit analog-to-digital converter (ADC) for weigh scales* [Data sheet]. |
| L48 | 345 | UNLISTED | scales | Avia Semiconductor. (n.d.). *HX711 24-bit analog-to-digital converter (ADC) for weigh scales* [Data sheet]. |
| L49 | 349 | UNLISTED | leadshine | Leadshine. |
| L49 | 349 | ING | stepping | (2009). *User's manual for DM556 fully digital stepping driver* (Version 1.0). |
| L50 | 353 | UNLISTED | prusa | Prusa Research. (n.d.). *Original Prusa XL+ single-tool* [Product page]. https://www.prusa3d.com/product/original-prusa-xl-semi-assembled-single-toolhead-3d-printer/ |
| L50 | 353 | UNLISTED | n | Prusa Research. (n.d.). *Original Prusa XL+ single-tool* [Product page]. https://www.prusa3d.com/product/original-prusa-xl-semi-assembled-single-toolhead-3d-printer/ |
| L50 | 353 | UNLISTED | d | Prusa Research. (n.d.). *Original Prusa XL+ single-tool* [Product page]. https://www.prusa3d.com/product/original-prusa-xl-semi-assembled-single-toolhead-3d-printer/ |
| L50 | 353 | UNLISTED | single | Prusa Research. (n.d.). *Original Prusa XL+ single-tool* [Product page]. https://www.prusa3d.com/product/original-prusa-xl-semi-assembled-single-toolhead-3d-printer/ |
| L50 | 353 | UNLISTED | page | Prusa Research. (n.d.). *Original Prusa XL+ single-tool* [Product page]. https://www.prusa3d.com/product/original-prusa-xl-semi-assembled-single-toolhead-3d-printer/ |
| L51 | 357 | UNLISTED | texas | Texas Instruments. |
| L51 | 357 | UNLISTED | ultra | (2022). *INA228 85-V, 20-bit, ultra-precise power/energy/charge monitor with I2C interface* (SLYS021A) [Data sheet]. |
| L51 | 357 | NOTAPPROVED | precise (use adj: ACCURATE (adj)) | (2022). *INA228 85-V, 20-bit, ultra-precise power/energy/charge monitor with I2C interface* (SLYS021A) [Data sheet]. |
