Corrections to the brief

| # | Brief | Reading | Tag |
|---|---|---|---|
| 1 | "t_joint ... is not one of the three Part::Feature proxies" | Confirmed: three Bodies built, no proxy. Features Bracket, StemHoles, CrossHoles | MEASURED |
| 2 | "loadcell_box ... lamp hole D16 and a cable gland on the +x wall" | Both present. The JSON feature text says "envelope 80 x 30 x 50" and "hole 20.5 ... at y -285, z_S 44"; the solid is 80 x 40 x 50 (bbox 130..210, -300..-260, 19.05..69.05), gland hole D20.5 at y -280, z 44.05. Stale text in `loadcell_box.json` features (written by stand.py); geometry follows params | MEASURED |
| 3 | "keep the build frame, not the print frame" (foot_saddle) | Kept. `print_placement` in the JSON is not used. Bodies are in the jig frame, Body.Placement identity | MEASURED |
| 4 | "Body.Placement and AttachmentOffset as the pilot did" | Column parts in the pilot carry the column azimuth in Body.Placement. The saddles use identity Body.Placement and carry the column centre and azimuth in each sketch AttachmentOffset. Reason: `step8pd.direction_problems` and `probe_step8_fcstd.feature_rec` compare the feature Shape (Body-local frame in FreeCAD) with the GLOBAL sketch normal and origin. Measured: a Pad on a Body with Placement (0, -311, 0) / 270 deg about z has Shape bbox (0,0,10)-(10,5,13) and Body.Shape bbox (0,-321,10)-(5,-311,13). With a vertical sketch (bar ribs, face ribs on column c) the check read min -130 along the normal and stopped the build (first attempt). Pilot descent pads pass because their sketch normals are vertical and a rotation about z leaves the z coordinate alone. Defect outside my file set, listed below | MEASURED |
| 5 | "a real feature tree (Sketch, then Pad, Pocket, Revolution, Hole)" | foot_saddle also needs PartDesign::PolarPattern (4 face ribs). No Revolution in this batch | MEASURED |
| 6 | "OCCT tool shapes only through one PartDesign::Boolean" | None used. Every feature is a sketch feature in all three parts | MEASURED |
| 7 | "fillets before booleans" | No fillet or chamfer exists in the primitives; none added | MEASURED |

Result: 3 parts, 6 Bodies, FP-1 to FP-12 green (`60 passed, 2435 deselected in 0.84s`, filter `foot_saddle or t_joint or loadcell_box`). Preflight rerun on the new FCStds: `match`, xor 0.00e+00 for all six Bodies. JSON records unchanged during the run (foot_saddle.json 18:34:40.138, t_joint.json 18:34:40.428, loadcell_box.json 2026-12-08 22:02:17.849 at start and end). Repo probe file results/probes/step8_fcstd.json not written; probe at D:/Unleashed Robotics/_scratch/cutjig/m875_w4_b1a/probe_b1a.json (STEP8_FCSTD_PROBE_OK 34 parts, 19 FCStd found, 94.3 s).

Parity table (probe_b1a.json against parts_cache/step8/<part>.json)

| Instance | JSON volume mm3 | FCStd volume mm3 | Delta mm3 | Max bbox delta mm | COM (x, y, z) | bbox min (x, y, z) | valid | solids | Tip |
|---|---|---|---|---|---|---|---|---|---|
| foot_saddle_a | 771198.606 | 771198.606 | +0.0003 | 0.0001 | -269.334, 155.500, 120.151 | -414.334, 90.500, 81.050 | True | 1 | BoltHoles |
| foot_saddle_b | 771198.606 | 771198.606 | +0.0003 | 0.0001 | 269.334, 155.500, 120.151 | 124.334, 90.500, 81.050 | True | 1 | BoltHoles001 |
| foot_saddle_c | 763847.090 | 763847.090 | +0.0003 | 0.0000 | 0.000, -311.000, 120.219 | -65.000, -456.000, 81.050 | True | 1 | BoltHoles002 |
| t_joint_0 | 35533.227 | 35533.227 | -0.0003 | 0.0000 | 46.581, 108.919, 51.050 | 30.000, 68.150, 22.550 | True | 1 | CrossHoles |
| t_joint_1 | 35533.227 | 35533.227 | -0.0003 | 0.0000 | -46.581, 108.919, 51.050 | -87.350, 68.150, 22.550 | True | 1 | CrossHoles001 |
| loadcell_box | 40388.143 | 40388.143 | +0.0001 | 0.0000 | 169.208, -280.000, 43.848 | 130.000, -300.000, 19.050 | True | 1 | WoodScrews |

XOR against the primitive reference solid (build-time `save` check and preflight line): 0.00e+00 on all six (limit 1e-5). Every Pad, Pocket and Hole: Reversed False, half_space_ok True, dv_sign_ok True. Every sketch DoF 0 (6 on each saddle, 3 on each t_joint, 5 on loadcell_box). No Revolution.

foot_saddle (build_parts/pd_foot_saddle.py)

- Bodies foot_saddle_a, _b, _c, own sketches each (a and b mirror images; c square to the stem). Body.Placement identity.
- Tree per Body: Plate (Pad 14), Socket (Pad 120), BarRibs (Pad 10), FaceRib (Pad 12), FaceRibs (PolarPattern, 4 occurrences, 360 deg, axis = N_Axis of SocketOutline), Window (Pocket 122), BoltHoles (Hole 15, 12 x D6.6).
- Sketches and named dimensions:
  - PlateOutline (XY, offset cx, cy, D, spin = bar azimuth 0 / 0 / 90): cross-shaped 12-vertex outline, `p<i>_u`, `p<i>_v` (wings +-145 x +-30, centre square +-65).
  - SocketOutline (XY, spin = column azimuth 150 / 30 / 270): square +-42.3, `s<i>_x`, `s<i>_y`. Its origin is the column centre; FaceRibs pattern axis.
  - BarRibProfile (XZ, vertical, bar azimuth): trapezoid, `r<i>_u`, `r<i>_h`: (-135,-0.5), (135,-0.5), (135,0), (60,50), (-60,50), (-135,0), height measured from the plate top (z 95.05). Offset n = -5 so the Pad (10) spans +-5.
  - FaceRibProfile (XZ, vertical, column azimuth): 4 vertices `f<i>_u`, `f<i>_h`, (41.3,-0.5), (62.3,-0.5), (62.3,0), (41.3,86); Pad 12 centred.
  - WindowOutline (XY, plane 1 mm above the rim, spin = column azimuth): square +-30.3, `w<i>_x`, `w<i>_y`.
  - BoltCentres (XY, plate top, bar azimuth): 12 circles `h<k>_d`, `h<k>_x`, `h<k>_y`, rows |u| 95 / 115 / 135, v +-15.
- Merges against the primitive: the two bar ribs (one each side) are one trapezoid sketch (they meet at u = 0); the plate wings and centre square are one outline. Volume equal.
- Literals from build_saddle kept as script constants U1 = 135, U2 = 60 (not params keys). WINDOW_CLEAR, WING_W, SLOT_HALF read from frame_t through `load_module`.
- Build time 14.7 s alone (16.8 s in run-all with the other two; 25.3 s on the second run-all with an idle preflight), FCStd 237.3 to 243.1 KB.
- Boolean tool shapes: none.

t_joint (build_parts/pd_t_joint.py)

- Bodies t_joint_0 (x > 30) and t_joint_1 (x < -30). Body.Placement identity. Tree: Bracket (Pad 57), StemHoles (Hole 4 x D6.6), CrossHoles (Hole 4 x D6.6).
- Outline (XY at z 22.55, the bracket bottom): L-shaped, 6 vertices `p<i>_x`, `p<i>_y`: legs 57.35 long, plate 6.0, on the stem side face (x +-30) and the crossbar -y face (y 125.5). Hole pitch 29.2 (ASSUMED in params, kept), rows 14.0 and 43.2 from the corner.
- StemHoleCentres on a YZ plane (x_sk = y, y_sk = z) 1 mm outside the plate; Hole depth 8 matches the primitive tool (1 mm before to 7 beyond). CrossHoleCentres on an XZ plane at y = 125.5 - 7, cut toward +y. Circles `s<k>`, `c<k>` with `_d`, `_x`, `_y`.
- Build time 1.7 s alone, 6.9 s in run-all, 42.7 KB. Boolean tool shapes: none.

loadcell_box (build_parts/pd_loadcell_box.py)

- Body loadcell_box, Placement identity. Tree: Box (Pad 50), Cavity (Pocket 45, a closed void: sketch on the cavity ceiling, cut down to the cavity floor), LampHole (Hole D16 depth 3.5 from the lid top), CableGland (Hole D20.5 depth 4.5 from a YZ plane 1 mm outside the +x wall), WoodScrews (4 x D4.5 Hole depth 4.5 from a plane 1 mm above the cavity floor).
- Sketches: Outline `o<i>_x/_y` (80 x 40), CavityOutline `i<i>_x/_y` (2.5 walls), LampCentre `lamp_d/_x/_y`, GlandCentre `gland_d/_x/_y` (y -280, z 44.05), ScrewCentres `w<k>_d/_x/_y`.
- Wall 2.5, screw inset 10 and screw dia 4.5 are constants of stand.py read through `load_module("stand")` (BOX_WALL, SCREW_INSET, SCREW_D).
- Build time 1.2 s alone, 7.3 s in run-all, 30.1 KB. Boolean tool shapes: none. The closed void is a single shell-in-solid (valid, 1 solid).

Run-all: `STEP8_PD_PARTS="foot_saddle,t_joint,loadcell_box" python build_parts/step8_pd_build.py` with TMP and TEMP on D:, STEP8_PD_LOG_DIR D:/Unleashed Robotics/_scratch/cutjig/m875_w4_b1a/logs. Sentinel STEP8_PD_BUILD_OK; each part STEP8_PD_OK with a fresh FCStd mtime. Wall 16.8 s for the three. Logs under m875_w4_b1a/logs and logs2. Sizes: foot_saddle 243079 bytes, t_joint 43745, loadcell_box 30811.

Helper candidates for step8pd (build_parts/step8pd_ext_b1a.py)

- `off_vertical(body, plane, cx, cy, v, n, az)`: AttachmentOffset for a sketch on an XZ or YZ Origin plane of an identity Body, turned az degrees about the vertical axis through (cx, cy). Needed for any rib or gusset on a rotated column or bar.
- `polar_pattern(pb, body, original, label, occurrences, axis_sketch)`: PartDesign::PolarPattern about the N_Axis of a plan sketch (axis passes through that sketch origin), sets `body.Tip` to the pattern (without it, features added next are inserted before the pattern and the feature list order breaks; seen on the first run) and runs `_done`.

Problems found outside the file set

1. `build_parts/step8pd.py direction_problems` and `tests/probes/probe_step8_fcstd.py feature_rec`: frame mismatch between the Body-local feature Shape and the global sketch normal and origin (correction 4). Correct for identity Body.Placement and for Bodies turned only about z with vertical normals. A later batch with a placed Body and a vertical sketch (rails on columns, tower, stabilizer ribs) fails the build-time check and would be wrong in FP-10. Remedy: transform sketch placement into the Body frame with `body.Placement.inverse()` before the dot product, in both files. I did not edit them.
2. parts_cache/step8/loadcell_box.json `features` text: "envelope 80 x 30 x 50", "y -285" (geometry is 80 x 40 x 50, y -280). Source is the `export` string in build_parts/stand.py (not in my file set; the JSON is regenerated by step8_build).
3. FP-9 to FP-12 rows over the other 28 designs stay red until their batches land (probe: 19 FCStd found of 34).
