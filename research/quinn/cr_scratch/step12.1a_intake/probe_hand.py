# Direct hand probe: point-in-solid sampling on a circle at two z levels; track one tooth.
import os, json, math
import FreeCAD as App, Part
OUT = r"C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig\research\quinn\cr_scratch\step12.1a_intake"
rows = json.load(open(os.path.join(OUT, "psru_dump.json")))
def centres(s, cx, cy, r, z, a0, a1, n=400):
    ins = []
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n
        p = App.Vector(cx + r * math.cos(a), cy + r * math.sin(a), z)
        ins.append(s.isInside(p, 1e-6, True))
    # centre of first full run of material
    runs = []; st = None
    for i, v in enumerate(ins):
        if v and st is None: st = i
        if not v and st is not None: runs.append((st, i - 1)); st = None
    return [math.degrees(a0 + (a1 - a0) * (0.5 * (u + w)) / n) for u, w in runs if u > 0]
for k, r, (za, zb) in ((0, 38.9, (15.0, 25.0)), (4, 99.75, (15.0, 25.0)), (3, 19.6, (15.0, 25.0)), (6, 19.1, (47.0, 57.0)), (11, 59.7, (47.0, 57.0)), (12, 99.75, (47.0, 57.0))):
    s = Part.read(os.path.join(OUT, "psru_brep", rows[k]["file"])).Solids[0]
    cx, cy = rows[k]["gplace"][0][:2]
    A = centres(s, cx, cy, r, za, 0, math.radians(30)); B = centres(s, cx, cy, r, zb, 0, math.radians(30))
    print(rows[k]["label"], "z", za, [round(x, 3) for x in A], "z", zb, [round(x, 3) for x in B])
print("SENTINEL")
