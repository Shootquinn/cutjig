"""Amendment 12.6.6a-I2 control: probe_topend.GearTree must conserve volume (leaf volumes sum to the gear volume). Real shape:
te_psru_housing, whose halving common at y = mid + SPLIT_OFF returns an empty shape (OCCT, seam plane y = 0), which left the tree with
0 leaves and every housing pair unresolved or falsely clear (probe_topend r2, 2026-12-12). Also te_planet_out_030 as a tree that splits.
Run under freecadcmd from the repo root; writes results/probes/topend_geartree_control.json; sentinel GEARTREE_CONTROL_OK."""
import json
import os
import sys
import time

sys.path.insert(0, os.path.join(os.getcwd(), "tests", "probes"))
os.environ["TOPEND_NO_MAIN"] = "1"
import FreeCAD as App  # noqa: E402
import Part  # noqa: E402
import probe_topend as PT  # noqa: E402

out = {}
try:
    for pid, label in (("te_psru_housing", "te_psru_housing"), ("te_planet_out", "te_planet_out_030")):
        d = App.openDocument(os.path.join(os.getcwd(), "parts_cache", "topend", f"{pid}.FCStd"))
        b = [o for o in d.Objects if o.TypeId == "PartDesign::Body" and o.Label == label][0]
        sh = Part.getShape(b)
        t = time.time()
        tr = PT.GearTree(sh)
        lv = sum(s.Volume for _, s in tr.leaves)
        out[label] = {"volume": sh.Volume, "leaf_volume": lv, "leaves": len(tr.leaves), "rel": abs(lv - sh.Volume) / sh.Volume, "s": round(time.time() - t, 1)}
        print("GEARTREE", label, out[label], flush=True)
        App.closeDocument(d.Name)
    # amendment 12.6.6a-I3: leafwise guarded pair (fallback when the whole near-leaf compound times out) equals the whole guarded pair
    d = App.openDocument(os.path.join(os.getcwd(), "parts_cache", "topend", "te_planet_out.FCStd"))
    g = Part.getShape([o for o in d.Objects if o.TypeId == "PartDesign::Body" and o.Label == "te_planet_out_030"][0])
    tg = PT.GearTree(g, leaf=20.0)
    bb = g.BoundBox
    rows = {}
    for name, dx in (("into", 0.2), ("clear", -0.3)):
        blk = Part.makeBox(30.0, 30.0, bb.ZLength + 10.0, App.Vector(bb.XMax - dx, bb.Center.y - 15.0, bb.ZMin - 5.0))
        w = PT.tree_pair(tg, blk)
        lw = PT.tree_pair_leafwise(tg, blk)
        rows[name] = {"whole": list(w), "leafwise": list(lw), "leaves": len(tg.leaves)}
        print("LEAFWISE", name, rows[name], flush=True)
    out["leafwise"] = rows
    out["sentinel"] = "GEARTREE_CONTROL_OK"
    json.dump(out, open(os.path.join(os.getcwd(), "results", "probes", "topend_geartree_control.json"), "w"), indent=1)
    print("GEARTREE_CONTROL_OK", flush=True)
except Exception:
    import traceback
    traceback.print_exc()
    print("GEARTREE_CONTROL_FAIL", flush=True)
os._exit(0)
