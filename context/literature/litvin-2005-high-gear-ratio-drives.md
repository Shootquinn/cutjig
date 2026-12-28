# Litvin 2005 - Design of Gear Drives With High Gear Ratio
## Comprehensive Technical Summary

## Citation

Litvin, F. L., Fuentes, A., Vecchiato, D., & Gonzalez-Perez, I. (2005). *Design of gear drives with high gear ratio* (NASA/CR-2005-214002; ARL-CR-0569). National Aeronautics and Space Administration, Glenn Research Center; U.S. Army Research Laboratory. https://ntrs.nasa.gov/api/citations/20060004123/downloads/20060004123.pdf

Publisher URL: https://ntrs.nasa.gov/api/citations/20060004123/downloads/20060004123.pdf

## Metadata

Contractor report (final) · University of Illinois at Chicago, Grant NAG3-2450 · December 2005 · Open access (NASA Technical Reports Server, unclassified, unlimited)

Page references use the report's printed page numbers (footer). PDF page = printed page + 4. The report form lists 66 pages; the PDF file has 68.

---

## Abstract

Three-part contractor report on gear drives with high ratio. Part 1: one-stage planetary train, double-helical gears, ten planets on five shafts; backlash regulation at assembly, tooth contact analysis (TCA) of transmission errors, finite element contact stress. Part 2: planetary train with two coaxial face gears and a carrier with two rigidly joined helical pinions; ratio equation and TCA of transmission errors. Part 3: degree-of-freedom count for isostatic planetary trains (sun and carrier centres unconstrained), TCA-based simulation of a three-planet isostatic train, and five error cases. Method: analytical, numerical; no physical test.

---

### Background and objective

Planetary trains are described as multi-body systems sensitive to alignment error, with transmission error, edge contact and uneven load distribution among gears as the stated defects (p. 2-3). Part 1 proposes localized bearing contact by double crowning, a predesigned parabolic transmission-error function, and load-sharing improvement by backlash control at assembly (p. 2). Part 3 proposes an alternative to regulation: an isostatic design in which constraints equal degrees of freedom (p. 35). The report states that a high ratio is available from these trains; the efficiency of the Part 2 train is stated to depend substantially on its ratio (p. 23).

Report scope: the title carries "high gear ratio"; the body contains no stepped-planet or Wolfrom train. Planetary ratio content is limited to the equations listed below.

### Methods and scope

- Part 1 (p. 2-21): ring-fixed planetary train, sun input, carrier output. Planet gears are double-crowned (profile crowning by parabolic skew rack cutter; longitudinal crowning by parabolic plunging of a disk or worm). TCA solves tangency of two surfaces (five scalar equations in six unknowns). A single subgear drive is sun + one helical planet + ring half; a twin subgear drive is double-helical sun and ring + two helical planets on one shaft. Contact stress by finite element (8-node bricks with incompatible modes, three-tooth models; software cited as ABAQUS/Standard).
- Part 2 (p. 23-27): two face gears (1, 4), carrier c with rigidly joined helical pinions 2 and 3; TCA of two sub-gear drives in series using the inverted train (carrier fixed).
- Part 3 (p. 35-47): planar degree-of-freedom count, then TCA-based simulation of three subtrains (sun + one planet + ring each) with the sun centre free. Five cases: ideal, carrier indexing error, carrier centre error, sun run-out, planet run-out. Each case run with involute planets and with double-crowned planets.

### Key findings

#### Gear ratio equations

| Eq. | Page | Expression | Symbols |
|---|---|---|---|
| (1.1) | 2 | -(ω1 - ωc)/ωc = m13^(c) = -N3/N1 | ω1, ωc: angular velocities of sun gear 1 and carrier c; m13^(c): ratio of the inverted train (carrier at rest) from gear 1 to gear 3; N1, N3: tooth numbers of sun and ring; ring held at rest |
| (1.2) | 2 | ωc/ω1 = N1/(N1 + N3) | sun driving, carrier driven |
| (1.3) | 3 | (N1 + N3)/n = a | a: integer; n: planet count by the text of Eq. (1.3) ("number of planet gears"); in Section 1.3 the same n is the number of planet shafts, with 2n = 10 planet gears (see Problems) |
| (1.4) | 3 | N2 = (N3 - N1)/2 | N2: planet tooth number |
| (2.1) | 23 | -(ω1 - ωc)/ωc = m12^(c) · m34^(c) = (-1)(N2/N1) · (-1)(N4/N3) | face-gear train; ω1, ωc: face gear 1 and carrier; gear 4 fixed; N1..N4 tooth numbers of face gear 1, pinion 2, pinion 3, face gear 4 |
| (2.2) | 23 | m_c1^(4) = ωc/ω1 = 1/(1 - N2N4/(N1N3)) = N1N3/(N1N3 - N2N4) | m_c1^(4): ratio with carrier driving, face gear 1 driven, gear 4 at rest |
| (2.3) | 23 | m_c1^(4) = N1/(N1 - N4) | special case N2 = N3 |
| (2.4) | 23 | m_c1^(4) = ωc/ω1 = 100/(100 - 88) = 8.333 | Numerical Example 2.1 |
| (3.23) | 43 | Δφ_c(φ1) = φc - m_c1 φ1 = 0 (ideal) | transmission error of carrier; m_c1: transmission ratio of the planetary gear (value 0.301 stated on p. 46 for the Part 3 train) |

Relative planet speed, Part 3 (unnumbered, p. 46): (ωp)rel = (ω1 - ωc) N1/N2 = 1.0571 (sun speed normalized to 1; ratio of sun to planet tooth numbers 65/43). Effect period: 1/1.057 = 0.9463 sun revolutions.

Transmission-error definition, conventional pair (1.13, p. 6): Δφ2(φ1) = φ2(φ1) - (N1/N2) φ1.

#### Efficiency

Only one efficiency value appears in the report (p. 24): about 77.5 percent for the Part 2 face-gear train of Example 2.1 (ratio 8.333). The value is computed by the authors from an assumed power loss of 2 percent at each gear mesh. No load or speed is stated; no formula or mesh count is given on the page. No efficiency equation appears in Parts 1 or 3. The text states that the efficiency of the Part 2 train depends substantially on the ratio (p. 23).

#### Tooth-count sets

| Set | Page | N values | Conditions |
|---|---|---|---|
| Part 1 train (Table 1.1) | 12 | N1 = 41 (sun), N2 = 34 (planet), N3 = 109 (ring) | module 2.0 mm, normal pressure angle 20 deg, helix angle 10 deg; face width of each member B = 30 mm; distance between the members F = 10 mm; sun helix angle 10.25 deg, ring helix angle 9.75 deg (planet 10.00 deg, p. 7); double-crowned involute data; ten planets |
| Part 2 train (Table 2.1) | 27 | N1 = 100 (face gear 1), N2 = N3 = 17 (planets), N4 = 88 (face gear 4), shaper Ns = 20 | module 5.0 mm, pressure angle 20 deg, helix angle 10 deg, shaft angle 75 deg; planet profile crowning 0.001 mm^-1; face gear profile crowning 0.002 mm^-1 |
| Part 2 Example 2.1 (text) | 23 | N1 = 100, N2 = N3 = 7, N4 = 88 | crossing angle 75 deg, helix angle 10 deg; text value 7 differs from Table 2.1 value 17 (see Problems) |
| Part 3 train (Table 3.1) | 47 | sun 65, planet 43, ring 151 | module 4 mm; pressure angle 20 deg; face width 40 mm; tool addendum 1.25 m; gear addendum m; profile shift x = 0; planet tool parabola coefficient 1.25·10^-3 mm^-1; planet longitudinal parabola coefficient 62.5·10^-3 mm^-1 (sun and ring: 0); spur gears; three planets (Case 2 of design) |

Eq. (1.3) assembly condition: (N1 + N3)/n = integer; Part 1 set gives 150/n with n = 5 shafts = 30 (arithmetic from the table values; the source states the condition and the set, not the quotient).

#### Planet count and load sharing

- Part 1 (p. 2-3): ten planet gears: five pairs (i = 1..5), two planets per pair (k = a, b) mounted on the same shaft. Each planet has two assembly degrees of freedom: rotation about its shaft axis and axial displacement along it. Sun and ring helix angles differ slightly (β3 < β2 < β1) so axial planet displacement removes backlash. Backlash is tested with a thin metal strip (p. 4).
- Part 1 axial displacements (Table 1.2, p. 12), computed: shaft-position error ΔEx of 0, 20, -20, 5, -5 μm for planets 2(1)..2(5); approximate axial displacement ΔZ(1) (Eq. 1.16) of 0, -4.44, 4.44, -1.11, 1.11 mm; TCA-based ΔZ(2) of 0, -4.6, 4.6, -1.15, 1.15 mm.
- Eq. (1.16), p. 7: ΔEx = ΔZ(1) sin(β1 - β3) / (2 cosβ1 cosβ3). ΔEx: error of planet position on the carrier perpendicular to the shortest centre distance; ΔZ(1): approximate axial displacement for backlash elimination.
- Part 1 TCA result (p. 7, Fig. 1.4(a)): with errors ΔEx as above and double crowning, only one planet gear (2(2)) is in mesh when elastic deformation is neglected; the other four have large backlash. Fig. 1.4(b) (after axial regulation): the transmission-error functions of the five twin subgear drives lie close together; the text states that less elastic deformation is then required for uniform load distribution. Figure values not read.
- Part 1 shaft-angle error case (p. 8, Fig. 1.5): Δγ = 3 arcmin. Without regulation the transmission-error functions of planets 2a and 2b differ, so 2a and 2b cannot mesh simultaneously. After regulation of both axial positions the difference is reduced. Figure values not read.
- Part 1 stress analysis (p. 8-10): torque 500 Nm on the ring gear, carrier fixed, sun fixed in the model; steel, E = 2.068·10^5 MPa, Poisson ratio 0.29; 147,632 elements and 175,563 nodes; Δγ = 3 arcmin. Results stated in text: with regulation, load is shared by the two planets of a pair (Fig. 1.9(a)); with conventional geometry only one planet carries the load and edge contact occurs (Fig. 1.9(b)). Peak von Mises values appear in the figure legends only (figure not read).
- Part 2 (p. 23): the train allows only two planet gears; the text states that this limits the applied load. Separation of the 2-1 and 3-4 mesh zones is stated as an advantage for precision.
- Part 3 degree-of-freedom count (p. 35-37), planar model, 3 DOF per rigid body, Np planets:
  - Total DOF Nf = 9 + 3Np (sun 3, planets 3Np, carrier 3, ring 3).
  - Case 1 (sun axis fixed, carrier axis fixed, ring given, planets pinned to carrier, each planet tangent to sun and ring): Nc = 8 + 4Np by the text; Eq. (3.1): 9 + 3Np = 8 + 4Np; isostatic for Np = 1.
  - Case 2 (sun axis free): Nc = 6 + 4Np; Eq. (3.2): 9 + 3Np = 6 + 4Np; isostatic for Np = 3.
  - Case 3 (sun axis and carrier axis free): Nc = 4 + 4Np; Eq. (3.3): 9 + 3Np = 4 + 4Np; isostatic for Np = 5.
  - Note 3 (p. 37): an isostatic train with more than five planets is not possible unless pinning of planets on the carrier is removed; that case is not considered.
  - Note 1 (p. 37): one member (sun, ring or carrier) must be fully grounded.
- Part 3 solution method (p. 41-43): per-subtrain tangency system of 14 equations in 14 unknowns (Eq. 3.18), Newton-Raphson. Three planets: 42 unknowns; five planets: 70 unknowns. Direct solution failed by Newton-Raphson instability. Method adopted: temporary separate carrier angle per subtrain, guessed sun centre (E1x, E1y); rigid-carrier condition (3.22): φ(c,1) - φ(c,2) = 0, φ(c,2) - φ(c,3) = 0, solved for sun centre. The authors state the method is reliable for three planets. Backlash to the next tooth pair is found from seven equations in seven unknowns (Eq. 3.19, 3.20); a negative value marks the next pair as in contact.

#### Part 3 numerical results (three planets, Case 2 design, Table 3.1 gears, computed)

Errors applied: 20 μm in each case (Fig. 3.7-3.15 captions).

| Case | Page | Involute planets | Double-crowned planets |
|---|---|---|---|
| 1 Ideal | 44 | Sun centre fixed at mechanism centre; zero transmission error | Sun centre moves on a small planetary path of about 1 μm; carrier lags about 2 arcsec, practically constant |
| 2 Carrier indexing error ΔEt = 20 μm | 45-46 | Sun trajectory a circle; carrier lags 6.4 arcsec, constant | Averaged circle with small triangular vibration; carrier lags 8.2 arcsec, almost constant |
| 3 Carrier centre error ΔEcx = 20 μm | 46 | Sun centre fixed near the mechanism centre; no transmission error source | Very small vibration about the involute position; no transmission error source |
| 4 Sun run-out ε = 20 μm | 46 | Sun centre follows a circle equal to the eccentricity; no transmission error | Added vibration compensates the crowning effect |
| 5 Planet run-out ε = 20 μm | 46 | Sun centre traces a trefoil-type path; transmission error periodic, period one planet revolution relative to carrier (0.9463 sun revolution) | Results similar to involute |

- Case 2 geometric interpretation (p. 45-46): lines of action of the sun-planet contacts form a triangle circumscribed by the sun base circle. Backlash s = 2·ΔEt·cos α, with α = 20 deg: s = 37.6 μm for ΔEt = 20 μm. Sun rotation θ1 = s/(3 rb1) = 0.103 μrad = 21.2 arcsec; carrier error = θ1 · m_c1 = 21.2 × 0.301 = 6.38 arcsec; sun centre displacement ΔE1 = 2s/3 = 25 μm. The text states these agree with the numerical simulation. rb1: sun base radius.
- Case 2 comment (p. 45): simultaneous tangency of all three subtrains is achieved at all angular positions; the report calls this the precondition for uniform load distribution.
- Part 3 conclusion (p. 47): only planet run-out errors are a source of transmission error in the simulated three-planet train; small radial sun motion compensates the transmission error produced by double crowning. Simulation only; no load applied in Part 3.

#### Part 2 transmission-error results (computed, p. 24-27)

- Sub-gear drives 1 (face gear 4 with pinion 3) and 2 (pinion 2 with face gear 1) each have a theoretical ratio of one and a parabolic transmission-error function (Fig. 2.3).
- Installation angle δ between pinions 2 and 3, initial value π/17 rad (Fig. 2.2). Variation of δ changes the relative size of the two parabolic branches and the peak transmission error without changing the Fig. 2.3 functions.
- Extremes stated in text (p. 26): maximum 22 arcsec at δ = π/17 - 0.134658 rad (single parabolic branch, Fig. 2.7(a)); minimum 6 arcsec at δ = π/17 + 0.0518 rad (two equal branches, Fig. 2.7(b)).
- Multiplier operation (carrier input, face gear 4 output, face gear 1 fixed): same results stated for the corresponding inverted train (p. 26; Figs. 2.8, 2.9).
- Part 2 Eqs. (2.5)-(2.16) are surface tangency systems (position vectors and unit normals of surfaces 4/3 and 2/1; ten unknowns and ten equations per sub-gear drive); symbols Pmin, Pmax, 4min, 4max as extracted from the PDF text layer are not reliable for the Greek letters and are not reproduced.

#### Part 1 conclusions (p. 10)

Bearing contact localized by tool mismatch; double crowning by tool mismatch and parabolic plunging; grinding disk or worm for manufacture; nearly uniform load distribution by assembly backlash regulation (two planet degrees of freedom; two slightly different screw parameters on sun and ring); TCA shows reduced transmission errors; stress analysis shows the new design has more uniform load distribution.

Part 1 equations not reproduced symbol by symbol (surface and TCA algebra): (1.5) Δxa = ac·uc^2 (profile parabola, ac coefficient, uc profile parameter); (1.6) E = E(0) - a_pl·l^2 (plunge law, E current centre distance, E(0) initial, a_pl coefficient, l tool motion parameter); (1.7)-(1.12) TCA tangency system; (1.14) path of contact; (1.15) Δφ3(1)(φ1) = max{Δφ3a(1)(φ1), Δφ3b(1)(φ1)} for the twin subgear drive.

### Figures (all listed, none read)

| Figure | Page | Caption | Status |
|---|---|---|---|
| 1.1 | 13 | Schematic of planetary gear train | figure not read |
| 1.2 | 14 | Illustration of regulation of backlash. (a) Representation of pitch cylinders of gears 1, 2, 3 and plane II. (b) Illustration of tangency of gears 2 and 3 and existence of backlash δx. (c) Elimination of backlash δx | figure not read |
| 1.3 | 15 | Generating tools. (a) Parabolic profile of rack-cutter. (b) Generating disk. (c) Generating worm | figure not read |
| 1.4 | 16 | Function of transmission errors Δφ3(1)(φ1) caused by double crowning and errors ΔEx of planetary gears (panels a, b, c) | figure not read |
| 1.5 | 17 | Functions of transmission errors Δφ3k(1)(φ1) (k = a, b) caused by double crowning and error Δγ of planetary gear 2(1). (a) Before regulation. (b) After regulation | figure not read |
| 1.6 | 18 | Illustrations. (a) Volume of designed body. (b) Auxiliary intermediate surfaces. (c) Determination of nodes for the whole volume. (d) Discretization of the volume by finite elements | figure not read |
| 1.7 | 19 | Schematic illustration of boundary conditions for the sun, ring, and planet gears | figure not read |
| 1.8 | 20 | Three tooth finite element model | figure not read |
| 1.9 | 21 | Contact stresses of two planet gears being in mesh with a double helical sun gear. (a) In case of modified geometry. (b) Conventional geometry | figure not read |
| 2.1 | 28 | Planetary face gear drive | figure not read |
| 2.2 | 28 | Installation angle between planet gears 2 and 3 | figure not read |
| 2.3 | 29 | Functions of transmission errors. (a) Between face gear 4 and planet gear 3. (b) Between planet gear 2 and face gear 1 | figure not read |
| 2.4 | 30 | Resulting functions of transmission errors Δφ14 based on two parabolic branches for each cycle of meshing | figure not read |
| 2.5 | 30 | Paths of contact when no errors of alignment are considered | figure not read |
| 2.6 | 31 | Resulting functions of transmission errors Δφ14 for different values of installation angle δ. (a) δ = π/17 rad. (b) π/17 - 0.05 rad. (c) π/17 + 0.05 rad. (d) π/17 + 0.1 rad | figure not read |
| 2.7 | 32 | Resulting functions of transmission errors Δφ14 for particular cases. (a) δ = π/17 - 0.134658 rad. (b) δ = π/17 + 0.0518 rad | figure not read |
| 2.8 | 33 | Resulting function of transmission errors Δφ14 based on two parabolic branches for each cycle of meshing, planetary face gear drive working as a multiplier (speed increaser) | figure not read |
| 2.9 | 34 | Resulting functions of transmission errors Δφ41 in a planetary face gear drive working as a multiplier for particular cases. (a) δ = π/17 - 0.134658 rad. (b) δ = π/17 + 0.0518 rad | figure not read |
| 3.1 | 48 | Schematic of a planetary gear train | figure not read |
| 3.2 | 48 | Illustration of tooth numbering | figure not read |
| 3.3 | 49 | Schematic of planetary gear train with 3 planets | figure not read |
| 3.4 | 50 | Screen shot of user interface for developed computer program | figure not read |
| 3.5 | 51 | Results for involute planet gears. (a) Trajectory of sun gear. (b) Transmission errors for one revolution of the carrier | figure not read |
| 3.6 | 52 | Results for double-crowned planet gears. (a) Trajectory of sun gear. (b) Transmission errors for one revolution of the carrier | figure not read |
| 3.7 | 53 | Effect of error of indexing of the carrier ΔEt(1) = 20 μm. (a) Trajectory of sun gear. (b) Transmission errors. Involute planet gears, one revolution of the carrier | figure not read |
| 3.8 | 54 | Same as Fig. 3.7 for double-crowned planet gears | figure not read |
| 3.9 | 55 | Kinematic interpretation of effect of error of indexing of the carrier | figure not read |
| 3.10 | 56 | Effect of error of the centre of the carrier ΔEcx = 20 μm. (a) Trajectory of sun gear. (b) Transmission errors. Involute planet gears, one revolution of the carrier | figure not read |
| 3.11 | 57 | Same as Fig. 3.10 for double-crowned planet gears | figure not read |
| 3.12 | 58 | Effect of error of run-out of the sun gear ε(1) = 20 μm. (a) Trajectory of sun gear. (b) Transmission errors. Involute planet gears, one revolution of the sun gear | figure not read |
| 3.13 | 59 | Effect of error of run-out of the planet gear ε(1) = 20 μm. (a) Trajectory of sun gear. (b) Transmission errors. Involute planet gears, one revolution of the planet gear 2(1) | figure not read |
| 3.14 | 60 | Same as Fig. 3.13 for three revolutions of planet gear 2(1) | figure not read |
| 3.15 | 61 | Same as Fig. 3.13 for thirty revolutions of planet gear 2(1) | figure not read |

Tables: 1.1 (p. 12), 1.2 (p. 12), 2.1 (p. 27), 3.1 (p. 47), transcribed above.

### Limitations

- Computed only. No hardware, no measured load sharing, no measured efficiency.
- Planetary trains treated are single-stage (Parts 1, 3) or a face-gear differential-type train (Part 2). The report has no stepped planets, no compound planets with two different tooth counts on a planet shaft in a Wolfrom arrangement, and no 3K trains. Part 2 pinions 2 and 3 are rigidly joined on one shaft with equal tooth numbers (N2 = N3 = 17).
- Part 1 stress results are one angular position, one shaft-angle error (3 arcmin), one torque (500 Nm).
- Part 3 simulation covers three planets only; the five-planet case is derived in the degree-of-freedom count and not simulated. Spur gears only in the example; planets are pinned to the carrier (planar model; no planet tilt, no bearing compliance, no tooth elasticity, no torque).
- Part 3 text states the five-planet solution (70 unknowns) was not reliably solved by direct Newton-Raphson.
- Efficiency is stated once, from an assumed 2 percent loss per mesh, with no derivation.

Problems in the source text:
- p. 3: n is defined as the number of planet gears under Eq. (1.3) and as the number of planet shafts in the next paragraph (2n = 10 planet gears).
- p. 23: Example 2.1 gives N2 = N3 = 7; Table 2.1 (p. 27) gives N2 = N3 = 17. The ratio 8.333 depends on N1 and N4 only.
- p. 35: Part 3 begins with a subsection numbered 2.2 (Static Analysis); the text runs 3.1 to 3.3.
- p. 36: the Case 1 constraint table prints a total of 9 + 3Np; Eq. (3.1) uses 8 + 4Np, which is the sum of the listed rows (2 + 1 + 2 + 3 + 2Np + 2Np).
- p. 5, 6: equation cross-reference "Equation (9)" refers to Eq. (1.9).

Parts read: all text pages (Parts 1, 2, 3, conclusions, tables) in full; figure-only pages 13-21, 28-34, 48-61 read for captions and printed page labels only. Report pages 62 and following are reference and form pages (SF 298) and were skimmed. Part 3 surface-equation matrices (Eqs. 3.4-3.17, p. 38-40) were not read in detail.

### Topic mapping

- Planetary ratio: Eqs. (1.1)-(1.2), p. 2; tooth-count relations (1.3)-(1.4), p. 3.
- Assembly conditions: (N1 + N3)/n integer, p. 3; backlash regulation by planet axial position and rotation, p. 3-4, 7.
- Planet count: ten planets on five shafts (Part 1); two planets (Part 2); isostatic Np = 1, 3, 5, maximum five (Part 3, p. 35-37).
- Load sharing: TCA and finite element evidence for regulated sharing between planet pairs (p. 7-10); isostatic simultaneous tangency of three subtrains (p. 45).
- Floating members: free sun centre in isostatic train (Cases 2 and 3, p. 36-37); sun and carrier errors absorbed by sun displacement (p. 45-46).
- Efficiency: Part 2 train, 77.5 percent at 2 percent per mesh, p. 24.
- Face-gear planetary ratio: Eqs. (2.1)-(2.4), p. 23.
- Planet tilt, bearings, stepped planets, Wolfrom trains: not treated.
