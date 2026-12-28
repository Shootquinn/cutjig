# Höhn 2007 - Low Loss Gears
## Comprehensive Technical Summary

## Citation

Höhn, B.-R., Michaelis, K., & Wimmer, A. (2007, June). Low loss gears. *Gear Technology*, pp. 28-35. American Gear Manufacturers Association. https://ik.imagekit.io/agmamedia/gt/issues/0607x/hohn.pdf

Publisher URL: https://ik.imagekit.io/agmamedia/gt/issues/0607x/hohn.pdf

DOI: none printed in the document.

## Metadata

Trade-journal technical article (reprinted with permission of AGMA) · Gear Research Centre FZG, Institute of Machine Elements, Technical University Munich (Höhn, Michaelis); Wimmer now at Weigl Engineering GmbH · June 2007 · Open-access status unconfirmed from the document; the PDF was retrieved from a public URL.

---

## Abstract

Calculation study with supporting test-rig results on load-dependent power loss in cylindrical gear meshes. Eight geometry parameters are varied one at a time around a reference spur gear set, and loss degree, tooth root, pitting and scuffing safety factors and tooth force level are computed. An optimized geometry (low module, low transverse contact ratio, high pressure angle, wide face, high overlap ratio) is derived. Calculated total power loss falls 68.8 % at one operating point. Tests on Type C gears and low-loss gears show loss reductions up to two-thirds.

---

### Background and objective

Gear mesh is named as a main power-loss source in most transmissions (Management Summary, p. 28). High loss raises energy use, temperature, oil ageing, failure risk and cooling demand. Gear design normally targets load capacity or vibration excitation, and those criteria usually work against efficiency. The article shows the influence of gear geometry parameters on efficiency, load capacity and excitation, and derives design instructions for low-loss gears of equal load capacity (p. 28).

Loss structure (p. 28-29): gearbox elements are bearings, gears and seals; auxiliaries (clutches, oil pumps) are usually listed separately. Losses divide into no-load losses (rotating, not transmitting power; from seals or windage and churning) and load-dependent losses (only in elements that carry power; from sliding contact under pressure). Four components are investigated: no-load bearing losses, load-dependent bearing losses, no-load gear losses, load-dependent gear losses.

The planetary gear train is not treated. The article covers cylindrical spur and helical gear pairs only. No planet count, floating member, assembly condition, planet tilt or load-sharing factor appears anywhere in the source.

### Methods and scope

- Software: FVA programs WTplus (bearing and loss), STplus (load capacity per DIN 3990) and RIKOR (flank corrections, load distribution) (p. 28, Refs. 1, 10, 13; Fig. 5, p. 30).
- Gearing model: data taken from an existing gear set of the authors' test gearboxes. Single parameters are modified one at a time; the reference gearing and bearings are in Fig. 1 (p. 29; figure not read). The text states the reference is evaluated for spur gearing (beta = 0 deg) in the Fig. 2 loss composition (p. 28).
- Excitation is evaluated by tooth force level, the dynamic load in the tooth contact without regard to the surrounding system. The article states it causes, but does not equal, real load dynamics, vibration and noise (p. 31).
- Lubricant properties act through the coefficient of friction and are not varied (p. 31).
- Parameter variations are shown with pitting and tooth fracture capacities referred to the reference gearing at 100 % (p. 31).
- Experimental: Type C gear and low-loss gear pairs tested at three load torques and four speeds (Fig. 16, p. 34); unlubricated tests for bulk temperature; coated-gear tests without lubrication (p. 34).
- Not stated in the article: test rig type, test gear material, lubricant for Fig. 16, number of repeat runs, uncertainty.

### Key findings

#### Equations (symbols and definitions as the source gives them)

Eq. 1 (p. 29). Total gearbox power loss as the sum of five terms with indices: Z gears, L bearings, D seals, X auxiliaries; 0 no-load, P load-dependent.
P_V = P_VZ0 + P_VZP + P_VL0 + P_VLP + P_VD + P_VX

Eq. 2 (p. 29). Loss degree, the complement of the degree of efficiency.
zeta = P_V / P_in = 1 - eta
- P_V total power loss (W)
- P_in input power (W)
- eta degree of efficiency
- zeta loss degree

Eq. 3 (p. 29). Coulomb friction.
F_R = mu * F_N
- F_R friction force (N)
- mu coefficient of friction
- F_N normal force (N)

Eq. 4 (p. 29). Load-dependent power loss at a single point of contact.
P_VP = F_R * v_g = mu * F_N * v_g
- P_VP load-dependent power loss (W)
- v_g sliding speed (m/s)

Eq. 5 (p. 29). Mean load-dependent gear loss of a mating pair, integrated over the path of contact.
P_VZP = (1 / p_et) * integral from A to E of P_VZP(x) dx
- p_et transverse base pitch (mm)
- AE path of contact (mm)
- Coefficient of friction, normal load and sliding speed all vary along the path of contact (Fig. 3).

Eq. 6 (p. 30). Mean coefficient of friction, from FVA project No. 166 (Schlenk, Ref. 11).
mu_mZ = 0.048 * ( (F_tb / b) / (v_SigmaC * rho_redC) )^0.2 * eta_oil^(-0.05) * Ra^0.25 * X_L
- mu_mZ mean coefficient of friction
- F_tb circumferential force at base circle (N)
- b face width (shown in the equation; not defined in the text)
- v_SigmaC sum speed at operating pitch circle (m/s)
- rho_redC reduced radius of curvature at pitch point (mm)
- eta_oil dynamic oil viscosity at oil temperature (mPas)
- Ra arithmetic mean roughness (micrometre)
- X_L factor for oil type

Eq. 7 (p. 30). Gear mesh loss with constant friction coefficient and equal load split on mating tooth pairs.
P_VZP = mu_mZ * H_V * P_A
- H_V gear loss factor
- P_A is not defined in the text; Fig. 3 (p. 30, not read) shows the same relation as P_VZP = mu_mZ * H_V * P_A.

Eq. 8 (p. 31). Gear loss factor (Ohlendorf, Ref. 9), dependent on gear geometry only.
H_V = ( (u + 1) * pi ) / ( z_1 * u * cos(beta_b) ) * ( 1 - eps_alpha + eps_1^2 + eps_2^2 )
- u = z_2 / z_1 gear ratio
- z number of teeth (1 pinion, 2 wheel gear)
- beta_b base helix angle (deg)
- eps_alpha = AE / p_et transverse contact ratio
- eps_1 = CE / p_et addendum contact ratio of pinion
- eps_2 = AC / p_et addendum contact ratio of wheel gear
- C pitch point

Local gear loss factor H_VL (p. 31): the integral of the product of sliding speed and the load distribution; its equation appears only in Fig. 4 (p. 30; figure not read). The load distribution comes from RIKOR (Ref. 10). H_VL and H_V differ significantly for high-contact-ratio gears, helical gears and gears with profile corrections (p. 31).

Validity of Eq. 8 (p. 31): usual spur geometries, 1 <= eps_alpha <= 2 and eps_1/2 <= p_et. Extreme gear shapes can give calculated losses that deviate significantly from actual losses. Fig. 3 (p. 30) carries the labels "Valid for 1 <= eps_alpha <= 2, eps_1/2 <= p_et" and "Not proven for helical gears, corrections".

Approximations (p. 30): load along the path of contact set to the total load from torque split equally over the pairs of teeth in contact (Ref. 9); friction coefficient taken as constant along the path of contact. At pitch point C, where sliding is zero, the real friction coefficient drops to zero; the deviation is called negligible in the integral.

No gear ratio equation other than u = z_2/z_1 appears. No efficiency equation other than Eq. 2 and the loss-power relations above appears.

#### Loss composition vs speed (p. 28-29, Fig. 2)

- Operating conditions in Fig. 1: T = 500 Nm, lubricant FVA3A, injection lubrication, oil temperature 60 deg C (printed values are in Fig. 1; figure not read).
- Calculated for the reference gearing with beta = 0 deg (p. 29).
- Gear no-load losses rise progressively with speed; the other three components rise approximately linearly with speed (p. 28).
- Across most of the speed range the main portion is load-dependent gear loss. At very high speed no-load losses prevail, though load-dependent gear losses can remain an important portion (p. 28).
- Bearing losses are a subordinate portion over the whole speed range (p. 28-29).
- Loss degree zeta has a significant minimum between 10 and 20 m/s (p. 29). The source attributes this to the change in friction coefficient from mixed lubrication at low speed to elasto-hydrodynamic friction at high speed. Position of the minimum depends on geometry and operating conditions.
- The text concludes that minimizing loss requires a focus on load-dependent gear losses (p. 29).

#### Influence of gear geometry on load-dependent loss (p. 31-32, Figs. 6-13)

Each parameter is varied alone about the reference. Safety factors for tooth root, pitting, scuffing and the tooth force level are plotted with loss degree, all in percent of reference. Figure data not read.

- Most important parameters: transverse contact ratio (Fig. 6) and module size (Fig. 7) (p. 31).
- Pressure angle (Fig. 8): weaker influence on loss. In the given range, a higher pressure angle has advantageous effects on both power loss and load capacities, and no unfavorable effect on excitation (p. 31).
- Helix angle (Fig. 9): power losses generally increase with helix angle, to a limited extent. A significant overlap contact ratio (eps_beta > 1) is needed for load capacity and noise excitation when the transverse contact ratio is small (p. 31-32).
- Surface roughness (Fig. 10): reduction reduces loss. Below a certain roughness there is no further improvement. Roughness orientation and surface structure can also affect loss to a substantial extent and are not expressed by the roughness value (p. 32).
- Gear ratio (Fig. 11) and face width (Fig. 13): constraints that normally cannot be changed (at constant load per face width) (p. 32).
- Addendum contact ratio (Fig. 12): best split equally between both gears; small deviations have marginal impact (p. 32).

#### Optimization steps (p. 32)

A cyclic loop, not a one-way process. Steps listed:
- corrections for load reduction in areas of contact with high sliding speed
- module reduced to the tooth root fracture limit
- transverse contact ratio reduced to the pitting capacity limit
- tooth root fillet radius as large as possible
- pressure angle increased
- face width increased
- helix angle chosen for adequate overlap contact ratio

#### Optimized gearing from the Fig. 1 reference (p. 33)

Operating point: v_t = 10 m/s, n approx. 2,100 1/min, load torque 500 Nm. Bearing type also changed (ball to taper roller, size d_m 60 mm to 43.5 mm); the article calls the bearing optimization not relevant to the gear comparison.

Changes, reference / optimized:
- module: 4 mm / 2 mm
- transverse pressure angle: 19.1 deg / 41.5 deg
- transverse contact ratio: 1.4 / 0.6
- face width: 40 mm / 80 mm
- overlap contact ratio: 1.18 / 4.73
- tooth root fillet radius: larger (value not given in the text)

Results (calculated, p. 33):
- total power loss reduced by two-thirds (68.8 %); the largest portion of the reduction is in load-dependent gear loss (Fig. 14)
- friction coefficient mu_mz = 0.030 (-32 %)
- local gear loss factor H_VL = 0.045 (-78 %)
- load-dependent gear loss reduction = 1 - (1 - 0.32)(1 - 0.78) = 85 %
- the optimized gear has the same or better load capacity; low transverse contact ratio with high overlap ratio carries the same load; the larger curvature radius from the higher pressure angle supports pitting capacity and lowers the friction coefficient (p. 32-33)

Type C gears vs low-loss gears (Fig. 15, p. 34; table not read). The text states the safety factors of the low-loss gears are at least equal to or higher than those of Type C gears (p. 34).

Experimental (Fig. 16, p. 34; bar values not read in this summary): the text states power-loss savings of up to two-thirds for low-loss gears vs Type C gears. The percentages refer to total power loss, in which the higher bearing losses of low-loss gears (higher pressure angle) are included, so pure load-dependent gear loss savings are larger than the numbers (p. 34).

Thermal and life results (p. 34):
- Unlubricated tests: bulk temperature 105 deg C for conventional gears, 67 deg C for low-loss gears.
- Coated gears tested without lubrication: 15 to 20 times the load cycles of conventional gears before coating damage.
- The authors name some less favorable properties of low-loss gears, including possible effects on design space and excitation level.

#### Conclusions stated by the source (p. 34-35)

- In a gearbox, bearing losses are subordinate to gear losses.
- No-load losses are subordinate to load-dependent losses at usual operating conditions; at part-load or very high speed, no-load losses may exceed load-dependent losses.
- Load-dependent gear losses can be influenced by parameters that act on load distribution along the path of contact or on the friction coefficient.
- Conventional gears can be enhanced, but their loss reduction is limited.
- Basically changed gear geometry, optimizing the interdependencies of all gear parameters, achieves considerable loss reduction.
- Load capacity and noise excitation of unconventional low-loss gears need further investigation.

#### Figure list

All figures: figure not read.
- Fig. 1 (p. 29): Main data of reference gearing model and gear cross section. Figure not read.
- Fig. 2 (p. 29): Power loss composition in the model gearbox vs. pitch line velocity. Figure not read.
- Fig. 3 (p. 30): Tribological conditions along the path of contact. Figure not read.
- Fig. 4 (p. 30): Gear loss factors H_V and H_VL. Figure not read.
- Fig. 5 (p. 30): Calculation methods for different parameters. Figure not read.
- Fig. 6 (p. 31): Influence of transverse contact ratio on power loss and load capacities. Figure not read.
- Fig. 7 (p. 31): Influence of module on power loss and load capacities. Figure not read.
- Fig. 8 (p. 32): Influence of pressure angle on power loss and load capacities. Figure not read.
- Fig. 9 (p. 32): Influence of helix angle on power loss and load capacities. Figure not read.
- Fig. 10 (p. 32): Influence of surface roughness on power loss and load capacities. Figure not read.
- Fig. 11 (p. 33): Influence of gear ratio on power loss and load capacities. Figure not read.
- Fig. 12 (p. 33): Influence of addendum contact ratio on power loss and load capacities. Figure not read.
- Fig. 13 (p. 33): Influence of face width on power loss and load capacities. Figure not read.
- Fig. 14 (p. 34): Comparison of power loss composition of reference and optimized gearing. Figure not read.
- Fig. 15 (p. 34): Gear geometry of Type C gears and corresponding low-loss gears. Figure not read.
- Fig. 16 (p. 34): Experimental results of low-loss gears. Figure not read.

Tooth-count sets, ratios and efficiency values: the text gives no tooth numbers in prose. Tooth counts of the reference gear (Fig. 1), Type C and low-loss gears (Fig. 15) appear only in figures and are not read. The only efficiency-related figures in prose are the loss reductions above (68.8 % total calculated, 85 % load-dependent gear loss calculated, up to two-thirds measured on Fig. 16 data). Measured-test load, speed and lubricant conditions are in Fig. 16 and Fig. 15 labels, not read.

### Limitations

Stated by the source:
- Eq. 8 holds for usual spur geometries (1 <= eps_alpha <= 2); extreme geometries can deviate significantly, and the Fig. 3 label marks helical gears and corrections as not proven (p. 30-31).
- Load along the path of contact and friction coefficient are simplified (p. 30).
- Lubricant influence not investigated (p. 31).
- Surface improvement carries cost, and benefit saturates below a certain roughness (p. 32).
- Low-loss gears may have less favorable properties in design space and excitation level; load capacity and excitation need further investigation (p. 34-35).

Visible in the document, not stated by the authors:
- Test conditions for Figs. 14 and 16 are in the figures only; no uncertainty or repeat count appears.
- Bearing change (type and size) is applied together with the gear change in the optimized case.
- P_A in Eq. 7 and b in Eq. 6 are not defined in the text.

### Topic mapping

- Gear mesh efficiency and loss: Eqs. 1-8, loss composition (Fig. 2), loss factors H_V and H_VL.
- Tooth geometry parameters vs loss: transverse contact ratio, module, pressure angle, helix angle, roughness, face width, gear ratio, addendum contact ratio (Figs. 6-13).
- Optimized low-loss geometry and measured results (Figs. 14-16).
- Not covered: planetary gear trains, planet count, load sharing, floating members, assembly conditions, planet tilt, bearing arrangements beyond type and loss share.


## Figure reads (Opus, 2026-12-28)

Source: SRC-6, Höhn, Michaelis, Wimmer, "Low Loss Gears," *Gear Technology*, June 2007, pp. 28-35 (PDF pages 1-8). Pages rendered at 200 dpi for reading. Page numbers below are PDF page / printed page.

All figures show one external gear pair (pinion z1, wheel z2) or charts. No figure shows a planetary train: no sun, planet, ring or carrier appears in the source.

Chart convention for Figs 6-13: y axis "[%]", 0 to 200, gridlines at 50; every curve is relative to the reference gearing of Fig 1 at 100 %. Five curves in each: Safety Factor Tooth Root (solid blue), Safety Factor Pitting (long-dash blue), Safety Factor Scuffing (dotted blue), Tooth Force Level (solid yellow), Loss Degree (solid black with point markers). All curves meet at 100 % at the reference value of the x parameter.

### Equation 1 (PDF p. 2 / p. 29), boxed, not a figure

P_V = P_VZ0 + P_VZP + P_VL0 + P_VLP + P_VD + P_VX. Index: Z gears, L bearings, D seals, X auxiliaries; 0 no-load, P load dependent.

### Figure 1 (PDF p. 2 / p. 29)

Caption: "Figure 1—Main data of reference gearing model and gear cross section."

Table printed as image, three columns.
- Gears: m (subscript illegible, n or t) = 4 mm; z2 : z1 = 23 : 23; α_n = 20°; α_wt = 19.12°; ε1 : ε2 = 0.7 : 0.7; β_b = 19°; b = 40 mm; a = 91.5 mm; x · m = -0.245.
- Bearings: 4 ball bearings; d = 30 mm; D = 90 mm.
- Operating conditions: T = 500 Nm; p_C = 1180 N/mm²; lubricant FVA3A; type injection; θ_Oil = 60 °C.

Section drawing (lower right): transverse section of the mesh, three teeth of one gear and two of the other, overlaid with dotted circles, dashed circles, a straight solid line crossing the mesh (line of action) and a vertical dash-dot centre line. No line carries a label or dimension. Two external gears; no fixed member, input or output marked.

### Figure 2 (PDF p. 2 / p. 29)

Caption: "Figure 2—Power loss composition in the model gearbox vs. pitch line velocity."

x axis: pitch line velocity [m/s], 0 to 60 (ticks 0, 10, 20, 30, 40, 60). y axis: power loss [kW] / loss degree [%], 0 to 4. Annotation: "load torque T = 500 Nm".

Values READ FROM PLOT, reading error ±0.05 (kW or %):

| Curve | 0 m/s | 10 | 20 | 30 | 40 | 60 |
|---|---|---|---|---|---|---|
| gear, load dependent [kW] (solid blue) | 0.05 | 0.8 | 1.35 | 1.85 | 2.4 | 3.4 |
| gear, no-load [kW] (dotted blue) | 0 | 0.05 | 0.3 | 0.7 | 1.6 | 3.35 |
| bearing, load dependent [kW] (solid yellow) | 0 | 0.15 | 0.3 | 0.45 | 0.55 | 0.8 |
| bearing, no-load [kW] (dashed yellow) | 0 | 0.05 | 0.15 | 0.25 | 0.35 | 0.65 |
| total loss degree [%] (black, markers) | 1.35 (at ~0.5) | 0.9 | 0.9 | 0.97 | 1.03 | 1.22 |

Total loss degree minimum about 0.88 % at about 12 m/s (READ FROM PLOT, ±0.05 %, ±2 m/s). Gear no-load crosses bearing load-dependent at about 20 m/s and gear load-dependent at about 58 m/s (READ FROM PLOT, ±2 m/s).

### Figure 3 (PDF p. 3 / p. 30)

Caption: "Figure 3—Tribological conditions along the path of contact."

Schematic, no numeric axes. x axis in every panel: path of contact with points A, B, C, D, E.
- Left panel "Actual": μ vs x, near constant with a sharp drop to zero at C; F_N vs x, ramp up A to B, constant higher level B to D, ramp down D to E; v_g vs x, straight line, positive at A, zero at C, negative at E. Two vertical green bars at B and D with arrows pointing inward and a green ellipse "power loss reduction".
- Right panel "Calculation": μ constant A to E; F_N stepped, lower A to B, higher B to D, lower D to E; v_g straight line through zero at C.
- Centre: P_VZP(x) = μ_Z(x)·F_N(x)·v_g(x); P_VZP = (1/p_et)∫_A^E P_VZP(x) dx = μ_mZ·H_V·P_A; H_V = (u+1)·π / (z1·u·cosβ_b) · (1 − ε_α + ε1² + ε2²).
- Yellow box: "Valid for 1 ≤ ε_α ≤ 2, ε_1/2 ≤ p_et. Not proven for helical gears, corrections" (as printed).

### Figure 4 (PDF p. 3 / p. 30)

Caption: "Figure 4—Gear loss factors H_V and H_VL."

- Top left: "Load distribution acc. Ohlendorf", F_N vs path A-B-C-D-E: low level A to B, high level B to D, low level D to E. No values.
- Top right: H_V formula as in Fig 3; yellow box H_VL = (1/p_et)∫_A^E [F_N(x)·v_g(x) / (F_N·v_tb)] dx, labelled "modified calculation".
- Bottom: two 3D surface plots, "load distribution for spur gear, no correction" (stepped plateau surface) and "load distribution for helical gear with correction" (ridge-shaped surface with tapered ends).
- Figure not read (bottom 3D plots, numeric content): axis titles and tick labels are illegible at the printed resolution.

### Figure 5 (PDF p. 3 / p. 30)

Caption: "Figure 5—Calculation methods for different parameters."

Block diagram, no data. Three blocks with arrows to calculation tools: Load Capacity → "STplus DIN 3990"; Excitation → "DZP Tooth force level"; Power Loss → "RIKOR & WTplus μ_mZ, H_VL".

### Figure 6 (PDF p. 4 / p. 31)

Caption: "Figure 6—Influence of transverse contact ratio on power loss and load capacities."

x axis: transverse contact ratio ε_α [-], 0 to 2.5. Data span 0.25 to 2.1. Curves meet at 100 % at ε_α ≈ 1.4.

Values READ FROM PLOT, ±5 %:

| Curve | ε_α 0.25 | 0.5 | 1.0 | 1.4 | 1.75 | 2.1 |
|---|---|---|---|---|---|---|
| Loss Degree | 18 | 35 | 74 | 100 | 122 | 145 |
| Safety Factor Tooth Root | 143 | 108 | 92 | 100 | 105 | 100 |
| Safety Factor Pitting | 41 | 55 | 82 | 100 | 110 | 122 |
| Safety Factor Scuffing | 180 | 150 | 102 | 100 | 92 | 78 |
| Tooth Force Level | 113 | 109 | 100 | 100 | 97 | 100 |

Tooth root minimum about 91 % at ε_α ≈ 0.9 (READ FROM PLOT, ±5 %).

### Figure 7 (PDF p. 4 / p. 31)

Caption: "Figure 7—Influence of module on power loss and load capacities."

x axis: normal module m_n [mm], 0 to 6. Data span 0.95 to 4.8 mm. Three vertical dotted lines labelled ε_β = 3, ε_β = 2, ε_β = 1 at m_n ≈ 1.35, 2.1 and 4.25 mm (READ FROM PLOT, ±0.1 mm).

Values READ FROM PLOT, ±5 %:

| Curve | m_n 0.95 | 1.35 | 2.1 | 2.8 | 3.7 | 4.25 | 4.8 |
|---|---|---|---|---|---|---|---|
| Loss Degree | 18 | 36 | 57 | 75 | 100 | 114 | 127 |
| Safety Factor Tooth Root | 23 | 37 | 57 | 75 | 100 | 113 | 124 |
| Safety Factor Pitting | 98 | 99 | 99 | 100 | 100 | 99 | 98 |
| Safety Factor Scuffing | 175 | 160 | 137 | 120 | 100 | 92 | 84 |
| Tooth Force Level | 101 | 97 | 94 | 101 | 100 | 98 | 98 |

### Figure 8 (PDF p. 5 / p. 32)

Caption: "Figure 8—Influence of pressure angle on power loss and load capacities."

x axis: pressure angle α_wt [°], 0 to 30. Data span 13.5° to 27°. Curves meet at 100 % at α_wt ≈ 19°.

Values READ FROM PLOT, ±5 %:

| Curve | 13.5° | 16° | 19° | 24° | 27° |
|---|---|---|---|---|---|
| Loss Degree | 115 | 108 | 100 | 90 | 85 |
| Safety Factor Tooth Root | 90 | 94 | 100 | 109 | 115 |
| Safety Factor Pitting | 85 | 92 | 100 | 109 | 115 |
| Safety Factor Scuffing | 62 | 82 | 100 | 120 | 130 |
| Tooth Force Level | 100 | 100 | 100 | 100 | 100 |

### Figure 9 (PDF p. 5 / p. 32)

Caption: "Figure 9—Influence of helix angle on power loss and load capacities."

x axis: base helix angle β_b [°], 0 to 50. Data span 0° to 40°. Two vertical dotted lines labelled with a filled magenta square glyph: "■ = 1" at β_b ≈ 16.5° and "■ = 2" at β_b ≈ 31° (READ FROM PLOT, ±1°). The symbol before "= 1" and "= 2" is printed as a square; the intended symbol is not printed.

Values READ FROM PLOT, ±5 %:

| Curve | 0° | 10° | 19° | 30° | 40° |
|---|---|---|---|---|---|
| Loss Degree | 78 | 91 | 100 | 110 | 122 |
| Safety Factor Tooth Root | 83 | 88 | 100 | 110 | 107 |
| Safety Factor Pitting | 83 | 89 | 100 | 111 | 127 |
| Safety Factor Scuffing | 111 | 108 | 100 | 100 | 104 |
| Tooth Force Level | 117 | 107 | 100 | 94 | 92 |

### Figure 10 (PDF p. 5 / p. 32)

Caption: "Figure 10—Influence of surface roughness on power loss and load capacities."

x axis: surface roughness Rz [µm], 0 to 30. Data span about 0.1 to 25 µm. Curves meet at 100 % at Rz ≈ 2 µm.

Values READ FROM PLOT, ±5 % (x ±0.3 µm below Rz 2):

| Curve | Rz 0.1 | 1 | 2 | 5 | 10 | 16 | 25 |
|---|---|---|---|---|---|---|---|
| Loss Degree | 57 | 84 | 100 | 126 | 149 | 169 | 187 |
| Safety Factor Tooth Root | 104 | 102 | 100 | 96 | 92 | 89 | 87 |
| Safety Factor Pitting | 123 | 105 | 100 | 93 | 88 | 85 | 82 |
| Safety Factor Scuffing | 133 | 110 | 100 | 88 | 80 | 74 | 67 |
| Tooth Force Level | 100 | 100 | 100 | 100 | 100 | 100 | 100 |

### Figure 11 (PDF p. 6 / p. 33)

Caption: "Figure 11—Influence of gear ratio on power loss and load capacities."

x axis: gear ratio i [-], 0 to 3.5. Data span 0.33 to 3. Annotation: "m_t = 2 mm, m_n = 1,875 mm". Curves meet at 100 % at i = 1.

Values READ FROM PLOT, ±5 %:

| Curve | i 0.33 | 0.5 | 0.7 | 1 | 1.5 | 2 | 3 |
|---|---|---|---|---|---|---|---|
| Loss Degree | 140 | 117 | 104 | 100 | 105 | 117 | 140 |
| Safety Factor Tooth Root | 97 | 99 | 100 | 100 | 100 | 99 | 97 |
| Safety Factor Pitting | 86 | 93 | 98 | 100 | 98 | 93 | 86 |
| Safety Factor Scuffing | 89 | 95 | 98 | 100 | 98 | 95 | 89 |
| Tooth Force Level | 100 | 100 | 100 | 100 | 100 | 100 | 100 |

### Figure 12 (PDF p. 6 / p. 33)

Caption: "Figure 12—Influence of addendum contact ratio on power loss and load capacities."

x axis: addendum contact ratio ε1 : ε2 [-], 0 to 3.5. Data span 0.33 to 3. Curves meet at 100 % at ε1 : ε2 = 1.

Values READ FROM PLOT, ±5 %:

| Curve | 0.33 | 0.5 | 0.75 | 1 | 1.33 | 2.1 | 3 |
|---|---|---|---|---|---|---|---|
| Loss Degree | 120 | 110 | 102 | 100 | 102 | 111 | 121 |
| Safety Factor Tooth Root | 100 | 106 | 103 | 100 | 103 | 106 | 100 |
| Safety Factor Pitting | 100 | 104 | 101 | 100 | 101 | 103 | 100 |
| Safety Factor Scuffing | 62 | 85 | 100 | 100 | 100 | 94 | 87 (at ~2.85) |
| Tooth Force Level | 100 | 100 | 100 | 100 | 100 | 100 | 100 |

### Figure 13 (PDF p. 6 / p. 33)

Caption: "Figure 13—Influence of face width on power loss and load capacities."

x axis: face width b [mm], 0 to 120. Data span 5 to 100 mm. Annotation: "β_b = 0°, F_bt/b = const." Curves meet at 100 % at b = 40 mm.

Values READ FROM PLOT, ±4 %:

| Curve | b 5 | 20 | 40 | 60 | 100 |
|---|---|---|---|---|---|
| Loss Degree | 100 | 100 | 100 | 100 | 100 |
| Safety Factor Tooth Root | 106 | 104 | 100 | 94 | 79 |
| Safety Factor Pitting | 103 | 102 | 100 | 96 | 88 |
| Safety Factor Scuffing | 102 | 101 | 100 | 96 | 88 |
| Tooth Force Level | 87 | 96 | 100 | 102 | 105 |

### Figure 14 (PDF p. 7 / p. 34)

Caption: "Figure 14—Comparison of power loss composition of reference and optimized gearing."

Stacked bar chart. y axis: Power Loss [W], 0 to 1500+ (ticks every 250). Two bars: Reference, Optimized. Annotation: "T1 = 500 Nm, v_t = 10 m/s". Inset section drawings: Reference mesh (coarse teeth, line of action at shallow angle); Optimized mesh (fine, low teeth, line of action at steep angle). No labels or dimensions on the drawings.

Segment boundaries READ FROM PLOT, ±20 W:

| Segment (bottom to top) | Reference [W] | Optimized [W] |
|---|---|---|
| bearing, no-load | 0 to 35 | 0 to 45 |
| bearing, load dependent | 35 to 250 | 45 to 225 |
| gear, no-load (hatched) | 250 to 305 | 225 to 255 |
| gear, load dependent | 305 to 1295 | 255 to 405 |
| Total | 1295 | 405 |

### Figure 15 (PDF p. 7 / p. 34)

Caption: "Figure 15—Gear geometry of Type C gears and corresponding low-loss gears."

Table printed as image.

| Parameter | Type C | Low Loss |
|---|---|---|
| m_n | 4.5 mm | 1.75 mm |
| z2 : z1 | 16 : 24 | 40 : 60 |
| α_n | 20° | 40° |
| α_wt | 22.4° | 41.6° |
| ε1 : ε2 | 0.72 : 0.71 | 0.29 : 0.26 |
| β_b | 0° | 15° |
| b | 14 mm | 20 mm |
| ρ_a0* | 0.25 | 0.5 |
| a | 91.5 mm | 91.5 mm |
| Ra | 0.17 µm | 0.38 µm |
| S_F | 0.81 / 0.87 | 0.89 / 0.89 |
| S_H | 1.79 / 1.86 | 1.86 / 1.82 |
| S_B | 1.14 | 11.72 |

Box at lower left: "DIN 3990, KS9, v_t = 8.3 m/s, FVA3A" (conditions for S_F, S_H, S_B).

### Figure 16 (PDF p. 7 / p. 34)

Caption: "Figure 16—Experimental results of low-loss gears."

Stacked bar chart, paired bars (left Type C, right Low Loss). y axis: torque loss [Nm], 0 to 8. x axis: rotational speed [m/s], 0.5, 2, 8.3, 20 in each of three groups: KS5 T1 = 94 Nm; KS7 T1 = 188 Nm; KS9 T1 = 302 Nm. Segments: no-load gear and bearing losses (yellow, bottom), load dependent bearing losses (blue), load dependent gear losses (black, top). Printed percentage reductions in red ovals.

Bar totals READ FROM PLOT, ±0.1 Nm; percentages as printed:

| Group | v [m/s] | Type C [Nm] | Low Loss [Nm] | Printed reduction |
|---|---|---|---|---|
| KS5, 94 Nm | 0.5 | 1.9 | 0.55 | -74 % |
| KS5 | 2 | 1.65 | 0.45 | -73 % |
| KS5 | 8.3 | 1.7 | 0.8 | -52 % |
| KS5 | 20 | 2.05 | 1.4 | -32 % |
| KS7, 188 Nm | 0.5 | 4.2 | 1.35 | -68 % |
| KS7 | 2 | 3.6 | 1.1 | -70 % |
| KS7 | 8.3 | 3.3 | 1.5 | -54 % |
| KS7 | 20 | 3.3 | 2.0 | -40 % |
| KS9, 302 Nm | 0.5 | 6.9 | 2.4 | -65 % |
| KS9 | 2 | 5.9 | 1.95 | -67 % |
| KS9 | 8.3 | 5.1 | 2.2 | -57 % |
| KS9 | 20 | 4.85 | 2.8 | -42 % |

No-load segment height, both gear types, READ FROM PLOT ±0.1 Nm: about 0.3 Nm at 0.5 m/s, 0.25 at 2, 0.45 at 8.3, 1.0 at 20, in all three groups. Load-dependent bearing segment: 0.1 to 0.2 Nm in KS5, 0.25 to 0.35 Nm in KS7, 0.35 to 0.5 Nm in KS9, Low Loss slightly taller than Type C in each pair (READ FROM PLOT, ±0.1 Nm).
