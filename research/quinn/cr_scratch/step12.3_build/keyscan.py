"""List params keys read by the five specs' z expressions (z_rule, pose tip_z/vars, park_rule) with values."""
import sys, re, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "docs" / "sketches"))
import sketch_loader as L
P = L.Params()
KEY = re.compile(r"(?<![\w.])([a-z][a-z0-9_]*\.[a-z][a-z0-9_]*)")
found = {}
for s in ("s1", "s2", "s3", "s4", "s6"):
    sp = L.load_spec(ROOT / "docs" / "sketches" / f"{s}_spec.yaml")
    blobs = [json.dumps(r.get("z_rule")) for r in sp["features"]] + [json.dumps(sp.get("poses")), json.dumps(sp.get("park_rule"))]
    for b in blobs:
        for k in KEY.findall(b):
            if P.has(k):
                found.setdefault(k, set()).add(s)
for k in sorted(found):
    lf = P.leaf(k)
    print(f"{k:45s} {str(lf['value'])[:40]:40s} {lf.get('expr','')[:70]}")
