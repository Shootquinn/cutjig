# Wolfrom gearbox 16 to 1: print plates (Prusa XL, bed 360 x 360)

Each plate has one STL (linear deflection 0.01, angular 0.1 rad), one STEP and one top-view PNG with the bed outline. Plates are centred on the bed, origin at the bed corner.

Threads: all 21 M6 holes carry a modelled M6 x 1.0 female thread, form copied from the root `CD Bearing Outer Race.step` (minor D4.933, major D6.119, pitch 1.0, right hand): 6 in the 80-tooth ring (22 deep), 3 in the cage post ends (35 deep), 6 radial in the housing wall, 6 radial in the flange spigot. Section through a ring thread: `thread_section.png`.

| File | Bodies | Count | Footprint | Height | Face on the bed |
|---|---|---|---|---|---|
| plate1_input_stage | housing with 100 teeth, sun, rim A planet halves (print in place) | 5 | 220.0 x 220.0 | 86.8 | flush face of housing, sun and rim A; sun hub and rim A prongs up |
| plate2_ring_flange | output flange, 80-tooth ring | 2 | 351.2 x 351.2 | 39.6 | flange: register lip face; ring: seat face (tapped holes open up) |
| plate3_cage_rim_b | cage top plate, cage output plate, rim B planet halves | 5 | 317.0 x 210.9 | 74.1 | top plate: countersink face; output plate: plate face, posts up; rim B: tooth end, prongs up |
| plate2_ring_rim_b (Quinn's plate 2) | 80-tooth ring, rim B planet halves inside its bore | 4 | 200.0 x 200.0 | 65.5 | ring: seat face (thread holes open up); rim B: tooth end, prongs up |
| individual/output_flange | output flange | 1 | 204.0 x 204.0 | 32.7 | register lip face |
| individual/cage_output_plate_posts | cage output plate with three posts | 1 | 152.0 x 152.0 | 74.6 | plate face with the 0.50 floor under the sun counterbore, posts up |
| individual/cage_top_plate | cage top plate | 1 | 160.0 x 160.0 | 6.0 | countersink face |

Output flange: the lip face is on the bed so that the thrust face on the PTFE washer prints as a top surface; support under the ring seat is 2.0 high, compared with 18.7 under the thrust face with the spigot down.
Cage output plate (25.15): the plate is 6.50 thick. The bed face is solid across the centre: a 0.50 floor closes the D34.3 counterbore for the sun hub. Section: `sun_counterbore_section.png`.
`sun_counterbore_section.png` is the detail view of the sun hub seat (floor, counterbore and gaps). The root `wolfrom_gearbox_16to1_section.png` is the overview.
Cage top plate: the countersink face is on the bed so that the planet thrust face prints as a top surface and the D18 post recesses open up.

Print set (Quinn 2026-12-30): two plates in `plates/` and three parts in `individual/`. `plates/plate1_input_stage.stl` is plate 1. Plate 2 is Quinn's slicer project `plates/plate2 planets and output ring.3mf` with its MK4 gcode (local files). `plate2_ring_flange` and `plate3_cage_rim_b` are superseded.

## Checks (log: research/quinn/cr_scratch/step25/plate_wolfrom_16.log, all pass)
- 12 bodies valid, 1 solid each, volume equal to the model. Lowest z 0.000 on each plate. Each plate is inside the bed. Highest part 86.8.
- Plate 1: smallest gap between bodies 0.136 (tooth flanks). Common volume 0.000000 mm3 on all 10 pairs.
- Plates 2 and 3: smallest gap between parts 9.0 and 5.0.
- STL read back: 5 / 2 / 5 shells, one per body. Volume -0.009 / +0.005 / -0.022 % against the solids.
- STEP read back: 5 / 2 / 5 solids.

## Faces down at under 45 deg from the bed plane
| Plate | Body | Face | Size | Height above bed |
|---|---|---|---|---|
| 1 | housing | roofs and thread faces of the 6 radial M6 threads | 11 mm2 each | 32.7 to 38.3 |
| 1 | housing | outer edge chamfer on the bed (45 deg, tessellation reads 44.3) | D220 x 1.0, 488 mm2 | 0 to 1.0 |
| 2 | flange | ring seat face inside the register lip | D200, 21377 mm2 | 2.0 (needs support) |
| 2 | flange | roofs and thread faces of the 6 radial M6 threads in the spigot | 16 mm2 each | 21.2 to 26.8 |
| 2 | ring | lower thread flanks of the 6 M6 threads (29 deg from the bed plane) | 247 mm2 each | 18.2 to 39.6 |
| 3 | top plate | 3 countersinks, 90 deg (tessellation reads 44.8) | D12.6, 20 mm2 each | 0 to 3.2 |
| 3 | cage output plate | lower thread flanks of the 3 M6 threads in the post ends (29 deg from the bed plane) | 398 mm2 each | 39.7 to 74.1 |
