# Step 12.1a orchestrator rulings (2026-11-28)

These override `step12.1a_manager_open.md` sections 1 to 4 wherever they touch.

## R1 (B1, bevel OD against the S2 r11 jack screws)

Human, 2026-11-28: "i said a maximum of 340." 340 mm OD is an upper limit only (DECLARED). The jack screws stay where S2 r11 puts them (`jackscrew.pitch_radius` 160). Size the bevels to fit inside the S2 r11 screws and nut housings:
- Tip radius at most 160 - 6 - 10 = 144 (OD 288) for a bevel in the screw z band (DERIVED, manager open B1).
- Tip radius at most 125 (OD 250) for a bevel in the nut-housing z band (DERIVED, test plan correction 1, housing OD 50 at r 160).
State which band each bevel sits in and the limit that applies. The case "340 with the screws moved out" is dropped. T12a-4 runs on the single case.

## R2 (B2, up-thrust path)

Human, 2026-11-28: "cut up-thrust is nonsensical." The cut up-thrust load case is dropped from 12.1a. H12 becomes: the path that carries the drill weight (see R2a) from the flange to the ring, member by member, and whether a pinion mesh is in that path. T12a-18 tests that chain. Whether Sean's S6-5 (drill-to-ring bearing `bearing.*`) stays is a 12.1b effects item (work item 8); the handoff states the path and leaves S6-5 to that item.

## R2a (1000 N descent load retired for 12.1a)

Human, 2026-11-28: "we aren't drilling we are only traveling down and then operating a core cutter. we are using precast/premanu'd cores." The 1000 N axial load came from the INSITU3 weight-on-bit range (100 to 1000 N), adopted at Step 0 as a design choice for the metal stop. It is a drilling load and does not apply. 12.1a axial loads are: the drill weight (hanging from the flange) and the lift-motor stall force (the jack screws pushing the drill onto an obstruction or the metal stop). H12 and T12a-18 use those two. Retiring 1000 N across the gameplan, the echo registry and Sean's `bearing.axial_rating_up` is a 12.1b effects item.

## R3 (intake corrections carried forward)

- H7 uses the intake's axial stack: planetary 99.7 mm spider plate to spider plate, PSRU housing 236 mm OD (MEASURED, intake correction 1). "Two 29 mm stages" is retired.
- The borebot bearing is radial; the DN24 race between the two bevels is axial. The Loftsman lays out the axial race from the CD Bearing groove forms (90 deg V on the inner race, R 6.40 arc on the outer, 12.7 mm balls, 45 deg contact) as new geometry.
- N42 has no feature for the bevel; the integral bevel flange is a new part that keeps the N42 interface (brim OD 162.88, 12 x 6.3 on PCD 142.01, bore 97.3).
- `Flange.3mf` (2026-11-25) is newer than `Flange.stl` and N42 (2026-11-16). The Engineer compares it against N42 at sub-step 6a (bounding box and volume from the 3mf mesh) and reports any difference in H8.
- Sense finding from the test plan: with both pinion shafts pointing inward and the same motor sense, the drill bevel (pinion below) and the iris bevel (pinion above) turn opposite ways. The Loftsman confirms or corrects; the Topologist signs.

## R4 (meaning of 10 N m; Motor Designer basis A or B)

`loads.torque_design` 10 N m is the core holding torque: "the core is expected to fail before the collet slips" (gameplan Detail 2 item 3(a); Design Notes echo registry "holding torque 10 N m, DECLARED design assumption"). It is a limit on what the drill can put on the core, not a running load. Basis B applies: cap the NEMA 23 driver current so drill stall torque at the core is at most 10 N m; size the 0.5 pull-out margin against the usable cutter torque under that cap. T12a for rpm-on-curve (test plan) uses the capped torque; H11 passes when the cap is set. The cutter running torque has no source on file (12.1b). Quinn confirms at the gate.

## R5 (motor models)

Motors on hand in any count (DN24). StepperOnline 23HS30-3004S (NEMA 23, 76 mm) and 17HS19-2004S1 (NEMA 17, 48 mm) are the working models, DECLARED placeholders; lengths match Sean's S2 r11 overlay. Quinn names the actual models at the gate if they differ.

## R6 (drill top-end stack; supersedes the audit's picture and R1's screw constraint)

Human, 2026-11-28: "the flange goes on the top, aft, up surface of the back cap. my intent was to integrate the down-facing bevel ring gear with the fucking flange." DECLARED.
- Stack, tip to aft: drill tube, back cap (236 OD x 128), flange bolted to the back cap's aft face.
- The drill bevel is a ring gear integral with that flange, teeth facing down (toward the tip). The NEMA 23 pinions mesh from below, outboard of the back cap OD.
- The bevel OD is sized to put the mesh outboard of the 236 back cap, at most 340 OD (R1 upper limit). The S2 r11 screw radius 160 is not a constraint; the screws go where the bevel needs them.
- Nothing sits inside the drill tube. The "hat", "crown" and "brim up/down" language from the Loftsman, the fit and the audit is retired.

## R7 (drill top-end mechanism; human, 2026-11-28, DECLARED)

- "Drill tube" is the outer barrel. The inner barrel runs inside it. The tip ends of both barrels hold the iris; their differential rotation actuates it. The iris is a separate project: south of the back cap both barrels are plain tubes.
- The back cap contains the gearbox. The outer barrel and back cap rotate together with both ring gears. The inner barrel is fixed to the gearbox output spider and turns with it.
- The input sun gear is driven by the NEMA 17s through the iris bevel. Idle: the NEMA 17s run synchronous with drill rpm, so the sun turns with the back cap and no gear turns relative to another; the whole assembly spins as one. Actuate: the NEMA 17s slow, the sun turns relative to the cap, the output spider (inner barrel) turns at a reduced rate relative to the outer barrel, and the iris closes.
- Everything from the back cap aft is defined in this project.
- Tubes are purchased. Outer barrel on file: 6.00 in OD, 5.75 in ID, 1/8 in wall (workorder.md; params drill.tube_od/tube_id, ASSUMED). Inner barrel: no specification on file.
- Human, 2026-11-28: inner barrel 5.5 in OD, same 1/8 in wall; a PTFE sleeve fills the gap between the barrels (manufacturing compromise from the change from 6 in Sch 40 pipe). DECLARED.
  - Inner barrel: OD 139.70, wall 3.175, ID 133.35 mm (DERIVED).
  - Radial gap outer ID to inner OD: (146.05 - 139.70) / 2 = 3.175 mm, so the PTFE sleeve is 1/8 in wall, ID 139.70, OD 146.05 (DERIVED).
  - Largest core 105 in inner barrel ID 133.35: radial clearance 14.18 mm (DERIVED).
  - Material aluminium (transcript 2026-11-24, "the aluminum tubes"; ASSUMED alloy). Barrel lengths: outer 800 tip to back cap (drill.length, ASSUMED); inner length open, set by the iris project.

## R8 (back cap length; 2026-11-29)

The PSRU planetary core re-measured from the STEP is 100.10 +/- 0.01 (MEASURED, step12.1a_intake/core_length_r6.json), not 99.7. The stack 12 + 2 + 100.10 + 2 + 12 = 128.10 fails T12a-13 by 0.11. The back cap is a new part: length 128.5 (DECLARED, orchestrator), end walls 12, axial gaps re-split to 2.2 each. Cap underside at z_F -128.5; outer barrel tip at z_F -928.5 (outer barrel 800 ASSUMED). Values downstream of the cap length are re-derived.

## R9 (12.1a gate decisions; human, 2026-11-29, DECLARED)

- Weight path (A): the drill pinions run on stub shafts in bronze bushings in support boxes on the ring (Design Notes 23 fallback). The drill mesh carries the drill weight. Tooth wear drop (0.139 per 0.1 mm of wear) is accepted. Ring underside tip + 840.5. Configuration (B), the thrust bearing under the back cap, is dropped; Sean's `bearing.*` has no role in the top end.
- If a NEMA 23 gearbox is fitted later, the gearbox housing is supported in place of the pinion shafts (large output shaft). Spare motors and gearboxes on hand.
- The 75 N motor shaft limit is moot under (A): motor overhung load is 0 N through the jaw couplings. Motor models stay the R5 placeholders.
- Highest point 2041.25 over the soft 2000 is accepted (human is 203 cm).
- Rod connects to the sun shaft: iris ratio 6 at the inner barrel, the point of moving from the current jig's single planetary to the compound.
- NEMA 17 drive: they run only to hold sync with the drill. Drivers are the human's step-stick drivers ("AXXX") with Vref about 0.75 V on the trim pot. The NEMA 17 current item (rod reaction against the capped drill) is closed.
- Core jam at the iris end stop: out of scope (iris is a separate project). Closed.

## R10 (12.1b B1, coaxiality basis; orchestrator, 2026-11-29)

The Step 2 chain (`icd.coaxiality_chain`, 0.953 against 1.0) was written for a drill guided at the carriage; the R6/R9 drill hangs from its top end and has no entry in that chain. T12b coaxiality is written and reported on both bases from the Manager open B1: (a) top-end tip runout <= 0.047; (b) chain plus top-end runout within the iris slack per side under the U12 lead-in rule. Basis (b) gates the 12.1b pass. Basis (a) is reported; if it fails, the Engineer gives the failing number and sizes a fix (a lower radial guide on the outer barrel is the first candidate). Whether the 1.0 budget changes is Quinn's call at the 12.1 gate.

## R11 (12.1b test plan corrections; orchestrator, 2026-11-29)

The Software Engineer's corrections 1 to 10 in `step12.1b_test_plan.md` are accepted. R10 basis (b) is the U12 lead-in form: r_lead 0.50 + top-end term <= 1.29 (allowance 0.79) gates; the chain form (0.953 + e <= 1.29) is reported. The socket tilt term (Ø152.60 H9 x 10) is in both bases. Section plane is YZ (theta 90 / 270). Step-stick chip and sense resistor are not on file: the Motor Designer reports the A4988 range (Rs 0.05 / 0.068 / 0.1 / 0.2) and the DRV8825 case at Vref 0.75 as ASSUMED bounds, gates on the lowest current, and Quinn names the board at the 12.1 gate.

## R12 (human, 2026-11-29, DECLARED; supersedes parts of R10 and R11)

- The drill is suspended and located only by the drill bevel ring gear (the three meshes). The outer-barrel joint to the back cap carries no tilt or clearance term: the "socket tilt" term (Ø152.60 H9 x 10) is withdrawn from both coaxiality bases and from every 12.1b file. Coaxiality terms come from the top end only (meshes, pinion supports, wear and tolerance differences, lobe deflection, barrel bending under lateral load).
- If runout needs reducing, the fix is a stabilizer ring on the outer barrel with adjustable rollers. No other fix is sized.
- NEMA 17 drivers: the human's parts, not a design item. The step-stick chip, sense resistor and current bounds (R11) are withdrawn. No check gates on NEMA 17 driver current. T12b-2 reports the available torque at the R5 placeholder motor's rated current, information only; T12b-3 / T12a-16 report the running load, information only. Iris torque checks through the CF-PC planetary (T12b-12) use the 12.1a bounds (rod 10.62 N m, inner barrel 63.7 N m) as the load.
- Do not raise motor driver, current-setting or hardware-on-hand items with the human.

## R13 (human, 2026-11-29: cut 12.1b to what Sean needs)

12.1b is a tidy-up for Sean. Remainder: Wave 1 files land (3b, 3c, 3d, and the 2a plan amendment, already running); one check run with the Software Engineer's sign in the same file; Quinn's look at the section sketch; the orchestrator writes the Sean block update, a one-page feasibility verdict with the 1000 N disposition and effects list, and a short Manager close with accumulator entries; push. Dropped: Topologist cross-review (no build; Quinn's look is the orientation check), Wave 2 (Systems Engineer, Designer, Fact-Checker), the revision round, the separate full run.

## R14 (human, 2026-11-29: scope boundary)

This project ends at the output spider. The spider-to-inner-barrel attachment is designed by another developer in another session; the inner barrel and the iris are outside this project. Consequences: no iris required torque or closing angle is asked for, reported as PENDING or tagged UNVERIFIED (T12b-2 required side deleted); outputs are stated at the output spider (angle relative to the cap, torque available); the spider spigot and dowels (Ø133.35 f7, 6 x Ø4) are withdrawn as a design item and appear only as "interface: other developer"; no check, member row or load case continues past the spider face.

## R15 (orchestrator, 2026-11-29): sun shaft hex socket

The check run (`step12.1b_check_results.md`) fails the hex socket in the CF-PC sun shaft: 49.4 MPa hoop against 27.5 at 15 mm engagement in the Ø14.8 top, and 14.75 MPa bearing against 10. Ruling: deepen the hex 8 A/F socket to 22.1 mm of engagement into the Ø24.8 section. That clears hoop and bearing in CF-PC, and the rod goes from 66.11 to 81.24. The shaft stays printed. A 4140 sun shaft passes as drawn. Basis (a) at 0.0498 against 0.047 is reported only (R10). No further work on it in 12.1.
