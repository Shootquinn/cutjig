# Karaivanov 2023 - Torque Method Investigation of Wolfrom Gear Trains
## Comprehensive Technical Summary

## Citation

Karaivanov, D., Bekzhanov, S., & Saktaganov, B. (2023). Torque method investigation of Wolfrom gear trains. *Engineering Review*, pp. 126-137 (printed page range; volume and issue unconfirmed from the document). https://doi.org/10.30765/er.2099

Publisher URL: https://hrcak.srce.hr/file/434707

## Metadata

Analytical journal article (derivation plus one numerical example) · Authors' affiliations: University of Chemical Technology and Metallurgy, Sofia, Bulgaria (Karaivanov); Korkyt Ata Kyzylorda University, Kyzylorda, Kazakhstan (Bekzhanov, Saktaganov) · Received 21.02.2023, revised 02.05.2023, accepted 02.05.2023 · Open access: not stated in the document (retrieved from the open repository URL above) · 12 PDF pages (printed pp. 126-137), read in full.

---

## Abstract

Derives the speed ratio and efficiency of the Wolfrom three-shaft planetary gear train (PGT) by the torque method (lever analogy). The train is treated as a compound two-carrier PGT: an AI (negative, high-efficiency) train combined with an II (positive, low-efficiency) train. Gives closed-form ratio (Eq. 8a) and efficiency (Eq. 18) expressions in the component torque ratios, mesh-loss equations (Eq. 11-14, 19-21), and one worked one-rim-planet example (z1=18, z2=22, z3=60, z4=63; ratio 90.933, computed efficiency 0.70). All efficiency values are computed. No measurements.

---

### Background and objective

- PGTs are classed as simple (single carrier) or compound (multi-carrier). The most common simple type has one external mesh, one internal mesh and one-rim planets, designated AI (Tkachenko notation) or 2K-H (Kudryavtsev notation) (p. 126).
- The AI train has three external shafts. Torque ratio t = T3/T1 = z3/z1, equal to the ratio of forces on a lever (Fig. 1c). Two torques are unidirectional (T1, T3), the third (TH) is opposite and equals their sum (p. 126).
- Maximum speed ratio of the AI train with fixed ring gear: i1H(3) = i0 + 1. With three planets (the most common configuration, stated as due to good load sharing between planets) the maximum obtainable ratio is 13. A larger ratio needs a compound PGT (p. 126).
- Reduced PGTs merge two carriers into one carrier. Wolfrom and Ravigneaux trains are the most common (p. 127).
- The Wolfrom train is used where its low efficiency is not a problem: low-power transmissions in robotics, non-continuous operation (example given: travel mechanism of handling machines) (p. 127).
- Wolfrom PGT arrangement (p. 127): three central gears, one external (1) and two internal (3 and 4), in mesh with planets 2. Planets have two rims (Fig. 2a) or one rim (Fig. 2b). The carrier has no external shaft; its only purpose is to carry the planets. Arrangements without a carrier exist, with the central gears holding the planets. One-rim planets are easier to machine and make the PGT more compact, but each planet then meshes with three gears, the most complex meshing case in PGTs. Known as 3K in Russian-nomenclature countries.
- Objective: a simple way to find ratio and efficiency of Wolfrom PGTs by the torque method (p. 127).

### Methods and scope

Scope: Wolfrom PGT in the usual reducer mode: input sun gear 1, output ring gear 4, fixed ring gear 3 (p. 128). Both planet types.

Decomposition (p. 128, Figs 3 and 4): the Wolfrom PGT is a compound PGT of component I (AI-PGT, negative, high efficiency, average ratio) and component II (II-PGT for two-rim planets, overlined-II PGT for one-rim planets; positive, high ratio, acceptable to low efficiency).

Index convention (p. 128): first index is the input shaft, second the output shaft, the index in brackets the fixed shaft. i14(3): input sun 1, output ring 4, fixed ring 3. z1, z3, z4 are tooth counts of the central gears; z2 and z'2 are tooth counts of the two rims of a two-rim planet (z2 only for a one-rim planet). A three-shaft PGT has six operating modes with F=1 (three reducer, three multiplier) and six with F=2 (summation or division differential) (p. 128).

Torque method claimed advantages over Willis and Kutzbach methods (p. 129): applies to internal power flows and loads on individual elements as well as speed ratio; combines analytical precision with graphic clarity; allows a check by summation of external torques.

Procedure (p. 130): set the smaller difference torque of component I to +1 (T1 = +1) and compute all other torques step by step in the numbered order of Fig. 6; check with Eq. 7. Real torques follow the same sequence with basic efficiencies of components I and II and the direction of relative (rolling) power (Fig. 7, p. 132).

Equations (source symbols; source equation number; page):

- Eq. (1), p. 129: t = T_Dmax / T_Dmin > 1. T_Dmin is the smaller difference (unidirectional) external ideal torque (without losses); for AI-PGT it is T1. T_Dmax is the larger difference ideal torque; for AI-PGT it is T3.
- Eq. (2), p. 129: t_I = T3/T1 = z3/z1 (first component).
- Eq. (3), p. 129, II-PGT (two-rim planets): t_II = T3/TH = 1/(i0 - 1) = 1 / ( (z2/z3)(z4/z'2) - 1 ).
- Eq. (4), p. 129, overlined-II PGT (one-rim planets): t_II = T1/TH = 1/(i0 - 1) = 1 / ( z4/z3 - 1 ).
- Eq. (5), p. 130, II-PGT: TH = T_Dmin < T3 = T_Dmax < |T1| = |TΣ|; 1 < t < |-(t+1)|.
- Eq. (6), p. 130, overlined-II PGT: TH = T_Dmin < T1 = T_Dmax < |T3| = |TΣ|; same bounds.
- Eq. (7), p. 130, check: ΣTi = TA + TB + TC = 1 - 1 - t_I - t_II - t_I·t_II + t_I + t_II + t_I·t_II = 0. TC = T3 is the reactive torque of the fixed ring gear 3.
- Ideal torques, Fig. 6, p. 130: TA = T1 = +1; T3I = +t; TH I = -(1 + t_I); TH II = +(1 + t_I); T3II = +(1 + t_I)·t_II; TB = T4 = -(1 + t_I)(1 + t_II) = -(1 + t_I + t_II + t_I·t_II); TC = T3 = t_I + t_II + t_I·t_II.
- Eq. (8), p. 131: i_k = -TB/TA (transmission ratio from ideal external torques; TA input, TB output).
- Eq. (8a), p. 131: i_k = -TB/TA = (1 + t_I + t_II + t_I·t_II). The text notes this is a high value, especially when component II is the overlined-II PGT with t_II by Eq. (4).
- Ratio formula in Fig. 3, p. 128 (two-rim planets): i14(3) = (1 + z3/z1) · 1 / ( 1 - (z'2/z4)(z3/z2) ). Component ratios: i1H(3) = 1 + z3/z1; iH4(3) = 1 / ( 1 - (z'2/z4)(z3/z2) ).
- Ratio formula in Fig. 4, p. 128 (one-rim planets): i14(3) = (1 + z3/z1) · 1 / (1 - z3/z4). Component ratios: i1H(3) = 1 + z3/z1; iH4(3) = 1 / (1 - z3/z4).
- Eq. (9), p. 131: i_T = T'B / T'A. Torque transformation from real torques (primes denote torques including losses).
- Eq. (10), p. 131: η = -i_T / i_k = ( T'B/T'A ) / ( TB/TA ) with sign as printed.
- Eq. (11), p. 131 (mesh loss factor, AI-PGT, for optimization): ψz = 0.15 (1/z1 + 1/z2) + 0.2 (1/z2 - 1/z3).
- Eq. (12), p. 131: ψ0 = 1.15 ψz to 1.30 ψz. The text states the basic loss factor ψ0 is 15 to 30 percent larger than the mesh loss factor ψz because of bearings, seals, oil churning and similar losses (p. 132).
- Eq. (13), p. 131: η0 = 1 - ψ0.
- Design-calculation value, p. 131: η0 = 0.97 for AI-PGT. In AI-PGT the loss factor is a few percent and changes in tooth numbers do not strongly affect η0; the reverse holds for the II-PGT (p. 132).
- Eq. (14), p. 132 (overlined-II PGT, for the simplified mesh loss factor): ψz = +0.2 ( 2/z2 - 1/z3 - 1/z4 ).
- Eq. (15), p. 132: T'outp = η0 · Toutp (real output torque from known real input torque, simple PGT).
- Eq. (16), p. 132: T'inp = (1/η0) · Tinp (real input torque from known real output torque).
- Real torques, Fig. 7, p. 132: T3I = +t_I; TH I = -(1 + η0I·t_I); TH II = +(1 + η0I·t_I); T3II = +(1 + η0I·t_I)·η0II·t_II; TB = T4 = -(1 + η0I·t_I)(1 + η0II·t_II) = -(1 + η0I·t_I + η0II·t_II + η0I·η0II·t_I·t_II); TC = T3 = η0I·t_I + η0II·t_II + η0I·η0II·t_I·t_II. Relative (rolling) power directions for both component PGTs are shown by dotted lines (F = 1 degree of freedom).
- Eq. (17), p. 132: i_T = T'B/T'A = -(1 + η0I·t_I + η0II·t_II + η0I·η0II·t_I·t_II).
- Eq. (18), p. 132, Wolfrom efficiency: η = -i_T/i_k = (1 + η0I·t_I + η0II·t_II + η0I·η0II·t_I·t_II) / (1 + t_I + t_II + t_I·t_II).
- Eqs. (19)-(21), p. 133, mesh loss factors for detailed optimization, external mesh 1-2 and internal meshes 2-3 and 2-4:
  - ψz12(H) = μz (π/z1)((u12 + 1)/u12)(1 - εα12 + εα1² + εα2(1)²)
  - ψz23(H) = μz (π/z2)((u23 - 1)/u23)(1 - εα23 + εα2(3)² + εα3²)
  - ψz24(H) = μz (π/z2)((u24 - 1)/u24)(1 - εα24 + εα2(4)² + εα4²)
  - Symbols (p. 133): μz meshing friction coefficient; z1, z2 tooth numbers; εα12 = εα1 + εα2(1), εα23 = εα2(3) + εα3 and (as printed) εα23 = εα2(3) + εα3 for the third (the source repeats the subscript 23 where 24 is intended); εα2(1), εα1: transverse contact ratios in front of and beyond the pitch point, external mesh; εα3, εα2(3): the same for the internal mesh; u12 = z2/z1 > 1, u23 = z3/z2 > 1, u24 = z4/z2 > 1.

Optimization framework (p. 133): inputs are number of planets k, sun teeth z1, desired ratio i_k, module m, range x2min to x2max of the planet modification coefficient, and coefficient Kaw of deviation of the center distance from the reference center distance. Calculation has three stages: tooth numbers of planets and ring gears, interference check, contact ratios (εα12, εα23, εα24). The paper states that existing kinematic-optimization software for Wolfrom PGTs could be extended with the efficiency check of Eq. (18).

### Key findings

Worked example (p. 134-135): one-rim-planet Wolfrom PGT for the travel mechanism of an electrical hoist (Fig. 2b arrangement).

Inputs (p. 134): module m = 1.25 mm; center distance aw = 30.30 mm; z1 = 18, z2 = 22, z3 = 60, z4 = 63. Planet count not stated in the example.

Kinematics (computed):
- t_I = 3.333 (Eq. 2), t_II = 20 (Eq. 4).
- TA = +1; TB = -(1 + t_I + t_II + t_I·t_II) = -(1 + 3.333 + 20 + 3.333·20) printed as -90.933; TC = +89.933. Check by Eq. (7): 1 - 90.933 + 89.933 = 0.
- Kinematic ratio i_k = 90.933 by Eq. (8). Cross-check by the Fig. 4 formula: i14(3) = (1 + 60/18)·1/(1 - 60/63) = 4.333·21 = 90.933 as printed.
- Arithmetic as printed: 3.333·20 = 66.66, so 1 + 3.333 + 20 + 66.66 = 90.993; the source prints 90.933. The exact fractions (1 + 10/3)(1 + 20) give 91.000. The efficiency result is unchanged to the printed precision.

Efficiency (computed, loss assumption: mesh-loss equations 11-14, 12 and 13 with the factor 1.20 for component I and 1.30 for component II; no stated load or speed):
- Component I: ψzI = 0.15(1/18 + 1/22) + 0.2(1/22 - 1/60) = 0.02091; ψ0I = 1.20·ψz = 0.0251; η0I = 1 - 0.0251 = 0.9749, rounded to 0.97 (p. 134).
- Component II (simplified Eq. 14): ψzII = 0.2(2/22 - 1/60 - 1/63) = 0.0117; ψ0II = 1.30·ψzII = 0.0152; η*0II = η34(H) = 1 - 0.0152 = 0.9848, rounded to 0.98 (p. 134-135).
- Basic efficiency with fixed gear 4 (used for the real torques): η0II = ηH4(3) = (z4/z3 - 1) / (z4/z3 - η*0II) = (63/60 - 1)/(63/60 - 0.98) = 0.7143, rounded to 0.71 (p. 135).
- Torque transformation, Eq. (17): i_T = -(1 + 0.97·3.333 + 0.71·20 + 0.97·0.71·3.333·20) = -64.3417 (p. 135).
- Wolfrom efficiency, Eq. (10): η = 64.3417 / 90.933 = 0.7076, rounded to 0.70 (p. 135).
- Cross-checks reported (p. 135): classical method with Eqs. (19)-(21) gives η = 0.709. The value from a commonly used diagram in ref. [1] (Arnaudov and Karaivanov, 2019) is stated as similar. Values for μz and contact ratios in the classical calculation are not given.

Other stated values:
- Basic efficiency design value for AI-PGT: η0 = 0.97 (p. 131).
- Maximum AI-PGT speed ratio with three planets: 13 (p. 126).
- The Wolfrom train is described as having low efficiency (p. 127). No numeric range of Wolfrom efficiency is stated besides the example.

Load sharing, floating members, assembly conditions, planet tilt, bearings: not treated. Planet count appears only on p. 126 (three planets, the most common configuration, for good load sharing in a simple AI-PGT) and as the input variable k on p. 133. Bearing losses appear only inside the ψ0 vs ψz factor (p. 132). Assembly conditions and planet meshing parameter selection are referred to other works ([17], [18], [19]) without content.

Figures (all "figure not read"):
- Figure 1, p. 127: "Simple AI-PGT with its external torques (a), symbol of Wolf-Arnaudov (b) and a lever analogy (c). 1 - sun gear, 2 - planets, 3 - ring gear, H - carrier." Figure not read. The legend equations printed with it give η0 = η13(H) ≈ η31(H) = 1; t = T3/T1 = F3/F1 > +1; T1 < T3 < |TH|; T1:T3:TH = +1 : +t : -(1+t); ΣTi = 0.
- Figure 2, p. 128: "Wolfrom PGT with two-rim planets (a) and one-rim planets (b)." Figure not read.
- Figure 3, p. 128: "Wolfrom PGT with two-rim planets as a compound PGT." Figure not read. Printed ratio formulas listed above under Equations.
- Figure 4, p. 128: "Wolfrom PGT with one-rim planets as a compound PGT." Figure not read. Printed ratio formulas listed above.
- Figure 5, p. 130: "Structural scheme of Wolfrom PGT as compound one." Figure not read.
- Figure 6, p. 130: "Ideal torques determination in Wolfrom PGT by torque method." Figure not read. Printed torque expressions listed above.
- Figure 7, p. 132: "Determination of real torques in Wolfrom PGT by torque method." Figure not read. Printed torque expressions listed above.

### Limitations

Limitations stated or evident in the text:
- Efficiency is computed from empirical mesh-loss formulas (refs [1], [22], [23], [24]); no measurement or test is reported.
- The loss model (Eqs. 11-14) is given for design and optimization use; it covers mesh losses scaled by a 1.15 to 1.30 factor for bearings, seals and churning. The example's loss factors are tied to a specific tooth set and carry no stated load or speed.
- Two-rim planet arrangements are decomposed in Eq. (3) and Fig. 3 but the example is worked for the one-rim arrangement only.
- Eq. (19)-(21) are listed without friction coefficient or contact-ratio values used in the example.
- Arithmetic discrepancy in the example (90.933 printed against 90.993 from the printed intermediate terms) and a subscript repeat in the contact-ratio definitions (p. 133).
- The paper states the torque method is limited to the efficiency and ratio analysis shown; it does not treat load distribution among planets, assembly conditions, tooth-geometry optimization, or manufacturing tolerances.

### Topic mapping

Planetary gear train ratio (Willis versus torque method; Wolfrom ratio formulas for one-rim and two-rim planets, Eq. 2-4, 8a, Figs 3-4) · Efficiency (basic efficiency, mesh loss factors, Eq. 9-21; computed example 0.70, classical check 0.709) · Planet count (three planets, ratio 13 for the simple AI train, p. 126) · Wolfrom applications (robotics, non-continuous operation, hoist travel drive) · One-rim versus two-rim planets (machining, compactness, meshing complexity, p. 127) · Carrierless Wolfrom arrangement (named, p. 127; reference only).


## Figure reads (Opus, 2026-12-28)

Source: SRC-4, Karaivanov, Bekzhanov & Saktaganov, "Torque method investigation of Wolfrom gear trains", *Engineering Review*, DOI 10.30765/er.2099 (2023). File `context/literature/pdfs/karaivanov-2023-torque-method-wolfrom.pdf`, 12 PDF pages (journal pp. 126-137). All 12 pages opened as images.

The source has 7 figures (Figs 1-7). All are schematic drawings or torque diagrams. The source has no charts (no plotted curves, no axes), no load-sharing or tilt plots, and no tables printed as images. The numerical example (journal pp. 134-135) is typeset text and equations; values from it are listed under "Numerical example values" below because Figs 4 and 7 use them.

Page notation: PDF page / journal page.

### Figure 1 (PDF p. 2 / journal p. 127)

Caption as printed: "Figure 1. Simple AI-PGT with its external torques (a), symbol of Wolf-Arnaudov (b) and a lever analogy (c) 1 – sun gear, 2 – planets, 3 – ring gear, H – carrier." ("AI" printed with an overbar.)

- (a) Half-section drawing of a simple planetary gear train. Members: 1 sun gear (external teeth), 2 planets (single rim), 3 ring gear (internal teeth), H carrier. Planets are on carrier pins (carrier H drawn as a bracket that carries the planet shaft). Three external shafts: sun shaft with torque T1, ring shaft with torque T3, carrier shaft with torque TH. Arrows show T1 and T3 in one direction, TH opposite. No member is drawn as fixed. No dimensions or tooth counts.
- (b) Wolf-Arnaudov symbol: circle labelled t and η0, three shafts: T1 thin line, T3 thick line, TH double line.
- (c) Lever analogy: lever with downward force FH at the intermediate point, F3 at the left end (upward arrow), F1 at the right end; lever arm lengths 1 (F3 to FH) and t (FH to F1).
- Equations printed under the figure: η0 = η13(H) ≈ η31(H) = 1; t = T3/T1 = F3/F1 > +1; T1 < T3 < |TH|; T1 : T3 : TH = +1 : +t : −(1+t); ΣTi = T1 + T3 + TH = 0 (same set written for forces F).

### Figure 2 (PDF p. 3 / journal p. 128)

Caption as printed: "Figure 2. Wolfrom PGT with two-rim planets (a) and one-rim planets (b)."

- (a) Half-section drawing. Members: 1 sun gear on the input shaft (power arrow PA, left); 2 planet first rim, meshing sun 1 and ring 3; 2′ planet second rim, meshing ring 4; 3 ring gear, fixed (hatched to the housing at left); 4 ring gear, output (power arrow PB, right); H carrier. Planets on carrier pins. The carrier H has no external shaft (text p. 127: "The planet carrier has no external shaft and its only purpose is to carry the planets."). No dimensions or tooth counts.
- (b) Half-section drawing, same layout with a single-rim planet 2 that meshes sun 1, ring 3 and ring 4. Ring 3 fixed, sun 1 input (PA), ring 4 output (PB), carrier H with no external shaft. No dimensions or tooth counts.
- Text p. 127 states some arrangements have no carrier and the central gears hold the planets (refs [1], [16]); no such arrangement is drawn.
- Text p. 128 states the usual operation is as a reducer, "input through sun gear 2, output through ring gear 4, and fixed ring gear 3". The figure labels the sun as 1; "sun gear 2" in the text is a typo in the source.

### Figure 3 (PDF p. 3 / journal p. 128)

Caption as printed: "Figure 3. Wolfrom PGT with two-rim planets as a compound PGT."

- Left: the Fig. 2a train (members 1, 2, 2′, 3, 4, H; ring 3 fixed; PA input on sun 1, PB output on ring 4). Drawn equal to the sum of two simple trains.
- Middle: component train 1 = sun 1, planet 2, ring 3 fixed, output on carrier.
- Right: component train 2 = carrier input, planet 2/2′ two-rim, ring 3 fixed, ring 4 output.
- Ratio equations printed under the drawings:
  - i14(3) = (1 + z3/z1) · 1 / (1 − (z2′/z4)·(z3/z2))
  - i1H(3) = 1 + z3/z1
  - iH4(3) = 1 / (1 − (z2′/z4)·(z3/z2))
- Index convention (text p. 128): first index input shaft, second index output shaft, index in brackets fixed shaft.

### Figure 4 (PDF p. 3 / journal p. 128)

Caption as printed: "Figure 4. Wolfrom PGT with one-rim planets as a compound PGT."

- Left: the Fig. 2b train (members 1, 2, 3, 4, H; ring 3 fixed; PA on sun 1, PB on ring 4). Drawn equal to the sum of two simple trains.
- Middle: component train with sun 1, planet 2, ring 3I fixed, carrier HI.
- Right: component train with carrier HII, ring 3II fixed, ring 4 output.
- Ratio equations printed under the drawings:
  - i14(3) = (1 + z3/z1) · 1 / (1 − z3/z4)
  - i1H(3) = 1 + z3/z1
  - iH4(3) = 1 / (1 − z3/z4)

### Figure 5 (PDF p. 5 / journal p. 130)

Caption as printed: "Figure 5. Structural scheme of Wolfrom PGT as compound one."

- Two Wolf-Arnaudov circles, tI (left) and tII (right). Input shaft 1 with PA on the left circle (thin line). Output shaft 4 with PB on the right circle. Shafts 3I and 3II (thick lines) join at a fixed ground symbol at the top: ring 3 is fixed and acts as a compound external shaft with reactive torque TC (text p. 130). Carriers HI and HII (double lines) are joined below as an internal coupled shaft with no external connection.
- No tooth counts or values.

### Figure 6 (PDF p. 5 / journal p. 130)

Caption as printed: "Figure 6. Ideal torques determination in Wolfrom PGT by torque method."

- Same structural scheme as Fig. 5, with ideal torques and a calculation order in numbered circles:
  1. TA = T1 = +1 (input sun)
  2. T3I = +t
  3. THI = −(1 + tI)
  4. THII = +(1 + tI)
  5. T3II = +(1 + tI)·tII
  6. TB = T4 = −(1 + tI)(1 + tII) = −(1 + tI + tII + tI·tII)
  7. TC = T3 = tI + tII + tI·tII
- Check printed in Eq. (7): ΣTi = TA + TB + TC = 0. Ratio from Eq. (8a): ik = −TB/TA = 1 + tI + tII + tI·tII.

### Figure 7 (PDF p. 7 / journal p. 132)

Caption as printed: "Figure 7. Determination of real torques in Wolfrom PGT by torque method."

- Same scheme as Fig. 6 with basic efficiencies η0I (left circle) and η0II (right circle). Relative (rolling) power directions PrelI and PrelII shown as green dotted arrows; power flow shown as a red arrow from input PA through the left circle, the coupled carriers, and the right circle to output PB.
- Real torques in numbered circles:
  1. TA = T1 = +1
  2. T3I = +t
  3. THI = −(1 + η0I·tI)
  4. THII = +(1 + η0I·tI)
  5. T3II = +(1 + η0I·tI)·η0II·tII
  6. TB = T4 = −(1 + η0I·tI)(1 + η0II·tII) = −(1 + η0I·tI + η0II·tII + η0I·η0II·tI·tII)
  7. TC = T3 = η0I·tI + η0II·tII + η0I·η0II·tI·tII
- Efficiency from Eq. (18): η = (1 + η0I·tI + η0II·tII + η0I·η0II·tI·tII) / (1 + tI + tII + tI·tII).
- Labels are small but legible at page resolution; the circled numbers and subscripts above were read without ambiguity.

### Numerical example values (typeset, journal pp. 134-135; no figure)

Wolfrom train with one-rim planets (Fig. 2b layout), travel mechanism of an electrical hoist.

- Module m = 1.25 mm; centre distance aw = 30.30 mm; z1 = 18, z2 = 22, z3 = 60, z4 = 63.
- tI = 3.333; tII = 20.
- TA = +1; TB = −90.933; TC = 89.933; ik = +90.933 (= 4.333 · 21 by the Fig. 4 equation).
- ψzI = 0.02091; ψ0I = 1.20·ψzI = 0.0251; η0I = 0.9749 ≈ 0.97.
- ψzII = 0.0117 (Eq. 14); ψ0II = 1.30·ψzII = 0.0152; η*0II = η34(H) = 0.9848 ≈ 0.98.
- η0II = ηH4(3) = (z4/z3 − 1)/(z4/z3 − η*0II) = 0.7143 ≈ 0.71.
- iT = −64.3417; η = 0.7076 ≈ 0.70 (computed, torque method).
- Classical method with Eqs. (19)-(21): η = 0.709 (computed). No measured efficiency in the source.

### Figures not read

None. All 7 figures were read.
