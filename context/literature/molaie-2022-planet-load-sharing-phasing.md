# Molaie 2022 - Planet Load-Sharing and Phasing
## Comprehensive Technical Summary

## Citation

Molaie, M., Deylaghian, S., Iarriccio, G., Samani, F. S., Zippo, A., & Pellicano, F. (2022). Planet load-sharing and phasing. *Machines, 10*(8), 634. https://doi.org/10.3390/machines10080634

Publisher URL: https://www.mdpi.com/2075-1702/10/8/634/pdf

## Metadata

Review article (literature review) · University of Modena and Reggio Emilia (Department of Engineering "Enzo Ferrari", InterMech MoRe), Italy; Shahid Bahonar University of Kerman, Iran · Received 7 July 2022, accepted 27 July 2022, published 30 July 2022 · Open access (CC BY 4.0) · 29 pages; pp. 1-22 are body text and Table 1, pp. 23-29 are not read (reference list).

---

## Abstract

Review of the literature on load sharing and mesh phasing in single-stage planetary gear sets, from the first reported planetary gear use to 2022. Covers load-sharing definitions, effects of manufacturing and assembly errors (planet position error, run-out, bearing clearance, backlash), methods that improve sharing (floating sun, ring or carrier, flexible ring, flexible pin), mesh phasing effects on vibration, efficiency and instability, and fault effects. No new experiments or calculations by the authors; the review reports other authors' findings qualitatively. Almost no numeric results appear.

---

### Background and objective

- Planetary sets offer high power density, high reduction in compact space, coaxial shafting and pure torsional reaction (p. 1).
- Unequal planet load arises from time-varying stiffness, manufacturing errors, assembly errors, tooth wear and tooth wedging (p. 1).
- Scope: single-stage planetary gear load sharing and planet phasing. Manufacturing, design, efficiency, tribology and research not directly tied to load sharing and phasing are excluded (p. 2). Prior review by Cooley and Parker (2014) covered planetary dynamics and vibration generally (p. 2).
- Organization (p. 2): Section 2 load-sharing models; Section 3 parameters affecting sharing (bearing, backlash, run-out, position and manufacturing errors); Section 4 improvement methods (floating systems, flexible pins); Section 5 phasing; Section 6 fault effects on phasing; Section 7 conclusions.

### Methods and scope

Narrative literature review. Cited studies are experimental (strain-gauge and pin-gauge tests), finite element, lumped-parameter, and combined numerical-analytical. Table 1 (p. 22) groups references by topic. The authors state most experiments and FE models cited serve validation (p. 7).

### Key findings

#### Equations and definitions

Symbols are the source's. No gear-ratio equation and no efficiency equation appear in the source.

- Eq. (1), p. 5: LSR_i = T_(pi-S) / T_ext, i = 1, 2, 3, ... LSR = load-sharing ratio (Iglesias et al., ref. 5). T_(pi-S) = meshing torque in the sun due to the i-th planet-sun mesh. T_ext = total external input torque. Source states the perfect LSR for a three-planet system is 1/3 (p. 5).
- Eq. (2), p. 5: SGLR_s = X_(Sp-p) / sum_{t=1..N} X_(tp-p). SGLR = strain gauge load ratio (Sanchez-Espiga et al., ref. 51). X_(Sp-p) = peak-to-peak strain gauge value in contact with each planet. X_(tp-p) = same quantity inside the sum over all N planets over a complete meshing cycle. Gauges mounted on the tooth root.
- Eq. (3), p. 5: LSR_i = F_S / sum_{t=1..N} F_t. F_S = load on each planet. F_t = load on each planet as part of the whole load. Source reports SGLR and LSR differ, the difference growing with tangential error, and that adding sun gear translation freedom did not improve load sharing (pp. 5-6).
- Eq. (4), p. 6: LSFn(t) = sigma_n(t) / sum_{t=1..N} sigma_t(t). LSFn = load-sharing factor of the n-th planet (Boguski et al., ref. 54). sigma_n(t) = pin bending stress converted from the strain signal eps_n(t) of the gauge on the n-th planet pin. Method needs a fixed-carrier configuration so signals read without a slip ring (p. 6).
- Listed shortcomings of the SGLR strain-gauge method (p. 6): not applicable to small-module gears; requires accurate gauges and high sampling rate; sensitive to deviation of gauge location from nominal; time-dependent planet errors (spacing, indexing, run-out, eccentricity) can make results inaccurate.
- Position error components (Fig. 3, p. 9): e_tan, parallel to the circumference at the planet center; e_rad, radial toward the system center. Sign is positive when the deviation is parallel to the direction drawn in Fig. 3. Geometric overlap changes Delta-delta_(p-s) (sun-planet) and Delta-delta_(p-r) (ring-planet) (p. 9).

#### Counts, ratios and tooth numbers

- Figure 1 shows a five-planet set (p. 5). The source gives no tooth-count sets, gear ratios, or efficiency values for any gear train.
- In-phase condition (p. 16): all planets mesh with sun and ring at analogous points when the tooth numbers of sun, planets and ring are multiples of the number of planets (as the source states it, "the number of teeth of the sun gear, planet gears, and the ring gear is multiple of the number of planet gears", ref. 97). Planets are out of phase when tooth number of the planet, ring or sun is not proportional to planet count.
- Phase-angle result for two-order staggered phasing spur gear (Chen et al., ref. 107, p. 18): optimum staggered phase angle phi = pi/z under all experimental conditions of that study; z = tooth count of the gear (z not defined further in the source text). Experimental result, minimizes peak-to-peak transmission error and vibration displacement.

#### Load sharing and planet count

- Quasi-static load-sharing studies came first (refs 8-13), dynamic studies later (refs 14-23) (p. 1).
- Perfect load sharing is provided when three planets are involved in an epicyclic system with a floating central member, even in the presence of some errors (p. 21, conclusions). Adding a planet makes load distribution strongly sensitive to errors because diagonally opposed members bear equal load, which differs from the adjoining pair (p. 21).
- At a given error magnitude, sharing deteriorates as planet count grows; benefit of more planets is less than expected and a planet added without managing errors may worsen loading (p. 21).
- Sensitivity to transmission error increases with planet count (Sanchez-Espiga et al., ref. 43, p. 4). Same fault: the set with more planets shows higher unbalance; source notes this applies to relative loads, not total loads (p. 4). Larger input torque gives more balanced sharing regardless of planet count owing to component flexibility (p. 4).
- Three-planet versus four-planet comparison with position errors (pp. 10-11): consequences were more pronounced in the four-planet set with different mesh phasing than in the three-planet set with the same phasing. With sun and ring position errors in the four-planet set, mean and peak-to-peak planet-bearing forces exceeded those without errors. The three-planet bearing forces fluctuated less than the four-planet forces. Source concludes planet count correlates with sensitivity to position error.
- A four-planet set can transfer load evenly between two diametrically opposed planets, but unequal sharing between two neighboring planets remains (p. 14).
- Seager (1970, ref. 44) gave a simple model showing the need for a floating sun in sets with three to six planets (p. 14). Seager's approximate loading study is the earliest load-distribution theory cited (p. 4).
- Experimental results from Gotz et al. (ref. 33): vibration behavior has a considerable effect on load sharing at high speed and low load; resonance zones produce larger imbalance; quasi-static load-sharing factors hold over a broad speed and torque range (p. 3). No numbers given.
- Xu et al. (ref. 36, pp. 3, 14): larger external input load gives more uniform sharing; lowering flexible-pin stiffness plus raising input load can greatly improve sharing when planet position errors are constant; lowering sun and carrier support rigidity gradually lowers the dynamic load-sharing factor; dynamic sharing is better when sun and planets are multi-floating together.
- Kim et al. (ref. 37, p. 3): unequal sharing affects gearbox life; floating system gives longer life than non-floating; smaller planet pin diameter and larger planet bearing clearance improve sharing and life. Rasekhi Nejad et al. (ref. 38, p. 3): floating sun design produces more noise and vibration than fixed sun.

#### Non-torque loads and gravity

- Non-torque loads (all load components other than the transmitted torque) are absorbed by the main bearing and are known to reach the gearbox and affect sharing; radial force and bending moment are the major non-torque components affecting planet sharing (Park et al., ref. 28, p. 2). Influence depends on drivetrain construction and gearbox size (p. 2).
- Gravity breaks cyclic symmetry and gives unequal distribution as turbine size rises (Qiu et al., ref. 29, pp. 2-3).

#### Planet position errors (pp. 8-11)

- Tangential error advances or delays tooth contact. With positive e_tan and opposing torque the planet is preloaded (p. 10).
- Radial error produces opposite-sign overlap changes in sun-planet and planet-ring meshes (positive sun-planet, negative planet-ring, Fig. 5); when the overlaps are equal in absolute value the planet moves radially without changing transmitted load. Where sun-planet and planet-ring pressure angles differ, LSR departs further from ideal (p. 10).
- Tangential error has a larger effect on sharing than radial error in non-floating arrangements. Negative tangential deviation (relative to line of action) may unload the defective planet; positive deviation may unload all non-defective paths; consequences of positive deviations are far more severe than negative (p. 10). Relationship between contact force rise and LSR variation is nonlinear (pp. 10-11).
- Sanchez-Espiga et al. (ref. 43, p. 8): radial inaccuracies are not insignificant and matter more for sequentially phased sets than in-phase sets; radial error magnitude is far greater than tangential, so tolerances may be relaxed for radial pinhole error versus tangential.
- Kim et al. (ref. 57, p. 11): radial pin shift did not influence dynamic response; a planet with tangential position error pushed ahead of the others may bear the most force.
- Fan et al. (ref. 64, p. 7): single planet pin misalignment harms the load-sharing coefficient, tangential misalignment most.
- Gu and Velex (refs 67, 68, p. 8): planetary sets are very sensitive to eccentricities even with no floating central component; with a fixed carrier, floating planets are viable for distributing load; with a rotating carrier at high speed, centrifugal forces reduce sun/planet contact ratio and symmetry between diametrically opposite planets is lost.
- Eccentricity (run-out) of planets has worse effect than position error in the conclusions; sun eccentricity effect can be eliminated by floating the sun (p. 21).
- Eccentricity and assembly variation have a large effect on dynamic load-sharing factor compared with tooth thickness variation (Li et al., ref. 66, pp. 7-8).
- Ring gear flexibility (Cao and Rao, ref. 71, Fan et al., ref. 64, p. 8): with low support stiffness, load-sharing coefficient decreases as ring thickness grows; with moderate or high support stiffness, ring thickness does not affect it. Reduction of 1 mm in rim thickness of a normal automotive transmission gear set reduces ring gear mass by about 20% (p. 12).

#### Error classification (pp. 8-9)

Three classes: time-invariant and assembly-independent (carrier and planet pinhole position and diameter errors); time-invariant and assembly-dependent (planet tooth thickness, bore diameter, bearing needle diameter, pin diameter errors); time-varying and assembly-dependent (pitch-line run-outs of sun, planets, internal gear). Bodas and Kahraman (ref. 9) found first-category (carrier) faults are the primary contributors to uneven sharing (p. 9).

#### Bearing clearance and backlash (p. 12)

- Carrier-bearing clearance affects bearing stiffness (Guo et al., refs 7, 30). Pitching moment passed through carrier bearing clearance reaches gear meshes and planet bearings, causing edge loading, pitting and bearing fatigue risk, sliding and contact loss risk.
- Tooth wedging is avoided if the carrier-bearing clearance is smaller than the tooth backlash; with sun support stiffness equal to or greater than ring stiffness, wedging may occur even with clearance below backlash.
- Sheng et al. (2015) and Zhang et al. (2016): backlash has the greatest effect on load-sharing behavior compared with bearing clearance; increasing backlash raises the load-sharing factor remarkably.
- Journal bearings (Zhang et al., ref. 78; Guo et al., ref. 79): load-sharing factor decreased as journal clearance or load increased; rose with viscosity at same speed and load; length-to-diameter ratio can be tuned for a minimum factor. No numeric values given.
- Suzuki et al. (2011, ref. 25, p. 2): carrier clearance should be less than the ring and sun clearances to give proper load distribution.

#### Floating members and flexible pins (pp. 13-16)

- Approaches listed (p. 13): flexible ring gears, floating sun gear, floating planet carrier, double helical gear with floating members, floating planetary gear, flexible pin. Flexible ring radial deflection is insufficient to compensate backlash changes at different mesh positions (ref. 81).
- AGMA (ref. 86) lists 19 methods to improve load sharing (p. 13), including higher quality gear members, increased carrier precision, matching planets by tooth thickness, allowing radial float of one or more elements, elastic deformation of ring, sun, planet shafts or carrier, reducing tooth stiffness, eccentric planet shafts with a load-responsive rotation device, reduced shaft run-out, improved bearing alignment, improved assembly of an axially split carrier, improved component compliance, improved dynamics.
- Floating (pp. 13-14): at least one coaxial member (sun, ring or carrier) free to move radially; floating one or more members significantly enhances sharing and compensates part of position error, run-out, non-uniform diameters and tooth spacing; the remainder is absorbed by system deflection. Floating sun or carrier has the same effect on sharing and tooth stress; floating both is not recommended as it induces tooth stress (refs 8, 14, 72, 87, 88). Conclusions (p. 21): load sharing is best when sun and planets are multi-floating together; fixed-sun with errorless gearing performs better than floating sun but is uneconomical or impossible.
- Profile modification removes edge contact and reduces force (p. 13).
- Flexible pin history (pp. 14-15): Ray Hicks began flexible pin work; Compact Orbital Gears established 1964; Hicks 1967 double-cantilever pin and sleeve with cantilever carrier; Fox and Jallat (2007) modified it to a symmetrical flexible pin with notch and fillets.
- Fig. 7 (p. 15): in the conventional model, overload deforms the pin so planet tilts from optimum position, giving unequal planet-bearing loading and worsened tooth contact pattern; in the flex-pin model, planet remains parallel while moving in a regulated manner. Source states this qualitatively; no tilt values.
- Montestruc (ref. 90, p. 15-16): flexible pins allow a large number of planets; flexible mounts improve sharing at greater tolerances, so lower-grade gears suit flexible mounts. Load-share fraction of the most heavily loaded planet varies with torque and must be revised per load case in fatigue life prediction (p. 15). Flexible pins reduce need for straddle mounting, permitting the greatest number of planets (p. 16).
- Zhu et al. (ref. 95, p. 16): pin stiffness affects natural frequencies; pin error has negligible influence on natural frequency; low pin stiffness, small pin tolerance and higher loads favor sharing.
- Yoo et al. (ref. 96, p. 16): flexible pin designed for a single helical-geared planetary set in a wind turbine gearbox to raise power density and lower planet gear load.

#### Phasing (Section 5, pp. 16-19)

- Parker (ref. 98) and Parker et al. (2003, ref. 99): analytical mesh-phase relationships; planet spacing conditions can suppress resonances in at least half of mesh-frequency harmonics without optimizing the phasing; phasing cannot suppress all resonances (p. 16).
- Shweiki et al. (2016, ref. 100): FE plus multibody study of in-phase versus sequentially phased planets (p. 16).
- Ryali and Talbot (2021, ref. 49): transmission error captures only in-phase mode resonances; central member transverse motion captures all sequential-phase mode resonances (p. 17).
- Mohammadpour et al. (2016, ref. 104) and Fatourehchi et al. (2018, ref. 105), efficiency effects (p. 17): Fatourehchi et al. report that near-optimal mesh phasing of planetary branches gives noise, vibration, harshness and transmission efficiency benefits, with an interplay between efficiency and NVH. Model had six torsional DOF with sun, three planets, ring, carrier. No efficiency figures stated.
- Gawande et al. (ref. 106, p. 18): planet phasing arrangement reduced noise and vibration.
- Parker et al. (2006, ref. 108), Guo et al. (ref. 109), Parker et al. (2002, 2008, refs 110-113): phasing suppresses planet mode response and parametric instabilities (pp. 19). Instability classes for equally spaced planets: distinct-distinct, distinct-degenerate, degenerate-degenerate (p. 19).

#### Faults (Section 6, pp. 20-21)

Phase-angle and mesh-phasing methods used for fault detection and localization (refs 116-121). Sanchez-Espiga et al. (ref. 43, p. 20): for three-planet and five-planet sets with tooth thickness and pinhole position errors, sequentially phased transmissions were more affected in load-sharing imbalance than in-phase.

#### Conclusions (p. 21-22)

Tangential error outweighs radial error in sharing, but radial error is not negligible under certain conditions. Radial force and moment are the major non-torque components. Floating sun or carrier helps equalize sharing and minimizes tooth stress; the flexible internal gear is less effective than floating. Reduced planet pin diameter, increased planet bearing clearance, flex-pin and tooth profile modification increase gearbox life. Mesh phasing rules reduce noise and vibration by suppressing planet-mode response.

#### Figures

| Fig. | Page | Caption | Values |
|---|---|---|---|
| 1 | 5 | A planetary gear set with five planets. | figure not read |
| 2 | 6 | Pin instrumentation details and strain gauge locations. | figure not read |
| 3 | 9 | Planet position errors. | figure not read |
| 4 | 10 | Overlapping variation due to e_tan [5], reprinted/adapted with permission from Ref. [5]. | figure not read |
| 5 | 10 | Overlapping variation due to e_rad [5], reprinted/adapted with permission from Ref. [5]. | figure not read |
| 6 | 11 | An exaggerated schematic of run-out error [74]. | figure not read |
| 7 | 15 | A comparison of conventional and flexible-pin PGSs. (a) conventional model (b) flex-pin model. | figure not read |
| 8 | 18 | The phasing gear and staggered phase angle [107], reprinted/adapted with permission from Ref. [107]. | figure not read |
| 9 | 18 | Schematic diagram of n-order phasing gear [107], reprinted/adapted with permission from Ref. [107]. | figure not read |
| 10 | 19 | Dynamic model of SPT [109], reprinted/adapted with permission from Ref. [109]. | figure not read |

Table 1 (p. 22), "Summary of load-sharing and phasing": maps topics (non-torque load, input load effects, lifetime, load-sharing model, experiment test, FEM, meshing impact, geometrical configuration, structural optimization) to author-year-reference lists. No numeric content.

### Limitations

- Review without new data; numerical results of cited studies are mostly not reproduced. No tooth-count sets, gear-ratio equations, efficiency values, or quantitative load-sharing factors appear in the text.
- The load-sharing statements for specific planet counts are given qualitatively (three planets with a floating member give perfect sharing; four planets and more are more error-sensitive).
- Cited findings differ in loading conditions (quasi-static versus dynamic, fixed versus rotating carrier, wind-turbine versus automotive); the review does not state conditions for each.
- The efficiency section (5.1) reports two studies in one paragraph with no efficiency numbers.
- Wedging, tilt of planets under overload and pin deflection are described qualitatively; Fig. 7 is schematic.
- Pages 23-29 (reference list) not read.

### Topic mapping

- Load-sharing ratio definitions and measurement: Section 2 (pp. 2-6), Eqs. 1-4.
- Planet count and load sharing: pp. 4, 11, 14, 20-21.
- Floating sun, ring, carrier: Section 4.1 (pp. 13-14), conclusions p. 21.
- Planet tilt, flexible pins, planet bearing loading: Section 4.2 (pp. 14-16), Fig. 7.
- Position error, run-out, bearing clearance, backlash, wedging: Section 3 (pp. 6-12).
- Assembly conditions (in-phase tooth-number rule): Section 5 (p. 16).
- Mesh phasing, vibration, efficiency, instability: Sections 5-5.4 (pp. 16-20).
- Gear ratio and efficiency equations: none in this source.
