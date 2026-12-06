"""Step 12.2 renders (system Python, matplotlib): five isometric PNGs from the FreeCAD tessellation of each pose and a
section through screw c (plane x = 0 holds the drill axis and the screw c axis at theta 270) at load.
Usage: python s3d_render.py <mesh dir>. Placement check: each mesh's vertex box is compared to solids_<pose>.json first.
"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Polygon  # noqa: E402
from mpl_toolkits.mplot3d.art3d import Poly3DCollection  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
POSES = ("load", "start", "capture_end", "park", "top_stop")
COL = {"fixed": "#8c96a0", "moves": "#d9822b", "base_part": "#3b7dd8", "assumed_envelope": "#c23b3b", "rotated_copy": "#9aa89a"}


def colour(s):
    if s["form"] in ("base_part", "assumed_envelope", "rotated_copy"):
        return COL[s["form"]]
    return COL["moves"] if s["moves"] else COL["fixed"]


def check_placement(mesh, sols):
    worst = 0.0
    for i, m in mesh.items():
        b = sols[i]["bbox"]
        xs = list(zip(*m["v"]))
        got = [min(xs[0]), min(xs[1]), min(xs[2]), max(xs[0]), max(xs[1]), max(xs[2])]
        worst = max(worst, max(abs(g - w) for g, w in zip(got, b)))
    return worst


def iso(pose, mdir):
    mesh = json.loads((Path(mdir) / f"mesh_{pose}.json").read_text())
    sols = {s["id"]: s for s in json.loads((OUT / f"solids_{pose}.json").read_text(encoding="utf-8"))["solids"]}
    off = check_placement(mesh, sols)
    fig = plt.figure(figsize=(12, 14), dpi=110)
    ax = fig.add_subplot(projection="3d")
    for i, m in mesh.items():
        tris = [[m["v"][k] for k in f] for f in m["f"]]
        if not tris:
            continue
        s = sols[i]
        pc = Poly3DCollection(tris, facecolor=colour(s), edgecolor="none", alpha=0.35 if s["form"] == "assumed_envelope" else 1.0,
                              linewidth=0)
        ax.add_collection3d(pc)
    ax.set_xlim(-700, 700)
    ax.set_ylim(-700, 700)
    ax.set_zlim(0, 2150)
    ax.set_box_aspect((1400, 1400, 2150))
    ax.view_init(elev=25, azim=-60)
    ax.set_xlabel("x (mm)")
    ax.set_ylabel("y (mm)")
    ax.set_zlabel("z_S (mm)")
    tip = json.loads((OUT / f"solids_{pose}.json").read_text(encoding="utf-8"))["tip_z_S"]
    ax.set_title(f"Step 12.2 3D sketch assembly, pose {pose} (tip {tip:.2f} z_S); grey fixed, orange moving, blue Step 7 base parts, "
                 "green-grey rotated copies, red ASSUMED envelopes", fontsize=9)
    p = HERE / f"iso_{pose}.png"
    fig.savefig(p, bbox_inches="tight")
    plt.close(fig)
    return p, off


def section(pose, mdir):
    sec = json.loads((Path(mdir) / f"section_x0_{pose}.json").read_text())
    sols = {s["id"]: s for s in json.loads((OUT / f"solids_{pose}.json").read_text(encoding="utf-8"))["solids"]}
    fig, ax = plt.subplots(figsize=(10, 16), dpi=110)
    for i, wires in sec.items():
        for w in wires:
            if len(w) < 3:
                continue
            ax.add_patch(Polygon(w, closed=True, facecolor=colour(sols[i]), edgecolor="k", linewidth=0.3, alpha=0.8))
        if wires and wires[0]:
            ys = [p[0] for w in wires for p in w]
            zs = [p[1] for w in wires for p in w]
            if (max(ys) - min(ys)) * (max(zs) - min(zs)) > 400:
                ax.text((max(ys) + min(ys)) / 2, (max(zs) + min(zs)) / 2, i, fontsize=4, ha="center", va="center")
    ax.set_xlim(-420, 420)
    ax.set_ylim(0, 2150)
    ax.set_aspect("equal")
    ax.set_xlabel("y (mm); screw c axis at y = -r_pitch, x = 0 (theta 270)")
    ax.set_ylabel("z_S (mm)")
    ax.set_title(f"Section x = 0 through the drill axis and screw c, pose {pose}; colours as the isometric views", fontsize=9)
    p = HERE / "section_screw_c.png"
    fig.savefig(p, bbox_inches="tight")
    plt.close(fig)
    return p


if __name__ == "__main__":
    md = sys.argv[1]
    for pose in POSES:
        p, off = iso(pose, md)
        print(p.name, f"mesh-vs-solids bbox max diff {off:.3f}")
    print(section("load", md).name)
