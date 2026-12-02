## Corrections to the brief

1. hanger_210_270 is drawn hidden over z 1069.30 to 1085.34 (u -118.00 to -117.50), not z 1070.90 as my P9i-top 4 table gives (MEASURED, probe2.log). The drawn boundary is the cap edge u -118.00 under clause (i), which uses no tolerance. My table put it at b - TOL_Z (u -117.95). The strut runs at slope 0.03 in u per mm of z, so a 0.05 shift in u moves the end 1.60 in z. Both are inside the rule. The drawing stands.
2. The block sub-artist premise (R4) is tested on a 9 x 9 grid. On the live PSRU block the grid pitch is du 24.99, dz 10.52 (DERIVED from the drawn block u -100.00 to 100.00, z 1061.84 to 1146.11). The cup wall it must clear is 8 thick (r 110 to 118). A block that spans the wall passes (section 4).

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p7rt\. dry\docs\sketches is the live tree of 2026-12-02, with params.yaml beside it. Logs: only.log, probe_s6.log, probe_s3.log, probe2.log, probe3.log, block_plant.log. TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp, PYTHONDONTWRITEBYTECODE=1. No live file was edited.

## 1 Per finding

| Item | State | Evidence (MEASURED unless tagged) |
|---|---|---|
| TP1.5e-1 SUPS | CLOSED | SUPS-Z clean, B1 fires 1, B2 fires 2, PRE-Z clean |
| SUPSP (premise of the SUPS lever clause) | CLOSED | SUPSP-Z clean, B1 fires 1, B2 fires 1, PRE-Z clean. The code requires exactly two journals and names the other one |
| K4 (q1) plan underlay, amended (P9i-top 2) | CLOSED | c_q admits an area only when draw rank < the target top and npq_enclosed holds (the outer rings, holes ignored, ink samples at NP_STEP_MM, TOL_Z). This is the amended clause (b) word for word. Q-UNDER-Z clean, B fires 1, B2 fires 1 (the r2 figure), PRE-Z clean. S2 r13 18/18 (P9c record) |
| K4 (q3) nested target | CLOSED | Q-NEST-Z clean, B fires 1, B2 (straddle, 1.00 outside) fires 1 at 39.00 mm |
| Correction 3 of P9i-top (Q-UNDER-Z plant off its premise) | CLOSED | the figure is now Q-UNDER-B2 |
| F5 HDEP (section convention (3) by depth) | CLOSED | HDEP-Z clean, B fires 3, PRE-Z clean, B2 (drill_tube r_in 10) fires 1. Drawn on live S6 capture_end section_full: roller_carrier_a hidden u 13.29 to 76.20, solid 76.20 to 83.71. hanger_90_150 hidden z 363.34 to 390.47 (u 70.00 to 76.20). hanger_210_270 hidden z 1069.30 to 1085.34 (Correction 1). All three match the P9i-top 4 table. The footprint and no-ends premise lints are in depth_issues |
| F6 NODE | CLOSED | NODE-Z clean, B fires 1, PRE-Z clean. ring:beyond_edge drawn solid u -130.00 to -118.00 and dashed u -118.00 to -117.50 at z 1085.34, as ruled |
| Block sub-artist K5 admission (PSRU, R4) | OPEN: FIX TP1.5r2-1 (section 4) | BLOCK-Z, B, B2 match, but the premise check misses a block that spans the cup wall |

Class repeats: none.

## 2 Signatures

| Rule | Signature |
|---|---|
| SUPS (TP1.5e-1) and its SUPSP premise | SIGNED |
| K4 (q1) plan underlay, amended | SIGNED |
| K4 (q3) nested target | SIGNED |
| HDEP | SIGNED |
| NODE | SIGNED |
| BLOCK (R4) admission | NOT SIGNED: the premise check samples a 9 x 9 grid. It does not prove that the block lies in the bore (FIX TP1.5r2-1) |

## 3 Selection

- `--controls --only "SUPS-*,SUPSP-*,Q-UNDER-*,Q-NEST-*,HDEP-*,NODE-*,BLOCK-*"` on the copy: Z 12/12, B 13/13, 25 controls, sibling_lint 0 over 43 pairs, 382.9 s at 10 jobs (only.log).
- One S6 build and one S3 build (probe.py), two S6 builds (probe2.py, probe3.py) and four S6 fixtures (block_plant.py).
- No fast or full tier was run.

## 4 FIX TP1.5r2-1: the block premise by exact overlap

- **Facts (block_plant.log):**

| Block half-width u | Live 9 x 9 grid (R4 firings, both Axes) | Exact overlap (back_cap pieces hit, per Axes) |
|---|---|---|
| 100 (live) | 0 | 0 |
| 112 (BLOCK-B2) | 2 | 2: walls u +-110 to +-118, z 1056.84 to 1133.14 |
| 125 | 0 | 2: the same walls |
| 130 | 0 | 2 |

  At 125 the grid columns fall at u +-124.9 and +-93.7. The wall at 110 to 118 lies between them. The shoulder pieces at u +-103 to +-118 start at z 1133.14, between grid rows.
- **Predicate:** shrink the drawn block by TOL_Z on every side. For each drawn piece of the parent (hidden copies excluded), `MPath(block).intersects_path(MPath(piece), filled=True)` must be false. This test is exact for polygons, so the result no longer depends on sampling resolution. A block that touches the bore within TOL_Z passes.
- **Control:** BLOCK-B3, the block at u +-125 (spec and drawing, as BLOCK-B2), planted 2 (one per section Axes). It is red on the live grid code (0 firings). The live drawing stays clean (BLOCK-Z). BLOCK-B2 stays at 2.
- **Engineer applies:** the predicate in block_sub_issues in place of the 9 x 9 grid, and BLOCK-B3. Message text unchanged ("interior point(s)" becomes "overlaps a drawn piece of back_cap", R4 premise). No drawing changes, so no revision opens.

## 5 NOTE TP1.5r2-2: depth_split redraws a beyond piece as rectangles of its bbox

- depth_split removes the beyond Patch and draws one Rectangle per (u band, z band) of its bounding box. Each Rectangle strokes all four sides. The HDEP check reads those Rectangles, so it judges the redrawn pieces and never compares them with the original artist.
- **On r2 no pixel differs (MEASURED, probe3.log):**
  - Every beyond piece in S3 and S6 is a rectangle: roller_carrier_a, carrier_screw_c, standoffs_c.
  - The carrier's interior split edges are at u 66.675, 69.85, 73.025 and 76.20. Each lies on a stroked edge of the inner_barrel, sleeve or drill_tube section polygons.
  - Three of the four splits separate pieces in the same state (hidden on both sides).
- **What it would do:** a non-rectangular beyond piece would be drawn as its bbox. A clause (ii) boundary inside a bore (hypot(x, u) = a, where no edge is drawn) would draw an edge that does not exist.
- **Predicate for the next revision:** the split pieces are the original artist clipped to the hidden and visible regions, in the form render_occlusion and the strut split already use. The check samples the original geometry.
- Carried, with no revision opened.

## Gameplan lines to change

1. Progress Log, insert after line 699.
Insert after:
```
| 1.5 | 2026-12-01 | Paused (Sean: "Wait for tokens"). Resume point: P7r re-checks (Designer A on the three P9b deviations and its rules, Topologist, Systems Engineer, Software Engineer incl. VEC-Z, LEAST-Z, K4-B38 tag; Loftsman on its FIX 1 to 6) on `step1.5_engineer_revision_r2.md` and `_r2b.md`; then P8r fresh M1 (new control round, `--m1-controls` into a new wip/m1 folder, key outside the tree) on S6 r2, S1 r12, S2 r13, S3 r11, S4 r4; then the pre-M2 full `--controls` of record (run 2 of 3) and STOP M2. |
```
New:
```
| 1.5 | 2026-12-02 | P7r Topologist (`step1.5_topologist_r2_recheck.md`): SUPS with SUPSP, K4 (q1) underlay amended, (q3) nested, HDEP, NODE closed and signed (`--only` 25 controls, Z 12/12, B 13/13 on a copy; carrier hidden u 13.29 to 76.20, 90_150 z 363.34 to 390.47, 210_270 z 1069.30 to 1085.34, ring:beyond_edge solid -130 to -118, dashed to -117.50). BLOCK (R4) not signed: FIX TP1.5r2-1, the 9 x 9 grid premise misses a block across the cup wall (u +-125: grid 0, exact overlap 2 per Axes); exact polygon overlap and BLOCK-B3 (planted 2). NOTE TP1.5r2-2 (depth_split redraws beyond pieces as bbox rectangles; no pixel differs on r2). |
```
