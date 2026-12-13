"""12.6.7 build: classify the sharp edges in trial_<design>.json / final sharp json (Body frame, z from zt). Plain python."""
import json, math, sys
des = sys.argv[1]; path = sys.argv[2] if len(sys.argv) > 2 else f"trial_{des}.json"
d = json.load(open(path)); d = d.get(des, d); rows = d["rows"] if "rows" in d else d
lapc = [(r * math.cos(math.radians(s * 30)), r * math.sin(math.radians(s * 30))) for s in (-1, 1) for r in (303.0, 330.0)]
holes = lapc + ([(326.0, -15.0), (326.0, 15.0)] if des == "tower" else [])
ztop = 12.0 if des == "tower" else 24.0
def ex(r):
    x, y, z = r["mid"]
    if any(math.hypot(x - a, y - b) < 9.0 for a, b in holes): return "hole"
    if des == "tower" and r["kind"] == "concave" and 294.95 <= x <= 341.45 and abs(y) <= 30.45 and z <= 0.05: return "cup interior"
    if des == "tower" and r["kind"] == "concave" and x < 296 and 30.35 <= abs(y) <= 36.45: return "cup arm end"
    if z >= ztop - 0.7: return "top"
    return None
cc = [r for r in rows if r["kind"] == "concave" and not ex(r)]
cv = [r for r in rows if r["kind"] == "convex" and not ex(r) and not r.get("narrow")]
print(des, "concave", len(cc), "convex", len(cv), "convex >= 3.0", sum(r["len"] >= 3.0 for r in cv))
print("concave > 6:"); [print("  ", r["mid"], r["len"], r.get("faces")) for r in sorted(cc, key=lambda r: -r["len"]) if r["len"] > 6.0]
print("convex >= 3:"); [print("  ", r["mid"], r["len"], r.get("faces")) for r in sorted(cv, key=lambda r: -r["len"]) if r["len"] >= 3.0]
