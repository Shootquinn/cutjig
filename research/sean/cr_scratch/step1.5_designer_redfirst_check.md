## Corrections to the brief

1. **The motor plate is 6 mm thick, not 7.** `supportbox.motor_plate_thickness` 6 (ASSUMED), plate r 251.83 to 257.83 (DECLARED). The 7.00 gap between motor face and coupling hub end is the plate plus a 1.00 clearance (257.83 - 250.83, DERIVED). The same 7.00 sits between NEMA 23 c and drill_coupling_c, so F3 covers both motors.
2. **My 1.5 (b) FIX 13 (e) caused F3.** It took the NEMA 17 shaft out of the drawing with the reason "inside the coupling hub". That reason is wrong: the shaft crosses 7.00 of plate and gap before it reaches the hub.
3. **The Engineer's F1 fixture form does not work as a spec fix.** `s6_fixtures.spec_fixes` widens guide_c to the sleeve OD (r 25). bracket_guide_c starts at `jackscrew.pitch_radius + jackscrew.nut_flange_od / 2` (r 21 from the screw axis), so the wider block would sit 4.00 into the arm (DERIVED). FIX 1 below leaves the block alone.

## 1 Items

| Item | Verdict | Measurement |
|---|---|---|
| F1 stop sleeve off the drawn top-guide block | **FIX 1** | Live spec: stop_sleeve_c\|guide_c 1.50 apart; S6-6-Z fires (MEASURED, p5d pre.log) |
| F3 NEMA 17 to iris coupling across the motor plate | **FIX 2** | Live spec: motor17_c\|iris_coupling_c 7.00 apart; S6-9-Z fires. K7 reads four C pairs in state F at 7.000 (motor23/drill_coupling and motor17/iris_coupling, both directions) (MEASURED) |
| S2-3 premise (heel edge = pitch point) | **FIX 3** | Drawn heel edge 168.832 against 168.000, off +0.83 on all three pinions (MEASURED) |
| Box-ring rows against my P2f2 R5 | **PASS** | See section 2 |

**FIX 1. Draw the stop-sleeve top plate that the signed shape text already names.** The shape text reads "hanging from a D50 x 5 plate under the top-guide block", but no plate is drawn. The sleeve seats on the nut-housing annulus r 22.5 to 25, and the block is r 13 to 21. The plate bridges them.
- **New overlay keys:**
  - `jackscrew.stop_plate_thickness` 5 (ASSUMED)
  - `jackscrew.stop_plate_bore` 18 (ASSUMED; 2.0 radial over the D14 collar under the block)
- **s6_spec stop_sleeve_c.** Add both keys to `keys`. Add two `section_u` pieces after the existing two:
  ```
  - ['jackscrew.pitch_radius * sind(jackscrew.angle[2]) - jackscrew.stop_sleeve_id / 2', 'jackscrew.pitch_radius * sind(jackscrew.angle[2]) - jackscrew.stop_plate_bore / 2', jackscrew.top_guide_z - jackscrew.guide_allowance - jackscrew.stop_plate_thickness, jackscrew.top_guide_z - jackscrew.guide_allowance]
  - ['jackscrew.pitch_radius * sind(jackscrew.angle[2]) + jackscrew.stop_plate_bore / 2', 'jackscrew.pitch_radius * sind(jackscrew.angle[2]) + jackscrew.stop_sleeve_id / 2', jackscrew.top_guide_z - jackscrew.guide_allowance - jackscrew.stop_plate_thickness, jackscrew.top_guide_z - jackscrew.guide_allowance]
  ```
- **Shape text.** In the shape string, "hanging from a D50 x 5 plate under the top-guide block; its lower face" becomes "hanging from a D50 x 5 top plate (bore D18) drawn under the top-guide block, plate top on the block underside over r 9 to 21, 3 x M4 on PCD 34; its lower face".
- **Neighbours.**
  - guide_c: source "top plate on the guide-block underside over r 9 to 21 (3 x M4 on PCD 34)".
  - screw_c: source "sleeve bore D45 and plate bore D18 clear the D14 collar (2.0 radial at the plate)".
- **Values (DERIVED):**
  - Plate 1840.50 to 1845.50 z_A.
  - Plate overlaps the block underside by 8.00 in u on each side.
  - The M4 holes on PCD 34 (r 15.35 to 18.65) leave 2.35 to the bearing bore r 13 and 2.35 to the block OD r 21.
  - Plate 0.07 kg, fixed, outside W.
- **Fixture.** In `s6_fixtures.spec_fixes`, delete the three guide_c lines (the F1 widening).
- **Dry run (MEASURED, scratch p5d\dry, apply_fix.py):**
  - S6-6-Z clean on the live spec, 7 links closed; stop_sleeve_c\|guide_c is listed as fastened.
  - S6-6-B1 and B2 fire as planted.
  - K7: stop_sleeve_c\|guide_c goes from F at 1.500 to C at 0.000; stop_sleeve_c\|screw_c is F at 2.000.
  - K2, X1 (92 rows), SYM and LINT are green. `--stale`: 93 key and 10 deps differences, unchanged.

**FIX 2. Draw the NEMA 17 shaft and correct the motor-to-coupling classes in both motors.**
- **New overlay key:** `pinion.iris_motor_shaft_length` 21 (ASSUMED; as `pinion.motor_shaft_length`). A NEMA 17 front shaft is 24 with a 2 boss, so 21 is available. The shaft runs 14 into the hub.
- **New S6 row motor17_shaft_c**, a copy of motor_shaft_c:
  - Keys: `pinion.motor_r_in`, `iris_motor_shaft_length`, `iris_motor_shaft_od`, `iris_axis_above_ring_top`, `angle`.
  - z_rule: the iris axis ± `iris_motor_shaft_od / 2`.
  - place: r_in `pinion.motor_r_in - pinion.iris_motor_shaft_length`, r_out `pinion.motor_r_in`, half_width od / 2, footprint radial.
  - Neighbours: motor17_c C, support_box_c N, iris_coupling_c N.
  - chain [iris]; axes [section]; unsectioned.
  - Shape: "NEMA 17 output shaft D5, axis in the plane: unsectioned, r 236.83 to 257.83 through the 6 mm motor plate and the 1.00 gap, 14 into the jaw-coupling hub".
- **Neighbour classes (rule scope: the whole class).** These four pairs become `class: G, g_min: 6`, with the source "face to hub end 7.00 across the 6 mm motor plate and the 1.00 gap; the shaft row spans it": motor23_c→drill_coupling_c, drill_coupling_c→motor23_c, motor17_c→iris_coupling_c, iris_coupling_c→motor17_c. Their `kind: fastened` is dropped. motor17_c adds motor17_shaft_c C, and iris_coupling_c adds motor17_shaft_c N.
- **Iris chain.** The link `[motor17_c, iris_coupling_c] fastened` becomes two links:
  - `[motor17_c, motor17_shaft_c]` declared, "NEMA 17 stator to rotor, the iris drive"
  - `[motor17_shaft_c, iris_coupling_c]` fastened, certifier "S6 motor17_shaft_c|iris_coupling_c"

  This mirrors the declared stator-to-rotor link the NEMA 23 already carries in the torque and iris chains.
- **Text.**
  - Delete the not_drawn entry "NEMA 17 shaft".
  - Delete "NEMA 17 shaft;" from figure_note.
  - The part-list row reads "NEMA 17 c and its shaft" and adds motor17_shaft_c.
- **Fixture.** In `s6_fixtures.spec_fixes`, delete the motor17_c\|iris_coupling_c "declared" line.
- **Dry run (MEASURED):**
  - S6-9-Z clean on the live spec, 17 links closed. motor17_shaft_c\|iris_coupling_c is listed as fastened, and the stator-to-rotor link as declared.
  - S6-9-B1 to B4 fire as planted.
  - K7: the four F-at-7.000 failures clear; motor17_c\|motor17_shaft_c is C at 0.000. K7 goes from 303 to 300 issues. The +2 are v_insert and arc_insert non-convex pairs against the new row, a class already carried.
  - K8 goes from 259 to 261: motor17_shaft_c zorder (convention 2, as motor_shaft_c) and the two plate pieces drawn without hatch (convention 1, as the sleeve walls). Both are fixture-renderer classes already open on S6 r0, not new.
  - S6-FULL runs.

**FIX 3. S2-3 measures the back face, at R + a_p sin(gamma_p).**
- **Why.** On the Gleason basis the drawn heel edge is the pinion back face, and `pinion.r_heel` = `gear.pitch_diameter / 2 + pinion.addendum * sind(pinion.pitch_angle)` = 168.832 (DERIVED, overlay expr). The heel pitch point lies 0.832 inside it along the pinion axis. The drawing is right and the check premise is wrong.
- **s2_spec S2-3.**
  - `pitch_r: "gear.pitch_diameter / 2 + pinion.addendum * sind(pinion.pitch_angle)"`
  - source: "drawn heel edge = pinion back face at R + a_p sin(gamma_p): the heel pitch point moved out along the pinion axis by the Gleason back-cone offset 0.832; overlay gear.*, pinion.addendum ASSUMED".
- **checks_s2.s2_3.**
  - Issue text: "{p}: heel-face point r {r:.2f} vs R + a_p sin(gamma_p) {want:.2f} (off ...)".
  - Pass text: "heel-face points ... at R + a_p sin(gamma_p) ...". Update the docstring to match.
- **Manifest.**
  - S2-3-B1 reason: "heel-face point r 168.32 vs R + a_p sin(gamma_p) 168.83".
  - S2-3-Z desc: "signed spec: heel faces at r 168.83 = R + a_p sin(gamma_p)" (it reads 125.00 today).
- **Premise (rule (h)):** the drawn heel edge is the back face at `pinion.r_heel`. This is enforced by S2-3 itself and by K2 expr agreement on `pinion.r_heel`.
- **Dry run (MEASURED):**
  - S2-3-Z clean: 168.832 on a, b and c, off 0.000.
  - S2-3-B1 fires 3 of 3 planted, off -0.51 (10x the 0.05 tol).
  - Red on the pre-change spec: S2-3-Z fires at +0.83 (pre.log).

## 2 Box ring against R5

- **Rows.** S1, S2 and S6 top_tie_plate rows match R5 field for field (MEASURED, read today):
  - r 200 to 310
  - z_rule `top_tie_z` to `+ tie_box_height` (1987.40 to 2037.40 z_A, 2097.40 z_S)
  - four `section` pieces: flanges 5, webs 3 at r 200 to 203 and 307 to 310
  - neighbours tie_post_x C "butt-welded to the bottom-flange underside"
  - 16.85 kg; 5.12e8 per top; S6-8 lateral term 0.263
- **Column top inside the box.** The column footprint r 244 to 304 sits inside the annulus. It clears the outer web by 3.00 and the inner web by 41.00 (DERIVED). PASS.
- **NOTE 1.** The overlay `frame_upper.top_restraint_min` source still reads "torque term 0.058 ... rule sum 0.321". checks_s6 reads 0.071 and 0.335 (MEASURED, S6-8 dry run). This is text only, and the basis goes to the Loftsman and the Systems Engineer (Engineer correction 2).
- **NOTE 2.** The S6 guide_c row lists `jackscrew.guide_block_od` in its keys but draws with `jackscrew.nut_flange_od` (both 42). This couples the block to the nut catalogue. Rewire guide_c and bracket_guide_c to `guide_block_od` at the next S6 spec edit. There is no drawn change.

## 3 Signatures

- **S2-3 rule as re-premised (FIX 3): SIGNED.** Z clean and B fires on the dry run.
- **S6-6 stall_up chain with FIX 1: SIGNED.** Live spec clean with no fixture patch.
- **S6-9 iris chain with FIX 2: SIGNED.** Live spec clean with no fixture patch. The declared stator-to-rotor link is the same convention as the NEMA 23.

Dry-run tree and logs: D:\Unleashed Robotics\_scratch\cutjig\open15\p5d\ (apply_fix.py, pre.log, post.log, post_s23.log, k7i_pre.log, k7i_post.log, stale.log). Selection: S2-3-\*, S6-6-\*, S6-9-\*, S6-FULL, K2-\*, X1-\*, SYM-\*, LINT-\*: Z clean 10/10, B 28/28 after FIX 3's reason update, smoke 1/1. TMP and TEMP were on D: in every process.

## Gameplan lines to change

1. Detail 1.2, check table row S2-3, line 295.
Old:
```
| S2-3 | Pinion mesh: each pinion pitch point at the gear pitch radius within 0.05 mm (drawn pitch point: midpoint of the heel edge of the pinion's toothed trapezoid, drawn toe to pinion.r_heel with its hub outboard; 1.2 (c)) | Fixture from the spec | Pinion placed on the gear OD | overlay `gear.*` ASSUMED |
```
New:
```
| S2-3 | Pinion mesh: each pinion heel-face point at R + a_p sin(gamma_p) (gear.pitch_diameter / 2 + pinion.addendum sin(pinion.pitch_angle), 168.83) within 0.05 mm (drawn point: midpoint of the heel edge of the pinion's toothed trapezoid, drawn toe to pinion.r_heel, the Gleason back face, with its hub outboard; 1.2 (c); premise re-based at 1.5 (c), Designer redfirst check FIX 3) | Fixture from the spec | Pinion placed on the gear OD | overlay `gear.*`, `pinion.addendum` ASSUMED |
```
