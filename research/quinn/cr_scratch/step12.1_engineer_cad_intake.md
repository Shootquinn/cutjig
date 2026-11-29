# Step 12.1 CAD intake (The Engineer, 2026-11-28)

Run record: all FreeCAD runs finished. PSRU load PID 24208 (6.5 s); gear measurement PID 7356 (20:10 to 20:16, log `step12.1a_intake/psru_gears.log`); flange and races PID 43948; mesh overlap PID 43132. Each log ends in its SENTINEL line, and each JSON has a fresh mtime. Scripts and outputs are in `research/quinn/cr_scratch/step12.1a_intake/`.

## Corrections to the brief

1. **Gear face width.** "External gears are 29 mm wide" and "two 29 mm stages" (Detail 12.1, manager open section 2) read the body length. Every external gear has a 16.0 mm toothed face (MEASURED) on a 29.0 mm body (MEASURED). The other 13.0 mm is a plain hub (DERIVED). The rings are 16.0 (MEASURED). Both stages mesh over 16.0 mm, so the 16 against 29 conflict is resolved. H7 length comes from the stack below.
2. **Orchestrator axes.** `step12.1_orch_teeth.json` gives the gear axes as ±X and the housings as ±Z, with planet centres such as [12.35, -21.5, -56.01]. Those are local shapes with no global placement. In the global frame every PSRU part is coaxial on Z. Planet centres sit at r 60.000 (output) and 80.000 (input) (MEASURED). Tooth counts are unaffected.
3. **Combined ratio.** Stage 1 runs as a speed increaser (input carrier to sun, "2.67:1 ratio (increase)", docx P78). Stage 2 reduces (sun to carrier, 6). Both rings are fixed in the housing, and the two suns share one shaft (`COMPOUND001`, 0.1 mm from both sun bores, MEASURED). The net ratio is 6 / 2.667 = 2.25 (DERIVED). This answers test plan correction 2: the connection is series, with stage 1 inverted.
4. **Race files.** "CD Bearing Outer Race (Aft)" is the aft half of the inner race: same bore 102.60, same OD 133.65, mirrored 45° flank (MEASURED). The bearing has two races. The inner race is split fore and aft; the outer race is `CD Bearing Outer Race.step`.
5. **Groove form.** DN24 says "each carry V grooves". The borebot bearing has a 90° V on the inner race only. The outer race has a single circular arc, R 6.40 (MEASURED). That is not a gothic arc.
6. **Race orientation.** The CD Bearing is a radial bearing: the inner V faces +r and the outer arc faces -r. The DN24 race sits axially between two rings. The groove form transfers; the orientation is new geometry (Loftsman).
7. **N42 FCStd has no parametric features.** It holds one `BaseFeature` solid (imported). Its volume is 199461.55 mm³ against the STEP's 199461.53 (MEASURED), so the two are the same solid. LLM-PLM 2.1 holds, but there are no parameters to edit.
8. **Docx ring data.** The docx gives no ring module or helix angle. Those come only from the STEP label "100R@21.50 m=1.8608" and the measurement below.

## 1. PSRU gears (`Double Planetary - Helical Gear Remix.step`)

The method shares no code with `step12.1_orch_count_teeth.py`: 0 shared function names and 0 shared lines over 30 characters (MEASURED, T12a-1).
- **Teeth:** a circle at the mid-tooth radius is intersected with the solid, and the material arcs are counted.
- **Toothed face:** z-scan of transverse sections, then bisection.
- **Helix:** the arc-centre shift summed over 1 mm steps.
- **Hand:** confirmed by point-in-solid sampling (`probe_hand.py`) and by zero ring-planet overlap in the assembled pose.

Global frame: the axis is Z, the output stage is low, the input stage is high.

| Gear | Z | Tip Ø | Root Ø | Face (toothed z) | Body | Hand | Lead | β at pitch | Bore Ø / hub Ø |
|---|---|---|---|---|---|---|---|---|---|
| Out sun | 20 | 44.00 | 34.57 | 16.00 (12.23–28.24) | 29.0 | L | 324.0 | 21.2° | 15.0 / 32.0 |
| Out planet ×3 | 40 | 82.32 | 73.27 | 16.01 (12.23–28.24) | 29.0 | R | 642.4 | 21.4° | 19.6 / 58.8 |
| Out ring | 100 int | 195.0 | 204.0 | 16.00 (12.24–28.24) | 16.0 | R | 1598.7 | 21.5° | blank OD 220.0, no holes |
| In sun | 60 | 124.00 | 114.84 | 16.01 (44.34–60.34) | 29.0 | L | 965.5 | 21.3° | 25.0 / 65.0 |
| In planet ×5 | 20 | 42.68 | 33.53 | 16.00 (44.34–60.34) | 29.0 | R | 321.8 | 21.3° | 14.55 / 31.04 |
| In ring | 100 int | 195.0 | 204.0 | 16.00 (44.34–60.34) | 16.0 | R | 1598.8 | 21.5° | blank OD 220.0, no holes |

All values above are MEASURED, except β = atan(2π r_p / lead), which is DERIVED with r_p = m_t Z / 2.

Transverse module m_t = 2.000 (DERIVED). It comes from the measured centre distances: 60.000 = m_t(20+40)/2 and 80.000 = m_t(60+20)/2. The normal module is 2 cos 21.5° = 1.8608 (DECLARED, STEP label). The helix measures 21.2° to 21.5° (MEASURED) against 21.5° (DECLARED). The 0.3° spread is the method's resolution on the small gears.

Hubs face away from the ring plane: the output gear hubs extend toward -Z and the input gear hubs toward +Z (MEASURED).

The BOM matches the model: KHG2-20R ×5 (input planets), KHG2-20L ×1 (output sun), KHG2-40R ×3, KHG2-60L ×1 (docx Table 1, DECLARED). The model labels the 60 as "60t pinion khk".

**Agreement with `step12.1_orch_teeth.json`:** all 12 tooth counts agree. Tip radii agree to 0.001 mm. Root radii differ by 0.03 to 0.07 mm, because the orchestrator sliced at the body mid-length and these slices are at the toothed mid-face. Axis frames differ (correction 2).

Mesh overlap in the assembled pose (MEASURED):
- Planet / ring: 0.0 mm³ both stages (in-stage 0.002).
- Out planet / sun: 3.2 mm³.
- In planet / sun: 29.6 mm³. The model has no backlash at this phase.

### Mesh conditions (DERIVED from MEASURED counts)

| Check | Output | Input |
|---|---|---|
| Z_r = Z_s + 2 Z_p | 100 = 20 + 80 ✓ | 100 = 60 + 40 ✓ |
| (Z_r + Z_s) / n_p | 120/3 = 40 ✓ | 160/5 = 32 ✓ |
| Planet spacing (MEASURED) | 30/150/270, 120.000° ✓ | 18/90/162/234/306, 72.000° ✓ |
| Centre r, m_t(Z_s+Z_p)/2 vs MEASURED | 60 vs 60.000 ✓ | 80 vs 80.000 ✓ |
| Hands: sun/planet opposite, planet/ring same | L/R/R ✓ | L/R/R ✓ |
| Stage ratio 1 + Z_r/Z_s | 6.000 (reduction) | 2.667 (increase, docx P78) |
| Combined | 6 / 2.667 = 2.250 | |

The docx typo "60 tooth planet gears" is confirmed (docx P79, line 61 of a paragraph dump). The 60-tooth control fails this table: 20 + 120 = 140 ≠ 100, and the centre radius would be 80 ≠ 60.

### Axial stack and back cap envelope (H7, global z, MEASURED)

| Member | z from | z to | Length | Max Ø |
|---|---|---|---|---|
| Output spider plate | ≈-13.6 | -1.77 | ≈11.9 | 168.0 |
| Output spider shaft (prop side) | -96.38 | ≈-13.6 | 82.8 | 32.0 / 24.9 |
| Output gear bodies (toothed 12.23–28.24) | -0.77 | 28.24 | 29.0 | 82.3 (planet), ring 220 |
| Gap between rings | 28.24 | 44.34 | 16.1 | |
| Input gear bodies (toothed 44.34–60.34) | 44.34 | 73.34 | 29.0 | ring 220 |
| Input spider plate | 74.34 | ≈86.1 | ≈11.8 | 192.0 |
| Input spider shaft | ≈86.1 | 119.92 | 33.8 | 25.0 |
| Sun shaft (`COMPOUND001`) | -12.72 | 81.34 | 94.05 | 24.8 |
| Gearbox housing tube | -26.67 | 95.34 | 122.0 | OD 236.0, ring seat Ø220.0, bore Ø212.0 |
| Housing cover | 95.34 | 119.92 | 24.6 | 280 |
| Thrust bearing housing and covers (prop thrust) | -126.67 | -26.67 | 100.0 | |

- Planetary core, spider plate to spider plate: about 99.7 ±1 mm (DERIVED; plate faces sampled at 1 mm).
- Gear bodies alone: 74.10 (DERIVED).
- PSRU gearbox housing with its cover: 146.6 long and 236 OD (MEASURED). This confirms "about 240" (DN24).
- The new back cap needs no thrust-bearing housing, because there is no propeller (DERIVED). The minimum axial envelope is the 99.7 core plus the rod-to-sun coupling and the end walls (12.1b).

## 2. Docx (`316 PSRU Project...docx`; P = paragraph index)

| Item | Value | Ref |
|---|---|---|
| Engine torque, speed | 210 N m at 5600 rpm, 123 kW, redline 6250 | P24, P29, P95, P31 |
| Target and achieved ratio | 2.15 target; 2.247 (6/2.67) | P31, P80 |
| Prop rpm limit | 2600 | P114 |
| Input stage | sun 60, planets 20 ×5, ring 100, 2.67 increase | P78 |
| Output stage | sun 20, planets "60" (typo, 40) ×3, ring 100, 6 reduction | P79 |
| Spur mock-up history | 54/21/96 (2.78), combined 2.158 | P69, P70 |
| Helical thrust | suns thrust against each other; spiders react | P110 |
| BOM | KHG2-20R ×5 $76.60, KHG2-20L ×1 $76.60, KHG2-40R ×3 $125.65, KHG2-60L ×1 $193.11; total $1029.66, rings excluded, 30-day lead | Table 1, P82, P83 |
| Rings | custom; press-in; one quote $267 shipped | P71, P84 |
| Bearings | 6677K94 tapered roller (29.58 kN thrust dyn.); 1418N105 (25 mm) | P115, P117 |
| Case | 6061, about 17 kg; PSRU under 40 kg | P163 |

All docx values are DECLARED.

## 3. CD Bearing races (files share one frame, axis Z, +Z = "Fore")

| Item | Inner, fore half | Inner, aft half ("Outer Race (Aft)") | Outer race |
|---|---|---|---|
| ID / OD | 102.60 / 133.65 | 102.60 / 133.65 | 136.65 / 154.08 |
| z, height | 937.03–947.23, 10.20 | 921.83–932.03, 10.20 | 912.57–947.23, 34.66 |
| Groove | 45° cone flank r 59.30 to 66.83, faces -Z/+r | 45° flank, faces +Z/+r | circular arc R 6.40, centre r 65.851, z 934.530, faces -r; depth 3.92 from bore |
| Holes | 6 × tapped M4 (modelled threads r 2.03/1.62), PCD 110.6, 30°+60°n | 6 × Ø4.2, Ø8.0 counterbore, PCD 110.6 | 12 × radial tapped M6 (r 3.06/2.47), z 918.57, 30° spacing |

All values in the table are MEASURED.

- **V groove:** the flanks meet at r 56.80, z 934.53. Included angle 90° (MEASURED).
- **Axial gap between the inner halves at the bore:** 5.00 (MEASURED). The bolts close it against the balls, so this is the preload or adjustment gap (DERIVED).
- **Ball:** 12.7 (DECLARED). The ball touches both 45° flanks with its centre at r 56.80 + 6.35√2 = 65.780 (DERIVED). Pitch circle Ø131.56 (DERIVED). The outer groove centre is at Ø131.70 (MEASURED).
- **Outer radial clearance:** 72.251 - (65.780 + 6.35) = 0.12 (DERIVED).
- **Contact angle:** 45° on each inner flank (DERIVED from the 45.00° cone). The outer arc has conformity r_groove / r_ball = 6.40 / 6.35 = 1.008 (DERIVED), with a 0° contact angle under radial load.
- **Load directions:** the V carries axial load both ways plus radial load.
- **Ball count:** not modelled. Chord form 2R sin(π/n) ≥ 12.7 at R 65.78 gives n_max 32, with a 0.20 mm total gap (DERIVED). 31 balls give 0.61 mm.
- **Assembly:** balls load with the fore half removed.

## 4. Flange: Flange.stl against N42 (H8)

STL against N42 STEP (MEASURED):

| Quantity | STL | N42 STEP | Result |
|---|---|---|---|
| Volume, mm³ | 199624.6 | 199461.5 | +0.08% |
| Area, mm² | 71832.7 | 71910.3 | -0.11% |
| X/Y extent (optimal bbox) | ±81.44 | ±81.44 | match |
| Z extent | -20.767 to 27.686 | -20.767 to 27.686 | match |
| Section areas at 8 z levels | | | within 0.05% |
| Brim r max | 81.440 | 81.440 | match |
| Tube r max | 53.650 | 53.650 | match |

- Probe defect: a ninth level, z -19, returned 0 on the STEP side because the box intersection failed. It is excluded.
- The FreeCAD default STEP bbox reads ±88.15. That is toroid-face slack; the optimal bbox is ±81.44.
- **Match: yes. N42 FCStd is the source.**
- `Flange.3mf` (2026-11-25) post-dates both files and was not compared.

N42 interface (N42 frame, axis Z, brim at +Z; MEASURED):

| Feature | Value |
|---|---|
| Brim | OD 162.88; z 21.336 to 27.686 (6.35 thick) |
| Brim faces | top z 27.686, annulus r 50.65–80.63; underside z 21.336, annulus r 61.65–80.94 |
| Bolt pattern | 12 × Ø6.30 through, PCD 142.01, at 0° + 30°n, 0.5 chamfers |
| Tube | OD 107.30, z -18.77 to 13.34, R 8 fillet into the brim |
| Bore | Ø97.30, from z -8.62 open to the top face |
| Crown | bottom face z -20.767; inner floor z -16.417 (4.35 thick), flat r 26.7–44.1 |
| Crown, central | 40° cone boss; axial through-path Ø26.5 pocket (z -20.77 to -11.27), Ø15.0 (to -6.02), Ø8.6 (to -1.42) |
| Crown, ±X | channel 10–12 wide, r 19.2–53.65, z -17.3 to -12.3; transverse threaded hole on X at z -17.3 |
| Bevel attachment | none on N42. The brim underside annulus, the 12-hole pattern and the brim OD (pilot) are the only faces. A 340 OD integral bevel needs a new flange part (DN24 "integral") |

Free paths for the rod:

| Path | Location | Rod limit |
|---|---|---|
| (a) Coaxial | Ø8.6 bore on the sun axis | rod ≤ 8.6 less clearance |
| (b) Crown floor annulus | r 26.7–44.1, outside \|y\| ≤ 6 | ≤ 13.4 with 2 mm walls |
| (c) Brim, radial band | r 61.65 to 67.86, between fillet and bolt holes | 6.2 band, 2.2 with walls |
| (c) Brim, between holes | at 15° + 30°n | 30.9 chord gap, ≤ 15.8 with walls at r 71.5 |

All rod limits are DERIVED.

## 5. Intake numbers for the test plan

| Check | Numbers |
|---|---|
| T12a-1 | 0 shared function names, 0 shared lines; counts agree |
| T12a-2 | table in section 1 |
| T12a-7 | V 90° included, contact 45°, conformity 1.008, PCD 131.56, n_max 32 |
| T12a-13 | ring blank OD 220.0, housing OD 236.0, core 99.7, gear bodies 74.10 |
| T12a-14 | section 4 |
| T12a-12 | free paths (a) to (c) |

