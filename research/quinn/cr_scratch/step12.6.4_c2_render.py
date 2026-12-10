"""Lane C2 renders (freecadcmd, repo root; read-only on the FCStds): output/topend/renders/c2_<part>.png per part, c2_mesh_drill_090.png and
c2_mesh_iris_090.png (gear sector and pinion at the drawn phase), c2_race_section.png (both bodies cut on the plane x = 0, race grooves and balls zone).
Matplotlib shaded tessellation: freecadcmd has no GUI."""
import json
import math
import os
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from mpl_toolkits.mplot3d.art3d import Poly3DCollection  # noqa: E402

ROOT = pathlib.Path(os.getcwd())
CACHE = ROOT / "parts_cache" / "topend"
RDIR = ROOT / "output" / "topend" / "renders"
MINE = ("te_drill_flange", "te_iris_bevel", "te_pinion_drill", "te_pinion_iris")
LIGHT = (0.4, -0.5, 0.75)
COL = {"te_drill_flange": "#3a3f47", "te_iris_bevel": "#55606e", "te_pinion_drill": "#b5651d", "te_pinion_iris": "#c98b2f"}


def shapes_of(pid):
    import FreeCAD as App
    import Part
    doc = App.openDocument(str(CACHE / f"{pid}.FCStd"))
    try:
        return {o.Label: Part.getShape(o).copy() for o in doc.Objects if o.TypeId == "PartDesign::Body"}
    finally:
        App.closeDocument(doc.Name)


def add(ax, sh, col, defl):
    pts, tri = sh.tessellate(defl)
    rgb = [int(col[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    polys, cols = [], []
    for t in tri:
        P = [pts[i] for i in t]
        n = (P[1] - P[0]).cross(P[2] - P[0])
        s = abs((n.x * LIGHT[0] + n.y * LIGHT[1] + n.z * LIGHT[2]) / (n.Length or 1.0))
        polys.append([(q.x, q.y, q.z) for q in P])
        cols.append([c * (0.3 + 0.7 * s) for c in rgb])
    ax.add_collection3d(Poly3DCollection(polys, facecolors=cols, edgecolors="none"))


def frame(ax, bb, title, elev=28, azim=-60):
    c = [(bb.XMin + bb.XMax) / 2, (bb.YMin + bb.YMax) / 2, (bb.ZMin + bb.ZMax) / 2]
    h = max(bb.XLength, bb.YLength, bb.ZLength) / 2 * 1.05
    ax.set_xlim(c[0] - h, c[0] + h)
    ax.set_ylim(c[1] - h, c[1] + h)
    ax.set_zlim(c[2] - h, c[2] + h)
    ax.set_box_aspect((1, 1, 1))
    ax.view_init(elev=elev, azim=azim)
    ax.set_xlabel("x_F")
    ax.set_ylabel("y_F")
    ax.set_zlabel("z_F")
    ax.set_title(title, fontsize=9)


def main():
    import FreeCAD as App
    import Part
    V = App.Vector
    RDIR.mkdir(parents=True, exist_ok=True)
    sh = {pid: shapes_of(pid) for pid in MINE}
    for pid in MINE:
        rec = json.loads((CACHE / f"{pid}.json").read_text(encoding="utf-8"))
        fig = plt.figure(figsize=(8, 7))
        ax = fig.add_subplot(111, projection="3d")
        bb = None
        for iid, s in sh[pid].items():
            add(ax, s, COL[pid], 0.3 if pid in ("te_drill_flange", "te_iris_bevel") else 0.1)
            bb = s.BoundBox if bb is None else bb.united(s.BoundBox)
        elev = -30 if pid == "te_drill_flange" else 30
        frame(ax, bb, f"{pid} ({len(sh[pid])} inst, {rec['material']}, {rec['mass_kg']} kg) z_F {bb.ZMin:.2f} to {bb.ZMax:.2f}", elev=elev)
        fig.savefig(RDIR / f"c2_{pid}.png", dpi=120)
        plt.close(fig)
        print("render", pid, flush=True)
    # mesh close-ups at the 90 deg pinions
    for s_, gear in (("drill", "te_drill_flange"), ("iris", "te_iris_bevel")):
        G = list(sh[gear].values())[0]
        z0 = G.BoundBox.ZMin
        clip = Part.makeBox(90, 70, 80, V(-45, 110, z0 - 25))
        gs = G.common(clip)
        P = sh[f"te_pinion_{s_}"][f"te_pinion_{s_}_090"]
        fig = plt.figure(figsize=(8, 7))
        ax = fig.add_subplot(111, projection="3d")
        add(ax, gs, COL[gear], 0.05)
        add(ax, P, COL[f"te_pinion_{s_}"], 0.05)
        bb = gs.BoundBox
        bb.add(P.BoundBox)
        frame(ax, bb, f"{s_} set: {gear} sector and te_pinion_{s_}_090 at the drawn phase", elev=-25 if s_ == "drill" else 25, azim=-35)
        fig.savefig(RDIR / f"c2_mesh_{s_}_090.png", dpi=120)
        plt.close(fig)
        print("render mesh", s_, flush=True)
    # race half-section on x = 0, y > 0
    fig, ax = plt.subplots(figsize=(9, 5))
    for gear in ("te_drill_flange", "te_iris_bevel"):
        G = list(sh[gear].values())[0]
        for w in G.slice(V(1, 0, 0), 0.0):
            for e in w.Edges:
                pts = e.discretize(Number=40)
                if min(q.y for q in pts) > 100:
                    ax.plot([q.y for q in pts], [q.z for q in pts], "-", lw=0.8, color=COL[gear])
    th = [i * 2 * math.pi / 72 for i in range(73)]
    ax.plot([151 + 6.35 * math.cos(t) for t in th], [13.480256 + 6.35 * math.sin(t) for t in th], "-", color="#888", lw=0.8)
    ax.set_aspect("equal")
    ax.set_xlim(100, 175)
    ax.set_xlabel("y_F at x_F 0 (r)")
    ax.set_ylabel("z_F")
    ax.set_title("C2 race: drill flange (lower V, apex 151.00, 4.50) and iris bevel (upper V, apex 151.00, 22.46); ball Ø12.70 drawn", fontsize=8)
    fig.savefig(RDIR / "c2_race_section.png", dpi=150)
    plt.close(fig)
    print("C2_RENDER_OK", flush=True)


try:
    main()
except BaseException:
    import traceback
    traceback.print_exc()
    print("C2_RENDER_FAIL", flush=True)
