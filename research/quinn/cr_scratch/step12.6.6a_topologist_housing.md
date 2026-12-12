# te_psru_housing face sign (12.6.6a REMAINING step 2)

The Topologist, 2026-12-11. Source: `parts_cache/topend/te_psru_housing.FCStd` (Body te_psru_housing, Tip "anti-rotation threads"), read by freecadcmd 1.1.4. Scripts and raw output: `research/quinn/cr_scratch/step12.6.6a_topologist/` (housing_faces.py, housing_faces.json, thread_wall.py, thread_wall.json, run.log; sentinels TOPO_HOUSING_SCRIPT_OK, THREAD_WALL). Booleans run only against primitive cylinders and annuli; no self-boolean of the toothed body, no clash sweep. Wall time 194 s.

## 1. Construction claim (builder `build_parts/pd_te_psru_housing.py`)

| Construction | Builder | Result |
|---|---|---|
| Blank profile | 14-point polygon, `fillet_wire_xy(pts, [0]*14)`: all radii 0, no arcs or tangents | straight-segment polygon |
| Revolve | 360 deg about z_F, seam 0.0 (te_psru.seam_theta) | no offset |
| Tooth cuts | `teethTool` shapes copied from te_ring_out.FCStd and te_ring_in.FCStd, no transform | cutter max diff 0.0 (build log, DECLARED by the builder's check) |
| Anti-rotation threads | existing `radial_threads` / `thread_pair` C0 helpers (same as te_backcap, te_drill_flange, te_spider_out) at z -64.9, theta 0 + 60n | measured in section 4 |
| Placement | Body identity | MEASURED `Placement [Pos=(0,0,0), YPR=(0,0,0)]` |

The claim holds: no new arc, tangent, offset or placement construction. The only placed features are the 6 thread tools, built by the existing helper and checked in section 4.

## 2. Topology and orientation

| Check | Value | Tag |
|---|---|---|
| isValid / isClosed | True / True | MEASURED |
| Shells / Solids | 1 / 1, shell closed | MEASURED |
| Faces / edges | 4862 (4832 BSpline, 19 plane, 11 cylinder) / 11082 | MEASURED |
| Volume | +465716.513 mm3 = record and TE_B2_RECORD | MEASURED |
| Solid orientation | Forward | MEASURED |
| Centre of mass | (0.0, 1e-5, -75.104) | MEASURED |
| Face normals | 70 faces sampled (19 plane, 11 cylinder, 40 random BSpline), 57 gave an interior sample point: 57 of 57 have the +0.05 mm point outside the material and the -0.05 mm point inside. 13 trimmed BSpline faces gave no interior point on 4 tries and were not tested | MEASURED |
| Optimal bbox | x, y +-110.000, z -116.5 to -40.2 | MEASURED |
| Record bbox | x +-111.062, zmax -39.2 | the loose OCC BoundBox (BSpline poles of the thread grooves at theta 0/180 and the tooth faces); the optimal box and vertex r max 110.000 put all material inside r 110, z -116.5 to -40.2 |

## 3. Tooth bands, axis, ring wall

| Check | Housing | Ring part (te_ring_out / te_ring_in) | Tag |
|---|---|---|---|
| Output tooth faces | 2404 faces, tip r 97.497, root r 102.000, bounded by planes z -88.3 and -72.3 (annulus r 97.497 to 103) | 2404 faces, same r and z extents | MEASURED |
| Input tooth faces | 2404 faces, tip r 97.497, root r 102.000, bounded by planes z -56.2 and -40.2 | 2404 faces, same | MEASURED |
| Band z vs params | -88.3 to -72.3 and -56.2 to -40.2 = te_psru.ring_out_z, ring_in_z | DECLARED params, MEASURED faces |
| Axis | area-weighted tooth-face xy centroid (5e-12, 3e-13) both bands; all z-cylinders centred on the z axis | = ring records rotates axis (0,0,0)-(0,0,1) | MEASURED |
| Band volume and centre of mass vs ring (R-6A-1) | 30888.539 both, dv 2e-11 / 1.4e-9, dcom < 3e-8 mm | 30888.539 | build log |
| Wall r 103 to 110 over each band +-1 mm | out 84314.0636 = analytic 84314.0636; in 79629.949 = analytic | cutters remove nothing outside r 103 | MEASURED (common with a primitive annulus) |
| Blank residue r 90 | none: min radius at the band end planes is the tooth tip r 97.497 | | MEASURED |
| Inner z-cylinders | r 103: -116.5 to -88.3, -72.3 to -71.0, -58.2 to -56.2; r 97 thickening -71.0 to -58.2; OD r 110 -116.5 to -40.2 | = profile_rz | MEASURED |

## 4. Anti-rotation threads (6 x C0 M6)

| Check | Value | Tag |
|---|---|---|
| Core cylinders | 6 faces, radius 2.46662 (te_c0 rmin), axes horizontal, axis lines through the z axis at z -64.900 | MEASURED |
| Azimuths | 0, 60, 120, 180, 240, 300 deg | MEASURED |
| Radial span | core r 98.0 to 110.0 (OD); blind bottom plane at r 98.000 at all 6 | MEASURED |
| Groove run-in | groove reaches r 97.537; wall to the r 97 thickening bore 0.537 mm (core bottom wall 1.0 mm). Closed, no breakthrough | MEASURED |
| Screw tip | ISO 7380 M6 x 16 from the back cap bearing face r 114.2: tip r 98.2, 0.2 mm short of the hole bottom r 98.0; engagement r 110 to 98.2 = 11.8 mm | DERIVED |

## 5. Back cap mating faces (te_backcap.FCStd)

| Interface | Housing face | Back cap face | Result | Tag |
|---|---|---|---|---|
| Radial | OD cylinder r 110.000, z -116.5 to -40.2 | bore cylinder r 110.000, z -116.5 to 0.0, coaxial | coincident surfaces, line-to-line (te_psru.ring_od "line-to-line in the cup D220 bore") | MEASURED / DECLARED |
| Axial seat | bottom plane z -116.5, annulus r 103 to 110 (4684.11 mm2) | floor plane z -116.5, annulus r 82 to 110 | coplanar face contact | MEASURED |
| Overlap | | back cap common cylinder r 110, z -116.5 to -40.2 (housing envelope, which holds all housing material per section 2) | 0.000000 mm3 | MEASURED |
| Distance | housing to back cap | | 0.000000 | MEASURED |
| Screw holes | 6 thread cores, z -64.9, theta 0 + 60n | 6 x D6.6 r 110 to 114.2 and D11.5 counterbore r 114.2 to 118, bearing plane r 114.2, same z and theta, axes through the z axis | coaxial | MEASURED |

The te6a_local "backcap gap 0.0 seated" is face contact (coincident r 110 cylinders and z -116.5 planes) with 0 overlap volume.

## 6. Observation (no sign impact)

The thread groove run-in leaves 0.537 mm of CF-PC between the groove tip and the r 97 bore at each of the 6 holes (section 4). The solid is closed there and the screw stops at r 98.2, so the groove below r 98 carries no load. If the Engineer wants a thicker floor on the print: start the groove tool at the core bottom r 98, or move the thickening bore to r 96.5 (planet tips r 97.5 per the install record; check before moving).

## Verdict

**SIGN.**
- One closed valid solid, 1 shell, Forward, volume +465716.513 = record; sampled normals 57 of 57 outward.
- Both tooth bands are the ring parts' tooth faces (count, tip r 97.497, root r 102.000, z bounds) at te_psru.ring_out_z and ring_in_z on the z axis; band walls r 103 to 110 are full.
- 6 C0 M6 cores radial at z -64.9, theta 0 + 60n, r 98 to 110, coaxial with the back cap D6.6 / D11.5 holes.
- Back cap seat is face contact (r 110 cylinder, z -116.5 plane), overlap 0.0.
- Builder adds no arc, tangent, offset or placement construction; the record bbox x 111.062 / z -39.2 is the loose OCC box (optimal box r 110, z -40.2).
