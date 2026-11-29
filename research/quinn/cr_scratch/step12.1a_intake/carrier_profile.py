# Max radius of carrier / spider solids per z band (global frame).
import os, json, math
import FreeCAD as App, Part
OUT = r"C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig\research\quinn\cr_scratch\step12.1a_intake"
rows = json.load(open(os.path.join(OUT, "psru_dump.json")))
res = {}
for k in (5, 13, 14):
    s = Part.read(os.path.join(OUT, "psru_brep", rows[k]["file"])).Solids[0]
    bb = s.BoundBox
    prof = []
    z = bb.ZMin + 0.25
    while z < bb.ZMax:
        pl = Part.makePlane(600, 600, App.Vector(-300, -300, z), App.Vector(0, 0, 1))
        sec = s.section(pl)
        rm = 0.0
        for e in sec.Edges:
            for p in e.discretize(Number=60):
                rm = max(rm, math.hypot(p.x, p.y))
        prof.append((round(z, 2), round(rm, 2)))
        z += 1.0
    res[rows[k]["label"]] = prof
    print(rows[k]["label"], flush=True)
json.dump(res, open(os.path.join(OUT, "carrier_profile.json"), "w"), indent=0)
print("SENTINEL carrier_profile done")
