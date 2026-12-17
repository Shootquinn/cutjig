# 12.8 PSRU planet retention diagram
1. Output: output/renders/psru_planet_retention.png (4369 x 1261), FreeCAD GUI saveImage of half sections cut from parts_cache/topend te_* solids at z_F; script and scratch doc in research/quinn/cr_scratch/step12.8_planet_retention/.
2. View A input pin (a) theta 90 r 80: D16 x 40 pin, 8.8 blind in te_spider_in (skin 3.2), stack washer 1.0 / planet 29.0 / washer 1.0 / 0.2 end float / retainer D22 x 2 on pin end z_F -57.4; M4 x 10 8 into the 10-deep tap (drill 3.3 modelled).
3. View B output pin (a) theta 30 r 60: D20 x 45 pin, 8.8 blind in te_spider_out (floor 3.2), 5.0 in te_carrier_out_top, top flush -66.1; stack washer 1.0 / planet 29.0 / washer 1.0 / 0.2 end float to the carrier underside -71.1. View B-2 post theta 90: M5 x 45 ISO 10642 head flush -66.1, nut in 8.2 x 4.9 pocket.
4. Model vs params: no differences. Washer OD/ID/t (30/16, 22/16, 40/20, 28/20 x 1.0), bores 16.3 / 20.3, hole depths 8.8, retainer 22 x 2 hole 4.5, csk 10.4, pocket z -109.75 to -104.85 all read from the section geometry and match te_psru / te_fast.
5. Planet bounding boxes read z -57.2 / -71.3 (teeth tool overrun), the solids are -56.2..-27.2 and -101.3..-72.3; no washer overlap.
6. Model quirk: a te_spider_out boolean with a box reaching below z_F -116 (spigot thread band) returns empty; the section is cut above -116, spigot omitted.
