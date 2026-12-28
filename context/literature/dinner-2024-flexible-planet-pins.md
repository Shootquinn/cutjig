# Dinner 2024 - Flexible Planet Pins
## Comprehensive Technical Summary

## Citation

Dinner, H. (2024). Flexible planet pins for high torque epicyclic gears: Experience with design, manufacturing, and application. *Gear Technology*, May 2024, 40-47. https://ik.imagekit.io/agmamedia/gt/issues/0524x/flexible-planet-pins-for-high-torque-epicyclic-gears-experience-with-design-manufacturing-and-application.pdf

Publisher URL: https://ik.imagekit.io/agmamedia/gt/issues/0524x/flexible-planet-pins-for-high-torque-epicyclic-gears-experience-with-design-manufacturing-and-application.pdf (fetched URL; publisher landing page unconfirmed)

## Metadata

Trade-journal technical article · Author affiliation: KISSsoft AG (Deputy General Manager) · May 2024 · Reprinted with permission of the American Gear Manufacturers Association; open-access status unconfirmed (PDF retrieved without login) · 8 pages (pp. 40-47), 23 figures, 20 references, 2 numbered equations

---

## Abstract

Experience report on "Flexpin" planet pins (a pin plus press-fit sleeve) in single-walled-carrier planetary stages, mainly for wind turbine main gearboxes of 3 to 8 MW. Covers planet count and load sharing (K_gamma), face-width load distribution (K_Hbeta), a spring-gap load-distribution model with random manufacturing errors, a drive-train test bench measurement of K_gamma, and pin shape optimization by a bending-stress equation and beam/FEM models. Reported K_gamma: 1.13 mean and 1.14 at 95 percent (model), 1.12 (measured, torque only), 1.20 to 1.23 (measured, torque plus bending moment), 1.25 (design value).

---

### Background and objective

- Wind turbine main gearboxes of about 1 MW or higher use multiple power paths. Early lower-power turbines used single-path parallel-shaft gearboxes, replaced by planetary gearboxes with typically three to five planets per stage (p. 40).
- Example given: an 8 MW gearbox with two planetary stages in series and a high-speed parallel-shaft stage. The low-speed stage (LSS) has five planets, ratio i_LSS about 4.1, "maximum" ratio for five planets (p. 40; "Table 4 [Ref. 7]" cited, table not reproduced).
- Three, four and five planets give good load distribution. The text states that turboprop reduction gearboxes follow the same reliability goal as wind turbines (p. 40).
- Fig. 1 (bottom, from Ref. 8): planetary stage service life, considering bearing and gear life, is highest up to a ratio of 1:4 for five-planet designs and up to 1:5 for three- and four-planet designs (p. 40).
- Stated design challenges for a high planet count (p. 41): (1) load sharing among planets, (2) load distribution along the planet face width, (3) space for the carrier. Items 1 and 2 follow from 3: little carrier space makes the carrier soft, so planets misalign against sun and ring gear.
- The proposed solution is a single-walled carrier with cantilevered Flexpin planet pins (invented and patented by Ray Hicks, Ref. 16). Pins project from a flange, each carries one planet gear, no space is needed between planets for carrier connecting pieces. Rule of thumb for planet tip spacing: a credit card should fit between neighboring planet tip diameters (p. 41).
- Condition stated: planet tilt due to pin bending must be managed (p. 41).
- Objective of the article: describe experience with Flexpins for load sharing among planets and along face width (p. 40).

### Methods and scope

- Load sharing definitions and ISO 6336 / AGMA context (p. 41): see Key findings.
- Calculation of load distribution (pp. 43-44): the five-planet stage is modelled as springs and gaps. Carrier torque and center distance give a total force F_tot, distributed over the five planets by spring stiffness and gap (position error) values. Forces F_1 to F_5 result. Each planet is broken into a finer spring system (Fig. 9, right; Fig. 10) with 31 springs for the mesh, a crowning, and a spring for the Flexpin. Contacts of ring-planet and planet-sun are each one contact; pitch error is a gap in the contact.
- Errors modelled (p. 43):
  - Gear tooth pitch error: gear quality Q=6, pitch error range -20 to +20 micrometer.
  - Bearing clearance variation: bearing d=320 mm, clearance C3 (305 to 225 micrometer), variation +-40 micrometer (stated to be possibly conservative).
  - Flexpin position error in carrier: IT6 on center distance, +-80 micrometer (stated to be somewhat conservative).
  - Concentricity error between pin and sleeve: IT5, +-50 micrometer (stated to be somewhat conservative).
- Random errors from a Microsoft Excel constant-probability random number generator. 20 random numbers per error type for the five Flexpins (twenty experiments); five total errors per planet per experiment (Fig. 12).
- Planet profile modification: slight crowning with linear end relief on either side (Fig. 11).
- Experimental measurement (p. 44): SCD drive train tested on a bench with an E-motor torque load (Fig. 14). Flexpin deformation was measured, K_gamma calculated from five Flexpin deformation measurements. Two tests: torque only (Fig. 15), and torque superposed with a bending moment equal to that of a typical wind situation (Fig. 16).
- Pin shape study (pp. 44-47): five designs compared (Ref. 6); a pin bending-stress equation (Eq. 1, 2); beam-model (two Timoshenko beams) and FEM models (Figs. 20-22); strength comparison of a 3 MW and an 8 MW gearbox pin per FKM guideline (Ref. 1) (p. 46).

### Key findings

#### Number of planets and load sharing (p. 41)

- Near-equal load sharing is the basic design problem. Perfect power split is not achieved. Unevenness depends strongly on machining accuracy and system elasticity. Load sharing worsens with more planets, sometimes so much that more planets give no gain in power or torque capacity.
- Definition (text, p. 41, no equation number): mesh load factor or load sharing factor K_gamma = max(T_i) / average(T_i), where T_i is the torque transmitted through each planet or load path. Minimum value K_gamma_opt = 1.00 (all planets equal load).
- Typical K_gamma for planetary stages: 1.10 to 1.25 (p. 41). K_gamma is used in rating for all failure modes (scuffing, micropitting, tooth flank fracture, pitting, bending). Recommended values (Ref. 7) tend to be conservative compared to tests.
- Study (Ref. 10, p. 41): a floating three-planet set has near-equal load sharing regardless of manufacturing error values. Planet loads and stresses are sensitive to carrier pinhole position errors. Refs. 11 to 15 confirm the trends.

#### K_gamma table, Fig. 5 (p. 42, Ref. 7)

K_gamma by application level, number of planets N_CP, AGMA accuracy grade and flexible mounts. Values reproduced as printed; the table's footnote text (superscripts 1 to 7) was too small to read and is not transcribed. The superscript on "1.00" entries is 7.

| Application level | N_CP=2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | AGMA accuracy grade | Flexible mounts |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1.16 | 1.23 | 1.32 | 1.35 | 1.38 | 1.47 | 1.60 | ~ | A7 or worse | without |
| 2 | 1.00 | 1.00 | 1.25 | 1.35 | 1.44 | 1.47 | 1.60 | 1.61 | A5-A6 | without |
| 3 | 1.00 | 1.00 | 1.15 | 1.19 | 1.23 | 1.27 | 1.30 | 1.33 | A4 or better | without |
| 4 | 1.00 | 1.00 | 1.08 | 1.12 | 1.16 | 1.20 | 1.23 | 1.26 | A4 or better | with |

Conditions: design-guideline values (AGMA 6123-C16, Ref. 7), not measurements. The text (p. 44) states that wind turbines are classified at application level 2 in general; there is no specific application level for wind turbines with Flexpins.

#### Face load factor K_Hbeta (p. 41-42)

- K_Hbeta = max(w) / average(w), w = line load along the face width (text definition, no equation number), per ISO 6336. K_Hbeta = 1.00 applies for an evenly distributed load.
- With a Flexpin the planet moves parallel to the gearbox axis (Fig. 2 right), the load distribution stays symmetric about mid face width (Fig. 3 right). Resulting K_Hbeta typically 1.15, with only slight flank line crowning on planets (p. 42).
- A conventional cantilevered pin tilts the planet (Fig. 2 left); a Flexpin does not tilt (p. 41, caption of Fig. 2).
- Fig. 6 (p. 42): K_gamma measured with a Flexpin plotted against values from other guidelines, planet number 3 to 8. Text states the measurement allows a much lower K_gamma than general design guidelines (Ref. 10). Plot values figure not read.

#### Flexpin use statement (p. 42)

- Flexpins in single-wall carriers: planet-sun and planet-ring contact stays near optimal at different torque levels and torque capacity is high due to the elevated number of planets. Numerous wind turbine gearboxes use Flexpins (Fig. 7 lists examples: MAAG, 5 MW class SCD, WIKOV 7 MW).
- The author states that most leading main gearbox OEMs do not use Flexpins and that there are probably good reasons for this in conventional gearbox design; advantages and disadvantages must be weighed (p. 42).
- Assembly: the pin is cooled and inserted into the sleeve (p. 43).

#### Calculated K_gamma, five-planet Flexpin stage (pp. 43-44)

- Computed (spring-gap model, 20 random-error experiments): average K_gamma = 1.13; 95 percent of values below K_gamma = 1.14 (p. 43). Fig. 13 shows the 20 individual values, average and maximum (values figure not read).
- Loss and load assumptions: not applicable (load distribution, no efficiency calculation).

#### Measured K_gamma (pp. 44; Figs. 15, 16)

- Torque only (Fig. 15 text callouts): K_gamma measured 1.12 at torque load only, decreasing with increasing power, within the expected range for increasing power and no-load situations. Compared with AGMA 6123-C16 Table 7: K_gamma = 1.12 (application level 4, five planets, flexible mounts, matches the table row above).
- Torque plus bending moment (Fig. 16 text callouts): K_gamma measured 1.20 to 1.23 (torque load and bending load), 1.23 at the stated condition, "added tilt moment at 100 percent turbine power". Design value K_gamma = 1.25 confirmed. Bending moment strongly influences load sharing in this design because the gearbox is an integral part of the load-bearing structure; main bearing clearance or stiffness tilts the planet carrier. Measured load-sharing fluctuation over time is attributed possibly to heavy masses in the gearbox.
- Conclusion (p. 47): K_gamma_torsion = 1.12; K_gamma_bending = 1.23; K_gamma_design = 1.25 (guideline Ref. 3).
- Figure panels in Figs. 15 and 16 give per-torque-level values; individual panel values figure not read.

#### Pin shape (pp. 44-46)

- Five pin designs compared (Ref. 6, p. 44): (1) conventional / no Flexpin; (2) original Hicks design, cylindrical; (3) circumferential groove; (4) spindle shape; (5) conventional flexible pin supported on both sides. Fig. 17 shows pin shape drawings (Hicks 1967 patent, Fox & Jallat 2006 patent, Montestruc patent pending), with dimensions in drawing.
- Optimization target: lowest stiffness (best load sharing) without overstressing the pin. Manufacturing cost is largely independent of pin shape (p. 44).
- Equation (1), p. 45: bending moment, stress and required section modulus:
  M_b(y) = F * (1/2 - y), sigma_bzul = M_b / W_erf, W_erf = M_b / sigma_bzul
  Symbols: M_b bending moment at axial coordinate y; F force; y normalized axial coordinate along free pin length (Fig. 18); sigma_bzul allowable bending stress; W_erf required section modulus.
- Equation (2), p. 45: required pin diameter along y for constant bending stress:
  pi * d_erf^3 / 32 = F * (1/2 - y) / sigma_bzul, so d_erf(y) = cube root of [32 * F * (1/2 - y) / (sigma_bzul * pi)]
  Symbols: d_erf(y) required diameter at y; F, y, sigma_bzul as in Eq. 1. Bending moment only is considered.
- The resulting profile is convex in two halves (Fig. 19 left) with theoretical zero diameter in the middle. The shape in Fig. 19 / Fig. 20 adds a middle cross-section so shear stress in the thin section matches the bending stress to either side, plus radii and relief grooves. Analytical and FEM checks confirmed even stress distribution below acceptable levels.
- Because the press fit of the pin in the single-walled carrier has a different stiffness than the press fit to the sleeve, FEM showed the pin must be asymmetrical (Fig. 20 right) (p. 45).
- Fig. 20 caption: calculation model uses two Timoshenko beams (pin and sleeve), press fit modelled by rigid connectors.
- Strength comparison (p. 46): a 3 MW gearbox Flexpin (FEM-verified, certification-accepted) compared with an 8 MW gearbox Flexpin of about 600 mm length, using the FKM guideline (Ref. 1) (preferred to DIN 743, Ref. 2, which neglects shear stress from shear force). Technological and statistical size factors K_dm and K_dp were applied. Material values for the 8 MW pin: ultimate tensile strength 1,250 MPa, yield strength 1,050 MPa. Nitriding effect not included in assessment. Rated torque and R=0 stress ratio assumed. Result: the 8 MW pin has slightly higher safety factors than the 3 MW pin.
- Fig. 22: FEM fatigue assessment of 3 MW pin; Fig. 23: 8 MW model with optimized pin, Timoshenko deformation indicating that the planet gears stay parallel to the gearbox axis under load.

#### Manufacturing and design experience (pp. 42, 46-47)

- Pins are hard turned with conical shapes; threads for lock-nuts machined; heat treated; critical areas (fillet radii) polished; pins nitrided to a hardened layer less than 1 mm thick (p. 42).
- Beam model for initial pin design is accurate enough for a preliminary design. Typical beam model: pin rigidly supported on one side; the real fit of pin in carrier and sleeve is not that rigid. FEM with non-linear press-fit behavior is required for final design. Adding tilting stiffnesses to the beam model so it matches FEM deformation improves its accuracy and lowers the number of FEM runs.
- Relief grooves in the pin lower stress concentrations caused by press fits.
- Pin ultimate tensile and yield strength can be defined at 1,100 to 1,200 MPa and 900 to 1,000 MPa, achievable with commonly used steels such as 34CrNiMo6 after near-net-shape machining and heat treatment.
- Nitriding, induction hardening or case carburizing plus polishing raises strength; the increase was assessed with rating factors in Refs. 1 and 2.
- The author has no experience with shot peening of the pin.
- Press fits used were 0.15 percent overlapping; they worked in the field with no oil creep observed.
- Grinding or hard turning of the bearing seat after fitting the sleeve onto the pin is necessary.
- Conclusion statements (p. 46): Flexpins improve load sharing among planets, especially above three planets (low K_gamma); improve face-width load distribution (low K_Hbeta); allow single-walled carriers where planet pins are supported on one side only. Lower pin stiffness is desirable, but thinner pins give higher stress; a parabolic, symmetrical shape is proposed. Due to material and manufacturing cost Flexpins have not gained wide use (p. 47).

### Figures

All figures are listed with number, page, caption. "figure not read" means no value or detail beyond the caption was taken from the image.

| Fig. | Page | Caption (condensed) | Status |
|---|---|---|---|
| 1 | 40 | Top: example 8 MW main gearbox with five planets on Flexpins in LSS and conventional ISS (yellow body is the turbine main bearing). Bottom: service life of a planetary stage as function of ratio and number of planets (Ref. 8) | figure not read |
| 2 | 41 | Working principle of the Flexpin arrangement (right) versus conventional pin in single-walled carrier (left). Planet gear does not tilt with Flexpin; tilts with a simple cantilevered pin | figure not read |
| 3 | 41 | Contact stress distribution on planet tooth in mesh with sun; left conventional pin (gradient), right Flexpin (symmetry) | figure not read |
| 4 | 41 | Upscaled carrier design, bearings and planet gears not yet mounted onto Flexpins, 6 MW main gearbox | figure not read |
| 5 | 42 | K_gamma values for application levels and gear accuracy grades, with and without Flexpin (Ref. 7) | table transcribed above; footnotes not read |
| 6 | 42 | Load sharing factors (blue for measurement with Flexpin) compared to values stipulated in different guidelines (Ref. 10) | figure not read |
| 7 | 42 | Examples: MAAG gearbox (Ref. 17), compound planetary wind turbine MGB (Ref. 19), SCD gearbox (Ref. 9), 7-planet stage by WIKOV 7 MW (Ref. 18) | figure not read |
| 8 | 43 | Flexpin pins awaiting transport to heat treatment | figure not read |
| 9 | 43 | Spring model of a planet stage with five planets; right: corresponding model with gear meshes modelled finely | figure not read |
| 10 | 43 | Spring-gap model of one planet; spring representing the Flexpin | figure not read |
| 11 | 43 | Planet modification combining slight crowning with linear end relief | figure not read |
| 12 | 43 | Resulting manufacturing errors for the five planets, 20 random experiments | figure not read |
| 13 | 44 | Resulting K_gamma for 20 experiments, average and maximum value | figure not read (text: average 1.13, 95 percent below 1.14) |
| 14 | 44 | Test of the drive train under torque and bending load (E-motor, torque coupling, bending device) | figure not read |
| 15 | 44 | Measurement of K_gamma (from five Flexpin deformation measurements), torque only, different torque levels (Ref. 9) | figure not read beyond callouts (1.12) |
| 16 | 44 | Measurement of K_gamma with bending moment applied, different torque levels (Ref. 9) | figure not read beyond callouts (1.20 to 1.23, design 1.25) |
| 17 | 45 | Different pin shapes compared (Ref. 6): Hicks 1967, Fox & Jallat 2006, Montestruc patent pending | figure not read |
| 18 | 45 | Bending moment over free length of Flexpin vs y-coordinate | figure not read |
| 19 | 45 | Pin shape from bending stresses only, constant stress along pin length | figure not read |
| 20 | 45 | Top: optimized pin (2), single-walled carrier (1), sleeve (3). Bottom: two-Timoshenko-beam calculation model | figure not read |
| 21 | 46 | Left: deformation. Right: equivalent stress along pin | figure not read |
| 22 | 46 | FEM strength assessment of 3 MW Flexpin: torque time series; stress at nominal torque | figure not read |
| 23 | 46 | 8 MW MGB model, optimized pin, Timoshenko deformation | figure not read |

### Limitations

- Author-stated: random error ranges for pitch, bearing clearance, pin position and concentricity are described as somewhat conservative (p. 43). Only 20 random experiments were run. The beam model is accurate enough for preliminary design only (p. 46). The author has no experience with shot peening (p. 47). Nitriding benefit left out of the 8 MW strength assessment (p. 46).
- Measurements come from one SCD drive-train test bench, one pin count (five) and one gearbox size. The model results (K_gamma 1.13) and measurements (1.12 and 1.23) are for a five-planet stage with Flexpins, and the planet bearing d=320 mm case is the only bearing case modelled.
- Source nature: trade-journal experience article by a software company employee; no peer review stated. Several cited key results (Refs. 6, 7, 9, 10) are secondary.
- Table 4 [Ref. 7] (ratio limit for five planets) is cited on p. 40 but not reproduced. Tooth-count sets, efficiency equations and values, assembly conditions, gear ratio equations, planet bearing life equations: not given in this source (no equation for ratio or efficiency).
- All figure panels are unread; see the figure table.

### Topic mapping

- Planetary gear trains: planet count versus load sharing (K_gamma definition, Fig. 5 table, model, measurement); ratio range per planet count (Fig. 1, p. 40, figure not read; i_LSS about 4.1 for five planets).
- Floating members: Flexpin (pin plus sleeve) as flexible planet support; statement that a floating three-planet set has near-equal load sharing (Ref. 10 via p. 41).
- Planet tilt: Flexpin versus cantilevered pin (Fig. 2, Fig. 3, K_Hbeta 1.15), pin bending model (Eq. 1, 2), carrier tilt under bending moment (K_gamma 1.20 to 1.23).
- Bearings: planet bearing clearance variation (C3, +-40 micrometer, d=320 mm) as a modelled error; main bearing clearance as a load-sharing influence.
- Not covered: gear ratio equations, efficiency, assembly conditions, tooth counts.


## Figure reads (Opus, 2026-12-28)

Source: SRC-11, Dinner, H., "Flexible Planet Pins for High Torque Epicyclic Gears: Experience with Design, Manufacturing, and Application," *Gear Technology*, May 2024, pp. 40-47. PDF pages 1-8 = journal pages 40-47. Pages rendered at 200 dpi; Fig 1 and Fig 19 also at 400-500 dpi.

### Fig 1, PDF p.1 (journal p.40)
Caption: "Figure 1—Top: Example 8 MW MGB with five planets, supported on flexible planet pins in LSS and conventional ISS (yellow body represents the turbine main bearing). Bottom: Service life of a planetary stage as a function of ratio and number of planets (Ref. 8)."

Top (cutaway render): figure not read for members. The render has no labels. A human figure gives scale. The caption states five planets on flexible pins in the LSS and a conventional ISS. Sun, ring, carrier, fixed member, input and output have no labels in the image.

Bottom (chart):
- X axis: "Planetary Ratio", 2 to 8, ticks at 1. Y axis: "Mean Service Life (hours)", 0 to 12,000, ticks at 2,000.
- Legend: solid line = "Life Limits"; + = 3 Planets; O = 4 Planets; square = 5 Planets. Each life-limit line has a text label: "5 Planets", "4 Planets", "3 Planets".
- Life-limit lines, READ FROM PLOT, error about ±300 h:
  - 5 Planets: ratio 3: 3,700; 3.5: 5,700; then goes off the top of the plot (12,000) at about ratio 4.0.
  - 4 Planets: ratio 3: 2,300; 3.5: 3,700; 4: 7,300; 4.5: 10,100; 5: 10,600 (line end).
  - 3 Planets: ratio 3: 1,500; 3.5: 2,800; 4: 4,800; 4.5: 5,500; 5: 5,900; 5.5: 6,300 (peak); 6: 5,700; 6.5: 4,600; 7: 4,700; 7.5: 4,650; 8: 4,550.
- Data points, READ FROM PLOT, error about ±300 h:
  - 3 Planets (+): ratio 3: 1,000; 3.5: 2,400; 4: 4,700; 4.5: 3,900; 5: 5,000; 5.5: 4,300; 6: 3,700; 6.5: 3,800; 7: 3,900; 7.5: 4,000; 8: 3,900.
  - 4 Planets (O): ratio 3: 1,800; 3.5: 1,600; 4: 5,900; 4.5: 6,900; 5: 8,800.
  - 5 Planets (square): ratio 3: 2,900; 3.5: 2,600; 4: 9,200.
- The body text states that the highest system life occurs up to ratio 1:4 for five planets and 1:5 for three and four planets.

### Fig 2, PDF p.2 (journal p.41)
Caption: "Figure 2—Working principle of the Flexpin arrangement (right). Conventional pin arrangement in single-walled carriers (left). Planet gear (blue) supported in a single-walled carrier (green) does not tilt if Flexpin (grey for the pin and dark grey for the sleeve) is used (right). Planet gear (blue) does tilt if a simple cantilevered pin (grey) is used (left)."

Section drawing, schematic, no dimensions.
- Members labelled: "Planet carrier wall" (green), "Pin" (light grey), "Bearing" (red rolling elements, two rows), "Planet gear" (blue), "Sleeve" (dark grey, right only). Arrow "Resulting gear force" downward at mid face width on each planet.
- Left, "Conventional pin arrangement": pin cantilevered from one carrier wall; bearings run directly on the pin; pin bends and the planet axis tilts from the gearbox axis (dash-dot line).
- Right, "Flexpin arrangement", "Flexpin = pin + sleeve": pin cantilevered from the carrier wall; sleeve attached to the pin at the end away from the carrier and extending back toward the carrier over the pin; bearings run on the sleeve. Pin bends in an S shape; sleeve and planet stay parallel to the gearbox axis.
- No sun, ring, input or output in this figure.

### Fig 3, PDF p.2 (journal p.41)
Caption: "Figure 3—Contact stress distribution on planet tooth in mesh with the sun (not shown). Note gradient (left) and symmetry (right) in contact stress along the face width. Left: Conventional pin arrangement. Right: Flexpin arrangement. Compare to Figure 2 above."

Contour render on planet teeth, two cases. Left: contact stress band concentrated toward one end of the face width. Right: band symmetric about mid face width. No colour scale and no values printed. Figure not read for values: none printed.

### Fig 4, PDF p.2 (journal p.41)
Caption: "Figure 4–Upscaled carrier design, bearings and planet gears not yet mounted onto the Flexpins. Planets and bearings not yet assembled, for a 6 MW MGB."

Photograph: single-wall carrier with Flexpins (pin plus sleeve) standing up from the carrier face; a person for scale. Count of pins visible: 4 fully, more partly; total not determinable from the photo. No dimensions.

### Fig 5, PDF p.3 (journal p.42), table printed as image
Caption: "Figure 5—Kγ values for different application levels and gear accuracy grades, with and without Flexpin (right side column labeled "Flexible mounts"), Ref. 7."

Columns: Application level; Kγ for number of planets NCP = 2 to 9; AGMA accuracy grade; Flexible mounts.

| Level | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | AGMA grade | Flexible mounts |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1.16 | 1.23 | 1.32 | 1.35 | 1.38 | 1.47 | 1.60 | ~ | A7 or worse | without |
| 2 | 1.00 (7) | 1.00 (7) | 1.25 | 1.35 | 1.44 | 1.47 | 1.60 | 1.61 | A5-A6 | without |
| 3 | 1.00 (7) | 1.00 (7) | 1.15 | 1.19 | 1.23 | 1.27 | 1.30 | 1.33 | A4 or better | without |
| 4 | 1.00 (7) | 1.00 (7) | 1.08 | 1.12 | 1.16 | 1.20 | 1.23 | 1.26 | A4 or better | with |

Footnote markers 1), 2), 3), 4), 5), 6), 7) appear in the table; the footnote text is not printed in the source.

### Fig 6, PDF p.3 (journal p.42)
Caption: "Figure 6—Load sharing factors (blue for measurement with Flexpin) compared to values stipulated in different guidelines. The measurement confirms that the use of a Flexpin allows for a much lower load-sharing factor to be used when compared to general design guidelines (Ref. 10)."

- X axis: "Number of planet", 3 to 8 (last tick label partly cut off). Y axis: "Load sharing factor (K gamma)", 1.0 to 1.6, ticks at 0.1.
- No legend printed. Four curves. The caption identifies only the blue curve (dark blue, with point markers) as the measurement with Flexpin. The other three are unlabelled.
- Values, READ FROM PLOT, error about ±0.01:
  - Dark blue with markers: 3: 1.00; 4: 1.08; 5: 1.12; 6: 1.16; 7: 1.20; 8: 1.23.
  - Green: 3: 1.00; 4: 1.25; 5: 1.35; 6: 1.43; 7: 1.50; 8: 1.56.
  - Light blue: 3: 1.23; 4: 1.32; 5: 1.35; 6: 1.38; 7: 1.47; 8: 1.52.
  - Grey dash-dot: 3: 1.00; 4: 1.15; 5: 1.19; 6: 1.23; 7: 1.27; 8: 1.30.
- The dark blue points equal Fig 5 level 4 (with flexible mounts) at NCP 4 to 8. The grey curve equals Fig 5 level 3. The light blue and green curves are close to Fig 5 levels 1 and 2 except at 8 planets (plot about 1.52 and 1.56; table 1.60).

### Fig 7, PDF p.3 (journal p.42)
Caption: "Figure 7—Top left: Gearbox design by MAAG (Ref. 17), believed to be the first wind turbine MGB featuring Flexpins. Top right: Design of a wind turbine MGB using Flexpins, having a compound planetary arrangement (sun gear of second stage connects to the ring gear of first stage (Ref. 19). Bottom left: SCD gearbox designed by the author (Ref. 9). Bottom right: Planetary stage with seven planets, 7 MW wind turbine MGB by WIKOV (Ref. 18). Flexpin highlighted in cross-sectional images."

Three colour section drawings and one photograph. Flexpin locations are boxed in blue. The section drawings carry no member labels, no dimensions and no tooth counts. Figure not read for members (sun, ring, carrier, fixed member, input, output): unlabelled, and colour coding is not defined in the source. Caption facts only: top right is compound, with the second-stage sun connected to the first-stage ring. Bottom right photo: planets on Flexpins (pin plus sleeve visible above each planet), seven planets per caption; about five planets visible in the photo.

### Fig 8, PDF p.4 (journal p.43)
Caption: "Figure 8–Flexpin pins, awaiting transport to heat treatment."
Photograph of machined pins. No dimensions. No layout or chart content.

### Fig 9, PDF p.4 (journal p.43)
Caption: "Figure 9—Spring model of a planet stage with five planets. Left: meshes and Flexpins as springs. Right: Corresponding model with gear meshes modeled finely."

- Left: schematic, five planets (red circles) around a central sun, outer ring (blue circle), carrier as a blue pentagon joining the planet centres. Springs at each sun-planet mesh, each planet-ring mesh, and between each planet centre and the carrier (Flexpin). Red triangle at the bottom of the ring marks the ring as the grounded (fixed) member.
- Right: load model. Text printed on the figure: "np=5", "Ftot=np*F", "F=F1+F2+F3+F4+F5", "Fmax=max(F1, F2, F3, F4, F5)", "Fmax=Kγ*Ftot/np". Ftot applied to a rigid bar, split into F1 to F5; each branch is a series of springs and gaps ending in a row of fine mesh springs to ground.
- Note: as printed, "Ftot=np*F" and "F=F1+...+F5" define F twice in conflict (F as per-planet force in the first, as the sum in the second). Reproduced as printed.

### Fig 10, PDF p.4 (journal p.43)
Caption: "Figure 10—Spring-gap model of one planet. Note the spring representing the Flexpin."

Schematic, series from top to bottom. Brackets on left: "Flexpin", "Bearing", "Toothing". Labels on right, top to bottom: "Force per planet", "Position error of the flexpin" (gap), "Stiffness of the flexpin" (spring), "Differences in bearing clearance" (gap), "Bearing stiffness" (spring), "Planet crowning" (gaps of different size on the parallel tooth springs). Toothing: 9 parallel spring-gap pairs drawn (the text states 31 springs in the model). No values.

### Fig 11, PDF p.4 (journal p.43)
Caption: "Figure 11—Planet modification combining slight crowning with linear end relief on either side."

- Chart title: "Lead modification, planet (crowning plus end relief)". X axis: "Gear face width", points 1 to 31, no unit. Y axis: "Relief [um]", 0 to 70, ticks at 10.
- Values, READ FROM PLOT, error about ±2 µm: point 1: 60; 2: 47; 3: 35; 4: 24; 5: 19; 6: 15; 8: 10; 10: 6; 12: 3; 14: 1; 15 to 17: 0; curve symmetric about point 16; 28: 24; 29: 35; 30: 47; 31: 60.

### Fig 12, PDF p.4 (journal p.43)
Caption: "Figure 12—Resulting manufacturing errors for the five planets, shown for 20 random experiments."

- Chart title: "Errors distribution experiments". X axis: "Experiment No.", 1 to 20. Y axis: "Error, [um]", -350.000 to 300.000 at 50 spacing (comma-decimal format, i.e. -350 to 300 µm).
- Stacked bars per experiment, legend: np=5 (dark blue), np=4 (yellow), np=3 (black), np=2 (white), np=1 (grey).
- Overall extremes, READ FROM PLOT, error about ±15 µm: maximum about +250 µm (experiment 5, np=4 top); minimum about -275 µm (experiment 6, np=4 bottom).
- Individual segment values: figure not read. Segments are small, stacked, and the white np=2 segments do not separate from the background at this resolution.

### Fig 13, PDF p.5 (journal p.44)
Caption: "Figure 13—Resulting Kγ for 20 experiments, average and maximum value."

- Chart title: "Resulting Kgamma per experiment". X axis: "Experiment No.", 1 to 20, then "Average" and "Maximum". Y axis: "Kgamma, [-]", 1.000 to 1.150, ticks at 0.025.
- Values, READ FROM PLOT, error about ±0.003: 1: 1.050; 2: 1.063; 3: 1.064; 4: 1.051; 5: 1.130; 6: 1.053; 7: 1.114; 8: 1.074; 9: 1.081; 10: 1.079; 11: 1.084; 12: 1.059; 13: 1.064; 14: 1.062; 15: 1.066; 16: 1.095; 17: 1.042; 18: 1.045; 19: 1.037; 20: 1.083; Average (yellow): 1.069; Maximum (yellow): 1.130.
- Problem: the body text (p.43) states "The average value is found at Kγ = 1.13 and 95 percent of all values are below Kγ = 1.14." The plot shows average about 1.07 and maximum about 1.13. Text and figure disagree on the average.

### Fig 14, PDF p.5 (journal p.44)
Caption: "Figure 14—Test of the drive train under torque and bending load. Blue part in the background: E-motor to generate the torque load. Yellow part: torque coupling. Grey box with angled top: device to apply bending moments (Ref. 9)."
Photograph of the test bench. No dimensions or values.

### Fig 15, PDF p.5 (journal p.44)
Caption: "Figure 15—Measurement of load sharing factor (calculated from five measurements of Flexpin deformation), only torque applied, for different torque levels (Ref. 9)."

- Slide: bullets "Max. Displacement / mean Displacement"; "Decreasing Kγ with increasing power"; "Within expected range for increasing power and no load situations"; "Measured Kγ = 1.12, torque load only"; "Compare to AGMA 6123-C16, Table 7, Kγ = 1.12".
- Plot title: "Mechanical Static Load - Load Distribution Factor (Flexpin Displacement)". Four stacked time traces. X axis: "Time [s]", 260 to 295. Y axis per trace: load distribution factor, 1.04 to 1.18.
- Printed Kgamma per trace: 25 % rated power, no load: 1.17; 50 %: 1.14; 75 %: 1.13; 100 %: 1.12.
- Trace range, READ FROM PLOT, error about ±0.01: 25 %: about 1.06 to 1.16; 100 %: about 1.07 to 1.11.
- Inset: carrier end view with five planet positions and sensor labels (text not legible).

### Fig 16, PDF p.5 (journal p.44)
Caption: "Figure 16—Measurement of load sharing factor (calculated from five measurements of Flexpin deformation) with bending moment applied, for different torque levels (Ref. 9)."

- Slide: bullets "Added tilt moment at 100 % turbine power"; "Situation for continuous added load, in practice high tilt and bending loads occur for a short amount of time"; "Measured Kγ = 1.20...1.23, torque load and bending load"; "Design value of Kγ = 1.25 confirmed".
- Four stacked time traces at 100 % rated power. Y axis per trace: 1.05 to 1.25. X axis: "Time [s]", about 420 to 455 (labels low resolution; READ FROM PLOT, error ±5 s).
- Printed Kgamma per trace: tilt moment 1500 kNm: 1.14; 3000 kNm: 1.17; 4500 kNm: 1.20; 6000 kNm: 1.23.
- Note: the caption says "for different torque levels"; the trace titles show constant 100 % power and different tilt moments.

### Fig 17, PDF p.6 (journal p.45)
Caption: "Figure 17—Different pin shapes compared (Ref. 6)."

Section and end views of three pin designs plus one planet section. All dimensions in mm as printed.
- Hicks (1967 patent): solid cylinder Ø100.00. Zones top to bottom: carrier weld section 12.00; carrier press fit section 100.00; free section 180.00; sleeve press fit section 60.50; sleeve weld section 12.00.
- Fox & Jallat (2006 patent): Ø100.00 outer, Ø70.00 at the reduced section. R15.00 transition. Dimensions 94.00, 57.00, 12.00, 100.00, 180.00, 12.00, 60.50, 114.00.
- Montestruc (patent pending): Ø100.00 ends, Ø46.76 at the waist. Two tapered halves, R200.00 and R367.08 arcs, R50.00 at the waist. Dimensions 88.00, 12.00, 94.00, 100.00, 180.00, 12.00, 60.50, overall 352.50.
- Right: section A-A of a planet on an "Asymmetric Pin" with "Spherical Roller Bearing 1" and "Planet" labelled. Planet is carried on the pin in a single-wall carrier flange (hatched). No tooth counts.

### Fig 18, PDF p.6 (journal p.45)
Caption: "Figure 18—Bending moment over free length of Flexpin (vertical axis) vs. length / y-coordinate."
Axes x (vertical, moment) and y (pin length). Straight line, negative ("-") on the left half, crossing zero at mid length, positive ("+") on the right. No values. Body equations (1) and (2): Mb(y) = F·(1/2 − y); derf(y) = cube root of [32·F·(1/2 − y) / (σbzul·π)].

### Fig 19, PDF p.6 (journal p.45)
Caption: "Figure 19—Resulting pin shape, considering bending stresses only, such that the stress level is constant along the pin length (note that in the middle, theoretically, the pin diameter would be zero)."

- Left: plot of derf(y), two convex branches meeting at zero diameter at mid length. No axis values.
- Right: pin drawing, mm. Overall 844.5; 649.5; 242.5; 200.74; 173.21; end steps 60 each side. Diameters Ø348 (outer envelope, low resolution; reading ±2), Ø293, Ø250. R50 at each shoulder; R38 at the waist. Shape: two tapered (convex-profile) halves meeting at a short cylindrical waist; asymmetric in length (200.74 left land, 173.21 right land).

### Fig 20, PDF p.6 (journal p.45)
Caption: "Figure 20—Top: Design with optimized pin (2) shape. Single-walled carrier (1) and sleeve (3). (Ref. 20). Bottom: Calculation model using two Timoshenko beams (green representing pin, blue representing sleeve). Press fit between pin and carrier and between pin and sleeve is by rigid connectors (yellow symbols)."

- Top: exploded view, items 1 (carrier portion), 2 (pin, two tapered halves), 3 (sleeve), 4 (ring-shaped part, not named in the caption). No dimensions.
- Bottom: beam model. Green = pin (tapered at the middle), blue = sleeve above and below, yellow symbols = rigid connectors at the pin-sleeve press fit (right) and support at left (pin-carrier press fit). Downward load arrow at mid length above the sleeve. No values.

### Fig 21, PDF p.7 (journal p.46)
Caption: "Figure 21—Left: Deformation. Right: Equivalent stress. Note: the nominal stresses (not considering notches/fillet radii) are now nearly constant along the free pin length."

- Left: X axis "Axial direction Y [mm]", 0 to 900, ticks at 180. Y axis "Displacement [mm]", 0 to -2.00, ticks at 0.20. Annotations: "Free pin length", "Pin, fitted in carrier", "Pin length, fitted in sleeve".
  READ FROM PLOT, error about ±0.03 mm and ±20 mm: 0 from y = 0 to about 140; -0.40 at about 360; -1.00 at about 480; -1.50 at about 640; -1.62 at 720; -1.65 at 900.
- Right: X axis "Axial direction Y [mm]", 0 to 900. Y axis "Stress [N/mm²]", 0 to 500, ticks at 50. Labels: "Free pin length"; "Area for press-fit to sleeve"; "Area for press-fit to carrier"; "Polished area of pin for increased fatigue strength = free pin length"; "Pin"; "Sleeve".
  READ FROM PLOT, error about ±10 N/mm² and ±20 mm: 0 up to y about 90; step to 200 at about 90; falling to about 140 at about 200; step to about 350 at about 200; flat 345 to 350 to about 690; step down to about 140; rising to about 200 at about 790; step to 0 at about 800.

### Fig 22, PDF p.7 (journal p.46)
Caption: "Figure 22—FEM based strength assessment of 3 MW MGB Flexpin. Left: Time series of torque used for fatigue rating of Flexpin. Right: Stress level in the pin at nominal torque."

- Left: Y axis "torque [kNm]", 0 to 1,100+, ticks at 100. X axis 0 to 6,000, ticks at 500, no unit printed. Box printed on plot: "Maximum : 1189.503144", "Minimum : 35.31208608". Peak near x = 2,400. Other local peaks, READ FROM PLOT, error about ±30 kNm: about 810 at x about 4,000; about 520 at x about 5,800.
- Right: FEM contour. Header: "Output Set: Fatigue Torque 5232.654 kNm, without Pre-Tension"; "Contour: Solid Von Mises Stress". Colour scale 4.5E+6 (min) to 3.7E+8 (max), units not printed. Highest stress band (red, 3.3E+8 to 3.7E+8) at a ring around the pin near the transition from waist to larger diameter.
- Note: the caption says "at nominal torque"; the plot header says "Fatigue Torque 5232.654 kNm". The left plot maximum is 1189.5 kNm. Reproduced as printed.

### Fig 23, PDF p.7 (journal p.46)
Caption: "Figure 23—Left: 8 MW MGB model for analytical strength assessment. Middle: Flexpin model with optimized pin shape for comparative strength assessment. Right: Flexpin deformation (blue lines) based on Timoshenko beam model calculation, indicating that shape of Flexpin is suitable for keeping planet gears in parallel to gearbox axis under load."

- Left: cutaway render, coloured, unlabelled. Figure not read for members: no labels. Person for scale.
- Middle: section of pin (grey, two tapered halves) inside sleeve, two double-row bearing sets (orange) on the sleeve, with a purple band and a blue band radially outside them (unlabelled; member names not given in the source). Light blue part at the left pin end. No dimensions legible.
- Right: beam-model plot, no axis values legible. One blue curve falls in an S shape across the pin free length; a lower blue line under the sleeve is near level. Figure not read for values: axis labels not printed or not legible.
