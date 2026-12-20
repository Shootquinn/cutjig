# Step 21.2: specific-energy method, cut geometry, UCS relation, test matrix

The Space Resources Engineer, sub-step 21.2, 2026-12-19. Feeds IP-7, IP-22 to IP-27. Tags: MEASURED, DERIVED, DECLARED, ASSUMED. Source status per entry in section 6.

## Corrections to the brief

1. **Teale (1965) primary text not read.** ScienceDirect returned HTTP 403; the Scribd upload is a one-page stub. Citation confirmed from Zhou et al. (2017) reference [1]. Teale's equation, finding, rocks and conditions are SECONDARY. IP-25 stays red until a PDF is supplied. The working relation below rests on READ sources.
2. **The kerf is a spherical shell.** The seed's planar disc A = 7854 mm² (DERIVED) is wrong for this iris. The BCTJ2 STEP holds four leaf face pairs on concentric spheres, R 67.5785 mm (core side) and 70.7535 mm (rock side), centre on the drill axis at STEP z 127.857 (MEASURED, `BCTJ2_assembly for Cutjig.step`, SPHERICAL_SURFACE entities). Leaf thickness 70.7535 - 67.5785 = 3.175 mm (MEASURED), equal to `iris.leaf_thickness`. Cut surface inside the 100 mm core is 9,391 mm², 1.196 x A; kerf volume is 29,500 mm³, 1.183 x A·t (DERIVED, section 2).
3. **`params.yaml` iris face radii are the 7 in model.** `iris.face_radius_core` 71.4375 and `face_radius_rock` 74.6125 (lines 15-16) come from `double_dong_params.py`. The 6 in BCTJ2 values are 67.5785 and 70.7535 (MEASURED). Orchestrator to update params; this file uses the BCTJ2 values.
4. **Specific energy differs from UCS in cutting tests.** In the READ scratch study, ductile-regime specific energy was 0.22 to 0.63 of UCS (DERIVED, Zhang et al. 2022 Fig. 4, Table 1).
5. **Iris closing rate sets the depth of cut per leaf pass.** Specific energy is constant only below a critical depth (0.3 to 0.5 mm, Zhang Table 2), so closing rate is a test variable.

## Range table (for The Motor Designer)

Inputs: kerf volume V_k = 29,500 mm³ (DERIVED); drill speed 30 rpm, ω = 3.14 rad/s (DECLARED, gameplan line 257); close time 94 s (DERIVED, 0.3 mm per pass, section 5); E_v = k·UCS with k = 0.2 (DERIVED, Zhang lower bound), 1.0 (DERIVED, Zhou ductile limit), 3.0 (ASSUMED, blunt-leaf ceiling for sizing; no source). UCS levels ASSUMED (section 4).

| UCS (MPa) | k | E_cut (J) | Mean cut power at 94 s close (W) | Min close time at 9.9 W (s) |
|---|---|---|---|---|
| 5 | 0.2 / 1.0 / 3.0 | 29 / 147 / 442 | 0.31 / 1.56 / 4.70 | 3 / 15 / 45 |
| 10 | 0.2 / 1.0 / 3.0 | 59 / 295 / 885 | 0.63 / 3.14 / 9.41 | 6 / 30 / 89 |
| 20 | 0.2 / 1.0 / 3.0 | 118 / 590 / 1,770 | 1.26 / 6.28 / 18.8 | 12 / 60 / 179 |
| 40 | 0.2 / 1.0 / 3.0 | 236 / 1,180 / 3,540 | 2.51 / 12.6 / 37.7 | 24 / 119 / 358 |

All E and P DERIVED. 9.9 W = 3.15 N·m cutting torque left at the drill (DECLARED, `step12.1a_motor_designer_recheck_r6.md` line 8, under the old 10 N·m cap) x 3.14 rad/s. That torque predates the DM556 drivers; The Motor Designer replaces it. Smallest cut signal: 0.31 W mean (DERIVED). Rows above 9.9 W need a longer close.

## 1. Method

**Teale's definition (SECONDARY, not usable as fact until read):** e = F/A + (2π/A)(N·T/u), thrust term F/A and rotary term 2πNT/(Au), with F thrust, A hole area, N rotary speed, T torque, u penetration rate. READ form (Zhou et al. 2017, Eqs. 24-25): total mechanical work rate / removed-volume rate.

**Terms for iris severing.**
- Axial term: zero. The drill is axially stationary during the close and carries no weight on bit (DECLARED, cut cycle `report_outline.md` line 10; memory "no drilling, precast cores").
- Rotary term: drill torque x 30 rpm while the leaves sweep round the core. The tangential cutting force on the leaf edges does this work.
- Closing term: torque driving the inner barrel against the outer barrel x relative rotation. This is the feed-force work, the analogue of Teale's thrust term. Its share is W_close/W_rot ≈ (F_n/F_s)·d/s, with d the depth per pass and s the sweep per pass (2π·50/4 = 78.5 mm at the rim, DERIVED, 4 passes per revolution ASSUMED). At d = 0.3 mm and F_n/F_s of order 1 (ASSUMED), the closing term is under 1 % (DERIVED). Cut energy is almost entirely rotary work; the group split through the PSRU is The Motor Designer's (IP-11).

**Reduction (mechanical, before the electrical calibration of IP-21/IP-22):**
E_cut = ∫(τ_d·ω_d + τ_i·Δω_i) dt between the close-start and close-end markers, minus the air-close bracket.
E_v = E_cut / V_cut (MPa = J/cm³). E_A = E_cut / A_cut,s (J/m²).

**Primary figure: per volume, E_v.** Reason: the READ cutting literature reports specific energy per removed volume in stress units (Zhou Eq. 1; Zhang Fig. 4), so E_v/UCS is dimensionless and comparable. Leaf thickness is fixed at 3.175 mm (MEASURED), so E_A is proportional to E_v for this blade set; report E_A as a secondary column.

## 2. Cut geometry

Blade path: each leaf is a 3.175 mm spherical plate (MEASURED) pivoting about axes through the sphere centre (`double_dong_params.py` 360-368). The leaf edge travels from the core rim to the axis along a meridian arc of R1·asin(a/R1) = 56.29 mm (DERIVED, a = 50 mm) while sweeping round the core at 30 rpm.

Removed volume inside a core of radius a, between spheres R1 and R2:
V_k(a) = (2π/3)·{[R2³ - (R2² - a²)^1.5] - [R1³ - (R1² - a²)^1.5]}
Cut surface (core side): A_s(a) = 2π·R1·[R1 - (R1² - a²)^0.5]

| Quantity | Value | Tag |
|---|---|---|
| R1, R2 | 67.5785, 70.7535 mm | MEASURED |
| Core radius a | 50 mm | DECLARED |
| Cap height on the cut surface | 22.12 mm | DERIVED |
| A_s(50) | 9,391 mm² (1.196 x 7854) | DERIVED |
| V_k(50) | 29,500 mm³ (1.183 x 7854 x 3.175) | DERIVED |

**Fracture before the blades meet.** The leaves cut from the rim inward; the inner ligament can break in tension or torsion before closure. Measurement on the severed face (core stub and captured piece):
1. Photograph each face along the core axis with a scale in frame.
2. Cut zone: smooth spherical surface with circumferential score marks from the leaf sweep. Fracture zone: rough, irregular surface, centred on the axis. Rim spalls count as fracture zone.
3. Trace the fracture-zone outline; projected area A_f; equivalent ligament radius r_f = (A_f/π)^0.5.
4. V_cut = V_k(a) - V_k(r_f); A_cut,s = A_s(a) - A_s(r_f).

r_f = 10, 20, 30 mm gives V_cut = 0.966, 0.862, 0.680 V_k (DERIVED). Ligament fracture energy is left out of V_cut; Zhang et al. (2022, abstract) found tensile-crack surface energy negligible against crushing energy.

## 3. UCS relation

| Source | Status | Finding | Conditions | Transfers to the iris |
|---|---|---|---|---|
| Teale 1965 | SECONDARY | Minimum specific energy ≈ compressive strength (as cited by others) | Not read | Nothing until read |
| Detournay & Defourny 1992 | SECONDARY | Cutting plus frictional-contact model; E = ε + μ·σ·A_f/A_c for a blunt cutter (as given by Zhou Eqs. 1-4) | Not read | Leaf wear adds a friction term above ε |
| Richard et al. 2012 | SECONDARY | ε well correlated with UCS over several hundred rocks (as cited by Zhou p. 4, Zhang p. 3) | Not read | Basis of k ≈ 1 in the ductile regime |
| Pessier & Fear 1992 | SECONDARY | Mechanical efficiency = minimum specific energy / MSE (as cited) | Not read | Not used |
| Zhou et al. 2017 | READ | Dimensionless MSE (E/UCS) above 1 at depth < 0.4 mm, levels near 1 at about 1 mm, for 6.5 and 9.5 mm circular cutters; projected-volume MSE overestimates at small depth (Sections 3.2, 4.1) | Lens limestone UCS 30 MPa, ambient pressure, single PDC cutter, back rake 15° | Use measured cut volume (section 2); expect E_v ≥ UCS at shallow depth from edge bluntness |
| Zhang, Le, Detournay 2022 | READ | Specific energy constant in the ductile regime, ∝ d^-1/2 in fragmentation, ∝ d^-1 in brittle (Fig. 4, Table 2). Ductile plateau about 78, 37, 14 MPa (Fig. 4, read as image) against UCS 123, 172, 43 MPa (Table 1): ratios 0.63, 0.22, 0.33 (DERIVED) | Alabama Marble, Bonne Terre Dolomite, Dunnville Sandstone; 9.0 mm slabs; depth 0.1 to 2.6 mm; ≥ 3 repeats per depth | Specific energy falls with depth per pass; ductile limit 0.3 to 0.5 mm; fixes the closing-rate rule |
| Antoljak et al. 2023 | READ | Diamond core-bit drilling specific energy 952 to 2,339 MJ/m³ (electrical, idle power subtracted) and 1,178 to 2,188 MJ/m³ (force/torque); means 1,686 and 1,614; electrical expanded uncertainty about ±1.3 %, transducer about ±54 % (Table 4) | Limestones, 50/38 mm core bit, lab drill; UCS not reported | Idle-subtracted electrical energy matched mechanical energy within 5 % on group means; supports the electrical route (IP-16) |
| Macpherson 2025 (SPE 223707) | READ, synopsis only | States MSE should not be compared with formation compressive strength; compares MSE with strain energy density | Drilling MSE theory | Plot E_v against UCS as the requested trend, not as an efficiency |
| Space-resources cutting | none found | No primary source tests a cutter severing a cast or icy core | — | — |

Working relation: E_v = k·UCS, k = 0.2 to 1.0 (READ, ductile regime), above 1 with edge bluntness (Zhou). Transfer limits: (a) the leaf is a 3.175 mm plate edge on a spherical path; the sources used PDC cutters on straight grooves; (b) the core is unconfined at the cut and can fracture before closure; (c) the ductile depth limit tracks grain size (Zhang p. 9), so aggregate size against 0.3 mm per pass matters.

## 4. Range

Cores: low-density concrete simulant replicating ice-cemented regolith compressive strength (DECLARED, `csm_sow.md` lines 24, 56, via `step0_engineer_source_extraction.md` line 98); values not delivered. Icy basaltic simulant at 6 % water behaves like soft rock (Liu et al. 2019, abstract). Collet design basis 10 MPa (DECLARED, `report_assumptions.md` line 81).

Placeholder: UCS 5, 10, 20, 40 MPa (ASSUMED; the other team's cores replace it). Expected E_v and E_cut: range table above.

## 5. Test matrix

Depth per leaf pass d = v_close / (4 passes/rev x 0.5 rev/s); for d ≤ 0.3 mm, close time ≥ 56.29/0.6 = 94 s (DERIVED; 4 passes ASSUMED; 0.3 mm from the lowest ductile limit in Zhang Table 2).

| Block | Cores | Settings |
|---|---|---|
| UCS levels (other team's cores, ≥ 3 levels) | 3 per level | 30 rpm, 94 s close |
| Leaf wear | 1 core at the first level, re-run last | same |
| Regime check, middle level | 3 cores, one each at 94, 56, 28 s close (d 0.3, 0.5, 1.0 mm) | 30 rpm |

Minimum 13 cores for 3 levels (DERIVED). Each core between two air closes (IP-20).

Plots: (1) E_v against UCS, each core a point, mean and min-max bar per level, line E_v = UCS for reference, E_v/UCS tabulated; (2) E_v against d for the regime check.

Confounds the jig controls or records:

| Confound | Control |
|---|---|
| Drill speed | Fixed 30 rpm (DECLARED) |
| Closing rate | Fixed 94 s close; regime block only varies it |
| Leaf wear | Wear core first and last; photograph leaf edges before and after the series |
| Core moisture | Record mass and cure state per core as supplied; moisture effect on E_v has no READ source |
| Core diameter | Measure d per core; V_k recomputed with measured a |
| Ligament fracture | r_f per core (section 2) |

## 6. Source list

| # | Citation | DOI / URL | Relied on | Status |
|---|---|---|---|---|
| 1 | Teale, R. (1965). The concept of specific energy in rock drilling. *Int. J. Rock Mech. Min. Sci.* 2(1), 57-73 | 10.1016/0148-9062(65)90022-7 | Equation, minimum specific energy | SECONDARY (HTTP 403) |
| 2 | Zhou, Y., Zhang, W., Gamwo, I., Lin, J.-S. (2017). Mechanical specific energy versus depth of cut in rock cutting and drilling. *Int. J. Rock Mech. Min. Sci.* 100. NETL-PUB-21652 | 10.1016/j.ijrmms.2017.11.004; https://www.osti.gov/pages/servlets/purl/1441258 | Eqs. 1-4 (pp. 3-4), Eqs. 24-25 (p. 12), Section 4.1 (pp. 13-14), conclusions (p. 17) | READ (accepted manuscript) |
| 3 | Zhang, H., Le, J.-L., Detournay, E. (2022). An experimental investigation of brittle failure mechanisms in scratch tests of rock. *Eng. Fract. Mech.* 275, 108827 | 10.1016/j.engfracmech.2022.108827; https://par.nsf.gov/servlets/purl/10388102 | Table 1 (p. 8), Table 2 (p. 10), Fig. 4 (p. 11, image), pp. 3, 9 | READ (preprint) |
| 4 | Antoljak, D., Kuhinek, D., Korman, T., Kujundžić, T. (2023). Research on interdependence between specific rock cutting energy and specific drilling energy. *Appl. Sci.* 13(4), 2280 | 10.3390/app13042280 | Eqs. 2, 6, 9, 12, 15, 16; Table 3; Table 4 | READ |
| 5 | Liu, W., Zody, Z., Bottini, C., Rostami, J., Dreyer, C. (2019). Estimation of geotechnical properties of icy lunar regolith in cryogenic environments. IAC-19,D4,5,12,x54517 | https://iafastro.directory/iac/archive/browse/IAC-19/D4/5/54517/ | Abstract | READ (abstract only; no full paper posted) |
| 6 | Macpherson, J. D. (2025). Mechanical specific energy: derivation, understanding, and relationship to formation strength. *JPT* synopsis of SPE 223707 | 10.2118/223707-PA; https://jpt.spe.org/mechanical-specific-energy-derivation-understanding-and-relationship-to-formation-strength | Synopsis text | READ (synopsis only) |
| 7 | Detournay, E., Defourny, P. (1992). A phenomenological model for the drilling action of drag bits. *Int. J. Rock Mech. Min. Sci.* 29(1), 13-23 | DOI not confirmed | Model form | SECONDARY (via #2) |
| 8 | Richard, T., Dagrain, F., Poyol, E., Detournay, E. (2012). Rock strength determination from scratch tests. *Eng. Geol.* 147-148, 91-100 | DOI not confirmed | ε against UCS | SECONDARY (via #2, #3) |
| 9 | Pessier, R. C., Fear, M. J. (1992). Quantifying common drilling problems with mechanical specific energy and a bit-specific coefficient of sliding friction. SPE 24584 | 10.2118/24584-MS | Mechanical efficiency | SECONDARY |
| 10 | Liu, W., Rostami, J., et al., Dreyer, C. (2024). Geotechnical properties of the icy lunar regolith in cryogenic environments. *J. Aerosp. Eng.* 37(1) | 10.1061/JAEEEZ.ASENG-5253 | UCS values for the range | SECONDARY (HTTP 403) |

Summaries for 21.2a (`md-summary-chat-prompt.md`): #2, #3, #4 full; #5 and #6 abstract-level. #1, #7 to #10 need PDFs before they can be summarized or cited as fact.
