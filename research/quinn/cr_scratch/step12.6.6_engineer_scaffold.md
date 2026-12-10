# Step 12.6.6 scaffolding (Wave B lane 3): join script and clash harness

The Engineer, 2026-12-10. Written now and dry-run on synthetic parts. The full run happens at wave E2.

## Corrections to the brief

1. Between-pose sampling. The brief says "sampled at 5 mm". The imported sweep (`probe_step8_sweep.sweep`, A3) does something else. It samples coarse at 10 mm (COARSE) over dz -500 to 135.16. Wherever a coarse value is 30 or less (REFINE), it refines at 1 mm over ±10 mm (FINE, WIN). A sample whose box gap is over 40 (PREFILTER) keeps the box gap, which is a lower bound. Constants MEASURED from `tests/probes/probe_step8_sweep.py` lines 33 to 42. The driver runs the sweep as imported.
2. Join height. 1744.39 (drill_ring.json bbox z min, MEASURED) + 88.0 (-`te_join.ring_underside_zF`, DECLARED) = 1832.39 (DERIVED). Sean's N5 is 1832.41 (DECLARED), so the difference is -0.02. The brief's 1832.4 is this value rounded.
3. Load cell and foot. The DN 63 (r) overlaps (5,435 mm3 and 7,690 mm3, DECLARED, Sean gameplan 63 (r)) were between Sean's carrier and Quinn's load cell and foot. Those two are Quinn solids and are not Sean instances. The report names Sean's parts instead:
   - `loadcell_seat_*`, `loadcell_carrier_*`, `loadcell_box` (7 instances)
   - `foot_saddle_*` (3)
   - `anchor_block_*` and `anchor_cover_*` (6; top z 1148.99, MEASURED from the assembly links)
4. Pose dz. Read from Sean's probe of his assembly (`results/probes/step8_assembly.json`): load 125, start 0, capture_end -500, park 130.16, top_stop 135.16 (MEASURED). Cross-checked against his ledger (`results/step8_assembly_ledger.json`) and against `step8col.POSE_DZ` + `step8lib.park_dz` (5.16). All three agree to 1e-6. Any disagreement stops the run.
5. jig_with_topend. `App::LinkGroup` cannot hold objects from another file: FreeCAD 1.1.4 raised "PropertyLinkList does not support external object" (MEASURED). `jig_with_topend.FCStd` therefore holds:
   - one App::Link per link of Sean's assembly (266) and per top-end link, LinkTransform False, each copying the start placement of the link it points at;
   - its own Poses sheet, which moves Sean's moving group (his ledger groups) and the top end together.

   How a link to a link behaves (MEASURED): with LinkTransform False the linked link's placement is ignored and this link's placement applies. With LinkTransform True and identity placement, the link follows Sean's own sheet.
6. Source of Sean's shapes. The 12.6.1 driver read Sean's per-part STEPs. The driver now reads the App::Links of `output/step8/jig_assembly.FCStd` at its saved start pose: 266 links, 0 unresolved, 5 s to open (MEASURED). `read` per instance is the part FCStd, which TE-K4 checks for staleness.
7. Bbox skip. A pair skips the boolean only when its boxes are disjoint, as before. When a skipped pair's box gap is under the floor of its class (G_MIN 10 fixed, `te_join.min_gap_moving` 7.0 ring-borne), the driver now reads the distance exactly. Without this, a box-gap lower bound under the floor would show as a false TE-K2 failure.
8. Top-end instances with no matching Body were skipped silently. They are now listed in `te_missing` and as findings.

## Files written

- `build_parts/te_assemble.py` (new). Under freecadcmd it does the following:
  - Pre-flight runs before any new document (LLM-PLM 5.2.1). An existing assembly that diverges from its ledger stops the run (TE_ASM_DIVERGED) unless `TE_ASM_REBUILD=1`.
  - `topend_assembly.FCStd`: one App::Link per instance, LinkTransform False. A Poses sheet uses Sean's cell layout (B1 pose_index, B2 dz_moving, B4 to B8). Every link carries the expression `Placement.Base.z = Poses.dz_moving + join_dz + source z`.
  - `topend_assembly.step` is exported from that document. The run fails if the STEP is older than the FCStd.
  - `jig_with_topend.FCStd` is built as in correction 5.
  - `assembly_ledger.json` holds per-instance rows (`link_placement_start`, `world_bbox_min_start`, source volume, extents and placement), the join block, poses, sha256, `source_base_z_nonzero`, and `jig_check`: per pose, the ring z min against the z_F -88 plane and the top-end link z.
  - Pure functions `join_numbers(p)` and `pose_table(p)`; the clash driver imports them.
  - Env: TE_ASM_PARTS, TE_ASM_OUT, TE_ASM_LEDGER, TE_ASM_REBUILD, TE_ASM_NO_MAIN.
  - Sentinels: TE_ASM_OK, TE_ASM_MISSING, TE_ASM_DIVERGED, TE_ASM_FAIL.
- `tests/probes/probe_topend_clash.py`. The helpers are unchanged: `sean_sweep_ns`, `bbox`, `box_gap`, `moved`, `pair_rec`, `revolved_envelope`, `access_at`, `between`, `fcstd_shapes`, `step_shapes`, `hole_set`, `lobe_xy`. Changes:
  - New: `SEAN_ASM`, `ASM_DIR` (env TOPEND_ASM_OUT), `pose_table`, `sean_assembly_shapes`, `exact_floor`, `finding_note`, `NAMED`.
  - `missing_inputs` now also checks Sean's assembly.
  - `main()` rewritten. Pose pairs use bboxes cached per pose; between-pose rows run through Sean's sweep; access and proxy rows are kept.
  - New outputs: `findings` (each with `notes`), `named` (load cell group, foot saddle, anchor top with vertical clearance), top-level `notes`, `timing` per pose, `join`.
  - A crash now writes TOPEND_CLASH_FAIL and the traceback to the output JSON.
- Dry-run outputs: `results/topend/dryrun_assembly_ledger.json`, `dryrun_probe_topend.json`, `dryrun_clash.json`. The dry-run FCStd and STEP files went to the scratchpad. No final file names were written.

## Dry run (synthetic cache, scratch)

`parts_cache/topend/` does not exist yet (MEASURED), so the dry run used a synthetic cache. All four parts are PartDesign Bodies at identity Placement, in z_F:

| Part | What it is | rotates |
|---|---|---|
| `te_dry_box` x 3 | support-box envelope: r 178.83 to 257.83, t ±36, z_F -76 to 84.06, on lobes 90, 210 and 330 | false |
| `te_dry_backcap` x 1 | r 118, z_F -128.5 to 0 (the 7.0 basis case) | true |
| `te_dry_plant` x 1 | 10 x 20 x 10 box planted into Sean's `rail_lift_c` at start | false |

Every FreeCAD run, with its exit code and sentinel (freecadcmd returned 0 even when a script raised, as on the LinkGroup probe, so the sentinel is the pass signal):

| Run | Exit | Sentinel | Time |
|---|---|---|---|
| make cache | 0 | DRY_CACHE_OK | |
| te_assemble | 0 | TE_ASM_OK, 5 links, step 5 links, jig_with_topend 266 + 5 links | 6.5 s |
| te_assemble, rerun | 0 | PREFLIGHT match, TE_ASM_OK | |
| probe_topend.py (12.6.1, unchanged; TOPEND_PROBE_OUT set to the dry-run file) | 0 | TOPEND_PROBE_OK | 0.8 s |
| clash run 1 (4 te instances) | 0 | TOPEND_CLASH_OK, 5,320 pairs, 612 between, 12 access | 58.3 s |
| clash run 2 (5 te instances, with the plant) | 0 | TOPEND_CLASH_OK, 6,650 pairs, 765 between, 12 access, 35 findings | 501 s |

Join (MEASURED, dry ledger):
- join_dz 1832.390; the start link placement z is 1832.39.
- Ring underside against the z_F -88 plane: mismatch 0.000000 at all 5 poses.
- Top-end link z against join + dz: worst 0.0 at all 5 poses.
- Ring z min per pose: 1869.39 / 1744.39 / 1244.39 / 1874.55 / 1879.55.

Sweep against Sean's assembly (MEASURED, run 2):
- Sean instances: 266 (153 fixed, 113 ring-borne).
- Pose sweep per pose: 0.86, 1.02, 2.27, 0.88, 0.87 s (load to top_stop), with 12 to 14 exact pairs per pose and 1,330 pairs per pose.
- Sean load 10.2 s; access 36.4 s.
- Between-pose sweep: 445.5 s, almost all of it on the planted overlap (`rail_lift_c`: 1,201 measured samples). Run 1 without the plant took 5.5 s for 612 rows.
- Plant detected:
  - `rail_lift_c`: 1,100.0 mm3 at start, 1,081.5 at capture_end.
  - `tower_c`: 900.0 at start.
  - `column_c`: 51.6 at capture_end.
  - Between poses: `tower_c` 1,999.8 at dz -240, `top_guide_c` 755.9 at dz 50, `head_topguide_c_2` 471.2 at dz 90.
- Basis case: back cap to `link_socket_210_top` and `_330_top` reads 6.999999999999968 against the 7.0 floor. That is a finding on float noise; see P2.
- Box-on-lobe contact: `te_dry_box_0` to `_2` against `drill_ring` reads least 0.000, common 0, at all poses. Each finding note marks it as a face contact; see P1.
- Named Sean parts (MEASURED, synthetic top end):

  | Group | Top z | Vertical clearance | Least gap (poses and between) | Common |
  |---|---|---|---|---|
  | Load cell group | 1141.99 | 61.9 | 76.054 | 0 |
  | Foot saddle | 201.05 | 1002.84 | | 0 |
  | Anchor block and cover | 1148.99 | 54.9 | 60.236 | 0 |

  Vertical clearance is measured from the top end's lowest z over the travel, 1203.89 at capture_end (DERIVED, = 1832.39 - 128.5 - 500). These numbers move with the real back cap.
- Box-bolt access, start pose (12 rows, 4 holes x 3 lobes, synthetic boxes only):

  | Holes | Head clear | Key sector | Arm |
  |---|---|---|---|
  | r 238 | 63.0 | 247 deg | 150 |
  | r 252 | 77.0 | 287 deg | 150 |

  Limits: head clear 25, key sector 60 deg, arm 150 (ASSUMED, `access.*`).

Checks from `tests/test_topend.py` run on the dry-run JSON (MEASURED):
- TE-A1 to TE-A5: PASS.
- TE-K1: PASS.
- TE-K4: PASS (Sean sha 6515b67eef865e3ea0fa4d756389e5de3b048c63).
- TE-K2: 33 errors (10 floor noise, 15 box-on-ring contact, 8 plant).
- TE-K3: 11 errors (10 plant, 1 floor noise on `head_topguide_c_0` at 10 - 5.7e-14).
- TE-K5: 2 errors (no n23 or n17 envelope in the synthetic cache).

`python -m pytest tests/test_topend.py -m s6` on the repo inputs: 17 TE tests red on MISSING (12.6.6 inputs absent) and 17 controls green, including the TE-K2, K3 and K5 shape controls built through the edited module (MEASURED, 39.5 s).

Time projection for the E2 run (DERIVED from the dry rates):
- Instance count: about 200 top-end instances (74 balls plus about 120 others; ASSUMED until the 12.6.4 records exist).
- Pose sweep: about 0.17 s per te instance per pose, so about 35 s per pose plus the exact booleans near the ring.
- Between-pose sweep: 200 x 153 rows at the run-1 rate is about 4.6 min, plus about 7 min for each top-end part that overlaps a fixed Sean part.
- Access: grows with the solids near each head.

## s6 tests

Will pass from this code once the parts exist and `probe_topend.py` has rerun after `te_assemble.py`:
- TE-A1, TE-A3, TE-A4, TE-A5, TE-K1, TE-K4: green on the dry run.
- TE-A2: green when every part Body has base z 0 in z_F. The ledger lists any Body that does not (`source_base_z_nonzero`).
- TE-K5: green when:
  - the `te_motor_envelope` record gives each instance `kind` (n23 / n17) and `axis` (contract for Wave B lane 1);
  - the NEMA 23 lead box is a second solid;
  - access meets 25 / 60 / 150 with the real boxes and heads in place.

Not fed by this code:
- TE-M1 to TE-M7 come from `probe_topend.py` (12.6.1) reading the part shapes and record fields `tooth_band_z`, `meshes_with` (22 pairs) and `seat_on`. They pass or fail on the 12.6.4 and 12.6.5 parts lanes.

Cannot pass as written:
- TE-K2 fails for every top-end part that bolts to the drill ring: the 3 `te_support_box` instances on the lobes, and the `te_fastener_heads` box-bolt heads under the lobe. These read least 0 against a ring-borne Sean part, and the 7.0 floor admits no mount contact. It also fails on any pair that sits exactly at a floor (float noise, as in the 7.0 basis case).
- TE-K3 fails only on a pair exactly at G_MIN.

## Test proposals to the Software Engineer

- **P1 TE-K2 mount contacts.**
  - Allow common ≤ 0.01 and least ≥ 0 for a top-end instance against the ring-borne Sean instance it bolts to. Name the pairs by a record field `mounts_on: [sean ids]`, or by a params key `te_join.mounts`. Every other ring-borne pair keeps `te_join.min_gap_moving`.
  - Controls: a box-on-ring pair at 0 passes; the same box 6.9 from `link_socket` fires; a mount pair with common 1 mm3 fires; `mounts_on` naming `tower` (a fixed part) fires.
- **P2 TE-K2 and TE-K3 floor compare.** Compare as `least < floor - 1e-6`.
  - Evidence (MEASURED): the 7.0 basis case reads 6.999999999999968; `head_topguide_c_0` reads 10 - 5.7e-14.
  - Control: 6.9 still fires.
- **P3 TE-A2 join base.** Read base z as the link z minus its ledger `source_placement` z, or add Body base z = 0 to the TE-B3 record check. As written, TE-A2 reads the first link only (`join.base_z_start = zs[0]`).
- **P4 TE-K1 envelope axis.** `revolved_envelope` revolves about z_F only. That is right for the bevels, flange, sun shaft and the orbiting planets and balls. The pinions, stub shafts and couplings spin on radial axes. Revolving one of those about z_F makes a full annulus (r 137.72 to 177.33 for a pinion, DERIVED, LR6), which can raise false findings.
  - Proposal: a record field `rotates_axis` ([point, dir]); the envelope is revolved about it, and `rotates` means a spin about z_F unless `rotates_axis` says otherwise. The driver and helper change follows the amendment.

Excluded per M8: drilling loads, stiffness, iris torque past the spider face, socket tilt and barrel clearance, qualification tests.

## Addendum: amendments 12.6.4 P1, P2, P4 applied to the driver (2026-12-10)

`tests/probes/probe_topend_clash.py`. The tested helpers are unchanged. New: `Z_AXIS`, `FLOOR_TOL` 1e-6, `spin_axis`, `revolved_envelope_about`.

- **P4 rotation axis.** The spin axis is the instance `rotates_axis`, else the record `rotates_axis`, else the z_F axis. The shape is moved rigidly so the axis lies on z, run through `revolved_envelope`, and moved back. `envelope_axis` is written per te instance (None when not rotating).
  - Dry run: `te_dry_pinion` is a cylinder r 20 x 40, `rotates_axis` [[0, 0, -32], [1, 0, 0]]. Its envelope bbox is x 140 to 180, y ±20, z 1780.39 to 1820.39 (MEASURED). Revolved about z_F it would reach r 180 all round.
  - Residual: TE-K1 compares the record-level axis only. A part whose instances sit at three azimuths (pinions x 3, stub shafts x 6, couplings x 6) needs an instance-level `rotates_axis`; the driver reads one, the test does not. Today's lane records set those parts `rotates: false`, so they are swept as built. Nothing hangs on this at E2 unless a lane sets them rotating.
- **P1 mount contact.** `mounts_on` (instance, else record) gives a ring-borne pair floor 0 and common ≤ 0.01. `mounts_on` naming a fixed Sean part is a finding (kind `mount`). `te_mounts_on` is written per te instance.
- **P2.** Findings use `least < floor - 1e-6` at the poses and between poses.
- **P3** sits in `probe_topend.py` (Software Engineer). `te_assemble.py` needs no change: the dry probe reads `base_z_start` 1832.39.

Rerun with the new dry cache:
- Parts: `te_dry_box` x 3 with `mounts_on: ["drill_ring"]`, `te_dry_backcap`, and `te_dry_pinion` with a radial axis. The overlap plant from the first rerun is left out; its detection is recorded above.
- FreeCAD runs: cache EXIT 0 DRY_CACHE_OK; te_assemble EXIT 0 TE_ASM_OK, join_dz 1832.390, 266 + 5 links; probe_topend EXIT 0 TOPEND_PROBE_OK; clash EXIT 0 TOPEND_CLASH_OK, 6,650 pairs, 765 between, 12 access, 0 findings.
- Clash time: 41.0 s in all. Per pose 0.53, 0.44, 0.59, 0.38, 0.37 s; between poses 4.15 s (MEASURED).
- Amended `test_topend.py` checks on the dry-run files: TE-A1 to A5 PASS; TE-K1, K2, K3, K4 PASS; TE-K5 2 errors (no n23 or n17 motor envelope in the synthetic cache).

`python -m pytest tests/test_topend.py -q -m s6 -k "A or K"`: 17 passed (controls), 17 failed. Every failure is MISSING `output/topend/topend_assembly.FCStd` or `results/topend/clash.json` (MEASURED). The tests read fixed paths, so they cannot be pointed at the dry-run files. The `-k "A or K"` filter also selects TE-M1 to M7, because "A" matches inside their names.
