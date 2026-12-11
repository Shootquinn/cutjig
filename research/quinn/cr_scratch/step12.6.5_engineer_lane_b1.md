# Step 12.6.5 lane B1: production features (The Engineer, 2026-12-10), Phase B stage B1

## Corrections to the brief

1. **te_motor_envelope takes no production feature.** It is a proxy, and the manager open section 3 lists none for it. It already carries the 12.6.4 head and tap reliefs. No change and no rebuild.
2. **Pilot bore n23 depth.** In the 12.6.4 script the Ø38.1 pilot Hole used the 14.0 bolt-hole depth. It cut only box-interior air, so the solid was unchanged and matched the reference at build. It is now 7.0 (wall 6 + run-out 1), the same as the reference.
3. **Pad hole counterbore.** None. The M6 heads sit under the ring (z_F -94 to -88), not on the pad. The M6 pockets (10.2 x 5.4) and M5 pockets (8.2 x 4.9) already carry +0.2 over the ISO 4032 s and m (DECLARED keys te_box.nut_pockets, n23_nut_pocket), so no clearance is added.
4. **Small horizontal holes stay round:** pad Ø6.6 (axis z), N23 Ø5.5 and N17 Ø3.4 (axis r). Their bridge width is the hole diameter, at most 6.6, and the printer bridges that. The brief's roof list covers Ø16, Ø38.1 and Ø22 only.
5. **Bed-face chamfer: none.** The bed face (t = -36 side wall) mates no part, so elephant's foot there sets no fit.

## Features per part

| Part | Change | Features (record = probed labels) |
|---|---|---|
| te_support_box | 3 new features, 2 edited | 20 features: Base pad, Side walls, Bulkhead, Motor mount n23, Motor mount n17, N23 nut bosses, Bushing tubes, Stub ribs, Tube bores (+ lead-in countersink at r 218.83), **Bore lead-ins** (Hole from a flipped sketch at r 178.83, depth 1.0, countersink), **Bore roofs** (Pocket, both Ø16 tube bores), Pilot bore n23 (+ lead-in at the motor face, depth 7.0), N23 bolt pattern, N23 nut pockets, Pilot bore n17 (+ lead-in), N17 bolt pattern, **Pilot roofs** (Pocket, both pilots), Coupling windows, Bolt holes, Nut pockets |
| te_stub_shaft | record only | Shaft, Flat, Cross pin hole unchanged. `make_detail`: Ø3 cross hole drilled through pinion hub and stub together at subassembly (C2 route); unhardened ground Ø12 stock; deburr the sawn ends |
| te_motor_envelope | none | — |

**Box geometry added** (lobe frame x = r, y = t; DECLARED from the key proposals; the roof numbers are DERIVED):
- **Lead-ins:** 0.5 x 90 deg countersinks at r 178.83 and 218.83 on both Ø16 bores, and at r 257.83 on both pilots.
- **Roofs:** 45 deg flanks from (t 0.7071 R, z_c ± 0.7071 R) to a flat bridge at t = R over z_c ± 0.4142 R.
  - Tube roofs run r 177.83 to 219.83, through the tube.
  - Pilot roofs run r 250.83 to 258.83.
- **Bridge widths:** Ø16 6.63, Ø38.1 15.78, Ø22 9.11. The corner radius is 1.082 R, which leaves 5.3 of tube wall at the roof corners (DERIVED: 14 − 8.66).

**Reference solid:** `reference()` makes the same cuts, as OCCT cones and extruded roof prisms, so the save() xor check covers the new features.

## Script diff summary

- `build_parts/pd_te_support_box.py`:
  - FEATS: +Bore lead-ins, +Bore roofs, +Pilot roofs.
  - New helpers: `roof_pts`, `csk` (Hole countersink: HoleCutType Countersink, HoleCutDiameter, HoleCutCountersinkAngle; names read from FreeCAD 1.1.4 `_PartDesign.pyd` and PartDesignTests/TestHole.py), `roof_prism`, `lead_cone`.
  - Pilot depth fixed (correction 2); print_orientation text names the bed face.
- `build_parts/te_b1_common.py`: `dims` reads te_box.lead_in, bushing_fit (asserted 0.0) and print_bed_face; `write_record` copies `make_detail`.
- `build_parts/pd_te_stub_shaft.py`: `make_detail` only.

## Free-body rows

| # | Part / feature | Load path | What the print adds | Arm | Fix |
|---|---|---|---|---|---|
| P-B1-1 | te_support_box, Ø16 bore roofs | bushing radial load into the bore | The roof removes bore contact over the top 90 deg (+t), so a +t bushing load (tangential tooth force) bears on the two 45 deg flanks, which still lie in the layers (r-z planes, roof along r) | 0 | none; flanks in the layer plane |
| P-B1-2 | te_support_box, pilot roofs | pilot boss location only (radial locate, no load path: the motor hangs on its 4 screws) | — | 0 | none |

## FreeCAD queue request (stage B3, after params merge 8)

| Job | Part | Command | Expected minutes | Expected GB |
|---|---|---|---|---|
| 1 | te_support_box | `STEP8_PD_REBUILD=1 freecadcmd build_parts/pd_te_support_box.py` (preflight stops on the new features) | 1 (12.6.4 builds: 19 to 22 s) | < 1 |
| 2 | te_stub_shaft | `freecadcmd build_parts/pd_te_stub_shaft.py` (geometry unchanged, record rewrite; preflight matches) | 1 | < 1 |
| 3 | lane overlap check (my parts + pinions + bushings; scratch script) | read-only | 1 | < 1 |

te_motor_envelope, te_bushing and te_jaw_coupling need no job.

## Stage B3 queue run (slot 3, after params merge 8)

| Job | exit | Sentinel | Wall | Peak RSS |
|---|---|---|---|---|
| te_support_box, STEP8_PD_REBUILD=1, first run | 0 | **STEP8_PD_FAIL**: BoreLeadIns Hole direction invariant, "changed solid ... (min None)". `PartBuild.hole` recomputes and checks before the countersink is set, and a Ø16 x 1 Hole inside the Ø16 bore removes nothing. FCStd not written | 7.6 s | 0.17 GB |
| te_stub_shaft | 0 | PREFLIGHT match x 6, STEP8_PD_OK, TE_B1_RECORD_OK (make_detail written) | 3.1 s | 0.10 GB |
| lane check, first run (old box) | 0 | 726 pairs, 0 over 0.01 | 6.6 s | 0.18 GB |
| te_support_box, rerun after the fix (local `csk_hole`: countersink set before the first recompute) | 0 | PREFLIGHT DIVERGED x 3 (the new features; the rebuild flag authorizes), STEP8_PD_OK, TE_B1_RECORD_OK; Body = reference at save | 37.5 s | 0.25 GB |
| lane check, rerun (my parts + 6 pinions) | 0 | 726 pairs, 0 over 0.01 mm3, worst 0.00000 | 8.6 s | 0.19 GB |

- **Box after the rebuild:** 369578.601 mm3 per instance, 387.508 below the 12.6.4 build (lead-ins and roofs), 0.4694 kg; 20 features (MEASURED).
