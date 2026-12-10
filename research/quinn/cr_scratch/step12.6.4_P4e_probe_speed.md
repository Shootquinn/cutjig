# Step 12.6.4 P4e: probe_topend.py speed and stage log (prepared, not applied)

The Software Engineer, 2026-12-10. Read from `tests/probes/probe_topend.py` as it stands with P4d, and from the records in `parts_cache/topend` (35 records, 237 instances, 19 gear instances). FreeCAD was not run.

## Where the run is

The probe prints nothing between its start and the final sentinel. FreeCAD prints each document load, and the part loop runs `count_teeth` while each part's document is open. A log that stops after the last load (`te_thrust_washer`, alphabetical) therefore puts the run in `internal_sweep`, the first stage after the loop.

## Slow stages (from the code and the record bboxes)

| Stage | Line (P4d) | Work | Count | Why slow |
|---|---|---|---|---|
| internal_sweep, gear pairs | 66 to 82 | `clip_common(gear, other, 1)`: `gear.common(box)`, then `other.common(piece)` | 331 of 700 bbox-overlap pairs involve a gear. Of those, 148 are race balls against the two 96T bevels (74 + 74); 12 are drill flange to fastener heads; 12 are sun to thrust washers; the planets, rings and sun account for most of the rest | Each P4d clip is still a boolean on the whole gear (`big.common(box)`). OCC classifies every face of the 96T bevel or helical gear, whatever the box size. 331 full-gear booleans |
| internal_sweep, touch-only pairs | same | full common on pairs whose bboxes only touch | 32 | common is 0 by construction; cheap individually |
| count_teeth | 142 | full gear common with a 0.2 shell over the band | 20 shells on 19 instances (sun 2) | one full-gear boolean each; a shell cannot be clipped without splitting teeth (the count would change) |
| tooth_surface (B15 samples) | 343 | `distToShape(Vertex)` on the full gear per point | 1464 points: 336 on each 96T bevel, 96 on each of 6 pinions, 18 on each PSRU member | point-to-solid distance on a 96T bevel scans all faces |
| race to_flank | 381 | `distToShape(ball)` on the full drill flange and iris bevel | 74 balls x 2 = 148 | as above; P4b showed this call can also return a false 0 |
| gear_pairs | 352 | P4d clip_common (3) + flank_gap (3) | 22 pairs, 2 full-gear clips each = 44 | full-gear clip per call |
| everything else | | bbox, face loops, centre of mass, `axis_xy`, `hex_faces` | | linear in faces, no booleans |

## Prefilters that cannot change a result

1. **Touch-only bbox pairs** (`internal_sweep`): the common of two solids lies inside the intersection of their bboxes, so an intersection of zero volume gives common 0. The pair is not booleaned; `pairs` still counts it.
2. **GearTree** (one per gear instance, built once, cached). The gear is halved along its longest bbox side, at a split plane `SPLIT_OFF` 0.123457 past the midpoint so no drawn face lies on it, down to leaves of edge `LEAF` 60. The leaf boxes partition space:
   - **Common:** `common(gear, other)` = sum of `other.common(leaf)` over the leaves whose box overlaps other's bbox. This is exact, because the leaf boxes partition space.
   - **Distance:** `dist(other)` = least `other.distToShape(leaf)` over the leaves within `grow` of other's bbox, taken nearest first and pruned when a leaf's box gap is not below the best so far.
     - For a shape outside the gear, every leaf point is a gear point, so each leaf distance is at least the true distance. The leaf minimum equals the true distance when the true nearest point lies in a chosen leaf, which holds when the result is under `grow`.
     - When the result is `grow` or more, or no leaf is chosen, the full call runs.
   - **Cost:** each halving level is about one full-gear boolean in total, because the pieces shrink as they multiply. A 96T bevel takes 6 levels.
   - **Comparison with P4d:** the 148 ball-against-bevel pairs, the 148 race distances and the 672 bevel B15 points then work on leaves of about 43 x 43 x 25. P4d ran 148 full-gear clips for the balls alone.
   - **Where it is used:** internal_sweep gear pairs (common), race to_flank (distance, grow 5) and tooth_surface (distance, grow 2).
3. **flank_gap correction**: a clipped distance of `margin` or more can come from a clip face, so the full call runs then. P4b returned the clipped value; TE-M3 still fired on such a gap because 3 > backlash + 0.05, so no result changed.
4. **count_teeth**: not clipped (splitting a tooth across leaves changes the solid count). Logged per instance.

**Precondition control before apply** (one FreeCAD job, in `make_topend_controls.py`):
- `p4e_tree`: a 24-tooth stand-in gear and a 96-tooth stand-in at LEAF 20 (several levels).
- GearTree.common equals the full common within 1e-6 for a ball pushed 0.2 into a tooth, a ball 0.2 clear and a ball straddling a split plane.
- GearTree.dist equals the full `distToShape` within 1e-6 for:
  - a point on a tooth face;
  - a point 0.05 outside;
  - a point 0.05 inside the solid. FreeCAD's vertex-to-solid semantics decide that case; if the leaf and full calls differ there, tooth_surface keeps the full call and only the race and sweep use the tree;
  - a ball 3 clear;
  - a ball 10 clear (the full-call fallback).
- flank_gap at a 5 mm gap with a nonempty clip returns 5.
- The test asserts each, plus a planted 0.2 push that reads nonzero.

## Stage log

`stage(name, **kw)` prints `TOPEND_STAGE <name> <elapsed s> k=v ...` with flush. It prints:
- before each part load and each tooth count;
- before internal_sweep (instance and gear counts), and every 50 booleans inside it, with the pair;
- for each GearTree build and its finish (leaf count);
- before holes and tooth_surface, and for each tooth_surface member (point count);
- before mesh relations, each gear pair, the race (ball count) and the assembly.

## Patch (against `tests/probes/probe_topend.py` with P4d)

```diff
diff --git a/a/tests/probes/probe_topend.py b/b/tests/probes/probe_topend.py
index 738700b..d6c9461 100644
--- a/a/tests/probes/probe_topend.py
+++ b/b/tests/probes/probe_topend.py
@@ -36,6 +36,15 @@ POSES = ("load", "start", "capture_end", "park", "top_stop")
 LOBES_DEG = (90.0, 210.0, 330.0)
 SENTINEL = "TOPEND_PROBE_OK"
 OVL = 0.01
+T0 = [time.time()]
+LEAF = 60.0     # GearTree leaf edge, mm (P4e)
+SPLIT_OFF = 0.123457   # split planes off round coordinates so no drawn planar face lies on one (P4e)
+
+
+def stage(name, **kw):
+    """P4e progress line: TOPEND_STAGE <name> <elapsed s> [k=v ...], flushed."""
+    extra = " ".join(f"{k}={v}" for k, v in kw.items())
+    print(f"TOPEND_STAGE {name} {time.time() - T0[0]:.1f} s {extra}".rstrip(), flush=True)
 
 
 def sean_rows():
@@ -63,18 +72,94 @@ def box_gap(a, b):
     return math.sqrt(sum(v * v for v in d))
 
 
+def box_overlap_vol(a, b):
+    """Volume of the intersection of two bboxes [xmin, ymin, zmin, xmax, ymax, zmax]; 0 when they only touch."""
+    v = 1.0
+    for k in range(3):
+        v *= max(0.0, min(a[k + 3], b[k + 3]) - max(a[k], b[k]))
+    return v
+
+
+class GearTree:
+    """P4e. A gear split once into axis-aligned leaves (recursive halving of the longest bbox side at SPLIT_OFF past the midpoint, down to
+    LEAF). The leaf boxes partition space, so the sum of other.common(leaf) over leaves whose box meets other's bbox is the full common.
+    Each halving level costs about one full-gear boolean in total (the pieces shrink as they multiply); a 96T bevel (341 x 341 x 25 box)
+    takes 6 levels to leaves of about 43 x 43 x 25; halves with no solid stop early."""
+
+    def __init__(self, sh):
+        self.sh, self.leaves = sh, []
+        b = sh.BoundBox
+        self._split(sh, [b.XMin - 1, b.YMin - 1, b.ZMin - 1, b.XMax + 1, b.YMax + 1, b.ZMax + 1])
+
+    def _split(self, sh, box):
+        import FreeCAD as App
+        import Part
+        if not sh.Solids:
+            return
+        ext = [box[k + 3] - box[k] for k in range(3)]
+        k = max(range(3), key=lambda i: ext[i])
+        if ext[k] <= LEAF:
+            self.leaves.append((box, sh))
+            return
+        cut = box[k] + ext[k] / 2 + SPLIT_OFF
+        for lo, hi in ((box[k], cut), (cut, box[k + 3])):
+            nb = list(box)
+            nb[k], nb[k + 3] = lo, hi
+            half = sh.common(Part.makeBox(nb[3] - nb[0], nb[4] - nb[1], nb[5] - nb[2], App.Vector(*nb[:3])))
+            self._split(half, nb)
+
+    def common(self, other):
+        ob = bbox(other)
+        return sum(other.common(sh).Volume for box, sh in self.leaves if box_overlap_vol(box, ob) > 0)
+
+    def dist(self, other, grow=5.0):
+        """Least distance other to the gear. Leaves within grow of other's bbox; for shapes outside the gear every leaf point is a gear point,
+        so the leaf minimum is >= the true distance and equals it when the true nearest point lies in a chosen leaf, which holds when the
+        result is < grow. Otherwise, or with no leaf chosen, the full call."""
+        ob = bbox(other)
+        g = [ob[0] - grow, ob[1] - grow, ob[2] - grow, ob[3] + grow, ob[4] + grow, ob[5] + grow]
+        near = sorted(((box_gap(box, ob), sh) for box, sh in self.leaves if box_overlap_vol(box, g) > 0), key=lambda t: t[0])
+        best = None
+        for lb, sh in near:
+            if best is not None and lb >= best:
+                break
+            d = other.distToShape(sh)[0]
+            best = d if best is None else min(best, d)
+        return best if best is not None and best < grow else other.distToShape(self.sh)[0]
+
+
+TREES = {}
+
+
+def tree(key, sh):
+    if key not in TREES:
+        stage("gear_tree", id=key)
+        TREES[key] = GearTree(sh)
+        stage("gear_tree_done", id=key, leaves=len(TREES[key].leaves))
+    return TREES[key]
+
+
 def internal_sweep(shapes, gear_ids=()):
     """{id: shape} in one frame: every pair; returns {"pairs": n, "common": {a|b: v > 1e-9}, "over": [[a, b, v] with v > OVL]}.
-    A pair with an id in gear_ids takes its common through clip_common with a 1 mm grow (amendment 12.6.4 P4d)."""
+    Pairs whose bboxes only touch have common 0 (the common lies in the bbox intersection) and are not booleaned (P4e). A pair with an id
+    in gear_ids takes its common from the gear's GearTree (P4e; was clip_common with a 1 mm grow, P4d)."""
     ids = sorted(shapes)
     gear_ids = set(gear_ids)
-    n, com, over = 0, {}, []
+    n, k, com, over = 0, 0, {}, []
     for i, a in enumerate(ids):
         for b in ids[i + 1:]:
             n += 1
-            if box_gap(bbox(shapes[a]), bbox(shapes[b])) > 1e-6:
+            ba, bb = bbox(shapes[a]), bbox(shapes[b])
+            if box_gap(ba, bb) > 1e-6 or box_overlap_vol(ba, bb) <= 0.0:
                 continue
-            v = clip_common(shapes[a], shapes[b], 1.0)[0] if (a in gear_ids or b in gear_ids) else shapes[a].common(shapes[b]).Volume
+            k += 1
+            if k % 50 == 0:
+                stage("internal_sweep", booleans=k, pair=f"{a}|{b}")
+            if a in gear_ids or b in gear_ids:
+                g, o = (a, b) if a in gear_ids else (b, a)
+                v = tree(g, shapes[g]).common(shapes[o])
+            else:
+                v = shapes[a].common(shapes[b]).Volume
             if v > 1e-9:
                 com[f"{a}|{b}"] = v
             if v > OVL:
@@ -143,7 +228,11 @@ def flank_gap(a, b, margin=3.0):
     full-gear distToShape on the 96T drill set returns a false 0 at a toe vertex 69 to 268 from the pinion). Falls back to the
     full call when the clip is empty (gap over margin)."""
     small, near, _ = clip_near(a, b, margin)
-    return small.distToShape(near)[0] if near.Solids else small.distToShape(b if small is a else a)[0]
+    if near.Solids:
+        d = small.distToShape(near)[0]
+        if d < margin:   # P4e: a clipped distance >= margin can come from a clip face; then the full call
+            return d
+    return small.distToShape(b if small is a else a)[0]
 
 
 def count_teeth(sh, entry):
@@ -275,6 +364,7 @@ def missing_inputs(common, p):
 
 def main():
     t0 = time.time()
+    T0[0] = t0
     common, p = params()
     data = {"sentinel": SENTINEL, "run_started_epoch": t0, "parts": {}, "assembly": {"path": str(FCSTD), "exists": FCSTD.is_file()},
             "step": {"path": str(STEP), "exists": STEP.is_file()}, "links": {}, "poses": {}}
@@ -296,6 +386,7 @@ def main():
         if not fc.is_file():
             continue
         e["mtime"] = fc.stat().st_mtime
+        stage("load", part=pid)
         doc, objs = open_bodies(fc)
         try:
             for ins in r.get("instances", []):
@@ -311,6 +402,8 @@ def main():
                     props = b.PropertiesList
                     ie["params_slice"] = b.ParamsSlice if "ParamsSlice" in props else None
                     ie["params_sha"] = b.ParamsSha256 if "ParamsSha256" in props else None
+                if teeth_entries(r, ins):
+                    stage("count_teeth", id=ins["id"])
                 ie["teeth"] = {t["name"]: count_teeth(sh, t) for t in teeth_entries(r, ins)}
                 ie["hole_d"] = hole_diams(sh)
                 ie["com"] = list(sh.CenterOfMass) if sh.Solids else None
@@ -320,8 +413,10 @@ def main():
         finally:
             App.closeDocument(doc.Name)
     gear_ids = {i["id"] for r in recs.values() for i in r.get("instances", []) if r.get("teeth") or i.get("teeth")}
+    stage("internal_sweep", instances=len(shapes), gears=len(gear_ids))
     data["internal"] = internal_sweep({k: v[1] for k, v in shapes.items()}, gear_ids)
     # box and ring holes
+    stage("holes")
     bd = common.get(p, "te_box.bolt_hole_d")
     data["box_holes"] = {k: by_lobe(vertical_holes(sh, bd)) for k, (pid, sh) in shapes.items() if pid == "te_support_box"}
     if SEAN_RING.is_file():
@@ -333,6 +428,7 @@ def main():
         finally:
             App.closeDocument(doc.Name)
     # tooth surfaces
+    stage("tooth_surface")
     if SAMPLES.is_file():
         smp = json.loads(SAMPLES.read_text(encoding="utf-8"))
         ts = {}
@@ -341,10 +437,13 @@ def main():
             if got is None:
                 ts[member] = {"n": 0, "max_dist": None, "error": f"instance {m.get('instance')} not built"}
                 continue
-            d = [got[1].distToShape(__import__("Part").Vertex(V(*pt)))[0] for pt in m["points"]]
+            stage("tooth_surface", member=member, points=len(m["points"]))
+            t = tree(m.get("instance"), got[1])   # P4e: leaf distance with the grow rule, full call otherwise
+            d = [t.dist(__import__("Part").Vertex(V(*pt)), 2.0) for pt in m["points"]]
             ts[member] = {"n": len(d), "max_dist": max(d) if d else None}
         data["tooth_surface"] = ts
     # mesh relations (z_F)
+    stage("mesh_relations")
     data["pinion_axes"] = []
     for k, (pid, sh) in shapes.items():
         if pid in ("te_pinion_drill", "te_pinion_iris"):
@@ -366,6 +465,7 @@ def main():
             for other in ins.get("meshes_with", []):
                 if ins["id"] < other and ins["id"] in shapes and other in shapes:
                     a, b = shapes[ins["id"]][1], shapes[other][1]
+                    stage("gear_pair", a=ins["id"], b=other)
                     v, box = clip_common(a, b, 3.0)   # P4d
                     data["gear_pairs"].append({"a": ins["id"], "b": other, "common": v, "clip_box": box, "least_flank": flank_gap(a, b)})
     data["psru"] = {}
@@ -377,8 +477,11 @@ def main():
     balls = [sh for k, (pid, sh) in shapes.items() if pid == "te_race_ball"]
     fl = [sh for k, (pid, sh) in shapes.items() if pid == "te_drill_flange"]
     ib = [sh for k, (pid, sh) in shapes.items() if pid == "te_iris_bevel"]
+    stage("race", balls=len(balls))
+    tf = tree("te_drill_flange", fl[0]) if fl else None   # P4e: leaf distance with the grow rule, full call otherwise
+    ti = tree("te_iris_bevel", ib[0]) if ib else None
     data["race"] = {"centres": [list(b.CenterOfMass) for b in balls],
-                    "to_flank": [[fl[0].distToShape(b)[0] if fl else None, ib[0].distToShape(b)[0] if ib else None] for b in balls]}
+                    "to_flank": [[tf.dist(b) if tf else None, ti.dist(b) if ti else None] for b in balls]}
     data["stack"] = {pid: [sh.BoundBox.ZMin, sh.BoundBox.ZMax] for k, (pid, sh) in shapes.items()
                      if pid in ("te_backcap_cup", "te_backcap_plate", "te_ring_spacer_lower", "te_ring_spacer_mid")}
     rod = next((sh for k, (pid, sh) in shapes.items() if pid == "te_rod"), None)
@@ -393,6 +496,7 @@ def main():
                    "seat": {"partner": seat_on, "least": sun.distToShape(seat)[0], "common": clip_common(sun, seat, 1.0)[0]} if (sun and seat) else None,   # P4d
                    "sun_seated_from": "te_sun_shaft built on its seat (z_F)"}
     # assembly
+    stage("assembly")
     if FCSTD.is_file():
         rows = sean_rows()
         import Part
```

## Shared probe runs, 2026-12-10 (applied P4e, then P4f)

Run 1 is the P4d probe (PID 6968, started 08:55), before the stage log existed. Runs 2 to 8 are P4e and later, logged to `research/quinn/cr_scratch/step12.6.4_b2/logs/shared_probe_topend.log`; each run overwrote the log. Run 2 died at start, so the orchestrator's count of seven restarts is runs 2 to 8. Diagnostic scripts ran in the scratchpad between runs, one FreeCAD job at a time. Run 8 is the final run: a pair that times out stays in `internal.unresolved`.

| Run | Stopped at (stage, pair) | Why | Change before the next run |
|---|---|---|---|
| 1 (P4d) | no stage output. Stopped by the orchestrator at 1 h 34 min CPU, 1.7 GB | `internal_sweep`: 331 gear-involved pairs, each a P4d clip that is itself a full-gear boolean | P4e applied: GearTree leaves for common and distance, touch-only skip, stage log, flank_gap fallback. `GearTree.dist` inside points: `isInside` on the leaf holding the point (control p4e_tree) |
| 2 | start: `UnboundLocalError: stage` | the loop variable `stage` in `main()` shadowed the `stage()` logger | loop variable renamed `st` |
| 3 | `internal_sweep` after booleans=250 (260 s). Stopped at 1 h 01 min CPU | diagnostic: `te_pinion_iris_210` against the `te_iris_bevel` leaves ran over 5 min (pinion 090: 0.87 s). Leaf boolean on mesh flanks in line contact | P4f distance first. `tree_pair` (GearTree.dist, grow 1) and `mesh_pair` (gear_pairs) run the common only at a least distance of 1e-6 or less. Controls: 0.2 tooth push reads nonzero; 0.13 flank gap reads 0 with the gap. All three iris pinions then read least 0.116131 and common 0 in 0.55 to 1.68 s |
| 4 | `internal_sweep`, booleans=100 at 1180 s. Stopped | `GearTree.dist` falls back to a full-gear `distToShape` when the leaf distance is 1 or more: about 90 s per planet pair | `GearTree.near_dist`: least leaf distance capped at the grow, no full-gear call. A leaf distance above tol means the gear distance is above tol |
| 5 | `internal_sweep`, booleans=50 at 324 s, about 35 s per planet against `te_backcap_cup`. Stopped | `near_dist` on a whole planet (one leaf) against the cup is slower than the leaf common | distance first only for gear against gear; gear against plain parts back to the leaf common |
| 6 | `internal_sweep` after booleans=400 (274 s): `te_pinion_iris_090` / `te_stub_shaft_iris_90`. No further line at 58 min CPU, 5.9 GB. Stopped | leaf common on the D12 stub shaft in the D12 pinion bore: coincident cylinder and flat faces | every GearTree pair distance first (`near_dist`). The contact common runs in a separate freecadcmd under a time limit (`guarded_common`). A timeout goes to `internal.unresolved`, and TE-B8 fails on it (control) |
| 7 | `internal_sweep` after booleans=400 (633 s): `te_pinion_drill_090` / `te_stub_shaft_drill_90` took 173 s; `te_pinion_iris_090` / `te_stub_shaft_iris_90` ran over 29 min, 5.2 GB. Stopped | the in-process `near_dist` (distToShape) hangs on the same coincident faces | the whole pair test (distance first, common at contact) runs in the separate freecadcmd (`guarded_pair`, BREP hand-off, 180 s limit). A timeout records the pair in `internal.unresolved` |
| 8 | `internal_sweep`, booleans=250 at 1113 s; unresolved (180 s guard): `te_backcap_cup` / `te_ring_in`, `te_backcap_cup` / `te_ring_out`. Stopped by the orchestrator (output stale after the B1, B2, C2 rebuilds) | the ring OD is line-to-line in the cup D220 bore (designed seat, ruling 2026-12-10): coincident cylinder faces | P4g declared fits (`tests/probes/topend_fits.json`, 74 fits): geometry check by diameter or seat face, or the C3 clipped method in the guarded worker; no sweep boolean on them. TE-B8 fails on undeclared unresolved pairs and on fits outside their stated gap |
| 9 (post-rebuild, 12.6.5) | `internal_sweep` at 2207 s after booleans 500 (872 s). Unresolved under the 180 s guard: `te_planet_in_018` / `te_ring_in`, `te_planet_in_018` / `te_sun_shaft`, `te_planet_in_090` / `te_ring_in`, `te_planet_in_090` / `te_sun_shaft`, `te_planet_in_162` / `te_ring_in`, `te_planet_in_162` / `te_sun_shaft`. Stopped by the orchestrator (FreeCAD needed for the assembly FCStd) | PSRU helical meshes: the distance and common on a full planet against the ring or sun leaves run past 180 s | the 16 PSRU meshes join the declared list as `mesh_c3` (90 fits): taken from lane C3's clipped mesh check (`results/topend/c3_fits.json` meshes; 0 overlap, least flank 0.1298 to 0.1315), with a staleness check against the part FCStds. Control `test_ctrl_TE_B8_mesh_c3_source_fresh_and_clear` |

Stage times, run 9 (the first run with P4e to P4g): parts load and tooth counts 0 to 77.6 s; internal_sweep from 77.6 s, booleans 50 at 403.6 s, 100 at 627.9, 200 at 696.0, 300 at 749.9, 400 at about 840, 500 at 872.0; then the planet mesh pairs at 180 to 190 s each (guard timeouts). Later stages (holes, tooth_surface, mesh relations, race, assembly) were not reached.
