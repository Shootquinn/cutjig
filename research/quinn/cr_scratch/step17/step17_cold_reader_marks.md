# Step 17.6 cold reader marks: R 22, N 7, V 3 (32 marks)

| Line | Mark | Sentence | Reason |
|---|---|---|---|
| 7 | V | "The sled consists of custom fixturing to hold and actuate the drill and its core-severing iris mechanism." | Where the drill sits in the sled is not given; "hold" names no clamp or load path. |
| 13 | R | "The columns are 1540 mm long, and the top bars are 980 mm long." | Had to reconcile with "1.5 m columns" and "1 m top bars" in the sentence before. |
| 17 | N | "Thus, the top triangle lifts off the columns as one unit." | Repeats "The top triangle comes off" two sentences earlier. |
| 23 | R | "On each column, a 1200 mm HIWIN HGR15 rail is above a 200 mm length of the same rail." | Prior sentence says one rail per column; the purpose of the 200 mm piece is not given; "same rail" means same rail model. |
| 29 | V | "The sled carries the drill on the linear motion system through a 500 mm capture stroke." | Drill position relative to the sled (inside the PVC pipes, below the mounting ring) not stated. |
| 29 | R | "The sled carries the drill on the linear motion system through a 500 mm capture stroke." | "Capture stroke" is not defined. |
| 31 | V | "The sled base also provides attachment locations for the lead nuts of the linear motion system and supports the stabilizer collar that limits drill runout during core capture." | Collar position relative to the base (in an opening in the base, at what height) not stated; only the V-wheel sentence later implies it. |
| 33 | R | "The 12 mm pinion shafts carry most of the drill weight, while the stabilizer collar carries some of the load." | Had to work out how V-wheels in a groove take vertical load; the weight path in the last sentence of the paragraph omits the collar. |
| 37 | R | "The top end is the drive assembly at the head of the drill, with one drive for the drill and a separate drive for the iris." | "The top end" is used as a known term with no introduction. |
| 39 | R | "The gearbox is contained within the back cap, and the bevel-gear flange bolts to the back cap." | Back cap not introduced; its position on the drill (top of which barrel) unknown; "the gearbox" is first identified as the compound planetary in line 47. |
| 45 | R | "The iris bevel gear is a second 96-tooth ring gear that faces up." | Position relative to the drill bevel only solvable from the ball-groove sentence: iris bevel above drill bevel. |
| 45 | R | "The balls move in 90-degree V grooves in the back face of the drill bevel and the bottom face of the iris bevel." | "Back face" had to be resolved to the top face from "teeth facing down". |
| 47 | R | "The input stage gives 2.667 to 1, the output stage gives 6 to 1, and 2.667 multiplied by 6 is 16." | Fixed member not stated; had to assume ring fixed and carrier output (1 + 100/60, 1 + 100/20) to check the ratios. |
| 47 | N | "The input stage gives 2.667 to 1, the output stage gives 6 to 1, and 2.667 multiplied by 6 is 16." | The multiplication repeats the 16-to-1 stated at the top of the paragraph. |
| 49 | R | "The input sun turns relative to the back cap, and the output spider turns the inner barrel slowly against the outer barrel with a high amount of torque." | "Output spider" used before its definition in the next sentence; had to infer the back cap turns with the drill. |
| 55 | R | "Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments." | Two unrelated claims joined by "while"; count of seven had to be checked against 90 to 105 mm. |
| 65 | N | "The two bevel gears have an outer diameter of 336.5 mm and fit in the 360 mm build cube (Prusa Research, n.d.)." | OD given in Section 5; fit already covered by "Every printed part fits". |
| 71 | R | "The maximum current of the drill drivers is 2.1 A, and the maximum current of the iris drivers is 2.7 A." | Smaller NEMA 17 iris motors set higher than the NEMA 23 drill motors; "maximum current" as driver setting or motor rating unclear. |
| 77 | R | "The current is (12 V - 0.9 V - 5 V) / 680 ohm = 9.0 mA." | The 0.9 V and 5 V terms are not identified. |
| 77 | N | "The 9.0 mA is in the 7 to 16 mA input range." | Reader holds 7 to 16 mA from line 75. |
| 79 | R | "Thus, the 12 V supply cannot operate the drivers." | The 12 V supply is first introduced in line 81. |
| 83 | N | "Each column has one endstop." | Repeats "its own column endstop" in the sentence before. |
| 83 | N | "Each lift motor stops at its own endstop." | Repeats the first sentence of the paragraph. |
| 93 | R | "A beam load cell on a 50 mm arm under the core holder measures the cut torque, and the logger integrates this torque over the drill rotation angle to get the load-cell cut energy." | Had to infer the core holder is free to rotate and reacts through the arm onto the load cell. |
| 93 | R | "Thus, the logger calculates the rotation angle of the drill from the G-code that the logger sends." | Logger as G-code sender first stated in line 95; reason for Marlin markers then unclear. |
| 99 | R | "The calibration before each set of core cuts uses masses of 0.2, 1, 2, 4 and 8 kg." | 8 kg is 78 N on the arm; the stop limit in line 105 is 180 N, outside the calibrated range. |
| 101 | R | "But the load cell does not measure this work." | Why the iris-closing work bypasses the core holder reaction is not given. |
| 103 | R | "Thus, the trunk baseline does not decrease between movements." | Link from holding current to the air-close subtraction had to be solved. |
| 103 | R | "The load-cell cut energy is the electrical cut energy multiplied by one constant, calculated from all samples (Table B1)." | Contradicts line 93, which defines load-cell cut energy as integrated reaction torque. |
| 105 | N | "The logger stops the motors at a force of 180 N on the 50 mm arm." | Repeats 9.0 N m on the 50 mm arm from the sentence before. |
| 107 | R | "The kerf is the 29,500 mm3 of spherical shell that the leaves sweep through." | Which part of the shell is not stated; the full shell between 67.58 and 70.75 mm is about 190,000 mm3. |
| 107 | R | "Thus, each leaf is 3.175 mm thick." | 70.75 - 67.58 = 3.17 mm, not 3.175 mm. |
