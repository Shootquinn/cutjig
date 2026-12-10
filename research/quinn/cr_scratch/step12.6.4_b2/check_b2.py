"""Lane B2 internal sweep and renders. Run under freecadcmd from the repo root. Read-only on the FCStds.
Writes research/quinn/cr_scratch/step12.6.4_b2/internal_b2.json and output/topend/renders/b2_<part>.png."""
import json
import math
import os
import pathlib
import time

import FreeCAD as App
import Part
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from mpl_toolkits.mplot3d.art3d import Poly3DCollection  # noqa: E402

ROOT = pathlib.Path(os.getcwd())
CACHE = ROOT / "parts_cache" / "topend"
OUT = ROOT / "research" / "quinn" / "cr_scratch" / "step12.6.4_b2" / "internal_b2.json"
RDIR = ROOT / "output" / "topend" / "renders"
MINE = tuple(os.environ.get("B2_PARTS").split(",")) if os.environ.get("B2_PARTS") else ("te_rod", "te_iris_flange", "te_carrier_out_top", "te_race_ball", "te_planet_pin_in", "te_planet_pin_out", "te_dowel_barrel", "te_dowel_ring_pin",
        "te_dowel_iris_flange", "te_cross_pin", "te_thrust_washer", "te_ptfe_washer", "te_sun_bushing_upper", "te_retainer_in",
        "te_fastener_heads")
COL = {"PETG": "#55A868", "steel": "#8C8C8C", "aluminium": "#C0C8D0", "sintered bronze": "#C49A45", "PTFE": "#F2F2F2", "none": "#C44E52"}
t0 = time.time()
shapes, owner = {}, {}
for pid in MINE:
    rec = json.loads((CACHE / f"{pid}.json").read_text(encoding="utf-8"))
    doc = App.openDocument(str(CACHE / f"{pid}.FCStd"))
    objs = {o.Label: o for o in doc.Objects if o.TypeId == "PartDesign::Body" or (o.TypeId == "Part::Feature" and not o.getParentGeoFeatureGroup())}
    for ins in rec["instances"]:
        shapes[ins["id"]] = Part.getShape(objs[ins["id"]]).copy()
        owner[ins["id"]] = pid
    App.closeDocument(doc.Name)


def bb(s):
    b = s.BoundBox
    return (b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax)


ids = sorted(shapes) if not os.environ.get("B2_RENDER_ONLY") else []
pairs, over, touch = 0, [], []
B = {i: bb(shapes[i]) for i in ids}
for a_i, a in enumerate(ids):
    for b in ids[a_i + 1:]:
        pairs += 1
        A, C = B[a], B[b]
        if any(max(A[k], C[k]) - min(A[k + 3], C[k + 3]) > 1e-6 for k in range(3)):
            continue
        v = shapes[a].common(shapes[b]).Volume
        d = shapes[a].distToShape(shapes[b])[0]
        if v > 0.01:
            over.append([a, b, round(v, 4)])
        if d < 1e-6:
            touch.append([a, b, round(v, 6)])
res = {"instances": len(ids), "pairs": pairs, "over_0.01": over, "contacts_line_to_line": touch, "seconds": round(time.time() - t0, 1)}
OUT.write_text(json.dumps(res, indent=1), encoding="utf-8")
print(f"B2_INTERNAL {len(ids)} instances {pairs} pairs, {len(over)} over 0.01 mm3, {len(touch)} contacts", flush=True)

# renders: one PNG per part, isometric, shaded by facet normal
RDIR.mkdir(parents=True, exist_ok=True)
L = (0.4, -0.5, 0.75)
for pid in MINE:
    rec = json.loads((CACHE / f"{pid}.json").read_text(encoding="utf-8"))
    base = COL.get(rec["material"], "#999999")
    rgb = [int(base[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    fig = plt.figure(figsize=(7, 6))
    ax = fig.add_subplot(111, projection="3d")
    lo, hi = [1e9] * 3, [-1e9] * 3
    for ins in rec["instances"]:
        sh = shapes[ins["id"]]
        pts, tri = sh.tessellate(0.05 if sh.BoundBox.DiagonalLength < 60 else 0.2)
        polys, cols = [], []
        for t in tri:
            P = [pts[i] for i in t]
            u, w = P[1] - P[0], P[2] - P[0]
            n = u.cross(w)
            ln = n.Length or 1.0
            s = abs((n.x * L[0] + n.y * L[1] + n.z * L[2]) / ln)
            polys.append([(q.x, q.y, q.z) for q in P])
            cols.append([c * (0.35 + 0.65 * s) for c in rgb])
        ax.add_collection3d(Poly3DCollection(polys, facecolors=cols, edgecolors="none"))
        for k in range(3):
            lo[k], hi[k] = min(lo[k], ins["bbox"][k]), max(hi[k], ins["bbox"][k + 3])
    c = [(lo[k] + hi[k]) / 2 for k in range(3)]
    h = max(hi[k] - lo[k] for k in range(3)) / 2 * 1.05
    ax.set_xlim(c[0] - h, c[0] + h); ax.set_ylim(c[1] - h, c[1] + h); ax.set_zlim(c[2] - h, c[2] + h)
    ax.set_box_aspect((1, 1, 1))
    ax.view_init(elev=28, azim=-60)
    ax.set_xlabel("x_F"); ax.set_ylabel("y_F"); ax.set_zlabel("z_F")
    ax.set_title(f"{pid} ({len(rec['instances'])} inst, {rec['material']}, {rec['make']}) z_F {lo[2]:.2f} to {hi[2]:.2f}", fontsize=9)
    fig.savefig(RDIR / f"b2_{pid}.png", dpi=110)
    plt.close(fig)
print(f"B2_RENDER_OK {len(MINE)} PNG {time.time() - t0:.1f} s", flush=True)
