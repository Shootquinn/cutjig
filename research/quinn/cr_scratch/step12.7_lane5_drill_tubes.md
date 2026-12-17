# Step 12.7 lane 5: drill tubes, collar, V-wheels (Engineer, 2026-12-13)

**Parts and files**
1. `build_parts/pd_te_barrels.py`: te_barrel_out, te_barrel_in, te_barrel_sleeve. All three are Bodies in parts_cache/topend, z_F, `moves`/`rotates` true. STEP files are in output/topend/. Sentinels: STEP8_PD_OK x3, TE_B2_RECORD_OK x3, TE_EXPORT_OK x3.
2. `build_parts/pd_te_barrel_collar.py`: te_barrel_collar with 2 Bodies, te_barrel_collar_a (+y half, screw heads) and _b (-y half, nuts). PLA. Sentinels STEP8_PD_OK, TE_B2_RECORD_OK, TE_EXPORT_OK.
3. `build_parts/pd_vwheel.py`: vwheel_a/b/c as Part::Feature proxies in parts_cache/step8, `moves: true`, jig frame. output/step8/vwheel.step. Sentinels STEP8_PD_OK, CAGE_RECORD_OK.
4. `build_parts/pd_stabilizer_ring.py`: RollerPockets and CarrierHoles are gone. New VWheelHoles: 3 x D7.2 at s 108.0, t +0.75. Every other feature is unchanged. Sentinels STEP8_PD_OK (2218426.853 mm3), CAGE_RECORD_OK.
5. roller_carrier is retired with git mv: builder to build_parts/superseded/, FCStd and json to parts_cache/step8/superseded/, STEP to output/step8/superseded/.
6. Params: new `te_barrel.*` block (tip_z, tube_stock, out, out_holes, in, in_holes, sleeve, collar) and new `jig2.vwheel.*` block (wheel, profile, ecc_spacer, mount, bolt).

**Geometry (z_F; z_S = z_F + 1832.39 at start)**
7. Tip z_F -928.5 (DERIVED). It is the drill ring underside at z_F -88 less ring.position_above_tip 840.5 (Quinn 12.1). That puts the tip at z_S 903.89 at start and 403.89 at capture_end. At capture_end the outer barrel's down end is 95.00 above the holder top (measured).
8. The outer barrel runs from z_F -928.5 up to -138.0, where it sits on the back-cap lip. The down end is a plain tube on the tip plane; iris and crown are not modelled.
9. The inner barrel runs from z_F -851.91 up to -115.0 (step 12.8; was -822.0 to -119.5). Its top sits 0.2 under the foot of the r 0.5 spigot fillet. Its bottom is on the BCTJ2 spigot shoulder (te_barrel.bctj2).
10. The PTFE sleeve is 3.0 sheet, r 70.025 to 73.025, z_F -820.0 to -216.0, bonded to the outer barrel ID. Running clearance to the inner barrel is 0.175 radial (measured). The top is clear of the C1 screw tips.
11. Joints: Outer barrel to back cap: 12 x ISO 7380 M6 x 16 (C1) from the skirt lobes, threads in the print, passing D6.4 barrel holes. Inner barrel to te_spider_out spigot: 6 x ISO 7380 M6 x 12 (C2) from the barrel OD into the spigot C0 threads, driven through the back-cap ports. The barrel dowels (`te_backcap.dowel_barrel_*`) are stale keys. The one-piece back cap has no dowel holes, so the barrels have none.
12. C2 hole to inner-barrel top end: 5.8 ligament (step 12.8: spigot junction r 0.5, barrel top z_F -115.0; was 1.3). The hole height (z_F -124) is fixed by the spider and back cap. Load is torque only (about 24 N per screw at 10 N m).
13. Collar: Bore r 76.2 (clamped on the tube). Rim r 97.95 from z_F -829.0 to -806.0, then a 45 deg step to a hub r 92 up to -786.0. 90 deg V groove: bottom r 95.95, 2.0 deep, flat 0.6, centred on the wheel mid-plane z_F -818.885. r 5 junction fillet, r 1 edge breaks. 1.0 split gap. Clamped by 4 x ISO 4762 M5 x 35 + ISO 4032 nuts, tangential at x +-85, z_F -810 / -794, above the groove band. Solid-model mass 0.531 kg for both halves.
14. V-wheels: Axis r 108.0 at the column azimuths 150 / 30 / 270, parallel to the drill axis. Stack: eccentric spacer hex 10 x 6 on the ring top, wheel z_S 1008.39 to 1018.62, M5 x 45 head on a washer, washer and nylock under the ring. Wheel tip is 0.1 off the groove bottom at mid throw. Turning the spacer moves the wheel +-0.75 radially to set preload. The wheels locate the barrel radially and axially to the stabilizer ring.
15. Wheel dimensions: OD 23.9, width 10.23, 2 x 625ZZ: DECLARED from the OpenBuilds Solid V Wheel listing. V profile (90 deg, tip flat 0.6, flank 2.5 deep) and eccentric spacer dims: ASSUMED; no vendor drawing found. Check the groove fit on a real wheel before printing.
16. To remove the top end, take out the 3 wheel bolts. The groove engagement (2.0) is deeper than the eccentric throw (0.75). Fit the wheels after the barrel and collar are lowered in.
17. Added moving mass: outer barrel 3.17 kg, inner barrel 2.58 kg, sleeve 1.79 kg, collar 0.53 kg, wheels about 0.05 kg. Total about 8.1 kg (about 27 N per screw).

**Neighbour checks** (common volume > 1e-3 mm3, 15 s run)
18. Moving group, barrels, sleeve and collar against: back cap, spider_out, floor PTFE washer, psru housing, support boxes, 12 C1 + 6 C2 screw solids, stabilizer ring, drill ring, link pipes, link sockets, cage brackets, cage blocks, lift nuts, vwheels. Wheels against the ring and cage parts. Result: 0 overlaps.
19. Fixed parts at capture_end, start, top_stop and load: holder, collets, stand, foot saddles, columns, rails, top bars, gussets, frame brackets, jackscrews. Result: 0 overlaps.
20. Clearances (distToShape): wheel to collar groove 0.071; collar to stabilizer ring 2.647; outer barrel to ring bore 23.8; outer barrel to drill ring 73.4; inner barrel to sleeve 0.175; outer barrel to holder at capture_end 95.0.
21. Check gaps: no check against the unmodelled iris, crown or core. The C1/C2 screws were checked as plain cylinders; no screw-head proxies exist for them in te_fastener_heads.

**Renders** (FreeCAD GUI, output/topend/renders/barrels/; section on z_F azimuth 22.5, render only)
22. barrels_backcap_section.png, barrels_backcap_section_iso.png, barrels_full_section_start.png, collar_vwheels_iso.png, collar_vwheel_c_section.png.

**Shop (cut and drill)**
23. Outer barrel: 6061-T6 tube 6.000 OD x 0.125 wall. Saw 790.5 (31.12 in), face both ends. 12 x D6.4 radial on one circle 69.93 below the top end, 30 deg pitch. Mark the top end. Drill to a paper wrap template; clock the holes to the C1 lobes at assembly.
24. Inner barrel: 6061-T6 tube 5.500 OD x 0.125 wall. Saw 736.91 (29.01 in), face both ends. 6 x D6.4 radial on one circle 9.0 below the top end, 60 deg pitch: D4.2 pilot through the printed repo-root `INNER DRILL GUIDE.step`, opened to D6.4 (step 12.8; was saw 702.5, 4.5 below the end).
25. PTFE sleeve: blank 604.0 x 456.3 from 3.0 etched PTFE sheet. Roll it in, butt the seam (1.0 gap), and bond with slow epoxy to the abraded barrel bore.

**Buy**
26. Tube: 1 x 6.000 OD x 0.125 6061-T6 (at least 800 long) and 1 x 5.500 OD x 0.125 6061-T6 (at least 710 long).
27. PTFE: 1 x 3.0 etched PTFE sheet, at least 610 x 460. Plus slow epoxy.
28. V-wheels: 3 x POM solid V-wheel kits with 2 x 625ZZ each. 3 x 6 mm eccentric spacers. 3 x ISO 4762 M5 x 45, 6 x M5 washers, 3 x ISO 10511 M5 nylock.
29. Collar: 4 x ISO 4762 M5 x 35 and 4 x ISO 4032 M5 nuts.
30. C1 and C2 screws (12 x ISO 7380 M6 x 16, 6 x M6 x 12) are already in the back-cap and spider lists.

**Print**
31. te_barrel_collar_a and _b in PLA. Print each half standing, bottom face on the bed (196 x 98 x 43).

**Orchestrator join**
32. te_assemble.py needs no code change. read_records globs parts_cache/topend/*.json, so it adds 5 links, all in the moving group: te_barrel_out, te_barrel_in, te_barrel_sleeve, te_barrel_collar_a, te_barrel_collar_b.
33. step8_assemble.py also globs its jsons: vwheel_a/b/c join the moving group (`moves: true`). roller_carrier_a/b/c drop out. vwheel is a Part::Feature proxy. tests/test_step8_assembly_fcstd.py PROXIES needs "vwheel". tests/test_step8_parts.py still lists roller_carrier at lines 334, 351, 455, 1674 and 2373. Those tests need retiring.
