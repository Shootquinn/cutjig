# Lopez Garcia 2022 - High-Ratio Planetary Gearboxes for Robotics
## Comprehensive Technical Summary

## Citation

Lopez Garcia, P., Varadharajan, A., Crispel, S., Wiklo, M., Vasileiou, G., Lefeber, D., & Verstraten, T. (2022). On the potential of high-ratio planetary gearboxes for next-generation robotics. AGMA 2022 Fall Technical Meeting, paper 22FTMXX (submitted manuscript, "preliminary draft" watermark). American Gear Manufacturers Association. https://www.powertransmission.com/articles/9195-on-the-potential-of-high-ratio-planetary-gearboxes-for-next-generation-robotics

Publisher URL: https://cris.vub.be/ws/portalfiles/portal/86918899/On_the_potential_of_high_ratio_planetary_gearboxes_for_next_generation_robots_vSubmitted.pdf (URL fetched; the VUB repository cover sheet gives the powertransmission.com address as the publication link). The paper number reads "22FTMXX" and the ISBN reads "XXX-X-XXXXX-X" in the manuscript; both are placeholders. DOI: none stated.

Page numbers below are the printed "22FTMXX n" page numbers (printed page 1 = PDF page 3; the PDF has a repository cover sheet and a title sheet before it).

## Metadata

Conference technical paper, submitted manuscript (review/assessment) · Vrije Universiteit Brussel, Robotics & Multibody Mechanics group (Lopez Garcia, Varadharajan, Crispel, Lefeber, Verstraten); Kazimierz Pulaski University of Technology and Humanities (Wiklo); National Technical University of Athens (Vasileiou) · October 2022 (p. 1) · License listed as unspecified on the repository cover sheet.

---

## Abstract

Qualitative comparison of harmonic, cycloidal, conventional planetary and high-ratio planetary gearboxes for collaborative robots. An assessment framework of six key enabling aspects and the gearbox parameters tied to them is applied to published catalog and literature data, followed by a survey of eight planetary or planetary-derived gearbox developments. The paper states that planetary gearboxes have a better starting position for collaborative robotics than for conventional industrial robotics. It contains no new test data, no tooth-count tables and no derived efficiency computation for a specific gearbox.

---

### Background and objective

- Historical framing (p. 2): planetary trains date to a Chinese chariot (about 2000 B.C.) and the Antikythera mechanism (205 to 60 B.C., at least 37 bronze gears).
- Robot-joint market share cited from [3] (p. 2): cycloidal gearboxes in over 75% of industrial-robot joints, especially proximal joints; Harmonic Drives about 20%, typically distal joints; planetary gearboxes in 5 to 7% of the remaining joints.
- Objective (p. 2): apply the assessment framework of [5] to explain a renewed use of planetary gearboxes. Section 1 sets up the framework, Section 2 compares technologies, Section 3 surveys research and products, Section 4 concludes.
- Six Key Enabling Aspects (p. 3): safety, moderate accuracy, high efficiency, manual configuration, noise, affordability.

### Methods and scope

The method is a literature and catalog comparison. Parameters examined (Section 1.2): reduction ratio and torque density; efficiency (starting torque, peak efficiency, Latent-Power-Ratio); backdrivability (backdriving torque); hysteresis and transmission error; manufacturing complexity as an indirect cost measure; NVH, estimated from transmission error. Section 2.2 compares technologies at gear ratios around 100:1 (p. 10). No experiments are reported in this paper.

### Key findings

#### Equations (all printed pages; source symbols)

Eq. (1), p. 4. Latent-Power-Ratio of meshing j:
lambda_j = tau_j * (omega_j - omega_C) / P_In
- tau_j: torque input in meshing j. omega_j: speed input in meshing j. omega_C: speed of the gearbox carrier. The speed difference (omega_j - omega_C) is the speed seen from a non-inertial observer moving with the carrier. P_In: input power to the gearbox. Source credits Chen [17] for the Latent Power concept.

Eq. (2), p. 5. Meshing power loss:
L_j = (lambda_j) * [P_In * mu_m,j * H_v,j]
- L_j: power loss in meshing j. mu_m,j: friction coefficient between the tooth surfaces averaged over the complete contact line-of-action. H_v,j: meshing loss factor depending on the macrogeometry of the gears involved. The text attributes the relation to Ohlendorf's equation [1].

Eq. (3), p. 5. Meshing loss factor:
H_v = (pi / Z_1) * (1/Z_1 +/- 1/Z_2) * (1 - epsilon + epsilon_1^2 + epsilon_2^2)
- Z_k: number of teeth of gear k. epsilon: contact ratio of the meshing. epsilon_1: approach contact ratio. epsilon_2: recess contact ratio. The source prints the +/- sign without stating which sign applies to external and internal meshes.

Eq. (4), p. 5. Reference meshing loss, gear shafts rigidly connected to a fixed housing through bearings (omega_C = 0):
L_ref = [P_In * mu_m,j * H_v,j]

Eq. (5), p. 5:
L_j = (lambda_j) * L_ref
- The source reads lambda_j as a multiplication factor on the meshing losses the same meshing would see in a conventional fixed-housing parallel-shaft gearbox. The sum of the LPRs of all meshings is described as an estimate of the amplification factor of the topology on meshing losses.

Eq. (6), p. 5. Compliance reflected to the motor:
C_mot = d(alpha_mot)/d(tau_mot); C_L = d(alpha_L)/d(tau_L); tau_L ~ i_G * tau_mot; alpha_L ~ (1/i_G) * alpha_mot; therefore C_mot = i_G^2 * C_L
- C_i: mechanical compliance (angular displacement alpha per torque tau). i_G: gear ratio. Subscripts mot and L: motor side and load side.

Eq. (7), p. 5: C_L,Fwd = i_G^2 * C_L (forward compliance, seen from the motor).

Eq. (8), p. 5: C_mot,Bck = (1 / i_G^2) * C_mot (backward compliance, seen from the load).

No equation for gear ratio of a planetary or Wolfrom train, no efficiency formula beyond Eqs. (1) to (5), and no load-sharing equation appears in the paper. Eq. (1) to (5) are given without a worked numerical example.

#### Ratio ranges stated by technology (Section 2.1, pp. 7 to 8; literature values, not computed here)

| Technology | Ratio range | Conditions stated | Page |
|---|---|---|---|
| Harmonic Drive | 30:1 to 160:1 | set by circular-spline tooth count; lower ratios tend to have lower nominal and acceleration torque, up to 3:1 in size for a given load | 7 |
| Pure cycloidal | about 35:1 to 120:1 | outer diameter below 120 mm; speeds above about 8000 rpm for small sizes need a second cycloidal drive and a ring | 7 |
| RV cycloid (spur pre-gearing) | about 40:1 to 170:1 | collaborative-compatible sizes | 7 |
| Differential gearing cycloidal (Onvio) | up to 256:1 | two bonded discs, one ring grounded, rings preloaded for minimum backlash | 7 to 8 |
| Simple planetary gearhead (grounded ring) | theoretical maximum 12:1 [27]; practical 3:1 to 8:1 [28] | beyond these, Hertzian load on the sun gear forces unpractically large gears | 8 |
| Planetary with two-stage White configurations | not given numerically | efficiency-focused two-stage derivation [29]; configurations avoiding internal power recirculation | 8 |

#### Six-link planetary gear trains (PGT), Section 2.1.1 (pp. 8 to 10)

- Salgado and Del Castillo [30]: systematic analysis of planetary configurations with four to six links, ranked by ratio and topological efficiency. Four configurations in Fig. 1 carry ratios 1:144, 1:132, 1:142 and 1:133. The paper states that, compared with a Wolfrom configuration, these have comparable overall dimensions with lower achievable ratios (p. 8).
- Salgado and Del Castillo earlier work [31]: constant reference meshing efficiency of 98% assumed for every gear mesh in every configuration (p. 8). Computed, constant-loss assumption.
- Henriot [32] (1998): pragmatic analysis of configurations with six links. Fig. 3 (the paper's text calls the 1:208 train "Fig. 3"; the printed caption on that drawing reads Figure 2) shows a variation of the conventional gearhead with ratio 1:208 and efficiency "above 96%, according to Henriot's estimations" (p. 9). Computed by Henriot; loss assumption, load and speed not stated in this paper.
- Henriot's high-ratio six-link configurations shown in the figure captioned "Figure 3 - Figure 2" are described as producing high ratios at the cost of low efficiency (p. 9).
- Kapelevich [33], 2013: reviewed practical high-ratio epicyclic configurations; no values given (p. 9).
- Mulzer [34]: systematic review of high-ratio planetary configurations for automotive auxiliary actuation, reference case 10 Nm, 45 mm diameter, 15 mm axial length. The Wolfrom configuration is named as having the most significant potential for high ratios in a compact shape; he built and tested Wolfrom prototypes (p. 9).
- Hoehn and Gwinner [35]: compared three configurations at target ratios 5:1, 25:1 and 125:1. Conventional planetary gearheads were more efficient; configurations with a double ring gear (Wolfrom type) were the most promising alternative (p. 9).

#### Wolfrom, Ferguson and Rossman variants (pp. 9 to 10)

- Wolfrom configuration proposed in 1912 [36]; also called 3K (Russian and Japanese literature) and "compound" gearbox (U.S., multi-stage planets) (p. 9).
- Ferguson [37] and Rossman [38] variants share the ability to produce very high ratios in a compact shape with balanced surface and bending stresses and internal load distribution (p. 9).
- Stated main limitation: a surprisingly low efficiency, which gave the "mystic gearbox" name in Japan [39] (p. 9).
- Fig. 4 labels (p. 10): Wolfrom drawing with Ring A, Ring B, Sun, Carrier; Ferguson variant with Ring A, Ring B, Sun, Carrier; Rossman variant with Ring A, Ring B, Ring A', Sun. Ferguson variant described as based on Ferguson's paradox principle with continuous planet tooth geometry [37].
- No tooth counts, ratio formula or planet counts are given for these three drawings.

#### Efficiency, starting torque, LPR comparison at ratios around 100:1 (Section 2.2, p. 10)

- Starting (no-load) torque: planetary gearboxes below 2% of nominal input torque; Cycloidal and Harmonic Drives about ten times larger, 10% to 20% of nominal torque, up to 27% for some cycloidal designs [5]. Catalog-based; test conditions not given.
- Peak efficiency: conventional planetary gearheads can exceed 90% at ratios over 100:1, particularly in two-stage configurations. For compact, high-torque-density configurations compared in the paper, peak efficiency reaches up to 85% for all three technologies (planetary, cycloidal, harmonic). Source of the values is [5] and catalog data; computed or measured status not stated.
- LPR (Eq. 1) values from [5]: planetary gearboxes and cycloidal drives with a pre-gearing stage, about 30; pure cycloids and Harmonic Drives, about 100 (p. 10).
- Backdrivability: inertia effect is neglected because all compared gearboxes have the same output torque and ratio; backdriving torque of planetary gearboxes is stated to be substantially lower than for cycloidal and Harmonic technologies (p. 10).
- General statement (p. 4): effective efficiency of a robotic gearbox under typical robotic operating conditions falls well below 50%, even when datasheet peak efficiency is close to 85% [5].
- Backdrivability reasoning (pp. 5 to 6): reflected compliance scales with i_G^2 (Eqs. 6 to 8); the paper argues that at low backdriving accelerations, friction (damping) dominates backward compliance over rotor inertia. It cites Matsuki [21] and Lopez [18] as backdrivability tests of Wolfrom-based gearboxes that agree with this reading (p. 6).

#### Hysteresis, transmission error and noise (Section 2.3, p. 11)

- Harmonic Drive lost motion 1 to 3 arc-min (hysteresis plateau); main transmission-error component at twice input frequency; Preissner [40] reports components at 3x input and output frequencies.
- Cycloidal drives: lost motion usually below 1 arc-min; transmission error amplitude typically below 70 arc-sec.
- Conventional planetary: lost motion about 5 to 10 arc-min [47], reducible to 1 to 5 arc-min in precision gearboxes with pre-tensioning at an efficiency penalty.
- Gear bearing drive (Wolfrom-based) [48] analysis: largest transmission-error component caused by output ring gear assembly inaccuracies (3.2 arc-min), then planet-to-ring meshing frequency (1 arc-min); Coulomb dissipation of 2 to 3 Nm measured in [49].
- Noise: Neugart catalog planetary gearheads give a maximum 60 dB sound pressure level at 1 m, 3000 rpm input, no load, i = 5 [47]. Harmonic and cycloidal catalogs give no airborne noise values.

#### Manufacturing complexity (Section 2.4, p. 12)

- Harmonic Drive flexspline: hot-forged, turned, tooth-machined, shot-peened; few components, an assembly advantage.
- Cycloidal: 5-axis CNC machining; sensitive to center-distance deviation. RV cycloid sensitivity analysis [54]: eccentric cam runout has the highest influence on transmission accuracy.
- Planetary: hobbing, shaping, skewing, grinding available; involute geometry is less sensitive to center-distance errors; load sharing among multiple planets is "mainly affected by manufacturing and assembly accuracy of the carrier"; manufacture of stepped planets for some high-ratio configurations is named as the highest manufacturing challenge. No load-sharing factor value given.

#### Survey of gearboxes (Section 3, pp. 12 to 14)

| Item | Stated values | Page |
|---|---|---|
| Melior Motion PSC (3-stage spur) | ratios up to 200:1, efficiency beyond 90% (manufacturer figure [56]); LPR about 3 (estimated by the authors, tooth counts not given); five planets for load sharing; 325 Nm acceleration torque, 100:1 ratio, 5.2 kg | 12 to 13 |
| Orbitless Drive | no ring gear, secondary eccentric carrier; ratios about half those of a conventional planetary gearhead; variant with small tooth-number difference on planets and idlers up to 15:1 | 13 |
| Nidec-Shimpo Traction Drive | up to 30:1; 100 mm outer diameter; peak torque up to 20 Nm; noise 40 to 50 dB | 13 |
| Genesis Robotics Reflex Torque Amplifier | Wolfrom-based, Rossman variant with a large number of planets, injection-molded gears, taped planets, helical teeth; ratios up to 400:1 | 13 |
| IMSystems Archimedes Drive | Rossman-variant topology with toothless rollers | 13 |
| Fujilab Bilateral Drive | Wolfrom-based; ratio 102:1; forward efficiency 89.9%; backdriving efficiency 89.2%; backdriving starting torque 0.016 Nm [5]; in development | 13 |
| NASA Goddard / Northeastern Gear Bearing Drive | Rossman-variant, carrier-less, gear bearings (rolling contacts); in development | 14 |
| Brubotics R2poweR | Wolfrom-based with low-loss tooth macrogeometries; ratio 275:1; load-dependent efficiency 85% with 3D-printed plastic gearwheels; backdriving torque below 1 Nm for a steel rapid-prototyped prototype [18] | 14 |

No tooth numbers, planet counts, assembly conditions, planet tilt, floating members or bearing arrangements are stated for any of the above. Load, speed and loss assumptions behind the 85% R2poweR figure are not given in this paper.

### Limitations

- The manuscript is a preliminary draft with placeholder paper number and ISBN (pp. 1, cover).
- No new measurements; values are from catalogs and from the authors' earlier work [5], [18].
- Figure numbering is inconsistent: the text refers to the 1:208 train as Fig. 3 but its caption reads Figure 2; the next figure is captioned "Figure 3 - Figure 2" (pp. 9).
- Eq. (3) prints "+/-" without defining which sign applies to which mesh type (p. 5).
- Conclusion states the analysis "could not provide conclusive evidence" of planetary dominance in future robotics (p. 14).
- Source language: English; read in full. Bibliography (pp. 15 to 17, entries [1] to [59]) was scanned, not summarized; entries [60] onward, if any, are not in the file.

### Topic mapping

- Planetary and Wolfrom ratio ranges: Sections 2.1, 2.1.1 (pp. 8 to 10).
- Efficiency and LPR (Eqs. 1 to 5): Sections 1.2.2, 2.2 (pp. 4, 5, 10).
- Backdrivability (Eqs. 6 to 8): Sections 1.2.3, 2.2 (pp. 5, 6, 10).
- Hysteresis, transmission error, noise: Sections 1.2.4, 2.3 (pp. 6, 11).
- Manufacturing and load sharing mention: Section 2.4 (p. 12).
- Product survey: Section 3 (pp. 12 to 14).
- Load-sharing factors, planet counts for Wolfrom trains, floating members, assembly conditions, planet tilt, bearings: not treated beyond the statements above.

### Figures (none read for values)

| Figure | Page | Caption | Status |
|---|---|---|---|
| Fig. 1 | 8 | Six-link PGT configurations with the ability to provide high gear ratios (reference values given next to each configuration) with good efficiency, according to [30]. Compared to a Wolfrom configuration, these solutions result in comparable overall gearbox dimensions, but the achievable gear ratios are lower (indicated next to the configuration). Labels visible: 1:144, 1:132, 1:142, 1:133. | figure not read |
| Fig. 2 | 9 | Six-link PGT configuration, derived from the conventional gearhead configuration but capable of providing larger gear ratios while maintaining good efficiency, according to [32]. Label visible: 1:208. | figure not read |
| Fig. 3 (captioned "Figure 3 - Figure 2") | 9 | Six-link configurations capable of providing high ratios at the cost of low efficiency [32]. | figure not read |
| Fig. 4 | 10 | The original configuration proposed by U. Wolfrom in 1912, compared to a variant based on Ferguson's paradox principle [37] using continuous planet tooth geometry and to a variant proposed by Rossman in [38]. | figure not read |
| Fig. 5 | 11 | Typical hysteresis curve of a Harmonic Drive transmission including the effect of torsional stiffness (slope of the curve), Coulomb friction (breakaway torques at zero displacement), and lost motion at 0 Nm torque. Figure reworked from [43]. | figure not read |


## Figure reads (Opus, 2026-12-28)

Source: SRC-2, Lopez Garcia et al., "On the potential of high-ratio planetary gearboxes for next-generation robotics," AGMA 22FTMXX (submitted manuscript). PDF 19 pages; paper page numbers are PDF page minus 2. The paper has 5 figures (PDF pp. 10 to 13) and no tables printed as images. The images on PDF pp. 1 to 9 and 14 to 19 are the repository cover logo and page-background artwork; they are not figures.

Diagram convention used in Figs 1 to 3 (stick diagrams, half section above the axis): the bottom horizontal line is the main axis; "= =" marks are shaft bearings; a vertical line is a gear, from its axis to its pitch circle; a short double bar on a vertical line is a mesh point; a short horizontal line with a bracket at mid-height of a planet is the planet pin on its carrier arm; black hatching is ground. Input and output are not labelled in any figure; the end at which a shaft leaves the diagram is given below as drawn.

### Figure 1 (PDF p. 10, paper p. 8)

Caption as printed: "Figure 1 - Six-link PGT configurations with the ability to provide high gear ratios (reference values given next to each configuration) with good efficiency, according to [30]. Compared to a Wolfrom configuration, these solutions result in comparable overall gearbox dimensions, but the achievable gear ratios are lower (indicated next to the configuration)."

Four stick diagrams, each with two single-gear planet stages (stage 1 left, stage 2 right). Planets are single gears on carrier pins. No tooth counts or dimensions. Ratio labels printed next to each diagram.

- Top left, "1:144". Stage 1: sun on the left shaft; planet on a carrier arm; ring at the top. The two rings are joined by one top line and that line is grounded (hatching). Carrier 1 connects along the axis to the stage-2 sun. Carrier 2 leaves on the right shaft. Two simple planetary stages in series with a common fixed ring.
- Top right, "1:132". Stage 1: sun on the left shaft; carrier 1 grounded (hatching on the planet pin line); ring 1 runs down to the axis and connects to the stage-2 sun. Stage 2: ring 2 grounded (hatching, top right); carrier 2 leaves on the right shaft. Stage 1 is a fixed-carrier stage; stage 2 is a fixed-ring stage.
- Bottom left, "1:142". Stage 1: sun on the left shaft; carrier 1 connects along the axis to the stage-2 sun. Stage 2: carrier 2 grounded (hatching on the planet pin line). Ring 1 and ring 2 are joined by one top line, which runs down on the right to the right shaft.
- Bottom right, "1:133". Stage 1: sun on the left shaft; carrier 1 grounded (hatching). Ring 1 runs across the top and down the right side to the right shaft; the stage-2 planet pin line joins this right-side line, so ring 1 and carrier 2 are one member. Ring 2 is drawn as an inner loop: from the stage-2 ring mesh, across, down, and back left to the stage-1 sun column below the stage-1 sun mesh. The stage-2 sun is drawn on the same axis line as the stage-1 sun. As drawn, ring 2 and both suns are on one member; the figure does not resolve which member the inner loop joins. Member connection of ring 2: figure not read (drawing ambiguous at this point).

Paper text beside the figure states that [30] used a meshing efficiency of 98% per contact, constant for all contacts.

### Figure 2 (PDF p. 11, paper p. 9)

Caption as printed: "Figure 2 - Six-link PGT configuration, derived from the conventional gearhead configuration but capable of providing larger gear ratios while maintaining good efficiency, according to [32]."

One stick diagram, ratio label "1:208". No tooth counts or dimensions.

- Stage 1 (left column): planet on a pin that is grounded (hatching), so carrier 1 is fixed. Ring 1 at the top; the top line runs right and down the far right side to the right shaft. The stage-1 sun is on a hollow member just above the axis; this member runs right and rises to become the carrier arm of stage 2. Stage-1 sun and carrier 2 are one member.
- Stage 2 (right, lighter blue): sun on the left shaft (main axis), meshing with the large step of a two-step (compound) planet. The small step of the planet meshes with a ring that hangs from the top line, so ring 2 is joined to ring 1 and to the right shaft. Both planet steps are on one pin on carrier 2.
- Text (paper p. 9): Henriot's configuration, 1:208, efficiency above 96% by Henriot's estimate. The text calls it "Fig. 3"; the figure is numbered Fig. 2.

### Figure 3 (PDF p. 11, paper p. 9)

Caption as printed: "Figure 3 - Figure 2 - Six-link configurations capable of providing high ratios at the cost of low efficiency [32]" (the caption carries both numbers as printed).

Three stick diagrams, no ratio labels, no tooth counts, no dimensions. Each has two single-gear planet columns.

- Left: the shaft from the left rises into a carrier arm that spans both planet columns; a third vertical line from the carrier arm to an axis bearing supports it between the columns. Stage-1 sun is grounded (hatching on the left sun). Stage-2 sun is on the right shaft. The two ring tips at the top are joined by one line and are not grounded (one floating ring meshes both planets).
- Middle: both suns are on the shaft from the left. Carrier 1 is grounded (hatching on the stage-1 planet pin line). Carrier 2 has an arm down to an axis bearing on its left and an arm down to the right shaft. The two ring tips are joined at the top and are not grounded (floating ring).
- Right: both suns are on the shaft from the left. One carrier arm carries both planets, with a support line down to an axis bearing between the columns; the carrier is not connected to a shaft. Ring 1 is grounded (hatching, top left). Ring 2 runs right and down to the right shaft.

### Figure 4 (PDF p. 12, paper p. 10)

Caption as printed: "Figure 4 - The original configuration proposed by U. Wolfrom in 1912, compared to a variant based on Ferguson's paradox principle [37] using continuous planet tooth geometry and to a variant proposed by Rossman in [38]."

Three schematic section drawings (rings purple, carrier and shaft blue, gear teeth hatched; the lower planet in each is drawn with dashed outlines). No dimensions, tooth counts or ratios.

- "Wolfrom": labels Ring A (left), Ring B (right), Sun, Carrier. Sun on a shaft entering from the left. Each planet has two steps of different diameter: the left step meshes the sun and Ring A; the right step meshes Ring B. The block that joins the two steps is drawn purple in the upper planet and light blue in the lower planet. The carrier is two blue side plates, one on each side of the planets; planet pins (light-blue stubs) pass through the right plate. The housing line from Ring A runs to ground hatching at left (Ring A fixed). The housing line from Ring B runs to the right, not grounded.
- "Ferguson Variant": labels Ring A, Ring B, Sun, Carrier. One continuous planet tooth body, the full width of both rings, meshes Ring A and Ring B. The sun (dark outline) meshes the left part of the planet. Carrier side plates on both sides with pins through the right plate. Ring A housing line to ground hatching at left; Ring B housing line to the right, not grounded.
- "Rossman Variant": labels Ring A (left), Ring B (centre, label above), Ring A' (right), Sun. No Carrier label. Each planet has three steps; the left and right steps mesh Ring A and Ring A' and are shown meshing the sun (dark outlines at the sun on the left and right steps); the centre step meshes Ring B. The blocks between steps are purple (upper planet) and light blue (lower planet). Blue vertical bars at both sides are drawn without a label. The sun shaft passes through the full width. Housing lines run from Ring A to the left and from Ring A' to the right; no ground hatching is drawn. Ring B has no housing line. The paper text (PDF p. 16, section 3.7) describes the Gear Bearing Drive as a carrier-less Rossman variant.

### Figure 5 (PDF p. 13, paper p. 11)

Caption as printed: "Figure 5 - Typical hysteresis curve of a Harmonic Drive transmission including the effect of torsional stiffness (slope of the curve), Coulomb friction (breakaway torques at zero displacement), and lost motion at 0Nm torque. Figure reworked from [43]"

Chart. x axis: Torque (N.m), -60 to 60, ticks every 20. y axis: Displacement (deg.), -0.25 to 0.25, ticks every 0.05. One closed hysteresis loop (two branches). Annotations: "Transmission Stiffness (slope)", "Lost Motion" (red double arrow on the zero-torque line), "Coulomb breakaway torques" (two blue dots on the zero-displacement line).

- Loop end points: (-56 N.m, -0.20 deg) and (+57 N.m, +0.20 deg). READ FROM PLOT, ±1 N.m, ±0.005 deg.
- Branch crossings at 0 N.m: upper branch +0.016 deg, lower branch -0.026 deg; lost motion about 0.042 deg (about 2.5 arcmin). READ FROM PLOT, ±0.005 deg on each crossing.
- Coulomb breakaway dots at 0 deg: -3.5 N.m and +5.0 N.m. READ FROM PLOT, ±1 N.m.
- Mean slope end to end: 0.40 deg over 113 N.m, about 0.0035 deg/N.m. Computed from the READ FROM PLOT end points; error follows from the end-point errors (about ±3%).
- Text (paper p. 11): lost motion values for Harmonic Drives around 1 to 3 arcmin.
