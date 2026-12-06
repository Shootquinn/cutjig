## Step 12.2 test plan review (The Software Engineer, 2026-12-05)

Verdict: SIGN WITH FIXES. Plan is testable and the right size once FIX 1 to 7 land. BLOCKER: `D:\Program Files (x86)\bin\freecadcmd.exe` does not exist on this machine (D:\ has no Program Files; none under C:\Program Files*, LOCALAPPDATA\Programs, or PATH). The build cannot run until FreeCAD is installed or the path in prompt0.md is corrected. Facts behind the fixes:
- Specs S1/S2/S3/S4/S6 hold 487 feature rows over 218 unique ids (89 ids shared S1 and S2, 96 shared S2 and S6). Only 138 rows carry `plan_poly`; 289 carry `place`; 50 carry `section`/`section_true`. Kinds `line`, `arrow`, `callout` (45 rows) are not solids.
- The per-pose evaluator K7 used is `check_stack.evaluate_spec(P, spec)` (z band in z_S, `place` extents, `plan_pieces`, row `poses`). It is not in the input list.
- Accepted records hash `proposed_params.yaml` 557fdc7c; HEAD (21fcd42, Step 1.6 P2) added 8 lines after acceptance. Working-copy sha differs again (CRLF), so a file-hash gate cannot pass on this machine. Records carry `keys_read` with values.
- S1 r16 highest point is 2097.40 z_S (top_tie_plate, frame top). 2041.25 z_S is S6 r7 "highest moving point at park (iris_pinion_c)". Tie ring underside 1987.4 is z_A (frame_upper.top_tie_z).
- K7 class counts (S1 r16 / S2 r16 / S6 r7 tests): N 297 / 376 / 288, mostly nests and meshes (screw|nut, core|receiver, drill_bevel|pinion_c, race|iris_bevel). Under T3D-3 as written every N pair with tip-diameter blanks or major-diameter screws reads as a finding.
- An exact 2D separation in any projection implies 3D separation, so T3D-3 yields new information only on N pairs, parts absent from the 2D set (Step 7 kept parts, 12.1 top end, ASSUMED envelopes), and build artefacts.

**FIX 1 (Inputs).** Append to the Inputs paragraph: "Per-pose geometry is read from `docs/sketches/check_stack.py` `evaluate_spec` (z band, `place`, `plan_poly` pieces, row `poses`), the evaluator the K7 records used. Input gate T3D-0: every key in the five accepted records' `keys_read` evaluates to its recorded value; any difference stops the build and is listed (file hashes are recorded in the manifest, not gated)."

**FIX 2 (Build rules 1 to 3, 6).** Replace rules 1, 2, 3 and 6 with:
"1. One solid per unique feature id across the five specs. Geometry comes from the first row, in the order S4, S3, S6, S2, S1, that carries `section_true` or `section` (revolved about its axis), else `plan_poly` (extruded over the z band), else `place` (round footprint: disc or annulus; radial footprint: the `radial_corners` box with `rot`), each over its `z_rule` band. Every other row of the same id is a T3D-2 comparison row.
2. Rows of kind line, arrow or callout go to the not-modelled table automatically (reason: annotation).
3. A row with no plan source in any spec goes in the not-modelled table with the reason.
6. Four poses (load, start, capture_end, park) evaluated per pose by `evaluate_spec`; the builder applies no translations of its own. A row with `poses` exists only at those poses."

**FIX 3 (T3D-1).** Replace with: "T3D-1 Coverage: each of the unique feature ids is a solid or a not-modelled row with a reason; count of solids plus not-modelled rows equals the unique id count."

**FIX 4 (T3D-2).** Replace with: "T3D-2 Fidelity: per pose, each solid's `optimalBoundingBox()` z band and x/y extents equal the `evaluate_spec` values of its source row to 0.01 mm (z_S frame). Comparison rows of the same id in other specs that differ by more than 0.01 mm are cross-sketch findings in `clash_report.md`, not build failures."

**FIX 5 (T3D-3).** Replace with: "T3D-3 Clash matrix: per pose, pairs whose bounding boxes, grown by 10 mm, intersect get `common()`; others are recorded as separated. Class from the accepted K7 records (pair key sorted; a pair classed differently in two records is a finding). F, undeclared and C pairs: common volume at most 1 mm3, else a finding. G pairs: volume 0 and `distToShape` at least g_min - 0.05. N pairs: volume reported, no verdict. A boolean that raises or returns an invalid shape is a finding row. Each finding is tagged build artefact (from rule 4 or 5 simplification) or geometry."

**FIX 6 (T3D-4).** Replace with: "T3D-4 Echo values: box tie ring underside 1987.40 z_A (2047.40 z_S); frame top 2097.40 z_S; highest moving point at park 2041.25 z_S (iris_pinion_c); drill axis at x = y = 0 within 0.01; screw and pinion axes at the S2 `place` theta within 0.01 deg."

**FIX 7 (T3D-5 and controls).** T3D-5: replace "equal to the build" with "equal to the build: solid count exact, total volume within 1e-6 relative, every re-imported solid `isValid()`". Controls: add "push one declared C pair 0.5 mm into its mate (T3D-3 fires; proves C is not a waiver); change one `keys_read` value (T3D-0 fires)".

NOTE 1. Swept capture_end..park hulls (811 S1, 3381 S2 tests) stay with the 2D records; the 3D check is four static poses. Leave as is.
NOTE 2. Without the 10 mm bbox prefilter the matrix is about 23,000 pairs per pose (218 ids); with it, a few hundred booleans.
NOTE 3. The 1 mm3 floor and 0.01 mm fidelity are realistic for OCC booleans on prisms and revolved annuli (face contact reads 0 to round-off). `BoundBox` on revolved or conical faces can be loose by more than 0.01; FIX 4 uses `optimalBoundingBox()` for that reason. Not run here (no FreeCAD); the controls confirm it on first run.
