# Zhang 2022 - Brittle Failure Mechanisms in Scratch Tests of Rock
## Comprehensive Technical Summary

## Citation

Zhang, H., Le, J.-L., & Detournay, E. (2022). An experimental investigation of brittle failure mechanisms in scratch tests of rock. *Engineering Fracture Mechanics, 275*, 108827. https://doi.org/10.1016/j.engfracmech.2022.108827

Publisher URL: https://par.nsf.gov/servlets/purl/10388102 (preprint submitted to Engineering Fracture Mechanics, 26 September 2022)

Journal, volume and DOI are unconfirmed from the document; they are carried from the Step 21.2 method file.

## Metadata

Laboratory scratch-test study · Department of Civil, Environmental and Geo- Engineering, University of Minnesota · Preprint, 36 pages, September 2022 · Open-access preprint (NSF PAR); data on the University of Minnesota Digital Conservancy

---

## Abstract

Scratch tests on three rocks at depths of cut 0.1 to 2.6 mm identify three regimes by specific energy scaling and failure mode: ductile (specific energy constant with depth), fragmentation (varies as d^-1/2) and brittle (d^-1). Video synchronized with force records and SEM fractography show flake-like chips come from shear fracture and chunk-like chips from tensile cracks initiated by a crushed zone. For one tensile chipping event, work done is about two orders of magnitude above the tensile-crack surface energy.

---

### Background and objective

The scratch test moves a cutter parallel to a free surface at imposed depth d and velocity, with cutting force F_s and normal force F_n recorded (Fig. 1). Specific energy ε is energy per unit volume cut. Earlier work held that specific energy in the ductile regime is independent of d and correlated with UCS across several hundred rocks (refs 9, 38, 39; p. 3, p. 11). Earlier literature used two regimes (ductile and brittle) and attributed the d^-1/2 regime to tensile cracking; the paper argues sub-horizontal tensile cracks appear in the d^-1 regime and that the d^-1/2 regime is dominated by shear (pp. 4-5).

### Methods and scope

- Apparatus: Wombat rock scratcher (EpsLog); stepper-driven cart; load cell; LabVIEW acquisition at 600 Hz; force precision about 1 N up to 4,000 N. Cutter: sharp rectangular PDC, width 10 mm, rake 15 degrees; edge radius about 30 micrometres. Velocity 12 mm/s for the analysed tests (range 5 to 30 mm/s possible); force resampled to 0.1 mm spatial resolution (p. 6-7).
- Video: iPhone 11 on the cart, 60 and 240 fps, synchronized to force; 0.2 mm and 0.05 mm of travel per frame.
- Samples: slabs 300 mm long, 9.5 mm cut and ground to 9.0 mm thick (+/- 0.1 mm), 45 mm high; oven dried 150 C for 24 h, then held in air at least 24 h (p. 8).
- Depths: 0.1 to 2.6 mm; steps 0.05 mm (0.1 to 0.5), 0.1 mm (0.5 to 1.0), 0.2 mm (1.0 to 2.6); at least 3 repeats per depth; leveling cuts between tests (p. 8).

Table 1 (p. 8, read as image):

| Rock | Density (g/cm3) | UCS (MPa) | Tensile (MPa) | Young's modulus (GPa) | Toughness (MPa sqrt m) |
|---|---|---|---|---|---|
| Bonne Terre Dolomite (BTD) | 2.5 | 172 | 8.5 | 24.3 | 1.6 |
| Alabama Marble (AM) | 2.73 | 123 | 5.1 | 24.8 | 1.13 |
| Dunnville Sandstone (DS) | 1.85 | 43 | 2.0 | 7.9 | 0.18 |

### Key findings

**Regime ranges, Table 2 (p. 10), depth of cut in mm.**

| Rock | Ductile | Fragmentation | Brittle |
|---|---|---|---|
| AM | 0.1 to 0.5 | 0.5 to 2.0 | 2.0 to 3.0 |
| BTD | 0.1 to 0.3 | 0.3 to 1.4 | 1.4 to 3.0 |
| DS | 0.1 to 0.5 | 0.5 to 2.6 | 2.6 to 3.6 |

The lower ductile limit d0 = 0.1 mm is set by the scratcher. The physical ductile lower limit is likely the mean grain size: O(0.1) mm for medium-grained sandstone, O(0.001) mm for shale (p. 9). The fragmentation transition depth scales as (K_Ic/q)^2, q the UCS (p. 9).

**Specific energy plateaus, Fig. 4 (p. 11, read as image, values approximate).** Ductile-regime specific energy about 78 MPa for AM, about 37 MPa for BTD, about 14 MPa for DS, flat with depth. Beyond the ductile limit the log-log plots follow d^-1/2 then d^-1. The ductile-to-fragmentation transition is sharp for DS and BTD, gradual for AM. BTD brittle-regime data scatter randomly, attributed to heterogeneity and short scratch length (O(10) cm).

| Rock | UCS (MPa) | Plateau (MPa, Fig. 4) | Plateau / UCS |
|---|---|---|---|
| AM | 123 | about 78 | about 0.63 |
| BTD | 172 | about 37 | about 0.22 |
| DS | 43 | about 14 | about 0.33 |

The ratio column is arithmetic on the table and figure values; the paper does not state it.

**Heterogeneity (Section 4, pp. 11-12).** Ductile force signals at 0.2 mm are reproducible between repeats. MODWT low-pass filtering at 0.94 Hz gave coefficients of variation 0.169 (BTD), 0.126 (AM), 0.089 (DS).

**Fragmentation regime (Section 5).** Powder plus thin flake-like chips; flake size and volume fraction increase with depth; shear fracture dominates; force shows a saw-tooth pattern whose peak spread grows with depth. Force seldom reaches zero.

**Brittle regime (Section 6).** Three chipping patterns: shear-induced flake chips (AM and DS), tensile chunk chips (BTD), and surface-instability buckling of a beam of rock above a surface-parallel crack (DS at 2.6 mm; BTD cases shown). Tensile cracking was commonly seen in BTD and rarely in AM or DS. Tensile cracks follow a powdery crushed zone at the cutter tip; flake chips form without one. Mean sub-horizontal crack length in BTD rises linearly with depth, y = 15.13x - 7.79, R² = 0.97 (Fig. 19). Fracture surfaces: flake chips rough, chunk chips smooth (SEM).

**Energy partition (Section 7, pp. 24-25).** W = integral of F_s dx over a chipping event; crack surface energy J_s = 2 gamma w L, gamma = K_Ic^2/E. For one BTD event at 2.0 mm depth: work in stage 3 (x0 = 106.6 mm, 0.5 mm of travel) 0.72 J; crack length 5.1 mm, slab 9 mm; J_s about 10^-3 J. Tensile-crack surface energy is about two orders of magnitude smaller than the external work. Sound and heat energy could not be estimated; the paper cites Linquist for surface energy at 2 to 3 % of total in hard rock cutting.

### Limitations

Slab tests with cutter width exceeding slab thickness (no sidewall effect); one cutter geometry; velocity 12 mm/s; BTD heterogeneity obscures the d^-1 law; energy partition analysed for a single event; sound and heat dissipation not measured; the d^-1 law can be observed only in sufficiently homogeneous rock.

### Topic mapping

Specific energy versus depth of cut and cutting regimes (Sections 3, 5, 6); ductile specific energy against UCS (Sections 1, 4, Fig. 4); rock properties (Table 1); chip morphology and fracture mechanism; energy partition (Section 7); heterogeneity from force signals.
