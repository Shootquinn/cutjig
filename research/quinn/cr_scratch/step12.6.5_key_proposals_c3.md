# Step 12.6.5 key proposals, lane C3 (PSRU production features; The Engineer, 2026-12-10)

For params merge 8 (params Engineer). All five keys are new; no existing key changes value. Stored Body ParamsSlices keep their values, so the 12.6.4 FCStds take the features as LLM-PLM 5.2.1 Additive edits. The scripts stop until these keys are merged.

| Key | Value | Unit | Status | Source |
|---|---|---|---|---|
| te_psru.planet_bore_clear | 0.3 | mm | ASSUMED | 12.6.5 lane C3: diametral running clearance of the planet bore on its pin. Output bore 20.0 + 0.3 = 20.3 on the Ø20 pin; input bore 16.0 + 0.3 = 16.3 on the Ø16 pin. Planets turn on fixed pins (te_planet_pin_* pressed in the spiders); a printed PETG bore at the pin diameter binds. te_psru.planet_bore_out / _in stay 20.0 / 16.0 (the pin diameter) |
| te_psru.bore_lead_in | 0.5 | mm | DECLARED | 12.6.5 lane C3: 0.5 x 45 lead-in at both planet-bore mouths (pin entry; removes bed-face elephant foot) |
| te_psru.pin_hole_lead_in | 0.5 | mm | DECLARED | 12.6.5 lane C3: 0.5 x 45 press-in lead-in at the mouths of the 3 te_spider_out pin holes (z_F -102.30), the 5 te_spider_in pin holes and its bushing counterbore (z_F -26.20). The holes stay line-to-line (project practice for pins and dowels) |
| te_sun.journal_clear | 0.2 | mm | ASSUMED | 12.6.5 lane C3: diametral running clearance of the sun top journal in te_sun_bushing_upper. The journal is cut from 25.0 (te_sun.journal_top_d, the bushing bore) to 24.8 from the hub top face z_F -27.20 to the journal top -19.20. te_spider_in idles at 0.375 of the sun, so the journal turns in the bushing. te_sun.journal_top_d stays 25.0 |
| te_sun.journal_lead_in | 0.5 | mm | DECLARED | 12.6.5 lane C3: 0.5 x 45 lead-in at the journal top (z_F -19.20) for entry into the bushing |

Build constants in `build_parts/pd_te_planet_out.py` (c3lib). These are not params keys; they are listed for the record, like OVERRUN:
- CLIP_GROW 1.0 mm (DECLARED): the box around each new feature tool, grown by this, inside which the additive end check compares the Body with its reference.
- EDGE_RUN 0.1 mm (DECLARED): lead-in and fit tools run this far past the faces and bore walls they open.

Hole form, no new number: the 3 radial Ø4 ring-pin holes in te_ring_out and te_ring_in take a flat print roof tangent to the Ø4 circle on the +z_F side, which is the build top. The rings print with the -z_F face on the bed, so build Z = +z_F. The roof height is the existing ring-pin hole d / 2 (te_geo_psru blank, = te_backcap.dowel_ring_pin_d). This is lane C1's cup form (Designer D-2).

Held, no change:
- te_sun.socket_af stays 16.0 = te_rod.af, line-to-line. TE-M7 requires socket_af = rod af within 0.01; DN 32 (e) applies, as does the human ruling of 2026-12-10 for zero clearance on the stub shaft in the printed pinion D-bore.
- te_psru.carrier_nut_pocket [8.2, 4.9] and carrier_nut_pocket_r [75.381198, 89.0] stay. The pocket is ISO 4032 M5 + 0.2 in width and height. The inner end sits at the nut corner and holds the nut on the screw axis.

## Fit-list changes for the Software Engineer (`tests/probes/topend_fits.json`, kind "clip")

| Fit (a, b) | Was want | New want | Cause |
|---|---|---|---|
| te_planet_out_030, te_planet_pin_out_a | 0.0 | 0.15 | planet_bore_clear 0.3 diametral |
| te_planet_out_150, te_planet_pin_out_b | 0.0 | 0.15 | same |
| te_planet_out_270, te_planet_pin_out_c | 0.0 | 0.15 | same |
| te_planet_in_018, te_planet_pin_in_e | 0.0 | 0.15 | same |
| te_planet_in_090, te_planet_pin_in_a | 0.0 | 0.15 | same |
| te_planet_in_162, te_planet_pin_in_b | 0.0 | 0.15 | same |
| te_planet_in_234, te_planet_pin_in_c | 0.0 | 0.15 | same |
| te_planet_in_306, te_planet_pin_in_d | 0.0 | 0.15 | same |
| te_sun_shaft, te_sun_bushing_upper | 0.0 | 0.1 | journal_clear 0.2 diametral |

Unchanged:
- te_sun_shaft / te_ptfe_washer_sun_upper (hub top face contact) and te_sun_shaft / te_rod.
- The spider pin and bushing fits: the lead-ins sit at the mouths, and the bores stay line-to-line.
- The ring-pin fits: the pin keeps line contact on the round half and the vertical sides.
- The 16 mesh_c3 rows: tooth geometry is unchanged, but the planet, ring and sun FCStd mtimes move, so the clipped mesh check reruns at B5.

## Merge 9 proposal (stage B6, rulings R-B6-1 and R-B6-2; 2026-12-10)

| Key | Value | Unit | Status | Source |
|---|---|---|---|---|
| te_sun.journal_top_gap | 0.5 | mm | DECLARED | B6 R-B6-1, lane C3. The te_sun_shaft journal top drops from te_sun.clear_z_top -19.20 to -19.70, so it sits 0.5 below the te_spider_in counterbore roof (z_F -19.20, r 10.25 to 15.00). The Software Engineer's B5 record measured 0.0000 there (step12.6.5_se_probe.md B5-3f). The sun's axial stop stays on the upper PTFE washer at the hub top -27.20. The journal now engages 6.5 of the bushing's 7.0 (-26.20 to -19.70). The 0.5 x 45 lead-in moves to the new top. te_sun.clear_z_top stays -19.20: it is the bushing top and spider roof, which pd_te_sun_bushing_upper and te_geo_psru read. |
| te_psru.ring_roof_od_margin | 0.05 | mm | DECLARED | B6 R-B6-2, lane C3. The ring-pin hole roof box in te_ring_out and te_ring_in ends where its corners (r_end, ±d/2) lie at te_psru.disc_r - margin = 109.95 from the axis: r_end = sqrt(109.95² - 2²) = 109.932 (DERIVED). No roof face reaches the OD, and the outer 0.07 of each hole stays round. The B3 roof ran to r 111, through the OD. |

Fit-list change for the Software Engineer: te_spider_in / te_sun_shaft becomes a face fit, gap te_sun.journal_top_gap 0.5 (journal top z_F -19.70 below the spider counterbore roof -19.20, over r 10.25 to 11.90). No other C3 fit moves. The ring pins keep line contact on the round half and the sides over r 106 to 109.93.

Retired: the B3 outside-volume tolerance (OUTSIDE_TOL 1e-4 relative). The additive end check now requires the whole-solid volume outside the clip boxes to be unchanged (|dV| ≤ 1e-4 mm3 absolute, OUTSIDE_ABS, DECLARED; the first B6 run stopped on 1e-6 with 2.0e-5 mm3 measured on te_ring_out with the roof inside the OD, a volume-integration residue, file not saved).
