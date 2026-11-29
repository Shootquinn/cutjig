# Step 12.1a intake: pairwise overlap volume of meshing gears in the assembled pose (global frame).
# Opposite-sense helices on a mesh that should share sense (or the reverse) show as large overlap.
import os, json
import FreeCAD as App
import Part

OUT = r"C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig\research\quinn\cr_scratch\step12.1a_intake"
rows = json.load(open(os.path.join(OUT, "psru_dump.json")))
S = lambda k: Part.read(os.path.join(OUT, "psru_brep", rows[k]["file"])).Solids[0]
pairs = [(0, 3, "out planet a / out sun"), (0, 4, "out planet a / out ring"), (1, 4, "out planet b / out ring"),
         (6, 11, "in planet a / in sun"), (6, 12, "in planet a / in ring"), (8, 12, "in planet c / in ring"),
         (5, 0, "out carrier SOLID / out planet a"), (13, 6, "in carrier COMPOUND / in planet a"),
         (14, 3, "COMPOUND001 shaft / out sun"), (14, 11, "COMPOUND001 shaft / in sun")]
res = []
for a, b, name in pairs:
    A, B = S(a), S(b)
    try:
        v = A.common(B).Volume
    except Exception as ex:
        v = "err %s" % ex
    d = A.distToShape(B)[0]
    res.append(dict(pair=name, overlap_mm3=v, min_dist=round(d, 4)))
    print(name, v, round(d, 4), flush=True)
json.dump(res, open(os.path.join(OUT, "psru_interference.json"), "w"), indent=1)
print("SENTINEL psru_interference done")
