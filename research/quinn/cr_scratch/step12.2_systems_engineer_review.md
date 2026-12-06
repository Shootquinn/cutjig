# Step 12.2 Systems Engineer review (2026-12-05)

Verdict: coherent with Sean's plan and Repository Sync once FIX 1 to 5 land. Design Note 25 holds: Objective 8 binds Sean's sequence, nothing of his is edited, S5 (stock map, at loop cap) changes no geometry.

## FIX
**FIX 1, source precedence (Detail 12.2 Inputs).** The list carries three sources for the same parts with no winner: S6 r7 vs `step12.1_feasibility.md` (top end), S1 stand-in rows vs Step 7 models (base), and one part drawn in several sketches. S6 r7 is the accepted geometry built on the feasibility file plus later changes (ring 840.5 above tip, stabilizer 88.5, rod 81.24); it wins. Replace "the Step 7 kept-part models (collet, holder, nut, receiver) and `step12.1_feasibility.md` for the top end." with:
> "the Step 7 base-part models (collet, holder, wingnut, receiver) from `build_parts/`. Precedence: (1) params.yaml with the overlay applied by `sketch_loader` (overlay key wins where both exist); (2) z from the S1 r16 stack (`check_stack`, z_A), plan from S2 r16, top end from S6 r7; (3) base parts are the Step 7 models placed at the S1 r16 row datums, converted z_R = z_A - `icd.floor_above_datum_a`, collet and clamp state as S1 r16 draws them. A part drawn in more than one accepted sketch is built once; a difference above 0.05 mm between sketches, or between a Step 7 model and its S1 row, is a finding in `clash_report.md`, not resolved here. `step12.1_feasibility.md` is not a geometry input; S6 r7 governs the top end."

**FIX 2, moving body (Build rule 6).** "Lifted mass W" is the s3 `load_cases.W_kg` mass list; the mass report lists the drill top-end block and capture core apart from W, so W is not the set of solids that move. Replace rule 6 with:
> "6. Four poses from the S1 r16 pose table (load, start, capture_end, park). Each solid's z band is its row's `z_rule` evaluated by `check_stack` at that pose in z_A; no rigid-body offset is applied. A row with `poses` is built only at those poses (the 0.75 m core is absent at park)."

**FIX 3, false clashes at simplified features (T3D-3).** Rule 4 builds gears at tip diameter and screws at major diameter, so every mesh and every screw-in-nut pair overlaps by construction; K7 C class (overlap <= 0.01 mm2) does not cover them. Replace "is either a declared contact (C class in the accepted K7 record) or a finding." with:
> "is a declared contact (C class in the accepted K7 records, or a mesh, rolling, journal or interface link in the S6 r7 chain set, or a screw in its nut housing) or a finding. A declared simplified-feature pair passes up to the overlap its rule 4 simplification gives, computed per pair and listed."

**FIX 4, echo frames (T3D-4).** 1987.4 is z_A (`frame_upper.top_tie_z`); 2041.25 is z_S at load (iris pinion tip, theta 90). Replace "tie ring underside z_A 1987.4, highest point 2041.25" with:
> "top tie underside 1987.40 z_A (`frame_upper.top_tie_z`), highest point 2041.25 z_S at load (z_S = z_A + `jig.datum_a_above_floor` 60)"

**FIX 5, output location and channel (Outputs, Done).** Sean's Step 6 Manager verifies Objective 8 ("no 3D sketch assembly this week") against outputs on disk; a `docs/sketch3d/` in the shared tree reads as a breach of his Objective 8. The 2026-11-28 Notes-block exception covers Step 12.1 numbers only, so no channel to Sean exists. Replace "`docs/sketch3d/`" with "`research/quinn/sketch3d/`", and replace "Clash findings go to Sean as a list;" with:
> "Clash findings go to Sean as `research/quinn/sketch3d/clash_report.md`, relayed by the human (Repository Sync: Sean's sessions read, never edit, research/quinn/);"

## NOTE
- N1. Pin inputs: record HEAD SHA and SHA-256 of `proposed_params.yaml` and each read spec and record in `not_modelled.md` header; the overlay carries no revision and Sean's 1.6 and 4c can change it mid-step.
- N2. Stall-up top stop (S6-6: park + `jackscrew.top_stop_overtravel` 5, box-ring underside at 10.00 clearance to the top tie) is the tightest vertical case and the only pose with the stop faces in contact. Adding it as pose 5 costs one row; human's call.
- N3. Design Note 25 "regenerated after his Step 4c params edit": no owner or trigger. Wording: "Quinn's next session after a pull that touches params.yaml or the overlay re-runs the build script."
- N4. Lean roster: T3D-2 checks placement mechanically. One Loftsman/Topologist spawn on clash classes only is enough.
- N5. Detail 12.2 Purpose, "Sean's plan holds the 3D assembly to his Step 7": his Step 7 is upper-assembly CAD; Objective 8 names the 3D sketch assembly separately. Wording: "Sean's Objective 8 defers the 3D sketch assembly past this week."
