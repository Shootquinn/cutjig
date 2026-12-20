# Zhou 2017 - Mechanical Specific Energy versus Depth of Cut
## Comprehensive Technical Summary

## Citation

Zhou, Y., Zhang, W., Gamwo, I., & Lin, J.-S. (2017). Mechanical specific energy versus depth of cut in rock cutting and drilling. *International Journal of Rock Mechanics and Mining Sciences, 100*. https://doi.org/10.1016/j.ijrmms.2017.11.004

Publisher URL: https://www.osti.gov/pages/servlets/purl/1441258 (accepted manuscript, NETL-PUB-21652)

Journal, volume and DOI are unconfirmed from the document: the manuscript has no journal title block. They are carried from the Step 21.2 method file.

## Metadata

Analytical, finite-element and experimental study · Louisiana State University; U.S. DOE National Energy Technology Laboratory; University of Pittsburgh · Accepted manuscript, 21 numbered pages, undated on its face · Open-access author manuscript (OSTI)

---

## Abstract

Derives a model of dimensionless mechanical specific energy (MSE) against depth of cut for a circular drag cutter with a growing wear flat, extending the Detournay and Defourny cutting-plus-friction model. Compares it with a finite-element model of a single cutter, with single-cutter data in soft rock at ambient pressure (Richard et al. data), with single-cutter data in high-strength rock at 103 MPa confinement, and with full-bit data under confinement.

---

### Background and objective

MSE is energy per unit volume of rock removed. Rate of penetration (ROP) is proportional to depth of cut per revolution, which equals depth of cut for a single cutter (p. 2). The paper treats the ductile failure mode of shallow cuts, with drag (PDC) bits only. The objective is a simple expression for MSE versus depth of cut that includes wear-flat evolution (p. 2).

### Methods and scope

**Model (Section 2, pp. 3-10).** For a sharp rectangular cutter, E = F_hc/A_c, the intrinsic specific energy ε (Eq. 1). For a blunt cutter, E = F_hc/A_c + μσ A_f/A_c, where A_f is the wear-flat area, μ the friction coefficient, σ the contact stress (Eq. 2). Drilling strength S = (F_vc + F_vf)/A_c (Eq. 3). Normalizing by unconfined compressive strength σ_c gives E' = ε0 + μσ' A_f/A_c (Eq. 4), with ε0 = ε/σ_c, and ε0 ≈ 1 for rectilinear cutting under ambient pressure, from extensive data cited (refs 26-28, p. 4). For a rectangular cutter with wear-flat length l and depth d, E' = ε0 + μσ' l/d (Eq. 5), so MSE falls with depth when the wear flat is fixed.

For a circular cutter with wear-flat length growing at rate K = dl/dτ, the model reduces to E' ≈ ε0 + ξ1/(d/d_r)^ξ2 (Eq. 15), d_r = 1 mm. Special cases: ξ1 = ξ2 = 0 for an initially sharp cutter with no wear growth; ξ2 = 1 for an initially blunt cutter without wear growth (p. 8). Under confinement the normalizing strength is the confined compressive strength, CCS = 2c cosφ/(1 - sinφ) + [(1 + sinφ)/(1 - sinφ)]σ3 (Eq. 17), and the same form applies (Eq. 18). Drilling efficiency is the inverse of dimensionless MSE (Eq. 26, p. 17).

**Finite-element model (Section 3, pp. 10-13).** LS-DYNA, Continuous Surface Cap material, tetrahedral elements (645,140 for rock), rock sample 11 mm wide, 23.4 mm long, 3 mm high, finest mesh 0.25 mm. PDC cutter 13 mm diameter, 2 mm thick. Rock: Vosges sandstone, grain size 0.15 to 0.45 mm, UCS 39 MPa. Depth rises linearly from 0 to 1.5 mm, maximum cut width 8.4 mm. Two MSE definitions are computed: projected volume (E_p = F/A_p, swept area) and actual removed volume (E_a = F/A_a, Eqs. 24-25).

**Experiments reanalysed (Section 4, pp. 13-16).**
- Soft rock, ambient pressure: Richard et al. scratch tests on low-strength sedimentary rocks, circular cutters of radius 6.5 and 9.5 mm, depths under 1 mm, depth measured by micrometer after cutting.
- Hard rock, high pressure: NETL Ultra-deep Drilling Simulator, single PDC cutter 16 mm diameter, 1.8 mm thick, chamfered edge; rock UCS about 110 MPa, estimated CCS about 317 MPa; confining pressure 103 MPa; mineral oil; depth ramped 0 to 1.5 mm; actual cut area from confocal laser microscope.
- Full bit (Section 5, pp. 16-17): TerraTek tests in Crab Orchard sandstone, CCS about 593 MPa at 76 MPa confinement.

### Key findings

- FEM, sharp cutter: the actual-volume dimensionless MSE is nearly independent of depth over 0.3 to 1.3 mm. The projected-volume MSE falls with depth then levels, and overestimates at small depth. Actual removed area exceeds projected area because one or two element layers below the cutter are damaged and deleted (p. 12-13).
- Soft rock, ambient (Fig. 9, p. 13-14): fitted ε0 = 1.0 fixed. Radius 6.5 mm: ξ1 = 0.18, ξ2 = 0.96, R² = 0.93. Radius 9.5 mm: ξ1 = 0.10, ξ2 = 1.04, R² = 0.81. Interface friction coefficient about 1.2. Contact stresses about 44 and 27 MPa from mean wear-flat length l0 about 0.065 mm. Dimensionless MSE exceeds 1 below about 0.4 mm depth and levels near 1 at about 1 mm. ξ2 ≈ 1 indicates a near-constant wear flat under ambient pressure.
- Hard rock, 103 MPa (pp. 15-16): fits with ε0 = 1.0, 1.5, 2.0 give ξ1 = 2.65, 2.19, 1.76; ξ2 = 0.57, 0.63, 0.71; R² = 0.88, 0.87, 0.86. Final wear-flat length about 2.7 times initial for ε0 = 1.0. Predicted dimensionless MSE at 0.2 mm is 7.63, 7.54, 7.52 across the three ε0 values (within 2 %); within 5 % at 1.2 mm.
- Full bit, Crab Orchard sandstone: ε0 = 1.0, 1.5, 2.0 give ξ1 = 2.08, 1.77, 1.47; ξ2 = 0.49, 0.53, 0.56; R² = 0.89, 0.88, 0.88. Drilling efficiency about 30 to 50 % at depths 0.5 to 1.5 mm and under 10 % below 0.1 mm (p. 17).
- Confined ε0 ranges from 1 to about 2.5 to 4.0 at roughly 7 MPa confinement in cited data (p. 9); the upper bound used for the 103 MPa test is 2.4 (p. 15). Drilling efficiency converges to about 30 to 40 % in cited experiments (p. 10).

| Case | UCS or CCS (MPa) | Cutter | Depth range (mm) | Fit R² |
|---|---|---|---|---|
| Soft sedimentary, ambient | not stated in the manuscript | circular, r = 6.5 mm | under 1 | 0.93 |
| Soft sedimentary, ambient | not stated | circular, r = 9.5 mm | under 1 | 0.81 |
| High-strength rock, 103 MPa | UCS about 110; CCS about 317 | PDC 16 mm | 0 to 1.5 | 0.86 to 0.88 |
| Crab Orchard sandstone, 76 MPa | CCS about 593 | full bit | not stated | 0.88 to 0.89 |

### Limitations

Drag (PDC) bits only; ductile mode only. ε0 under confinement rests on few data. Initial and final wear-flat lengths in the UDS test could not be measured accurately. The FEM erosion algorithm required tuning of dynamic strength to match laboratory cutting force. Figures were not read as images.

### Topic mapping

Specific energy definitions (Eqs. 1-5, 24-25); specific energy versus UCS under ambient pressure (Section 2.1, Section 4.1); depth-of-cut dependence of MSE; projected versus actual removed volume (Section 3.2, conclusions p. 17); cutter wear flat.
