# Brassitos 2013 - Gear Bearing Drive Kinematics
## Comprehensive Technical Summary

## Citation

Brassitos, E., & Mavroidis, C. (2013). Kinematics analysis and design considerations of the gear bearing drive. In V. Kumar et al. (Eds.), *Advances in Mechanisms, Robotics and Design Education and Research* (MMS 14, pp. 159-175). Springer. https://doi.org/10.1007/978-3-319-00398-6_12

Publisher URL: https://link.springer.com/chapter/10.1007/978-3-319-00398-6_12

## Metadata

Book chapter (chapter 12), analytical kinematics, no experiments · Department of Mechanical and Industrial Engineering, Northeastern University, Boston, MA · 2013 (Springer International Publishing Switzerland) · Open-access status: not stated in the document (unconfirmed)

---

## Abstract

Describes the Gear Bearing Drive (GBD): a two-stage, single-tooth-difference planetary gearset with the second-stage planets rigidly attached to the first-stage planets, an outrunner motor embedded in the input sun, and roller surfaces at the gear pitch diameters. Derives gear-ratio and torque-ratio equations for four input/output configurations by the arm-referenced (relative velocity) method, gives the tooth-count constraints, and gives a parametric tooth-count selection procedure (4 free parameters out of 13). No measured data, efficiency tests or load-sharing analysis are reported.

---

### Background and objective

- Motivation: compact, efficient, high-torque-density actuators for human-centered robotics (pp. 159-160). Harmonic Drives are described as the incumbent compact high-reduction transmission; the source lists non-linear behavior under high dynamic load from the series flexspline elasticity, and the need for specialty motors (pp. 160-161).
- Planetary gear trains are described as compact, strong, and efficient, with "a nominal outcome of 3% per stage" loss (p. 161, stated without conditions or derivation). The elementary train is three gears (sun, planets, outer ring) plus a carrier/arm; Levai's twelve elementary arrangements are cited (p. 161).
- The GBD was co-invented by Northeastern University and NASA Goddard Space Center (patent ref. 1: Weinberg, Vranish, Mavroidis, US 8,016,893, 2011). It combines NASA planetary gearbox technology (Gear Bearing, ref. 6: Vranish, US 6,626,792, 2003) with an outrunner brushless motor (p. 159, 162).
- Stated performance of the concept: torque output above 100 Nm; approximately 2.4 in (60 mm) diameter in Fig. 2; actuator volume smaller than a human elbow joint (pp. 159, 162).
- Objective: describe the fundamental kinematic mechanism and give a design guideline for a custom GBD (p. 160).

### Methods and scope

Method: statics at the pitch diameters assuming no slip and no friction losses (p. 164), then a kinematic derivation by relative angular velocities: arm-referenced speeds first, then converted to ground-referenced speeds (p. 165). The scope is the ideal gear ratio of the arrangement. Efficiency, load sharing, planet count, planet tilt, assembly conditions and bearing loads are not analyzed.

Mechanism description (pp. 162-163):
- Two principal components: the Gear Bearing and the DC outrunner drive motor. The Gear Bearing is described as a bearingless, high-reduction planetary system with a rolling surface at the pitch diameter of each gear, to maintain gearset alignment and carry thrust, radial and bending loads.
- Outrunner motor: external-rotor 3-phase DC motor; coils fixed to the grounded stator end bell, magnets on the rotating can. The motor is inscribed within the input stage and behaves as the actuated gear.
- Arrangement: two-stage single-tooth-difference planetary system; the second-stage planets are rigidly attached to the first-stage planets.
- Roller design: rolling surfaces at the gear pitch diameters, in parallel with and synchronized to the gear engagement, giving thrust-bearing function and traction drive. The rollers are offset from the gear action, so the source states that bearing friction adds parasitic torque to the gear action. Axial tension is blocked by abutment of the planet rollers against the teeth of the input and output rings; a similar connection between sun and input-stage planets blocks axial sliding of the sun.
- Symbols for the main configuration (Fig. 4, Fig. 6): N1 first-stage sun teeth, N2 first-stage planet teeth, N3 first-stage ring teeth (ground), N4 second-stage planet teeth, N5 second-stage ring teeth (output). In the force analysis, a, b, d, e are the pitch diameters of the sun, input planets, output planets and output ring (p. 164).

### Key findings

#### Force and torque equilibrium, inrunner/outrunner (p. 164)

Input: first-stage sun torque. Output: second-stage ring torque. First-stage ring fixed. Moments summed about instantaneous center of rotation B. No slip, no frictional losses.

- Eq. (1), p. 164: F . (2b) = f_p2 . (b - d)
- Eq. (2), p. 164: T_out / T_in = 2.b.e / ( a.(b - d) )
- Definitions: F is the input tangential force at the sun/planet mesh from the motor torque, acting on a moment arm 2b. f_p2 is the ring force at the second-stage mesh, acting on moment arm (b - d). T_in is the motor input torque; T_out is the torque at the output ring.
- Stated interpretation: the torque advantage arises from the small difference (b - d) between input-planet and output-planet pitch diameters. If the input-planet pitch diameter exceeds the output-planet pitch diameter, the denominator of Eq. (1) is positive and output rotates in the same direction as input; reverse otherwise (Fig. 5).
- Mode naming: inrunner/outrunner = inner driving sun gear, outer driven ring gear.

#### Kinematics, inrunner/outrunner (pp. 165-167)

Arm = imaginary axis through the pinion axes revolving about the sun. w = angular speed.

- Eq. (3), p. 165: w_Input = w_Input/Arm + w_Arm
- Eq. (4), p. 165: w_2/Arm = -(N1/N2) w_Input/Arm
- Eq. (5), p. 166: w_3 = w_3/Arm + w_Arm = 0 (first-stage ring grounded)
- Eq. (6), p. 166: w_3/Arm = (N2/N3) w_2/Arm
- Eq. (7), p. 166: w_Arm = -w_3/Arm = -(N2/N3) w_2/Arm = (N1/N3) w_Input/Arm
- Eq. (8), p. 166: w_Input = w_Input/Arm + (N1/N3) w_Input/Arm = (1 + N1/N3) w_Input/Arm
- Eq. (9), p. 166: w_2/Arm = w_4/Arm (rigidly coupled pinions)
- Eq. (10), p. 167: w_Output/Arm = (N4/N5) w_4/Arm = (N4/N5) w_2/Arm = -(N1 N4)/(N2 N5) w_Input/Arm
- Eq. (11), p. 167: w_Output = w_Output/Arm + w_Arm = ( -(N1 N4)/(N2 N5) + N1/N3 ) w_Input/Arm
- Eq. (12), p. 167 (ratio, Eq. 8 divided by Eq. 11): w_Input / w_Output = ( 1 + N3/N1 ) / ( 1 - (N3 N4)/(N2 N5) )

Symbols: N1 to N5 = tooth counts of first-stage sun, first-stage planets, first-stage ring, second-stage planets, second-stage ring (Fig. 6, p. 165-166). Eq. (12) is described as giving torque ratio as well as velocity ratio (p. 167).

Constraints (p. 167):
- Eq. (13): N3 = N1 + 2 N2 (first-stage ring teeth equal sun teeth plus twice planet teeth).
- Eq. (14): P = N / D (diametral pitch P in teeth per inch; N teeth; D pitch diameter). Meshing gears share the same diametral pitch and pressure angle.
- Eq. (15): N1/P1 + N2/P1 = N5/P2 - N4/P2 (input and output planets orbit at the same radial distance from the sun; P1 first-stage pitch, P2 second-stage pitch).
- Eqs. (12), (13), (15) reduce the unknowns to three; integer tooth counts add further constraints (p. 167).
- The source states that Eq. (12) can be obtained by substituting Eq. (15) into Eq. (2) (p. 167).

Tooth-count solution (p. 168), R = desired gear ratio:
- Eq. (16): N4/N5 = ( R N1 N2 - 2 N2 (N1 + N2) ) / ( R N1 (N1 + 2 N2) ) = p/q
- Eq. (17): N4 = p / GCF(p, q)
- Eq. (18): N5 = q / GCF(p, q)
- GCF = greatest common factor. Only R, N1, N2 need to be known; for integer R, p and q are integers. No tooth-count set is worked numerically in the chapter.

#### Other configurations (pp. 168-172)

Inrunner/inrunner (Section 6.1, Fig. 7): a sun gear (N6 teeth, "Sun 2") is added to the output stage and becomes the output; second-stage ring (Ring 2) idles; first-stage ring grounded; input is sun 1.
- Eq. (19), p. 168: w_Output/Arm = -(N4/N6) w_4/Arm = -(N4/N6) w_2/Arm = -(N1 N4)/(N2 N6) w_Input/Arm
- Eq. (20), p. 169: w_Output = w_Output/Arm + w_Arm = ( -(N1 N4)/(N2 N6) + N1/N3 ) w_Input/Arm
- Eq. (21), p. 169: w_Input / w_Output = ( 1 + N3/N1 ) / ( 1 + (N3 N4)/(N2 N6) )
- Eq. (22), p. 169: D1/2 + D2/2 = D4/2 + D6/2 (same orbit radius of input and output planets)
- Eq. (23), p. 169: N1/P1 + N2/P1 = N6/P2 + N4/P2

Outrunner/inrunner (Section 6.2, Fig. 8): input is the first-stage ring; first-stage sun grounded; output is the second-stage sun (N6); Ring 2 idle.
- Eq. (24), p. 170: w_Input = w_3 = w_Input/Arm + w_Arm
- Eq. (25), p. 170: w_2/Arm = (N3/N2) w_Input/Arm
- Eq. (26), p. 170: w_1 = w_1/Arm + w_Arm = 0, giving w_arm = -w_1/Arm = (N2/N1) w_2/Arm = (N3/N1) w_Input/Arm
- Eq. (27), p. 170: w_Input = (1 + N3/N1) w_Input/Arm
- Eq. (28), p. 171: w_output/arm = w_6/Arm = -(N4/N6) w_4/Arm = -(N4/N6) w_2/Arm = -(N4 N3)/(N6 N2) w_Input/Arm
- Eq. (29), p. 171: w_output = w_output/arm + w_arm = ( -(N4 N3)/(N6 N2) + N3/N1 ) w_input/Arm
- Eq. (30), p. 171: w_Input / w_Output = ( 1 + N1/N3 ) / ( 1 - (N1 N4)/(N2 N6) )
- Eqs. (22) and (23) are stated to hold for this mode.

Outrunner/outrunner (Section 6.3, Fig. 9): input is the first-stage ring; sun grounded; output is the second-stage ring (N5).
- Eq. (31), p. 172: w_output/arm = w_5/Arm = (N4/N5) w_4/Arm = (N4/N5) w_2/Arm = (N4 N3)/(N5 N2) w_Input/Arm
- Eq. (32), p. 172: w_output = w_output/arm + w_arm = ( (N4 N3)/(N5 N2) + N3/N1 ) w_input/Arm
- Eq. (33), p. 172: w_Input / w_Output = ( 1 + N1/N3 ) / ( 1 + (N1 N4)/(N2 N5) )
- Eq. (15) is stated to hold.

Table 1 (p. 172), configurations of the GBD, gear ratio from tooth counts, constraints, applications:

| Operating mode | Gear ratio | Constraints | Applications (source) |
|---|---|---|---|
| Inrunner/Outrunner | (1 + N3/N1) / (1 - N3N4/(N2N5)) | N1/P1 + N2/P1 = N5/P2 - N4/P2; N3 = N1 + 2N2 | Very high speed reducers; high torque ratio transmission |
| Inrunner/Inrunner | (1 + N3/N1) / (1 + N3N4/(N2N6)) | N1/P1 + N2/P1 = N6/P2 + N4/P2; N3 = N1 + 2N2 | Low speed reducers; speed increasers |
| Outrunner/Outrunner | (1 + N1/N3) / (1 + N1N4/(N2N5)) | N1/P1 + N2/P1 = N5/P2 - N4/P2; N3 = N1 + 2N2 | Low speed reducers; speed increasers |
| Outrunner/Inrunner | (1 + N1/N3) / (1 - N1N4/(N2N6)) | N1/P1 + N2/P1 = N6/P2 + N4/P2; N3 = N1 + 2N2 | Very high speed reducers; high torque ratio transmission |

#### Design procedure, inrunner/outrunner (pp. 173-174)

- 13 parameters define the GBD (Eqs. 12-18; Table 2); only 4 are independent ("floating variables"): desired gear ratio R, input sun teeth N1, input planet teeth N2, input sun diameter D1. The other 9 follow.

Table 2 (p. 173), kinematic relationships:

| Parameter | Symbol | Value |
|---|---|---|
| Gear ratio | R | floating |
| Input sun teeth | N1 | floating |
| Input planet teeth | N2 | floating |
| Input ring teeth | N3 | N1 + 2 N2 |
| Output planet teeth (minimum optimal) | N4 | [R N1 N2 - 2 N2 (N1 + N2)] / GCF[ R N1 N2 - 2 N2 (N1 + N2), R N1 (N1 + 2 N2) ] |
| Output ring teeth (minimum optimal) | N5 | [R N1 (N1 + 2 N2)] / GCF[ same two arguments ] |
| Input sun diameter | D1 | floating |
| Input stage diametral pitch | P1 | N1 / D1 |
| Output stage diametral pitch | P2 | P1 (N5 - N4) / (N1 + N2) |
| Input planet diameter | D2 | N2 / P1 |
| Input gear (ring) diameter | D3 | N3 / P1 |
| Output planet diameter | D4 | N4 / P1 |
| Output gear (ring) diameter | D5 | N5 / P1 |

(Table 2 prints D4 and D5 as N4/P1 and N5/P1; Eq. 15 gives the output stage a pitch P2, so the printed P1 in those two rows is as printed in the source.)

Procedure (p. 174):
1. Select R from the required output torque and motor torque. Source states transmission efficiency generally ranges 85% to 95% depending on gear type and lubrication (no conditions given), and recommends a 10% to 20% larger torque ratio margin to cover friction losses.
2. Choose (N1, N2) by parametric analysis (Excel or MATLAB) over values of N1 and N2 from 19 (minimum teeth to avoid undercut during manufacturing) to 100 (upper limit stated as arbitrary); select the pair whose Eqs. (17)-(18) give the smallest permissible integers N4 and N5.
3. Scale: specify one gear diameter or one diametral pitch; the remaining follow. The outrunner motor diameter is the lower limit for the pitch diameter of the input sun gear (the sun must be larger than the motor rotor).
4. Generate tooth profiles and roller surfaces in SolidWorks, then manufacture and assemble.

Numeric values reported in the chapter: 3% loss per stage (p. 161, nominal, no conditions); 85-95% efficiency (p. 174, general, no conditions); 10-20% torque-ratio margin (p. 174); minimum 19 teeth, search to 100 (p. 174); torque above 100 Nm and about 60 mm diameter (pp. 159, 162, Fig. 2 label). No tooth-count sets, no computed ratios, no efficiency calculations, no planet count, no load-sharing factor, and no measured data appear.

#### Figures

| Fig. | Page | Caption | Values |
|---|---|---|---|
| 1 | 161 | The elementary epicyclic gear train and its kinematic representation | figure not read |
| 2 | 162 | The Gear Bearing Drive (GBD) Concept | figure not read |
| 3 | 163 | A longitudinal cut through the GBD showing the roller bearing concept | figure not read |
| 4 | 164 | Forces and moments acting on the GBD assembly | figure not read |
| 5 | 165 | Forward / Reverse configurations of the GBD | figure not read |
| 6 | 166 | Kinematic representation of the GBD assembly | figure not read |
| 7 | 169 | Inrunner / Inrunner planetary configuration | figure not read |
| 8 | 170 | Outrunner / Inrunner planetary configuration | figure not read |
| 9 | 171 | Outrunner / Outrunner planetary configuration | figure not read |

Tables: Table 1 (p. 172) and Table 2 (p. 173) reproduced above.

### Limitations

- Torque-advantage derivation excludes slip and friction losses (p. 164). Source states future work will investigate rolling-contact effects, advanced lubrication, heat dissipation, and failure analysis (p. 175).
- No experimental data, no efficiency computation for the GBD, no load distribution among planets, no planet-count rule, no assembly condition beyond Eqs. (13), (15), (23), no stress or bearing-capacity analysis.
- The 3% per stage and 85-95% efficiency statements are general remarks without source citation or conditions.
- Observations on the source text: the force-analysis symbols a, b, d, e (diameters) differ from the tooth-count symbols N1 to N5 used afterward; Eq. (12) is checked algebraically against Eqs. (8) and (11) and agrees. Section 6.1 and Table 1 use N6 (second-stage sun) without defining it in the figure-free text; it is defined only in context as the added sun gear. The abstract-level claim that the output ring uses "single tooth difference" is not tied to a numeric tooth difference in any equation.

### Topic mapping

- Planetary gear ratio: Eqs. (3)-(12), (19)-(21), (24)-(33), Table 1.
- Tooth-count constraints and assembly geometry: Eqs. (13)-(18), (22)-(23), Table 2.
- Compound two-stage planetary with rigidly coupled planets: Sections 3-5.
- Rolling-surface (roller ring) bearing integration: Section 3, Figs. 2-3.
- Efficiency: general statements only (pp. 161, 174).
- Load sharing, planet count, floating members, planet tilt: not addressed.
