"""Step 8.75 leg-symmetry probe (Design Note 63 (z)). Run under freecadcmd from the repo root:
    freecadcmd tests/probes/probe_step8_symmetry.py
Read-only on output/step8/*.step. Writes results/probes/step8_symmetry.json (sentinel SYM_OK).

DN 63 (z): all three legs are copies of leg b (column azimuth 30). For every built instance whose id carries a leg token a or c (a standalone "a" / "c" between
underscores or at the end of the id) the probe rotates the instance about the jig axis by (az_b - az_x) onto the twin id with the token replaced by b, and reads the
common volume (Shape.common) against the twin. Parts on the T base (EXEMPT, named) are measured and written but marked exempt. The pad azimuth of each
descent_pad_<x> is the azimuth of its centre of mass.
Env STEP8_SYM_OUT names another output file and STEP8_SYM_STEPDIR another STEP folder (known-bad control: today's layout, results/probes/step8_symmetry_control.json)."""
import json
import math
import os
import pathlib
import re
import sys
import time

ROOT = pathlib.Path(os.getcwd())
sys.path.insert(0, str(ROOT / "build_parts"))
import FreeCAD as App  # noqa: E402
import Import  # noqa: E402
import step8col as C  # noqa: E402

OUT = pathlib.Path(os.environ["STEP8_SYM_OUT"]) if os.environ.get("STEP8_SYM_OUT") else ROOT / "results" / "probes" / "step8_symmetry.json"
STEP_DIR = pathlib.Path(os.environ["STEP8_SYM_STEPDIR"]) if os.environ.get("STEP8_SYM_STEPDIR") else ROOT / "output" / "step8"
EXEMPT = {"foot_saddle": "sits on the T base: crossbar through columns a and b, stem to column c (DN 63 (c), (v))"}
TOKEN = re.compile(r"(?<=_)([ac])(?=_|$)")


def main():
    t0 = time.time()
    shapes = {}
    for fp in sorted(STEP_DIR.glob("*.step")):
        if fp.stem == "jig_assembly":
            continue
        doc = App.newDocument("sym_" + fp.stem)
        Import.insert(str(fp), doc.Name)
        for o in doc.Objects:
            if o.TypeId == "Part::Feature" and o.Shape.Solids:
                shapes[o.Label] = o.Shape.copy()
    pairs = []
    for iid in sorted(shapes):
        m = TOKEN.search(iid)
        if not m:
            continue
        x = m.group(1)
        twin = TOKEN.sub("b", iid, count=1)
        fam = TOKEN.sub("X", iid, count=1)
        ex = next((k for k in EXEMPT if iid.startswith(k + "_")), None)
        row = {"id": iid, "leg": x, "twin": twin, "family": fam, "exempt": EXEMPT[ex] if ex else None}
        if twin not in shapes:
            row.update({"vol": shapes[iid].Volume, "vol_twin": None, "common": None, "ratio": None})
            pairs.append(row)
            continue
        sh = shapes[iid].copy()
        ang = C.COL["b"] - C.COL[x]
        sh.rotate(App.Vector(0, 0, 0), App.Vector(0, 0, 1), ang)
        v, vt = shapes[iid].Volume, shapes[twin].Volume
        try:
            cv = sh.common(shapes[twin]).Volume
        except Exception as e:      # a failed boolean is recorded, never read as a match
            row.update({"vol": v, "vol_twin": vt, "common": None, "ratio": None, "error": str(e)[:120]})
            pairs.append(row)
            continue
        row.update({"angle": ang, "vol": round(v, 3), "vol_twin": round(vt, 3), "common": round(cv, 3), "ratio": cv / max(v, vt)})
        pairs.append(row)
    pads = {}
    for x in "abc":
        s = shapes.get(f"descent_pad_{x}")
        if s is not None:
            c = s.CenterOfMass
            pads[x] = round(math.degrees(math.atan2(c.y, c.x)) % 360.0, 4)
    data = {"sentinel": "SYM_OK", "run_started_epoch": t0, "instances": len(shapes), "col": C.COL, "exempt": EXEMPT, "pairs": pairs, "pad_azimuths": pads}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=1), encoding="utf-8")
    print("SYM_OK %d pairs, pads %s, %.1f s" % (len(pairs), pads, time.time() - t0), flush=True)


try:
    main()
except BaseException:
    import traceback
    traceback.print_exc()
    print("SYM_FAIL", flush=True)
