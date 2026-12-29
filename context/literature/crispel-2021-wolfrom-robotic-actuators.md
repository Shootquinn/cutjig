# Crispel 2021 - Wolfrom-Based Gearbox for Robotic Actuators
## Comprehensive Technical Summary

## Citation

Crispel, S., López García, P., Saerens, E., Varadharajan, A., Verstraten, T., Vanderborght, B., & Lefeber, D. (2021). A novel Wolfrom-based gearbox for robotic actuators. IEEE/ASME Transactions on Mechatronics, 26(4), 1980-1988. https://doi.org/10.1109/TMECH.2021.3079471

Publisher URL: https://doi.org/10.1109/TMECH.2021.3079471

## Metadata

Journal article (design framework plus proof-of-concept prototype) · Vrije Universiteit Brussel, Dept. of Mechanical Engineering (Brussels, Belgium); Vanderborght also affiliated with IMEC; all authors affiliated with Flanders Make · Accepted manuscript (header: "accepted for publication in a future issue", 8 pages; final publication date not stated in the file; journal volume/issue/pages from the supplied citation) · Open-access status: not stated in the file (IEEE copyright line, personal use permitted). Authors Crispel and López García contributed equally.

---

## Abstract

A three-stage compound planetary gear train (C-PGT) based on the Wolfrom topology: the standard 2-stage Wolfrom's first stage (sun-planet-ring) is split into a sun/first-planet stage and a planet/ring stage, giving each of three meshings its own module and geometry. The paper derives fitting conditions, a rolling-power efficiency model, and a sun/ring contact- and bending-stress analysis. A 1:494 prototype (57 mm diameter, 30 mm width, 130 g, estimated 40 N·m repeatable peak torque) was tested at 500 rpm input and 3 N·m output: measured efficiency 21.22 %, model 26.08 %. A comparison table gives rated torque 31 % above a standard Wolfrom of equal size and ratio.

---

### Background and objective

- Robotic actuators (cobots, mobile robots, exoskeletons, prostheses) are weight-driven; harmonic drives (HD) lead on torque density because of low weight (p. 1, Fig. 1 comparison).
- Higher reduction ratios reduce motor weight; high-ratio gearboxes peak near 80 % efficiency but fall below 50 % mean efficiency under robotic cycles at below-nominal torque (p. 1, citing [2]).
- Wolfrom gearbox (U. Wolfrom, 1912) gives very high ratios in a compact form but is limited in efficiency (p. 1).
- Objective: add an extra degree of design freedom so Hertzian and bending tooth loads can be balanced, reducing weight and optimising efficiency; build a prototype with a reduction ratio about 50 % higher than ankle-prosthesis gearboxes (p. 1).

### Methods and scope

Section structure: II design framework (kinematics, fitting conditions, efficiency, load analysis), III implementation, IV experiments, V conclusion.

**Topology (pp. 1-2).** Standard Wolfrom: two stages sharing one carrier. Stage (a): sun S, planet Pa, ring Ra. Stage (b): planet Pb, ring Rb (only one mesh). Ring Ra grounded, S input, Rb output (Fig. 2). Because stage (a) carries two meshes (S-Pa and Pa-Ra) on one planet gear with a shared module, a trade-off between them is unavoidable, causing over-dimensioning of sun or ring and/or lower efficiency (p. 2).
Novel 3-stage Wolfrom: stage (s) holds sun S and first planet Ps; stage (a) holds ring Ra and planet Pa; stage (b) holds ring Rb and planet Pb. Each stage has one mesh, each designed individually. All three planet gears of one compound planet sit on a common carrier C. Constraint Z_Ps = Z_Pa in the 2-stage case (p. 2, Fig. 3).

**Kinematics (p. 2).** Willis equations, one per mesh, Eq. (1):
- (ω_S - ω_C)/(ω_P - ω_C) = -Z_Ps / Z_S
- (ω_P - ω_C)/(ω_Ra - ω_C) = Z_Ra / Z_Pa
- (ω_P - ω_C)/(ω_Rb - ω_C) = Z_Rb / Z_Pb
Symbols: ω_x absolute rotational speed of element x; Z_x tooth count of gear x; ω_P speed of the compound planet (one subscript P in all three lines, as printed). In lines 2 and 3 the planet term is the numerator and the ring term the denominator (page image, p. 2).

Ring Ra grounded (ω_Ra = 0), total ratio, Eq. (2):
i = ω_S / ω_Rb = [1 + (Z_Ra Z_Ps)/(Z_Pa Z_S)] / [1 - (Z_Pb Z_Ra)/(Z_Pa Z_Rb)]

Split into two components, Eq. (3):
- i_0 = ω_S/ω_C = 1 + (Z_Ra Z_Ps)/(Z_Pa Z_S)
- i_w = ω_C/ω_Rb = 1 / [1 - (Z_Pb Z_Ra)/(Z_Pa Z_Rb)]
- i = i_0 · i_w

i_w becomes very high when (Z_Pb Z_Ra)/(Z_Pa Z_Rb) approaches 1. Efficiency is very sensitive to this parameter (p. 2).

**Fitting conditions (pp. 2-3).**
1. Diameter fitting, Eq. (4): the three gearwheels of a compound planet are coaxial:
   r_w,S + r_w,Ps = r_w,Ra - r_w,Pa = r_w,Rb - r_w,Pb. r_w,x = working pitch radius of gear x.
2. Neighbouring (tip-to-tip) condition (Fig. 4 nomenclature). r_x pitch circle of gear x; n_w number of planets in one stage; h_a addendum (equals module m for standard gears); c = m·c* clearance, c* clearance factor.
   - Sun-planet, Eq. (5): (r_S + r_Ps) sin(π/n_w) >= r_Ps + h_a + c, equivalently
     Z_Ps/Z_S <= sin(π/n_w)/(1 - sin(π/n_w)) - 2(1+c*)/[Z_S (1 - sin(π/n_w))].
     The ratio Z_Ps/Z_S rises with sun tooth count but is never larger than 6.46, except with one or two planets in one stage (p. 3).
   - Ring-planet, for x in {a, b}, Eq. (6): (r_Rx - r_Px) sin(π/n_w) >= r_Px + h_a + c, equivalently
     r_Px/r_Rx <= sin(π/n_w)/(1 + sin(π/n_w)) - 2(1+c*)/[Z_r (1 + sin(π/n_w))].
3. Angular fitting. When tooth counts of ring and planet gears of stage (a) differ from those of stage (b), planets need a phase shift. Assuming rolling without slipping, Eq. (7):
   - γ_s,a = (2πk/n_w)(Z_S/Z_Ps - Z_Ra/Z_Pa) + 2π(l_s/Z_Ps + l_a/Z_Pa)
   - γ_s,b = (2πk/n_w)(Z_S/Z_Ps - Z_Rb/Z_Pb) + 2π(l_s/Z_Ps + l_b/Z_Pb)
   γ_s,a, γ_s,b: angles between planet gears of stages (a), (b) and stage (s) (Fig. 5); k: index of the planet; l_s, l_a, l_b: integers (tooth offsets) (p. 3). Planets may have different phase shifts, which raises production cost. For identical planets (γ_s,a = γ_s,b = 0), an extra set of conditions applies [12], Eq. (8):
   - (Z_Ps Z_Ra + Z_Pa Z_S)/n_w = l_1, l_1 integer
   - (Z_Pa Z_Rb - Z_Pb Z_Ra)/n_w = l_2, l_2 integer
   (equation (8) second line as read: Z_Pa Z_Rb - Z_Pb Z_Ra over n_w.)

**Efficiency model (pp. 3-4).** Based on Müller [13] rolling-power method. Each planetary motion splits into a rolling motion (all gears in the carrier frame) and a coupled motion (rigid rotation with the carrier). Eq. (9): ω_x = ω'_x + ω_C (ω'_x rolling speed, ω_C carrier speed). Coupled motion has no relative speed between gears and adds no meshing loss; total meshing loss L is the sum of rolling powers P'_x times generalised loss factors Q_L,x:
- Eq. (10): L = -Σ_x P'_x · Q_L,x (negative sign by convention for losses)
- Eq. (11): Q_L,x = f_L,x if P'_x > 0; Q_L,x = -f_L,x/(1 - f_L,x) if P'_x < 0
- f_L,x is split into a tooth-geometry factor and a friction factor (p. 3, citing [14]).

Rolling powers, Eq. (12): P'_S = T_S ω'_S (S-Pa mesh); P'_Ra = T_Ra ω'_Ra (Pa-Ra mesh); P'_Rb = T_Rb ω'_Rb (Pb-Rb mesh). T = torque on S, Ra, Rb.
Rolling speeds, Eq. (13): ω'_S = ω_S - ω_C = (1 - 1/i_0) ω_S; ω'_Ra = ω_Ra - ω_C = -ω_S/i_0; ω'_Rb = ω_Rb - ω_C = (1/i - 1/i_0) ω_S.
Torque equilibrium and efficiency, Eq. (14): T_Ra + T_Rb + T_S = 0; η_tot = -P_out/P_in = -P_Rb/P_S = -(1/i)(T_Rb/T_S).
Torques, Eq. (15): T_Ra = (i η_tot - 1) T_S; T_Rb = -i η_tot T_S.
Rolling powers, Eq. (16): P'_S = (1 - 1/i_0) P_S; P'_Ra = (1/i_0 - i_w η_tot) P_S; P'_Rb = η_tot (i_w - 1) P_S. P'_Ra and P'_Rb are approximately i_w P_S, a multiple of input power; losses grow rapidly with i_w (p. 4).
Meshing efficiency of a correctly optimised spur or helical pair is typically about 99 % or higher [16]; the two formulations of Eq. (11) are approximately equal except sign, so losses are taken as L_x = -|P'_x| f_L,x. Total loss ratio, Eq. (17):
L/P_S = -|1 - 1/i_0| f_L,S - |1/i_0 - i_w η_tot| f_L,Ra - |η_tot (i_w - 1)| f_L,Rb.
Assumptions for the closed form (p. 4): Z_Rb/Z_Pb < Z_Ra/Z_Pa gives i_w < 0, which by (17) gives higher losses than i_w > 0, so the analysis takes i_w > 0; high ratios are targeted, so i > 1/η_tot and i_w > 1; i_0 > 1 by definition.
Signs of rolling powers, Eq. (18): sign(P'_S) = +sign(P_S); sign(P'_Ra) = -sign(P_S); sign(P'_Rb) = +sign(P_S).
Total efficiency, Eq. (19):
η_tot = 1 + L/P_S = [1 + f_L,Ra/i_0 - f_L,S (1 - 1/i_0)] / [1 + f_L,Ra i_w + f_L,Rb (i_w - 1)].
Fig. 6 plots Eq. (19) with the assumption that internal meshing efficiency is 99 % and that internal meshing losses are half of external ones [13]. Statement in text: efficiency falls rapidly with increasing gear ratio; higher i_0 raises efficiency (p. 4).

**Load analysis (pp. 4-6).** In the 2-stage Wolfrom, planet Pa meshes with both sun and ring and the compromise cannot optimise both for load and efficiency. The module and geometry of the first-stage planet are common to both meshes in the 2-stage design. Dimensioning compares stresses at the sun and ring meshes of stage (a).
- Tangential forces, Eq. (20): F_Ra/F_S = (Z_S/Z_Ra)(i η_tot - 1); F_Rb/F_S = -(Z_S/Z_Rb) i η_tot. Eq. (21): F_Pa,Ra/F_S ≈ -F_Ra/F_S; F_Pa,S/F_S ≈ -1; F_Pb,Rb/F_S ≈ -F_Rb/F_S. Notation F_x,y: force on planet x meshing with central gear y; meshes are assumed near lossless.
- Hertzian contact stress, same for both gears of a pair, Eq. (22): σ_H^2 = Z²·K·|F_n|·(Z_2 ± Z_1)/(m b Z_1 Z_2). Positive sign for external pairs, negative for internal (then Z_2 is the ring tooth count). F_n tangential force; b width; m module.
- Eq. (23): Z² = Z_H² Z_M² Z_ε²; K = K_Hα K_Hβ; Z_H² = 2/sin(2α); Z_M² = E/(π(1 - ν²)); Z_ε² = (4 - ε_α)/3. α pressure angle; E Young's modulus; ν Poisson coefficient; ε_α contact ratio. K_Hα = 1 for spur gears; K_Hβ set to 1.3 (a value stated as correct for most operating conditions, citing [17]).
- Ratio of squared contact stresses (ring to sun), Eq. (24): σ²_H,Ra/σ²_H,S = (Z²_Ra/Z²_S)|F_Ra/F_S| (Z_Ra - Z_Pa)Z_S / [(Z_S + Z_Pa) Z_Ra]. With Z_Ra = Z_S + 2Z_Pa, Eq. (25): σ_H,Ra/σ_H,S = (Z_Ra/Z_S) sqrt(i η_tot - 1)/(1 + 2 Z_Pa/Z_S) ≈ sqrt(i η_tot - 1)/(1 + 2 Z_Pa/Z_S). Z_ε,Ra/Z_ε,S is approximately 1 in practice. i_T ≜ i η_tot is the torque ratio [13].
- Fig. 7 plots Eq. (25) for i_T = 10, 100, 195, 500. Text: the contact-stress ratio falls with increasing tooth ratio; the ring contact stress exceeds the sun contact stress with at least three planets (Z_Pa/Z_S < 6.46) only when |i_T| exceeds |i_T,min| = 195 (p. 5).
- Bending stress, Eq. (26): σ_B = Y K |F_n|/(b m). Eq. (27): Y = Y_F Y_β Y_ε; Y_F = 2.2 + 3.1 e^(-z/14) for external gears and 2.06 for internal gears (z = tooth count); Y_ε = 1/ε_α; Y_β = 1. Scaling factor Q_s = 2T_s/(b m²). Eq. (28), stresses normalised by K Q_s: σ_B,PaS/(K Q_s) = (2.2 + 3.1 e^(-Z_Pa/14))/(Z_s ε_PaS) [Pa at sun meshing]; σ_B,PaRa/(K Q_s) = [(2.2 + 3.1 e^(-Z_Pa/14))/(Z_Ra ε_PaRa)] · (i η_tot - 1) [Pa at ring meshing]; σ_B,S/(K Q_s) = (2.2 + 3.1 e^(-Z_S/14))/(Z_S ε_PaS) [sun]; σ_B,Ra/(K Q_s) = 2.06/(Z_Ra ε_Ra) [ring]. ε_PaS, ε_PaRa, ε_Ra are contact ratios of the named meshes; the first line prints the sun tooth count with lowercase subscript, Z_s (page image, p. 5).
- Conclusions stated on p. 6: (1) ring Ra bending stress is always smaller than that of the planet Pa (because of Y_F); (2) Z_Pa/Z_S > 1 is desirable for efficiency, giving σ_B,S/σ_B,PaS > 1 [as printed], since a ratio below 1 lowers i_0, raises i_w and lowers overall efficiency; (3) with at least three planets in stage one (Z_Pa/Z_S < 6.46), torque ratio i_T > 26, standard gears (no profile shift) and 20 degree pressure angle, σ_B,PaRa/σ_B,S > 1. The highest bending stress then occurs at the planet teeth meshing with the ring (Fig. 8, computed for i η_tot = 26). Stage (b): ring Rb bending stress is always smaller than planet Pb, contact stress is the same, so module and width are set from the planet gear.
- Splitting the first stage lets each mesh's geometry balance bending and contact stress. Radial dimension is smaller because the module is not over-dimensioned to the larger of the two stresses. Table V compares a standard Wolfrom with a prototype of the novel one: for the same size and ratio, rated torque rises 31 % (p. 6).

**Implementation (pp. 6-7).** Ankle-prosthesis reference application. Design guided by an FMEA study [18].
- Floating element: sun or ring gears are typical floating elements in larger planetary gear trains; the carrier can be floating in smaller gearboxes [19][20]. The prototype uses a floating carrier (p. 6).
- Bearings: two bearings only, connecting the central shaft to each ring gearwheel's housing (Fig. 9). The bearing on the Rb side has a slightly larger diameter because ring B is less able than grounded ring A to receive structural support from the device joint. No bearings on the planet sets: planets rotate freely around their pins in direct grease-lubricated contact (as in power tools with sintered, lubricant-filled materials, citing similar journal-bearing conditions) because carrier forces are small (p. 6).
- Materials (p. 6): FEM simulation favoured lightweight housings and carrier. Ring housings split into (i) a rim carrying the teeth (steel permits smaller teeth) and (ii) a plastic housing. Carrier split into (i) aluminium structural frame and (ii) two plastic support discs interference-pressed onto the frame. Sun and first planet stage are not subject to high stress and are plastic.
- Manufacturing (p. 7; budget 750 EUR): 3D-printed polyamide for the two ring housings and the carrier disc support; commercial injection-moulded Duracon acetal gears for the sun and first planet stage; catalog bearings A and B; CNC aluminium carrier frame; CNC C45 steel for planet pins and central shaft; CNC 42CrMo4 gear steel for ring wheels and the second and third planet gearwheels.
- Test speeds and torques were adapted to the lower capacity of the materials and manufacturing means (p. 6).

**Experimental setup (p. 7).** Fig. 10: input motor, input torque sensor, Wolfrom PGT, output torque sensor, load motor plus gearbox. Table II instruments: input motor Maxon EC 387601 (120 W); load motor Maxon DC 454756 (200 W); load gearbox Maxon GP 62A 110506 (139:1); input torque sensor ETH DRBK-2 (2 ± 0.01 N·m); output torque sensor ETH DRBK-50 (50 ± 0.25 N·m); optical encoders Maxon HEDS 5540 (500 counts per turn). EtherCAT/TwinCAT synchronisation.
Experimental efficiency: constant operating condition ω_S = 500 rpm, T_Rb = 3 N·m, five minutes; average instantaneous input and output power ratio.

### Key findings

**Prototype parameters, Table I (p. 7).**

| Characteristic | Symbol | Value |
|---|---|---|
| Gear ratio | i | 1:494 |
| Repeatable peak torque (estimated) | - | 40 N·m |
| Diameter | - | 57 mm |
| Height | - | 34 mm |
| Width | - | 30 mm |
| Weight | - | 130 g |
| Teeth, sun gearwheel | Z_S | 18 |
| Teeth, planet first stage | Z_Ps | 36 |
| Teeth, planet second stage | Z_Pa | 19 |
| Teeth, planet third stage | Z_Pb | 20 |
| Teeth, grounded ring (A) | Z_Ra | 46 |
| Teeth, output ring (B) | Z_Rb | 49 |
| Module, first stage | m_s | 0.5 mm |
| Module, second stage | m_a | 1.01 mm |
| Module, third stage | m_b | 0.94 mm |

Planet count n_w for the prototype is not stated in the text. Fig. 3a (an example 3-stage Wolfrom, not identified as the prototype) shows three compound planets. Fig. 9 is an axial section showing two planet positions and does not give the count. Pressure angle of the prototype not stated.

**Loss-factor inputs, Table III (p. 7).** Meshing efficiencies: η_S (= 1 - f_L,S) = 91.7 %; η_Ra (= 1 - f_L,Ra) = 98.5 %; η_Rb (= 1 - f_L,Rb) = 98.5 %. Friction coefficients: μ_S = 0.46 [22] (DURACON POM catalog); μ_Ra = 0.3 [23]; μ_Rb = 0.3 [23]. η_x and μ_x are efficiency and friction coefficient of the mesh between gear x and its planet gear; loss factors computed analytically from geometry and friction coefficients [21].
Computed theoretical efficiency: η_tot = 26.08 % (p. 7). Optimised meshing efficiencies can reach 99.7 % [24] (p. 7).

**Efficiency result, Table IV (p. 7), condition ω_S = 500 rpm, T_Rb = 3 N·m.**

| Characteristic | Theoretical | Experimental |
|---|---|---|
| Speed ratio i | 494.45 | 494.03 |
| Efficiency η_tot | 26.08 % | 21.22 % |
| Torque ratio abs(i_T) | - | 90.89 |

The source attributes the gap to the model including only meshing losses; bearing and other losses are not modelled (p. 7-8). It states the experimental value confirms the theoretical trend of Section II-C (p. 7).

**Comparison, Table V (p. 8).** Rated torque computed with KISSsoft; HD catalog values from [2]. Table footnotes as printed: "*" experimental data; "**" without housing; "x: T_in = 3 Nm and ω_in = 500 rpm"; "(x): at rated conditions". The text states the comparison condition as output torque 3 N·m and input speed 500 rpm (p. 8).

| Characteristic | Novel Wolfrom | Standard Wolfrom | HD CSD-17-100 | HD CSD-20-160 |
|---|---|---|---|---|
| Speed ratio | 494.45 | 493.87 | 120 | 160 |
| Efficiency [%] | 21.22* | 25.81 | ~32 (80) | ~20 (78) |
| Rated torque [Nm] | 13.1 | 10.5 | 16 | 28 |
| Weight [g] | 130* | - | 100** | 130** |

HD efficiency: ~32 % (CSD-17-100) and ~20 % (CSD-20-160) at the 3 Nm / 500 rpm condition; 80 % and 78 % in brackets at rated conditions, per the footnote. Standard Wolfrom weight is printed as "-". The novel Wolfrom speed ratio 494.45 is the theoretical value of Table IV (experimental 494.03). The speed-ratio entries 120 and 160 are legible as printed; the text names the units CSD 17 (100:1) and CSD 20 (160:1) (p. 8). Text statements: speed ratio tripled; efficiency similar to the HD; weight very similar to the HD without housing (CSD series) (p. 8).

**Stated advantages (p. 8).** Splitting the input stage lets each mesh be optimised individually, compensating for the traditional efficiency limitation. The efficiency model correlates with the prototype's measured efficiency at very high ratio. The kinematic and static analysis identifies the weakest gearing element from the gear ratio and the quotient Z_Pa/Z_S; the designer can dimension all gears for minimum weight and inertia. Higher reduction ratios at the same or better efficiency than state-of-the-art gearboxes are claimed. Wolfrom gearboxes typically show moderately higher backlash than cycloid drives and HDs, reducing positioning accuracy (p. 8). The input stage adds slightly to axial dimension (p. 8).

**Figures (read from page images; plotted values read against the printed axes).**
- Fig. 1 (p. 1): Radar plot comparing Harmonic Drives, Cycloid Drives, Planetary Gearheads (from [7]) and the novel Wolfrom (estimated by the authors). Six axes: Efficiency, Lightweight, Accuracy, Affordability, Robustness, Reduction Ratio. The radial axis has no scale or tick labels; numeric scores are not readable. Relative placement: Planetary Gearheads outermost on Efficiency and Affordability and innermost on Reduction Ratio, Lightweight and Accuracy; Harmonic Drives outermost on Lightweight and Accuracy and innermost on Efficiency, Robustness and Affordability; novel Wolfrom outermost on Reduction Ratio, second on Efficiency, and between the others on the remaining axes; Cycloid Drives, Planetary Gearheads and novel Wolfrom are near the outer ring on Robustness.
- Fig. 2 (p. 2): Stick diagram of the standard 2-stage Wolfrom. Stage (a): sun S, planet Pa, ring Ra; Ra is drawn with a ground hatch. Stage (b): planet Pb, ring Rb; Rb is joined to the output shaft at right. Pa and Pb sit on one planet shaft carried by carrier C. S is on the input shaft. No dimensions.
- Fig. 3 (p. 2): Example 3-stage Wolfrom. (a) Assembled CAD render: three compound planets around a central sun, each with a large white gear (KHK marking) and red and blue gears behind it, inside an orange ring and a purple ring. (b) Exploded view of the same set, the two rings drawn separately. (c) Stick diagram: stage (s) S-Ps, stage (a) Pa-Ra with Ra grounded (hatch), stage (b) Pb-Rb with Rb joined to the output shaft; Ps, Pa, Pb on one planet shaft on carrier C. Tooth counts not readable; no dimensions.
- Fig. 4 (p. 3): Geometry for the tip-to-tip condition: ring pitch radius r_Rx (red arc), sun pitch radius r_S (green arc), two neighbouring planets k = 1 and k = 2 with pitch radius r_Px (blue) and an outer circle offset h_a + c (orange); the half-angle π/n_w is measured at the gear centre between the line to planet k = 1 and the line to the touching point of the two orange circles. No numeric values.
- Fig. 5 (p. 3): Front view of one compound planet: green gear (Ps) in front, grey and orange gears behind. γ_s,a is the angle from a green tooth centreline to a grey tooth; γ_s,b is the angle from the same centreline to an orange tooth; γ_s,b is drawn larger than γ_s,a. No numeric angles.
- Fig. 6 (p. 4): η_tot (0 to 1, dimensionless) versus i_0 (0 to 20), Eq. (19) with 99 % internal meshing efficiency. Readings (η_tot at i_0 = 4 / 8 / 12 / 16 / 20): i = 10: 0.95 / 0.97 / 0.98 / 0.98 / 0.98, curve starts at 0.23 at i_0 near 0; i = 100: 0.67 / 0.79 / 0.85 / 0.88 / 0.90, starts near 0 (start value not readable); i = 500: 0.28 / 0.44 / 0.54 / 0.61 / 0.66, starts at 0.
- Fig. 7 (p. 5): σ_H,Ra/σ_H,S (log axis, 10^-1 to about 2 × 10^1, dimensionless) versus Z_Pa/Z_S (0 to 7; curves end at 6.46), Eq. (25). Readings (ratio at Z_Pa/Z_S = 0 / 1 / 3 / 6.46): i_T = 10: 3.0 / 1.0 / 0.43 / 0.22; i_T = 100: 9.9 / 3.3 / 1.4 / 0.71, crosses 1.0 at Z_Pa/Z_S = 4.5; i_T = 195: 14 / 4.6 / 2.0 / 1.0, reaching 1.0 at the 6.46 end; i_T = 500: 22 / 7.4 / 3.2 / 1.6. A horizontal line marks ratio 1.0.
- Fig. 8 (p. 6): Colour map of σ_B,PaRa/σ_B,S (colour bar ticks 1, 5, 10, 15, 20, 25; top of bar above 25, top value not readable) over Z_S (x, about 15 to 150) and Z_Pa (y, about 15 to 150), for i η_tot = 26. A red line at upper left bounds the excluded region Z_Pa/Z_S > 6.46 (white, from Z_Pa about 90 at the left edge to Z_Pa 150 at Z_S about 23). The ratio rises toward high Z_S and low Z_Pa: values above 25 (red) along Z_Pa below about 20 at Z_S above about 120; values below 5 (dark blue) in the upper-left band next to the 6.46 boundary. The lowest colour on the bar is 1; no region falls below 1. Values at individual points are not readable.
- Fig. 9 (p. 7): Left, axial half-section schematic of the prototype; right, two photographs of the assembled unit. Labelled parts: ring gearwheel A and ring gearwheel B (separate rims), ring housing A (light grey, left) and ring housing B (dark blue, right), bearing A between the central shaft and ring housing A, bearing B between the central shaft and ring housing B (bearing B drawn larger), stepped central shaft (red; small diameter at the left input end, larger diameter at right), sun gearwheel on the shaft, planet gearwheel set (first-stage gear blue-and-black striped, two grey gears for the ring stages), floating carrier (two dark plates on either side of the planet set, yellow pins). No bearing is drawn on the carrier or planets. Photos: grey and white printed housings with mounting lugs, a green carrier disc, the input shaft protruding from one face, a bearing at the centre of the other face. No dimensions.
- Fig. 10 (p. 7): Photograph of the test bench, left to right: input motor, input torque sensor, Wolfrom PGT, output torque sensor, load motor + gearbox, on a common base with uprights. Instrument values are in Table II; no values readable from the photo.

Tables reproduced above: Table I (prototype parameters), Table II (test setup), Table III (efficiency-model inputs), Table IV (experimental data), Table V (comparison).

### Limitations

Stated by the source: model includes meshing losses only (bearing and other losses omitted), which accounts for the gap between 26.08 % and 21.22 % (p. 7-8); prototype built to a 750 EUR budget with plastic parts, so test torque and speed were reduced (p. 6); the prototype lacks tooth profile and lead modifications and profile shift (planned future work, p. 8); Wolfrom backlash is moderately higher than cycloid and HD (p. 8); the input stage adds some axial length (p. 8); the efficiency model assumes i_w > 1, i > 1/η_tot, and a meshing loss proportional to rolling power with 99 % assumed meshing efficiency for Fig. 6; K_Hβ fixed at 1.3 for simplicity (p. 5). Single prototype, single operating point (500 rpm, 3 N·m) for efficiency; no load-sharing measurement, planet-tilt study, or life testing is reported. Future work: more sophisticated prototype with profile and lead modification and profile shift; tests at higher torque and speed; integration in a mobile robot drive-train to assess positioning accuracy, compactness, noise, backdrivability, dynamic behaviour (p. 8).
Observation on the manuscript: the printed speed ratio for the CSD-17-100 column in Table V (120) does not match the "100:1" named in the text and in the column header.

### Topic mapping

- Planetary gear train ratio: Eqs. (1)-(3), Table I (pp. 2, 7).
- Efficiency: Eqs. (9)-(19), Fig. 6, Tables III-V (pp. 3-4, 7-8).
- Load sharing between planets: no load-sharing factor given; planet count enters through the tip-to-tip condition Eqs. (5)-(6) (n_w, Z_Ps/Z_S < 6.46 for three or more planets) and the phase conditions Eqs. (7)-(8) (pp. 3-4). Floating carrier used (p. 6).
- Planet count: n_w in Eqs. (5)-(8); prototype count not stated in text.
- Floating members: floating carrier chosen; floating sun or ring cited as the usual alternative (p. 6).
- Assembly conditions: Eqs. (4)-(8) (pp. 2-3).
- Planet tilt: not addressed.
- Bearings: two shaft-to-housing bearings, no planet bearings, direct grease-lubricated planet-pin contact (p. 6).
- Tooth stress: Eqs. (20)-(28), Figs. 7-8 (pp. 4-6).
- Materials and manufacturing: pp. 6-7.
