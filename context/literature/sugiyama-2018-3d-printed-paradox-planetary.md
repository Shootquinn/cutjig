# Sugiyama 2018 - 3D-printed Paradox Planetary Gear Efficiency
## Comprehensive Technical Summary

## Citation

Sugiyama, H., Besuchet, N., & Wesugi, S. (2018). Improvement on power transmission efficiency of 3D-printed plastic mechanical paradox planetary gear drive [Paper 1402]. In *Proceedings of the 28th Design Engineering and Systems Division Conference* (No. 18-11). The Japan Society of Mechanical Engineers. https://www.jstage.jst.go.jp/article/jsmedsd/2018.28/0/2018.28_1402/_pdf/-char/en

Publisher URL: https://www.jstage.jst.go.jp/article/jsmedsd/2018.28/0/2018.28_1402/_pdf/-char/en

Japanese title (p. 1): 普及型3Dプリンタの造形による樹脂製パラドックスプラネタリギヤの動力伝達効率向上に関する基礎的研究

## Metadata

Conference paper (10 pages) · Waseda University (Graduate School of Creative Science and Engineering; Faculty of Science and Engineering) · Conference held 2018-11-04 to 2018-11-06, Yomitan, Okinawa · Open-access status: unconfirmed from the document (hosted at J-STAGE; the PDF carries a JSME copyright line)

Language: body in Japanese, abstract, key words, figure captions, table caption and figure legends in English. All 10 pages were read as page images, including the Japanese body. The reference list (p. 10) is Japanese and English; entries are listed in the figure/reference section below only where the body cites them for a method.

---

## Abstract

Two-stage paradox (3K-type) planetary reducers, 30 mm diameter, printed on a low-cost 3D printer in resin, at reduction ratios 76, 94.5, 162 and 217. Four efficiency measures are applied: tooth shape, tooth profile design by Hori's even-mesh-ratio method, a carrier that holds the planet gears, and surface treatment (grinding stone or acetone). Quasi-static efficiency is measured by a moment-balance lever and pulley rig. Surface roughness is measured by projector and 3D digital microscope. The authors report a maximum efficiency gain of about 7 percentage points ("[%]" in the source) from the combination of treatment and carrier (p. 10, abstract p. 1).

---

### Background and objective

- 3D printing is used mostly for prototypes. The paper addresses printed parts that perform a technical function, here power transmission (p. 1).
- Paradox planetary gears are chosen because they print easily from spur and internal gears, and give a high reduction ratio in a small size (p. 2, section 2.1). An ordinary planetary train needs more parts for an equal ratio (p. 2).
- Stated problem: power transmission efficiency of this gear type is low (abstract; p. 2).
- Stated end goal: servo-motor applications, which need at least 60 to 70 percent efficiency (p. 10).
- Target specification (Table 1, p. 4): thickness 25 mm; diameter 30 mm; reduction ratio 1/70 to 1/200. Hobby motor named: RE-280RA (Mabuchi), stall torque 12.7 mNm. The reducer envelope is sized to fit that motor housing (p. 4).

### Methods and scope

**Drive layout (Fig. 1, p. 2; text p. 2).** Input shaft carries the sun gear. Sun meshes with two stages of planet gears (3 planets, per text). A fixed internal gear is concentric with the input shaft and meshes with the first planet stage (fewer teeth). A rotating internal gear meshes with the second planet stage and is the output.

**Observed problems of printed gears (section 2.2, pp. 2-3).**
- Meshing printed gears: deflected teeth interfere with each other; some angular positions transmit power easily and others do not.
- Prototype drive, simple efficiency measurement: as load on the output internal gear rises, the planets twist (screw-like tilt) and power transmission stops.
- Projector observation of printed teeth (Fig. 2): (1) particles lodged in the gaps between teeth; (2) concave and convex roughness on the tooth form; (3) shape deviation from the CAD tooth form.
- Responses: (i) tooth form and a planet-position-restraining mechanism, (ii) tooth design from the theory of the maximum efficiency of the drive, (iii) surface treatment.

**Design choices from the literature cited (p. 3).**
- Solar (sun) tooth count influences theoretical maximum efficiency; smaller count gives higher efficiency, per cited reports [7]. The paper selects the combination with the smallest sun tooth count that satisfies coaxiality and constraint conditions.
- Efficiency depends strongly on the reference efficiency of the internal-plus-planet mesh, and on the approach/recess mesh-length difference [7][8]. The paper applies the design method of Hori et al. [9] (3K-type paradox gears, equalizing approach and recess mesh ratios by optimizing profile shift coefficients).

**Tooth profile (section 3.1.1, Fig. 4, p. 4).** Four tooth types compared by meshing printed gears:
- (a) pressure angle a = 25 deg, no tip relief, clearance c = 0
- (b) a = 25 deg, with tip relief, c = 0.3m
- (c) a = 35 deg, tip relief by the tip-modification method of [11] (tooth tip removed), c = 0.3m
- (d) spline-curve tip relief, c = 0.3m
Symbols in Fig. 4: a = pressure angle [deg], m = module [mm], c = clearance. Tip relief size 0.25m to 0.3m (as for a standard rack); pressure angle tried 20 to 35 deg. Type (d) chosen; vibration and sound in meshing indicated reduced interference (p. 4). Module value, tooth counts and gear width are not stated in the body.

**Carrier (section 3.1.2, Fig. 5, p. 5).** A hole is drilled in the center of each of the 3 planet gears, and a pin passes through each, to remove planet tilt (twist). Carrier diameter includes the distance from drive center to planet center and clears the internal gear tips. Carrier thickness satisfies the Table 1 width.

**Theoretical tooth design (section 3.1.3, pp. 5-7).** Constraints (p. 5): (1) adjacent planet teeth do not collide; (2) no involute or trochoid interference; (3) mesh pressure angle is not negative; (4) a minimum mesh ratio is kept; (5) tip thickness at least 0.4m (external) and 0.5m (internal). Procedure: profile shift coefficients are optimized so that approach and recess mesh ratios are equal. x_d = 0 is set (p. 5). The tip-radius check uses the pointed-tip limit: if r_k,bc = r"_k,bc the shifts are accepted; if r_k,bc > r"_k,bc, x_b is increased and Eq. 4 is repeated; if r_k,bc < r"_k,bc, x_b is decreased and Eq. 4 is repeated (p. 6). Reduction ratios designed: 1/76, 1/94.5, 1/162, 1/217 (p. 7). Fig. 6 shows the printed ratio-76 drive, 30 mm diameter, 10 mm thick.

**Surface treatment (section 3.2, p. 7-8).** Two methods:
- grinding stone (physical), and acetone (chemical dissolution, per [13]).
- Procedure: drive assembled; abrasive or acetone brushed on the teeth of the internal and planet gears several times; sun gear rotated by hand to spread it; a drill press connects to the sun gear via the output shaft acting as input; rotating internal gear held by hand (Fig. 7); run at 450 rpm for 2 minutes.
- Measurement: projector (Nikon V-12) at 50x; 3D digital microscope (Keyence VHX-5000) for maximum roughness (p. 8).

**Efficiency test (section 2.3, Fig. 3, pp. 3-4).** Quasi-static moment-balance method after Sonoda et al. [10]. Input pulley carries weight W_p through a string; output lever carries weight W_l in a container. W_l is reduced until the lever moves; the weight at motion gives the output torque. Pulley load 100 g to 1000 g in steps of about 100 g, three runs averaged. Configurations tested: printed gear with theory-based tooth shape, untreated; surface-treated (grinding stone, acetone); acetone-treated plus carrier. Fig. 3 dimensions: L = 100 mm, l = 45 mm, pulley radius labelled 3 mm.

**Equations for efficiency measurement (p. 3-4).** T_i theoretical torque, T_r measured torque, i reduction ratio, eta efficiency.

- Eq. (1), p. 3: T_i = i * W_p * r
- Eq. (2), p. 4: T_r = W_l * L + W_g * l
- Eq. (3), p. 4: eta = T_r / T_i = (W_l*L + W_g*l) / (i * W_p * r)

Symbol definitions (Fig. 3 legend, p. 3): W_p weight load on pulley [g]; W_l weight load on lever [g]; d radius of pulley [mm]; L length to load point [mm]; l length to lever center of gravity [mm]; W_g weight of lever [g]. The legend uses d for pulley radius and the equations use r; the symbol r is not defined separately in the text.

**Equations for theoretical efficiency and tooth design (pp. 5-7).** Subscripts: a sun gear, b planet gear, c fixed internal gear, d rotating internal gear. Z tooth count, x profile shift coefficient, alpha reference pressure angle (deg), alpha_xy mesh pressure angle of mesh xy, epsilon mesh ratio, m module, mu mean tooth-surface friction coefficient, r_k tip circle radius, r_gb base circle radius of planet (Eq. 17), S_k tip arc tooth thickness, d_k tip circle diameter, S_g and d_g tooth thickness and diameter at the reference circle (Eq. 9). Z symbols are used in the equations without a separate definition list in the body. Angles enter in degrees through the factor (alpha/180)*pi.

- Eq. (4), p. 5: inv alpha_b,d = 2 tan(alpha/180 * pi) * (x_d - x_b)/(Z_d - Z_b) + inv alpha
- Eq. (5), p. 5: cos alpha_b,c = (Z_c - Z_b)/(Z_d - Z_b) * cos(alpha_b,d/180 * pi)
- Eq. (6), p. 5: x_c = (Z_c - Z_b) / (2 tan(alpha/180 * pi)) * (inv alpha_b,c - inv alpha) + x_b
- Eq. (7), p. 5: r_k,c = Z_c * m * cos(alpha/180 * pi) / 2 * sqrt( (tan(alpha_b,c/180 * pi) - pi*epsilon_c/Z_c)^2 + 1 )
- Eq. (8), p. 6: r_k,bc = Z_b * m * cos(alpha/180 * pi) / 2 * sqrt( (pi*epsilon_c/Z_b + tan(alpha_bc/180 * pi))^2 + 1 )
- Eq. (9), p. 6: S_k = d_k * ( S_g/d_g - inv alpha_k )
- Eq. (10), p. 6: r"_k,bc = Z_b * m * cos(alpha/180 * pi) / 2 * sqrt( (tan(alpha_k,bc/180 * pi))^2 + 1 )
- Eq. (11), p. 6: eta_c = 1 - mu*pi*(1/Z_b - 1/Z_c) * (1 - eps_1c - eps_2c + eps_1c^2 + eps_2c^2), with eps_1c = eps_2c = epsilon_c / 2
- Eq. (12), p. 6: r_k,d = Z_d * m * cos(alpha/180 * pi) / 2 * sqrt( (tan(alpha_b,d/180 * pi) - pi*epsilon_d/Z_d)^2 + 1 )
- Eq. (13), p. 6: r_k,bd = Z_b * m * cos(alpha/180 * pi) / 2 * sqrt( (pi*epsilon_d/Z_b + tan(alpha_b,d/180 * pi))^2 + 1 )
- Eq. (14), p. 6: eta_d = 1 - mu*pi*(1/Z_b - 1/Z_d) * (1 - eps_1d - eps_2d + eps_1d^2 + eps_2d^2), with eps_1d = eps_2d = epsilon_d / 2
- Eq. (15), p. 7: cos alpha_b,a = (Z_a + Z_b)/(Z_d - Z_b) * cos(alpha_b,d/180 * pi)
- Eq. (16), p. 7: eps_1,a = Z_b/(2 pi) * ( sqrt( (r_k,bc/r_gb)^2 - 1 ) - tan(alpha_ba/180 * pi) )
- Eq. (17), p. 7: r_gb = Z_b * m * cos(alpha/180 * pi) / 2
- Eq. (18), p. 7: r_k,a = Z_a * m * cos(alpha/180 * pi) / 2 * sqrt( (2*pi*eps_2a/Z_a + tan(alpha_ba/180 * pi))^2 + 1 )
- Eq. (19), p. 7: x_a = (Z_a + Z_b) / (2 tan(alpha/180 * pi)) * (inv alpha_ba - inv alpha) - x_b
- Eq. (20), p. 7: eta_a = 1 - mu*pi*(1/Z_b + 1/Z_a) * eps_0a
- Eq. (21), p. 7: eta = [ (1 - Z_c/Z_d) / (1 + Z_c/Z_a) ] * [ (1 + (Z_c/Z_a) * eta_a * eta_c) / (1 - (Z_c/Z_d) * eta_c * eta_d) ], the source's two-fraction layout (overall drive efficiency from the three mesh efficiencies)

Conditions stated for the sun-planet mesh (p. 7): eps_a = eps_1,a + 0.5. (a) If eps_a >= eps_a0, then eps_2,a = 0.5. (b) If eps_a < eps_a0, then eps_2,a = eps_a0 = eps_1,a. eps_a0 is the target sun mesh ratio. The text also states that the planet tip pressure-angle at the pointed-tip limit (alpha_k,bc) is found by iterating Eq. (9) until the tip thickness equals the chosen value (p. 6). The value of mu is not stated in the body. The reduction ratio formula (ratio in terms of Z) is not written out in the body.

### Key findings

**Computed efficiency (p. 7).** Gear dimensions for 1/76, 1/94.5, 1/162 and 1/217 were determined by Hori's procedure. The paper states that the computed maximum efficiency is at least 80 percent for every ratio (theoretical, from the Eq. 4-21 chain; mu not stated; no load or speed dependence in the model). No tooth-count set is given in the body for any ratio. Planet count: 3 (Fig. 5 text p. 5, Fig. 1 text p. 2).

**Surface roughness (section 4.1, Fig. 8, p. 8).** Maximum surface relief by 3D digital microscope, as stated in the text:
- untreated: 80 um
- grinding stone: 25 um
- acetone: 28 um
Projector images show fewer surface unevenness features after both treatments. Grinding-stone teeth show many residual unevenness spots, attributed by the authors to abrasive grains left in the gaps between the unevenness. Acetone teeth show a surface formed as a smooth face, attributed to dissolution during meshing (p. 9). A commercial gear is included as panel (d) in Fig. 8; its value is read only from the figure and is not transcribed here (figure not read).

**Measured efficiency (section 4.2, Figs. 9 and 10, pp. 9-10).** Quasi-static moment-balance measurement, pulley load 100 g to 1000 g, three runs averaged, input torque expressed in g*cm. Numerical efficiency values are shown on the plots only; no table of values is given in the body (figure not read for Figs. 9 and 10).
- Text for Fig. 9 (p. 9): at all four ratios (76, 94.5, 162, 217), grinding-stone and acetone treatment raise efficiency at low torque. At all four ratios, the acetone condition gives the highest maximum efficiency.
- Text for Fig. 10 (p. 9): carrier plus acetone treatment gives a higher maximum efficiency than acetone alone at all four ratios, and suppresses the efficiency fall at higher input torque.
- Text (pp. 9-10): for the acetone-only condition, efficiency declines once input torque exceeds about 100 to 150 g*cm; with the carrier, efficiency stays constant at input torque of 100 to 150 g*cm and above.
- Authors' explanation (p. 10): the carrier prevents planet tilt and mesh misalignment under torque, giving stable meshing. Surface treatment smooths unevenness, lowering the friction coefficient.
- Authors' summary (section 5, p. 10; abstract, p. 1): the efficiency of the paradox planetary gear rose by a maximum of about 7 percent (point-unit "[%]") under quasi-static conditions through tooth shape, acetone treatment and carrier. The abstract states the specific gear shape with acetone increases efficiency at low torque, and the carrier raises the maximum efficiency.
- The paper states the efficiency of an ordinary servo motor application needs 60 to 70 percent or more; the measured values are not compared to this figure in the body beyond that statement (p. 10).

### Limitations

- Quasi-static test only; no speed, thermal, wear or life data (pp. 3-4, 10).
- Stated future work: lower reduction ratios, other (ordinary) planetary gears, practical application, efficiency to 60-70 percent (p. 10).
- Printer model, resin or filament material, layer height and print orientation are not stated in the body. Module, tooth counts, gear width, friction coefficient mu and bearing arrangement are not stated.
- Efficiency values are read from plots in Figs. 9 and 10; no tabulated values appear in the body.
- The pulley-radius symbol is d in the legend (Fig. 3) and r in Eqs. (1) and (3).
- Number of planets is given in prose as 3 (two-stage planet gears, 3 pieces) and as 3 planets in the carrier section; the stage-by-stage arrangement is shown only in Fig. 1.

### Topic mapping

- Planetary gear ratio: 3K-type (paradox) layout, reduction ratios 76, 94.5, 162, 217 (pp. 2, 7); ratio formula not given.
- Efficiency, computed: Eqs. (11), (14), (20), (21); at least 80 percent for all four ratios (p. 7).
- Efficiency, measured: Eqs. (1)-(3), Figs. 9-10, text pp. 9-10.
- Load sharing and planet count: 3 planets; no load-sharing factor stated.
- Floating members: none; planets are pinned in a carrier (Fig. 5).
- Assembly conditions: not discussed beyond the constraints list (p. 5).
- Planet tilt: observed as planet twist under load (p. 3); carrier pins as the remedy (p. 5, p. 10).
- Bearings: not discussed.
- Printed-gear surface and tooth shape: pp. 3-4, 7-9.

---

## Figures

Figure values and plot contents are not read here; a separate figure-read agent adds them.

| Fig. | Page | Caption | Status |
|---|---|---|---|
| 1 | 2 | Paradox Planetary Gear (labels: Output Shaft, Rotated Internal Gear, Planetary Gear, Sun Gear, Fixed Internal Gear, Input Shaft) | figure not read |
| 2 | 3 | Condition of 3D Printed Gear Teeth: (a) Condition of the 3D Printed Gear Teeth; (b) Comparison CAD Data Shape with 3D Printed Shape | figure not read |
| 3 | 3 | Device Mechanism of Efficiency Test | figure not read (legend transcribed above) |
| 4 | 4 | Four Teeth Types: (a)-(d) | figure not read (descriptions from body text) |
| 5 | 5 | Mechanism of Restricting Gear Position -Carrier- | figure not read |
| 6 | 7 | Paradox Planetary Gear (printed ratio-76 drive) | figure not read |
| 7 | 8 | Surface Treatment with Drilling Machine | figure not read |
| 8 | 8 | Result of Surface Treatment: (a) Untreated; (b) Treatment with Grinding Stone; (c) Treatment with Acetone; (d) A Gear on the Market | figure not read (80, 25, 28 um taken from body text) |
| 9 | 9 | Result of Efficiency Test Depending on Surface Treatment; panels (a)-(d) for reduction ratios 76, 94.5, 162, 217; series: Treatment with Acetone, Treatment with Grinding Stone, Untreated | figure not read |
| 10 | 9 | Result of Efficiency Test Comparing Acetone Treatment to Acetone Treatment with Carrier; panels (a)-(d) for reduction ratios 76, 94.5, 162, 217 | figure not read |

Table 1 (p. 4), Required Specification: Size, thickness 25 mm, diameter 30 mm; Reduction Ratio 1/70 to 1/200.

## Not read

Nothing in the body was skipped. Reference list (p. 10) holds 13 entries (Japanese, English); methods drawn from [7], [8], [9], [10], [11], [12], [13] are noted above; entries [1]-[6] are general 3D-printing citations and were not summarized.


## Figure reads (Opus, 2026-12-28)

Source: SRC-9, Sugiyama, Besuchet and Wesugi, JSME Design & Systems Conference 2018, no. 1402. 10 pages. Body in Japanese; captions, legends and axis labels in English. Japanese body text is translated where it states a figure's content.

### Data in the body text and Table 1 (no figure)

- Table 1, p. 4, "Required Specification" (text table): size, thickness 25 mm, diameter 30 mm; reduction ratio 1/70 to 1/200.
- Size target, p. 4: housing of a hobby motor, Mabuchi RE-280RA, stall torque 12.7 mNm.
- Ratios built, p. 7: 1/76, 1/94.5, 1/162, 1/217. Text states the theoretical efficiency is above 80% at each ratio (Eq. 21 method, Hori et al.).
- No tooth counts, module or profile-shift values are printed for any of the four ratios. No table of tooth counts is in the paper.
- Gear train, p. 2: sun gear on the motor input shaft; three two-stage planet gears; stage 1 of each planet meshes with the fixed internal gear, which has fewer teeth; stage 2 meshes with the rotating internal gear, which is the output.
- Test method, p. 3 to 4: quasi-static moment balance. Weights on the input pulley from about 100 g to 1000 g in steps of about 100 g; output lever weight reduced until the lever moves; three runs, mean value. Efficiency eta = Tr/Ti = (Wl·L + Wg·l)/(i·Wp·r), Eqs. 1 to 3.
- Profile-shift efficiency equations, p. 5 to 7: Eq. 11 (fixed-ring mesh), Eq. 14 (rotating-ring mesh), Eq. 20 (sun mesh), Eq. 21 (overall eta from Za, Zc, Zd, eta_a, eta_c, eta_d). Subscripts: a sun, b planet, c fixed internal gear, d rotating internal gear.
- Surface data, p. 8: max surface height untreated 80 µm, grinding stone 25 µm, acetone 28 µm.
- Summary, p. 10: maximum gain about 7% (text) from tooth design, acetone treatment and carrier together.

### Figure 1, p. 2, "Paradox Planetary Gear"

Exploded CAD rendering along one axis. Labels as printed, left to right: Output Shaft, Rotated Internal Gear, Planetary Gear, Sun Gear, Fixed Internal Gear, Input Shaft.
- Sun gear: on the input shaft, input member.
- Planets: three, each a two-step gear (two toothed sections on one body). Three axis lines run from the planets to the two internal gears.
- Fixed internal gear: fixed member, on the input side; meshes with planet stage 1.
- Rotated internal gear: output member, carries the output shaft; meshes with planet stage 2.
- Planet location: no carrier in this figure. Planets are located by their meshes only (carrierless).
- No dimensions or tooth counts in the figure.

### Figure 2, p. 3, "Condition of 3D Printed Gear Teeth"

(a) "Condition of the 3D Printed Gear Teeth", micrograph x44, scale bar 1 mm. Label 1: particles trapped between teeth (red circles, at the tooth roots). Label 2: surface bumps on the tooth flank (yellow).
(b) "Comparison CAD Data Shape with 3D Printed Shape", x56, scale bar 1 mm. Label 3: shape error between CAD profile and printed profile, at three places on the flanks and tip.
Photograph; no numeric data beyond the scale bars.

### Figure 3, p. 3, "Device Mechanism of Efficiency Test"

Exploded CAD of the test fixture plus assembled view. Labels: Fix Part, Spacer, Bearing, Input Pulley, Output Lever, Gear Reducer.
- Input: weight Wp hangs from a string on the input pulley, pulley radius d = 3 mm (drawn label "d:3").
- Output: lever on the output; weight Wl at L = 100 mm (label "L:100"); lever weight Wg at its centre of gravity, l = 45 mm (label "l:45").
- Legend box: Wp weight load on pulley [g]; Wl weight load on lever [g]; d radius of pulley [mm]; L length on load point [mm]; l length on center of lever gravity [mm]; Wg weight of lever [g].
- Value of Wg is not printed.

### Figure 4, p. 4, "Four Teeth Types"

Header labels: a: Pressure Angle [°]; m: Module [mm]; c: Clearance.
- (a) a = 25, c = 0. Text: 25° tip angle, no tip relief.
- (b) a = 25, c = 0.3m. Text: 25° with tip relief.
- (c) a = 35, c = 0.3m. Text: tip-modified per KHK method, 35° with tip relief.
- (d) c = 0.3m, no angle given. Text: smooth spline-curve profile with tip relief.
Text, p. 4: tip relief chosen between 0.25m and 0.3m; angle tried from 20° to 35°. Type (d) selected; meshing vibration and noise were lower.

### Figure 5, p. 5, "Mechanism of Restricting Gear Position -Carrier-"

Photograph. Left: assembled clear printed gearbox with the fixed ring housing removed beside it. Right (enlarged): the carrier, two flat rings joined by three axial pins; scale bar 10 mm ("Unit mm").
- Text, p. 5: a hole is made at the centre of each of the three planet gears; the pins pass through these holes to stop planet twist (tilt). Carrier diameter set to clear the internal gear tips; carrier thickness set to stay within the 25 mm width of Table 1.
- Planet location with this carrier: pins through the planet bores. No bearings shown.
- Pin diameter, carrier diameter and thickness are not printed. From the 10 mm scale bar, ring outside diameter about 25 to 30 mm, READ FROM PLOT, error ±3 mm.

### Figure 6, p. 7, "Paradox Planetary Gear"

Photograph of the printed ratio-76 gearbox. Labels: Unit mm; scale bar 10. Dimension arrows: 30 (diameter of the gear set) and 10 (height of the fixed-ring part). Three planets visible around the sun through clear material.

### Figure 7, p. 8, "Surface Treatment with Drilling Machine"

Photograph. Gearbox clamped by hand under a drill press. Text, p. 8: abrasive or acetone brushed on the internal gear and planet teeth; drill output shaft coupled to the sun gear; rotating internal gear held by hand; 450 rpm for 2 minutes. No numeric data in the figure.

### Figure 8, p. 8, "Result of Surface Treatment"

Four columns. Top row: projector images (x50 per text), scale bar 1 mm. Bottom row: 3D digital microscope height maps with colour scales.
- (a) Untreated: Max Ruggedness 80 µm (scale 0 to 80 µm).
- (b) Treatment with Grinding Stone: 25 µm (scale 0 to 25 µm).
- (c) Treatment with Acetone: 28 µm (scale 0 to 28 µm).
- (d) A Gear on the Market: 9 µm (scale 0 to 9 µm).

### Figure 9, p. 9, "Result of Efficiency Test Depending on Surface Treatment"

Four charts, one per ratio. X axis: Input Torque g·cm, 0 to 350, ticks every 50. Y axis: Efficiency %, 0 to 25, ticks every 5. Curves: Treatment with Acetone (yellow), Treatment with Grinding Stone (green), Untreated (light blue). Each chart has a pink box from 0 to about 100 g·cm (low-torque region; not labelled). Boxed percentages are printed on the chart at the maximum of each curve; the torque at each maximum is READ FROM PLOT, error ±15 g·cm.

| Chart | Ratio | Acetone max | Grinding stone max | Untreated max |
|---|---|---|---|---|
| (a) | 76 | 17.2% at about 270 g·cm | 16.1% at about 270 g·cm | 14.1% at about 185 g·cm |
| (b) | 94.5 | 13.1% at about 120 g·cm | 11.5% at about 150 g·cm | 11.2% at about 300 g·cm |
| (c) | 162 | 12.2% at about 150 g·cm | 9.5% at about 150 g·cm | 7.8% at about 270 g·cm |
| (d) | 217 | 10.4% at about 120 g·cm | 9.7% at about 245 g·cm | 8.6% at about 185 g·cm |

Further values READ FROM PLOT, error ±1 percentage point and ±15 g·cm:
- All curves start at 0% at 0 g·cm. Acetone and grinding-stone curves reach about 10% to 15% by 100 g·cm at ratio 76, and about 8% to 10% by 100 g·cm at ratios 162 and 217.
- Untreated curves show 0% to about 1% up to about 75 g·cm (ratio 76) and up to about 50 to 75 g·cm (ratios 94.5, 162, 217), then rise.
- Ratio 76 untreated: the plotted points near the 14.1% marker sit at about 12% to 13.5%; the printed label is 14.1%.
- Last plotted points (about 300 g·cm, about 275 g·cm at ratio 217): (a) acetone 16.5, grinding 15.5, untreated 12; (b) all three about 11; (c) acetone 10.5, grinding 9.5, untreated 8; (d) all about 8.5 to 9.

### Figure 10, p. 9, "Result of Efficiency Test Comparing Acetone Treatment to Acetone Treatment with Carrier"

Four charts, same axes as Figure 9 (Input Torque g·cm 0 to 350; Efficiency % 0 to 25). Curves: Treatment with Acetone and Carrier (red), Treatment with Acetone (yellow). Two dotted horizontal lines on each chart mark the two maxima; a red arrow between them carries the printed gain.

| Chart | Ratio | Printed gain | Red max (READ FROM PLOT) | Yellow max (READ FROM PLOT) |
|---|---|---|---|---|
| (a) | 76 | 3% | 20.5% at about 125 g·cm | 17% at about 270 g·cm |
| (b) | 94.5 | 5% | 18% at about 245 g·cm | 12.5% at about 125 g·cm |
| (c) | 162 | 1% | 13.7% at about 275 g·cm | 11.5% at about 150 g·cm |
| (d) | 217 | 1% | 11.7% at about 240 g·cm | 10% at about 120 g·cm |

Reading error: ±0.7 percentage point, ±15 g·cm. No maxima values are printed on this figure; the yellow maxima agree with the Figure 9 acetone labels to within 0.6 percentage point. At ratio 162 the dotted lines are about 2 percentage points apart against the printed "1%".
- Red curve above 150 g·cm, READ FROM PLOT: (a) 19 to 20.5%; (b) 16 to 18%, rising to 245 g·cm; (c) 12.5 to 13.7%; (d) 10.5 to 11.7%. Yellow curve falls slightly above 150 g·cm at ratios 94.5, 162 and 217 (to about 11%, 10.5%, 9.5% at the last points).
- Text, p. 9 to 10: with the carrier, the maximum efficiency rises at every ratio, and efficiency stays constant above 100 to 150 g·cm, where the acetone-only gearbox falls. The authors attribute this to the carrier preventing planet tilt and mesh misalignment under load.

### Figures not read

None. All ten figures were read. No tooth-count table exists in the source.
