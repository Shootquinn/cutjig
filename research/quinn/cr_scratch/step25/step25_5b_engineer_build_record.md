# Step 25.5e / 25.10 / 25.15 build record: 16 to 1 Wolfrom gearbox, herringbone, Quinn's fabrication method
Files. Root: `wolfrom_gearbox_16to1.FCStd` (22 bodies, QMOD coordinates, colours), `wolfrom_gearbox_16to1.step` (45.2 MB, M6 threads modelled), `wolfrom_gearbox_16to1_section.png`, `wolfrom_gearbox_16to1_iso.png`, `wolfrom_gearbox_16to1_planet_fork.png`. In `research/quinn/cr_scratch/step25/`: `build_wolfrom_16.FCMacro` and `.log`, `check_wolfrom_16.py` and `.log`, `render_wolfrom_16.FCMacro` and `.log`, `thread_check_wolfrom_16.py` and `.log`, `thread_section_wolfrom_16.FCMacro` and `.log`. The cutaway mp4 and gif in the root show the 25.5c model.
Teeth: 20 / 40 / 20 / 100 / 80, three planets, width 32.0 per band (two halves of 16.0), helix 15.0 deg, transverse module 2.0, normal module 1.9319, pressure angle 20 deg, backlash 0.30 circular per mesh. `FACE_W` and `BETA` are the first two parameters of the macro.

## Parts (12 printed, 1 washer, 9 screws)
| Body | Count | Description |
|---|---|---|
| `wg_ring_housing` | 1 | OD 220.00, z 1715.89 to 1802.69; 100 teeth z 1770.19 to 1802.69 (the top face); plain bore D206 below the teeth, wall 7.00; 6 radial M6 x 1.0 threads through the wall at z 1767.49, thread from r 102.6 to the OD |
| `wg_sun` | 1 | one piece: 20 teeth z 1770.69 to 1802.69, hub D34 on the output side down to z 1731.09; 16.20 A/F socket through (0.10 per flat over the 16.00 bar, 25.14), 71.60 long |
| `wg_planet_a_000/120/240` | 3 | rim A, 40 teeth z 1770.69 to 1802.69, two prongs centred 180 deg apart down to z 1737.19 |
| `wg_planet_b_000/120/240` | 3 | rim B, 20 teeth z 1737.19 to 1769.19, two prongs up to z 1802.69 |
| `wg_output_ring` | 1 | plain ring: 80 teeth over the full height z 1730.09 to 1769.69, OD 200.0 (wall 17.59 at the tooth root), 6 M6 x 1.0 threads 22 deep from the underside at r 91.5 |
| `wg_output_flange` | 1 | plate D204 z 1718.09 to 1730.09, register lip 2.0 high around the ring OD, spigot OD 133.15, bore 112.0, 6 radial M6 x 1.0 threads through the spigot wall at z 1708.39, 6 countersunk D6.2 holes at r 91.5 |
| `wg_cage_output_plate` | 1 | plate D152 z 1730.39 to 1736.89 (6.50 thick, 25.15); centre counterbore D34.3 on the D34 sun hub, 6.00 deep from the plate top, over a solid floor 0.50 thick (z 1730.39 to 1730.89); three integral D18 posts at r 60.0 up to z 1804.99, 68.10 above the plate top; M6 x 1.0 thread 35 deep in each post end; outer edge of the bed face (z 1730.39) square, no chamfer (25.13) |
| `wg_cage_top_plate` | 1 | plate D160 z 1802.99 to 1808.99, centre hole D24, three D18 recesses 2.0 deep over the post ends, three countersunk D6.2 holes |
| `wg_screw_m6_cage_a/b/c` | 3 | M6 x 30 countersunk, top plate to post ends |
| `wg_screw_m6_flange_a..f` | 6 | M6 x 30 countersunk, flange to ring, heads 0.30 below the thrust face |
| `wg_ptfe_washer_bottom` | 1 | D204 / 162 x 2.0, z 1715.89 to 1717.89, existing part |

## M6 threads (Step 25.10)
- 21 female threads: 6 in the 80-tooth ring, 3 in the cage post ends, 6 in the housing wall, 6 in the flange spigot. The screw bodies are plain D6.0 x 30.
- Form copied from the root `CD Bearing Outer Race.step`: minor r 2.4666 (crest flat 0.197), major r 3.0597 (root flat 0.145), pitch 1.000, flank 29.0 deg from the radial line, right hand, no lead-in chamfer.
- Built as one male stud per hole length (core D4.933 plus a ridge of quarter-turn ruled-helicoid segments, gameplan Design Note 19), copied to each hole and subtracted. Build 87.8 s.
- Measured on the built bodies (`thread_check_wolfrom_16.log`): minor r 2.4666, major r 3.0597, pitch 1.0000, crest flat 0.197, root flat 0.145, right hand in all four bodies; the reference reads the same. Each threaded body valid, one solid, one closed shell.
- Section through a ring thread: `wolfrom_prints/thread_section.png`.
## Planet fork
- Bore D18.3 on the D18 post (0.15 radial); the post is the journal for both halves over the full 65.50 planet length.
- Four prongs, two per half, fill the tube between r 9.15 and r 13.90. Pocket radius in the other half 14.00 (0.10 radial). Rim B wall under the tooth root (r 17.585): 3.585.
- Flanks: V section, faces 30 deg from the radial plane, 1.371 deep at mid wall. The rim A prong flank is the groove, the rim B prong flank is the ridge; a prong cannot move inward or outward past its neighbours.
- Taper 2.0 deg along the axis. Rim A prong half width 50.69 deg at its root (the flush face), 39.31 deg at its tip; rim B prongs are the complement. Flanks meet line to line when the halves are closed.
- Lash between the halves at the seated position: 0. Flank gap opens 0.024 per 1.0 of axial separation (about 0.24 deg of lash per 1.0). Axial float between the cage plates: 0.30 each side.
- Clocking: rim B tooth on a rim A tooth (the 25.5c offset, 0 deg), fixed by the prong positions; the halves close in one position per half turn.
## Sun and rod
- Hub end z 1731.09 is 0.20 above the counterbore floor (z 1730.89). Hub D34 in the D34.3 counterbore: 0.15 radial, 5.80 engagement (z 1731.09 to 1736.89). This clearance and length permit 3.65 deg of sun tilt at two-point contact (2.96 deg from 0.30 / 5.80).
- Socket z 1731.09 to 1802.69. Present rod (101.24 long, bottom z 1783.06): 19.63 engagement. 46.00 engagement puts the rod bottom at z 1756.69: rod length 127.61.

## Checks (`check_wolfrom_16.log`, run of 2026-12-31 23:38, 187 s)
- C1 PASS: counts 20 / 40 / 20 / 100 / 80 on sections, ratio 16.000000, centre distances 60.0000, rim A and rim B on one axis.
- C2 PASS: 9 meshes at the start pose, common volume 0, flank gap 0.136.
- C3 PASS: 70 neighbour pairs, 0 fail. Declared fits: fork flanks, post ends in the recesses, ring on the flange seat and lip (line to line); M6 screws in the modelled threads of the posts and the ring (common 119.7 and 84.3 mm3 per screw). Smallest running gap 0.100 (prong to pocket, spigot to barrel bore).
- C4 PASS: OD 220.000; stack 91.10 from the bore floor datum z 1717.89 to z 1808.99 (present gearbox 102.50); 11.40 to the drill bevel underside; housing, sun and rim A tops on z 1802.690.
- C5 PASS: sun turned 137 deg, output ring 8.5625 deg, 9 meshes clear, planet halves clear of the posts and plates.
- C6 PASS: 7 steps, common volume 0 on every path.
- C7 PASS: smallest gap between bodies printed together 0.136 (tooth flanks); tip to root 0.483. Faces under 45 deg in the housing: the six radial M6 threads at z 1764.4 to 1770.6, none over another printed body. No housing feature lies between the rim A teeth and the bed.
- `check_wolfrom_16.log` line 95 (run of 23:38) gives 1.000 for the sun hub gap in the cage output plate, from a constant in the script. `check_wolfrom_16.py` line 170 now reads this gap from the shapes: 0.150 (`step25_15_gap_line.log`).
- Step 25.15 checks T1 to T9 of the sun socket and the counterbore: `step25_15_engineer_check.md`.

## Assembly order (C6)
1. Input stage off the printer, flush face down: housing, sun, three rim A halves.
2. Three rim B halves into the 80-tooth ring, each in at centre radius 55.5 then 4.5 outward into mesh.
3. Ring with its rim B halves onto the input stage along the axis; rim B prongs enter the rim A halves; ring OD 200 in the D206 bore.
4. Cage output plate in from the output side; three posts through rim B and rim A.
5. Flip. Top plate onto the post ends, three M6 x 30.
6. Flange onto the ring, six M6 x 30 from the underside.
7. Washer on the cap floor; gearbox into the D220 bore, spigot into the inner barrel; six radial M6 in the housing, six in the spigot.
## Did not fit the brief
- Housing M6 threads at z 1767.49: the major diameter tops out at z 1770.55, 0.36 above the start of the 100-tooth band (z 1770.19). The thread starts at r 102.6, 0.185 outside the tooth root, and cuts the 0.585 step face between r 102.6 and r 103.0. Thread length in the wall 7.00.
- The 100-tooth ring root (r 102.415) is inside the D206 bore, so the tooth band ends in a 0.585 step at z 1770.19. In the print orientation the step faces up.
- Each planet half is located along the axis by its own herringbone mesh; no screw or clip closes the fork.
