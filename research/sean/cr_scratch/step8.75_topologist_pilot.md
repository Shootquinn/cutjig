Corrections to the brief

| # | Brief | Reading | Tag |
|---|---|---|---|
| 1 | "Review the COPY, which has the current-collar holder" | The copied holder.FCStd carries CollarRing od_d 152.4 and id_d 110.0. D-1 (181.3176) is not in the copy. The copied holder.step agrees with the copied FCStd (xor 3.6e-7), so the copy pair is self-consistent at 152.4 | MEASURED |
| 2 | "Pad, Pocket, Hole, Revolution" | All four types occur in the 10 instances (Revolution: washer, holder, jackscrew x3; Pad: descent_pad x3, holder x2, t_stem, t_crossbar; Pocket: washer, holder x2; Hole: descent_pad x3, holder). No Chamfer, Fillet or Boolean | MEASURED |
| 3 | "Hole ... pocket cuts into material" | Pocket and Hole cut toward -sketch normal; the cut volume lies on the effective-direction side of the sketch plane in all 10 instances (table 3) | MEASURED |
| 4 | "Sketch ... AttachmentSupport = an Origin plane" | True for all 10. FreeCAD stores the jackscrew Revolution axis as `Axis`, not `Axis0` (digit dropped on save) | MEASURED |
| 5 | Engineer: "412 Coincident joints ... degrees of freedom remain" | `Sketch.DoF` after `solve()` = 868 for the t_stem section (412 geometry, 412 Coincident, 0 named constraints). The value reads 0 before `solve()` | MEASURED |

PATTERN SIGNED WITH FIXES (5)

Probe, copy and logs: D:/Unleashed Robotics/_scratch/cutjig/m875_w3_pilot_topologist/ (in/ = copies; probes/probe_topology.py; probes/fp9_sketch_test.py; out/<part>.topo.json; logs/). Command per part (freecadcmd, one process each; t_stem and t_crossbar take 35 s without mutation, 210 s with):

```
export TMP="D:/Unleashed Robotics/_scratch/cutjig/tmp" TEMP="$TMP" PYTHONDONTWRITEBYTECODE=1
PROBE_PART=<part> PROBE_MUTATE=0|1 "D:/Program Files (x86)/bin/freecadcmd.exe" probes/probe_topology.py     # sentinel TOPO_PROBE_OK
"D:/Unleashed Robotics/_scratch/cutjig/venv/Scripts/python.exe" -m pytest -q probes/fp9_sketch_test.py        # 30 passed
```
PROBE_MUTATE=1 flips `Reversed` per feature and edits in memory (never saved).

Findings

1. [FIX] FP-9 (symmetric difference) is the strong parity row; the current FP-5/FP-6 and `common.preflight_check` cannot see orientation or position faults. Ratios |STEP xor FCStd| / |STEP| (volumes by common/cut in the jig frame), all 10 instances (MEASURED):

| Instance | ratio | note |
|---|---|---|
| washer | 0.0 | |
| descent_pad a, b, c | 0.0, 0.0, 0.0 | |
| t_stem, t_crossbar | 0.0, 0.0 | |
| jackscrew a, b, c | 0.0, 0.0, 0.0 | |
| holder | 3.60e-7 | FCStd minus STEP 0.583 mm3, STEP minus FCStd 0.0: the four D6.6 counterbores (cylinder 124.61 vs 124.41 mm2) and four D5 bores (188.34 vs 188.50 mm2) end 0.01 mm shallower in the FCStd |

   Sensitivity (in-memory edits on the same files, MEASURED): the faults below pass volume 0.1 % + bbox extents 0.1 % (the three tests in common.py lines 173-185, replicated in the probe as `preflight_like`) and FP-5/FP-6 volume, and are caught by xor:

| Edit | dV / V | preflight-like | xor ratio |
|---|---|---|---|
| t_stem Pad `Reversed` (bar on the wrong side of the section plane) | 2.4e-15 | pass | 2.00 |
| t_crossbar Pad `Reversed` | -2.0e-15 | pass | 2.00 |
| descent_pad_c Body rotated 180 deg about z | -9e-13 mm3 | pass | 2.00 |
| jackscrew_a Body rotated 180 deg about z | -1.5e-11 mm3 | pass | 2.00 |
| holder IndexNotch `Reversed` | 8.8e-5 | pass | 8.8e-5 |
| holder ColletKeyNotch `Reversed` | -5.2e-5 | pass | 6.1e-4 |
| holder one of four insert-hole circles deleted (-440.9 mm3 against a 1618.4 mm3 volume tolerance) | 2.7e-4 | pass | 2.7e-4 |

   Exact change: add row FP-9, per instance, `xor_ratio <= 1e-5` (DECLARED proposal: 28x above the holder's 3.6e-7, 8.8x below the smallest fault above), data from `out/<part>.topo.json` field `instances.<id>.xor.ratio`; a missing STEP instance fails the row. The probe takes the STEP instance by Label (all 10 labels equal the JSON ids). FP-5/FP-6 stay as the cheap gate.

2. [FIX] `common.preflight_check` (common.py 142-191) compares volume, bbox extents (lengths only, no position) and feature names; it cannot detect the faults in finding 1, and its feature test accepts `h.startswith(want)`. Exact change: in `PartBuild.preflight` additionally compute `ref.common(fc).Volume`, `ref.cut(fc)`, `fc.cut(ref)` and diverge when `(cut1 + cut2) / ref.Volume > 1e-5`; drop `startswith`. The XOR needs the Body shape baked to the jig frame (`c = sh.copy(); m = sh.Placement.toMatrix(); c.Placement = App.Placement(); c.transformShape(m)`).

3. [FIX] Wrong-sign state is representable: `PartBuild.pad` and `pocket` accept `reverse` (step8pd.py, default False, unused in the pilot), and nothing asserts the sign. Tested sensitivity: a Reversed Pad on a symmetric-volume part leaves volume unchanged (t_stem, t_crossbar above). Invariant: for a feature f with sketch global normal n and origin o, effective direction d = +n (Pad) or -n (Pocket, Hole); the changed solid D = f.Shape xor-side (Pad: f minus base; Pocket, Hole: base minus f; first Pad: f itself) satisfies `min over vertices of D of (v - o) . d >= 0` and sign(dV) = +1 (Pad) or -1 (Pocket, Hole). Exact change: delete the `reverse` argument; set Reversed = False and Midplane = False in `_feat`; run the two inequalities in `_done` and raise before save. Test for the other 28 designs: probe field `features[].Reversed`, `Midplane`, `half_space_ok` (fp9_sketch_test.py `test_fp11_feature_sign`). Per-feature table, all instances (MEASURED; sketch normal global / origin z / Reversed / Midplane / dV / extent of the changed solid along d):

| Feature | normal | origin z | Rev | Mid | dV mm3 | extent along d |
|---|---|---|---|---|---|---|
| washer Ring (Revolution, V_Axis, profile r -86.06..-82.86 one side) | (0,-1,0) | 0 | F | F | first | n/a (360 deg) |
| washer TabNotch Pocket | (0,0,1) | 296.439 | F | F | -15.46 | 1.0 to 2.3 |
| descent_pad a/b/c Pad | (0,0,1) | 1232.39 | F | F | +7199.99 | 0 to 12.0 |
| descent_pad a/b/c BoltHoles (Hole, ThroughAll) | (0,0,1) | 1244.39 | F | F | -1611.76 | 0 to 12.0 |
| holder Tube (Revolution, V_Axis) | (0,-1,0) | 0 | F | F | first | n/a |
| holder Key Pad | (0,0,1) | 118.139 | F | F | +1418.82 | 0 to 40.0 |
| holder Collar Pad | (0,0,1) | 302.889 | F | F | +52428.91 | 0 to 6.0 |
| holder IndexNotch Pocket | (0,0,1) | 295.139 | F | F | -143.17 | 1.0 to 9.0 |
| holder ColletKeyNotch Pocket | (0,0,1) | 126.139 | F | F | -450.51 | 0 to 8.0 |
| holder InsertHoles Hole (depth 18) | (0,0,1) | 308.889 | F | F | -1763.56 | 0 to 18.0 |
| jackscrew a/b/c Screw (Revolution, axis `Axis` at the pitch radius, profile one side: -5857 to 0) | a (0.5,0.866,0), b (0.5,-0.866,0), c (-1,0,0) | 0 | F | F | first | n/a |
| t_stem Bar Pad (L 644, sketch flipped, normal +y) | (0,1,0) | y -518.5 | F | F | first | along +y |
| t_crossbar Bar Pad (L 952) | (1,0,0) | x -476.0 | F | F | first | along +x |

   Every pocket and hole cuts into material (dV < 0, changed solid on the cut side); every pad grows away from its support plane. Flipping `Reversed` is observable on every Pad, Pocket and Hole of the six parts (xor 8.8e-5 to 2.14), unobservable on Revolution (360 deg; xor 0.0 on washer Ring, holder Tube, jackscrew Screw).

4. [FIX] Topology and orientation, all 10 instances, FCStd and STEP (MEASURED): `isValid` True, 1 solid, 1 shell, `isClosed` True, signed volume positive and equal to Volume (washer 2192.124, pad 5588.224, holder 1618371.952, jackscrew 123138.745, t_stem 589831.286, t_crossbar 871924.510 mm3); tessellated signed volume within 0.2 % (curved-surface chord error). Outward-normal test (`normalAt` at the point of the face farthest from its wires, p + 0.01 n outside and p - 0.01 n inside): washer 5 of 7 faces tested (2 without a sample point), pads 12/12, holder 39/40, jackscrew 9/9, t_stem 402/402, t_crossbar 402/402; 0 faces with a wrong normal. The three named samples (largest plane, largest curved, smallest) are in `orientation_fcstd.three_samples`. Chirality: the primitive-to-FCStd transform is T = identity (det +1, xor 0.0 under T); the mirror candidates give washer 0.0141, holder 0.0025, pads 1.65 to 2.0 (both chiral, so a mirror error is representable and caught by FP-9); the jackscrews are bodies of revolution (mirror xor 0.0, achiral, a mirror error cannot exist). descent_pad_b equals the jig-YZ mirror of a (xor 0.0) and differs from a rotated copy of a (rot -120: 2.0); c equals a rotated +120 (0.0) and differs from the mirror of a (2.0). Column-frame centroid t: a +90.964, b -90.964, c +90.964 against SIDE_ARM (+1, -1, +1); the descent_arm primitives sit at t +80.9, -80.9, +78.0, the same sides. Exact change: add `faces_normal_wrong == 0`, `isClosed`, signed volume > 0 as FP-10 (30 rows in the sketch, 30 passed).

5. [FIX] Preflight reference. A params change and an FCStd edit can cancel: washer FCStd edit `p0_r`, `p3_r` (ri) -0.01 mm adds 6.7676 mm3; params edit `washer.notch_width` 6.0 to 3.3971 removes the notch volume 6.7676 mm3 from the reference; net difference 0.0 mm3 (limit 2.192 mm3), extents unchanged; preflight passes and the script rewrites the FCStd from params, discarding the ri edit with no report (DERIVED; ri edit alone is 3.1x the tolerance and diverges). Tolerance slack alone hides edits up to 0.1 % of volume (holder 1618 mm3, t_stem 590 mm3). Exact change, one line in `PartBuild.save`: `b.addProperty("App::PropertyString", "ParamsSha256", "Build").ParamsSha256 = hashlib.sha256(json.dumps(slice_read, sort_keys=True).encode()).hexdigest()`, where `slice_read` = `{key: G(p, key)}` recorded by a wrapper around `L.G` during the build; also store `RefVolume` and `RefCog`. Preflight then reports three causes: FCStd vs stored Ref (FCStd edit), stored Ref vs rebuilt reference (params change), both (cancel case, now refused).

6. [NOTE] Topology census, FCStd vs STEP (MEASURED). Faces/edges/vertices equal for washer 7/17/12, descent_pad 12/24/16, jackscrew 9/12/8, holder 40/82/55 (seam edge uses 1, 4, 4, 14, equal on both sides). t_stem and t_crossbar: FCStd 402/1224/824, STEP 414/1236/824; the 12 extra STEP faces are split cylinders (areas 1036.88 x8, 1626.64 x8, 542.21 x8 in the STEP merge to 2073.76 x4, 2168.86 x8 in the FCStd; 1036.88 + 1036.88 = 2073.76; 1626.64 + 542.21 = 2168.85), cause `Refine = True` on the Pad. Holder: 8 cylinders differ by the 0.01 mm of finding 1. Parity rows that compare face counts to the STEP need a +-12 allowance for the bars.

7. [NOTE] Face-index dependence (LLM-PLM 5.2.3). Link sub-names across all 10 instances (MEASURED): every `AttachmentSupport` is an Origin plane with empty sub-name; Revolution `ReferenceAxis` carries `V_Axis` (washer, holder; fixed name) or `Axis` (jackscrew; the stored name lost its ordinal, so the construction line is selected by position and moves if a construction line is inserted before it). No Hole, Pad or Pocket selects a face or edge; no Fillet or Chamfer exists. The tree survives any topological change of its own geometry; the only index-bound items are the jackscrew `Axis` link and the 412 Coincident constraints of the section sketches, which address geometry indices and are regenerated by `from_face`. Rule for the other 28: a Fillet or Chamfer is declared last in the tree by its edge selection from a sketch-derived named set, never by `Edge<n>` of a recomputed solid; probe `features[].links[].subs` lists them (empty here).

8. [NOTE] Section sketches are not editable by a person: DoF 868 after `solve()` (finding row 5 of the corrections), 0 named constraints. Edits to the 30-6060 section reach the Pad but remain unconstrained; preflight does catch a volume change but not a vertex slid within the area tolerance (xor catches it at 1e-5). Dimensioning is the pending item the Engineer already lists.

9. [NOTE] Probe sketches' first-feature rows for t_stem and t_crossbar `features[]` in `out/t_stem.topo.json` come from an earlier probe revision (DoF field reads the stale 0); the `_o` files and the q-script measurement carry the current census. The xor, orientation and flip numbers are identical in both.
