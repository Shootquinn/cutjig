# Yoshida 2023 - Quasi-Direct-Drive Actuator with a 3D-Printed Planetary Gear Reducer
## Comprehensive Technical Summary

## Citation

Yoshida, T., Endo, G., Okubo, A., & Nabae, H. (2023). Experimental evaluation of a quasi-direct-drive actuator with a 3D-printed planetary gear reducer. *Proceedings of the 2023 IEEE/SICE International Symposium on System Integration (SII)*. https://doi.org/10.1109/SII55687.2023.10039274

Publisher URL: https://t2r2.star.titech.ac.jp/rrws/file/CTT100885

Page references: "p. N" is the paper's own page (1 to 6); the PDF carries a repository cover sheet as PDF page 1, so paper page N is PDF page N+1. The proceedings page range and volume are not shown in the document (the cover sheet leaves the pages field blank); they are unconfirmed.

## Metadata

Experimental study, conference paper (author final version) · Department of Mechanical Engineering, Tokyo Institute of Technology (Science Tokyo repository copy), 2-12-1 Ookayama, Meguro-ku, Tokyo · Publication date January 2023 (cover sheet: "2023, 1") · Repository copy, author final version; IEEE copyright notice, personal use permitted. Open-access status of the IEEE version unconfirmed.

---

## Abstract

Fabrication and measurement of a quasi-direct-drive actuator whose single-stage planetary reducer (9/27/63 teeth, 8:1) is FFF-printed in fiber-reinforced nylon (Onyx) and potassium titanate fiber-reinforced resin (POTICON). Five measurements: static-torque transmission efficiency, joint stiffness, temperature effect on stiffness, effect of print parameters on stiffness and strength, and continuous-operation durability. Efficiency exceeded 80 percent at or below 20 Nm for all-resin gears; a sinusoidal joint motion ran 46 hours at 19.6 Nm maximum output torque and 0.1 Hz (p. 1).

---

### Background and objective

- Reduction gear performance sets the maximum output power and torque of an electromagnetic-motor actuator. Commercial high-performance gears are expensive and rigid ones are heavy (p. 1).
- Prior 3D-printed reducer prototypes cited: a 10:1 printed reducer in a quasi-direct-drive actuator (Takesue et al., ref [3]); a drone-derived actuator with a printed epicycle planetary gearbox and a cycloid gearbox in Tough PLA (Kim et al., ref [4]); the open-source OpenTorque actuator (ref [5]). The paper states these remain at proof-of-concept level without quantitative evaluation (pp. 1-2).
- Stated reasons for a single-stage planetary reducer: coaxial and simple; multiple teeth in mesh lower tooth surface pressure for weak plastic; backdriveability gives passive compliance under impulsive loads (p. 2).
- Objective: build a higher-output reducer from FFF resin parts and measure five characteristics (p. 2).

### Methods and scope

**Actuator (pp. 1-2, Fig. 1, Fig. 2, Table I).** Modified OpenTorque Actuator, 114 mm diameter, 116.5 mm height, 1381 g.

Modifications to the original OpenTorque design (p. 2):
- Large cross-roller output bearings replaced by two deep-groove ball bearings.
- Planetary gear supported by two ball bearings, to suppress tilt of the rotating gear.
- Helical gears replaced by spur gears, to suppress axial loads.

Components (Fig. 2, p. 2): output flange, 2 bearings, 3 pins, sun gear, motor, 6 bearings, 3 planetary gears, ring gear. All parts printed except bearings, planetary gear shaft and screw inserts (p. 2).

Gear train:
- Tooth counts: sun 9, planet 27, ring 63. Number of planets: 3 (Fig. 2, Table I).
- Output is the planet carrier rotation, ring gear fixed. Stated ratio 8:1 (p. 2). No ratio equation is written in the paper; 8:1 follows from the stated 63 ring teeth and 9 sun teeth as stated in the text ("since the internal gear has 63 teeth, its reduction ratio is 8:1", p. 2).
- Spur teeth, module 1.5, pressure angle 20 degrees, involute profile (p. 2).
- Table I theoretical values: rated torque 37.6 Nm, max torque 80 Nm, actuator output 1433 W (stated as approximately 24 to 34 times the rated output of the actuator in ref [4], p. 2).

Motor (p. 2): ZHUHAI Owl Eagle X8318S brushless DC drone motor, 48 V rated, approx. 4.7 Nm rated torque, torque density 6.76 Nm/kg. Driver: ODrive Robotics ODrive via USB from a PC. Sun gear angle measured by an AS5047D-TS EK AB magnetic encoder (ams AG). Control: cascade position (P), speed (PI), current (PI) loops with feedforward (Fig. 3).

**Materials (p. 2, Table II, p. 3).**

| Property | Onyx | POTICON | ABS | PLA |
|---|---|---|---|---|
| Tensile strength [MPa] | 37 | 100 | 38 | 45 |
| Bending strength [MPa] | 71 | 167 | 61 | 92 |
| Flexural modulus [GPa] | 3.0 | 6.3 | 1.4 | 2.9 |
| Heat deflection temp. [C] @ 0.45 MPa | 145 | 120 | 87 | 58 |

Onyx is from MarkForged, printed on a MarkTwo with Eiger slicer. POTICON is from Otsuka Chemical, printed on a Raise3D Pro2 with ideaMaker slicer (Table IV, p. 5). The sun and ring gears in the machined cases are A7075 or POM, machined from solid (p. 3).

**Material combinations (Table III, p. 3).**

| Type | Sun | Planetary | Ring |
|---|---|---|---|
| 1 | Onyx | Onyx | Onyx |
| 2 | POTICON | POTICON | POTICON |
| 3 | A7075 | POTICON | POTICON |
| 4 | POM | POTICON | POTICON |

**Print parameters (Table IV, p. 5)**, identical for both materials except printer and slicer:
- Nozzle diameter 0.4 mm; extruder temperature 270 C; layer pitch 0.1 mm.
- Number of shells 2; solid layers top/bottom 4/4; fill density/shape 37% / triangle.

**Static torque test (Sec. IV-A, p. 3, Fig. 4).** CFRP pipe on the output shaft, held horizontal, in contact with a load cell fixed to the ground, output stalled. Types 1, 2, 3 tested. Efficiency defined in the text as measured static torque divided by (commanded torque multiplied by the reduction ratio) (p. 3). No equation number is assigned; the paper contains no numbered equations.

**Joint stiffness test (Sec. IV-B, p. 3, Fig. 6).** CFRP pipe on the output shaft held horizontal, weight hung on the pipe, motion-capture marker on the pipe. Types 1 to 4 tested. Delta-theta is gear deformation, computed from output shaft rotation, input shaft rotation and the reduction ratio (p. 3). Delta-theta = deformation angle, deg.

**Temperature test (Sec. IV-C, p. 4, Figs. 8, 9).** Load torque 14.7 Nm (below rated), held static for 45 minutes with the unit horizontal. Ring gear surface and motor coil temperatures by thermal imaging camera; output angle by motion capture. Types 2 and 3 tested. After 45 minutes the motor was removed and the temperature inside the reducer measured.

**Print-parameter test (Sec. IV-D, pp. 4-5, Figs. 10, 11).** Sun gear failures under load examined; Onyx and POTICON slicer infill structures compared; fillets at the flange-tooth border and more shells with filled teeth tried.

**Continuous operation test (Sec. IV-E, pp. 5-6, Figs. 12, 13).** CFRP pipe on output shaft, 5 kg weight at 0.4 m from the output shaft. Applied maximum torque 19.6 Nm, about 50 percent of theoretical rated torque. Sinusoidal motion, 10 s period, plus or minus 90 degrees. Motor cooled by air blower. Types 2 and 4 tested.

### Key findings

**Efficiency (Sec. IV-A, p. 3, Fig. 5; measured, static stall, output stalled against load cell; loss assumption: none stated, efficiency is a ratio of measured to commanded torque times ratio; speed: stall).**
- All-resin gearsets (Type 1 Onyx, Type 2 POTICON): efficiency above 80 percent at 20 Nm or less; efficiency fell as stall torque rose between 20 Nm and above (p. 3).
- Type 3 (A7075 sun): efficiency decreased with rising stall torque by a smaller amount and stayed higher than Types 1 and 2 (p. 3).
- No significant difference between Onyx and POTICON reducers; no gear component broke within the measured range (p. 3).
- Stall torque axis in Fig. 5 spans roughly 0 to 40 Nm; point values are figure data: figure not read.
- Stated cause of lower efficiency in all-resin sets: the resin sun gear deformed during measurement, meshing resistance rose, less torque reached the output. Stated cause of the small Onyx/POTICON difference despite more than a factor of two in strength and stiffness: lamination pattern varies with printer, as different printers were used (p. 3).

**Joint stiffness (Sec. IV-B, pp. 3-4, Fig. 7; measured, static load, horizontal position).**
- A7075 and POM sun gear sets (Types 3 and 4): results close to each other; larger load torque gave larger Delta-theta in all types (p. 3).
- Onyx and POTICON (Types 1, 2): similar to each other, larger Delta-theta than Types 3 and 4 (p. 3; conclusions p. 6).
- POTICON (higher strength and stiffness than POM per Table II and ref [10]) showed a larger rotation angle than POM. Stated reasons: backlash from modeling accuracy and stiffness reduction from layering (p. 4).
- Fig. 7 load torque axis spans 0 to 18 Nm; values: figure not read.

**Temperature (Sec. IV-C, p. 4, Figs. 8, 9; measured, 14.7 Nm static, 45 min).**
- Reducer internal temperature of both POTICON and A7075 types about 55 C at 45 min, below the heat deflection temperature (p. 4).
- Ring gear surface temperature slightly higher for the POTICON (all-resin) case than for the A7075 case at equal elapsed time, by less than the difference in motor coil temperature; the rise rate of the printed part is not proportional to motor heat (p. 4).
- Output joint angle deviation similar for both types at 15 min; the difference between POTICON and A7075 types grew at 30 and 45 min, while input shaft rotation showed no significant change (p. 4).
- Stated interpretation: output change is creep deformation of the resin gear, temperature-influenced; rigidity decreased with temperature although temperatures stayed below heat deflection temperature (p. 4).
- Fig. 8 and Fig. 9 values: figure not read.

**Print parameters (Sec. IV-D, pp. 4-5, Figs. 10, 11).**
- Printed sun gears under load often broke at the boundary between the flange and the teeth (Fig. 10, p. 4).
- POTICON sun gear was weaker than the Onyx sun gear, contrary to the Table II material strengths (p. 4).
- Both slicers generate a sparse internal structure in the flange-to-tooth region (circled in Fig. 11); both use triangle fill with different paths. Flange top surface is 100 percent filled due to 4 solid layers (p. 5).
- Stated explanation for the strength difference: differences in layer adhesion from the different lamination paths (p. 5).
- Fillets at the flange-tooth border, more shells and filled teeth gave no significant strength improvement (p. 5).

**Durability (Sec. IV-E, pp. 5-6, Figs. 13, 14; measured).**
- Output torque 19.6 Nm maximum, sinusoidal, plus or minus 90 degrees, 10 s period (0.1 Hz) (pp. 5-6).
- Fig. 13 (joint angle and current): trajectory tracking accuracy sufficient; motor current fluctuates at high frequency (p. 6).
- POTICON (Type 2) sun gear broke in about 2 hours (Fig. 10).
- POM (Type 4) sun gear: ring gear (POTICON) broke in about 46 hours (Fig. 14). Teeth of the ring gear were very sparse and hardly filled although fill ratio was set to 37 percent. No damage to the sun and planetary gears in that run (p. 6).
- Stated conclusion: slicer path and internal fill structure dominate durability over filament physical properties (p. 6).
- The authors state 19.6 Nm is, to their knowledge, the highest among resin reduction gears by 3D printer fabrication (p. 6).

**Stated conclusions (p. 6).**
1. All-resin reducer: efficiency above 80 percent under 20 Nm, decreasing with static torque.
2. Printed resin sun gear: lower joint stiffness than A7075 or POM sun gear; Onyx and POTICON not significantly different.
3. Motor heat reduced stiffness although temperature was below heat deflection temperature.
4. Strength and stiffness of printed parts depend strongly on lamination path and slicer filling structure.
5. Durability improved by a machined solid POM sun gear instead of a printed one.

Stated open issues: efficiency, rigidity and durability at high torque; control of slicer output path; ability to set high fill locally (p. 6).

### Limitations

Stated by the authors (pp. 1, 6): remaining issues in efficiency, rigidity and durability in the high-torque range; slicer output path control needed; localized high fill rate needed.

From the paper's design (as reported, no editorial judgment): a single geometry (one tooth set, module 1.5, three planets); Onyx and POTICON parts made on different printers and slicers, which the authors name as confounding the material comparison (p. 3, p. 5); torque measured only at stall for efficiency; temperature test at one load (14.7 Nm); one durability run per configuration as reported; no load-sharing factor, planet-count variation, floating-member, assembly-condition or planet-load-distribution measurement or computation is reported. No loss model or efficiency equation is given.

Not reported in the paper: tooth-count alternatives, planet tilt measurement, bearing stiffness, backlash value in degrees or arcminutes, number of test repetitions.

### Topic mapping

- Planetary gear train ratio: 8:1 from 9/27/63 teeth, sun input, carrier output, ring fixed (p. 2). No equation.
- Efficiency: measured static-stall efficiency curves, Types 1 to 3 (p. 3, Fig. 5). No equation, no loss model.
- Planet count: 3 (Fig. 2, Table I). Load sharing: not addressed.
- Floating members and assembly conditions: not addressed.
- Planet tilt and bearings: planet supported by two ball bearings to suppress tilt of the rotating gear; output shaft on two deep-groove ball bearings; spur teeth to remove axial load (p. 2). No tilt measurement.
- Material and print effects: Table II properties, Table IV print parameters, failure at the flange-tooth boundary, slicer fill structure (pp. 3-6).
- Joint stiffness, temperature creep, continuous-operation durability (pp. 3-6).

### Figure list (all figure content: figure not read)

| Fig. | Page | Caption |
|---|---|---|
| 1 | 1 | Overall image of Modified OpenTorque Actuator. Figure not read. |
| 2 | 2 | Exploded view of Modified OpenTorque Actuator. Figure not read (labels listed above are the in-figure text). |
| 3 | 2 | Block diagram of motor control (ODrive). Figure not read. |
| 4 | 3 | Experimental apparatus for static torque measurement. Figure not read. |
| 5 | 3 | Transmission efficiency of static torque. Figure not read. |
| 6 | 4 | Experimental apparatus for joint stiffness measurement. Figure not read. |
| 7 | 4 | Joint Stiffness of Modified OpenTorque Actuator. Figure not read. |
| 8 | 4 | Time history of the temperature. Figure not read. |
| 9 | 4 | Time history of the deviation of the output joint angle. Figure not read. |
| 10 | 5 | Break of sun gear. Figure not read. |
| 11 | 5 | Internal structure of the sun gear with different slicer softwares. Figure not read. |
| 12 | 6 | Experimental apparatus for the continuous operation test. Figure not read. |
| 13 | 6 | Joint angle and current. Figure not read. |
| 14 | 6 | Teeth break of the ring gear. Figure not read. |

Tables: I (specifications, p. 1), II (material properties, p. 3), III (material combinations, p. 3), IV (print parameters, p. 5). Reproduced above.

### Equations

None. The paper contains no numbered equations. Efficiency is defined in words only (measured static torque divided by commanded torque times reduction ratio, p. 3); Delta-theta is defined in words (from output rotation, input rotation, reduction ratio, p. 3).

### Gear and load-sharing data inventory

- Tooth counts: Z_sun = 9, Z_planet = 27, Z_ring = 63 (Table I, p. 1). Symbols are not used in the paper.
- Ratio: 8:1 (Table I, p. 1; text p. 2). Computed from tooth counts, theoretical.
- Planet count: 3 (Fig. 2, p. 2).
- Module 1.5, pressure angle 20 degrees, spur, involute (p. 2).
- Efficiency: more than 80 percent at 20 Nm or less (measured, all-resin, stall; p. 3); higher with A7075 sun (measured; p. 3).
- Torques: rated 37.6 Nm and max 80 Nm (theoretical, Table I); 19.6 Nm tested output maximum, about 50 percent of rated (p. 5).
- Load sharing factor: not reported.
