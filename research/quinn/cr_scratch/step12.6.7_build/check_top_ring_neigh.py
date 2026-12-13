"""12.6.7 build: top ring segments against their declared neighbours only (no sweep): own tower, its stop-face lock nuts, top guide, lift and stab rails
(Sean's jig_assembly start pose; these do not move), and the stacked-lap ring neighbours. Motor envelopes are in check_top_ring_motors.py.
Rules: by-design contact (ring on its tower, lap pairs) common <= 0.12 mm3 (the 12.6.6a lap value); everything else distance >= G_MIN 10 except the
lock nuts (1.2 in 12.6.6a, in the nut pockets). Writes check_top_ring_neigh.json; sentinel TOP_RING_NEIGH_OK / FAIL.
Run from the repo root: freecadcmd research/quinn/cr_scratch/step12.6.7_build/check_top_ring_neigh.py"""
import json, os, pathlib, sys, time
ROOT = pathlib.Path("C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig")
os.chdir(str(ROOT))
os.environ["TOPEND_NO_MAIN"] = "1"
sys.path.insert(0, str(ROOT / "tests" / "probes")); sys.path.insert(0, str(ROOT / "build_parts"))
try:
    import probe_topend_clash as P
    t0 = time.time()
    ring = {}
    for part in ("top_ring_tower", "top_ring_bridge"):
        ring.update({k: v for k, v in P.fcstd_shapes(ROOT / "parts_cache" / "step8" / f"{part}.FCStd").items() if k.startswith("top_ring_")})
    ash = P.sean_assembly_shapes()
    NB = {"top_ring_tower_a": ("90", "210"), "top_ring_tower_b": ("90", "330"), "top_ring_tower_c": ("210", "330")}
    rows, ok = [], len(ring) == 6
    for x in "abc":
        rid = f"top_ring_tower_{x}"
        for oid, rule in ((f"tower_{x}", "contact"), (f"head_tower_{x}_2", "nut"), (f"head_tower_{x}_3", "nut"), (f"top_guide_{x}", "gap"), (f"rail_lift_{x}", "gap"), (f"rail_stab_{x}", "gap")):
            o = ash.get(oid)
            if o is None:
                rows.append({"ring": rid, "other": oid, "missing": True}); ok = False; continue
            d = ring[rid].distToShape(o)[0]
            com = ring[rid].common(o).Volume if d < 1e-6 else 0.0
            good = (com <= 0.12) if rule in ("contact", "nut") else (d >= 10.0 - 1e-6)
            if rule == "nut":
                good = good and d >= 1.0
            rows.append({"ring": rid, "other": oid, "rule": rule, "least": round(d, 3), "common_mm3": round(com, 3), "ok": good}); ok &= good
        for lb in NB[rid]:
            bid = f"top_ring_bridge_{lb}"
            d = ring[rid].distToShape(ring[bid])[0]
            com = ring[rid].common(ring[bid]).Volume if d < 1e-6 else 0.0
            good = round(com, 2) <= 0.12          # 12.6.6a lap value 0.12 (probe_top_ring, by design)
            rows.append({"ring": rid, "other": bid, "rule": "lap", "least": round(d, 3), "common_mm3": round(com, 4), "ok": good}); ok &= good
    out = ROOT / "research/quinn/cr_scratch/step12.6.7_build/check_top_ring_neigh.json"
    out.write_text(json.dumps({"ok": ok, "rows": rows, "elapsed_s": round(time.time() - t0, 1)}, indent=1))
    print(("TOP_RING_NEIGH_OK" if ok else "TOP_RING_NEIGH_FAIL"), len(rows), "pairs", round(time.time() - t0, 1), "s", flush=True)
except BaseException:
    import traceback; traceback.print_exc(); print("TOP_RING_NEIGH_FAIL", flush=True)
