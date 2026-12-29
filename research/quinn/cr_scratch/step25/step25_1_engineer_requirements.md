# Iris gearbox redesign: requirements (Step 25.1)
Files: GP = `research/quinn/gameplan.md` (cited by section; the file is under edit); NOTE = `gearbox_stepped_planet_wolfrom_note.md`; SUM = `2026-12-28_*_meeting_summary.md`; INT = `step22/step22_engineer_intake.md`; KIN = `cr_scratch/step12.1b_motor_designer_kinematics.md`; PAR = `params.yaml`. l. = line.

## 1. Ratio and stage limits
- Ratio floor 15 to 1, ceiling 100 to 1, no more than 2 stages (Quinn 2026-12-28; GP Steps row 25; GP Design Notes "Gearbox redesign window").
- Layout A: one stage, stepped planets, one fixed ring, one carrier. i = 1 + (Zr × Zpa)/(Zs × Zpb); 16 to 1 needs the second term to equal 15 (NOTE l.5, l.36). Window in that term: 14 to 99.
- Layout B: Wolfrom (3K) set: sun, planets, fixed ring, output ring, carrier or two plates with axial bearings (NOTE l.17, l.19). i = (1 + Z3/Z1)/(1 − (Z2b × Z3)/(Z2a × Z4)) (NOTE l.27).
- The gear vendor: 16 to 1 is possible in one stage with stepped planets, one ring, one carrier and fewer than five planets; a Wolfrom set gives 100 to 1 or more (SUM l.7, l.8).
- Ring and pinion ahead of the gearbox: 16:96, ratio 6 (PAR l.654, l.655). Outside the window.

## 2. Loads
- Motors: three NEMA 17, 17HS19-2004S1, 0.59 N m holding each, no motor gearbox (PAR l.633, l.805; GP Design Notes 31).
- Gearbox input = the 16 mm hex rod. Torque at rated current 2.0 A: hold 9.56 N m, running 3.35 N m, braking 10.62 N m (KIN l.96).
- Gearbox output torque at 16 to 1: no file states it. GP log row 22.4 gives 2.667 times the 6 to 1 build at motor stall. 6 to 1 build: 57.3 hold, 20.1 running, 63.7 braking N m (KIN l.97). 63.7 × 2.667 = 169.9 N m braking; 20.1 × 2.667 = 53.6 N m running; gearbox efficiency taken as 1.
- Output torque across the window at 10.62 N m input, efficiency 1: 159.3 N m at 15 to 1, 1062 N m at 100 to 1.
- Speed: the gearbox turns with the drill at 30 rpm; motors 180 rpm at idle; rod speed relative to the back cap 0 at idle (KIN l.56, l.128).
- Input speed relative to the back cap during actuation: 15 rpm (motors at 90 rpm), 30 rpm (motors stopped), 60 rpm (motors reversed at 180 rpm) (KIN l.57 to l.59). Output at 16 to 1: 0.94, 1.88, 3.75 rpm (each ÷ 16).
- The output spider drives the inner barrel. Rotation of the inner barrel relative to the outer barrel actuates the iris (GP Design Notes 24, R7; INT l.45).

## 3. Fixed envelope
- Back cap: OD 236.00, length 222.50. Gearbox bore D220.00, z 1717.89 to 1831.39, 113.50 deep. Floor bore D162.0, z 1698.09 to 1714.89 (INT l.63).
- Axial length the gearbox uses now: bore floor z 1717.89 to drill bevel underside z 1820.39 = 102.50 (INT l.63; l.72: spider top 1818.19 + 2.20).
- Ring housing: OD 220.00 in the bore, z 1715.89 to 1793.19, fixed by 3 radial M6 at z 1767.5; lip at r 97.0, z 1761.39 to 1774.19 (INT l.43, l.64).
- 100-tooth ring: transverse module 2.0, normal module 1.8608, helix 21.5°, pressure angle 20° (PAR l.906 to l.909). Pitch diameter 100 × 2.0 = 200.0; tip 194.994, root 203.992 (INT l.43).
- Ring tooth bands: two, 16.0 wide each, z_F −88.3 to −72.3 and −56.2 to −40.2 (PAR l.951, l.952).
- Input interface: 16.000 A/F hex rod, corners 18.476, bottom z 1783.06, in a 16.000 A/F socket 24.13 deep, engagement 22.13 (INT l.29, l.59). Rod passes the drill bevel bore D20 (INT l.57).
- Output interface: output spider spigot OD 133.15 in the inner barrel ID 133.35, 3 radial M6 at z 1705.9 to 1710.9; spigot bore 112.0 (INT l.45). Inner barrel top z 1716.89, OD 139.70 (INT l.49).
- Thrust face under the output: PTFE washer D204/162 × 2.0 between the cap floor and the output spider plate (INT l.51).
- Outer barrel: OD 152.40 in the back cap skirt bore D152.60, top z 1694.39, fixed to the cap (INT l.48, l.50).
- Fixed: back cap size and the 16 mm hex input, the iris flange and iris bevel being printed (Quinn 2026-12-21, GP Steps row 22); 100-tooth ring, iris rod section, inner and outer barrel interfaces (GP Steps row 25).
- Free: rod length (GP Steps row 22); suns, planets, planet count, carriers, pins, washers and tooth-band use inside the bore.

## 4. Weaknesses of the current gearbox, per part or mesh
- Whole gearbox: the gear vendor: many parts, double the planets (SUM l.22); two carriers (SUM l.31).
- Input planets, five 20-tooth: the gear vendor: 16 to 1 in one stage is "not with five planets like you have" (SUM l.32). Quinn: the small planets go away (SUM l.41).
- Input stage, five planets: load-sharing factor 1.35 at five planets on rigid mounts, 1.00 at three (NOTE l.71).
- Planet bores: no bearings under the planets (the gear vendor, SUM l.21); every planet runs as a printed bore on a pin or post (INT l.21).
- Planet pins and posts: a cantilever pin tilts the planet (NOTE l.82). Output planets run on three printed D20 posts integral with the output spider (INT l.46).
- Output stage: the gear vendor: the slow output carries very high forces (SUM l.31); output torque 15.05 times input torque (NOTE l.133).
- Output gears: the gear vendor: output gears must be steel, input gears can be plastic or aluminium (SUM l.30). All current gears are printed.
- Output mesh 20/40/100 with three planets: fails the in-phase condition at 20/3 (NOTE l.92).
- Helical teeth: axial load on each mesh; a printed 8 to 1 stage in the literature uses spur teeth to remove it (NOTE l.84).
- Printed sun, literature test at module 1.5: a resin sun broke in about 2 h at 19.6 N m; a printed ring tooth broke at 46 h (NOTE l.96).

## 5. Print limits
- Smallest module in the current gearbox: 2.0 transverse, 1.8608 normal (PAR l.906, l.908). All planetary meshes use it.
- Smallest tooth count: 20 (input planets and output sun) (INT l.36, l.38). Output sun root diameter 34.564 (INT l.36).
- Tooth width 16.0 on suns and ring bands; planet bodies 30.0 long (INT l.33, l.38, l.44; PAR l.951).
- Materials: CF-PC on gears and the ring housing, PLA on other printed parts (PAR l.1060).
- Printer build volume: 360 × 360 (GP Design Notes 32). Ring housing OD 220.00.
- Smallest printed gear in the literature set: 9 teeth, module 1.5, spur, resin (NOTE l.96).

## 6. Baseline to beat
- Part count 13 (GP Design Notes "Gearbox redesign window"): 2 suns, 5 + 3 planets, 1 ring body, 2 carriers. Stepped single stage: N + 3 (NOTE l.5).
- Ratio 16.0000: 2.6667 × 6.0000 (NOTE l.47).
- Efficiency 0.9409 at 0.97 per stage; 0.9585 to 0.9633 from the mesh-loss formula (NOTE l.53, l.54).
- Wolfrom figures for comparison: 0.71 at 91 to 1 with bearing, seal and churning losses; 0.90 to 0.97 at 96 to 1, mesh loss only; 0.10 to 0.20 measured on printed resin (NOTE l.7).

## 7. Gaps
- Iris closing torque required at the inner barrel: no file states one (KIN l.67).
- Inner-barrel closing angle, and so the close time at a given ratio: no file states one (KIN l.66).
- Lowest acceptable efficiency, and whether the output must back-drive for the reverse-to-open case: no value.
- Backlash limit at the inner barrel: no value.
- Duty: cycles, run time per closure, life: no value.
- Smallest printable module and tooth count for CF-PC on this printer: no value; section 5 gives as-printed sizes only.
- Envelope of the approved 16 to 1 gearbox: INT measures the 2026-12-21 export (one-piece sun, 6 to 1, INT l.97). No intake exists for `CUT JIG - QMOD with new gearbox.step`.
- Wolfrom output ring: row 25 fixes the 100-tooth ring, and layout B needs a second ring that rotates. No source says where it sits, how it joins the inner barrel, or whether the ring housing lip and band positions can change.
- Motor torque on the installed drivers: section 2 uses rated 2.0 A; GP Design Notes 24 (R9) sets the step-stick drivers at Vref about 0.75 V. No torque at that setting is on file.
- Stepped planet in one ring: no source gives a 16 to 1 tooth set, a planet-count limit or an efficiency (NOTE l.108, l.110).
