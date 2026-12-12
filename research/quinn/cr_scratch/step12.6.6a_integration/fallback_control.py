"""Amendment 12.6.6a-I6 control, fast fixture (under 2 min): probe_topend_6a.fallback_pair against the whole guarded pair on a
toothed disc stand-in (D40 x 20 cylinder with 12 slots, LEAF 60 so one GearTree leaf; the leaf path, clip and cap are the ones the probe
uses) and a 30 mm block at contact (0.2 in), 0.3 clear, 5 clear (gap_min 7) and 20 clear. Run under freecadcmd from the repo root;
writes results/probes/topend_6a_fallback_control.json; sentinel FALLBACK_CONTROL_OK."""
import json
import os
import sys
import time

sys.path.insert(0, os.path.join(os.getcwd(), "tests", "probes"))
os.environ["TOPEND_NO_MAIN"] = "1"
os.environ["TOPEND6A_NO_MAIN"] = "1"   # importing probe_topend_6a must not run its main (red3 ran the full probe on import)
import FreeCAD as App  # noqa: E402
import Part  # noqa: E402
import probe_topend as PT  # noqa: E402
import probe_topend_6a as P6  # noqa: E402

t0 = time.time()
out = {}
try:
    g = Part.makeCylinder(20.0, 20.0)
    for k in range(12):
        s = Part.makeBox(6.0, 3.0, 22.0, App.Vector(16.0, -1.5, -1.0))
        s.rotate(App.Vector(), App.Vector(0, 0, 1), 30.0 * k + 15.0)
        g = g.cut(s)
    fb = {}
    for name, dx, gap in (("into", 0.2, 1.0), ("clear_0_3", -0.3, 1.0), ("clear_5", -5.0, 7.0), ("far", -20.0, 1.0)):
        blk = Part.makeBox(30.0, 30.0, 30.0, App.Vector(20.0 - dx, -15.0, -5.0))
        w = PT.guarded_pair(g, blk, PT.CONTACT_TOL)
        f = P6.fallback_pair(g, blk, gap)
        fb[name] = {"whole": list(w), "fallback": list(f), "gap_min": gap}
        print("FALLBACK", name, fb[name], flush=True)
    out = {"fallback": fb, "elapsed_s": round(time.time() - t0, 1), "sentinel": "FALLBACK_CONTROL_OK"}
    json.dump(out, open(os.path.join(os.getcwd(), "results", "probes", "topend_6a_fallback_control.json"), "w"), indent=1)
    print("FALLBACK_CONTROL_OK", out["elapsed_s"], flush=True)
except Exception:
    import traceback
    traceback.print_exc()
    print("FALLBACK_CONTROL_FAIL", flush=True)
os._exit(0)
