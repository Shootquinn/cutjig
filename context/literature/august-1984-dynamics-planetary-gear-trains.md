# August 1984 - Dynamics of Planetary Gear Trains
## Comprehensive Technical Summary

## Citation

August, R., Kasuba, R., Frater, J. L., & Pintz, A. (1984). *Dynamics of planetary gear trains* (NASA Contractor Report 3793; Grant NAG3-186). National Aeronautics and Space Administration, Scientific and Technical Information Branch. https://ntrs.nasa.gov/api/citations/19840017959/downloads/19840017959.pdf

Publisher URL: https://ntrs.nasa.gov/api/citations/19840017959/downloads/19840017959.pdf

Page numbers below are the report's printed numbers (PDF page = printed page + 6 for the body). NTRS accession on the cover: 19840017959.

## Metadata

Contractor report (analytical study, thesis-derived) · Cleveland State University, Cleveland, Ohio; prepared for NASA Lewis Research Center · June 1984 · Publicly downloadable from NTRS (URL above); formal license statement not in the document.

---

## Abstract

Develops a static and dynamic load-analysis method for a single-stage spur planetary gear train (fixed ring, sun input, carrier output). The model uses non-linear, position-dependent mesh stiffness (variable-variable mesh stiffness, VVMS) at each of the 2n sun/planet and planet/ring meshes, phase relationships among meshes, planet tangential positioning error, and a sun gear with variable support stiffness (floating or fixed). A computed three-planet case (25/24/73 teeth) gives static load sharing and sun-centre motion, and dynamic factors from 80 to 16,000 rpm input speed. All results are computed; no tests were run by the authors.

---

### Background and objective

- Epicyclic gearing has four elements: sun (external), annulus (internal ring), planets, carrier (p. 1). Fixing one member gives planetary (fixed annulus), star (fixed carrier) and solar (fixed sun) arrangements (p. 1). The report treats planetary (Fig. 1, p. 2).
- Stated advantages over parallel-shaft gearing: weight and space (Table 1, p. 3), load carried by several tooth contacts, symmetric planet spacing cancels planet radial loads so the co-axial bearings and housing carry only alignment and external loads (p. 4).
- Planet count (p. 4): with three planets each sun tooth engagement carries one third of the load. The text states six planets do not necessarily give twice the capacity of three, that equal loading among more than three planets cannot be guaranteed because of workmanship and accuracy, that three-planet designs are preferred, and that systems with up to eight planets are commercially available.
- Efficiency statement (p. 5-6): single-stage epicyclic trains are generally more efficient than equivalent parallel-shaft trains. Tooth friction loss is approximately proportional to tooth load and pitch-line velocity. Bearing loss is lower because planet bearings carry no tooth reaction loads. No efficiency equation is given.
- Ring teeth (p. 5): internal-external contact has a larger contact area than external-external; internal teeth are stronger for a given size and number; rings are nitrided because internal teeth are hard to grind.
- History (p. 6): Watt patent 1781; load equalization among planets was not achieved in early high-power designs because of manufacturing and assembly quality.
- Objective (p. 8-9): a model of the planetary train that includes tooth engagement, VVMS, planet phasing and system parameters, to determine instantaneous tooth loads. Applicable to involute or modified spur gearing.

### Methods and scope

Scope: single planetary stage, in-plane vibration, spur gears, rigid planet shafts, ring with no planar motion, sun gear with planar (x, y) motion only, no wobble (assumptions c, k, pp. 44-46).

Assumptions (pp. 43-46): (a) static equilibrium needs sun mesh forces to sum to input torque and torques on each planet to sum to zero; (b) no net planet torque, so sun/planet and planet/ring deflections are independent; (d) equations along actual, not theoretical, line of action; (f) each tooth pair is one non-linear spring; (g) errors periodic; (h) Newtonian damping, tooth-mesh critical damping ratio taken as 0.1 (p. 45, from [26]); (i) backlash and tooth separation allowed; (j) stiff input/output shafts and large driver and load masses; (k) planar sun motion.

Model size (p. 46): n planets give n+4 masses and up to n+6 degrees of freedom; the dynamic model used has 9 degrees of freedom for three planets (sun 3, driver, three planets, ring, load 1 each; p. 83). Planet shaft bending stiffness is taken as much larger than mesh stiffness (p. 83).

Equivalent gear drive (pp. 49-59). Carrier rotation is removed by adding -omega_H to every member, turning the planetary train into a fixed-axis train with identical tangential forces and reduced pitch-line (engagement) velocity.

**Equations for ratio (source symbols; equation number, page)**

- Eq. 3.1 (p. 52): m_P = omega_D / omega_H = d_C / d_A + 1. Symbols: m_P speed ratio; omega_D driver (sun) angular velocity; omega_H carrier (output) angular velocity; d_C ring gear diameter; d_A sun gear diameter. Positive: input and output rotate in the same direction. The source notes m_P is always greater than 1.
- Eq. 3.2 (p. 55): omega'_A = omega_A - omega_H = omega_A (1 - 1/m_P). omega'_A is the effective (engagement) angular velocity of the sun in the equivalent fixed-axis train.
- Eq. 3.3 (p. 55): omega'_H = (d_C/d_B)(-d_B/d_A) omega'_A = -(d_C/d_A) omega'_A. d_B is the planet diameter; the minus sign denotes opposite rotation in the equivalent train.
- Eq. 3.4 (p. 57): theta_C = N_S / (N_R + N_S) * theta_S. theta_C carrier rotation, theta_S sun rotation, N_S sun teeth, N_R ring teeth.
- Eq. 3.5 (p. 57): RPC_R theta_C = -RPC_P theta_P. RPC pitch-circle radius (subscripts R ring, P planet); theta_P planet rotation about its own axis.
- Eq. 3.6 (p. 57): theta_P = -(RPC_R/RPC_P) theta_C = -(N_R/N_P) theta_C = -[N_R N_S / (N_P (N_R + N_S))] theta_S. N_P planet teeth.
- Eq. 3.7 (p. 57): RBC_S theta'_S = -RBC_P theta_P. RBC base-circle radius; theta'_S sun advance along the line of action.
- Eq. 3.8 (p. 59): theta'_S = [N_R / (N_R + N_S)] theta_S = (1 - 1/m_P) theta_S. Contact-point advance along the line of action is retarded by (1 - 1/m_P).
- Appendix B, Table B-1 (p. 151) overall ratios, N_S sun teeth, N_R ring teeth: planetary (fixed ring, sun in, carrier out) N_R/N_S + 1; star (fixed carrier, sun in, ring out) N_R/N_S; solar (fixed sun, ring in, carrier out) N_S/N_R + 1 in the text on p. 148 and N_S/(N_R) + 1 in the table (OCR of the table is partial).
- Eqs. B1 and B2 (p. 152): remove carrier rotation from the solar drive (omega'_R = omega_R - omega_C; output velocity -(N_R/N_S) omega'_R as printed). The algebra between the two terms was not legible in the text layer; the page image was not checked.

The report contains no efficiency equation and no power-loss model. Efficiency and loss values appear only in the items listed under Key findings (Table 1, Wilson 99.25%).

**Other equations**

- Eq. 2.3 (p. 20, Imwalle): F_d = F_d' + F_d''. F_d' dynamic force independent of the load equalization system; F_d'' dynamic force dependent on the equalization system and its masses.
- Eqs. 2.4 and 2.5 (p. 21, Seager, a vibration-excitation condition): Z_s/n is not an integer (torsional modes); (Z_s ± 1)/n is not an integer (transverse modes). Z_s sun teeth; n number of planets. The text states the conditions can be satisfied when planets exceed three and hold only for identical planets with no position errors.
- Tucker ring-tooth stiffness (p. 23-24, numbered 2.5 and 2.7 in the text layer): dynamic load increment W_d from k_r, e, t, M; k_r = W_t / (delta + delta'). W_t tangential tooth load; delta lateral displacement from ring radial deflection; delta' lateral displacement from bending moment; k_r effective ring tooth stiffness; e effective spacing error; t tooth contact time; M equivalent mass of the mating pair. The exact form of W_d is not legible in the text layer.
- Eq. 2.8 (p. 31, Botman): [M]{q''} + [C]{q'} + [K]{q} = {F}.
- Eqs. 3.9 and 3.10 (p. 63): K_SPi(theta_S) = K_SP1(theta_S + phi_Si); K_PRi(theta_P) = K_PR1(theta_P + phi_Pi + phi_SR). K_SPi, K_PRi loaded mesh stiffness of sun/planet and planet/ring mesh i; phi_Si, phi_Pi phase angles for mesh i; phi_SR phase between start of contact at sun/planet and planet/ring.
- Eqs. 3.11 and 3.12 (p. 64): phi_Si = delta_i * PSITPE; phi_Pi = delta_i * PSITPI, with delta_i = 2 pi (i-1)/3 for the three-planet case (as printed); PSITPE, PSITPI loaded mesh-stiffness cycles in radians. The factor shown in the text layer is garbled; the form is a planet-spacing angle times the number of stiffness cycles per radian.
- Eqs. 3.14, 3.15 (p. 72): E_t = e_tmax sin(omega t - epsilon) tooth error; r = e_R sin(theta_P t - gamma) radial error. Eq. 3.16: omega = TGP * theta_P' (tooth-error frequency equals planet tooth number times planet speed). Eqs. 3.17, 3.18 (p. 73): accelerations from differentiating twice. The source states that with TGP = 28 and e_tmax = 0.1 R_P, tooth-error accelerations are almost two orders of magnitude larger than radial-error accelerations (p. 73).
- Eq. 3.19 (p. 73) and 3.20 (p. 75): tangential planet position error e_T converted to angle e_T / (RPC_S + RPC_P); planet spacing angle delta_i = 2 pi (i-1)/3 + delta_Si, positive when the planet leads its design position, negative when it lags.
- Eq. 3.21 (p. 75): S(theta_S + T_S) = S(theta_S); synchronous period T_S.
- Eqs. 3.22 to 3.25 (p. 80): static equilibrium. Eq. 3.22: sum over i of RPC_R K_Rij (RPC_P theta_ij - RPC_R theta_Rj) = T_out. Eq. 3.23: planet torque balance including sun translation X_s, Y_s. Eqs. 3.24, 3.25: sun force balance in x and y with support stiffness K'. Eq. 3.26 (p. 80): [K]{delta}_j = {V}, with delta = [theta_R, theta_1, ..., theta_n, X_s, Y_s]^T, V = [-T_out, 0, ..., 0, 0, 0]^T; stiffness matrix K in Fig. 24 (p. 82); solved by Gaussian elimination.
- Unnumbered (p. 81): planet load F_ij = K_Sij * (relative displacement along the line of action); T_in = sum F_ij * RBC_S; T_out = sum F_ij * RBC_R. Eqs. 3.30, 3.31 (p. 83): sun bearing reactions F_xj = sum F_ij cos(alpha_i), F_yj = sum F_ij sin(alpha_i).
- Eqs. 3.32, 3.33 (p. 85): RBC' = RBC * eta_P/G, T'_out = T_out * eta_P/G. eta is "per cent effective reduction" of base circle radius from deformation, not an efficiency.
- Eq. 3.34 (p. 86): T_out = (RBC_R/RBC_P)(RBC_P/RBC_S) T_in (rigid case). Eq. 3.35 (p. 86): the same with eta_P/R and eta_S/P factors. Eq. 3.36 (p. 87): T_out' = RBC_R * sum over i of (eta_P/R * eta_S/P * GPTFE)_j.
- Eqs. 3.37 to 3.43 (pp. 87-88): nine equations of motion (driver, sun rotation, sun x, sun y, planet i, ring with J_R = (J_C + 3 J_P) + (M_C + 3 M_P) RPC^2 as Eq. 3.42b, load). Eqs. 3.44 to 3.49 (pp. 88-89): mesh force cases (contact, separated, back-side impact). Eqs. 3.50 to 3.53 (p. 90): shaft and mesh damping coefficients from critical damping ratios (shaft 0.005; mesh 0.03 to 0.10 measured, p. 90, from [6], [25]).

Static phasing (pp. 59-75). With n planets spaced equally, planets do not share identical contact conditions when sun and ring tooth counts are not divisible by n (p. 62). The report treats planets as having individual stiffness cycles, planet radial positioning error (neglected, shown small in Eqs. 3.17, 3.18) and tangential positioning error (retained). Some commercial designs (Stahl-Laval CPG) use asymmetric planet spacing (p. 73).

Synchronous period (pp. 75-76). A synchronous position repeats the engagement state of all 2n meshes. For the Fig. 7 example (three planets, as stated on p. 76): output shaft makes 2 revolutions and each planet 5 revolutions per period; 5 x 28 = 140 engagement cycles. With identical planets the period reduces to one mesh cycle.

Numerical method (p. 116): HP-1000 minicomputer; time step 5% of the shortest natural period; integration 10 times the longest natural period.

### Key findings

**Tooth counts, geometry, parameters (Table 2, p. 105; computed model, three planets)**

| Item | Value |
|---|---|
| Sun / planet / ring teeth | 25 / 24 / 73 |
| Diametral pitch | 5 |
| Pressure angle | 22.5 deg |
| Face width | 1 in |
| Addendum / dedendum | 0.20 in (1.0/P) / 0.27 in (1.35/P) |
| Theoretical contact ratio, sun/planet | 1.56 |
| Theoretical contact ratio, planet/ring | 1.78 |
| J driver / J sun / M sun | 5.000 in-lb-sec^2 / 0.040 in-lb-sec^2 / 0.015 lb-sec^2/in |
| J planet / J ring / J load | 0.033 / 2.000 / 5.000 in-lb-sec^2 |

The Fig. 7 / synchronous-position discussion (pp. 75-76) uses a different train: 28 planet teeth, ring tooth number 70 in the engagement description, a #15 planet tooth, ratio such that the planet turns 2.5 times per output revolution. The sun and ring counts of that train are not stated in the legible text. These numbers do not match Table 2. Section 4.1.3.1 gives the case as 650 lb static mesh load (4500 lb-in at the sun).

**Load sharing and planet count**

- Literature (p. 17-18, Lanchester): a three-planet system with working clearance reaches equilibrium with even load distribution; a four-pinion train assembled with the highest accuracy was less evenly loaded. Seager (p. 18): for three planets with a floating sun gear the load is shared equally irrespective of the error distribution; for more than three planets the load is no longer shared equally, and maximum planet load depends on whether the planet lags or leads its ideal position. These are theory results with constant mesh stiffness, low speed, no inertia.
- Imwalle (p. 18): equalization is either statically indeterminate (relies on tolerances) or statically determinate (floating members or self-adjusting members; Fig. 3, p. 19).
- Nakahara et al. (p. 25): a floating sun gear is not very effective in equalizing planet loads with four or more planets; an intermediate ring between planet gear and spindle (Figs. 5a, 5b, pp. 27-29) equalizes loads under relatively large errors. Fig. 5a low speed, high torque: the ring turns near planet speed and spreads planet load across the pin roller bearing. Fig. 5b high speed, high power: a floating intermediate ring driven by sun and ring gear on an oil film.
- Cunliffe and Welbourne (p. 21-22): 13-degree-of-freedom model of a star train with stationary carrier and rotating annulus, tested. Except for very highly loaded, very accurately made gears, uniform load sharing is not expected even quasi-statically. Dynamic tooth loads of 3 to 4 times mean at low-frequency resonances and 4 to 6 times at high-frequency resonances. Seven low and six high frequency modes.
- Hidaka et al. (pp. 32-36; Stoeckicht 2K-H single-stage spur train with floating sun and ring, three planets; fillet-strain measurement): load equally distributed among three planets at low input speed; mean distribution stayed near equal at higher speed while sun-tooth dynamic loading rose. Sun displacement equalized planet load at low speed; at higher speed the sun orbit became more circular and the coefficients of variation of dynamic load factor and load distribution rose sharply. Sun motion had three frequency components: mesh frequency, input revolution frequency (run-out), and revolution frequency times number of planets (assembly error and ring deformation). A ring gear that is too thin produces tip interference; except at resonance, ring rim thickness has a small effect on dynamic tooth load (p. 35).
- Jarchow and Vonderschmidt (pp. 36-38; three planets): K_gamma planet load distribution factor (1.0 is ideal) and K_V dynamic factor; their product K_gamma K_V is the load magnification factor. Three configurations: (a) all coaxial members fixed, (b) sun floating, (c) carrier floating. K_gamma fell with load in (a) and was independent of load in (b) and (c). K_gamma K_V highest in (a) and lowest in (c), increasing with sun speed. Measured and calculated; numerical factors not stated in the text.

**Floating sun gear, static (this report, computed; pp. 104-113)**

- Sun floating by setting the two perpendicular sun support stiffnesses to 1.0 lb/in; fixed by stiffness two orders of magnitude above the mesh stiffness (pp. 104-107). Fig. 28 gives mesh stiffness phasing (figure not read).
- Planet load becomes constant, independent of sun position, as support stiffness is reduced (Figs. 31a to c, p. 110). Table 3 (p. 112), max/min mesh load versus sun support stiffness K_sun, 4500 lb-in input, three planets:

| K_sun (lbf/in) | Max mesh load (lbf) | Min mesh load (lbf) |
|---|---|---|
| 1 x 10^8 | 792 | 528 |
| 1 x 10^6 | 753 | 398 |
| 1 x 10^5 | 703 | 610 |
| 1 x 10^4 | 651 | 647 |


- Sun centre moves with period one pitch, in dwell and transitional segments; one mesh cycle of the three-planet train had 12 transitions in the number of teeth in contact; the polar plot has three-lobed symmetry (pp. 113, Figs. 32, 33; figures not read).
- Conclusion a (p. 136): floating sun moves to equalize mesh loads among planets under static conditions. Conclusion b: a fixed sun distributes load by the relative stiffnesses of the effective sun/planet/ring meshes.

**Dynamic results (computed; input torque 4500 lb-in unless stated; pp. 116-133)**

- Speed range 80 to 16,000 rpm input; equivalent mesh frequency 155 to 30,000 Hz (p. 116).
- Low speed, below first resonance: floating sun gives equal planet loading; maximum load increment factor 1.04 at 650 lb static mesh load (p. 116). Matches Hidaka's equalization at very low speed (p. 117).
- Above pseudo-static speed: equal load sharing not preserved; floating sun gave higher dynamic loading than fixed sun under identical conditions (p. 118). Sun-centre locus below resonance goes from the static pattern (80 rpm) to a three-lobed orbit approaching a circle (3000 to 4500 rpm); above resonance (6000 to 9000 rpm) translation decreases (pp. 123-125, Figs. 38, 39; figures not read).
- Between 6,000 and 11,000 rpm (non-resonant) the floating-sun case shows slightly higher dynamic loads (p. 125). Planet/ring mesh has higher dynamic loading than sun/planet for a given speed.
- Dynamic factor over 2.5 indicates tooth separation and is labelled unacceptable (p. 125-128, Figs. 40-47 notes). Both fixed and floating sun reached over 2.5 at high-frequency resonance (p. 128).
- Sine tooth error on the sun teeth of 0.00025 in: tooth mesh resonance is sensitive to gear quality independent of sun fixity (p. 128, Figs. 42, 43).
- Softer input and output shafts (torsional stiffness 185,000 versus 885,000 lb-in/rad, Table 4, p. 122): floating-sun peak loads unchanged at the low-speed resonance and reduced at high speed; fixed-sun peaks reduced at low speed and slightly reduced at high speed (p. 128, Figs. 44, 45).
- Torque 5400 instead of 4500 lb-in: sun/planet operational contact ratio 1.578 to 1.623; planet/ring 1.891 to 2.021; planet/ring dynamic loading decreased (p. 133, Figs. 46, 47).
- Table 4 (p. 122) runs: K_sun 1 or 1 x 10^8 lbf/in; error 0 or 2.5 x 10^-4 in; shaft stiffness 885,000 or 185,000 lbf-in/rad; torque 4500 or 5400.

**Stated conclusions (pp. 136-137)**: (c) pseudo-static: floating sun maintains equal planet load; (d) at all higher speeds, VVMS variations and discontinuities produce dynamic effects and the floating sun cannot maintain equal distribution; (e) floating sun introduces an extra resonance region with markedly increased dynamic loads; (f) in non-resonant regions floating sun shows slightly higher dynamic loading than fixed sun; (g) high-speed tooth-mesh resonance gives the highest dynamic loads, is sensitive to tooth errors, and is unaffected by sun fixity; (h) shaft torsional stiffness changes behavior; dynamic loading decreases with more damping or higher operational contact ratio.

**Table 1 (p. 3), comparison of parallel-shaft and epicyclic trains (as listed; source and basis not stated)**

| Quantity | Turbo-pump 4360 hp, 6160/1120 rpm, 5.5:1 parallel / epicyclic | Turbo-generator 1060 kW, 6000/600 rpm, 10:1 parallel / epicyclic |
|---|---|---|
| Weight (lb) | 3400 / 2500 | 3800 / 2200 |
| Heaviest component (lb) | 1730 / 1600 | 2100 / 1500 |
| Circular pitch (in) | 0.907 / 0.605 | 0.725 / 0.518 |
| Pitch circle dia (in) | pinion 5.774, gear 31.754 / sun 4.619, planet 8.083, ring 20.785 | pinion 3.695, gear 36.950 / sun 2.474, planet 9.897, ring 22.269 |
| Pitch line velocity (fps) | 155 / 102 | 96.5 / 58.5 |
| Horsepower loss, bearing | 46.2 / 38 | 21 / 8.2 |
| Horsepower loss, tooth | 26 / 21.4 | 9 / 8.1 |
| Gearcase L x W x H (in) | 42 x 48.5 x 36 / 36 x 33 x 32 | 37 x 47 x 48 / 30 x 33 x 32 |

Other reported figures: Wilson three-speed epicyclic gearbox efficiency 99.25% (p. 17, attributed to reduced oil churning; no load or speed stated); Jumo 222 gear 3300 hp, 3200 to 1700 rpm; marine unit 5000 hp, 3770 to 550 rpm, 3 ft diameter, 2.5 ft long, under one ton (p. 6).

**Planet count in the report's own results.** The computed cases use three planets only. The statements about four or more planets (pp. 4, 18, 25) come from cited literature or the introduction and are not tested here.

**Floating members, other elements.** Floating sun only is analyzed. Ring and carrier floating are discussed in the literature review (Hidaka: floating sun and ring, p. 32; Jarchow: floating carrier, p. 37; Fig. 3 floating-member arrangement with eccentric pivots, arms, rollers and a Maltese-cross equalizing member, p. 19). Floating ring and floating carrier are not modelled. Planet tilt, assembly conditions as a tooth-count relation, and planet bearings are not treated; the only tooth-number relations given are Eqs. 2.4 and 2.5 (excitation) and the divisibility remark on p. 62.

**Ring gear flexibility (pp. 22-25).** Pintz: ring deflection causes missing and back-hitting teeth and larger dynamic factors with larger radial deflection. Tucker: ring compliance controls dynamic load increment; a ring generates lower dynamic loads than an external gear with equal errors at high speed; forcing functions listed in ascending order (ring tooth spacing error, planet spacing error, oval ring, oval planet, sun errors, oval sun, tooth mesh frequency); Campbell diagram (Fig. 4, p. 26). Botman (pp. 28-32): 9 + 3n degrees of freedom; carrier rotation lowered the lowest natural frequency about 8% at design speed; six rotational and twelve non-axisymmetric modes.

### Limitations

- Computed results for one three-planet, 25/24/73 spur train; no experiments by the authors.
- Mesh stiffness non-linear with position but dependent on assumed profiles and errors; constant damping ratio 0.1 for meshes.
- Planar model, rigid planet shafts, ring with no planar motion, no sun wobble.
- Planets above three, floating ring, floating carrier, helical gears, planet bearings and efficiency are not modelled.
- Floating sun is modeled with a support stiffness of 1.0 lb/in; fixed sun with a support stiffness two orders of magnitude above the mesh stiffness.
- The Fig. 7 synchronous-position example and Table 2 use different tooth counts.
- Text layer is noisy; equations B1, B2, 3.11, 3.12 and Tucker's W_d were not confirmed from page images.

### Topic mapping

- Ratio: Eqs. 3.1 to 3.8, Table B-1, p. 52-59, 148-152.
- Efficiency: Table 1 (hp losses), p. 5 narrative, Wilson 99.25% (p. 17). No efficiency equation.
- Load sharing and planet count: pp. 4, 17-18, 21-22, 25, 32-38 (literature); Table 3 and pp. 104-113 and 118-128 (results); pp. 76-83 (static model).
- Floating members: Imwalle, Fig. 3 (p. 18-19); Nakahara intermediate rings (pp. 25-29); Hidaka floating sun and ring (pp. 32-36); Jarchow sun and carrier (pp. 36-38); floating sun results (pp. 104-137).
- Assembly and planet position: tooth-count divisibility and phasing (pp. 59-66); tangential error (pp. 66-75); Seager conditions (p. 21).
- Planet tilt, planet bearings: no analysis; intermediate-ring bearing discussion (p. 28).

### Figures (number, page, caption; all "figure not read" unless stated)

- Fig. 1, p. 2, Planetary Gear Train; labeled drawing, sun gear input, ring gear fixed, planet carrier output; figure not read.
- Fig. 3, p. 19, PGT with Floating Members (key: 1 sun, 2 ring, 3 planets, 4 eccentric pivots, 5 arms, 6 rollers, 7 Maltese-cross-type equalizing member); figure not read.
- Fig. 4, p. 26, Campbell Interference Diagram; figure not read.
- Fig. 5a, p. 27, Low Speed Intermediate Ring Structure; Fig. 5b, p. 29, High Speed Intermediate Ring Structure; figure not read.
- Fig. 6, p. 30, Botman's Dynamic Model (One Planet Shown); figure not read.
- Fig. 7, p. 41, Three Planet PGT; Fig. 8, p. 42, Typical Phasing among Mesh Stiffnesses; figure not read.
- Fig. 9, p. 50, Conventional Gear Train; Fig. 10, p. 51, Meshing Relationships in a PGT; Fig. 11, p. 53, Line Schematic of PGT; Fig. 12, p. 54, Line Schematic of Conventional Gear Train; Fig. 13, p. 56, Start of Contact; Fig. 14, p. 58, Advancement of Contact Point along the Line of Action; figure not read.
- Fig. 15, p. 61, Mesh Stiffness as a Function of Engaged Gear Tooth Position; Fig. 16, p. 65, Position of Planets about the Sun Gear; Figs. 17 to 19, pp. 67-69, Tooth j Initiates No-Load Contact / Tooth j Initiates Fully-Loaded Contact / Tooth k Initiates Fully-Loaded Contact; figure not read.
- Fig. 20, p. 71, Tangential and Radial Positioning Errors; Fig. 21, p. 74, Modeling Tangential Positioning Error; figure not read.
- Fig. 22, p. 78, Static Model of Equivalent PGT; Fig. 23, p. 79, Coordinate System; Fig. 24, p. 82, Stiffness Matrix; figure not read.
- Fig. 25, p. 84, Gear Train Model Used for Conventional Gear Train; figure not read. Figs. 26 and 27: pp. 91-102, captions not read.
- Fig. 28, p. 106, Phasing and Magnitude of Stiffness Functions; Fig. 29, p. 108, Load Distribution for One Planet; Fig. 30, p. 109, Load Sharing among Engaged Teeth; Fig. 31, p. 111, Effect of Sun Support Stiffness on Planet Load; Fig. 32, p. 114, X and Y Displacement of Sun Gear Center; Fig. 33, p. 115, Polar Plot of Sun Gear Center Movement; figure not read.
- Fig. 34, p. 117, Planet Loading at Pseudo-Static Conditions; Fig. 35, p. 119, Movement of Sun Gear Center at Pseudo-Static Conditions; Fig. 36, p. 120, Polar Plot of Sun Gear Movement at Pseudo-Static Conditions; Fig. 37, p. 121, Fixed Sun Gear Mesh Loads at Pseudo-Static Conditions; figure not read.
- Fig. 38, p. 123, Sun Gear Center Locus below Resonance Speed; Fig. 39, p. 124, Sun Gear Center Locus above Resonance Speed; figure not read.
- Fig. 40, p. 126, Dynamic Factors for Floating Sun Gear Configuration; Fig. 41, p. 127, Dynamic Factors for Fixed Sun Gear Configuration; Fig. 42, p. 129, floating with sine error; Fig. 43, p. 130, fixed with sine error; Fig. 44, p. 131, floating with soft shafts; Fig. 45, p. 132, fixed with soft shafts; Fig. 46, p. 134, floating with increased mesh loads; Fig. 47, p. 135, fixed with increased mesh loads; figure not read.
- Fig. B-1, p. 149, Star Arrangement; Fig. B-2, p. 150, Solar Arrangement; figure not read.

### Pages read

- Read in full or nearly so: cover, contents (pp. iii-iv), Chapter I (pp. 1-9), Chapter II epicyclic review (pp. 16-38), Chapter III (pp. 39-90, including Eqs. 3.1 to 3.53), Chapter IV (pp. 104-137), Appendix B (pp. 148-152), start of Appendix C (p. 153).
- Equation pages checked as images: pp. 21, 52, 55, 57, 59 (Eqs. 2.4, 2.5, 3.1 to 3.8), p. 76, p. 105 (Table 2).
- Not read: Chapter II section 2.1 spur gears (pp. 10-16); report text of Chapter III section 3.5 after Eq. 3.53 through section 3.6 computer programs (pp. 91-103, pre-processor, processor, post-processor descriptions); Bibliography (pp. 138-139); Appendix A, VVMS development (pp. 140-147); Appendix C numerical details and Appendix D program listings (pp. 153-238); captions of Figs. 26 and 27; abstract and report documentation page, if any (not found in the extracted text).
