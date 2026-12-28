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
