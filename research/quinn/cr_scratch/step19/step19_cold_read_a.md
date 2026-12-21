# Step 19.7a Cold read, input a

| # | Question | Answer | Input line(s) |
|---|---|---|---|
| 1 | What does the jig do? | The jig lowers a drill over a core sample, closes a four-leaf iris at the drill end to sever the core, and measures the specific energy of that iris cut for each sample. Specific energy is load-cell cut energy divided by kerf volume, reported next to the sample's lab UCS. | 4, 10, 24, 134, 135 |
| 2 | How is a core clamped? | Not stated. | none |
| 3 | What range of core sizes does the collet family hold? | Not stated. The document gives one reference core diameter of 100 mm for the kerf value and says kerf volume is calculated from each core's measured radius; it names no collet and no size range. | none |
| 4 | How does the drill move up and down? | The drill hangs from a sled that runs on HIWIN HGR15 rails on three columns. Three 100-to-1 geared NEMA 17 lift motors turn three 1 m Tr10x8 leadscrews, and a brass lead nut on each screw attaches to the sled base; one motor turn moves the sled 0.08 mm over a 500 mm stroke. | 4, 10, 11, 12, 14 |
| 5 | How is the drill turned? | Three NEMA 23 motors, 120 degrees apart, drive 16-tooth pinions on a 96-tooth bevel ring that is integral with the drill flange, for a 6-to-1 reduction. Flexible couplings connect each motor to its 12 mm pinion shaft. | 4, 19, 20, 21 |
| 6 | How is the iris actuated? | Three NEMA 17 iris motors drive pinions on a second, upward-facing 96-tooth bevel ring, which feeds a two-stage compound planetary gearbox (16 to 1) in the back cap. The gearbox output spider turns the inner barrel against the outer barrel, and that relative rotation opens and closes the four iris leaves. | 4, 18, 22, 23, 24 |
| 7 | What is the frame built from? | 30-6060 aluminum extrusion (three 1540 mm columns, three 980 mm top bars, a two-piece T base) joined by 3D-printed PLA brackets with M6 screws in T-nuts, with the base T screwed to a 914 mm by 914 mm plywood sheet. | 4, 6, 7, 29-32, 40-42 |

## Problems seen

- Questions 2 and 3: the document never says how the core sample is held during the cut. A reader looking for the core fixture finds nothing.
- Section numbering jumps from 5 (DRILL, line 17) to 7 (BILL OF MATERIALS, line 26); section 6 is missing.
- Line 24 says the iris motors rotate the inner barrel "at a different rate" than the outer barrel, but the document does not say how the iris and drill motor groups are commanded together during a cut (e.g. whether the drill turns while the iris closes). Line 129 implies the drill turns at 30 rpm during an air close.
- Iris pinion tooth count is not stated; line 23 implies the iris ring and pinion are also 6 to 1 but the pinion is never described.
