# Part 1, Marks

| # | Sentence | Code | Reason |
|---|---|---|---|
| 1 | "The sled consists of custom fixturing to hold and actuate the drill and iris mechanism." | N | "Custom fixturing" names no part; nothing to check. "Iris mechanism" appears with no definition; Section 1 does not say what the iris is. |
| 2 | "Three smaller NEMA 17 motors close the iris through a second bevel ring." | R | First use of "iris" as an actuated part; its job (sever and hold the core) is not given until Section 5. |
| 3 | "The second bevel ring transmits torque to a compound planetary gearbox attached to the inner drill barrel." | R | Section 5 puts the gearbox in the back cap with its rings turning with the outer barrel; "attached to the inner barrel" reads as a different arrangement. |
| 4 | "Carlos's elbows join the top bars at the three corners of the top triangle." | R | "Carlos's elbows" is a person's name, not a part description; the reader cannot tell what the part is. |
| 5 | "Three Tr10x8 jackscrews, one beside each column, drive the sled through brass lead nuts in the stabilizer ring." | R | "Stabilizer ring" is not introduced until Section 4; Section 1 called these "leadscrews", here "jackscrews". |
| 6 | "Each jackscrew hangs from a bearing in its top guide over the geared NEMA 17 motor that turns it." | R | Cannot tell whether the motor is at the top or bottom of the screw. |
| 7 | "Six link pipes stand on the stabilizer ring in printed sockets and carry the drill ring at their tops." | R | "Drill ring" is undefined; unclear whether it is the flange, the pinion carrier or something else. |
| 8 | "The drill hangs from the sled with its flange bevel ring on the pinion stub shafts." | R | "Pinion stub shafts" not introduced until Section 5. |
| 9 | "The top end turns the drill and carries a separate drive for the iris." | R | "Top end" is undefined at first use. |
| 10 | "The input spider prints in one piece with its planet pins and takes M6 screws at the planet attachments." | R | "Input spider" undefined; one-piece pins plus screws at the pins reads as contradictory; how the input stage drives the output sun is not stated. |
| 11 | "The iris throat is 101.5 mm for the 100 mm core." | R | Section 6 accepts cores up to 105 mm; a 101.5 mm throat cannot pass a 105 mm core. "Throat" (open bore?) is not defined. |
| 12 | "Three NEMA 17 motors drive the gearbox input sun through pinions, the iris bevel, the iris flange and a steel rod." | R | "Iris flange" and "steel rod" are undefined; the drive chain cannot be followed. |
| 13 | "The wing nut's thread transfers enough compressive load to the collet to hold the core." | N | "Enough" carries no number; the 10 N m collet hold appears only in Appendix B. |
| 14 | "Both supplies, the RAMPS board and the logger share one ground with its star point at the PSU1 -V terminal." | R | "PSU1" is not tied to either named supply. |
| 15 | "A beam load cell on a 50 mm arm under the core holder reads the cut torque as the primary energy measurement." | R | Torque is not energy; the rotation angle or speed needed to get energy is not stated. |
| 16 | "The core holder torque reads zero in an air close, an iris close with no core in the drill." | R | The appositive reads as a two-item list on first pass. |
| 17 | "The drill pull-out torque at the lowest DM556 current step of 2.1 A peak is 10.1 N m, above the 10 N m collet hold (Leadshine, 2009)." | R | Consequence not stated: whether the drill spinning the core in the collet is a fault, and what the 0.1 N m margin means. |
| 18 | "The kerf is a spherical shell of 29,500 mm3 between the leaf faces at radii 67.58 and 70.75 mm." | R | A full shell at these radii is about 190,600 mm3; the angular extent that gives 29,500 mm3 is not stated. |
| 19 | "The iris close takes at least 94 s to hold the depth of cut at 0.3 mm or less per leaf pass." | R | "Leaf pass" is undefined. |
| 20 | "Specific energy is the cut energy divided by the kerf volume." | R | Two cut energies are defined (load-cell torque and electrical); which one is used is not stated. |

Count: R 18, N 2, T 0. Total 20.

# Part 2, Questions

1. A precast rock core, 90 to 105 mm diameter, held vertical in a collet holder; the sled holds the drill above it.
2. The core sits in one of seven collets (2.5 mm steps); a wing nut drives a clamp sleeve down the collet's 10-degree cone to squeeze the collet onto the core.
3. The sled rides three HGR15 rails on HGH15CA blocks. Three Tr10x8 jackscrews, each turned by a 100-to-1 geared NEMA 17 run as one axis, drive brass nuts in the stabilizer ring through a 500 mm stroke.
4. Three NEMA 23 motors with 16-tooth pinions on a 96-tooth downward-facing bevel ring on the drill flange.
5. At the drill tip it severs the core and holds it in the drill during the lift.
6. Three NEMA 17 motors turn a second, upward-facing 96-tooth bevel, which drives a 16-to-1 two-stage planetary gearbox in the back cap. The iris motors run in step with the drill at idle; slowing them turns the inner barrel against the outer barrel, which closes the iris.
7. 30-6060 aluminum extrusion: three 1540 mm columns and three 980 mm top bars on a free-standing base, joined by printed parts. Base material not stated.
8. PLA for most printed parts; CF-PC for gears and shaft supports; PTFE sheet washers and barrel sleeve; aluminum tube barrels; aluminum plate drill ring; 20 mm marine plywood stabilizer ring; PVC pipe; bronze bushings; brass lead nuts.

Score: 8 of 8 answered from the text; Q7 partial (base material not stated).
