"""Lane C1 checks and renders. Run under freecadcmd from the repo root. Read-only on the FCStds.
Writes research/quinn/cr_scratch/step12.6.4_c1/check_c1.json and output/topend/renders/c1_<part>.png."""
import json
import math
import os
import pathlib
import time
from collections import defaultdict

import FreeCAD as App
import Part
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from mpl_toolkits.mplot3d.art3d import Poly3DCollection  # noqa: E402

ROOT = pathlib.Path(os.getcwd())
CACHE = ROOT / "parts_cache" / "topend"
OUT = ROOT / "research" / "quinn" / "cr_scratch" / "step12.6.4_c1" / "check_c1.json"
RDIR = ROOT / "output" / "topend" / "renders"
MINE = ("te_backcap_cup", "te_backcap_plate", "te_ring_spacer_lower", "te_ring_spacer_mid")
NEIGH = ("te_dowel_barrel", "te_dowel_ring_pin", "te_ptfe_washer", "te_fastener_heads")
t0 = time.time()


def load(pid):
    rec = json.loads((CACHE / f"{pid}.json").read_text(encoding="utf-8"))
    doc = App.openDocument(str(CACHE / f"{pid}.FCStd"))
    objs = {o.Label: o for o in doc.Objects if o.TypeId == "PartDesign::Body" or (o.TypeId == "Part::Feature" and not o.getParentGeoFeatureGroup())}
    out = {}
    for ins in rec["instances"]:
        out[ins["id"]] = Part.getShape(objs[ins["id"]]).copy()
    App.closeDocument(doc.Name)
    return rec, out


def axis_groups(sh, radius, tol=1e-4):
    """Distinct cylinder axes (line through location along direction) of the given radius; returns list of (point, dir)."""
    axes = []
    for f in sh.Faces:
        s = f.Surface
        if type(s).__name__ != "Cylinder" or abs(s.Radius - radius) > tol:
            continue
        c, d = s.Center, s.Axis
        d = d if (d.z > 1e-9 or (abs(d.z) < 1e-9 and (d.x > 1e-9 or (abs(d.x) < 1e-9 and d.y > 0)))) else d.negative()
        new = True
        for (c0, d0) in axes:
            if (d0.cross(d)).Length < 1e-6 and ((c - c0).cross(d0)).Length < 1e-4:
                new = False
                break
        if new:
            axes.append((c, d))
    return axes


def planes_at(sh, z, tol=1e-6):
    return [f for f in sh.Faces if type(f.Surface).__name__ == "Plane" and abs(f.BoundBox.ZMin - z) < tol and abs(f.BoundBox.ZMax - z) < tol]


res = {"parts": {}, "pairs": [], "neighbours": []}
shapes, recs = {}, {}
for pid in MINE:
    rec, sh = load(pid)
    recs[pid] = rec
    shapes.update(sh)
for pid in NEIGH:
    try:
        rec, sh = load(pid)
        recs[pid] = rec
        shapes.update({k: v for k, v in sh.items()})
    except Exception as e:  # neighbour lane not built yet
        res["neighbours"].append({"part": pid, "error": str(e)})

cup, plate = shapes["te_backcap_cup"], shapes["te_backcap_plate"]
cnt = {}
cnt["te_backcap_cup"] = {
    "bore D20.5 (cyl r 10.25)": len(axis_groups(cup, 10.25)), "bore D206 (cyl r 103)": len(axis_groups(cup, 103.0)),
    "bore D220 (cyl r 110)": len(axis_groups(cup, 110.0)),
    "bolt hole D6.6 axes": len([a for a in axis_groups(cup, 3.3) if abs(a[1].z) > 0.999]),
    "nut pocket roofs": len(planes_at(cup, recs["te_backcap_cup"]["record"]["nut_pockets"][3][1])), "nut pocket floors": len(planes_at(cup, recs["te_backcap_cup"]["record"]["nut_pockets"][3][0])),
    "radial D4 axes": len([a for a in axis_groups(cup, 2.0) if abs(a[1].z) < 1e-9]),
    "radial D4 axes at z -80.3": len([a for a in axis_groups(cup, 2.0) if abs(a[0].z + 80.3) < 1e-6]),
    "radial D4 axes at z -48.2": len([a for a in axis_groups(cup, 2.0) if abs(a[0].z + 48.2) < 1e-6]),
    "radial D4 axes at z -123.5": len([a for a in axis_groups(cup, 2.0) if abs(a[0].z + 123.5) < 1e-6]),
}
bh_ax = [a for a in axis_groups(cup, 3.3)]
cnt["te_backcap_cup"]["bolt axis r (min, max)"] = [round(min(math.hypot(a[0].x, a[0].y) for a in bh_ax), 4), round(max(math.hypot(a[0].x, a[0].y) for a in bh_ax), 4)]
bh_faces = [f for f in cup.Faces if type(f.Surface).__name__ == "Cylinder" and abs(f.Surface.Radius - 3.3) < 1e-4]
cnt["te_backcap_cup"]["bolt hole z span"] = [round(min(f.BoundBox.ZMin for f in bh_faces), 4), round(max(f.BoundBox.ZMax for f in bh_faces), 4)]
cnt["te_backcap_plate"] = {
    "bore D141 (cyl r 70.5)": len(axis_groups(plate, 70.5)), "socket D152.6 (cyl r 76.3)": len(axis_groups(plate, 76.3)),
    "OD D220 (cyl r 110)": len(axis_groups(plate, 110.0)),
    "radial D4 axes at z -123.5": len([a for a in axis_groups(plate, 2.0) if abs(a[0].z + 123.5) < 1e-6 and abs(a[1].z) < 1e-9]),
}
for pid in MINE:
    s = shapes[pid]
    b = s.BoundBox
    ex = [b.XLength, b.YLength, b.ZLength]
    res["parts"][pid] = {"valid": s.isValid(), "solids": len(s.Solids), "shells": len(s.Shells), "volume": round(s.Volume, 3),
                         "bbox": [round(v, 3) for v in (b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax)], "extents": [round(e, 3) for e in ex],
                         "round_ok": max(ex) <= 360 and abs(ex[0] - ex[1]) <= 0.01 * max(ex[:2]), "counts": cnt.get(pid, {})}
# angular positions of the radial holes in the cup and plate
for pid, sh in (("te_backcap_cup", cup), ("te_backcap_plate", plate)):
    res["parts"][pid]["radial_hole_theta_z"] = sorted({(round(math.degrees(math.atan2(a[1].y, a[1].x)) % 360, 3), round(a[0].z, 3))
                                                       for a in axis_groups(sh, 2.0) if abs(a[1].z) < 1e-9})
# radial holes are lines through z axis: the axis direction sign is arbitrary; fold to the azimuth that carries the hole
for pid, sh in (("te_backcap_cup", cup), ("te_backcap_plate", plate)):
    th = []
    for f in sh.Faces:
        s = f.Surface
        if type(s).__name__ == "Cylinder" and abs(s.Radius - 2.0) < 1e-4:
            c = f.CenterOfMass
            th.append((round(math.degrees(math.atan2(c.y, c.x)) % 360, 1), round(s.Center.z if abs(s.Axis.z) > 0.5 else c.z, 2)))
    res["parts"][pid]["radial_hole_azimuth_z"] = sorted(set(th))

# pairs among my parts and against neighbour instances
ids_m = list(MINE)
ids_all = ids_m + [i for i in shapes if i not in MINE]
for i, a in enumerate(ids_m):
    for b in ids_all[i + 1:]:
        A, C = shapes[a].BoundBox, shapes[b].BoundBox
        if not A.intersect(C):
            continue
        v = shapes[a].common(shapes[b]).Volume
        d = shapes[a].distToShape(shapes[b])[0]
        res["pairs"].append({"a": a, "b": b, "common_mm3": round(v, 5), "dist": round(d, 5), "mine": b in MINE})
# z-face mates among my parts
z = {pid: (shapes[pid].BoundBox.ZMin, shapes[pid].BoundBox.ZMax) for pid in MINE}
res["z_mates"] = {
    "cup rim / plate bottom": round(z["te_backcap_plate"][0] - z["te_backcap_cup"][0], 6),
    "plate top / lower spacer bottom": round(z["te_ring_spacer_lower"][0] - z["te_backcap_plate"][1], 6),
    "lower spacer top / held output ring bottom -88.3": round(-88.3 - z["te_ring_spacer_lower"][1], 6),
    "held output ring top -72.3 / mid spacer bottom": round(z["te_ring_spacer_mid"][0] + 72.3, 6),
    "mid spacer top / held input ring bottom -56.2": round(-56.2 - z["te_ring_spacer_mid"][1], 6),
}
res["r_mates"] = {pid: round(max(math.hypot(v.X, v.Y) for v in shapes[pid].Vertexes), 6) for pid in MINE[1:]}
res["seconds"] = round(time.time() - t0, 1)
OUT.write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
print("C1_CHECK", json.dumps(res, default=str), flush=True)

RDIR.mkdir(parents=True, exist_ok=True)
Lt = (0.4, -0.5, 0.75)
for pid in MINE:
    rgb = [0x55 / 255, 0xA8 / 255, 0x68 / 255]
    sh = shapes[pid]
    fig = plt.figure(figsize=(7, 6))
    ax = fig.add_subplot(111, projection="3d")
    pts, tri = sh.tessellate(0.3)
    polys, cols = [], []
    for t in tri:
        P = [pts[i] for i in t]
        n = (P[1] - P[0]).cross(P[2] - P[0])
        s = abs((n.x * Lt[0] + n.y * Lt[1] + n.z * Lt[2]) / (n.Length or 1.0))
        polys.append([(q.x, q.y, q.z) for q in P])
        cols.append([c * (0.35 + 0.65 * s) for c in rgb])
    ax.add_collection3d(Poly3DCollection(polys, facecolors=cols, edgecolors="none"))
    b = sh.BoundBox
    c = [(b.XMin + b.XMax) / 2, (b.YMin + b.YMax) / 2, (b.ZMin + b.ZMax) / 2]
    h = max(b.XLength, b.YLength, b.ZLength) / 2 * 1.05
    ax.set_xlim(c[0] - h, c[0] + h); ax.set_ylim(c[1] - h, c[1] + h); ax.set_zlim(c[2] - h, c[2] + h)
    ax.set_box_aspect((1, 1, 1))
    ax.view_init(elev=28 if pid != "te_backcap_cup" else -25, azim=-60)
    ax.set_xlabel("x_F"); ax.set_ylabel("y_F"); ax.set_zlabel("z_F")
    ax.set_title(f"{pid} (PETG, print) z_F {b.ZMin:.2f} to {b.ZMax:.2f}", fontsize=9)
    fig.savefig(RDIR / f"c1_{pid}.png", dpi=110)
    plt.close(fig)
print(f"C1_RENDER_OK {len(MINE)} PNG {time.time() - t0:.1f} s", flush=True)
