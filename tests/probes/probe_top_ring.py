"""Top tie ring check (Quinn ruling 22). Run under freecadcmd from the repo root after build_parts/pd_top_ring.py:
    freecadcmd tests/probes/probe_top_ring.py
Read-only on every input. Each ring segment (Bodies of parts_cache/step8/top_ring_tower.FCStd and top_ring_bridge.FCStd) against
  * every Sean instance (App::Links of output/step8/jig_assembly.FCStd at its saved start pose; `moves: true` records ride the pose dz), and
  * every top-end instance (parts_cache/topend, joined by translation join_dz, `rotates: true` as the revolved envelope about its spin axis, probe_topend_clash functions),
at the five poses, plus the sweep of every moving instance over dz capture_end .. top_stop in 5 mm steps (and top_stop itself).
A pair is read exactly when its box gap is under 50 mm; otherwise the box gap is written (a lower bound). Contact pairs by design: ring on its own tower
(stop face), tower piece and its two bridge neighbours (stacked lap), the stop-face nuts of the tower (head_tower_<x>_2/3, below the plate in the pockets).
Also: validity, one solid, bed fit; the combined STEP output/step8/top_ring_check.step (ring + towers + top guides, start pose);
print estimates scaled by solid volume from Quinn's sliced foot saddle (Foot Saddle AB.stl, 13 h 24 m, 517.83 g). Renders: tests/probes/render_top_ring_gui.FCMacro.
Writes results/probes/top_ring_check.json; sentinel TOP_RING_CHECK_OK."""
import json
import math
import os
import pathlib
import sys
import time

ROOT = pathlib.Path(os.getcwd())
os.environ["TOPEND_NO_MAIN"] = "1"
sys.path.insert(0, str(ROOT / "tests" / "probes"))
sys.path.insert(0, str(ROOT / "build_parts"))
import probe_topend_clash as P  # noqa: E402

OUT = ROOT / "results" / "probes" / "top_ring_check.json"
RING_PARTS = ("top_ring_tower", "top_ring_bridge")
NEAR = 50.0
G_MIN = 10.0
SWEEP_STEP = 5.0
NEIGH = {"top_ring_tower_a": ("top_ring_bridge_90", "top_ring_bridge_210"), "top_ring_tower_b": ("top_ring_bridge_90", "top_ring_bridge_330"),
         "top_ring_tower_c": ("top_ring_bridge_210", "top_ring_bridge_330")}


def by_design(ring_id, other):
    for x in "abc":
        if ring_id == f"top_ring_tower_{x}" and other in (f"tower_{x}", f"head_tower_{x}_2", f"head_tower_{x}_3"):
            return "seat on its tower / stop-face lock nut in its pocket"
    for t, bs in NEIGH.items():
        if (ring_id == t and other in bs) or (other == t and ring_id in bs):
            return "stacked lap"
    return None


def main():
    t0 = time.time()
    import FreeCAD as App  # noqa: F401
    import Part
    import Mesh  # noqa: F401
    pose_dz, jn = P.pose_table()
    join = jn["join_dz"]
    ring = {}
    for part in RING_PARTS:
        ring.update(P.fcstd_shapes(ROOT / "parts_cache" / "step8" / f"{part}.FCStd"))
    ring = {k: v for k, v in ring.items() if k.startswith("top_ring_")}
    rbb = {k: P.bbox(v) for k, v in ring.items()}
    union_bb = [min(b[i] for b in rbb.values()) for i in range(3)] + [max(b[i] for b in rbb.values()) for i in range(3, 6)]
    print("TOP_RING_STAGE ring", {k: [round(x, 1) for x in v] for k, v in rbb.items()}, flush=True)
    # top end, prefiltered by the swept box against the ring union box
    lo, hi = pose_dz["capture_end"], pose_dz["top_stop"]
    te, skipped = {}, []
    ring_rmin = []
    for v in ring.values():
        pts, _ = v.tessellate(0.5)
        ring_rmin.append(min(math.hypot(q.x, q.y) for q in pts))
    RING_R_MIN = min(ring_rmin)
    print("TOP_RING_STAGE ring r min", round(RING_R_MIN, 2), flush=True)
    for pid, r in P.records(P.TE_CACHE).items():
        fc = P.TE_CACHE / f"{pid}.FCStd"
        if not fc.is_file():
            continue
        shp = None
        for ins in r.get("instances", []):
            bb = ins.get("bbox")
            if bb is not None:
                sw = [bb[0], bb[1], bb[2] + join + lo, bb[3], bb[4], bb[5] + join + hi]
                rot = bool(r.get("rotates"))
                if rot:
                    # bound of the revolved envelope about any spin axis through the part: bbox corner radius from the jig axis + bbox diagonal
                    diag = math.dist(bb[:3], bb[3:])
                    ax = P.spin_axis(r, ins)
                    on_z = math.hypot(ax[0][0], ax[0][1]) < 1e-6 and abs(abs(ax[1][2]) - 1.0) < 1e-9
                    rr = max(math.hypot(x, y) for x in (bb[0], bb[3]) for y in (bb[1], bb[4])) + (0.0 if on_z else diag)
                    if rr < RING_R_MIN - G_MIN:
                        skipped.append({"id": ins["id"], "r_bound": round(rr, 2)})
                        continue
                    sw = [-rr, -rr, sw[2] - diag, rr, rr, sw[5] + diag]
                if P.box_gap(sw, union_bb) > NEAR:
                    continue
            if shp is None:
                shp = P.fcstd_shapes(fc)
            s = shp.get(ins["id"])
            if s is None:
                continue
            if r.get("rotates"):
                print("TOP_RING_STAGE envelope", ins["id"], round(time.time() - t0, 1), flush=True)
                s = P.revolved_envelope_about(s, P.spin_axis(r, ins), name=ins["id"])
            te[ins["id"]] = {"shape": P.moved(s, join), "moves": True, "src": "topend", "envelope": bool(r.get("rotates"))}
    print("TOP_RING_STAGE te candidates", len(te), round(time.time() - t0, 1), flush=True)
    ash = P.sean_assembly_shapes()
    sean = {}
    for pid, r in P.records(P.SEAN_CACHE).items():
        if pid in RING_PARTS:
            continue
        for ins in r.get("instances", []):
            s = ash.get(ins["id"])
            if s is not None:
                sean[ins["id"]] = {"shape": s, "moves": bool(r.get("moves")), "src": "sean", "pid": pid}
    for k, s in ash.items():                     # fastener heads etc. without a record row
        if k not in sean and not k.startswith("top_ring_"):
            sean[k] = {"shape": s, "moves": False, "src": "sean-link"}
    for d in (te, sean):
        for v in d.values():
            v["bbox"] = P.bbox(v["shape"])
    others = dict(sean)
    others.update(te)
    print("TOP_RING_STAGE others", len(others), round(time.time() - t0, 1), flush=True)
    pairs, sweep, worst = [], [], {}
    for rid, rs in ring.items():
        for oid, o in others.items():
            dz_list = [(pose, pose_dz[pose]) for pose in P.POSES]
            for pose, dz in dz_list:
                ob = [b + (dz if (o["moves"] and i in (2, 5)) else 0.0) for i, b in enumerate(o["bbox"])]
                g = P.box_gap(rbb[rid], ob)
                if g > NEAR:
                    continue
                osh = P.moved(o["shape"], dz) if o["moves"] else o["shape"]
                dist = rs.distToShape(osh)[0]
                com = rs.common(osh).Volume if dist < 1e-6 else 0.0
                rec = {"ring": rid, "other": oid, "src": o["src"], "pose": pose, "least": round(dist, 3), "common_mm3": round(com, 3), "by_design": by_design(rid, oid)}
                pairs.append(rec)
                if not o["moves"]:
                    break                                # fixed: one pose is every pose
            if o["moves"]:
                n = int(math.floor((hi - lo) / SWEEP_STEP))
                dzs = [lo + k * SWEEP_STEP for k in range(n + 1)] + [hi]
                best = None
                for dz in dzs:
                    ob = [b + (dz if i in (2, 5) else 0.0) for i, b in enumerate(o["bbox"])]
                    if P.box_gap(rbb[rid], ob) > NEAR:
                        continue
                    dist = rs.distToShape(P.moved(o["shape"], dz))[0]
                    if best is None or dist < best[0]:
                        best = (dist, dz)
                if best is not None:
                    sweep.append({"ring": rid, "other": oid, "src": o["src"], "least": round(best[0], 3), "dz": round(best[1], 2)})
        print("TOP_RING_STAGE pairs", rid, round(time.time() - t0, 1), flush=True)
    ids = sorted(ring)
    for i, a in enumerate(ids):                  # ring against ring: laps must touch without overlap, others stay apart
        for b2 in ids[i + 1:]:
            if P.box_gap(rbb[a], rbb[b2]) > NEAR:
                continue
            dist = ring[a].distToShape(ring[b2])[0]
            com = ring[a].common(ring[b2]).Volume if dist < 1e-6 else 0.0
            pairs.append({"ring": a, "other": b2, "src": "ring", "pose": "all", "least": round(dist, 3), "common_mm3": round(com, 3), "by_design": by_design(a, b2)})
    rows = [r for r in pairs if not r["by_design"]] + [dict(r, pose="sweep") for r in sweep]
    rows.sort(key=lambda r: r["least"])
    fails = [r for r in rows if r["least"] < G_MIN - 1e-6]
    design = [r for r in pairs if r["by_design"]]
    design_bad = [r for r in design if r["common_mm3"] > 0.01]
    # solids, validity
    solids = {k: {"valid": bool(v.isValid()), "solids": len(v.Solids), "volume_mm3": round(v.Volume, 1)} for k, v in ring.items()}
    # bed fit from the part records
    bed = {}
    for part in RING_PARTS:
        rec = json.loads((ROOT / "parts_cache" / "step8" / f"{part}.json").read_text(encoding="utf-8"))
        bed.update(rec["print_placement"])
    # combined STEP: ring + towers + top guides at start
    import Import
    doc = App.newDocument("top_ring_check")
    objs = []
    for k, v in list(ring.items()) + [(k, sean[k]["shape"]) for k in sorted(sean) if k.startswith("tower_") or k.startswith("top_guide_")]:
        o = doc.addObject("Part::Feature", k)
        o.Label = k
        o.Shape = v
        objs.append(o)
    doc.recompute()
    step = ROOT / "output" / "step8" / "top_ring_check.step"
    Import.export(objs, str(step))
    App.closeDocument(doc.Name)
    # Quinn's printed saddle: volume for the print-time rate (13 h 24 min, 0.6 nozzle, 0.2 layer, PLA, XL; from the gcode file name)
    sad = {}
    sp = ROOT / "Foot Saddle AB.stl"            # the STL Quinn sliced (objects_info of the bgcode names it); the STEP beside it is not one solid
    if sp.is_file():
        import Mesh
        m = Mesh.Mesh(str(sp))
        sad = {"file": sp.name, "volume_mm3": round(m.Volume, 1), "print_h": 13.0 + 24.0 / 60.0 + 13.0 / 3600.0, "filament_cm3": 417.60, "filament_g": 517.83,
               "slicer": "Foot Saddle AB_0.6n_0.2mm_PLA_XLIS_13h24m.bgcode: 0.6 nozzle, 0.2 layer, PLA, 20 % infill, 13 h 24 m 13 s, 517.83 g"}
        for k, v in ring.items():
            f = v.Volume / sad["volume_mm3"]
            sad.setdefault("estimate", {})[k] = {"h": round(sad["print_h"] * f, 1), "g": round(sad["filament_g"] * f), "scale": round(f, 4)}
    data = {"sentinel": "TOP_RING_CHECK_OK", "pose_dz": pose_dz, "join_dz": join, "g_min": G_MIN, "sweep_step": SWEEP_STEP,
            "solids": solids, "bed": bed, "worst": rows[:25], "fails": fails, "by_design": design, "by_design_overlap": design_bad,
            "n_pairs": len(pairs), "n_sweep": len(sweep), "te_candidates": sorted(te), "te_rotating_skipped_by_radius": skipped, "ring_r_min": round(RING_R_MIN, 3), "saddle": sad, "check_step": str(step.relative_to(ROOT)),
            "elapsed_s": round(time.time() - t0, 1)}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=1), encoding="utf-8")
    print("TOP_RING_CHECK_OK worst %s fails %d by_design_overlap %d %.1f s" % (rows[0] if rows else None, len(fails), len(design_bad), time.time() - t0), flush=True)


try:
    main()
except BaseException:
    import traceback
    print(traceback.format_exc(), flush=True)
    print("TOP_RING_CHECK_FAIL", flush=True)
