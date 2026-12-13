"""12.6.7 build: one top ring Body from build_parts/pd_top_ring.py without save or export (search pass only), for iteration.
TRIAL_DESIGN=tower|bridge. Writes trial_<design>.FCStd and trial_<design>.json (sharp edges, Body frame) beside this file. Sentinel TRIAL_OK."""
import json, math, os, sys, pathlib
ROOT = pathlib.Path("C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig")
os.chdir(str(ROOT))
sys.path.insert(0, str(ROOT / "build_parts"))
import step8pd as pd
pd.run = lambda m: None
import pd_top_ring as T
import step8lib as L
HERE = ROOT / "research/quinn/cr_scratch/step12.6.7_build"
des = os.environ.get("TRIAL_DESIGN", "tower")
try:
    p = L.params(); Tw = pd.load_module("tower"); zt = Tw.dims(p)["zt"]
    pb = pd.PartBuild("trial_" + des, {})
    if des == "tower":
        b, inf = T.build_tower_body(pb, "a", zt, Tw.C.COL["a"])
    else:
        b, inf = T.build_bridge_body(pb, 90.0, zt)
    pb.doc.recompute()
    sh = b.Shape.copy(); sh.Placement = pd._App().Placement()
    print("TRIAL_BODY", des, "valid", sh.isValid(), "solids", len(sh.Solids), "volume %.1f" % sh.Volume, "fillets", inf["fillets"], "gussets", inf["gussets"], flush=True)
    rows = []
    import Part
    for e in sh.Edges:
        k = T.is_concave(sh, e)
        if k in ("concave", "convex"):
            m = T.emid(e)
            fs = []
            for f in sh.ancestorsOfType(e, Part.Face):
                if not any(f.isSame(g) for g in fs):
                    fs.append(f)
            rows.append({"kind": k, "mid": [round(m.x, 1), round(m.y, 1), round(m.z - zt, 2)], "len": round(e.Length, 2),
                         "narrow": any(T.face_width(f) < T.BREAK_MIN_FACE for f in fs), "faces": sorted(type(f.Surface).__name__ for f in fs)})
    (HERE / f"trial_{des}.json").write_text(json.dumps({"zt": zt, "rows": rows, "fillets": inf["fillets"]}, indent=0))
    pb.doc.saveAs(str(HERE / f"trial_{des}.FCStd"))
    print("TRIAL_OK", des, flush=True)
except BaseException:
    import traceback; traceback.print_exc(); print("TRIAL_FAIL", flush=True)
