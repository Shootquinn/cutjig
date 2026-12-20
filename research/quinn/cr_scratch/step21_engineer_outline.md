# Step 21.3 outline: release/instrumentation_plan.md

The Engineer, 2026-12-19. One topic sentence per paragraph of the plan, in plan order, each tagged with the IP tests it carries. Numbers carry their tag and source; the plan paragraph carries the arithmetic. Inputs: `step21_motor_designer_measurement.md` (MD), `step21_motor/signal.json`, `step21_space_resources_engineer_method.md` (SRE), `release/electrical.md`, `release/bom.md`, `params.yaml`. Integration figures marked (INT) are arithmetic on those inputs, set out in `step21_engineer_integration.md`.

Thesis: The energy the iris spends severing a 100 mm precast core is the holder reaction torque on a beam load cell integrated over drill rotation between two Marlin markers, cross-checked by 36 V trunk power on one INA228 and divided by the spherical-shell kerf volume to give one specific energy per core for plotting against core UCS. [IP-1, IP-16]

## 1. Configuration and sensing route

P1.1 The jig turns the drill with three NEMA 23 motors and closes the iris with three NEMA 17 motors on six DM556 drivers fed from one LRS-350-36 supply, as declared in `release/electrical.md` and `release/bom.md`. [IP-6]

P1.2 Holder reaction torque on one beam load cell is the primary route because it reads the cut torque over a zero air-close baseline with a margin of 13.6 at the smallest cut signal (DERIVED, INT, from MD section 5 inputs and the SRE 0.31 W signal). [IP-16, IP-14]

P1.3 The 36 V trunk power on one INA228 is the cross-check because it carries the closing work the holder misses and shows stalls and baseline drift. [IP-16, IP-17]

P1.4 The 36 V feed runs from PSU1 +V through shunt S1 on the high side to distribution block DB1 and then through fuses F1 to F6 to the six drivers, with the wiring in `release/electrical.md`. [IP-17, IP-15]

## 2. Measurement physics and signal size

P2.1 DM556 supply power rises with shaft load because the bridge draws the back-EMF power T·ω from the 36 V bus at fixed phase current, while copper and driver losses stay fixed (DERIVED, MD section 1; DM556 manual section 7). [IP-9]

P2.2 Copper loss per motor equals two phases times (I_pk/√2)² times R, so the drill group at the 2.1 A peak step carries 8.6 W and the iris group at 2.7 A peak carries 30.6 W at 20 °C (DERIVED, INT; MD section 1; DM556 manual p.10). [IP-10]

P2.3 The group baseline at 30 rpm is 25.2 W for the drill and 39.5 W for the iris at the 2.1 A drill step, with a run-to-run variation of 0.31 W from a 2 K winding difference (DERIVED, INT; MD section 1 losses ASSUMED). [IP-8]

P2.4 Cut energy for the 100 mm core spans 29.5 J to 1,180 J over the 5 to 40 MPa UCS placeholder range at k 0.2 to 1.0 (DERIVED, SRE range table; UCS ASSUMED). [IP-7, IP-27]

P2.5 Mean cut power at the 94 s close spans 0.31 W to 12.6 W at the drill, a holder torque of 0.10 to 4.0 N m (DERIVED, SRE range table, INT). [IP-7, IP-13]

P2.6 The cut torque reaches the two motor groups through the 16:96 bevels and the PSRU rod-to-inner-barrel ratio of 6, and the 2.667 stage carries no torque (DECLARED `params.yaml` z_pinion; MD correction 2). [IP-11]

P2.7 During a close the drill group delivers power and the back-driven iris group absorbs about 10 W of circulating closing power, of which 0.48 W reaches the core (DERIVED, MD section 3). [IP-11]

P2.8 A back-driven DM556 returns absorbed power to its bulk capacitor on the shared 36 V node, so the single trunk shunt sees a current that never reverses and the INA228 ENERGY register stays valid (DERIVED, MD section 3; SLYS021A Tables 7-12 to 7-14). [IP-12]

P2.9 The smallest cut signal is 0.31 W at the drill and 2.0 N on the load cell at 5 MPa and k 0.2, and the iris group carries no separate cut signal because its delta is circulation (DERIVED, SRE range table, INT, MD section 3). [IP-13]

## 3. Sensing hardware

P3.1 The load cell reads 2.0 N to 80 N on a 50 mm arm against a 490 N rating, and its 0.147 N repeatability gives a margin of 13.6 at the smallest signal (DERIVED, INT; rating and 0.03 % FS repeatability ASSUMED, MD section 5). [IP-14, IP-21]

P3.2 The INA228 resolves 14.6 mW of noise-free power at 540 µs conversion and 16-sample averaging, one result per 17.3 ms, so baseline variation limits the electrical route (DERIVED, MD section 4; SLYS021A Table 8-2 p.33). [IP-14]

P3.3 The electrical margin at the smallest signal is 1.1 at the 2.1 A drill step, so the cross-check resolves cuts from about 10 MPa at k 0.2 upward (DERIVED, INT). [IP-14, IP-16]

P3.4 Shunt S1 is 10 mΩ, drops 97 mV at the 9.7 A supply limit inside the ±163.84 mV range and dissipates 0.94 W (DERIVED, MD section 4; SLYS021A p.1; `release/electrical.md`). [IP-15]

## 4. Logging and event marking

P4.1 One Raspberry Pi logs every channel on one clock as the G-code host over USB, the INA228 at I2C address 0x40 and the HX711 on two GPIO lines (DECLARED `release/electrical.md`; SLYS021A p.3). [IP-18]

P4.2 Each record holds time, trunk voltage, current, power, accumulated energy, load-cell force, X step count and marker text, one file per core named with the core ID and its UCS. [IP-18]

P4.3 Each close sits between M400 and M118 lines so the marker prints after the planner queue empties, with a residual error of host serial latency plus one 17.3 ms INA228 result (DERIVED, MD marker timing; marlinfw.org M400, M118). [IP-19]

## 5. Air-close bracket and calibration

P5.1 An air close at the same 30 rpm and 94 s close runs before and after each core, and a run passes when the two air runs differ by no more than 2.9 J of holder energy and 0.31 W of mean trunk power (DERIVED, INT; 10 % of the smallest cut energy and the 2 K variation). [IP-20]

P5.2 Dead weights on the 50 mm arm calibrate the load cell as T = m·g·r before each series, read through the HX711 at 80 samples per second. [IP-21]

P5.3 The electrical delta maps to holder energy through one factor k per test speed, fitted over all cores and expected near the 0.9 train efficiency (DECLARED 12.1a; MD section 6). [IP-21, IP-22]

## 6. Reduction

P6.1 Holder cut energy is E_h = r ∫ F dθ_d between the close-start and close-end markers padded by 1 s, minus the mean of the two air runs, with θ_d from the X step count (MD section 6). [IP-22]

P6.2 Specific energy per volume is E_v = E_h / V_cut in J/mm³, with 1 J/mm³ = 1,000 MPa, and per area is E_A = E_h / A_cut in J/m². [IP-22, IP-23]

P6.3 The kerf is a spherical shell between the leaf faces at R 67.5785 mm and 70.7535 mm, which gives a cut surface of 9,391 mm² and a kerf volume of 29,500 mm³ in a 100 mm core (MEASURED BCTJ2 STEP; DERIVED, SRE section 2). [IP-23, IP-24]

P6.4 Volume is the primary metric because the READ cutting sources report specific energy per removed volume in stress units, and the 3.175 mm kerf width equals `iris.leaf_thickness` (SRE section 1; MEASURED BCTJ2). [IP-24]

P6.5 When the core fractures before the leaves meet, the fracture-zone area on the photographed face sets a ligament radius r_f, and V_cut = V_k(a) − V_k(r_f) (SRE section 2). [IP-24, IP-23]

## 7. Specific energy against UCS

P7.1 Teale (1965) defined specific energy as work per unit volume removed and found its minimum close to compressive strength, a relation this plan cites as SECONDARY through Zhou et al. (2017) reference [1]. [IP-25, IP-3]

P7.2 The working relation is E_v = k·UCS with k 0.2 to 1.0 in the ductile regime and above 1 with edge bluntness (Zhou et al. 2017; Zhang et al. 2022; READ). [IP-26, IP-3]

P7.3 Three limits bound the transfer from drag-cutter tests to the iris, the spherical plate-edge path, the unconfined core that can fracture before closure, and the ductile depth limit that tracks grain size (SRE section 3). [IP-26]

P7.4 Antoljak et al. (2023) matched idle-subtracted electrical energy to force-and-torque energy within 5 % on group means in core-bit drilling, which supports keeping the electrical cross-check (READ, SRE section 3). [IP-26, IP-16]

P7.5 The UCS levels of 5, 10, 20 and 40 MPa are ASSUMED placeholders for the other team's cores, and the test matrix runs 3 cores per level, one wear core and a 3-core regime block, 13 cores minimum (SRE sections 4, 5). [IP-27]

## 8. Per-core run sequence and rejection

P8.1 Each core runs in numbered steps of warm-up to under 0.1 W per minute drift, air close, core close and air close, each close at 30 rpm and 94 s between start and end markers (MD section 1; SRE section 5). [IP-28]

P8.2 A run is rejected for a missed step or stall, an air-run difference over the P5.1 limit, a missing marker, or core rotation in the collet. [IP-29]

## 9. Parts list

P9.1 The sensing and logging parts are one beam load cell on hand, one HX711, one INA228 breakout, one 10 mΩ shunt, one distribution block and one Raspberry Pi to buy, each a row in `release/bom.md`. [IP-30, IP-6]

P9.2 The 36 V feed change, the ULN2803A signal drive and the instrument wiring are in `release/electrical.md` and on the wiring schematic. [IP-17, IP-6]

## Document-level tests

IP-2 (every number tagged), IP-4 (plain-order report disposed) and IP-5 (no "source TBD") apply to every paragraph and run on the final text at B3.

## Coverage

| IP | Sentences |
|---|---|
| 1 | Thesis |
| 2 | all (document-level) |
| 3 | P7.1, P7.2 |
| 4 | document-level (B3) |
| 5 | document-level |
| 6 | P1.1, P9.1, P9.2 |
| 7 | P2.4, P2.5 |
| 8 | P2.3 |
| 9 | P2.1 |
| 10 | P2.2 |
| 11 | P2.6, P2.7 |
| 12 | P2.8 |
| 13 | P2.5, P2.9 |
| 14 | P1.2, P3.1, P3.2, P3.3 |
| 15 | P1.4, P3.4 |
| 16 | Thesis, P1.2, P1.3, P3.3, P7.4 |
| 17 | P1.3, P1.4, P9.2 |
| 18 | P4.1, P4.2 |
| 19 | P4.3 |
| 20 | P5.1 |
| 21 | P3.1, P5.2, P5.3 |
| 22 | P5.3, P6.1, P6.2 |
| 23 | P6.2, P6.3, P6.5 |
| 24 | P6.3, P6.4, P6.5 |
| 25 | P7.1 |
| 26 | P7.2, P7.3, P7.4 |
| 27 | P2.4, P7.5 |
| 28 | P8.1 |
| 29 | P8.2 |
| 30 | P9.1 |

30 of 30 IP tests mapped.
