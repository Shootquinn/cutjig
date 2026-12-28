# García 2020 - Compact Gearboxes for Modern Robotics: A Review
## Comprehensive Technical Summary

## Citation

García, P. L., Crispel, S., Saerens, E., Verstraten, T., & Lefeber, D. (2020). Compact gearboxes for modern robotics: A review. *Frontiers in Robotics and AI, 7*, Article 103. https://doi.org/10.3389/frobt.2020.00103

Publisher URL: https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2020.00103/pdf

First-page author line: Pablo López García. The first-page citation block writes the surname "Garcia PL".

## Metadata

Review article (Biomedical Robotics section) · Robotics and Multibody Mechanics, Vrije Universiteit Brussel, Brussels, and Flanders Make, Heverlee, Belgium · Received 14 May 2020, accepted 30 June 2020, published 14 August 2020 · Open access (CC BY). Funding: Research Foundation Flanders (FWO) fellowships; EU Horizon 2020 grant 687662 (SPEXOR).

---

## Abstract

Review of compact, constant-ratio gearbox technologies for robots, built on an assessment framework with 12 parameters and a "Latent Power Ratio" (L) that estimates the topological efficiency of a gear train from virtual power. Covers planetary gearheads, a Wolfrom planetary gear train (PGT), strain wave (Harmonic Drive, E-Cyclo), cycloid drives, and six emerging designs (Reflex, Archimedes Drive, NuGear, Bilateral Drive, Gear Bearing Drive, Galaxie Drive). Benchmark case: acceleration torque above 100 Nm and ratio above 1:100. Data are manufacturer catalog values and published figures; no measurements by the authors. The 20-page PDF does not contain Annex I (latent power ratio calculations), which is in the online supplementary material.

---

### Background and objective

- Robots in physical human-robot interaction (pHRI) trade payload, accuracy and speed for flexibility and safety (p. 1, p. 6, Fig. 1). The gearbox sets reflected inertia (motor inertia scaled by the square of the ratio), backlash, friction and backdrivability (p. 3).
- Prior gearbox models in motor-gearbox selection literature are mostly ideal-ratio models with oversimplified efficiency and no torsional stiffness or lost motion (p. 2).
- Objective: describe the underlying principles, strengths and limits of available compact gearbox technologies, and give a framework that can rank them for pHRI (p. 2).
- Assessment parameters (p. 7): transmission ratio; acceleration and nominal output torques; weight; shape (diameter x length); acceleration and nominal torque-to-weight; efficiency (peak value and subjective dependency on speed and torque); topological efficiency (latent power ratio); no-load forward and backdriving starting torque as percent of nominal input torque; load-independent losses; lost motion; maximum input speed; torsional rigidity.
- Benchmark use case (p. 7): acceleration torque above 100 Nm, gear ratio above 1:100.
- Noise and cost are excluded from the framework (p. 17-18).

### Methods and scope

Literature and catalog review. Gearboxes in the tables come from manufacturer catalogs and brochures (Wittenstein, Neugart, ZF via Looman 1996, Harmonic Drive, Sumitomo, Nabtesco, Spinea, Genesis Robotics, IMSystems, Fujilab) (p. 7-13). Values marked with an asterisk are extrapolated or approximated, with detail in Annex I (not in the PDF). "()" in the tables marks a value not available. Scope is limited to constant-ratio gearboxes; variable transmissions are named as promising and excluded (p. 6).

Loss classification (p. 4), after Talbot and Kahraman (2014): load-dependent (mechanical) losses from sliding and rolling in gear contacts and bearings; load-independent (spin) losses from interaction of rotating parts with air, oil or a mixture. The authors characterize efficiency by three quantities: load-dependent losses, no-load starting torque as a percent of nominal torque (used as a proxy for load-independent losses), and latent power ratio (p. 5).

### Key findings

#### Equations (all unnumbered in the source)

1. Kinematic and torque ratio with losses (p. 4):
   ω_In / ω_Out = i_K = -η i_τ = -η (τ_Out / τ_In)
   - ω_In, ω_Out: input and output speeds; i_K: kinematic transmission ratio, fixed by tooth numbers; i_τ: torque ratio, equal to the inverse of i_K with opposed sign for a lossless gearbox; τ_Out, τ_In: output and input torques; η: system efficiency.
   - Losses reduce the absolute value of the torque ratio in proportion to η, since i_K stays locked by tooth numbers.
2. Reference gearbox with one meshing and L = 1 (p. 4):
   P_loss = P_IN * (1 - η_m)
   - P_IN: input power; η_m: efficiency of a single meshing contact.
3. System efficiency of the ideal reference gearbox (p. 5):
   η_sys,ideal = (P_IN - P_Loss) / P_IN = η_m = 99%
4. Total losses with latent power ratio L (p. 5):
   P_loss,L ≈ P_IN * L * (1 - η_m)
5. System efficiency with latent power ratio L (p. 5):
   η_sys,L = (P_IN - P_Loss,L) / P_IN ≈ L * η_m + (1 - L)

Definitions (p. 4): Virtual power is power measured in a moving, non-inertial frame of reference (Chen and Angeles, 2006). Latent power (Yu and Beachley, 1985) is virtual power with the reference frame on the carrier element of the gearbox. Virtual power ratio is the ratio of virtual power to power generated by an external torque applied at a link. Latent Power Ratio of a topology is the ratio of the sum of the latent powers in all meshings to the power input to the gearbox. Large L indicates a strong tendency to generate large meshing losses. Meshing loss is approximately proportional to the product of the relative speed of the two geared elements and the torque transferred through the meshing (Niemann et al., 1975), so high loss appears where a mesh carries high speed and high torque together (p. 4).

Worked values (computed, loss assumption: single generic η_m = 99% in all meshings; the efficiency of each meshing is the same in every contact; load and speed not specified), p. 4-5:
- L = 1: η_sys = 99%.
- L = 50: η_sys,L ≈ 50%. The authors state that accumulated losses in early meshings reduce the virtual power reaching later meshings, so the efficiency falls slightly less steeply with L; a realistic value for L = 50 is 55 to 60%.
- L = 100: a system efficiency above 70% requires average meshing efficiency above 99.5%.
- The simplified method neglects the effect on losses of the torque reduction; the calculation for each configuration is in Annex I (p. 5; Annex I not in PDF).
- Gear meshes alone can exceed 98% efficiency; optimized meshings are frequently above 99% (p. 4).

#### Planetary and Wolfrom gear trains (p. 6-7, 9, 11-16)

- Two strategies for high ratio with planetary gear trains: several stages of conventional high-efficiency planetary gearheads (heavy and bulky), or compact PGT configurations such as the Wolfrom, which give high ratio in compact shape but high losses from high virtual power (p. 7).
- Wolfrom PGT: invented by Wolfrom (1912); used in the ZF RE series for industrial robots; production discontinued in the 1990s; the only commercial use of non-conventional PGT configurations named by the authors (p. 7). Fig. 3 gives its topology: input sun S, planets P, carrier C, two ring gears Ra (fixed) and Rb (output).
- Maximum ratio per stage: Wittenstein is closer to the feasibility limit set by contact avoidance of neighboring planets; Neugart PLE uses a more restrictive approach (PLFE series reach 1:100 only in two stages by this approach) and needs three stages for 1:100, giving a less compact, less efficient solution, but reaches up to 1:512 without fundamental changes in weight, size or efficiency (p. 7).
- Gearheads weigh about 4 kg in the benchmark class; gearhead efficiencies are above 90%, with low sensitivity to operating conditions and very low no-load starting torque (p. 7).
- PGT maximum input speeds reach 8,500 rpm; lost motion is the largest of the conventional gearboxes, 4 to 6 arcmin; backlash reduction by pre-loading lowers efficiency (p. 7).
- Five of the six emerging gearboxes studied are Wolfrom-based (p. 17).
- Wolfrom with profile-shift optimization: the Fujilab Bilateral Drive reached, for a 1:102 ratio, forward efficiency 89.9% and backdriving efficiency 89.2%, no-load starting torque in backdriving direction 0.016 Nm at about 50 mm outer diameter (Kanai and Fujimoto, 2018), p. 14-15. The strategy equalizes the approach and recess ratios through the profile-shift coefficients (Fujimoto and Kobuse, 2017; Hori and Hayashi, 1994), p. 15-16. Fig. 9.
- Gear Bearing Drive (Northeastern University, from NASA Vranish concepts): carrier-less Wolfrom with rolling contacts (gear bearings) per pair of meshing gears at pitch diameter, reducing the load on the gearbox bearings (p. 16). Metal prototype at 1:40: measurements of stiffness, friction and kinematic error; no-load torque in line with the Fujilab result (0.0165 Nm at about 100 mm outer diameter) (Brassitos and Jalili, 2018; p. 16). Preliminary combined motor-gearbox efficiency measurements at a 1:264 ratio, which did not correlate well with the calculated latent power ratio of 196 (p. 16). Efficiency of the newer prototypes unconfirmed. Fig. 10.
- Reflex (Genesis Robotics): Wolfrom with multiple smaller planets, split reaction ring gear (Rossman 1934; Tomcyk 2000), output ring split to ease assembly with helical teeth, tapered planets suspected by the authors to enable pre-load, zero backlash claimed by the company, injection-molded plastic; ratios from below 1:30 up to 1:400; no independent test or efficiency data, so Table 4 gives only L (p. 11). Fig. 6.
- Archimedes Drive (IMSystems): Wolfrom topology with split reaction ring gear in some designs and Flexroller planets (roller contact in place of tooth contact); controlled roller deformation enables torque transfer without slip; roller deformation and manufacturing tolerances must be tightly controlled; company states maximum efficiencies around 80%; no starting torque or load-independent loss data (p. 12-14). Fig. 7.
- NuGear (STAM s.r.l.): nutating gearbox, analyzed as an equivalent two-stage Wolfrom PGT with the carrier as input, each stage resembling one stage in Barbagelata et al. (2016). For ratio 1:100 with balanced 1:10 per stage, Annex I gives L = 32. No public performance data; the authors give a preliminary analysis only (p. 14). Fig. 8.
- Galaxie Drive (Wittenstein Galaxie): teeth carrier with radially moving teeth engaged with a circular spline, rotated by a polygon shaft; the authors class its topology as KHV equivalent to the strain wave drive, so large L is expected; Wittenstein representatives state peak efficiencies above 90%; no datasheet available; efficiency effect of the radial tooth movement could not be estimated (p. 16-17). Fig. 11.

#### Table 1 - Planetary gear train solutions (p. 9)
Values as printed. Letters in parentheses after the latent power ratio (GH, SGH, WG) are topology codes; the PDF text does not define them (Annex I not in PDF).

| Parameter | Wittenstein (2020) Alpha SP+075MF | Neugart (2020) PLE 080 | Looman (1996) ZF RG350 |
|---|---|---|---|
| Transmission ratio | 1:100 (2 stages) | 1:100 (3 stages) | 1:-76 (2 stages), printed with a minus sign |
| Accel. / nominal torque | 105 / 84 Nm | 192 / 120 Nm | 500* / 350 Nm |
| Weight | 3 kg | 3.1 kg | 6.4 kg |
| Shape | Ø95 x L120 mm | Ø80 x L168 mm | Ø160 x L90 mm |
| Torque-to-weight | 35 / 28 Nm/kg | 62 / 39 Nm/kg | 78 / 55 Nm/kg |
| Efficiency, dependency | 94%, low (speed and torque) | 92%, low (speed and torque) | 84%, low (speed and torque) |
| Latent power ratio | 3.6 (GH, SGH) | 4.7 (GH, SGH) | 36.8 (WG) |
| No-load starting torque | 0.5%* | 0.7%* | 1.5%* |
| Load-independent losses | 5.5% | 7.5% | 14.5% |
| Lost motion | 4-6 arcmin | <11 arcmin | () |
| Max input speed | 8,500 rpm | 7,000 rpm | 5,000 rpm |
| Torsional rigidity | 10 Nm/arcmin | 8 Nm/arcmin | () |

Source of values: manufacturer catalogs and Looman (1996), via the authors; asterisk = extrapolated or approximated (Annex I). The RG350 is described as over-dimensioned for the benchmark (p. 7).

#### Strain wave gearboxes (p. 8-10)

Flexspline, circular spline and wave generator (Fig. 4, topology "KHV"). Peak efficiencies are lower than gearheads and close to the RG350; efficiency is strongly sensitive to operating conditions; average efficiency drops below 40 to 50% at low torque and high speed (López-García et al., 2019b). Large load-independent losses and no-load starting torque; large L (101). Lost motion below 1 arcmin. Maximum input speed formerly limiting; now up to 7,500 rpm (p. 8-9). Best torque-to-weight ratios among analyzed technologies (p. 8).

#### Table 2 - Strain wave solutions (p. 10)

| Parameter | Harmonic Drive (2014) CSD-25-160-2A | Harmonic Drive (2014) CSG-25-160-2UJ-LW | Sumitomo (2020) E-Cyclo |
|---|---|---|---|
| Transmission ratio | 1:100 | 1:100 | 1:100 |
| Accel. / nominal torque | 123 / 47 Nm | 204 / 87 Nm | 157 / 67 Nm |
| Weight | (0.24 kg)^a | 1.1 kg | 1.6 kg |
| Shape | (Ø85 x L20 mm)^a | Ø107 x L52 mm | Ø95 x L58 mm |
| Torque-to-weight | (500 / 195 Nm/kg)^a | 208 / 79 Nm/kg | 98 / 42 Nm/kg |
| Efficiency, dependency | 75%, high (speed and torque) | 84%, high (speed and torque) | 70%, high (speed and torque) |
| Latent power ratio | 101 (SW) | 101 (SW) | 101 (PC) |
| No-load starting torque (forward / reverse) | 17 / 20% | 10 / 13% | 45% / () |
| Load-independent losses | 22% @ 500 rpm, nominal torque | 18% @ 500 rpm, nominal torque | 30% @ 500 rpm, nominal torque |
| Lost motion | <1 arcmin | <1 arcmin | <1 arcmin |
| Max input speed | 7,500 rpm | 7,500 rpm | 6,500 rpm |
| Torsional rigidity | 9-17 Nm/arcmin | 9-17 Nm/arcmin | 11-16 Nm/arcmin |

^a Unit not suitable as a standalone gearbox; needs structural support provided by the host device, which affects the listed values (table footnote). Asterisk values extrapolated or approximated (Annex I).

#### Cycloid drives (p. 9-11)

Eccentric input motion drives a large planet wheel, converted back to output rotation (Fig. 5). Torque capacity and impact load resistance are the strengths; torsional rigidity is the largest of the analyzed technologies. Peak efficiency is larger than strain wave and close to PGT, but strongly dependent on operating conditions (Mihailidis et al., 2014). No-load starting torque and L are large, similar to strain wave. Input speed is limited by the large, heavy cam wheel, so typical designs use two planets 180 degrees apart; hybrids with a PGT pre-gearing stage improve efficiency and input speed range. Torque ripple results from the cycloid tooth profile needed to avoid interference and sensitivity to center-distance variations; involute-tooth variants reduce it. Cycloid drives cover over 60% of the robotic gearbox market (WinterGreen Research, 2018) (p. 10).

#### Table 3 - Cycloid drive solutions (p. 12)

| Parameter | Nabtesco (2018) RV-25N | Spinea (2017) TwinSpin TS110 | Sumitomo (2017) Fine Cyclo F2C-T155 | Sumitomo (2017) Fine Cyclo F2C-A15 |
|---|---|---|---|---|
| Ratio | 1:108 | 1:119 | 1:118 | 1:89 |
| Accel. / nominal torque | 612 / 245 Nm | 244 / 122 Nm | 417 / 167 Nm | 335 / 111 Nm |
| Weight | 3.8 kg | 3.8 kg | 4.8 kg | 2.7 kg |
| Shape | Ø133 x L62 mm | Ø110 x L62 mm | Ø126 x L68 mm | Ø126 x L60 mm |
| Torque-to-weight | 161 / 64 Nm/kg | 64 / 32 Nm/kg | 87 / 29 Nm/kg | 124 / 41 Nm/kg |
| Efficiency, dependency | 87%, high (speed and torque) | 74%, high (speed and torque) | 87%, high (speed), medium (torque) | 87%, high (speed and torque) |
| Latent power ratio | 33.8* (CG) | 120 (PC) | 29.2* (CG) | 90 (PG) |
| No-load starting torque | 16% (@ 500 rpm) | 19 / 27% | 23% (@ 500 rpm) | 64 / 67% |
| Load-independent losses | 13% | 25% | 13% | 13% |
| Lost motion | 1 arcmin | <1 arcmin | <0.75 arcmin | <1 arcmin |
| Max input speed | () | 4,500 rpm | 8,500 rpm | 5,600 rpm |
| Torsional rigidity | 61 Nm/arcmin | >22 Nm/arcmin | 25-41 Nm/arcmin | 15-28 Nm/arcmin |

Nabtesco RV and Sumitomo Fine Cyclo T-series include a pre-gearing conventional PGT stage; payload capability exceeds the benchmark requirement and weights are large (p. 9). Asterisk values extrapolated or approximated (Annex I).

#### Table 4 - Emerging technologies (p. 13)

| Parameter | Genesis Reflex | IMSystems Archimedes Drive | Fujilab Bilateral Drive |
|---|---|---|---|
| Achievable ratio | 1:30 (up to 1:400) | 1:100 (up to 1:500) | 1:96 () |
| Accel. / nominal torque | 87 / 44 Nm | 125 / 100 Nm | 120 / () Nm |
| Weight | 0.76 kg | 1.1 kg (embedded solution) | 1.3 kg |
| Shape | Ø160 x L54 mm | Ø1500 x L80 mm | Ø94 x L62 mm |
| Torque-to-weight | 115 / 58 Nm/kg | 113 / 91 Nm/kg | 92 / () Nm/kg |
| Efficiency, dependency | () | () | 90%, low (torque and speed) |
| Latent power ratio | 22 (80 for 1:100) (WG) | 80 (WG) | 21 (WG) |
| No-load starting torque | () | () | <0.1% |
| Load-independent losses | () | () | 1%* |

The text states 1:102 for the Fujilab drive (p. 14) while Table 4 prints 1:96; both as printed.

#### Other stated findings

- Frictional properties in a planetary gearbox with Coulomb friction dominate efficiency at high transmission ratios (Dresscher et al., 2016, as cited on p. 2).
- Torque-to-weight: strain wave 208/79 Nm/kg (CSG-25-LW, accel/nominal) is the highest of the benchmark entries (Table 2); the Discussion states strain wave designs have the best ratios (p. 8, p. 16-17).
- Discussion conclusions (p. 16-18): strain wave drives suit cobots but efficiency is maximized by reducing operation at low torque and speed; cycloid drives offer accuracy at acceptable efficiency despite high L, with pre-gearing needed for high input speed; Planetary gearheads cannot reduce backlash while keeping good performance and torsional stiffness; Wolfrom topology is promising for lightweight high-ratio drives if topological efficiency, meshing efficiency (profile shift) or rolling contacts improve.
- Efficiency values in Tables 1 to 4 are given as a single value with a qualitative dependency on speed and torque; the load, speed and measurement method are not stated in the PDF.

### Limitations

Stated by the authors: noise and cost not assessed (p. 17-18); no independent test data for the Reflex, Archimedes, NuGear and Galaxie; Table 4 and Annex I values partly extrapolated; latent power ratio neglects the torque-reduction effect on losses (p. 5); the simplified efficiency estimate assumes a single η_m = 99% for all meshings (p. 4-5); the RG350 and the Harmonic CSD-25-2A are not directly comparable to the benchmark (p. 7, Table 2 footnote); variable-ratio transmissions excluded (p. 6); a simple selection table was not achieved (p. 17).

### Topic mapping

- Gear ratio and efficiency equations: p. 4-5 (equations 1 to 5 above).
- Latent power ratio, virtual power: p. 4-5; L values for specific gearboxes in Tables 1 to 4 (p. 9, 10, 12, 13); NuGear L = 32 (p. 14); Gear Bearing Drive L = 196 (p. 16).
- Wolfrom planetary topology and high-ratio planetary gear trains: p. 7, 11-16.
- Planet count, load sharing, floating members, assembly conditions, planet tilt, bearing arrangement: not treated as analysis topics. Mentions: multiple smaller planets in the Reflex with a split ring and helical teeth to ease assembly (p. 11); Gear Bearing Drive rolling gear bearings reduce bearing radial load (p. 16); planet contact avoidance limits ratio per stage (p. 7); two planets 180 degrees apart in cycloid drives (p. 10).
- Backlash, lost motion, torsional rigidity: Tables 1 to 3, p. 5, p. 7, p. 17.
- Not in the PDF: Annex I, supplementary material; topology codes (GH, SGH, WG, SW, PC, CG, PG, KHV) are used in tables and figures and defined only there.

### Figures

All figure contents "figure not read". Captions as printed.

- Fig. 1 (p. 6): A graphical description of the transition of the main task objectives from machines through industrial robots and Cobots, up to human operators. Figure not read.
- Fig. 2 (p. 6): Internal arrangement of a Neugart gearhead indicating its main elements, adapted from Neugart (2020) with permission. Includes a schema of its underlying topology. Figure not read.
- Fig. 3 (p. 8): Internal arrangement of a ZF's RG Series Wolfrom PGT for robotic applications adapted from Looman (1996). Includes a schema of its underlying topology. Figure not read.
- Fig. 4 (p. 9): Internal configuration of a Harmonic Drive CSG gearbox (left), adapted from Harmonic Drive (2014), and an E-Cyclo gearbox (right), adapted from SUMITOMO (2020). Schema of the KHV topology used for latent power ratio calculations in Annex I. Figure not read.
- Fig. 5 (p. 11): Internal configuration of a SUMITOMO Fine Cyclo F2C-A15 and a Fine Cyclo F2C-T155 cycloid drive identifying main elements, adapted from SUMITOMO (2017). Includes a schema of the underlying topologies. Figure not read.
- Fig. 6 (p. 12): Internal configuration and main elements of a Reflex gearbox adapted from GENESIS Robotics (2020). Includes a schema of its underlying topology. Figure not read.
- Fig. 7 (p. 13): Internal configuration of the Archimedes Drive with a detail showing its Flexroller planets, adapted from IMSystems (2019). Includes a schema of its underlying topology. Figure not read.
- Fig. 8 (p. 14): Internal configuration of a two-stage NuGear gearbox for the version with opposed planet contacts, adapted from CAxMan (2020). Includes a schema of its underlying topology. Figure not read.
- Fig. 9 (p. 15): Internal configuration of a Bilateral Drive, a highly efficient gearbox capable of achieving 1:102 gear ratios using a Wolfrom topology, courtesy of Yasutaka Fujimoto. Figure not read.
- Fig. 10 (p. 15): Internal configuration of the Gear Bearing Drive, including the embedded brushless motor, adapted from Brassitos and Jalili (2017). Right: the underlying Wolfrom topology with a split reaction ring. Figure not read.
- Fig. 11 (p. 17): Detail of the teeth engagement of a Galaxy DF gearbox adapted from Schreiber (2015). Includes a schema of the underlying KHV topology. Figure not read.


## Figure reads (Opus, 2026-12-28)

Source: SRC-13, López García P, Crispel S, Saerens E, Verstraten T, Lefeber D (2020), "Compact Gearboxes for Modern Robotics: A Review", Front. Robot. AI 7:103, doi 10.3389/frobt.2020.00103. File `context/literature/pdfs/garcia-2020-compact-gearboxes-robotics.pdf`, 20 pages.

Inventory: 11 figures (Figures 1 to 11), 4 tables (Tables 1 to 4). Tables 1 to 4 (pages 9, 10, 12, 13) are text-layer tables, not images; outside the brief, not read here. Annex I (latent power ratio calculations, referenced by every table and by Figure 4) is in the online supplementary material and is not in this PDF. None of the 11 figures is a chart: no axes, curves or plotted values. Schema colour convention in all figures: red = ring, green = planet, blue = sun/input, black = carrier or eccentric/wave generator; hatching = member fixed to ground.

### Figure 1, page 6
Caption: "A graphical description of the transition of the main task objectives from machines through industrial robots and Cobots, up to human operators."
Shows: icons of a machine tool, an industrial robot arm, a cobot arm and a human worker, over three arrows: Accuracy to Flexibility, Payload to Dexterity, Speed to Workspace. No gear content, no values.

### Figure 2, page 6
Caption: "Internal arrangement of a Neugart gearhead indicating its main elements, adapted from Neugart (2020) with permission of © Neugart GmbH. It includes also a schema of its underlying topology."
Left, cutaway render, labels: Ring, Planet, Carrier, Input. Ball bearings visible at both ends of the carrier.
Right, schema, one stage:
- Sun: Input "S" (blue), on the axis.
- Planet "P" (green), one gear, meshes with S and with the ring.
- Ring "R" (red), hatched: fixed.
- Carrier "C" (black), a closed frame around the planet; planet on carrier pins. Carrier stub on the right side of the axis: output.
- No dimensions or tooth counts.

### Figure 3, page 8
Caption: "Internal arrangement of a ZF's RG Series Wolfrom PGT for robotic applications adapted from Looman (1996) with permission of © 1998 Springer-Verlag Berlin Heidelberg. It includes also a schema of its underlying topology."
Left, schema:
- Input "S" (blue sun) on the axis.
- Planet "P" (green), stepped: two gear sections on one body. The left section meshes with S and with Ring "Ra"; the right section meshes with Output "Rb".
- Ring "Ra" (red), hatched: fixed.
- Output "Rb" (red), second ring, not hatched, carries an output flange drawn to the right.
- Carrier "C" (black): holds the planets on pins; no external connection drawn (carrier floats).
Right, section drawing (hatched): letter labels C, 1, 2, 3, 4, 5, A, B, S. The caption and text give no legend for these labels; label identities not read. Visible features without legend: hollow input shaft with internal spline at lower left, a small helical pinion on it, long helical planet gears with two tooth sections, deep-groove ball bearings at the left and right of the planets, a large-diameter bearing with square-section rolling elements at the outer flange (two locations, top and bottom), a central bore (label B area). No dimensions or tooth counts printed.

### Figure 4, page 9
Caption: "Internal configuration of a Harmonic Drive CSG gearbox (left), adapted from Harmonic Drive (2014) with permission of © 2019 Harmonic Drive SE, and a E-Cyclo gearbox (right) adapted from SUMITOMO (2020) with permission of © 2020 Sumitomo Drive Germany GmbH. The schema of their underlying KHV topology, used to develop its Latent Power Ratio calculations in Annex I, is also included."
Left, section drawing, labels: Circular Spline, Cross roller bearing, Output flange, Wave Generator, Flexspline. Flexspline is a cup shape joined to the output flange; the cross roller bearing is between the circular spline and the output flange; the wave generator is on the axis with ball bearings at its rim inside the flexspline teeth.
Middle-left schema (Harmonic Drive):
- Circular Spline "R" (red), hatched: fixed.
- Flexspline "P" (green), cup from the axis out to teeth that mesh with R.
- "G" - Wave Generator (black), on the axis, bears inside the flexspline teeth. Input/output not labelled in the schema; from the section drawing the flexspline is on the output flange.
Middle-right schema (E-Cyclo):
- Circular Spline "R" (red), hatched: fixed.
- Flexspline "P" (green), drawn as an arm with a round joint symbol at the axis and a second round joint at the tooth rim.
- "G" - Wave Generator (black), on the axis.
Right, cutaway render of the E-Cyclo, no labels.
No dimensions or tooth counts.

### Figure 5, page 11
Caption: "Internal configuration of a SUMITOMO Fine Cyclo F2C-A15 and a Fine Cyclo F2C-T155 cycloid drives identifying its main elements, adapted from SUMITOMO (2017) with permission of © 2017 Sumitomo Cyclo Drive Germany GmbH. It includes also a schema of its underlying topologies."
Top, F2C-A15 render, labels: Main Bearing, Planet Wheel, Bearing, Eccentric Shaft, Output Flange, Ring, Sealing.
Top schema:
- Eccentric Shaft "C" (black), on the axis with a step (eccentric).
- Planet Wheel "P" (green, hatched-tooth symbol), on the eccentric, meshes with the ring; a green bracket from the planet wheel leads to the right: output.
- Ring "R" (red), hatched: fixed.
Bottom, F2C-T155 render, labels: Main Bearing, Carrier, Input Shaft, Planet Wheel, Fixation Bolt, Output Flange, Ring, Sealing.
Bottom schema:
- Input "S" (blue sun) on the axis.
- Carrier "C" (black): frame with two crank pins; each pin has a step (eccentric) where it passes through the planet wheel.
- Planet Wheel "P" (green), driven by the crank pins, meshes with the ring.
- Ring "R" (red), hatched: fixed.
- "Output" (green label): a green vertical bar on the left side of the planet wheel, joined at top and bottom at the crank-pin steps.
- No dimensions or tooth counts.

### Figure 6, page 12
Caption: "Internal configuration and main elements of a Reflex gearbox adapted from GENESIS Robotics (2020) with permission of © 2019 Genesis Robotics. It includes also a schema of its underlying topology."
Left, exploded render, labels: Stationary Ring Gear (Integrated Bearings) Ra (two, one at each end), Centre Output Gear Rb (two labels on one part), Sun Gear (Input), Planet Gear P. Planets are long, with tapered (conical) tooth sections; the internal teeth on Ra and Rb are tapered to match.
Right, schema:
- Sun (Input) (blue), on the axis.
- Planets (green), each with three tooth sections: two outer sections Pa mesh with the two Ra rings, one centre section Pb meshes with Rb. Sun meshes the planets.
- Ra (red), two rings, hatched: fixed (split reaction ring).
- Rb (red), centre ring, not hatched; arrows labelled "Centre Output" at top and bottom.
- No carrier drawn.
- No dimensions or tooth counts.

### Figure 7, page 13
Caption: "Internal configuration of the Archimedes Drive with a detail showing its Flexroller planets adapted from IMSystems (2019) with permission of © 2019 Innovative Mechatronic Systems B.V., with a schema of its underlying topology."
Left, cutaway render of a round housing with roller planets visible; no labels.
Lower right, detail of one Flexroller planet: hollow cylinder with two diameter sections and grooves; no labels or dimensions.
Upper right, schema:
- S (blue sun), on the axis.
- Planets (green), each with two sections: Pa meshes with Ra, Pb meshes with Rb. S contacts the Pa section.
- Ra (red), hatched: fixed.
- Rb (red), not hatched: output (not labelled as output).
- No carrier drawn.
- No dimensions or tooth counts.

### Figure 8, page 14
Caption: "Internal configuration of a two-stage NuGear gearbox for the version with opposed planet contacts adapted from CAxMan (2020) with permission of © Stam S.r.l. It includes also a schema of its underlying topology."
Upper left, render, labels: In, P, H, Pa, Pb, Out. Bevel (face) gear rings with large teeth: P (blue), H (orange), Pa/Pb (green), Out (magenta).
Lower left, nutating schema: In (yellow) shaft with an inclined end; P (blue) inclined bevel member on it; H (red) fixed bevel ring, hatched; black shaft along the axis; Pa/Pb (green) double-cone member; Out (magenta) bevel member to the right.
Right, equivalent planetary schema (text: "an equivalent PGT configuration"):
- In (yellow): carrier input, carries planet P (blue) on a pin.
- P (blue) meshes with H (red, hatched: fixed) and with a black member.
- Black member (no label) carries the green compound planet Pa/Pb on a pin.
- Pa meshes with H; Pb meshes with Out (magenta).
- Out (magenta): output ring.
- No dimensions or tooth counts.

### Figure 9, page 15
Caption: "Internal configuration of a Bilateral Drive, a highly efficient gearbox capable of achieving 1:102 gear ratios using a Wolfrom topology, courtesy of © Yasutaka Fujimoto."
Left, photograph of an aluminium gearbox body with a hex input shaft and a metric ruler (scale 10, 20, 30, mm) in frame. No part labels.
Right, schema:
- S (blue sun), on the axis.
- Planets (green), two sections: Pa meshes with Ra, Pb meshes with Rb. S meshes the Pa section.
- C (black): carrier frame, planets on carrier pins; no external connection drawn.
- Ra (red), hatched: fixed. Label "R- GND" under the schema.
- Rb (red), not hatched: output (not labelled as output).
- Ratio 1:102 from caption. No dimensions or tooth counts.

### Figure 10, page 15
Caption: "Internal configuration of the Gear Bearing Drive, including the embedded brushless motor adapted from Brassitos and Jalili (2017) with permission of © 2017 American Society of Mechanical Engineers ASME. On the right the underlying Wolfrom topology with a split reaction ring is also shown."
Left, cutaway render, labels: Omni Seal; Bearingless Planet Support Structure; Hiperco 50A Sun Gear; Magnetic Plug for Collecting Debris; Back-to-Back Duplex Load Bearing Support; 900:1 Transmission; Encoder/Coil Temperature Feedback; Integral Brushless Motor; 0.5" Thru Hole. The motor is inside the sun gear.
Right, schema:
- M (motor, blue ring with black hub) on the axis; sun (blue bars) on the motor.
- Planets (green), three tooth sections: two outer sections Pa mesh with Ra, centre section Pb meshes with Rb.
- Ra (red), two rings, hatched: fixed (split reaction ring).
- Rb (red), centre ring, not hatched; arrows labelled "Output" at top and bottom.
- No carrier drawn (render label: bearingless planet support).
- Printed ratio label in render: 900:1. Body text on page 16 gives 1:40 (Brassitos and Jalili 2018 prototype) and 1:264 (Brassitos et al. 2013) for other versions. No dimensions or tooth counts in the figure.

### Figure 11, page 17
Caption: "Detail of the teeth engagement of a Galaxy (R) DF gearbox adapted from Schreiber (2015) with permission of © 2020 Wittenstein Galaxie GmbH. It includes a schema of the underlying KHV topology."
Left, axial-view render, labels 1, 2, 3, 4: 1 outer ring with internal teeth; 2 and 3 a ring of individual radial teeth (dark tooth tips at 2, blue tooth bodies at 3); 4 inner ring of rolling elements around a central bore. Legend from schema: 1 = Circular Spline, 2+3 = Flexspline, 4 = Poligon Shaft.
Right, schema:
- Circular Spline - 1 (red), hatched: fixed.
- Flexspline - 2+3 (green), drawn as an arm with round joint symbols at the axis and at the tooth rim; teeth mesh with 1.
- Poligon Shaft - 4 (black), on the axis, bears inside the teeth.
- No dimensions or tooth counts printed. Individual teeth are countable in the render but no count is printed; not counted.

### Figures not read
None. All 11 figures read. Section-drawing labels in Figure 3 (C, 1 to 5, A, B, S) have no legend in this source; their identities are not read.
