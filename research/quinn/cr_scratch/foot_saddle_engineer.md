# Foot saddles: Quinn's design into the jig model (Detail 12.7, Engineer, 2026-12-13)

## What the root files are
- `Foot Saddle.step` (00:39) and `Foot Saddle AB.step` (02:15) are whole-jig exports from Fusion (555 and 554 solids, 30k faces; that is the 126 MB). Each holds Quinn's saddles in place on the T plus the rest of the jig.
- `Foot Saddle.step`: new saddle C at column c (vol 752 964 mm3, 264 faces); a and b are still the stand-ins.
- `Foot Saddle AB.step`: new saddle A at column a (775 157 mm3, 245 faces), saddle C rev 2 (755 868 mm3, 276 faces; four added pieces of ~0.73 cm3 each at z 85 to 110 around the socket base, outline unchanged); b is still the stand-in.
- Two designs: A (for the crossbar, socket at 30 deg to the bar) and C (for the stem, socket square to the bar). B = A mirrored (vertex-for-vertex mirror of A through x = 0). `Foot Saddle AB.stl/.3mf/.bgcode` is A alone; `Foot Saddle.stl/.3mf` is C rev 1. Both sliced upright, plate on the bed.
- The .stl files are in the column frame of the stand-in Bodies (column centre at (311, 0)), with the bar top at z 81.05.

| | A, B | C (rev 2) |
|---|---|---|
| plan, along x across bar | 245 x 130 | 130 x 240 |
| socket rim above bar top (81.05) | 135 (z 216.05) | 130 (z 211.05) |
| plate | 14 (z 81.05 to 95.05) | 14 |
| socket | 84.6 outside, 60.6 window, 0.3 to the column each side | same |
| bolts | 8 x D6.6, D12 counterbore, on the top slot lines +-15, rows +-75 / +-105 from the column centre | 8, rows +-65 / +-100 |
| volume | 775.2 cm3 | 755.9 cm3 |

Stand-in for comparison: 290 x 130, rim 120 above bar top, 12 bolts, 771.2 / 763.8 cm3.

## Where they sit
On the T bar tops (z 81.05) at the column centres, R 311: a (-269.33, 155.5) az 150, b (269.33, 155.5) az 30, c (0, -311) az 270. Same seat and same link placements as the stand-ins.

## Model changes
- `build_parts/foot_saddle_quinn.py` (freecadcmd, 4 min, sentinel FOOT_SADDLE_Q_OK): reads root `Foot Saddle AB.step`, takes A and C rev 2 by position, mirrors A for B, shapes as exported (BREP, ~250 faces each; record 566 KB, no simplification needed).
- `parts_cache/step8/foot_saddle.FCStd` / `.json`: Part::Feature foot_saddle_a/b/c, shape in the column frame, Placement = column azimuth. Stand-ins moved to `parts_cache/step8/superseded/foot_saddle_standin.*`; `output/step8/foot_saddle.step` regenerated (old in `output/step8/superseded/foot_saddle_standin.step`).
- `output/step8/jig_assembly.FCStd`: the three stand-in links deleted, three new App::Link to the new record at the same placements. `results/step8_assembly_ledger.json` foot_saddle rows rewritten, sha c700baa5 -> 53f50ba5, document Comment updated to match.
- `build_parts/pd_foot_saddle.py` moved to `build_parts/superseded/` (running it would overwrite the record). `frame_t.py` still carries the stand-in `build_saddle`.

## Neighbour check (common volume, min distance)
| saddle | neighbour | common mm3 | min dist |
|---|---|---|---|
| a | t_crossbar | 0 | 0 (seated) |
| a | column_a | 0 | 0.30 |
| b | t_crossbar | 0 | 0 (seated) |
| b | column_b | 0 | 0.30 |
| c | t_stem | 0 | 0 (seated) |
| c | column_c | 0 | 0.30 |
t_joint_0/1, loadcell_box, stand_receiver: bounding boxes apart.

## Consequences outside the model
- Bolts: 8 per saddle, 24 total (was 12 per saddle, 36). M6 x 22 into roll-in T-nuts: plate 14, so engagement unchanged at 22 - 14 - washer; the D12 counterbore takes a plain M6 socket head (D10) and no 18 OD fender washer. Params `base.t_foot_saddle`, `base.t_foot_bolts`, `base.t_foot_bolt_rows` and the release row "12 M6 x 22 each = 36" still describe the stand-in; lane (5) updates them with the release tables.
- `tests/test_step8_parts.py` foot_saddle row checks the stand-in height and module (frame_t); it will fail at the step smoke run until lane (5) repoints it.

## Render
`output/step8/renders/foot_saddle/base_foot_saddles_iso.png` (GUI saveImage, iso, base cut at z 300, saddles orange). Script `research/quinn/cr_scratch/foot_saddle/render.py`.
