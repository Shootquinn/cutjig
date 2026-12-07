# Step 12.4 visual gate (The Designer)

Inputs: 16 PNGs in `research/quinn/sketch3d/`; `Step12.4_3D_Handoff.docx` rendered by LibreOffice to PDF, 25 pages, every page viewed at 70 dpi; `step12.4_engineer_build.md`, `step12.4_engineer_layout.md` (print table, base, bottom bracket), gameplan Detail 12.4 and Design Notes 27, 28; 12.3 gate files.

## 1. Rubric

| Item | Result | Evidence |
|---|---|---|
| Rails on the inboard face | Holds | Isos: teal rails on the face of each column toward the axis, two runs per column. Fig 3a: rail 54/55 at y -255 against the tube inboard face (tube y -260 to -320). |
| Brackets read as printed, orientation visible | Partial | Close-ups (Fig 4a-c, 5a-c): green "printed CF-PC", box size, blue printer-Z arrow along s, orientation sentence in the title. In the isos the brackets share magenta with the carriages and links: printed is not readable there. The "printer Z (s)" label is blue on green and unreadable at print size (p 12, 13, 15, 17). |
| Jack screws inboard of the rails | Holds | Fig 3a: "screw c axis (y -205.0)" dash-dot line, 50 inboard of rail c at y -255. |
| Fixed and moving read apart | Holds | Teal rails stand still; magenta brackets and carriages drop about 600 from load to capture_end (Fig 1a, 1b; Fig 3b carriage 11 from 1800 to 1175, stab carriage 67 from 860 to 235). |
| R2-6 (R 290) visible and labelled | Text only | Summary, Table 1.1 and Table 5.1 (`frame_upper.radius` 274 to 290) carry it. No figure dimensions it. Plan scale gives column centres at R 290 to 300, but nothing on the drawing says so. |
| STAR base: three 8020 members, wedges, foot gussets, stand node on C | Partial | Plan (Fig 6): three grey 30-6060 arms, C through the node, foot plates, bolts, green gussets pairwise beside each tube. The four node wedges and the arms merge into one green kite under the hub: it reads as one plate, not four corner wedges. The stand node pad (magenta) sits under the translucent blue receiver and shows purple, with no label in the plot. |
| Nothing suggests floor bolts | Holds | Plan title "on the floor under its own weight, no anchors"; bolt legend "M8 foot bolts in the top slots"; red floor-contact bars; Section 4 "Anchors: none; bolt_down.count 0". Sections show member 7 on the floor line z_S 0, no fasteners below it. |
| Labels legible at print size | Partial | Iso G labels and titles read. Section numbers about 4.5 pt at the 6.3 in figure width (same as 12.3 r2, accepted). Collisions: "tip 1007.84" overprinted by label 27 (Fig 3a load); plan "column a" / "column b" crossed by the red tipping-hull text; plan legend about 4 pt; "printer Z (t): web face on the bed" runs over the z axis 200 tick (Fig 7). |
| Section caption coherent with its panel | Fails | `section_screw_c.png` and Fig 3b title say "rail c on the inboard face, brackets c". At s 252.5 the cut shows rail 54/55, carriage 11, stab carriage 67, ring 57. Neither top_bracket_c (73) nor bottom_bracket_c (8) is cut; both end at about s 230. |

### 12.3 F and X lines

| Line | Status | Note |
|---|---|---|
| F1 | Holds | Rails teal opaque; fixed rows purple; moving rows magenta alpha 0.4; legend rows present. |
| F2 | Holds | G2 to G12 led out to a left column with leaders; markers stay on the finding points. |
| F3 | Retired | Seat angles deleted (Design Notes 28); Section 5.3 states it. |
| F4 | Retired | 12.3 stab-bracket close-up replaced by the 12.4 bracket close-ups; stab carriage blocks are one 122.8 placeholder box (Table 5.2). |
| F5 | Retired, with a gap | 12.3 cleats and blades deleted. The 12.4 brackets carry radial flexure blades (top 5 to 4 mm; bottom "two feet with radial blades"); no close-up shows them. |
| F6 | Retired | 12.3 ear-to-post elevation went with the stab bracket; descent_arm least 15.89 sits in Table 1.3. |
| F7 | Regressed in caption | Rail-c section exists (Fig 3b); its title claims brackets c that are not in the cut. |
| F8 | Retired | 12.3 text item. |
| X1 | Holds | One iso per page at full width; sections split into Fig 3a (x = 0) and Fig 3b (rail c). |
| X2 | Retired | Seat deleted; the base plan (Fig 6) takes its place in Section 4. |
| X3 | Retired | 12.3 close-up gone (blades: see F5). |
| X4 | Retired | 12.3 elevation gone. |

## 2. Product critique: brackets, node wedges, foot gussets

**Bottom bracket.** The human's words: "Just make a stronger bracket, instead of making a stupid blocky one. Use a gusset or something." The layout answers with a torsion box: 12 mm walls and three 6 mm t-z diaphragms at s 163, 192.5 and 222, which are the gussets. The model draws it as a solid prism (`kind: prism`) and every figure shows a green block with no ribs, walls or diaphragms. The design answers the request; the picture contradicts it. Sean or the human opening Fig 5a will see the blocky bracket they rejected. Placeholders (Table 5.2) list the node wedges and foot gussets as envelopes, but not the brackets, so nothing warns the reader that the block is an outline.

**Bolting.** No figure or table shows a hole, insert or bolt on any printed part. The layout names M4 into the HGH15CA block face and ring-side bolts with heat-set inserts or through-bolts; the node wedges carry 4 x M6 roll-in T-nuts per leg at 30 and 80 from the corner, z 15 and 45; the gussets get 2 x M8 through the tube, with the plate leg on the outer foot bolts. None of that appears in Section 3. A builder cannot tell which faces take inserts, which take through-bolts, or what size to buy.

**Print orientation.** It is stated for every part (Section 3 table, close-up titles). The arrow shows the axis but not the bed face. A hatched or outlined "bed face" on each close-up would settle it at a glance. Layer direction against load is described in text only ("tangential load in the layer plane", "torsion-box shear crosses the layers").

**Node wedges.** They are a sound idea: they turn the 30 deg mitre into a bolted, printable corner. In the plan they disappear into one kite. The builder needs four outlined triangles, labelled acute a/b and obtuse a/b, with the T-nut positions dotted.

**Foot gussets.** Fig 7 shows two rectangular 50 x 130 x 100 blocks. A gusset is a triangle, and these read as spacer blocks. Table 5.2 says they are envelopes, but the figure caption does not.

**Pride test.** The base plan and the frame read as a clean, deliberate machine. The printed parts do not: a builder would not show off a green box. The fix is drawing, not design. Show the box walls and diaphragms, the gusset web, and the holes, and the parts would earn their place.

**Repetition.** Figures 4a to 4c and 5a to 5c are identical in the column frame. Six pages carry one top and one bottom view.

## 3. Verdict

**PASS WITH FIXES.** Y1 to Y4 before the relay to Sean; Y5 to Y9 at the Engineer's discretion. No rebuild of the geometry is needed for Y2 to Y9.

- Y1 `s3d_render.py` / `make_docx.js`: add a bottom-bracket cutaway (t-z section at s 192.5 and an s-z section at t 0) showing the 12 walls and the three 6 mm diaphragms at s 163, 192.5 and 222, labelled "gussets (R2-8)"; or model the box hollow in `s3d_fc.py`.
- Y2 `make_docx.js` Section 3: add a "Fasteners and inserts" column per part (top and bottom brackets: M4 to the block face, ring-side insert or through-bolt with size; wedges: 4 x M6 roll-in T-nuts per leg at 30 and 80, z 15 and 45; gussets: 2 x M8 through the tube, plate leg on the outer foot bolts), and mark the hole positions on each close-up.
- Y3 `s3d_render.py` plan_base: outline each node wedge in a dark edge and label it acute a/b, obtuse a/b; draw the receiver as an outline only so the stand node pad shows magenta, and label it "stand node pad on C".
- Y4 `s3d_render.py` section_screw_c / `make_docx.js` Fig 3b: retitle "rail c and carriages c" or add a cut at s 180 through brackets 73 and 8.
- Y5 `s3d_render.py` plan_base: dimension R 290 from the axis to the column c centre; move the tipping-hull text below the hull line, clear of "column a/b".
- Y6 `s3d_render.py` close-ups: printer-Z label in black on a white box, off the part; shade the bed face; draw the radial flexure blades in a distinct shade.
- Y7 `s3d_render.py` foot gusset close-up and `make_docx.js` Fig 7 caption: draw the triangular web inside the envelope or add "envelope; web, legs and M8 bolts not drawn"; move the label off the z axis. Add top and bottom brackets to Table 5.2 if they stay solid.
- Y8 `s3d_render.py` close-up titles: state the bottom-bracket box in one fixed part-frame order (a reads 107.0 x 119.4, c reads 119.4 x 107.0); Fig 3a: move label 27 off "tip 1007.84".
- Y9 `make_docx.js`: one close-up per bracket type plus "b, c identical in the column frame"; Section 6 and Table 5.1 cite "Rerun: floor contact". `step12.4_engineer_layout.md` print table: node wedge rows still read "deleted, free-standing: welded node"; restore them as CF-PC with the 100 x 86.6 x 60 and 173.2 x 50 x 60 boxes.

Word count (excluding tables, `grep -v "^|" | wc -w`): 904.
