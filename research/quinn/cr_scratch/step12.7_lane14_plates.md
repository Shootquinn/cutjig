# 12.7 lane 14: stabilizer ring and drill ring plates, final design (Engineer, 2026-12-13)

## Corrections to the brief
1. The 2D outline fuse in both builders returned more than one face. `Faces[0]` held one lobe only (first build volume 0.49e6 mm3). Both builders now build the union as a fused 1 mm extrusion and take its bottom face (`cage_common.union_face`).
2. The stabilizer ring's socket pad at each link azimuth comes within 6 mm of the next lobe's outer edge (t 100). Two concave corners 6 apart cannot each take an r 10 fillet, so the PartDesign fillet failed. Corners are now rounded in the sketch by 2D offset (close r 10, then open r 10), which fills that notch. There is no fillet feature.
3. The stabilizer bore stays at D200. The V-wheel hole V1 (D7.2 at r 108) sits 4.4 from the bore edge (1.11 D). This is lane 5's DECLARED position. A smaller bore would put the spinning collar (r 97.95, 1.0 above the ring top) over the plate. The hole carries the V-wheel preload only.
4. Mass changes that sit outside the jig2 keys and were not edited:
   - `ring.mass` 3.899 is now 2.385 kg DERIVED.
   - `stabilizer.mass` 3.501 (stale) is now 5.724 kg DERIVED (was 6.121).
   - `w.moving_mass` 44.472 drops by 1.911 kg to 42.561 kg DERIVED.
   - `ring.r_base`, `ring.lobe_r_out` and `ring.lobe_half_width` are superseded by `jig2.plates.drill`. ring.py still reads them, but they no longer drive geometry.

## Stabilizer ring (6061-T6 plate 20)
Frames: column frame (s radial, t tangential, +t counterclockwise from above) at a 150, b 30, c 270. Link frame at 90, 210 and 330.

**Outline**
- Annulus OD 330 / ID 200.
- Per column, one lobe:
  - tongue at s <= 253 over t -60..+30, so both carriage-bracket feet (s 150..253, t -60..30) land in full; the old tongue top was t 22;
  - neck at t >= 40, 10 off the column +t face;
  - nut end r 30 about the screw axis (311, 70);
  - outer edge at t 100, which covers the top-guide stop face.
- Per link azimuth, a socket pad at s 120..178, t +-58 under the printed socket flange (s 125..175, t +-52).
- All corners r 10.
- Envelope 598.7 x 587.1 MEASURED.

**Lightening:** one window per lobe, s 135..245, t 42..82, r 10 corners. Webs: 18 to the outer edge, 12 to the foot edge, 23 at the neck post, 44 to the bore.

**Holes**

| Code | Hole | Size | Qty | Fastener |
|---|---|---|---|---|
| N1 | nut flange recess, from below | D33 x 4 | 3 | RZ028 flange D32 x 4 |
| N2 | nut pass | D17 through | 3 | nut body D16 |
| N3 | nut screws, PCD 24, 45 deg off radial | D2.5, tap M3 through | 12 | M3 x 8 from below |
| B1 | bracket bolts, s 170/200/230, t -40/+10 | D5.5 | 18 | M5 x 55 through both feet |
| V1 | V-wheel spacer, r 108, t +0.75 | D7.2 | 3 | eccentric spacer, M5 x 45 |
| L1 | link socket bolts | D5.8 | 12 | M5 x 25 into inserts |
| R1 | relief holes at inside corners | D20 | 27 | drilled before the jigsaw cut |

**Shop and mass**
- Jigsaw path 3638.9 mm.
- Net 2.120e6 mm3, 5.724 kg (was 6.121).
- **Blank 610 x 600 x 20** (envelope + 5 per side, rounded up to 5 mm).

## Drill ring (6061-T6 plate 12)
**Outline (trefoil)**
- Bore D260, band to r 185.
  - The band covers every link-socket flange: stadium to r 176.3, lugs to r 163.5.
  - It sits at r 185 at the column azimuths (limit 235).
- Lobes at 90, 210 and 330, t +-40 out to s 266. They sit under the support-box pads (s 178.8..262, t +-36).
- Convex corners r 10; concave lobe roots r 20, cut with the jigsaw.
- Envelope 493.4 x 451.0 MEASURED.
- Lightening comes from the trefoil outline; there are no internal windows.

**Holes:**
- S1: D6.6 x 12 at ring.support_box_holes, for M6 x 25. Positions are unchanged, so the top-end interface and TD-01..04 stay valid. The tip moved from s 262 to 266, which raises edge distance from 1.5 D to 2.1 D.
- L1: D5.8 x 12, for M5 x 16.

**Shop and mass**
- Jigsaw path 2436.5 mm.
- 0.883e6 mm3, 2.385 kg (was 3.899).
- **Blank 505 x 465 x 12.**
- Plate z is unchanged (1744.39..1756.39), so the top-end join_dz stays 1832.39.

## FBD ligament check (DERIVED; 6061-T6 plate yield 240 MPa min, ASTM B209)
- **Stabilizer upper web over the window** (18 x 20, Z 1200 mm3). Worst case: the full stall thrust of 287 N goes through this web alone, from the nut axis to the annulus (lever 176). That gives M 50.5 N m and 42 MPa, SF 5.7. In service the neck post and the tongue share this load.
- **Drill lobe root at r 180.6** (80 x 12, Z 1920 mm3). Jam case link.fault_load 402.61 N, lever 110 from the socket to the outer box row: 44.3 N m, 23 MPa, SF 10.
- **Drill band between lobes:** it carries ring closure only, because each box and its link socket share one radial.

## Neighbour check (scratchpad lane14/check14.py; LANE14_CHECK_OK, 367 s): **0 hits**
**Moving group at start (rigid), 38 pairs**
- Stabilizer against:
  - cage brackets up/low, lift nuts, V-wheels, lower link sockets: contact, 0 overlap;
  - outer barrel: gap 23.8;
  - inner barrel: gap 30.15;
  - collar: 1.0 above the ring top (bboxes).
- Drill ring against:
  - top link sockets, 3 support boxes, 12 box bolt heads: contact, 0 overlap;
  - back cap: gap 12.0;
  - PSRU housing: gap 20.0;
  - spider_out: gap 40.9.

**Fixed parts at start, top_stop, park and capture_end, plus a 25 mm sweep from dz -500 to +374.85**
- Columns: stabilizer gap 10.0.
- Upper rails: stabilizer gap 13.0.
- Jackscrews: stabilizer gap 3.5 in the D17 pass.
- Top guides: stabilizer ring top 0.010 under the stop face at top_stop.
- Drill ring:
  - top bars, frame brackets, columns, rails, top guides and jackscrews: no overlap anywhere in the sweep;
  - capture_end gaps: column 96, rail 81, screw 129.

## Shop outputs (output/plates/)
- **Templates** (TechDraw 1:1 page; PDF page sizes MEASURED by pypdf):
  - `stabilizer_ring_template.pdf` / `.svg` / `.dxf` / `.FCStd`, page 642 x 698 mm;
  - `drill_ring_template.pdf` / `.svg` / `.dxf` / `.FCStd`, page 524 x 550 mm.
- **Template content:**
  - cut lines and drill circles;
  - a centre cross on every hole;
  - D20 relief circles (stabilizer);
  - dashed N1 recess from below;
  - hole codes, column or lobe tags and a jig-axis cross;
  - a legend and a 100 mm check bar.
- **DXF** (FreeCAD importDXF) layers: CUT, DRILL, RECESS_BELOW, MARK, TEXT.
- **Release** (release/gen_release.py, regenerated, GEN_RELEASE_OK):
  - bom.md: plate rows and blanks; both plates are "buy" in Bought and in bom_purchased.md;
  - cut_list.md: jigsaw-path rows;
  - drilling_templates.md: member method, template, stock, and the new R1 row;
  - basement_hours.md: drill and jigsaw rows.

## Files changed
- params.yaml: new `jig2.plates` (shop, stabilizer, drill), all DECLARED with a source. No ASSUMED.
- build_parts/pd_stabilizer_ring.py and build_parts/pd_drill_ring.py: rewritten.
- build_parts/cage_common.py: added sharp_corners, rounded_rect, plate_cut_stats, union_face, round_face.
- release/gen_release.py.
- ASSEMBLY.md: the two plate rows.
- Records and STEP: parts_cache/step8/{stabilizer_ring,drill_ring}.json/.FCStd and output/step8/{stabilizer_ring,drill_ring}.step (STEP8_PD_OK, CAGE_RECORD_OK, valid, 1 solid).

## Tests
- `python release/release_check.py`: 0 failures.
- `pytest tests/test_release_check.py tests/test_release_plan.py`: 49 passed.

## Held (Orchestrator)
Held while pd_te_sun_shaft (PID 24548) runs, per the coordinator:
- `STEP8_ASM_REBUILD=1 step8_assemble` (sentinel STEP8_ASM_OK);
- `pytest tests/test_step8_assembly_fcstd.py`;
- the two GUI renders: `LANE14_GUI=render freecad.exe scratchpad/lane14/gui14.py`, writing output/plates/stabilizer_ring_assembly.png and drill_ring_assembly.png, sentinel LANE14_GUI_OK.
