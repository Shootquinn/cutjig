# Alexandrov 2022 - Full Planet Engagement Planetary Gear Train
## Comprehensive Technical Summary

## Citation

Alexandrov, A. (2022). A research and comparative analysis of the full planet engagement planetary gear train. *Proceedings of the Technical University of Sofia, 72*(1), 37-42. https://doi.org/10.47978/TUS.2022.72.01.006

Publisher URL: https://e-university.tu-sofia.bg/e-conf/files/169/paper_10.47978@TUS.2022.72.01.006.pdf

## Metadata

Conference/proceedings paper, literature review with CAD simulation and one prototype build · Machine Elements and Non-Metallic Constructions Department, Faculty of Mechanical Engineering, Technical University of Sofia, Bulgaria · Proceedings vol. 72, no. 1, 2022 (ISSN 2738-8549); month not stated · Open-access status unconfirmed from the document (PDF fetched from the university e-conference site) · 6 pages (pp. 37-42), 15 figures, 11 numbered equations, 31 references

---

## Abstract

Classifies the "full planet engagement" planetary gear train, a double-pinion arrangement in which every planet meshes with its adjacent planets, closing a meshed loop. Compares it with the 2K-H negative train (AI) and the dual-pin 2K-H positive train (AAI) on speed ratio, assembly, neighbor and coaxiality conditions. Reports a prototype differential reverse-engineered from a published Honda design. Method: literature review, drawing and CAD simulation, one manufactured prototype. No efficiency, load-sharing or bearing data are reported.

---

### Background and objective

Planetary trains give compact, high specific-strength drives through load sharing among planets and internal force balance, which reduces loads on bearings and supports (p. 37). No unified standard classifies them; VDI 2157 is cited as the German guideline (p. 37). The paper addresses the full pinion (planet) engagement train, also called the "full planetary engagement gearbox" or "constrained planetary gearbox" (p. 37). Objective: compare it with the basic 2K-H train and the double-planet train, list assembly, neighbor and center-distance conditions, summarize a manufactured prototype, and give a theoretical analysis of its potential uses (p. 37).

Terminology clarifications (p. 37):
- A planetary train has at least one gear whose geometric axis moves. A train with a fixed carrier has stationary axes and is called pseudo-planetary or a power-branching transmission. Fig. 1 shows the working modes of an AI planetary train with one degree of freedom: (a) ring fixed (omega3 = 0), (b) carrier fixed (omegaH = 0), (c) sun fixed (omega1 = 0).
- With two degrees of freedom (three-shaft operation), the basic speed ratio i0 is defined as the speed ratio with the carrier held stationary. Positive i0: input and output shafts rotate in the same direction. Negative i0: opposite directions.
- Simple (basic) trains have one carrier. Compound trains have more than one carrier and may have several stages, as in automatic gearboxes of vehicles.

### Methods and scope

- Section II compares three designs by type, speed ratio, assembly condition, neighbor condition and coaxiality condition: 2K-H AI (Figs. 2, 3), dual-pin 2K-H AAI (Figs. 4-8), and full planet engagement (Figs. 9-13).
- Notation: AI = A external mesh, I internal mesh; a dash above the abbreviation marks non-stepped planets. Stepped planets (two coaxial gear wheels) carry no dash (p. 38). The dual-pin train is also called "double pinion", "double planet" or 2K-H type D, and "2K-H positive" by some German authors (p. 38).
- Full planet engagement assembly and neighbor conditions are examined by drawing and CAD simulation (pp. 40-41).
- Section III reports a prototype based on the Honda differential of ref. [21] (Hiyoshi et al., Honda R&D Technical Review, 2009), built by the Technical University of Sofia FSAE team for the 2018 season (p. 41).
- Section IV is a theoretical discussion of uses. No calculation of efficiency, load sharing or bearing life is performed.

### Key findings

#### 1. Equations

All symbols as printed in the source. Equations are given in text form.

**Eq. (1), p. 38, 2K-H AI basic speed ratio:**
i0 = omega1 / omega3 = -Z3 / Z1 < 0
- omega1: sun angular speed; omega3: ring angular speed (carrier fixed); Z1: sun tooth count; Z3: ring tooth count.
- Negative ratio.

**Eq. (2), p. 38, AI assembly condition (equally spaced planets):**
(Z1 + Z3) / k = integer
- Z1: sun teeth; Z3: ring teeth; k: number of planets. Equal angular spacing of planet axes assumed.

**Eq. (3), p. 38, AI neighbor condition:**
da2 < 2 aw sin(180 deg / k)
- da2: planet addendum (tip) diameter; aw: center distance (printed "a_w" without index); k: number of planets.
- The source states that this limits the maximum gear ratio when there are more than two planets, and that the possible ratio shrinks as planet count rises.

**Eq. (4), p. 38, AI coaxiality condition:**
(Z1 + Z2) / cos(alpha_w12) = (Z3 - Z2) / cos(alpha_w23)
- Z2: planet teeth; alpha_w12: working pressure angle of the Z1-Z2 pair; alpha_w23: working pressure angle of the Z3-Z2 pair. Tooth counts and profile shift coefficients are chosen to satisfy it.

**Eq. (5), p. 39, AAI (dual-pin) basic speed ratio:**
i0 = omega1 / omega4 = Z4 / Z1 > 0
- Sun Z1, ring Z4, planet rows Z2 and Z3 on one carrier H. With carrier fixed, sun and ring rotate in the same direction. Positive ratio.

**Eq. (6), p. 39, AAI assembly condition:**
(Z4 - Z1) / k = f, f an integer greater than 0
- k: number of planet pairs (planet branches).

**Eq. (7), p. 39, spacing angle:**
delta = f * 360 deg / (Z4 - Z1)
- delta: spacing angle between the planet pairs (k).

**Eq. (8), p. 39, AAI neighbor condition (Figs. 5, 6):**
- da2 < l2 = 2 aw12 sin(180 deg / k)
- da3 < l3 = 2 aw34 sin(180 deg / k)
- 0.5 (da2 + da3) < l23 = sqrt[ aw12^2 + aw34^2 - 2 aw12 aw34 cos(360 deg / k - phi) ]
- 0.5 (da1 + da3) < l13 = aw34
- 0.5 (da4 + da2) < l24 = aw12
- da1..da4: addendum diameters of Z1..Z4; aw12, aw34: center distances of the Z1-Z2 and Z3-Z4 meshes; l: distances between member axes as drawn in Fig. 6; phi: angle drawn in Fig. 5 (the symbol is not defined in the text).

**Eq. (9), p. 39, AAI coaxiality condition (vector sum of center distances):**
aw12 + aw23 = aw34
- aw23: center distance between the two planet rows Z2 and Z3. The source states the condition can also be written with tooth numbers, citing ref. [13].

**Eq. (10), p. 39, AAI with ring fixed, torque and speed ratio of the carrier:**
T_H = Z4 / Z1 - 1 = i0 - 1, and omega_H = omega1 / omega4 - 1 = i0 - 1
- Printed as shown. The subscript H denotes the carrier. The text states that subtracting 1 allows ratios closer to 1 than the 2K-H negative train, and that at i0 = 2 the carrier ratio is i0 - 1 = 1, making the sun and carrier ratios equal. The source says this permits an equal power split (differential) or power combinatory transmission.

**Eq. (11), p. 41, full planet engagement assembly condition (constrained gear system, closed loop of four gears, Fig. 12):**
z1 theta1 / 180 deg + z2 (180 deg + theta1 + theta2) / 180 deg + z3 theta2 / 180 deg = integer
- z1, z2, z3: tooth counts of the gears in the loop; theta1, theta2: angles marked in Fig. 12. Attributed to constrained and torque-split gear systems (refs. [23], [26], [27]). Detailed assembly conditions for split-torque gear systems are referred to ref. [27].

#### 2. Reported properties of the three train types

- 2K-H AI (Figs. 2, 3, p. 38): sun with external teeth, ring with internal teeth, planets with external teeth on a carrier. Most widespread planetary design. Basic ratio negative (Eq. 1).
- Dual-pin AAI (pp. 38-39): two central gears sun (Z1) and ring (Z4), two planet rows Z2, Z3 on one carrier. Basic ratio positive (Eq. 5). With the carrier moving, the sun and carrier rotate in opposite directions with the ring fixed (p. 39). Does not produce large ratios compared with other planetary arrangements. Stated uses: symmetrical automotive differentials, high-performance automotive and motorsport applications, some automatic gearboxes and transfer cases (pp. 39-40). Stated qualities: very axially compact, internal force balance, lightweight small casing (p. 39).
- Adding a second planet row affects the dynamic loads in the train and the load-sharing ratio of the planets (p. 40, refs. [11], [16], [17], [18]). Planet number and spacing affect load-bearing characteristics (p. 40, refs. [19], [20]). No values given.
- Full planet engagement (pp. 40-41): the literature offers little evidence on it. The Honda R&D Technical Review 2014 article [21] (the reference list gives the year as 2009) describes a prototype differential for a 2009 F1 car using "full pinion engagement", in which all planets mesh with each other (Fig. 9). Honda's authors claim reduced weight and radial dimensions compared with the dual-pin planetary AAI. Patents [22] and a military aviation concept using closed-loop meshing [23] are noted. The train is described as a derivative of AAI with kinematic similarity but different assembly and neighbor conditions.

#### 3. Full planet engagement: conditions found by CAD simulation (pp. 40-41)

- Assembly: Eqs. (6) and (7) establish engagement between sun and planets and between planets and ring, but do not prevent interference between planets (Fig. 10 marks teeth interference). The source states that both tooth counts and the angle between center distances must take specific values.
- Neighbor: unlike other planetary designs, where addendum circles must not touch, here the pitch diameters of all planets must be tangent. Addendum diameters must also fit in the space between sun and ring and meet all assembly requirements.
- A drawing simulation shows the conditions are very hard to meet without profile shifting and center-distance adjustment. An integer pitch diameter on one gear gives fractional pitch diameters on the others when circles must be tangent (Fig. 11).
- The prototype drawing is stated to be a closed-loop meshing similar to constrained gear systems in braiding machines [24], portal axles of off-road vehicles [25] and torque-split transmissions [23].
- Load sharing in planetary and power-branching trains is unequal and depends on many parameters (p. 41, refs. [24], [28]-[31]). Fig. 13 shows an FEA of load sharing in a constrained gear system of a portal axle drive [29] (stress scale in the figure; values not read).

#### 4. Prototype (Section III, pp. 41-42)

- Built from the Honda differential in [21] as a starting point for planet arrangement and tooth numbers. Module and general design were chosen for a small motorcycle-engine car with roller-chain final drive. The source does not give tooth counts, module, planet count, or ratio.
- Two gear sets made with slightly different tooth corrections and tolerances (Fig. 14).
- Observations during test assembly (p. 41):
  - Very sensitive to geometrical error in the planet gears; radial runout and deviation from cylindricity were the worst factors.
  - One set had poor geometrical tolerances after heat treatment and meshed very roughly. The second set was left untreated; a slightly smaller profile shift coefficient was used instead of changing backlash or addendum truncation. Both measures gave a significantly better mesh.
  - A floating mounting of the planet gears had a positive effect on the gear train.
- The prototype worked kinematically, was not integrated in the car and was not tested in intended operation (p. 41). An exploded showcase assembly (Fig. 15) was built for the TU Sofia Racing team.

#### 5. Potential use and conclusions (pp. 41-42)

- In 2K-H arrangements, torque split is proportional to the number of planets. A higher planet count gives higher specific load capacity for a given size and weight, but planet count is limited by the neighbor and assembly conditions. The source states full planet engagement allows the highest potential load split for a given size and available space in a 2K-H setup, and suggests use in highly loaded low-speed applications, differentials and combinatory transmissions, and applications needing high specific load capacity with a limited envelope. These statements are theoretical; no calculation is given.
- Theoretical conclusions (p. 42):
  - Full planet engagement yields the highest potential power split with respect to neighbor and assembly conditions.
  - Compared with AAI, there is a further power split and mesh-load reduction because each planet meshes with two adjacent planets, as in torque-split transmissions.
- Concerns (p. 42):
  - The effect of mutual planet engagement on load sharing ratio is unknown.
  - CAD simulation and attempted virtual synthesis show the possible gear ratios are strictly limited.
  - The reverse-engineered differential showed sensitivity to manufacturing errors; carefully designed tolerance is required.
  - The effect of high speeds, heat expansion and high dynamic loads is unknown.
- Bearing load characteristics of such a train are not covered. The source states that the effect of full planet engagement on load sharing ratio is of particular interest for future study, including empirical experiments (p. 42).

#### 6. Values the source does not report

- Efficiency: no equation or value for any train.
- Load-sharing factors: none, computed or measured.
- Tooth-count sets, planet counts as numbers, and numerical gear ratios for the full planet engagement train or the prototype: none. The only numerical ratio is the example i0 = 2 giving carrier ratio 1 (p. 39).
- Planet tilt and bearing analysis: not treated. The only reference to floating members is the prototype observation that floating planet mounting helped (p. 41).

#### 7. Figures

All figures: "figure not read" (no values taken from drawings or plots).

| Fig. | Page | Caption | Status |
|---|---|---|---|
| 1 | 37 | Working modes of AI-PGTs: with F = 1 degree of freedom [2]. a) Fixed ring gear (omega3 = 0), b) fixed carrier (omegaH = 0), c) fixed sun gear (omega1 = 0) | figure not read |
| 2 | 38 | Schematics of a 2k-H gear train | figure not read |
| 3 | 38 | Model of 2k-H planetary gear train | figure not read |
| 4 | 38 | Schematic representation of dual pin planetary gear train [16] | figure not read |
| 5 | 39 | Angle relations in dual pin planetary | figure not read |
| 6 | 39 | Center distances in dual pin planetary | figure not read |
| 7 | 39 | Power flow in combinatory transmission [14] | figure not read |
| 8 | 40 | High performance motorsport differential [15] | figure not read |
| 9 | 40 | Comparison model of a double pin planetary gear train and full pinion engagement planetary [21] | figure not read |
| 10 | 40 | Teeth interference | figure not read |
| 11 | 40 | Center distance relations in full planet engagement gear train | figure not read |
| 12 | 41 | Assembly condition in constrained gear system, Copyright 2021 Kohara Gear Industry [26] | figure not read |
| 13 | 41 | FEA analysis of the load sharing in constrained gear system of portal axle drive [29] | figure not read |
| 14 | 41 | Manufactured prototype gearing for a full planet engagement gear train | figure not read |
| 15 | 41 | Exploded showcase assembly of the full planet engagement differential developed for TU Sofia Racing team | figure not read |

Text-body figure references: Fig. 5 is cited in the text for Honda's "mesh with each other" arrangement (p. 40), which belongs to Fig. 9; the mismatch is as printed.

### Limitations

- Review base is thin; the source states there is very little literature on this train and no complete synthesis guide (p. 42).
- Conditions for the full planet engagement train were found by drawing and CAD simulation, not derived analytically; Eq. (11) is quoted from the constrained-gear literature.
- Prototype untested under load; no tooth counts or measured data are published.
- Load sharing, bearing characteristics, high-speed, thermal and dynamic behavior are listed as unknown or not covered (p. 42).
- Eq. (10) is printed with T_H labeled as a torque ratio while the expression given equals the speed ratio expression; as printed.
- Equation numbering and symbols (aw without index in Eq. 3; phi in Eq. 8) are partly undefined in the text.

### Topic mapping

- Willis-type basic speed ratio: AI (Eq. 1), AAI (Eq. 5, 10).
- Assembly conditions: AI (Eq. 2), AAI (Eqs. 6, 7), full engagement (Eq. 11 and CAD findings).
- Neighbor and coaxiality conditions: Eqs. (3), (4), (8), (9).
- Planet count: stated as limiting torque split and gear ratio (pp. 38, 41).
- Floating members: floating planet mounting observation (p. 41).
- Load sharing: qualitative statements and Fig. 13 reference (pp. 40-42).
- Efficiency, planet tilt, bearings: not treated.

Sections read in full: all pages 37-42 (title through references list; references not summarized individually).


## Figure reads (Opus, 2026-12-28)

Source: SRC-12, Alexandrov, A., Proc. Technical University of Sofia 72(1), 2022, pp. 37-42. PDF pages 1-6 = journal pages 37-42. The source has no charts with numeric axes and no tables printed as images. Equations (1)-(11) are typeset text.

### Fig. 1, p. 37
Caption: "Working modes of AI-PGTs: With F = 1 degree of freedom. [2] a) Fixed ring gear (ω3 = 0), b) Fixed carrier (ωH = 0), c) Fixed sun gear (ω1 = 0)"
- Three axial schematic sections of a single-row (non-stepped) sun-planet-ring train. Power in, P_A, at the left shaft; power out, P_B, at the right shaft in all three.
- a) Ring (hatched, top and bottom) grounded at the right. Sun (centre block) on the left input shaft. Planets on a bracket-type carrier; output shaft at the right.
- b) Carrier grounded at the left (ground hatching on the carrier arm). Sun on the left input shaft. Ring connected to the right output shaft by an outer arm.
- c) Sun (centre block) grounded at the right. Left input shaft connected through an outer drum to the ring. Right output shaft.
- Planet location: drawn as a bracket carrier around the planet; no pin or bearing detail. No dimensions or tooth counts.

### Fig. 2, p. 38
Caption: "Schematics of a 2k-H gear train"
- Pitch-circle layout. Sun at centre, 3 planets at 120° spacing, ring (outer circle pair). Centre lines through each planet axis. Dash-dot circle through the planet centres.
- No member labels, dimensions or tooth counts.

### Fig. 3, p. 38
Caption: "Model of 2k-H planetary gear train"
- Front view with teeth drawn. Labels: Carrier(H), Sun gear(1), Ring gear(3), Planet gears(2).
- 3 planets at 120°, each meshing the sun and the ring. Each planet has a dark annular hub at its centre; the figure does not label it as pin or bearing.
- Carrier (H) shown as three dark arc segments in the gaps between planets. Outer flange with 4 holes at 90°.
- Fixed member, input and output not marked. Tooth counts not labelled.

### Fig. 4, p. 38
Caption: "Schematic representation of dual pin planetary gear train [16]"
- Front view, coloured. Labels: Sun, Ring, Planet 1 (P1), Planet 2 (P2), A Planet Branch (box around one P1-P2 pair).
- 3 planet branches. In each branch P1 meshes the sun and P2; P2 meshes P1 and the ring. P1 and P2 are drawn the same size. Gaps between adjacent branches.
- No carrier drawn; no fixed member, input, output, dimensions or tooth counts.

### Fig. 5, p. 39
Caption: "Angle relations in dual pin planetary"
- Pitch-circle layout. Labels: Z1 (sun, centre), Z2 (inner planet), Z3 (outer planet), Z4 (ring, outer circle).
- 6 planets: 3 Z2 on an inner dash-dot centre circle, 3 Z3 on an outer dash-dot centre circle; that is k = 3 pairs. Each Z2 meshes Z1 and one Z3; each Z3 meshes one Z2 and Z4.
- Labelled angles (green): 180°/k, φ, and 360°/k − φ, measured at the centre of Z1 between centre lines to planet axes. φ is the angle between the Z2 axis line and the Z3 axis line of one pair; 360°/k − φ is the angle from a Z3 axis to the Z2 axis of the next pair.
- No numerical dimensions or tooth counts.

### Fig. 6, p. 39
Caption: "Center distances in dual pin planetary"
- Same layout as Fig. 5 (Z1, 3 × Z2, 3 × Z3, Z4).
- Labelled dimensions (symbols only, no values): da2 (tip diameter of Z2), da3 (tip diameter of Z3), aw12 (centre distance Z1-Z2), aw23 (centre distance Z2-Z3), aw34 (drawn from the Z1 centre to the Z3 centre; the text, eq. (8)-(9), uses aw34 as the Z1-to-Z3 centre distance), l2 (distance between adjacent Z2 centres), l3 (between adjacent Z3 centres), l23 (Z2 centre to the Z3 centre of the adjacent pair), l13 (Z1 centre to a Z3 centre).
- No carrier, fixed member, input or output drawn.

### Fig. 7, p. 39
Caption: "Power flow in combinatory transmission [14]"
- Axial schematic section. Labels: 1 (sun), 2 and 3 (two rows of planets, 2 meshing 1, 3 meshing 4), 4 (ring, hatched), H (carrier).
- Two inputs: P_A1 into the sun shaft (left), P_AH into the carrier shaft (right). One output: P_B4 from the ring (arrow up). No member fixed.
- Red lines trace the power path from 1 through 2 and 3 to 4, and from H through the planet pins to 4. A separate red path diagram at the right shows P_A1 and P_AH merging into P_B4.
- Printed formula: i0 = ω1/ω4 = z4/z1 > +1.
- Planets drawn on carrier pins (bracket lines of H through planets 2 and 3). No dimensions or tooth counts.

### Fig. 8, p. 40
Caption: "High performance motorsport differential [15]"
- Reproduced page from [15] ("Bild M-66, Planetenraddifferenzial als offenes Differenzial, epicyclic differential"). Three views: front view, axial section, cut-away 3D view.
- Legend as printed: 1 Antriebsrad als Stirnrad, spur gear; 2 Hohlrad, annulus; 3 Steg mit Tripodenaufnahme links, planet carrier; 4 Sonnenrad mit Tripodenaufnahme rechts, sun wheel; 5 Planetenrad, planet wheel.
- Front view: external spur gear (1) bolted to the annulus (2) with 8 hex bolts at 45° spacing. 6 planets in 3 pairs; in each pair one planet meshes the sun and the other meshes the annulus. A ring of rolling elements is drawn at the sun bore.
- Section: spur gear (1) and annulus (2) bolted together on the outside. Planets (5) on pins held in the carrier (3). Carrier (3) has the left tripod housing; sun (4) has the right tripod housing. Section-line marker at the top.
- Input: spur gear 1 to annulus 2. Outputs: carrier 3 (left) and sun 4 (right). No member fixed. Tooth counts not legible enough to count; figure not read for tooth counts (image resolution).

### Fig. 9, p. 40
Caption: "Comparison model of a double pin planetary gear train and full pinion engagement planetary [21]"
- Top: two schematic front views. Labels: Ring gear, Sun gear, Pinion gear, Clearance.
- Left, "Standard double pinion planetary gear": 12 pinions in 6 pairs between sun and ring. Each pair: one pinion meshes the sun, one meshes the ring. "Clearance" points to the gap between adjacent pairs.
- Right, "Full pinion engagement double pinion planetary gear": 12 pinions alternating inner (meshing sun) and outer (meshing ring); each pinion meshes both neighbours, forming a closed ring of pinions with no gap. The ring is drawn with a smaller diameter than in the left view. Magenta arrows at 4 points on the ring outer diameter (top, bottom, left, right) point inward.
- Bottom right: coloured CAD front view of the full-engagement unit: 12 pinions on pins (grey pin circles visible), external spur gear on the outside, driven by a smaller gear below. Tooth counts not countable at this resolution.
- Bottom left: coloured CAD axial section of a differential assembly with a drive gear below. Members are not labelled; figure not read for member identification (no labels, colour coding not given).

### Fig. 10, p. 40
Caption: "Teeth interference"
- Partial front view of a CAD model: ring with internal teeth (top arc), sun teeth (lower arc), and a closed row of alternating inner and outer planets, each planet drawn with a bore circle.
- Callout "Teeth interference" with two arrows: one at the mesh between two adjacent planets near the top, one at a planet near the right edge.
- No dimensions or tooth counts labelled.

### Fig. 11, p. 40
Caption: "Center distance relations in full planet engagement gear train"
- Pitch-circle layout. Sun circle at centre, outer circle, 10 equal planet circles alternating on two centre circles: 5 inner (tangent to the sun) and 5 outer (tangent to the outer circle). Each planet circle is tangent to its two neighbours.
- Labelled dimensions (red): Ø50.24 (outer circle), Ø11.41 (one planet circle), Ø20.00 (sun circle, at the bottom of the figure).
- Centre lines from the sun centre to each planet centre. No tooth counts, carrier, fixed member, input or output.

### Fig. 12, p. 41
Caption: "Assembly condition in constrained gear system Copyright© 2021 Kohara Gear Industry [26]"
- Four gears with teeth drawn. Labels: z1 (top), z3 (bottom), z2 (left and right; two gears). z2 gears are drawn with a bold pitch circle.
- Each z2 meshes z1 and z3. z1 and z3 are not in mesh with each other. Closed mesh loop z1-z2-z3-z2.
- Labelled angles: θ1 (at z1, between the vertical centre line and the line to the left z2 centre, with a tooth-phase line), θ2 (at z3, same construction). Used in eq. (11): z1θ1/180° + z2(180° + θ1 + θ2)/180° + z3θ2/180° = integer.
- Tooth counts not printed as numbers; gears are not dimensioned.

### Fig. 13, p. 41
Caption: "FEA analysis of the load sharing in constrained gear system of portal axle drive [29]"
- ANSYS R14.5 contour plot, "B: Static Structural, Equivalent Stress, Type: Equivalent (von-Mises) Stress, Unit: MPa, Time: 1, 5/17/2015 7:51 PM".
- Four spur gears in a diamond pattern: top, left, right, bottom. Top gear meshes left and right; bottom gear touches left and right.
- Legend bands, as printed (MPa): 21.45 Max, 19.067, 16.684, 14.3, 11.917, 9.5335, 7.1502, 4.7668, 2.3834, 5.9833e-5 (minimum; the rest of the minimum label is covered by the "Max" tag).
- "Max" tag at the mesh between the top and left gears. Yellow-to-red zones at the top-left and top-right meshes. Bottom gear is in the lowest (dark blue) band throughout.
- Scale bar: 0.00 at the left, 50.00 at mid-bar, right end label partly hidden ("?0.00 (mm)"); figure not read for the right end value.
- No per-gear load values printed. Tooth counts not counted (image resolution).

### Fig. 14, p. 41
Caption: "Manufactured prototype gearing for a full planet engagement gear train"
- Photograph. Housing with internal ring teeth, central sun gear with large bore, and a closed row of planets alternating between sun-meshing and ring-meshing positions. Planets have plain bores; no pins or carrier plate installed in the photo. Housing has pockets and slots around the outer rim.
- Planet count and tooth counts: figure not read (perspective and occlusion at the back of the unit hide some planets).

### Fig. 15, p. 41
Caption: "Exploded showcase assembly of the full planet engagement differential developed for TU Sofia Racing team"
- Photograph of an exploded display assembly on a stand. Figure not read for layout: members are not labelled and gear detail is not resolvable at this resolution.
