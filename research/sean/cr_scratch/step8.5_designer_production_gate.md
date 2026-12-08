# Step 8.5 production gate (The Designer, 2026-12-07)

## Corrections to the brief

1. **The wedge driver-room values in 8.3 are not MEASURED.** They come from a formula in build_parts/base_print.py `wedge()`: `room = d_exit - LEG_WALL - far`. The formula subtracts the far wall's normal thickness. The ray meets the far wall obliquely, so the wall's length along the ray is t / sin θ, where θ is the angle between the ray and the far wall (DERIVED).

   | Hole | Far wall | θ | Recorded | Corrected (DERIVED) |
   |---|---|---|---|---|
   | acute s 35 | leg | 30 deg | 44.62 | 60.62 - 8 - 16 = **36.62** |
   | acute s 85 | hypotenuse | 30 deg | 12.98 | 25.98 - 8 - 10 = **7.98** |
   | obtuse s 30 | hypotenuse | 60 deg | 27.41 | 40.41 - 8 - 5.77 = **26.64** |

   - No treatment changes: s 35 still clears the 31 needed (ASSUMED), and the other holes are counterbored either way.
   - The Engineer's 8.0 item 3 says the exploratory gate's estimate "subtracts a third 8". It does not. The second subtraction was the 8 mm far leg taken along the ray at 30 deg, which is 16.
2. **The 0.40 head-to-roof gap does not constrain fitting.** The cavity roof is the annulus r 40 to 44 under the upper floor. The four heads and washers lie within r 38.15 (MEASURED in R6; DERIVED 29.15 + 9.00). They sit under the open D80 hole, with nothing above them. R1's callout "head top under the cavity roof (gap 0.40)" says otherwise.

## 1 Exploratory FIX items

| FIX | Evidence | Verdict |
|---|---|---|
| 1 core seat 5 | `collet.core_seat_width` 5 in params.yaml line 93. results/step8_ratings.json core_axial_n5: capacity 8411.7, SF 4.54 (DERIVED). R3 labels "core seat ledge 2.5 x 5.0". `receiver.floor_hole_dia` source rewritten (ledge ID 82.0 at d 90). test_P14 re-pinned (T-068) | PASS |
| 2 gland hole | `loadcell.cable_entry` in params.yaml line 724. Probe hole d 20.5 at (208.75, -285.0, 44.05), axis +x (MEASURED, Engineer 8.1). R4 plan and section show it | Hole PASS. Fit FIX (item 5.3) |
| 3 renders | R1: path to the rim, "5 mm hex driver, reach >= 165 below the rim", plinth layers labelled, title unclipped. R2: "wingnut drives the holder down through the washer and the holder flange". R3: text inside the frame, unrolled slit panel | PASS, with one R1 callout fix (Correction 2) |

Ligament check (exploratory 4.2 item 2): R3 shows the true ligament is 3.0 below the D8 hole, not 7. The params rule behind `collet.relief_hole_dia` needs slit_length x hole of at least 183.26. With the built slit length 89, that gives 89 x 8 = 712 (DERIVED), so the strain rule passes. `collet.slit_length` in params still reads 25, one of the held re-derived keys (Engineer 8.8 item 2). **PASS**.

## 2 Renders against the M2 questions

| Question | Render | Legible; view and up stated | Verdict |
|---|---|---|---|
| Core upright | R2: d 100 stand-in on the seat, +Z up | yes | PASS |
| Collet sense; wingnut drives the holder down through the washer | R2 callouts; R3 "large end down" | yes | PASS |
| Stand bolting reach through D80, 5 mm hex, >= 165 | R1: reach arrow from the rim to the head top, 158.9 (DERIVED) | yes. The callout "under the cavity roof (gap 0.40)" is wrong (Correction 2) | FIX (5.5) |
| Gland hole on the load-cell box | R4 plan and section | yes. The section title is clipped at the right ("mm") | PASS |
| Wedge counterbores | R5 plan: the counterbores appear only as unlabelled gaps in the hypotenuse walls, which read as broken walls. The section shows only the in-void C leg | partly | FIX (5.5) |
| Drain pockets | R6: 4 x 14 at 0 / 90 / 180 / 270, cavity r 44 to outside, heads D10 on D18 washers, D80 dotted | yes | PASS |

## 3 Wedge driver room and assembly order

Using the corrected room values (Correction 1), every hole has a driver path:

- **In-void, acute s 35:** 36.62 against 31 (DERIVED / ASSUMED). The short arm of the L-key goes in the socket.
  - Upper row: long arm up through the open top.
  - Lower row: long arm down through the open bottom (the 5 web sits 12.5 above the lower bolt axis, so the arm cannot go up).
  - Turning the key: at the top face, 15 above the axis, a 60 deg swing needs ±8.7 (DERIVED). The void along the leg is far wider.
- **Counterbored holes:** head and key go through the D11 hole from outside the hypotenuse.
  - The head seats on the leg wall's inner plane, at the same 8 grip as the in-void holes (base_print.py counterbore start `x + nrm * LEG_WALL`).
  - Free line outside the hypotenuse to the opposite member: about 121 at acute s 85 (DERIVED: 85 / tan 30 - 26). A 5 mm L-key long arm (about 85, ASSUMED) fits.
- **Pad footprint:** no in-void head sits under it (Engineer 8.3: (-34.0, 86.96), (-58.31, 72.93), MEASURED).

The order in Engineer 8.3 can be built by one person with a 5 mm L-key and a 5 mm hex bit on an extension:

1. Star on blocks.
2. Roll in the T-nuts.
3. Fit the wedges.
4. Drive the in-void bolts, lower row before the plywood.
5. Drive the counterbored bolts.
6. Match-drill and fit the plywood.
7. Fit the pad and the stand.
8. Fit the clamp stack.

The one gap is that 8.3 does not name the wedge bolt length (item 5.1).

Print note, not a fix: each wedge's mid web 5 bridges the inner triangle, about 76 a side (DERIVED: 100 less the wall offsets). It needs support in the lower void, which comes out through the open bottom. Put that on the print sheet.

**Verdict:** PASS, subject to FIX 5.1 and the record correction (5.5).

## 4 Stand bolting: washer, torque, fit

- **Washer:** ISO 7093-1 M6, OD 18 x 1.6 (DECLARED). Bearing area 220.2 mm2 (DERIVED: π/4 (18² - 6.6²)).
- **Torque:** 1.5 N m with K 0.2 gives 1250 N (DERIVED). That is 5.68 MPa on the flange, against `printed.yield_z` 20 (ASSUMED), SF 3.5.
- **Adjacent washers:** 12 clear at the 30 pitch (DERIVED).
- **Fit:** head and washer go in vertically through the D80 hole on a magnetic bit, with no roof above them (Correction 2). The 0.40 gap is not a fit question. **PASS** on washer, torque and fit.

**Bolt length fails.**

- Head underside sits on the washer at z_S 96.65 (DERIVED: 95.05 + 1.6).
- An M6 x 25 tip is then at z_S 71.65, which is 9.40 below C's top face at 81.05 (DERIVED).
- The 30-6060 slot floor is 9.165 below the face (`profile.slot_cavity_depth` source, VERIFIED).
- The tip bottoms 0.24 into the slot floor. At 1.5 N m, tip friction takes the torque, and the 1250 N clamp the pad friction relies on (1000 N lateral, Engineer 8.2) is not reached.

**FIX 5.1.**

## 5 What I would not print, cut or assemble as drawn

1. **Bolt lengths (stand and wedges).**
   - Stand: M6 x 25 bottoms (section 4). Use M6 x 22 (DIN 912; length not in the ISO 4762 preferred series, availability ASSUMED). Tip 6.40 below the face, 2.77 above the slot floor (DERIVED).
   - Wedges: no length is given. Use M6 x 16 ISO 4762 8.8 for all 32 holes (16 per wedge kind). Grip is 8 for every hole, so the tip is 8.0 below the member face, 1.17 above the slot floor (DERIVED).
   - Both lengths must also clear the PZRT nut's ball spring. Check on one nut: the nut has no CAD (`tnut.body` ASSUMED).
   - Where: Engineer 8.2 bolting, 8.3 assembly order, R1 callout.
2. **Thread not in the STEP.**
   - The stand_receiver external thread is drawn as its major cylinder: receiver.py, features "external thread as its major cylinder".
   - The wingnut internal thread is drawn as its root bore: nut.py `step8_wingnut` docstring "helical form at the production pass".
   - A printer given these files makes a smooth cup and a smooth bore. Engineer 8.8 item 1 holds this to "the print trial", which means the print would be made from a file with no thread.
   - Fix: give both parts the helical 45/45 form from the Step 7 nut generator (nut.py already cuts it), using `thread.*` at the re-derived r_maj 86.43 / r_min 83.93. Then re-probe `fit.c_r` 0.35.
   - Where: receiver.py `step8_stand_receiver`, nut.py `step8_wingnut`.
3. **The M20 gland does not fit the box.**
   - The gland is on the +x wall, the 30-wide face. Internal width is 25 (DERIVED: 30 - 2 x 2.5).
   - An M20 gland locknut is about 24 across flats and 27.7 across corners (ASSUMED, EN 60423 accessory class; not on file). It cannot be fitted or turned inside 25.
   - Fix: set `loadcell.box` to 80 x 40 x 50 (ASSUMED until Sean buys the enclosure), growing toward +y (y -300 to -260). That gives 35 internal. Record the rule "internal width at the gland wall >= locknut across corners + 2".
   - Clearances in R4 do not shrink: the box grows away from foot_plate_c and the gussets in x.
   - Where: params.yaml `loadcell.box`, stand.py loadcell_box, R4.
4. **Pad T-nut pull-out is OPEN** (needs at least 2045 N, DERIVED). It is correctly recorded as open with no assumed value (results/step8_ratings.json status). It does not block printing. The pull test goes to Sean. Not a FIX here.
5. **Records and labels.**
   - (a) base_print.py room: replace `far` with `far / sin θ`, where θ is the angle between the ray and the far edge. Tag the 8.3 table DERIVED. The values change as in Correction 1; no hole changes treatment.
   - (b) R1: replace "head top 102.65 under the cavity roof 103.05 (gap 0.40)" with "heads and washers inside r 38.15, under the open D80 hole". Update the bolt to M6 x 22.
   - (c) R5 plan: label the D11 counterbores and the in-void holes.

Manufacturability: none of these fixes adds a part. Two are hardware lengths, one is a bought-box size, one is a thread that is already designed, and the rest are labels.

## Verdict: FIX

1. **Bolt lengths.** Stand M6 x 25 bottoms 0.24 in the C slot, so it becomes M6 x 22. Wedge bolts become M6 x 16 (5.1). Where: Engineer 8.2 / 8.3, R1.
2. **Helical thread in the STEP** for the stand and the wingnut before any print (5.2). Where: receiver.py, nut.py.
3. **Gland:** `loadcell.box` y 30 to 40 so the M20 locknut fits inside (5.3). Where: params.yaml, stand.py, R4.
4. **Records and labels:** corrected wedge room formula and DERIVED tag; R1 roof callout; R5 counterbore labels (5.5). Where: base_print.py, step8_render.py.

PASS: FIX 1 and FIX 2 hole, renders R2, R3, R4 and R6, ligament, assembly order, washer and torque.

## Gameplan lines to change

1. Steps table, row 8.5, status cell (line 181), replacing the Engineer's proposed text.

Old:
```
| 8.4 suite green; section renders | Not started |
```
New:
```
| 8.4 suite green; section renders | Production pass built (research/sean/cr_scratch/step8.5_engineer_exploratory.md section 8, 59/60); Designer production gate FIX (research/sean/cr_scratch/step8.5_designer_production_gate.md): bolt lengths (stand M6 x 22, wedges M6 x 16), helical thread in the stand and wingnut STEP, load-cell box 80 x 40 x 50 for the M20 gland, wedge room formula and R1/R5 labels; pad T-nut pull-out OPEN (Sean pull test, needs >= 2045 N); then Sean's M2 |
```

## Re-check (fix pass, Engineer section 10, 2026-12-07)

### Corrections to the brief

1. **The fix pass broke R1 and R2.** The brief says R1, R4 and R5 changed. R1 and R2 were both re-rendered at 21:01, after the threaded STEP was written at 20:59. Both PNGs have lost the stand_receiver section.
   - R1: no plinth, cup or upper floor. The callouts "upper floor 6", "bolt cavity 8" and "flange 6" point at empty space. Only a sliver remains between the bolts.
   - R2: no stand body. The collet and holder float over the pad, and "holder key in the stand key slot" points at nothing.
   - Cause: the render log `_scratch/cutjig/open4/e85/render_fix.log` records `<Exception> Wire is not closed.` and still ends `RENDER_OK`. The vertical section through the helical groove fails, and the renderer drops the solid without saying so.
   - R6, a plan section at z_S 99.05 below the thread, still draws the stand.

### Item 1, bolt lengths (orchestrator ruling; presence and bottoming only)

- `stand.bolt_length` 22 (params.yaml line 786) and `base.node_wedge_bolt_length` 16 (line 539) are present.
- R1 callout reads "M6 x 22 ... tip 6.40 below the C top face".
- Neither bolt bottoms (DERIVED; slot floor 9.165 below the face, VERIFIED):

  | Bolt | Tip below the face | Clear of the slot floor |
  |---|---|---|
  | stand, M6 x 22 | 6.40 | 2.77 |
  | wedge, M6 x 16 | 8.00 | 1.17 |

**CLOSED.**

### Item 2, helical threads: STILL FIX (render only)

- **STEP files:** stand_receiver valid, 1 solid, 875,847 mm3 (was 907,749 before the groove). Wingnut valid, 1 solid. Wingnut to stand minimum distance 0.1061 at all five poses, with no overlap (MEASURED, results/probes/step8_parts.json). R2 shows the wingnut thread form. G11 0.0, G12 0.22 and W12 7/7 are unchanged (Engineer 10.2). The thread is closed in the STEP.
- **Renders:** R1 and R2 no longer show the stand (Correction 1). Two of Sean's M2 questions now have no render: stand bolting reach through the D80 hole (R1), and holder key in the stand slot (R2). The renderer reports success on a dropped solid.
- **Fix, in build_parts/step8_render.py:**
  1. Make a failed section raise an error rather than print `RENDER_OK`.
  2. Section the stand so it renders. For example, cut the section from the stand body before the groove is applied and overlay the thread profile, or section the threaded solid with a small angular offset off the helix seam.
  3. Re-render R1 and R2, then check the plinth and cup are drawn.

### Item 3, load-cell box: CLOSED

- `loadcell.box` [80, 50, 40] and `loadcell.box_xy` [130, 210, -300, -260] are in params (lines 726, 727).
- Probe bbox is y -300 to -260 (MEASURED). Gland hole d 20.5 at (208.75, -280.0, 44.05).
- Inner depth at the gland wall is 35.0 (DERIVED). The M20 lock nut is about 27.7 across corners (ASSUMED), leaving 3.65 a side.
- R4 plan and section show the gland on the +x wall. Clearance to foot_plate_c is still 25.0 in plan.

New note, not a FIX. The floor screws at x 200 (y -292.5 / -267.5) sit under the lock nut's plan footprint.

- Lock nut footprint: about x 201.5 to 207.5 (6 thick, ASSUMED), y -293.85 to -266.15 (DERIVED).
- A straight driver shaft at x 200 grazes the lock nut.
- Add to the assembly order: screw the box down before fitting the gland.

### Item 4, records and labels: CLOSED

- base_print.py uses t / sin θ. Rooms 36.62 / 7.98 / 26.64 / -2.23, tagged `room_status` DERIVED (Engineer 10.4), matching Correction 1 of this gate. Treatments are unchanged.
- R5 plan marks every hole: green circle for a head in the void, red square for a D11 counterbore through the hypotenuse, each with leg, s and room. The title names M6 x 16. Some red callouts overprint the A/B member lines but stay readable.
- R1's roof-gap callout is replaced by "heads and washers inside r 38.15, under the open D80 floor hole". That callout is correct, but the stand it describes is missing from the same render (item 2).

### Re-check verdict: FIX (one item)

1. **R1 and R2 lost the stand_receiver section** after the thread was added. The renderer swallowed "Wire is not closed" and printed RENDER_OK.
   - Basis: render_fix.log, and the two PNGs as read.
   - Edit: step8_render.py raises on a failed section and sections the threaded stand; re-render R1 and R2.

Items 1, 3 and 4 are CLOSED. Item 2 is closed in the STEP and STILL FIX in the renders. No geometry change is needed.

## Gameplan lines to change (re-check; supersedes the list above)

1. Steps table, row 8.5, status cell (line 181).

Old:
```
| 8.4 suite green; section renders | Not started |
```
New:
```
| 8.4 suite green; section renders | Production and fix passes built (research/sean/cr_scratch/step8.5_engineer_exploratory.md sections 8, 10; 59/60, foot_gusset W4 waits on 8.6); Designer re-check (research/sean/cr_scratch/step8.5_designer_production_gate.md): bolt lengths, load-cell box, wedge records CLOSED; threads closed in STEP, but R1 and R2 lost the stand section (renderer swallowed "Wire is not closed"), re-render before Sean's M2; pad T-nut pull-out OPEN (needs >= 2045 N) |
```
