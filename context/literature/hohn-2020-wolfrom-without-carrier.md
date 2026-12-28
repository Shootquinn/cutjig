# Höhn 2020 - Wolfrom Transmission Without Carrier
## Comprehensive Technical Summary

## Citation

Höhn, B.-R., Zhang, Y., Geitner, M., & Otto, M. (2020). A Wolfrom transmission without carrier. *MATEC Web of Conferences, 317*, Article 01001. https://doi.org/10.1051/matecconf/202031701001

Publisher URL: https://www.matec-conferences.org/articles/matecconf/pdf/2020/13/matecconf_pt2020_01001.pdf

## Metadata

Conference paper (Power Transmissions 2020), 7 pages · Corresponding author address hoehn@fzg.mw.tum.de (institution not stated on the pages read; affiliation unconfirmed) · Publication date: 2020 (volume 317; month unconfirmed) · Open access, CC BY 4.0 (p. 1 footer)

---

## Abstract

Reviews three patent designs for Wolfrom (reduced planetary) transmissions without a carrier. Gives the Wolfrom efficiency and ratio equations from Müller (1998). Computes gear-mesh efficiency for a Wolfrom design with standard teeth and with low-loss teeth (contact ratio about 1.1), at ratio about 100. Describes a carrierless design from patent application DE 10 2020 111 001.4 in which planet forces go to the housing through axial bearings and plates. All efficiency values are computed. No measured data.

---

### Background and objective

- Wolfrom transmissions are reduced planetary gears with one carrier and 4 or 5 gears, used for very high ratio (i = 100 or more) (p. 1).
- Stated disadvantages (p. 1): two different ring gears (cost); low efficiency from high power in the ring-gear meshes ("blind power"); power in the two ring-gear meshes is much higher than the input power at the sun; measured efficiency is inconsistent; low-tolerance manufacture gives unsatisfactory results; few units are produced.
- Stated goals (p. 1): (1) reduce losses in the internal-gear meshes to give less heating than existing gear meshes; (2) build the transmission without a planet carrier, so no torque moment passes through a carrier. The paper states that bearings in the carrier or bearings centering the carrier in the housing then have zero loss, since a non-existing bearing has no loss. Some contact areas that support the planets remain between the other parts.
- The abstract states that the planet forces should go directly to the housing and not through bearings in a carrier.

### Methods and scope

- Section 2 (pp. 1-3): review of three patent documents, quoted in German in part. Text of the quoted claims is German; only the authors' English comments were summarized.
- Section 3 (pp. 3-5): analysis of the Wolfrom transmission as three sub-transmissions after Müller (ref. 1), with equations (4) and (5). Example pre-dimensioning with the ZG program plan-gear per Niemann/Winter (ref. 4). Efficiency from a gear-loss program (mean friction coefficient, tooth loss factor HV, gearing efficiency per mesh), with loss method after Wimmer (ref. 8, cited for low HV).
- Section 4 (pp. 5-7): a carrierless Wolfrom design from patent application DE 10 2020 111 001.4 (ref. 9), with force description (Fig. 17) and gear-mesh geometry.
- Section 5 (p. 7): conclusion.
- Conference paper. The abstract says details and a model will be presented at the conference. No test rig, no measurement, no FEA result is reported.

### Key findings

#### Patent review (Section 2, pp. 1-3)

| Patent | Year | Authors' stated points | Page |
|---|---|---|---|
| DE 42 24 850 A1 | 1984 | Twisting moment of the two ring gears acts in opposite directions and twists the carrier, which needs tooth modifications calculated for one torque. In the carrierless version the twisting moment is carried by the planet-sun gear mesh; sun tooth width is larger than needed. An elastic ring is the main specification; planets are fixed without gaps between ring gear and sun. Authors: efficiency "must be worse". Authors do not state whether it was built. Claim 1 (German) specifies a helical tooth system with module under 1 and overlap, and a ring-gear width about 35 times the module. | pp. 1-2 |
| DE 20 2009 018547 U1 | 2009 | Valid for different tooth numbers of the two internal gears. Twisting moment from the two internal gears goes to sliding parts 33 and 34 (not shown). Authors: sliding-part efficiency is low, so overall efficiency is "not acceptable". The planet can be fixed on part 43 and give radial ring-gear-planet forces to part 43 by sliding. | p. 2 |
| DE 198 45 182 A1 | 2000 | Supporting sun gear ("Stützsonne"), planet with two stepped gears (6a, 6b), planets floating without a carrier between two parallel annular sliding faces. Authors: the twisting moment from the tangential forces of the internal gears can be applied only to the sliding parts; authors judge this unlikely to work. Both flanks of the support sun are loaded and generate losses and heating. Authors: efficiency cannot be raised compared with existing Wolfrom transmissions. Authors state this application is close to the design in Section 4. | pp. 2-3 |

Claim texts in German (claim 1 of DE 42 24 850 A1 and of DE 198 45 182 A1) were not translated or summarized beyond the points above.

#### Kinematic structure (Section 3, p. 3)

- The Wolfrom transmission is a reduced planetary gear with two sub-transmissions and one common carrier (p. 3).
- Per Müller (ref. 1, p. 191 for the symbols), analysis gives three simple planetary transmissions (Fig. 5): I = a normal "minus-transmission" (sun 1, planet 2); II = a "minus-transmission" with a stepped planet; III = a "plus-transmission" with two ring gears. Sun 1 and 1' can be one part (p. 3).
- Fig. 6 shows Wolf symbols for the kinematically equivalent substitutions; all are kinematically equivalent, only variant b) is functionally equivalent, and has the same efficiency as the existing Wolfrom transmission (p. 3).
- The efficiency of plus-transmission III is low because of blind power and because the gear-mesh losses are very high compared to those of sub-transmission I (p. 3).
- In III, both planets have the same number of teeth, so both planets are one part with one gear geometry (p. 3).
- Transmission III has a low ratio, because the ring-gear tooth counts differ by the number of planets (Müller ref. 1, eq. 5.11, p. 237). Ratio of III is close to i = 1 (p. 3).

#### Equations (Fig. 7, p. 3)

The equations appear as an image in Fig. 7, "Efficiency and ratio for Wolfrom transmission [1]". They are for the functionally equivalent configuration (Fig. 6b). Symbols as in the source; the source gives no separate symbol-definition list. Meaning of subscripts from the text and figure: 12 = sub-transmission I (sun 1, planet 2), 1''2'' = sub-transmission III (ring gears 1'' and 2''), 1s and s''2'' = the two stages of the substituted gear train.

Equation (4), p. 3:

eta_Wolfrom = eta_III = eta_1s * eta_s''2'' = [(i_12 * eta_12 - 1) / (i_12 - 1)] * [(i_1''2'' - 1) / (i_1''2'' - eta_1''2'')]

Equation (5), p. 3:

i_Wolfrom = i_III = i_1s * i_s''2'' = (1 - i_12) * [i_1''2'' / (i_1''2'' - 1)]

Symbols as printed: eta = efficiency, i = ratio, subscripts as above. Equation (4) as printed has the subscript "I II" in the first term (rendered "III" in the text); the source's subscript layout was read from the page image at 250 dpi.

#### Worked example: ratio about 100 (pp. 3-4)

- Fig. 8 (p. 4) shows a functionally equivalent Wolfrom transmission for i of about 100, with sub-transmissions I and III, ring-gear power P_R, power P_G, and motor power P_M (symbols as printed; not defined in the text; figure not read).
- Fig. 9 (p. 4) shows pre-dimensioning per Niemann/Winter (ref. 4) with the ZG program plan-gear. Text: if the sub-transmissions are dimensioned separately, sub-transmission I can be much smaller than usual, with a much smaller module. Normal practice dimensions the module for the two internal gears (sub-transmission III) and uses it for I as well. Text values: d2 = 600 mm for sub-transmission I; diameter of sub-transmission III about 1500 mm. The figure also carries labels 1700, 1500, 600 (units in the figure not read).
- Stated disadvantage: more different parts, but only one carrier. Authors: gear engineers would rarely choose this concept for a wide range of applications; it could be relevant for special purposes such as an adjustable wind-turbine transmission (p. 4).

#### Low-loss gear meshes: tooth data and computed efficiency (pp. 4-5)

- Contact ratio epsilon_alpha: about 1.7 for a normal design; about 1.1 for low-loss gears, with lower values for HV (ref. 8) (p. 4).
- Low-loss condition stated: pitch point C in the middle of the line of contact, between start of contact (A) and end of contact (E) (p. 4).
- Safety factors (bending and contact stress per ISO 6336) can be calculated and meet requirements "as for a usual tooth geometry" (pp. 4-5). No values given.
- Pressure angle: for the -80:29 mesh alpha_w is smaller than 20 deg; for the -76:29 mesh alpha_w is above 30 deg in this example (p. 5). Teeth are atypical in size and unusual in profile (p. 5).

Computed design results (Figs. 10 and 12, program output, tables read as text from the page; loss model: mean friction coefficient and tooth loss factor HV per mesh; load and speed not stated in the paper):

| Quantity | Sub-transmission I (Fig. 10, p. 4) | Sub-transmission III (Fig. 12, p. 4) |
|---|---|---|
| Basic transmission ratio | i_12 = -3.8 | i_1''2'' = 1.053 |
| Number of planets | n_pl = 4 | n_pl = 4 |
| Gearing x:y | 1:p ; 2:p | 1'':p ; 2'':p |
| Number of teeth z_x : z_y | 20:29 ; -76:29 | -76:29 ; -80:29 |
| Mean coefficient of friction mu_m,xy | 0.0443 ; 0.0141 | 0.0141 ; 0.0179 |
| Tooth loss factor HV_x,y | 0.1414 ; 0.0338 | 0.0338 ; 0.0349 |
| Gearing efficiency eta_Z | 0.9937 ; 0.9995 | 0.9995 ; 0.9994 |
| Basic transmission efficiency | eta_12 = 0.9932 | eta_1''2'' = 0.9989 |

Text statements (p. 4):

- Friction coefficient for internal gear-planet is low, and HV is less than 25 % of the sun-planet value.
- Gearing efficiency: sun-planet about 0.994; internal gear-planet about 0.9995. Losses in internal gear-planet meshes are roughly 10 % of those in the sun-planet mesh.
- For sub-transmission III the losses are about 1 per mille; sub-transmission I (0.993) has losses seven times higher than type III.
- The authors state that, with these low mesh losses, the existing blind power has no significant influence on the losses in a Wolfrom transmission.
- Tooth-number sets in the figure labels: ring gear 2 (identical to 1'') / planet p (-76:29); sun 1 / planet p (20:29) (Fig. 11); ring gear 1'' / planet p (-76:29) and ring gear 2'' / planet p (-80:29) (Fig. 13).
- The common planet in III has one involute (one base circle), the same tooth count, and different tip diameters for the two meshes (p. 5).

Efficiency of plus-transmission III, standard versus low-loss geometry (Fig. 14, p. 5; computed from eq. form in the figure):

| Case | Mesh efficiency | Formula as printed | Result |
|---|---|---|---|
| Standard tooth geometry [1][4] | eta_12 = 0.9975 * 0.9981 = 0.9956 | eta_1S = (i_12 / eta_12 - 1) / (i_12 - 1) = (0.95 / 0.9956 - 1) / (0.95 - 1) | 0.916, written "~ 0.92" |
| Low-loss tooth geometry | eta_12,opt = 0.9995 * 0.9994 = 0.9989 | eta_1S = (i_12 / eta_12 - 1) / (i_12 - 1) = (0.95 / 0.9989 - 1) / (0.95 - 1) | 0.979, written "~ 0.98" |

- The symbols in Fig. 14 are the source's: i_12 is used there with the value 0.95 for the plus-transmission (ratio close to 1); Fig. 12 lists the same transmission as i_1''2'' = 1.053. The figure does not define the relation; 1/1.053 = 0.950.
- Text (p. 5): the efficiency of the plus-transmission is about 0.92 with normal gears and about 0.98 with low-loss gears. Considering total losses of the Wolfrom transmission with its two sub-transmissions, efficiency can be improved from about 0.9 to 0.97. Values are calculated and exclude bearing, sealing and splash losses. Authors state the effect is relevant but, for the wind-turbine example, not sufficient and satisfying for customers.

#### Carrierless design (Section 4, pp. 5-7)

- Fig. 15 (p. 5), from patent application DE 10 2020 111 001.4 (ref. 9): Wolfrom transmission without radial bearings in the carrier. Fig. 16 (p. 5): view of the 4 planets.
- The two plates 36 and 40 are described as "the rest of the carrier". They transfer axial forces from the planet to the housing. The plates are connected by four screws and transfer axial forces F_ax1 and F_ax2 from one plate to the other (p. 5-6).
- If the plates were perfectly stiff, no axial force would pass through the axial bearings 44, 48 and 52. The plates are elastic; their deformation, which can be calculated with FEM, leads to forces in the axial bearings, which transfer them to the housing (p. 6). No FEM result is given.
- Planet 30 has one involute geometry and two different tip diameters for the two meshes with internal gears z = -76 and z = -80 (p. 6, Fig. 17).
- All forces in the design arise in the contact of the two internal gears and the sun, and in the supporting ring 32 (p. 6). Ring 32 contacts the planet at the pitch diameter of the sun-planet contact, so there is no sliding in this contact. Only the radial forces from the two internal-gear meshes act on the planet, and can be calculated from the radial forces from the other planets (p. 6).
- The planet needs no radial bearing. The twisting moment from the radial forces on the planet is supported by axial forces F_ax3 and F_ax4, which the two plates carry (p. 6).
- Ring 32 is aligned with the sun and the input shaft and has the same function as the supporting sun ("Stützsonne") of Fig. 3, with nearly no loss because no sliding occurs between ring 32 and the planet tip diameter (p. 6). The authors state that efficiency is "supposed to be higher" than the Fig. 3 design (p. 6).
- Gear meshes (Figs. 18 to 20, p. 6): -76:29, -80:29 and sun-planet 20:29, with helical gears so that the contact of ring 32 and planet tip diameter is not interrupted (p. 6).
- Fig. 22 (p. 7): contact line between ring 32 and planet tip diameter. With overlap ratio epsilon_beta greater than 1, the length of the line of contact is constant (p. 6). Line-of-contact labels b_L1, b_L2, b_L3, b_Pl, beta_2, p, b_1 appear in Fig. 22 (not defined in the text; figure not read).

Planet count in all computed examples is 4. No load-sharing factor, no floating-member analysis, no assembly condition and no planet-tilt calculation is given. Planet bearings: the design has none (radial); axial bearings 44, 48, 52 on the housing.

#### Conclusion (p. 7)

The authors list three differences from existing Wolfrom transmissions:
1. Low-loss gears give much higher gear-mesh efficiency; mesh losses are significantly lower.
2. Radial planet forces are not carried by bearings. There are no radial bearings in the planets or the carrier, so no carrier is needed to transmit radial forces.
3. Twisting moments about axes Y and Z (Fig. 17) produce axial forces in axial bearings. Losses are lower than for radial bearings. Overall efficiency "would be" higher than existing variants; the gaps can be measured and nearly neglected, giving "a stable and constant efficiency". No measurement is reported in the paper.

### Figures

All figure values and contents below are listed by caption; figure not read for any figure.

| Fig. | Page | Caption | Status |
|---|---|---|---|
| 1 | 1 | Wolfrom transmission DE 42 24 850 A1 [5] | figure not read |
| 2 | 2 | Wolfrom transmission DE 20 2009 018547U1 [6] | figure not read |
| 3 | 2 | DE 198 45 182A1 [7] | figure not read |
| 4 | 2 | DE 198 45 182A1 [7] | figure not read |
| 5 | 3 | Analysis of Wolfrom-transmission, 3 possible planetary transmission [1] | figure not read |
| 6 | 3 | Wolf symbols for kinematically equivalent substitution [1], p. 191 | figure not read |
| 7 | 3 | Efficiency and ratio for Wolfrom transmission [1] (equations 4 and 5, transcribed above from the page image) | equations transcribed; diagram not read |
| 8 | 4 | Functionally equivalent Wolfrom transmission for i ≈ 100 | figure not read |
| 9 | 4 | Pre-dimensioning acc. to [4] with ZG program plan-gear | figure not read (diameters in text above) |
| 10 | 4 | low-loss-gears for sub-transmission I | table transcribed above; figure not read |
| 11 | 4 | Picture of gear meshes for low-loss-gears for sub-transmission I | figure not read |
| 12 | 4 | Low-loss-gears for sub-transmission III | table transcribed above; figure not read |
| 13 | 5 | Picture of gear meshes for low-loss-gears for sub-transmission III | figure not read |
| 14 | 5 | Efficiency for plus-transmission III in the Wolfrom transmission with standard and low-loss-gears | calculation text transcribed above |
| 15 | 5 | Schema of Wolfrom transmission out of patent application [9] | figure not read |
| 16 | 5 | View to the 4 planets of the new Wolfrom transmission [9] | figure not read |
| 17 | 6 | Forces at the planet 30 | figure not read |
| 18 | 6 | Gear mesh -76:29 | figure not read |
| 19 | 6 | Gear mesh -80:29 | figure not read |
| 20 | 6 | Gear mesh sun-planet 20:29 | figure not read |
| 21 | 6 | Contact tip diameter planet to ring 32, applied with F_A | figure not read |
| 22 | 7 | Lines of contact of tip diameter to ring 32 | figure not read |

### Limitations

- All efficiency values are computed. Load, speed, lubricant, tolerance and temperature assumptions are not stated; the loss model is a gear-mesh friction model only. Bearing, sealing and splash losses are excluded (p. 5).
- Fig. 14 uses i_12 = 0.95 where Fig. 12 gives 1.053 for the same plus-transmission; the paper gives no conversion.
- The paper reports no measurement, no prototype, no FEM result, no stress values, and no load-sharing factor. The carrierless design of Section 4 is described qualitatively; the paper states no efficiency number for it. The abstract states that details and a model will be presented at the conference.
- Section 4 describes a design taken from a patent application (ref. 9); no performance data for it is given.
- Equation (4) and (5) symbols are not defined in a list in the paper; subscript meaning is taken from the figure and the text of Section 3.
- Patent claims quoted in German were not summarized beyond the authors' English comments. The authors' affiliation and publication month are not on the pages read.

### Topic mapping

- Wolfrom ratio and efficiency equations: Section 3, equations (4), (5), p. 3.
- Computed gear-mesh efficiency, standard versus low-loss teeth: Section 3, Figs. 10, 12, 14, pp. 4-5.
- Planet count: 4 (Figs. 10, 12, 16).
- Tooth-number sets: 20:29, -76:29, -80:29 (pp. 4-6).
- Carrierless support, floating planets, axial bearings and plates: Sections 2 and 4, pp. 1-3, 5-7.
- Planet bearings: none radial in the carrierless design (pp. 6-7).
- Not covered: load sharing, assembly conditions, planet tilt, measured efficiency.


## Figure reads (Opus, 2026-12-28)

Source: SRC-3, Höhn, Zhang, Geitner, Otto, "A Wolfrom transmission without carrier", MATEC Web of Conferences 317, 01001 (2020). 7 pages, 22 figures. All 22 opened as page images; Figs 5-13, 15-17 also read from 220 dpi crops. Figure numbers have no Fig. 14 image: Fig. 14 is printed text (equations), read below.

### Fig. 1, p. 1. "Wolfrom transmission DE 42 24 850 A1 [5]."
Patent section drawing, half section above the axis. Part numbers 1 to 8, 12, 13 printed; no legend in the paper. Body text: one planet gear (4) meshes with two internal gears; no carrier; the twisting moment is supported by the planet-sun mesh; the sun tooth width is larger than the torque needs. Patent claim (quoted p. 2, German): sun gear, at least two planets (4) without carrier, axially continuous stepless teeth, first ring gear (5) fixed, second ring gear (6) rotating and fixed to the output shaft, the two rings differ slightly in tooth count, helical teeth with module < 1 and overlap of at least 4, ring face width about 35 times module, planets are elastically preloaded hollow cylinders with width about the sum of the two ring widths. Individual part identities in the drawing beyond 4, 5, 6: figure not read (no legend).

### Fig. 2, p. 2. "Wolfrom transmission DE 20 2009 018547U1 [6]"
Patent end view. Labelled 1, 2, 3, 5, 6, 25, 32, 34, 42, II. Shows a central sun (25), three planets around it, two concentric internal-gear rings at the outside. Body text: the two internal gears have different tooth counts; twisting moment goes to sliding parts 33 (not shown) and 34; planet 40 (not shown) can be fixed on part 43 (not shown). Patent claim (p. 2): two coaxial housing parts (5, 14; 6, 15) that turn against each other, each with an internal gear (29; 30), sun (25), several planets (31, 32) without carrier, planet end faces slide on two parallel ring-shaped sliding surfaces (38, 39) on the housing-part faces; rolling bearing (4) between the housing parts with rolling elements (8). Tooth counts: not printed.

### Fig. 3, p. 2. "DE 198 45 182A1 [7]."
Patent half section. Labelled 2, 4, 6, 6a, 8, 12, 14, 16, 18. Per claim (pp. 2-3): sun (4) is the input pinion on motor shaft (2) of motor (18); output ring gear (10) on output shaft; fixed ring gear (8) faces the drive ring; planet (6) is a stepped planet (6a, 6b); stage 6a, assigned to the output gear (10), is supported by an auxiliary gear ("Stützsonne", 12); axis of rotation (16) is in line with the drive/output axis (2/14). Planets located by sliding elements and the supporting sun; no carrier bearing shown.

### Fig. 4, p. 2. "DE 198 45 182A1 [7]."
Patent schematic, one-planet variant of Fig. 3. Labelled 2, 4, 6, 8, 10, 14, 22, 24. Planet 6 meshes with ring 8 (top, hatched as fixed housing) and ring 10; sun 4 on shaft 2; 22 and 24 mark a planet stage and a dimension arrow. Body text: design with one planet (Fig. 4) or with two different gears as a stepped planet (Fig. 3).

### Fig. 5, p. 3. "Analysis of Wolfrom-transmission, 3 possible planetary transmission [1]."
Half-section schematic of a Wolfrom train with one common carrier, split into three sub-transmissions, each outlined in colour and redrawn below:
- I (blue): sun 1, planet, ring 2, carrier s. Minus-transmission.
- II (red): sun 1', stepped planet, ring 2', carrier s. Minus-transmission with stepped planet.
- III (green): rings 1'' and 2'', stepped planet, carrier s. Plus-transmission with two ring gears.
Body text: sun 1 and 1' can be one part. Fixed member and input/output not marked in this figure.

### Fig. 6, p. 3. "Wolf symbols for kinematically equivalent substitution [1], p.191."
Three Wolf-symbol diagrams, each with a half-section schematic below. Each schematic: sun 1 on shaft I at left, ring gears 2/1'' and 2'/2'' at the top, one common carrier.
- a) Sub-transmissions I (1, 2, s) and II (1', 2', s'), coupled s = s'. Shafts I and II; ground symbol at member 2 (left node).
- b) "Functionally-Equivalent" (printed in red). Sub-transmissions I (1, 2, s) and III (1'', 2'', s''), coupled s = s''. Top node (members 2 and 1'') carries the ground symbol: ring 2 = ring 1'' fixed. Input: sun 1 on shaft I. Output: ring 2'' on shaft II.
- c) Sub-transmissions III (1'', 2'', s'') and II (1', 2', s'), coupled s'' = s'. Ground symbol at top node (2' / 2'').
Body text: all three are kinematically equivalent; only b) is functionally equivalent, so b) has the same efficiency as existing Wolfrom transmissions. Ground-member assignment in a) and c): read from symbol, low resolution, confidence moderate.

### Fig. 7, p. 3. "Efficiency and ratio for Wolfrom transmission [1]"
Configuration b) of Fig. 6 (I + III, s = s'', rings 2 and 1'' fixed, input sun 1 on shaft I, output ring 2'' on shaft II) with two equations printed as an image:
- (4) η_Wolfrom = η_I II = η_1s · η_s''2'' = [(i_12 · η_12 − 1)/(i_12 − 1)] · [(i_1''2'' − 1)/(i_1''2'' − η_1''2'')]
- (5) i_Wolfrom = i_I II = i_1s · i_s''2'' = (1 − i_12) · [i_1''2'' / (i_1''2'' − 1)]
Body text: plus-transmission III efficiency drops because of "blind power"; both planet steps in III have the same tooth count (one planet part, one gear geometry); ring tooth counts differ by the number of planets (eq. 5.11 in [1], p. 237); i_1''2'' is close to 1.

### Fig. 8, p. 4. "Functionally equivalent Wolfrom transmission for i ≈ 100"
Stick diagram, two sub-transmissions side by side: III (left, dash-dot outline) and I (right).
- III: gears z1 and z2 on one planet shaft; z2 has a ground (hatched) symbol. Power arrow P_R enters at left and connects to the z1 ring member.
- I: ring z2 at top; power arrow P_M enters near the top of I; output power arrow P_G leaves at right on the central shaft.
- A link connects the planet shaft of III to the planet bearing of I (common carrier).
No dimensions or tooth counts. Which member of I carries P_M and which carries P_G: figure not read (line junctions not resolvable at print resolution). P_R, P_M, P_G are not defined in the text.

### Fig. 9, p. 4. "Pre-dimensioning acc. to [4] with ZG program plan-gear."
Three blue 3D gear-set renderings with the Fig. 5 schematic and Fig. 8 stick diagram above them.
- Left: four-planet set, labelled Ø1700* (outer diameter dimension).
- Centre: set labelled Ø1500*; body text: sub-transmission III, d ≈ 1500 mm.
- Right: small set labelled Ø600*; body text: sub-transmission I dimensioned separately, d2 = 600 mm.
Units not printed on the figure; body text gives mm. Asterisk not explained. Body text: separate dimensioning allows a much smaller module for sub-transmission I.

### Fig. 10, p. 4. "low-loss-gears for sub-transmission I."
Fig. 7 schematic with Wolf symbol, and a table printed as an image, "Design Results Sub-Transmission I":

| Item | Symbol | 1 : p | 2 : p |
|---|---|---|---|
| Basic transmission ratio | i_12 | -3.8 | |
| Number of planets | n_pl | 4 | |
| Number of teeth | z_x : z_y | 20:29 | -76:29 |
| Mean coeff. of friction | μ_m,xy | 0.0443 | 0.0141 |
| Tooth loss factor | H_V,xy | 0.1414 | 0.0338 |
| Gearing efficiency | η_xy | 0.9937 | 0.9995 |
| Basic transmission efficiency | η_12 | 0.9932 | |

Body text: low-loss gears have ε_α ≈ 1.1 (normal design ε_α ≈ 1.7) and pitch point C at the middle of the line of contact A to E.

### Fig. 11, p. 4. "Picture of gear meshes for low-loss-gears for sub-transmission I."
Fig. 7 schematic plus two tooth-profile plots (blue and red profiles, dashed reference circles, line of contact with points A, B, C, D, E):
- Top: "Gearing: ring gear 2 (identical to 1'') / planet gear p (-76:29)". C lies at mid-length of A to E.
- Bottom: "Gearing: sun gear 1 / planet gear p (20:29)". C lies at mid-length of A to E.
No axes or scale. Body text: internal-gear teeth take a special form to place C at mid-line of contact.

### Fig. 12, p. 4. "Low-loss-gears for sub-transmission III."
Fig. 7 schematic and table printed as an image, "Design Results Sub-Transmission III":

| Item | Symbol | 1'' : p | 2'' : p |
|---|---|---|---|
| Basic transmission ratio | i_1''2'' | 1.053 | |
| Number of planets | n_pl | 4 | |
| Number of teeth | z_x : z_y | -76:29 | -80:29 |
| Mean coeff. of friction | μ_m,xy | 0.0141 | 0.0179 |
| Tooth loss factor | H_V,xy | 0.0338 | 0.0349 |
| Gearing efficiency | η_xy | 0.9995 | 0.9994 |
| Basic transmission efficiency | η_1''2'' | 0.9989 | |

Body text: losses about 1 ‰; type I losses seven times those of type III.

### Fig. 13, p. 5. "Picture of gear meshes for low-loss-gears for sub-transmission III."
Fig. 7 schematic plus two tooth-profile plots with line of contact A to E:
- Top: "Gearing: ring gear 1'' (identical to 2) / planet gear p (-76:29)".
- Bottom: "Gearing: ring gear 2'' / planet gear p (-80:29)".
No axes or scale. Body text: one base circle for the common planet, same tooth count (29), different tip diameters; -80:29 operating pressure angle α_w < 20°; -76:29 α_w > 30°; second planet tip diameter small and tip width high.

### Fig. 14, p. 5. "Efficiency for plus-transmission III in the Wolfrom transmission with standard and low-loss-gears."
Printed equations (text, not image):
- Standard tooth geometry [1] [4]: η_12 = 0.9975 · 0.9981 = 0.9956; η_1S = (i_12/η_12 − 1)/(i_12 − 1) = (0.95/0.9956 − 1)/(0.95 − 1) = 0.916 ≈ 0.92.
- Low-loss tooth geometry: η_12 opt = 0.9995 · 0.9994 = 0.9989; η_1S = (0.95/0.9989 − 1)/(0.95 − 1) = 0.979 ≈ 0.98.
Body text: total Wolfrom efficiency rises from about 0.9 to 0.97 with low-loss gears, excluding bearing, sealing and splash losses. Note: the equations use i_12 = 0.95, which differs from the 1.053 in Fig. 12 (0.95 ≈ 1/1.053); the paper does not state the conversion.

### Fig. 15, p. 5. "Schema of Wolfrom transmission out of patent application [9]."
Patent half section, reference [9] = DE 10 2020 111 001.4. Axes X1 (main axis) and X2 (planet axis). Labelled parts: 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58. Identities from body text (p. 5-6): 30 = planet; 36 and 40 = two plates (the "rest of the carrier"), joined by four screws, carry axial forces F_ax1, F_ax2; 44, 48, 52 = axial bearings to the housing; 32 = supporting ring, aligned to the sun and input shaft, contacts the planet tip diameter at the sun-planet pitch diameter; internal gears z = -76 and z = -80 (Fig. 17 text). Planet 30 has no radial bearing; it is located radially by the two ring meshes, the sun mesh and ring 32, axially by plates 36/40. The lower detail shows 12, 14, 16, 18, 20, 22 (a gear pair 14/18 on members 12 and 16, and output member 20). Identity of parts 12, 16, 20, 22, 24, 26, 28 as sun, rings or shafts: not stated in the paper; from Figs 18-21 labels, 12 and 16 are the two internal gears, 24 is the planet tooth, 26/28 are planet steps, 10 is the sun, 32 is the ring. Fixed member: not marked.

### Fig. 16, p. 5. "View to the 4 planets of the new Wolfrom transmission [9]."
Patent end view. Four planets at 90°, each drawn with a ring of rolling elements or teeth inside it, a central circle, crossing centre lines, and four small circles between planets (body text: the four screws joining plates 36 and 40). No labels or dimensions.

### Fig. 17, p. 6. "Forces at the planet 30."
Two views of planet 30: side section (axes y up, x right, z out) and end view (y up, z left, x in).
Force vectors drawn and labelled: F_rH1, F_rH2 (radial, ring meshes 1 and 2), F_uH1, F_uH2 (tangential, ring meshes), F_axH1, F_axH2 (axial, ring meshes), F_rS, F_uS, F_axS (sun mesh), F_A (ring 32 contact, drawn upward at the bottom), F_ax1, F_ax2 (axial, at planet centre faces), F_ax3, F_ax4 (axial, at the planet faces, offset in y). Directions only; no magnitudes. Body text: twisting moment from radial forces is reacted by F_ax3 and F_ax4 through the two plates; no radial planet bearing.

### Fig. 18, p. 6. "Gear mesh -76:29."
Helical mesh detail, internal gear 12 with planet tooth 24, part 26 marked. Points A, C, E on the line of contact; labelled circles d1, d2, db1, db2. No numeric values.

### Fig. 19, p. 6. "Gear mesh -80:29."
Mesh detail, internal gear 16 with planet tooth 24, parts 18 and 28 marked. Points A, C, E; circles d1, d2, db1, db2; pitch p and dimension b1 drawn. No numeric values.

### Fig. 20, p. 6. "Gear mesh sun-planet 20:29."
Mesh detail, sun 10 (and part 8) with planet tooth 24, part 26 marked. Points A, C, E; circles d1, d2, db1, db2. No numeric values.

### Fig. 21, p. 6. "Contact tip diameter planet to ring 32, applied with F_A."
Planet 24/28 tip in contact with ring 32 (base circle db1 labelled), part 34 marked; pitch p and dimension b1 drawn. No numeric values.

### Fig. 22, p. 7. "Lines of contact of tip diameter to ring 32."
Developed view of the planet tip (28) face width b_Pl, helix angle β2, pitch p, width b1. Contact-line segments drawn heavy, end points b_L1, b_L2, b_L3. Body text: overlap ratio ε_β > 1 gives a constant total contact-line length; the lines are shown for different sun positions. No numeric values.

### Figures not read
- Fig. 1: part identities other than 4, 5, 6 (no legend in the paper).
- Fig. 8: assignment of P_M and P_G to members of sub-transmission I (junctions not resolvable).
- Fig. 15: sun/ring/shaft identity of 12, 16, 20, 22 and the fixed member are not stated; inferred identities above come from Figs 18-21 labels only.
