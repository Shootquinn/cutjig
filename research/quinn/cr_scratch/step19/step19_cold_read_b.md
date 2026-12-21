# Step 19.7a Cold read b

| # | Question | Answer | Input lines |
|---|---|---|---|
| 1 | What does the jig do? | It holds a rock core in a collet, lowers a drill over it, closes a four-leaf iris in the drill to cut the core, and measures the specific energy of that iris cut for each sample. Specific energy is load-cell cut energy divided by kerf volume, reported next to the lab UCS value. | 4, 11, 25, 146 |
| 2 | How is a core clamped? | A wing nut turns on a thread of the collet holder and drives a clamp sleeve down, which compresses a slotted printed collet evenly around the core. A PTFE washer sits between the wing nut and the clamp sleeve. | 28, 29 |
| 3 | What range of core sizes does the collet family hold? | 90 to 105 mm diameter, with seven collets at 2.5 mm increments; each collet takes 1.5 mm under to 1.0 mm over its nominal size. A script generates new collet sizes. | 4, 28 |
| 4 | How does the drill move up and down? | The drill hangs in a sled that rides on HIWIN HGR15 rails on the three columns. Three 100-to-1 geared NEMA 17 motors turn three Tr10x8 leadscrews whose brass lead nuts bolt to the sled base (0.08 mm sled travel per motor turn); the gearboxes hold the sled with power off. | 4, 12, 13, 15 |
| 5 | How is the drill turned? | Three NEMA 23 motors, through flexible couplings, drive three 16-tooth pinions on the 96-tooth downward-facing bevel ring that is integral to the drill flange, a 6-to-1 reduction. | 4, 21, 22 |
| 6 | How is the iris actuated? | Three NEMA 17 motors drive pinions on a second, upward-facing 96-tooth bevel ring; that ring feeds a 16-to-1 compound planetary gearbox in the back cap whose output spider turns the inner barrel against the outer barrel. Running the inner barrel at a different rate than the outer barrel opens or closes the iris. | 4, 23, 24, 25 |
| 7 | What is the frame built from? | 30-6060 aluminum extrusion: three 1540 mm columns, three 980 mm top bars, and a base T of 952 mm and 644 mm lengths on a 914 mm square plywood sheet, joined by 3D-printed PLA brackets with M6 screws in roll-in T-nuts. | 4, 6-8, 33-36, 44-46 |

## Problems

- Line 4: "Three smaller NEMA 17 motors close the iris" reads as smaller than the lift NEMA 17s named two sentences earlier. The intended comparison is to the NEMA 23 drill motors.
- Line 25: the iris works by a speed difference between the inner and outer barrels, but the document does not state that the iris motors must track the drill motors during the cut to hold the iris still. A reader has to infer it.
- Line 94: "Iris drive shaft" in the bill of materials appears nowhere in the body text.
- Line 15: "500 mm capture stroke" is introduced without saying what is captured or how it relates to the 1 m leadscrews and 1400 mm of rail.
