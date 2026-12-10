Corrections to the brief

| # | Brief | Reading | Tag |
|---|---|---|---|
| 1 | "tie_segment: polar pattern helper if the instances share one sketch" | The nine instances do not share a sketch. Bay frame (s radial at the bay centre, t tangential) makes the three bays identical, so three ring arc shapes (positions 0, 2) and one bridge shape repeat per bay, but each Body keeps its own sketches (one Body per instance). No polar pattern used for tie_segment. Body.Placement = bay azimuth 90 / 210 / 330 | MEASURED |
| 2 | "Boolean tool shapes where a sketch cannot express the feature" | Zero Boolean tool shapes in both parts. Every feature is Pad, Pocket, Hole or LinearPattern | MEASURED |
| 3 | "fillets before booleans" | No fillet or chamfer in either primitive; none added | MEASURED |
| 4 | "tower skirt 17.5 (S-3), prints 299.0 tall" | Confirmed: dims() sk 17.5, zb 1603.55, zt 1902.55, 299.00. parts_cache/step8/tower.json (mtime 23:14:37) already carries 299.0 and volume 1161120.542; FCStd volume 1161120.542 | MEASURED |
| 5 | "tie arcs: lap, wing tongue as features" | The lap and the wing tongue are the offset between two 6 mm layers (LowerLayer z 1609.05 to 1615.05, UpperLayer 1615.05 to 1621.05), each an annular sector. The primitive's full + low + up + tongue pieces reduce to two sectors per ring arc: lower sector from the tower-axis-parallel line at |t'| 80 to the radial line at joint + lam; upper sector from the line at |t'| 50 to the radial line at joint - lam. Volume and XOR equal the primitive (below) | DERIVED |
| 6 | JSON records mtimes | Start and end identical: tower.json 2026-12-09 23:14:37.803, tie_segment.json 2026-12-09 11:12:17.393. No rerun needed | MEASURED |

Files written

- build_parts/pd_tower.py, build_parts/pd_tie_segment.py, build_parts/step8pd_ext_b5b.py
- parts_cache/step8/tower.FCStd (348.7 KB), parts_cache/step8/tie_segment.FCStd (292.5 KB)
- Scratch D:/Unleashed Robotics/_scratch/cutjig/m875_w6_b5b/: probe_b5b.json, probe.log, logs/pd_tower.log, logs/pd_tie_segment.log, dry/ (first dry builds)
- step8pd.py, common.py, params, tests, other parts untouched. results/probes/step8_fcstd.json not written.

Run

- Run-all: `STEP8_PD_PARTS="tower,tie_segment" STEP8_PD_LOG_DIR=<scratch>/logs python build_parts/step8_pd_build.py`: `OK tie_segment 14.9 s 292.5 KB`, `OK tower 19.4 s 348.6 KB`, 19.5 s wall (two processes in parallel), STEP8_PD_BUILD_OK, both FCStd mtimes after launch.
- No FCStd existed before: preflight printed "no FCStd, build from params"; the end-of-build check compares each Body with the primitive solid (xor <= 1e-5, centre of mass and bbox minimum <= 1e-3 mm) and passed.
- Probe: `STEP8_FCSTD_OUT=<scratch>/probe_b5b.json freecadcmd tests/probes/probe_step8_fcstd.py`; pytest `STEP8_FCSTD_PROBE=<that file> pytest tests/test_step8_fcstd_parity.py -k "(tower and not head_tower and not fastener) or tie_seg"`: 112 passed, 0 failed (FP-1, FP-2 per part; FP-3 to FP-7, FP-9 to FP-12 per instance, 12 instances).
  The plain `-k tower` also selects fastener_heads/head_tower_* rows (another part, no FCStd yet); those stay red and are not mine.

tower (3 Bodies tower_a, b, c; Body.Placement = column azimuth 150 / 30 / 270; sketches in the column frame s, t, z_S)

Features (11 per Body): Head (Pad, XZ sketch HeadSection, 5 vertices p0..p4_<s|z>, length 60 = 2 hw, sketch offset n = -30 puts the origin at t +30 so the pad runs to t -30); Buttress (Pad 40.5, ButtressOutline b0..b3, z 1620.55 to 1661.05); Skirt (Pad 17.5, SkirtOutline, 8-vertex U k0..k7, open inboard, walls 14 and wall gap 0.2); Wings (Pad 17.5, two rectangles wp, wm, |t| 43.5 to 80); WingRelief (Pocket 7, rectangles rp, rm, |t| 50 to 81, sketch at zc + 1); RodBores (Hole D9 with counterbore D16 x 10, circles r0, r1 at s 326, t +-15, sketch at the stop face, depth 301 = zt - (zc - 1)); CapInserts (Hole D8 depth 12, circles c0..c3 at s 255, 276, t +-15); RailInserts (Hole D5.6 depth 12 into the inboard face s 281, YZ sketch flipped so the normal is -s, two circles i0, i1 at (z 1650.55, t -15) and (1645.55, t +15)) + RailInsertPattern (LinearPattern, 4 occurrences, length 180 = 3 x pitch 60); SkirtBolts (Hole D6.6 depth 15 through the outer wall, circles sb0, sb1 at t +-15, z 1612.30); WingInserts (Hole D6.4 depth 8 from the tongue floor z 1615.05, circles wi0, wi1 at s 311, t +-65).

Parity (probe_b5b.json against parts_cache/step8/tower.json and output/step8/tower.step)

| Instance | Volume FCStd | Volume JSON | Delta | bbox max delta mm | XOR ratio vs STEP | COM delta mm | bbox-min delta mm | valid, solids | Tip |
|---|---|---|---|---|---|---|---|---|---|
| tower_a | 1161120.542 | 1161120.542 | 0.000 % | < 1e-3 | 0.0 | 4e-7 | 1e-11 | True, 1 | WingInserts |
| tower_b | 1161120.542 | 1161120.542 | 0.000 % | < 1e-3 | 0.0 | < 1e-6 | < 1e-6 | True, 1 | WingInserts |
| tower_c | 1161120.542 | 1161120.542 | 0.000 % | < 1e-3 | 0.0 | < 1e-6 | < 1e-6 | True, 1 | WingInserts |

tower_a bbox [-335.3147, 71.2180, 1603.55, -192.8461, 239.7820, 1902.55] equals the JSON to the third decimal. STEP-vs-FCStd volume delta 1.7e-6 mm3 (STEP write rounding). Every sketch DoF 0 (10 sketches per Body). Every Pad, Pocket, Hole Reversed False, Midplane False, half_space_ok True, dv_sign_ok True.

Build time 15.4 s (dry build), 19.4 s in the run-all. FCStd 348.7 KB.

tie_segment (9 Bodies tie_seg_1 to tie_seg_9; Body.Placement = bay azimuth 90 / 210 / 330)

Ring arcs tie_seg_1, 3, 4, 6, 7, 9 (3 features): LowerLayer (Pad 6 at z 1609.05, one annular sector outline: 4 vertices lo0..lo3, arc radii loa0_r = 290, loa1_r = 347), UpperLayer (Pad 6 at z 1615.05, vertices up0..up3, radii upa0_r, upa1_r), BoltHoles (Hole D5.5 through all, circles h0, h1: lap bolt at r 318.5 on the joint, wing bolt at tower-frame (311, +-65)). Bounds: radial lines at joint -+ lam (lam = 2.698 deg, half the 30 mm lap at the mean radius) and the lines parallel to the tower axis at |t'| 80 (lower) and 50 (upper), expressed as vertex coordinates.
Bridge arcs tie_seg_2, 5, 8 (6 features): Span (Pad 12, rectangle sp0..sp3, s 358.33 to 388.33, t +-105), LegsUpper and LegsLower (Pad 6 each, two leg outlines lr, ll: t band 75 to 105 above a circle of radius 346.9 or 348, to s 388.33), LapUp and LapLow (Pad 6, annular sectors at the joints -15 and +15 deg), BoltHoles (Hole D5.5, circles at the two joints).
Naming: vertices `<prefix><i>_<s|t>`, arcs `<prefix>a<k>_r`. A vertex on an arc is pinned by one coordinate (the faster-moving one); the radius constraint fixes the other. Constraint count equals the unknowns, DoF 0 on every sketch.

Parity

| Instance | Volume FCStd | Volume JSON | Delta | XOR ratio vs STEP | COM, bbox-min | valid, solids | features, Tip |
|---|---|---|---|---|---|---|---|
| tie_seg_1, 3, 4, 6, 7, 9 | 125986.674 | 125986.674 | < 1e-10 rel | 0.0 | < 1e-9 mm | True, 1 | 3, BoltHoles |
| tie_seg_2, 5, 8 | 112255.793 | 112255.793 | < 1e-10 rel | 0.0 | < 1e-9 mm | True, 1 | 6, BoltHoles001 |

tie_seg_2 bbox [-105.490, 276.274, 1609.05, 105.490, 388.330, 1621.05] equals the JSON. All 9 xor ratios 0.0 against output/step8/tie_segment.step; every Pad and Hole direction check True; every sketch DoF 0.

Build time 12.9 s (dry), 14.9 s in the run-all. FCStd 292.5 KB.

Boolean tool shapes: none. Everything the primitive built as a fused solid with cut tools is a sketch feature in the pattern above. Where a form differs from the primitive's construction (same solid):
- tower: the primitive builds `base` (box) minus `cav` (cavity); the FCStd pads the U outline directly. The primitive's 1 mm tool overshoots are kept where they fall in material-free space (WingRelief 1 mm, tie inserts start at the face).
- tie_segment: full + low + up + tongue pieces become two sector layers per arc (row 5).

Helper candidates for step8pd (all in build_parts/step8pd_ext_b5b.py)

- `outline(pb, sk, edges, prefix, axes)`: closed wire of lines and origin-centred arcs, DoF 0, named; the natural companion to `poly` for annular parts (rings, arcs, sectors). `sector` as written in pd_tie_segment.py (function `sector`, `leg`) stays part-local.
- `linear(pb, body, feature, sketch, count, length, label)`: PartDesign::LinearPattern in Extent mode; Tip set (Transformed features do not take it). Pair of `PartBuild.polar`.
- `circles`, `rect`: identical to the step8pd_ext_b4 helpers; duplicated here so this batch does not import another batch's file. Fold into step8pd once.

Found outside the file set

- build_parts/tower.py: feature text "U skirt 18.5 deep" and the module docstring ("skirt 18.5 + body 281.50, 300.0 tall") are stale after S-3 (skirt 17.5, 299.0 tall). The geometry and the first feature line use dims(). The text goes to tower.json `features`.
- build_parts/tower.py: the lap insert diameter 6.4 is a literal (`d["lap"][2] * 0 + 6.4 / 2`), not a params key; pd_tower.py carries it as LAP_INSERT_D = 6.4.
- build_parts/tie_ring.py reads Quinn's hood bbox y max (348.33) from `L.quinn("start")`; any Quinn change moves the bridge span without a params change. The preflight reference rebuilds it each run, so a Quinn change reads as a divergence of the FCStd.
- tests/test_step8_fcstd_parity.py `-k tower` also selects fastener_heads head_tower_* rows (FCStd missing, red).
DONE
