"""Top tie ring on the guide caps check (build_parts/pd_top_tie.py; adapted from tests/probes/superseded/probe_top_ring.py). Run under freecadcmd from
the repo root after the build:
    freecadcmd tests/probes/probe_top_tie.py
Read-only on every input. Changed parts against their neighbours only: each piece (Bodies of parts_cache/step8/top_tie_cap|bridge|spacer.FCStd) and the
new hardware (M8 rod extensions with nut and washer, M6 x 70 cap-bolt heads and washers, M6 x 35 lap-bolt heads and tips, modelled here) against
  * Sean's instances (App::Links of output/step8/jig_assembly.FCStd at its saved start pose; `moves: true` records ride the pose dz), and
  * top-end instances (parts_cache/topend, joined by translation join_dz, `rotates: true` as the revolved envelope about its spin axis),
each read exactly only when its box gap is under 50 mm (neighbours), at the five poses plus the sweep capture_end .. top_stop in 5 mm steps.
Jackscrew removal path: a D28 vertical cylinder over each screw axis (s 205) from the cap top up 900, against the pieces and hardware.
Contact pairs by design: cap piece on its top_guide; the M6 x 55 cap-bolt heads (replaced by the M6 x 70 + washer on the plate top); spacer on its tower
stop face, under its cap piece; stop-face lock nuts under the spacer; cap piece and its bridge neighbours (stacked lap); rods in their bores and lock nuts.
Also: validity, one solid, bed fit; combined STEP output/step8/top_tie_check.step (pieces, hardware, towers, top guides, jackscrews, start pose);
print estimates scaled by solid volume from Quinn's sliced foot saddle (Foot Saddle AB.stl, 13 h 24 m, 517.83 g).
Writes results/probes/top_tie_check.json; sentinel TOP_TIE_CHECK_OK."""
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

OUT = ROOT / "results" / "probes" / "top_tie_check.json"
PARTS = ("top_tie_cap", "top_tie_bridge", "top_tie_spacer")
NEAR = 50.0
G_MIN = 10.0
SWEEP_STEP = 5.0
COL = {"a": 150.0, "b": 30.0, "c": 270.0}
LOBE_OF = {"a": (90, 210), "b": (90, 330), "c": (210, 330)}
ROD_ST = (326.0, 15.0)
ROD_Z0 = 1892.55                     # rod modelled from the lock-nut pocket floor up (the part below is unchanged)
CAP_HOLES = ((255.0, -15.0), (255.0, 15.0), (276.0, -15.0), (276.0, 15.0))
LAP_R = (245.0, 280.0)
JS_S = 205.0


def tower_xy(x, s, t):
    a = math.radians(COL[x])
    return s * math.cos(a) - t * math.sin(a), s * math.sin(a) + t * math.cos(a)


def hardware(ztop_cap, ztop_bridge, zcap):
    """{id: (shape, kind)} new fasteners in the jig frame."""
    import FreeCAD as App
    import Part
    Vv = App.Vector
    cyl = lambda r, z0, z1, xy: Part.makeCylinder(r, z1 - z0, Vv(xy[0], xy[1], z0))
    hw = {}
    for x in "abc":
        for i, t in enumerate((-ROD_ST[1], ROD_ST[1])):
            xy = tower_xy(x, ROD_ST[0], t)
            z_w = ztop_cap + 2.0
            hw[f"tt_rod_{x}_{i}"] = (cyl(4.0, ROD_Z0, ztop_cap + 2.0 + 6.8 + 2.5, xy), "rod")
            hw[f"tt_rodnut_{x}_{i}"] = (cyl(12.0, ztop_cap, z_w, xy).fuse(cyl(7.5, z_w, z_w + 6.8, xy)), "rodnut")
        for i, (s, t) in enumerate(CAP_HOLES):
            xy = tower_xy(x, s, t)
            hw[f"tt_capbolt_{x}_{i}"] = (cyl(6.0, ztop_cap, ztop_cap + 1.6, xy).fuse(cyl(5.0, ztop_cap + 1.6, ztop_cap + 7.6, xy)), "capbolt")
    for x in "abc":                                           # joints at tower azimuth +-30
        for sg in (-1, 1):
            a = math.radians(COL[x] + sg * 30.0)
            for r in LAP_R:
                xy = (r * math.cos(a), r * math.sin(a))
                hw[f"tt_lapbolt_{x}{'m' if sg < 0 else 'p'}_{int(r)}"] = (cyl(6.0, ztop_bridge, ztop_bridge + 1.6, xy).fuse(cyl(5.0, ztop_bridge + 1.6, ztop_bridge + 7.6, xy))
                                                                       .fuse(cyl(3.0, zcap - 3.4, zcap, xy)), "lapbolt")
    return hw


def revolved_r_bound(sh, axis):
    """Upper bound of the plan radius of sh revolved about axis [[point], [dir]] (z_F; z offsets do not change plan radius): per tessellation point,
    plan radius of its foot on the axis plus its distance to the axis."""
    import FreeCAD as App
    pt, d = App.Vector(*axis[0]), App.Vector(*axis[1])
    d.normalize()
    pts, _ = sh.tessellate(0.5)
    best = 0.0
    for q in pts + [v.Point for v in sh.Vertexes]:
        a = pt + d * ((q - pt).dot(d))
        best = max(best, math.hypot(a.x, a.y) + (q - a).Length)
    return best


def by_design(a, b):
    """Contact pairs by design (a: piece or hardware id, b: other id)."""
    for x in "abc":
        cap, sp = f"top_tie_cap_{x}", f"top_tie_spacer_{x}"
        if a == cap and (b == f"top_guide_{x}" or b.startswith(f"head_topguide_{x}_")):
            return "cap piece on its top_guide; M6 x 55 heads replaced by M6 x 70 + washer on the plate top" if b.startswith("head_") else "cap piece on its top_guide"
        if a == sp and b in (f"tower_{x}", f"head_tower_{x}_2", f"head_tower_{x}_3"):
            return "spacer on the stop face / lock nut in its pocket below"
        if {a, b} == {cap, sp}:
            return "spacer under its cap piece"
        for lb in LOBE_OF[x]:
            if {a, b} == {cap, f"top_tie_bridge_{lb}"}:
                return "stacked lap"
        if a.startswith(f"tt_rod_{x}_") or a.startswith(f"tt_rodnut_{x}_"):
            if b in (f"tower_{x}", f"head_tower_{x}_2", f"head_tower_{x}_3", cap, sp) or b.startswith(f"tt_rod_{x}_") or b.startswith(f"tt_rodnut_{x}_"):
                return "rod in its bores / through the lock nut / nut and washer on the plate"
        if a.startswith(f"tt_capbolt_{x}_") and (b == cap or b.startswith(f"head_topguide_{x}_")):
            return "cap-bolt head and washer on the plate (replaces the M6 x 55 head)"
        if a.startswith(f"tt_lapbolt_{x}") and (b == cap or b.startswith("top_tie_bridge_")):
            return "lap bolt through the joint"
    return None


def main():
    t0 = time.time()
    import FreeCAD as App
    import Part
    pose_dz, jn = P.pose_table()
    join = jn["join_dz"]
    pieces = {}
    for part in PARTS:
        pieces.update({k: v for k, v in P.fcstd_shapes(ROOT / "parts_cache" / "step8" / f"{part}.FCStd").items() if k.startswith(part)})
    recs = {part: json.loads((ROOT / "parts_cache" / "step8" / f"{part}.json").read_text(encoding="utf-8")) for part in PARTS}
    bi_cap = recs["top_tie_cap"]["build_info"]["top_tie_cap_a"]
    bi_br = recs["top_tie_bridge"]["build_info"]["top_tie_bridge_90"]
    zcap = bi_cap["z_under"]
    hw = hardware(bi_cap["z_top"], bi_br["z_top"], zcap)
    mine = dict(pieces)
    mine.update({k: v[0] for k, v in hw.items()})
    mbb = {k: P.bbox(v) for k, v in mine.items()}
    union_bb = [min(b[i] for b in mbb.values()) for i in range(3)] + [max(b[i] for b in mbb.values()) for i in range(3, 6)]
    print("TOP_TIE_STAGE mine", len(pieces), "pieces", len(hw), "hardware", flush=True)
    r_min = []
    for v in mine.values():
        pts, _ = v.tessellate(0.5)
        r_min.append(min(math.hypot(q.x, q.y) for q in pts))
    R_MIN = min(r_min)
    lo, hi = pose_dz["capture_end"], pose_dz["top_stop"]
    te, skipped = {}, []
    for pid, r in P.records(P.TE_CACHE).items():
        fc = P.TE_CACHE / f"{pid}.FCStd"
        if not fc.is_file():
            continue
        shp = None
        for ins in r.get("instances", []):
            bb = ins.get("bbox")
            if bb is not None:
                sw = [bb[0], bb[1], bb[2] + join + lo, bb[3], bb[4], bb[5] + join + hi]
                if r.get("rotates"):
                    diag = math.dist(bb[:3], bb[3:])
                    ax = P.spin_axis(r, ins)
                    on_z = math.hypot(ax[0][0], ax[0][1]) < 1e-6 and abs(abs(ax[1][2]) - 1.0) < 1e-9
                    rr = max(math.hypot(x, y) for x in (bb[0], bb[3]) for y in (bb[1], bb[4])) + (0.0 if on_z else diag)
                    if rr < R_MIN - G_MIN:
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
                rb = revolved_r_bound(s, P.spin_axis(r, ins))       # exact-shape bound of the revolved plan radius (the bbox bound above is loose)
                if rb < R_MIN - G_MIN:
                    skipped.append({"id": ins["id"], "r_bound": round(rb, 2)})
                    continue
                print("TOP_TIE_STAGE envelope", ins["id"], round(time.time() - t0, 1), flush=True)
                s = P.revolved_envelope_about(s, P.spin_axis(r, ins), name=ins["id"])
            te[ins["id"]] = {"shape": P.moved(s, join), "moves": True, "src": "topend", "envelope": bool(r.get("rotates"))}
    print("TOP_TIE_STAGE te candidates", len(te), round(time.time() - t0, 1), flush=True)
    ash = P.sean_assembly_shapes()
    sean = {}
    for pid, r in P.records(P.SEAN_CACHE).items():
        if pid.startswith(("top_tie_", "top_ring_")):
            continue
        for ins in r.get("instances", []):
            s = ash.get(ins["id"])
            if s is not None:
                sean[ins["id"]] = {"shape": s, "moves": bool(r.get("moves")), "src": "sean", "pid": pid}
    for k, s in ash.items():
        if k not in sean and not k.startswith(("top_ring_", "top_tie_")):
            sean[k] = {"shape": s, "moves": False, "src": "sean-link"}
    for dd in (te, sean):
        for v in dd.values():
            v["bbox"] = P.bbox(v["shape"])
    others = dict(sean)
    others.update(te)
    print("TOP_TIE_STAGE others", len(others), round(time.time() - t0, 1), flush=True)
    pairs, sweep = [], []
    for mid, ms in mine.items():
        for oid, o in others.items():
            for pose in P.POSES:
                dz = pose_dz[pose]
                ob = [b + (dz if (o["moves"] and i in (2, 5)) else 0.0) for i, b in enumerate(o["bbox"])]
                if P.box_gap(mbb[mid], ob) > NEAR:
                    if not o["moves"]:
                        break
                    continue
                osh = P.moved(o["shape"], dz) if o["moves"] else o["shape"]
                dist = ms.distToShape(osh)[0]
                com = ms.common(osh).Volume if dist < 1e-6 else 0.0
                pairs.append({"mine": mid, "other": oid, "src": o["src"], "moves": o["moves"], "pose": pose, "least": round(dist, 3), "common_mm3": round(com, 3),
                              "by_design": by_design(mid, oid)})
                if not o["moves"]:
                    break
            if o["moves"]:
                n = int(math.floor((hi - lo) / SWEEP_STEP))
                best = None
                for dz in [lo + k * SWEEP_STEP for k in range(n + 1)] + [hi]:
                    ob = [b + (dz if i in (2, 5) else 0.0) for i, b in enumerate(o["bbox"])]
                    if P.box_gap(mbb[mid], ob) > NEAR:
                        continue
                    dist = ms.distToShape(P.moved(o["shape"], dz))[0]
                    if best is None or dist < best[0]:
                        best = (dist, dz)
                if best is not None:
                    sweep.append({"mine": mid, "other": oid, "src": o["src"], "moves": True, "least": round(best[0], 3), "dz": round(best[1], 2)})
        print("TOP_TIE_STAGE pairs", mid, round(time.time() - t0, 1), flush=True)
    ids = sorted(mine)
    for i, a in enumerate(ids):                   # mine against mine
        for b2 in ids[i + 1:]:
            if P.box_gap(mbb[a], mbb[b2]) > NEAR:
                continue
            dist = mine[a].distToShape(mine[b2])[0]
            com = mine[a].common(mine[b2]).Volume if dist < 1e-6 else 0.0
            bd = by_design(a, b2) or by_design(b2, a)
            pairs.append({"mine": a, "other": b2, "src": "mine", "moves": False, "pose": "all", "least": round(dist, 3), "common_mm3": round(com, 3), "by_design": bd})
    # jackscrew removal path
    jpath = []
    for x in "abc":
        xy = tower_xy(x, JS_S, 0.0)
        c = Part.makeCylinder(14.0, 900.0, App.Vector(xy[0], xy[1], zcap))
        g = min((mine[k].distToShape(c)[0], k) for k in mine if P.box_gap(mbb[k], P.bbox(c)) <= NEAR) if any(P.box_gap(mbb[k], P.bbox(c)) <= NEAR for k in mine) else (None, None)
        jpath.append({"tower": x, "least": None if g[0] is None else round(g[0], 3), "nearest": g[1]})
    rows = [r for r in pairs if not r["by_design"]] + [dict(r, pose="sweep") for r in sweep]
    rows.sort(key=lambda r: r["least"])
    moving_rows = [r for r in rows if r["moves"]]
    fixed_rows = [r for r in rows if not r["moves"]]
    fails = [r for r in moving_rows if r["least"] < G_MIN - 1e-6] + [r for r in fixed_rows if r["least"] < 1e-6]
    design = [r for r in pairs if r["by_design"]]
    design_bad = [r for r in design if r["common_mm3"] > 0.01 and not r["mine"].startswith("tt_")]
    js_fail = [j for j in jpath if j["least"] is not None and j["least"] < 1e-6]
    solids = {k: {"valid": bool(v.isValid()), "solids": len(v.Solids), "volume_mm3": round(v.Volume, 1)} for k, v in pieces.items()}
    bed = {}
    for part in PARTS:
        bed.update(recs[part]["print_placement"])
    import Import
    doc = App.newDocument("top_tie_check")
    objs = []
    keep = [(k, sean[k]["shape"]) for k in sorted(sean) if k.startswith(("tower_", "top_guide_", "jackscrew_"))]
    for k, v in list(pieces.items()) + [(k, v[0]) for k, v in hw.items()] + keep:
        o = doc.addObject("Part::Feature", k)
        o.Label = k
        o.Shape = v
        objs.append(o)
    doc.recompute()
    step = ROOT / "output" / "step8" / "top_tie_check.step"
    Import.export(objs, str(step))
    App.closeDocument(doc.Name)
    sad = {}
    sp = ROOT / "Foot Saddle AB.stl"
    if sp.is_file():
        import Mesh
        m = Mesh.Mesh(str(sp))
        sad = {"file": sp.name, "volume_mm3": round(m.Volume, 1), "print_h": 13.0 + 24.0 / 60.0 + 13.0 / 3600.0, "filament_g": 517.83,
               "slicer": "Foot Saddle AB_0.6n_0.2mm_PLA_XLIS_13h24m.bgcode: 0.6 nozzle, 0.2 layer, PLA, 20 % infill, 13 h 24 m 13 s, 517.83 g"}
        for k, v in pieces.items():
            f = v.Volume / sad["volume_mm3"]
            sad.setdefault("estimate", {})[k] = {"h": round(sad["print_h"] * f, 1), "g": round(sad["filament_g"] * f), "scale": round(f, 4)}
        sad["total"] = {"h": round(sum(e["h"] for e in sad["estimate"].values()), 1), "g": sum(e["g"] for e in sad["estimate"].values())}
    mins = {}
    for r in rows:
        key = ("moving" if r["moves"] else "fixed")
        if key not in mins:
            mins[key] = r
    data = {"sentinel": "TOP_TIE_CHECK_OK", "pose_dz": pose_dz, "join_dz": join, "g_min": G_MIN, "sweep_step": SWEEP_STEP,
            "solids": solids, "bed": bed, "min": mins, "worst_moving": moving_rows[:25], "worst_fixed": fixed_rows[:25], "fails": fails,
            "by_design": design, "by_design_overlap": design_bad, "jackscrew_path": jpath, "jackscrew_path_fail": js_fail,
            "n_pairs": len(pairs), "n_sweep": len(sweep), "te_candidates": sorted(te), "te_rotating_skipped_by_radius": skipped, "r_min": round(R_MIN, 3),
            "saddle": sad, "check_step": str(step.relative_to(ROOT)), "elapsed_s": round(time.time() - t0, 1)}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=1), encoding="utf-8")
    ok = not fails and not design_bad and not js_fail
    print("%s min_moving %s min_fixed %s fails %d by_design_overlap %d jackscrew %s %.1f s" % (
        "TOP_TIE_CHECK_OK" if ok else "TOP_TIE_CHECK_RED", mins.get("moving"), mins.get("fixed"), len(fails), len(design_bad), [j["least"] for j in jpath], time.time() - t0), flush=True)


try:
    main()
except BaseException:
    import traceback
    print(traceback.format_exc(), flush=True)
    print("TOP_TIE_CHECK_FAIL", flush=True)
