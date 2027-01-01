# Step 25.15 Designer gate: sun counterbore section images

## Verdict
- `wolfrom_prints/sun_counterbore_section.png`: FAIL, 3 defects (D1 to D3). Geometry reads correct.
- Root `wolfrom_gearbox_16to1_section.png`: FAIL, 1 defect (D4).

## sun_counterbore_section.png (4800 x 1000, plane y 0)
- Cut faces: sun, cage output plate, floor, post, output flange and rim B show flat cut colour. The left cyan body (x 2400 to 2600 px) shows a shaded surface band next to its flat face.
- Gaps at a scale of 57 px/mm (plate 6.50 = 370 px): hub end to floor 11 px = 0.20; floor 28 px = 0.50; plate underside to flange top 19 px = 0.33; plate top to cyan undersides 19 px = 0.33; hub OD to counterbore wall 9 px = 0.15. All match the Engineer's 0.20, 0.50, 0.30, 0.30, 0.15 at the drawn pixel size.
- The floor reads as one solid band from the left edge to the counterbore wall under the whole hub. The hub reads as inside the counterbore: the plate wall rises beside the hub to the plate top, with the 0.15 line between them.
- D1: the label "rim B" sits on the magenta block at x 3140 to 4160 px. That block is the same colour as the plate and joins the plate top with no line: it is the 0 deg post of the cage output plate (about 18 wide). Rim B is the cyan pair either side of the post, which carries no label. Fix: relabel the magenta block "post (cage output plate)"; put "rim B" on the cyan bodies.
- D2: no axis mark. The white area left of the sun is the 16.20 hex socket, and the axis lies about 4 mm inside the left edge. A reader cannot see that the floor crosses r 0. Fix: draw a dash-dot centreline at r 0 labelled "axis"; widen the view to r -20 so the far socket wall and the far hub show.
- D3: every leader starts at the left end of its label and runs through the text ("plate top to rim B underside", "plate underside to flange plate top", "hub OD", "sun hub end", "floor"), which strikes the words through. Label text is 30 px high at the delivered size and readable. Fix: start each leader at the end of the text or below the baseline.

## wolfrom_gearbox_16to1_section.png (3200 x 2200)
- Section through the axis, symmetric; the sun, the cage output plate, the flange plate and rim B show cut faces. No labels, so no label defects.
- D4: at 7 px/mm the 0.50 floor, the 0.20 hub gap and the 0.15 counterbore gap are 1 to 4 px. The sun bottom reads level with the plate underside, so the sun appears to pass through the plate onto the flange plate. Fix: add a detail inset at 10x on the sun hub and plate (same frame as the wolfrom_prints image), or mark the image "overview; detail in wolfrom_prints/sun_counterbore_section.png".

## Geometry
- No geometry defect seen in either image.
