# check_ste.py: report_reporting_copy.md

FLAG total: 63. Locked-span flags: 176. Project words: 105 (ste_project.json).

| Rule | Count |
|---|---|
| NOTAPPROVED | 4 |
| UNLISTED | 51 |
| POS | 5 |
| ING | 0 |
| CONTRACTION | 0 |
| CLUSTER | 0 |
| SEMICOLON | 0 |
| LENGTH | 3 |
| PARAGRAPH | 0 |

## Unlisted words (fix, or squawk in step{N}_ste_squawks.md)

| Word | Count | First line |
|---|---|---|
| adapter | 2 | 193 |
| balls | 1 | 111 |
| beam | 2 | 267 |
| bronze | 1 | 79 |
| bushings | 1 | 79 |
| center (technical-noun candidate) | 2 | 317 |
| class | 1 | 153 |
| cone | 2 | 143 |
| current | 1 | 311 |
| dead | 2 | 293 |
| degrees | 2 | 105 |
| figure | 2 | 187 |
| force (technical-noun candidate) | 2 | 275 |
| half | 1 | 143 |
| helical | 1 | 117 |
| kg | 2 | 293 |
| mean | 1 | 259 |
| module | 1 | 99 |
| ms | 1 | 333 |
| peak | 1 | 311 |
| pins | 2 | 117 |
| raspberry | 1 | 268 |
| rod | 1 | 123 |
| screws | 2 | 117 |
| socket | 4 | 187 |
| sockets | 2 | 187 |
| steel | 2 | 59 |
| table | 1 | 305 |
| takes | 1 | 317 |
| team | 1 | 287 |
| v | 1 | 166 |
| wheels | 1 | 166 |
| x | 1 | 255 |
| z | 2 | 252 |

## FLAG rows

| Line | Rule | Match | Sentence |
|---|---|---|---|
| 53 | NOTAPPROVED | upper (use adj: MAXIMUM (adj), TOP (adj)) | Each column has 1 line of HIWIN HGR15 rail, with a 200 mm lower length and a 1200 mm upper length. |
| 59 | POS | its lift (lift is approved as v) | Each leadscrew hangs from the top of its column, and its lift motor is below it on a steel L-bracket. |
| 59 | UNLISTED | steel | Each leadscrew hangs from the top of its column, and its lift motor is below it on a steel L-bracket. |
| 79 | UNLISTED | bronze | Each pinion shaft turns in 2 bronze bushings. |
| 79 | UNLISTED | bushings | Each pinion shaft turns in 2 bronze bushings. |
| 99 | UNLISTED | module | The drill bevel has a module of 3.5 and an OD of 336.5 mm. |
| 105 | UNLISTED | degrees | The 3 pinions engage the drill bevel from below, at intervals of 120 degrees. |
| 111 | UNLISTED | steel | The ball bearing has 74 steel balls with a diameter of 12.7 mm in 90-degree V-grooves. |
| 111 | UNLISTED | balls | The ball bearing has 74 steel balls with a diameter of 12.7 mm in 90-degree V-grooves. |
| 117 | UNLISTED | helical | The 2 stages have helical gears, and the 2 ring gears turn with the back cap and the outer barrel. |
| 117 | UNLISTED | pins | The input spider and its planet pins are 1 printed part, and M6 screws attach the 5 input planets to their pins. |
| 117 | UNLISTED | screws | The input spider and its planet pins are 1 printed part, and M6 screws attach the 5 input planets to their pins. |
| 117 | UNLISTED | pins | The input spider and its planet pins are 1 printed part, and M6 screws attach the 5 input planets to their pins. |
| 123 | UNLISTED | rod | The iris motors turn the iris bevel through pinions, and a rod connects the iris bevel to the input sun. |
| 129 | UNLISTED | screws | Radial M6 screws attach the outer barrel to the back cap and the inner barrel to the output spider. |
| 143 | UNLISTED | cone | The outer surface of the collet is a cone with a half-angle of 10 degrees. |
| 143 | UNLISTED | half | The outer surface of the collet is a cone with a half-angle of 10 degrees. |
| 143 | UNLISTED | degrees | The outer surface of the collet is a cone with a half-angle of 10 degrees. |
| 143 | UNLISTED | cone | When the wing nut turns, it pushes the clamp sleeve down the cone, and the collet decreases in diameter on the core. |
| 153 | UNLISTED | class | Class |
| 166 | UNLISTED | v | V-wheels |
| 166 | UNLISTED | wheels | V-wheels |
| 187 | UNLISTED | socket | The drill motors use socket X, the iris motors use socket Y, and the lift motors use sockets Z, E0 and E1. |
| 187 | UNLISTED | socket | The drill motors use socket X, the iris motors use socket Y, and the lift motors use sockets Z, E0 and E1. |
| 187 | POS | the lift (lift is approved as v) | The drill motors use socket X, the iris motors use socket Y, and the lift motors use sockets Z, E0 and E1. |
| 187 | UNLISTED | sockets | The drill motors use socket X, the iris motors use socket Y, and the lift motors use sockets Z, E0 and E1. |
| 187 | UNLISTED | figure | Figure A1 shows the electrical connections, and Table A1 gives the electrical parts. |
| 193 | UNLISTED | socket | Each group of 3 DM556 drivers connects to its RAMPS socket through 1 stepstick adapter. |
| 193 | UNLISTED | adapter | Each group of 3 DM556 drivers connects to its RAMPS socket through 1 stepstick adapter. |
| 223 | POS | the lift (lift is approved as v) | The lift drivers are in sockets Z, E0 and E1 of the RAMPS board. |
| 223 | UNLISTED | sockets | The lift drivers are in sockets Z, E0 and E1 of the RAMPS board. |
| 229 | POS | the lift (lift is approved as v) | After the lift motors home, the 3 lift motors move together. |
| 248 | NOTAPPROVED | reference (use n: REFER (v)) | Reference |
| 252 | UNLISTED | z | Z, Z2, Z3 |
| 254 | UNLISTED | z | Z, E0, E1 |
| 255 | UNLISTED | adapter | HiLetgo stepstick adapter |
| 255 | UNLISTED | x | X, Y |
| 255 | UNLISTED | socket | RAMPS socket to the DM556 drivers |
| 259 | UNLISTED | mean | Mean Well LRS-350-36 supply, 36 V |
| 267 | UNLISTED | beam | Beam load cell |
| 268 | UNLISTED | raspberry | Raspberry Pi 4 Model B |
| 275 | UNLISTED | force (technical-noun candidate) | The torque is the force on the load cell times the 50 mm arm. |
| 287 | UNLISTED | team | The team uses a core cut only when the load-cell energy difference between its 2 air closes is 2.2 J or less. |
| 293 | UNLISTED | dead | The dead weights are 0.2, 1, 2, 4 and 8 kg. |
| 293 | UNLISTED | kg | The dead weights are 0.2, 1, 2, 4 and 8 kg. |
| 293 | NOTAPPROVED | force (use v: PUSH (v), FORCE (TN)) | The 5 points give a line that changes the HX711 output into force. |
| 305 | LENGTH | 26 words (max 25) | The smallest load-cell cut energy that the logger can find is 2.2 J for each close, and the smallest electrical cut energy is 29 J. |
| 305 | UNLISTED | table | Table B1 compares the 2 methods. |
| 311 | UNLISTED | current | The lowest current step of the DM556 is 2.1 A peak (Leadshine, 2009). |
| 311 | UNLISTED | peak | The lowest current step of the DM556 is 2.1 A peak (Leadshine, 2009). |
| 311 | POS | the pull (pull is approved as v) | At this step, the pull-out torque of the 3 drill motors at the drill is 10.1 N m. |
| 311 | UNLISTED | force (technical-noun candidate) | The 9.0 N m limit is a force of 180 N on the 50 mm arm. |
| 317 | LENGTH | 27 words (max 25) | The inner face of each leaf is 67.58 mm from the center of the shell, and the outer face is 70.75 mm from the center. |
| 317 | UNLISTED | center (technical-noun candidate) | The inner face of each leaf is 67.58 mm from the center of the shell, and the outer face is 70.75 mm from the center. |
| 317 | UNLISTED | center (technical-noun candidate) | The inner face of each leaf is 67.58 mm from the center of the shell, and the outer face is 70.75 mm from the center. |
| 317 | LENGTH | 29 words (max 25) | The iris takes a minimum of 94 s to close, and each leaf then cuts a maximum of 0.3 mm each time that it goes across the cut. |
| 317 | UNLISTED | takes | The iris takes a minimum of 94 s to close, and each leaf then cuts a maximum of 0.3 mm each time that it goes across the cut. |
| 317 | UNLISTED | figure | Figure B1 shows the kerf. |
| 333 | NOTAPPROVED | force (use v: PUSH (v), FORCE (TN)) | Load cell force on the 50 mm arm, 80 samples/s |
| 333 | UNLISTED | ms | INA228 power and energy, 1 value each 17.3 ms |
| 335 | UNLISTED | dead | Dead weights of 0.2 to 8 kg on the 50 mm arm |
| 335 | UNLISTED | kg | Dead weights of 0.2 to 8 kg on the 50 mm arm |
| 336 | UNLISTED | beam | Beam load cell, HX711 and logger |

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
| L13 | 85 | LENGTH | 26 words (max 25) | The top end is the drive assembly at the head of the drill, with one drive for the drill and a separate drive for the iris. |
| L13 | 85 | NOTAPPROVED | separate (use adj: ISOLATED (adj), DIFFERENT (adj), NOT CONNECTED, NOT ATTACHED; v: DISCONNECT (v), DIVIDE (v)) | The top end is the drive assembly at the head of the drill, with one drive for the drill and a separate drive for the iris. |
| L14 | 91 | NOTAPPROVED | within (use prep: IN (prep), IN ... OR LESS, IN LESS THAN) | The gearbox is contained within the back cap, and the bevel-gear flange bolts to the back cap. |
| L14 | 91 | UNLISTED | bolts | The gearbox is contained within the back cap, and the bevel-gear flange bolts to the back cap. |
| L15 | 97 | NOTAPPROVED | integral (use adj: PART (n)) | The drill bevel is a 96-tooth ring gear with an integral flange, with the gear teeth facing down. |
| L15 | 97 | ING | facing | The drill bevel is a 96-tooth ring gear with an integral flange, with the gear teeth facing down. |
| L16 | 103 | UNLISTED | three | Three NEMA 23 motors drive the drill bevel gear with 16-tooth pinion gears. |
| L17 | 109 | UNLISTED | second | The iris bevel gear is a second 96-tooth ring gear that faces up. |
| L17 | 109 | UNLISTED | forces | Vertical reaction forces are carried by an integral ball bearing connecting the drill bevel gear and iris bevel gear. |
| L17 | 109 | UNLISTED | carried | Vertical reaction forces are carried by an integral ball bearing connecting the drill bevel gear and iris bevel gear. |
| L17 | 109 | NOTAPPROVED | integral (use adj: PART (n)) | Vertical reaction forces are carried by an integral ball bearing connecting the drill bevel gear and iris bevel gear. |
| L17 | 109 | ING | connecting | Vertical reaction forces are carried by an integral ball bearing connecting the drill bevel gear and iris bevel gear. |
| L18 | 115 | LENGTH | 33 words (max 25) | The compound planetary gearbox in the back cap gives the iris drive a gear reduction ratio of 16 (in) to 1 (out), in addition to the 6-to-1 gearing from the ring and pinion. |
| L18 | 115 | UNLISTED | reduction | The compound planetary gearbox in the back cap gives the iris drive a gear reduction ratio of 16 (in) to 1 (out), in addition to the 6-to-1 gearing from the ring and pinion. |
| L18 | 115 | NOTAPPROVED | addition (use n: ADD (v)) | The compound planetary gearbox in the back cap gives the iris drive a gear reduction ratio of 16 (in) to 1 (out), in addition to the 6-to-1 gearing from the ring and pinion. |
| L18 | 115 | ING | gearing | The compound planetary gearbox in the back cap gives the iris drive a gear reduction ratio of 16 (in) to 1 (out), in addition to the 6-to-1 gearing from the ring and pinion. |
| L18 | 115 | UNLISTED | five | The input stage has a 60-tooth sun, five 20-tooth planets and a 100-tooth ring. |
| L18 | 115 | UNLISTED | three | The output stage has a 20-tooth sun, three 40-tooth planets and a 100-tooth ring. |
| L19 | 121 | UNLISTED | achieved | This is achieved by using the iris motors to rotate the inner barrel at a different rate than the outer barrel. |
| L19 | 121 | ING | using | This is achieved by using the iris motors to rotate the inner barrel at a different rate than the outer barrel. |
| L19 | 121 | NOTAPPROVED | rotate (use v: TURN (v)) | This is achieved by using the iris motors to rotate the inner barrel at a different rate than the outer barrel. |
| L19 | 121 | LENGTH | 28 words (max 25) | The input sun turns relative to the back cap, and the output spider turns the inner barrel slowly against the outer barrel with a high amount of torque. |
| L19 | 121 | UNLISTED | relative | The input sun turns relative to the back cap, and the output spider turns the inner barrel slowly against the outer barrel with a high amount of torque. |
| L19 | 121 | NOTAPPROVED | amount (use n: QUANTITY (n)) | The input sun turns relative to the back cap, and the output spider turns the inner barrel slowly against the outer barrel with a high amount of torque. |
| L20 | 127 | LENGTH | 27 words (max 25) | The outer and inner barrels are aluminum tubes of 6.0” and 5.5” OD with 1/8” walls and a PTFE sleeve in the interstitial space. |
| L20 | 127 | UNLISTED | interstitial | The outer and inner barrels are aluminum tubes of 6.0” and 5.5” OD with 1/8” walls and a PTFE sleeve in the interstitial space. |
| L21 | 135 | UNLISTED | takes | The core holder takes cores from 90 to 105 mm in diameter, using an appropriately sized collet. |
| L21 | 135 | CLUSTER | core holder takes cores | The core holder takes cores from 90 to 105 mm in diameter, using an appropriately sized collet. |
| L21 | 135 | ING | using | The core holder takes cores from 90 to 105 mm in diameter, using an appropriately sized collet. |
| L21 | 135 | UNLISTED | appropriately | The core holder takes cores from 90 to 105 mm in diameter, using an appropriately sized collet. |
| L21 | 135 | UNLISTED | sized | The core holder takes cores from 90 to 105 mm in diameter, using an appropriately sized collet. |
| L21 | 135 | UNLISTED | custom | Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments. |
| L21 | 135 | UNLISTED | fabricated | Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments. |
| L21 | 135 | UNLISTED | seven | Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments. |
| L21 | 135 | UNLISTED | been | Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments. |
| L21 | 135 | UNLISTED | designed | Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments. |
| L21 | 135 | NOTAPPROVED | already (use adv: IN PROGRESS (adv), NO OTHER, Frequently, an alternative for this word is not necessary.) | Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments. |
| L21 | 135 | NOTAPPROVED | cover (use v: INCLUDE (v), HAVE (v), COVER (TN)) | Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments. |
| L21 | 135 | NOTAPPROVED | size (use n: DIMENSION (n)) | Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments. |
| L21 | 135 | NOTAPPROVED | spread (use v: APPLY (v)) | Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments. |
| L22 | 141 | NOTAPPROVED | threaded (use adj: THREAD (TN)) | A threaded wing nut drives a clamp sleeve down to compress the collet and apply an even clamping pressure to core. |
| L22 | 141 | CLUSTER | threaded wing nut drives | A threaded wing nut drives a clamp sleeve down to compress the collet and apply an even clamping pressure to core. |
| L22 | 141 | NOTAPPROVED | even (use adj: SMOOTH (adj), SAME (adj), FLAT (adj), FLUSH (adj), LEVEL (adj)) | A threaded wing nut drives a clamp sleeve down to compress the collet and apply an even clamping pressure to core. |
| L22 | 141 | ING | clamping | A threaded wing nut drives a clamp sleeve down to compress the collet and apply an even clamping pressure to core. |
| L22 | 141 | UNLISTED | pressure | A threaded wing nut drives a clamp sleeve down to compress the collet and apply an even clamping pressure to core. |
| L23 | 149 | UNLISTED | table | *Table 1. |
| L23 | 149 | UNLISTED | bill | Bill of materials by class with counts, no fasteners.* |
| L23 | 149 | UNLISTED | class | Bill of materials by class with counts, no fasteners.* |
| L24 | 172 | LENGTH | 34 words (max 25) | The jig uses PLA for most printed parts, CF-PC for gears and shaft supports, PTFE sheet for washers, aluminum plate for the drill mounting ring and 20 mm marine-grade plywood for the sled base. |
| L24 | 172 | UNLISTED | supports | The jig uses PLA for most printed parts, CF-PC for gears and shaft supports, PTFE sheet for washers, aluminum plate for the drill mounting ring and 20 mm marine-grade plywood for the sled base. |
| L25 | 178 | NOTAPPROVED | every (use adj: ALL (adj), EACH (adj), INTERVAL (n)) | Every printed part fits the 360 mm build cube of the Prusa XL printer (Prusa Research, n.d.). |
| L25 | 178 | CLUSTER | Every printed part fits | Every printed part fits the 360 mm build cube of the Prusa XL printer (Prusa Research, n.d.). |
| L25 | 178 | NOTAPPROVED | build (use n: STRUCTURE (n); v: ASSEMBLE (v)) | Every printed part fits the 360 mm build cube of the Prusa XL printer (Prusa Research, n.d.). |
| L25 | 178 | UNLISTED | cube | Every printed part fits the 360 mm build cube of the Prusa XL printer (Prusa Research, n.d.). |
| L25 | 178 | UNLISTED | n | Every printed part fits the 360 mm build cube of the Prusa XL printer (Prusa Research, n.d.). |
| L25 | 178 | UNLISTED | d | Every printed part fits the 360 mm build cube of the Prusa XL printer (Prusa Research, n.d.). |
| L26 | 185 | UNLISTED | nine | Nine stepper motors run from one RAMPS 1.4 board on an Arduino Mega. |
| L26 | 185 | NOTAPPROVED | run (use v: OPERATE (v)) | Nine stepper motors run from one RAMPS 1.4 board on an Arduino Mega. |
| L26 | 185 | CLUSTER | Nine stepper motors run | Nine stepper motors run from one RAMPS 1.4 board on an Arduino Mega. |
| L27 | 191 | UNLISTED | six | Six DM556 drivers run the three NEMA 23 drill motors and the three NEMA 17 iris motors. |
| L27 | 191 | NOTAPPROVED | run (use v: OPERATE (v)) | Six DM556 drivers run the three NEMA 23 drill motors and the three NEMA 17 iris motors. |
| L27 | 191 | UNLISTED | three | Six DM556 drivers run the three NEMA 23 drill motors and the three NEMA 17 iris motors. |
| L27 | 191 | UNLISTED | three | Six DM556 drivers run the three NEMA 23 drill motors and the three NEMA 17 iris motors. |
| L28 | 197 | UNLISTED | three | The three drivers in each of the drill and iris groups share one step, direction and enable line. |
| L28 | 197 | UNLISTED | share | The three drivers in each of the drill and iris groups share one step, direction and enable line. |
| L28 | 197 | NOTAPPROVED | enable (use v: LET (v)) | The three drivers in each of the drill and iris groups share one step, direction and enable line. |
| L29 | 203 | NOTAPPROVED | common (use adj: SAME (adv)) | One ULN2803A Darlington array drives the 18 DM556 opto inputs in common-anode wiring. |
| L29 | 203 | UNLISTED | anode | One ULN2803A Darlington array drives the 18 DM556 opto inputs in common-anode wiring. |
| L29 | 203 | ING | wiring | One ULN2803A Darlington array drives the 18 DM556 opto inputs in common-anode wiring. |
| L30 | 209 | UNLISTED | draws | Each DM556 input draws 9.0 mA from +12 V through its own 680 ohm series resistor (Leadshine, 2009). |
| L30 | 209 | UNLISTED | own | Each DM556 input draws 9.0 mA from +12 V through its own 680 ohm series resistor (Leadshine, 2009). |
| L30 | 209 | UNLISTED | series | Each DM556 input draws 9.0 mA from +12 V through its own 680 ohm series resistor (Leadshine, 2009). |
| L31 | 215 | UNLISTED | feeds | A Mean Well LRS-350-36 supply feeds the six DM556 drivers at 36 V through shunt S1, distribution block DB1 and one fuse per driver. |
| L31 | 215 | UNLISTED | six | A Mean Well LRS-350-36 supply feeds the six DM556 drivers at 36 V through shunt S1, distribution block DB1 and one fuse per driver. |
| L31 | 215 | NOTAPPROVED | per (use prep: REFER (v)) | A Mean Well LRS-350-36 supply feeds the six DM556 drivers at 36 V through shunt S1, distribution block DB1 and one fuse per driver. |
| L32 | 221 | NOTAPPROVED | old (use adj: REMAINING (adj), USED (adj), EXPIRED (adj)) | The 12 V 30 A supply from the old Creality printer feeds the RAMPS board and the three lift stepstick drivers. |
| L32 | 221 | UNLISTED | feeds | The 12 V 30 A supply from the old Creality printer feeds the RAMPS board and the three lift stepstick drivers. |
| L32 | 221 | UNLISTED | three | The 12 V 30 A supply from the old Creality printer feeds the RAMPS board and the three lift stepstick drivers. |
| L33 | 227 | UNLISTED | marlin | Marlin firmware homes each 100-to-1 geared lift motor to its own column endstop to level the sled. |
| L33 | 227 | UNLISTED | geared | Marlin firmware homes each 100-to-1 geared lift motor to its own column endstop to level the sled. |
| L33 | 227 | UNLISTED | own | Marlin firmware homes each 100-to-1 geared lift motor to its own column endstop to level the sled. |
| L33 | 227 | CLUSTER | its own column endstop | Marlin firmware homes each 100-to-1 geared lift motor to its own column endstop to level the sled. |
| L33 | 227 | POS | to level (level is approved as adj/n; verb: LEVEL (adj)) | Marlin firmware homes each 100-to-1 geared lift motor to its own column endstop to level the sled. |
| L34 | 233 | NOTAPPROVED | both (use adj: THE TWO (TN)) | Both supplies, the RAMPS board and the logger share one ground with its star point at the -V terminal of the 36 V supply, PSU1. |
| L34 | 233 | UNLISTED | share | Both supplies, the RAMPS board and the logger share one ground with its star point at the -V terminal of the 36 V supply, PSU1. |
| L35 | 239 | UNLISTED | figure | *Figure A1. |
| L35 | 239 | ING | wiring | Motor wiring schematic.* |
| L35 | 239 | UNLISTED | schematic | Motor wiring schematic.* |
| L36 | 244 | UNLISTED | table | *Table A1. |
| L37 | 273 | LENGTH | 34 words (max 25) | A beam load cell on a 50 mm arm under the core holder measures the cut torque, and the logger integrates this torque over the drill rotation angle to get the load-cell cut energy. |
| L37 | 273 | UNLISTED | beam | A beam load cell on a 50 mm arm under the core holder measures the cut torque, and the logger integrates this torque over the drill rotation angle to get the load-cell cut energy. |
| L37 | 273 | NOTAPPROVED | under (use prep: BELOW (prep), IN (prep), LESS THAN) | A beam load cell on a 50 mm arm under the core holder measures the cut torque, and the logger integrates this torque over the drill rotation angle to get the load-cell cut energy. |
| L37 | 273 | UNLISTED | integrates | A beam load cell on a 50 mm arm under the core holder measures the cut torque, and the logger integrates this torque over the drill rotation angle to get the load-cell cut energy. |
| L37 | 273 | NOTAPPROVED | over (use prep: ABOVE (prep), ALONG (prep), ON (prep), MORE THAN, For movement above land or water, use a technical noun.) | A beam load cell on a 50 mm arm under the core holder measures the cut torque, and the logger integrates this torque over the drill rotation angle to get the load-cell cut energy. |
| L37 | 273 | NOTAPPROVED | rotation (use n: TURN (v)) | A beam load cell on a 50 mm arm under the core holder measures the cut torque, and the logger integrates this torque over the drill rotation angle to get the load-cell cut energy. |
| L38 | 279 | UNLISTED | n | An HX711 amplifier reads the load cell at 80 samples/s into the Raspberry Pi logger (Avia Semiconductor, n.d.). |
| L38 | 279 | UNLISTED | d | An HX711 amplifier reads the load cell at 80 samples/s into the Raspberry Pi logger (Avia Semiconductor, n.d.). |
| L39 | 285 | NOTAPPROVED | zero (use v: ZERO (TN)) | In an air close the iris closes with no core in the drill, and the core holder torque reads zero. |
| L40 | 291 | UNLISTED | dead | Dead weights on the 50 mm arm calibrate the load cell. |
| L41 | 297 | NOTAPPROVED | ahead (use adv: FORWARD (adv)) | An INA228 measures the 36 V trunk energy through a 10 mOhm high-side shunt ahead of all six fuses as the cross-check (Texas Instruments, 2022). |
| L41 | 297 | CLUSTER | mOhm high-side shunt ahead | An INA228 measures the 36 V trunk energy through a 10 mOhm high-side shunt ahead of all six fuses as the cross-check (Texas Instruments, 2022). |
| L41 | 297 | UNLISTED | six | An INA228 measures the 36 V trunk energy through a 10 mOhm high-side shunt ahead of all six fuses as the cross-check (Texas Instruments, 2022). |
| L41 | 297 | UNLISTED | cross (technical-noun candidate) | An INA228 measures the 36 V trunk energy through a 10 mOhm high-side shunt ahead of all six fuses as the cross-check (Texas Instruments, 2022). |
| L42 | 303 | LENGTH | 33 words (max 25) | The electrical cut energy is the 36 V trunk energy drawn during a core cut, minus the mean trunk energy of the air close before the cut and the air close after it. |
| L42 | 303 | UNLISTED | drawn | The electrical cut energy is the 36 V trunk energy drawn during a core cut, minus the mean trunk energy of the air close before the cut and the air close after it. |
| L42 | 303 | UNLISTED | mean | The electrical cut energy is the 36 V trunk energy drawn during a core cut, minus the mean trunk energy of the air close before the cut and the air close after it. |
| L43 | 309 | UNLISTED | reaches | The logger stops all motors when the core holder torque reaches 9.0 N m. |
| L44 | 315 | NOTAPPROVED | sweep (use v: SCAN (TN)) | The kerf is the 29,500 mm3 of spherical shell that the leaves sweep through. |
| L46 | 327 | UNLISTED | table | *Table B1. |
| L47 | 339 | UNLISTED | figure | *Figure B1. |
| L47 | 339 | UNLISTED | section | Section through the iris leaves showing the spherical-shell kerf.* |
| L47 | 339 | ING | showing | Section through the iris leaves showing the spherical-shell kerf.* |
| L48 | 346 | UNLISTED | avia | Avia Semiconductor. (n.d.). *HX711 24-bit analog-to-digital converter (ADC) for weigh scales* [Data sheet]. |
| L48 | 346 | UNLISTED | n | Avia Semiconductor. (n.d.). *HX711 24-bit analog-to-digital converter (ADC) for weigh scales* [Data sheet]. |
| L48 | 346 | UNLISTED | d | Avia Semiconductor. (n.d.). *HX711 24-bit analog-to-digital converter (ADC) for weigh scales* [Data sheet]. |
| L48 | 346 | UNLISTED | converter | Avia Semiconductor. (n.d.). *HX711 24-bit analog-to-digital converter (ADC) for weigh scales* [Data sheet]. |
| L48 | 346 | UNLISTED | scales | Avia Semiconductor. (n.d.). *HX711 24-bit analog-to-digital converter (ADC) for weigh scales* [Data sheet]. |
| L49 | 350 | UNLISTED | leadshine | Leadshine. |
| L49 | 350 | ING | stepping | (2009). *User's manual for DM556 fully digital stepping driver* (Version 1.0). |
| L50 | 354 | UNLISTED | prusa | Prusa Research. (n.d.). *Original Prusa XL+ single-tool* [Product page]. https://www.prusa3d.com/product/original-prusa-xl-semi-assembled-single-toolhead-3d-printer/ |
| L50 | 354 | UNLISTED | n | Prusa Research. (n.d.). *Original Prusa XL+ single-tool* [Product page]. https://www.prusa3d.com/product/original-prusa-xl-semi-assembled-single-toolhead-3d-printer/ |
| L50 | 354 | UNLISTED | d | Prusa Research. (n.d.). *Original Prusa XL+ single-tool* [Product page]. https://www.prusa3d.com/product/original-prusa-xl-semi-assembled-single-toolhead-3d-printer/ |
| L50 | 354 | UNLISTED | single | Prusa Research. (n.d.). *Original Prusa XL+ single-tool* [Product page]. https://www.prusa3d.com/product/original-prusa-xl-semi-assembled-single-toolhead-3d-printer/ |
| L50 | 354 | UNLISTED | page | Prusa Research. (n.d.). *Original Prusa XL+ single-tool* [Product page]. https://www.prusa3d.com/product/original-prusa-xl-semi-assembled-single-toolhead-3d-printer/ |
| L51 | 358 | UNLISTED | texas | Texas Instruments. |
| L51 | 358 | UNLISTED | ultra | (2022). *INA228 85-V, 20-bit, ultra-precise power/energy/charge monitor with I2C interface* (SLYS021A) [Data sheet]. |
| L51 | 358 | NOTAPPROVED | precise (use adj: ACCURATE (adj)) | (2022). *INA228 85-V, 20-bit, ultra-precise power/energy/charge monitor with I2C interface* (SLYS021A) [Data sheet]. |
