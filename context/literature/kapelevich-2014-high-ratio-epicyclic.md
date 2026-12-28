# Kapelevich 2014 - High Gear Ratio Epicyclic Drives Analysis
## Comprehensive Technical Summary

## Citation

Kapelevich, A. (2014, June). High gear ratio epicyclic drives analysis. *Gear Technology*, journal pp. 62-67. Volume and issue number: unconfirmed in the document (footers show "June 2014" only). https://ik.imagekit.io/agmamedia/gt/issues/0614x/epicyclic_drives.pdf

Publisher URL: https://ik.imagekit.io/agmamedia/gt/issues/0614x/epicyclic_drives.pdf (fetched URL; www.geartechnology.com printed in the footer)

## Metadata

Trade-journal technical article (analysis with numerical examples, no experiments) · Author affiliation printed as AKGears (author biography, p. 67) · June 2014 · Open access as fetched. Printed with permission of the American Gear Manufacturers Association (p. 62). PDF is 6 pages, journal pages 62-67 (page footers). PDF page n = journal page 61+n. All page numbers below are journal pages.

Page-range discrepancy: the source list row gives "pp. 62-64"; the document footers run 62-67.

---

## Abstract

Analysis of one-stage differential-planetary gear arrangements (compound or common planet gears, rotating output ring gear, non-torque-carrying "cage") and two-stage planetary arrangements A and B with joined members. Gives ratio equations, center-distance and pressure-angle relations, tip/tip interference and assembly conditions, and maximum-ratio tables from tooth-number limits. No measured data. Efficiency is stated as a range or a trend, with no computation shown.

---

### Background and objective

- Simple epicyclic stage, stationary ring gear: practical ratio range 3:1 to 9:1. Epicyclic stage with compound planet gears: practical range 8:1 to 30:1 (p. 62).
- Stated objective: analyze and design epicyclic arrangements with extremely high ratios. One-stage differential-planetary with common planets: several hundred to one. One-stage with compound planets: several thousand to one. A special two-stage arrangement: over 100,000:1 (p. 62).
- Conventional two-stage epicyclic ratio usually does not exceed 100:1 (p. 65).
- Reference cited for planetary ratio ranges and efficiency: Refs. 1 and 2 (p. 62-63).

### Methods and scope

Analytical. Equations for ratio, relations between operating modules or diametral pitches, operating pressure angles, interference limits, and assembly. Numerical tables derived by the author's stated assumption h2a = h2b = 1.0 (operating addendum coefficients, p. 63). Scope: one-stage arrangements (Figs. 1-4) and two-stage arrangements A and B (Figs. 5-8). No test data, no load or speed conditions stated for any efficiency figure.

### Key findings

#### One-stage differential-planetary arrangements with compound planet gears (pp. 62-63)

Description (p. 62): the output shaft connects to the second, rotating ring gear. The carrier does not transmit torque and is called a "cage" (supports the planet gears only). Fig. 1a: sun gear 1 engages the portion 2a of the planet gear, which meshes with the stationary ring gear 3a; portion 2b meshes with the rotating ring gear 3b. Fig. 1b: sun gear engages the portion 2b (the portion in mesh with the rotating ring gear), and 2a meshes with 3a.

Symbols for Eqs. 1-2 (p. 62):
- u = gear ratio
- z1 = sun gear number of teeth
- z2a = teeth of the planet gear engaged with the sun gear and stationary ring gear
- z2b = teeth of the planet gear engaged with the rotating ring gear
- z3a = stationary ring gear teeth
- z3b = rotating ring gear teeth

Equation 1, arrangement of Fig. 1a (p. 62):

u = (1 + z3a/z1) / (1 - (z2b z3a)/(z2a z3b))

Equation 2, arrangement of Fig. 1b (p. 62):

u = (1 + (z3a z2b)/(z1 z2a)) / (1 - (z3a z2b)/(z3b z2a))

(The printed form of Eq. 2 is a low-resolution rendering; the grouping above is as read from the page.)

Sign (p. 63): a negative gear ratio means input and output rotate in opposite directions.

Same-center-distance condition (p. 63). Symbols: mw = operating module, DPw = operating diametral pitch (indexes by mesh, e.g. mw12a = sun/2a mesh, mw2a3a = 2a/3a mesh, mw2b3b = 2b/3b mesh).
- Eq. 3 (Fig. 1a): mw12a (z1 + z2a) = mw2a3a (z3a - z2a) = mw2b3b (z3b - z2b)
- Eq. 4 (Fig. 1a, diametral pitch form): (z1 + z2a)/DPw12a = (z3a - z2a)/DPw2a3a = (z3b - z2b)/DPw2b3b
- Eq. 6 (Fig. 1b): mw12b (z1 + z2b) = mw2b3b (z3b - z2b) = mw2a3a (z3a - z2a)
- Eq. 7 (Fig. 1b): (z1 + z2b)/DPw12b = (z3b - z2b)/DPw2b3b = (z3a - z2a)/DPw2a3a

Operating pressure angles, aw = operating pressure angle in the named mesh (p. 63):
- Eq. 5 (Fig. 1a): cos aw2a-3a / cos aw1-2a = (z1 + z2a)/(z3a - z2a). aw1-2a: sun/planet mesh with the stationary-ring planet portion. aw2a-3a: planet/stationary ring mesh.
- Eq. 8 (Fig. 1b): cos aw2b-3b / cos aw1-2b = (z1 + z2b)/(z3b - z2b). aw1-2b: sun/planet mesh with the rotating-ring planet portion. aw2b-3b: planet/rotating ring mesh.

Efficiency statement (p. 63): the pressure angles in the planet/stationary-ring mesh and planet/rotating-ring mesh can be chosen independently in compound-planet arrangements. This allows balancing specific sliding velocities in these meshes to maximize efficiency, "which could be 80-90%, depending on the gear ratio" (Ref. 2). Basis: citation of Ref. 2; no loss assumption, load, or speed given in this article.

Interference limit (p. 63): maximum ratio is limited by possible tip/tip interference of neighboring planet gears. Conditions, nw = number of planets, h2a and h2b = operating addendum coefficients of planets z2a and z2b:
- Eq. 9 (Fig. 1a): z2a = [z1 sin(pi/nw) - 2 h2a] / [1 - sin(pi/nw)]
- Eq. 10 (Fig. 1b): z2b = [z1 sin(pi/nw) - 2 h2b] / [1 - sin(pi/nw)]

Assembly condition (p. 63):
- Eq. 11: (z3a - z3b)/nw = integer

Assembly of compound planets (p. 63): the two parts of a compound planet gear must be angularly aligned. This is typically done by aligning the axis of one tooth of each part, which complicates fabrication. Assembly of such drives requires certain angular positioning of planet gears. The source states these factors increase cost.

Table 1 (p. 63): maximum gear ratio, differential-planetary arrangement with compound planet gears, h2a = h2b = 1.0. Computed (Eqs. 9-10 limit). Sign "+" if input and output rotate the same direction, "-" if opposite.

| Planets nw | Sun teeth z1 | Max ratio |
|---|---|---|
| 3 | 10 | +/-1579:1 |
| 3 | 15 | +/-2857:1 |
| 3 | 25 | +/-5183:1 |
| 4 | 10 | +/-144:1 |
| 4 | 15 | +/-273:1 |
| 4 | 25 | +/-518:1 |
| 5 | 10 | +/-49:1 |
| 5 | 15 | +/-80:1 |
| 5 | 25 | +/-162:1 |

Examples shown (p. 63): Fig. 2, differential-planetary gear actuators with compound planet gears (cross sections and photograph).

#### One-stage arrangement with common planet gears (pp. 64-65)

Description (p. 64): Fig. 1c. A single (common) planet gear 2 engages the sun gear, the stationary ring gear and the rotating ring gear. Specific sliding velocities in the three meshes cannot be equalized, giving a gear efficiency reduction of about 70-84% (Ref. 2). Basis: citation of Ref. 2; no loss assumption, load, or speed given here. Assembly does not require angular positioning of planet gears, and manufacturing cost is significantly lower than for compound planets (p. 64). Example: Fig. 3, actuator with common planet gears.

Operating pressure angles (p. 64), aw1-2 = sun/planet mesh, aw2-3a = planet/stationary ring mesh, aw2-3b = planet/rotating ring mesh:
- Eq. 12: cos aw2-3a / cos aw1-2 = (z1 + z2)/(z3a - z2)
- Eq. 13: cos aw2-3b / cos aw1-2 = (z1 + z2)/(z3b - z2)
- Eq. 14: cos aw2-3b / cos aw2-3a = (z3a + z1)/(z3b - z2) as printed. (Reading of the numerator "z3a + z1" is as printed; the ratio of Eqs. 13 and 12 gives (z3a - z2)/(z3b - z2), which differs from the printed form. Printed form recorded; not resolved.)

Equation 15 (p. 64), ratio with common planets (z1 sun, z3a stationary ring, z3b rotating ring):

u = (1 + z3a/z1) / (1 - z3a/z3b)

Maximum ratio values for common planets (assuming h2a = h2b = 1.0) are given in Table 2 (p. 64 text reference; table printed on p. 65). Table 2 caption prints "compound planet gears"; the text on p. 64 introduces it for the common-planet arrangement. Caption as printed.

Table 2 (p. 65), computed:

| Planets nw | Sun teeth z1 | Max ratio |
|---|---|---|
| 3 | 10 | +/-405:1 |
| 3 | 15 | +/-767:1 |
| 3 | 25 | +/-1432:1 |
| 4 | 10 | +/-59:1 |
| 4 | 15 | +/-101:1 |
| 4 | 25 | +/-198:1 |
| 5 | 10 | +/-20:1 |
| 5 | 15 | +/-32:1 |
| 5 | 25 | +/-70:1 |

#### Planet forces, cage, and cage-free arrangements (pp. 64-65)

- Tangent forces on planet teeth from the stationary and rotating ring gears are unbalanced because they lie in different parallel planes and have opposite directions (p. 64-65). A sturdy planet cage is required to avoid severe planet gear mesh misalignment (p. 65).
- Some drives use differential-planetary arrangements with balanced planet tangent forces (Fig. 4, no cage). Triple-compound planets (Figs. 4a, 4b): identical gear profiles on the two end portions, engaged with two identical stationary ring gears; the middle portion has a different profile and engages the rotating ring gear. Fig. 4c: common planet gears engaged with the sun gear, two stationary ring gears, and one rotating ring gear (p. 65).
- These drives typically have no cage and no bearings: the planet forces are balanced and the planets act like roll bearings for radial support of the rotating ring gear (p. 65).

#### Two-stage planetary arrangements A and B (pp. 65-67)

Arrangement A (Fig. 5, Fig. 6; pp. 65-66): sun gears of first and second stages connected together; compound cage supports planets of both stages. In the example gearbox both sun gears connect to the input shaft. First-stage ring gear is stationary (connected to the housing) and engages the first-stage planets. The compound cage contains the first- and second-stage cages joined. The ring gear of the second stage engages the second-stage planets and connects to the output shaft (p. 66).

Arrangement B (Fig. 7, Fig. 8; p. 66): sun gears of both stages joined, and ring gears of both stages also joined. Both sun gears connect to the input shaft. Shafts supporting the first-stage planet gears are connected (for example pressed in) to the gearbox housing. Both ring gears are joined and engage planets of the first and second stages. The second-stage carrier is joined with the output shaft.

Symbols for Eqs. 16-18 (p. 66): z1^I, z1^II = sun gear teeth of 1st and 2nd stages; z2^I, z2^II = planet gear teeth of 1st and 2nd stages; z3^I, z3^II = ring gear teeth of 1st and 2nd stages.

- Eq. 16, arrangement A (p. 66): u = z3^II (z1^I + z3^I) / (z1^I z3^II - z1^II z3^I). Glyph note: the numerator index is low-resolution on the page; the form given here reproduces the Table 4 result (5395:1).
- Eq. 17, arrangement B (p. 66): u = z3^I (z1^II + z3^II) / (z1^II z3^I - z1^I z3^II). Same glyph note; the form given here reproduces the Table 4 result (-5394:1).
- Eq. 18 (p. 66), condition for maximum ratio: |z1^I z3^II - z1^II z3^I| = 1 (denominators of Eqs. 16-17 equal to 1 or -1). Denominator = 1: input and output rotate in the same direction. Less than -1 (as printed): opposite directions.

Planet counts and spacing (p. 66-67): if n_w^I > 1 and n_w^II > 1, Eq. 18 requires irregular angular positioning of planets in one or both stages, so central location angles gamma between planets in one or both stages are not identical (Figs. 6b, 6c, 8b, 8c). Neighboring planets at the minimum central angles must be checked for tip/tip interference. Irregular positioning may unbalance the planetary stage; this must be avoided by carrier assembly balancing. The source points to Ref. 3 (Kapelevich, *Direct Gear Design*, 2013) for the definition of central angles with irregular positioning that provide proper assembly.

Ratio limits (p. 67): practical values are limited only by the ring gear teeth numbers z3^I and z3^II. Unlike conventional two-stage epicyclic gears, the total ratio in arrangements A and B does not depend on the internal gear ratio of each stage, which permits more planets.

Table 3 (p. 67), computed: maximum achievable gear ratio versus ring gear teeth (z3^I and z3^II).

| Ring gear teeth | Max ratio |
|---|---|
| 100 | +/-14,000:1 |
| 200 | +/-66,000:1 |
| 300 | +/-160,000:1 |
| 400 | +/-280,000:1 |

Table 4 (p. 67), computed example, same tooth numbers for A (Fig. 5) and B (Fig. 7):

| Item | Value |
|---|---|
| 1st stage sun teeth | 21 |
| 1st stage planet teeth | 21 |
| 1st stage ring teeth | 62 |
| 1st stage planets | 5 |
| 2nd stage sun teeth | 22 |
| 2nd stage planet teeth | 22 |
| 2nd stage ring teeth | 65 |
| 2nd stage planets | 5 |
| Ratio A | 5395:1 |
| Ratio B | -5394:1 |

Efficiency statement (p. 67): efficiency of these two-stage arrangements is in opposite proportion to gear ratio and is much lower than for conventional two-stage epicyclic arrangements. No numeric efficiency value is given. The stated application area is positioning systems needing very low output RPM and typically not high output torque.

Load-sharing factors: none stated in the source. Floating members, planet tilt, bearings (beyond the cage and bearing-free remarks on pp. 64-65): none stated.

#### Stated applications (p. 67)

One-stage differential-planetary: aerospace drives such as flap actuators, robotic mechanisms. Two-stage: positioning systems with very low output RPM and no high output torque requirement, such as tracking drives of solar batteries or mirrors of solar power stations.

### Figures

All figures: values not read from drawings; "figure not read" for each.

- Fig. 1 (p. 62): "Differential-planetary arrangements." Panels a (compound planet gears), b (compound planet gears), c (common planet gears). Key: 1 sun gear, 2 planet gear, 2a/2b portions of compound planet gear, 3a stationary ring gear, 3b rotating ring gear, 4 planet cage. Figure not read.
- Fig. 2 (p. 63): "Differential-planetary gear actuators with compound planet gears." a) and b) cross sections, c) photograph. Figure not read.
- Fig. 3 (p. 64): "Differential-planetary gear actuator." a) drawing with cross section, b) and c) gear drive assembly photos. Figure not read.
- Fig. 4 (p. 64): "Differential-planetary arrangements without planet gear cage." a) and b) triple compound planet gear, c) common planet gear. Figure not read.
- Fig. 5 (p. 65): "Two-stage planetary (arrangement A) with connected sun gears of first and second stages and compound cage." Figure not read.
- Fig. 6 (p. 65): "Two-stage planetary gearbox (arrangement A) with connected sun gears of first and second stages and compound cage." a) axial cross section, b) Section I-I, c) Section II-II. Figure not read.
- Fig. 7 (p. 66): "Two-stage planetary (arrangement B) with sun gears and ring gears of first and second stages joined." Figure not read.
- Fig. 8 (p. 66): "Two-stage planetary gearbox (arrangement B) with sun gears and ring gears of 1st and 2nd stages joined." a) axial cross section, b) Section I-I, c) Section II-II. Figure not read.

### Limitations

- Analysis only; all ratio values are computed from tooth-number and interference limits (Eqs. 9, 10, 18), with h2a = h2b = 1.0.
- Efficiency figures (80-90%, 70-84%) are attributed to Ref. 2 (Kudriavtsev 1966, in Russian) without computation, loss model, load, or speed. Two-stage efficiency is described qualitatively.
- No load-sharing, tilt, bearing-stiffness, or planet-floating analysis.
- Ratio equations and tables for Eqs. 1, 2, 14, 16, 17 depend on glyphs rendered at low resolution in the PDF; items flagged above.
- Table 2 caption says "compound" where the text introduces common planets.
- Planet number in the Table 3 maximum ratios is not stated.

### Topic mapping

Planetary and differential-planetary ratio (Eqs. 1, 2, 15-17); compound versus common planets; planet count versus maximum ratio (Tables 1, 2); sun tooth number versus maximum ratio; tip/tip interference (Eqs. 9, 10); assembly conditions (Eq. 11, angular alignment of compound planet parts, irregular planet spacing Eq. 18); efficiency ranges (pp. 63, 64, 67); caged versus cage-free planet force balance (pp. 64-65); two-stage arrangements A and B with joined members (pp. 65-67).


## Figure reads (Opus, 2026-12-28)

Source: SRC-1, Kapelevich, A. "High Gear Ratio Epicyclic Drives Analysis." *Gear Technology*, June 2014, pp. 62-67. File `kapelevich-2014-high-ratio-epicyclic.pdf`, 6 pages. Page numbers below are PDF page / printed page.

No figure in this source is a chart. No figure has a dimension. Tooth counts are printed only as symbols (z1, z2a, and so on), except in Table 4. Tables 1 to 4 are typeset text (text-extractable with pdftotext), not images. They are not read here.

### Figure 1 (PDF p1 / p62)
Caption: "Figure 1 Differential-planetary arrangements." Three kinematic schematics, sub-captions "a. Compound planet gears", "b. Compound planet gears", "c. Common planet gears". Key: 1 Sun gear; 2 Planet gear; 2a, 2b Two portions of compound planet gear; 3a Stationary ring gear; 3b Rotating ring gear; 4 planet cage.

- All three: one stage. Ring 3a is fixed (hatched ground symbol). Ring 3b is a large C-shaped member that runs around the cage to the shaft at the left, and has a bearing to ground at its lower end. Cage 4 is a rectangular frame on bearings on the central shaft. The cage locates the planets; it carries no output member. Sun 1 is on the central shaft. The figure has no input or output labels. Text (p62): "the output shaft is connected to the second rotating ring gear"; "a carrier does not transmit torque and is called a 'cage' because it is simply used to support planet gears."
- 1a: compound planet 2a/2b. 2a meshes 3a; 2b meshes 3b. Sun 1 meshes the planet portion that meshes the stationary ring (text p62: sun engaged with "a portion of the planet gear that is in mesh with the stationary ring gear"). Ratio per Eq. 1.
- 1b: compound planet 2a/2b. Sun 1 meshes the portion that meshes rotating ring 3b (text p62). Ratio per Eq. 2.
- 1c: common (single) planet 2 meshes sun 1, ring 3a and ring 3b. Ratio per Eq. 15.

### Figure 2 (PDF p2 / p63)
Caption: "Figure 2 Differential-planetary gear actuators with compound planet gears." Sub-figures "a) Cross section", "b) Cross section", "c) Photograph".

- 2a: section drawing. Labels: z3b, z2b, cage, z3a, z2a, z1. Compound planets with portions z2a and z2b on pins in the cage. Ring z3a is in the housing. Ring z3b is on the output member, which goes through a flanged housing on bearings to the shaft at the left. Sun z1 meshes portion z2a (the arrangement of Fig. 1a). The sun is on a shaft that enters from the right. A dashed outline at the right is unlabelled. No dimensions. No tooth counts.
- 2b: section drawing. Same layout. Labels: z3b, z2b, z1, z3a, z2a, cage. Sun z1 meshes portion z2b (the arrangement of Fig. 1b). No dimensions. No tooth counts.
- 2c: photograph of an assembled actuator: a cylindrical body, a square mounting flange and a shaft. No labels.

### Figure 3 (PDF p3 / p64)
Caption: "Figure 3 Differential-planetary gear actuator." Sub-figures "a) Drawing with cross section", "b) Gear drive assembly photo", "c) Gear drive assembly photo".

- 3a, end view: sun at the centre, 4 common planets at 90-degree spacing (top, bottom, left, right), and an internal ring gear. Each planet has a centre bore (pin). Section line A-A.
- 3a, section A-A: labels Z3b, Z3a, cage, Z2, Z1. A single common planet Z2 meshes sun Z1, ring Z3a and ring Z3b. The planet runs on a pin in the cage. A dashed outline at the right is unlabelled. No dimensions. No tooth counts.
- 3b and 3c: photographs of the cage. A metal cage plate has 4 pin heads (one per planet) and a centre hole. 3b shows a metal sun pinion in the centre hole. 3c shows an internal spline in the centre hole. The ring gears are a light-coloured plastic. Teeth not counted (photo resolution).

### Figure 4 (PDF p3 / p64)
Caption: "Figure 4 Differential-planetary arrangements without planet gear cage." Sub-captions "a) and b) Triple compound planet gear", "c) Common planet gear". Key: 1 Sun gear; 2 Planet gear; 2a, 2b Two portions of triple compound planet gear; 3a Stationary ring gear; 3b Rotating ring gear.

- All three: no cage. Two stationary rings 3a (hatched) at the two axial ends. One rotating ring 3b at the middle, connected to the output member (the line that goes up off the frame). The figure has no input or output labels. Text (p65): the planet gear forces are balanced, and the planets "work like the roll bearings for radial support of the rotating ring gear"; these drives "typically do not have the cage and bearings."
- 4a: triple compound planet. The two end portions 2a have the same profile and mesh the two rings 3a. The middle portion 2b has a larger diameter and meshes ring 3b. Two sun gears 1 on the central shaft mesh the two end portions 2a.
- 4b: triple compound planet. The end portions 2a mesh the two rings 3a. The middle portion 2b meshes ring 3b and one sun gear 1.
- 4c: common planet 2 meshes sun 1, the two rings 3a and ring 3b.

### Figure 5 (PDF p4 / p65)
Caption: "Figure 5 Two-stage planetary (arrangement A) with connected sun gears of first and second stages and compound cage." Key: 1I, 1II Sun gears; 2I, 2II Planet gears; 3I Stationary ring gear of 1st stage; 3II Rotating ring gear of 2nd stage; 4 Compound cage, indexes "I" and "II" are for 1st and 2nd stages accordingly.

- Kinematic schematic. Suns 1I and 1II are on the central shaft. Planets 2I mesh sun 1I and ring 3I (3I fixed, hatched). Planets 2II mesh sun 1II and ring 3II. Both planet sets are on one compound cage 4, which is on bearings on the shaft and to ground. Ring 3II is a C-shaped member that runs to the shaft at the left. The figure has no input or output labels. Text (p65-66): both suns are on the input shaft; the second-stage ring is connected to the output shaft. Ratio per Eq. 16.

### Figure 6 (PDF p4 / p65)
Caption: "Figure 6 Two-stage planetary gearbox (arrangement A) with connected sun gears of first and second stages and compound cage." Sub-figures "a) Axial cross section", "b) Section I-I", "c) Section II-II". Key: γi Central location angles between planet gears, indexes "I" and "II" are for 1st and 2nd stages.

- 6a: section drawing. Labels Z3^I, Z2^I, Z1^I, Z1^II, Z2^II, Z3^II, section lines I and II. Ring Z3^I is in the housing. Suns Z1^I and Z1^II are on one shaft that enters from the right. One cage carries both planet sets on pins. The cage is on ball bearings. Ring Z3^II is on the output member. The output shaft goes to the left through a flanged housing on two ball bearings. No dimensions. No tooth counts.
- 6b (Section I-I) and 6c (Section II-II): 5 planets per stage around the sun, inside the ring. Each planet bore has a ring of rolling elements on a pin (needle or roller bearing). The planet spacing is not equal. Angles are marked γ1^I, γ2^I, γnw'^I (6b) and γ1^II, γ2^II, γnw''^II (6c). No numerical angle values are printed.

### Figure 7 (PDF p5 / p66)
Caption: "Figure 7 Two-stage planetary (arrangement B) with sun gears and ring gears of first and second stages joined." Key: 1I, 1II Sun gears; 2I, 2II Planet gears; 3I Ring gears; 4 2nd stage carrier, indexes "I" and "II" are for 1st and 2nd stages accordingly.

- Kinematic schematic. Suns 1I and 1II are on the central shaft. Planets 2I mesh sun 1I and ring 3I. Planets 2II mesh sun 1II and ring 3II. Rings 3I and 3II are one C-shaped member and are not grounded in the schematic. The second-stage carrier 4 runs to the shaft at the left. The figure has no input or output labels. Text (p66): the first-stage planet shafts are connected (for example, pressed in) to the gearbox housing; the second-stage carrier is joined with the output shaft; the suns are on the input shaft. Ratio per Eq. 17.

### Figure 8 (PDF p5 / p66)
Caption: "Figure 8 Two-stage planetary gearbox (arrangement B) with sun gears and ring gears of 1st and 2nd stages joined." Sub-figures "a) Axial cross section", "b) Section I-I", "c) Section II-II". Key: γi Central location angles between planet gears; nw Number of planet gears, indexes "I" and "II" are for 1st and 2nd stages.

- 8a: section drawing. Labels Z3^I, Z2^I, Z1^I, Z1^II, Z2^II, Z3^II, section lines I and II. The first-stage planets Z2^I are on pins fixed in the right-hand housing. Rings Z3^I and Z3^II are one part. The second-stage planets Z2^II are on pins in a carrier that is one part with the output shaft at the left. The output shaft is on two ball bearings in a flanged housing. Suns Z1^I and Z1^II are on one shaft that enters from the right. No dimensions. No tooth counts.
- 8b and 8c: 5 planets per stage. Each planet bore has rolling elements on a pin. The spacing is not equal. Angles are marked γ1^I, γ2^I, γnw'^I (8b) and γ1^II, γ2^II, γnw''^II (8c). No numerical angle values are printed.

### Figures not read
None. All 8 figures were read. Not resolved from the images: the tooth counts in the Fig. 3b/3c photographs (photo resolution), and the identity of the unlabelled dashed outlines in Figs. 2a, 2b and 3a.
