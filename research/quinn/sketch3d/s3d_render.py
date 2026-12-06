"""Step 12.2 renders (system Python, matplotlib): five isometric PNGs from the FreeCAD tessellation of each pose and the
section through screw c (plane x = 0 holds the drill axis and the screw c axis at theta 270) at load and capture_end.
Designer visual-gate fixes I1 to I5 and S1 to S5 (step12.2_visual_gate.md). Usage: python s3d_render.py <mesh dir>.
Placement check first: each mesh's vertex box against solids_<pose>.json.
"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Patch, Polygon  # noqa: E402
from mpl_toolkits.mplot3d.art3d import Poly3DCollection  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s3d_report as R  # noqa: E402

OUT = HERE / "out"
POSES = ("load", "start", "capture_end", "park", "top_stop")
COL = {"fixed": "#8c96a0", "moves": "#d9822b", "base_part": "#2f6fd0", "assumed_envelope": "#d62728", "rotated_copy": "#5aa02c"}
ALPHA = {"fixed": 1.0, "moves": 0.4, "base_part": 1.0, "assumed_envelope": 0.6, "rotated_copy": 1.0}   # I4
LEGEND = [("fixed", "fixed parts"), ("moves", "moving parts (alpha 0.4)"), ("base_part", "Step 7 base parts"),
          ("rotated_copy", "rotated copies (screw a, b)"), ("assumed_envelope", "ASSUMED envelopes")]


def key(s):
    if s["form"] in ("base_part", "assumed_envelope", "rotated_copy"):
        return s["form"]
    return "moves" if s["moves"] else "fixed"


def check_placement(mesh, sols):
    worst = 0.0
    for i, m in mesh.items():
        b = sols[i]["bbox"]
        xs = list(zip(*m["v"]))
        got = [min(xs[0]), min(xs[1]), min(xs[2]), max(xs[0]), max(xs[1]), max(xs[2])]
        worst = max(worst, max(abs(g - w) for g, w in zip(got, b)))
    return worst


def centre(b):
    return [(b[k] + b[k + 3]) / 2 for k in range(3)]


def iso(pose, mdir, markers):
    mesh = json.loads((Path(mdir) / f"mesh_{pose}.json").read_text())
    sj = json.loads((OUT / f"solids_{pose}.json").read_text(encoding="utf-8"))
    sols = {s["id"]: s for s in sj["solids"]}
    off = check_placement(mesh, sols)
    fig = plt.figure(figsize=(12, 14), dpi=110)
    ax = fig.add_subplot(projection="3d", computed_zorder=False)   # markers and labels drawn on top (I3)
    for i, m in mesh.items():
        tris = [[m["v"][k] for k in f] for f in m["f"]]
        if not tris:
            continue
        k = key(sols[i])
        ax.add_collection3d(Poly3DCollection(tris, facecolor=COL[k], edgecolor="none", alpha=ALPHA[k], linewidth=0))
    for L in "abc":   # I2: screw labels at the screw tops
        s = sols.get(f"screw_{L}")
        if s:
            c = centre(s["bbox"])
            ax.text(c[0], c[1], s["bbox"][5] + 150, f"screw {L}", fontsize=9, weight="bold", color="k", zorder=12)
    zt = sols["base_plate"]["bbox"][5] if "base_plate" in sols else 72
    ax.quiver(0, 0, zt + 2, 330, 0, 0, color="k", linewidth=1.5, arrow_length_ratio=0.12)   # I2: slot line C, +X
    ax.text(345, 0, zt + 10, "slot line C (+X)", fontsize=8)
    for n, (pose_, loc) in markers:   # I3: geometry findings keyed to clash_report.md
        if pose_ == pose and loc:
            ax.scatter([loc[0]], [loc[1]], [loc[2]], s=90, c="yellow", edgecolors="k", depthshade=False, zorder=10)
            dx, dz = (60, 30 + 55 * (n - 1)) if n % 2 else (-140, 30 + 55 * (n - 1))   # staggered: G1/G4, G3/G5 apart
            ax.plot([loc[0], loc[0] + dx], [loc[1], loc[1]], [loc[2], loc[2] + dz], color="k", linewidth=0.6, zorder=10)
            ax.text(loc[0] + dx, loc[1], loc[2] + dz, f"G{n}", fontsize=9, weight="bold", color="k", zorder=11)
    ax.set_xlim(-700, 700)
    ax.set_ylim(-700, 700)
    ax.set_zlim(0, 2150)
    ax.set_box_aspect((1400, 1400, 2150))
    ax.view_init(elev=25, azim=-40)   # I1
    ax.set_xlabel("x (mm)")
    ax.set_ylabel("y (mm)")
    ax.set_zlabel("z_S (mm)")
    extra = "; top_stop = park + 5 (jackscrew.top_stop_overtravel)" if pose == "top_stop" else ""   # I5
    ax.set_title(f"Step 12.2 3D sketch assembly, pose {pose} (tip {sj['tip_z_S']:.2f} z_S){extra}\n"
                 "G-numbered markers: geometry findings in clash_report.md", fontsize=10)
    ax.legend(handles=[Patch(facecolor=COL[k], alpha=max(ALPHA[k], 0.6), label=t) for k, t in LEGEND]
              + [Patch(facecolor="yellow", edgecolor="k", label="geometry finding marker")], loc="upper left", fontsize=8)
    p = HERE / f"iso_{pose}.png"
    fig.savefig(p, bbox_inches="tight")
    plt.close(fig)
    return p, off


def section_panel(ax, pose, mdir, numbers):
    sec = json.loads((Path(mdir) / f"section_x0_{pose}.json").read_text())
    sj = json.loads((OUT / f"solids_{pose}.json").read_text(encoding="utf-8"))
    sols = {s["id"]: s for s in sj["solids"]}
    for i, wires in sorted(sec.items()):
        k = key(sols[i])
        for w in wires:
            if len(w) < 3:
                continue
            ax.add_patch(Polygon(w, closed=True, facecolor=COL[k], edgecolor="k", linewidth=0.3, alpha=0.75,
                                 hatch="////" if k != "assumed_envelope" else "xx"))   # S2: cut faces hatched
        ys = [p[0] for w in wires for p in w]
        zs = [p[1] for w in wires for p in w]
        if ys:
            n = numbers.setdefault(i, len(numbers) + 1)   # S1: numbers keyed to the side list
            yl = min(max((max(ys) + min(ys)) / 2, -400), 400)
            zl = (max(zs) + min(zs)) / 2 + (9 if n % 2 else -9)   # alternate rows so neighbours do not touch
            ax.text(yl, zl, str(n), fontsize=7, ha="center", va="center",
                    bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none", alpha=0.8))
    sc = sols.get("screw_c")
    yc = centre(sc["bbox"])[1] if sc else None
    for y, lab in ((0.0, "drill axis"), (yc, "screw c axis")):   # S3
        if y is None:
            continue
        ax.plot([y, y], [0, 2150], color="k", linestyle=(0, (12, 3, 2, 3)), linewidth=0.8)
        ax.text(y + 4, 2120, f"{lab} (y {y:.1f})", fontsize=7, rotation=90, va="top")
    tip = sj["tip_z_S"]   # S4
    ax.axhline(0, color="k", linewidth=1.2)
    ax.text(-415, 8, "floor z_S 0", fontsize=7)
    ax.axhline(tip, color="#444", linewidth=0.6, linestyle="--")
    ax.text(-415, tip + 8, f"tip {tip:.2f}", fontsize=7)
    ax.set_xlim(-420, 420)
    ax.set_ylim(-10, 2150)
    ax.set_aspect("equal")
    ax.set_xlabel("y (mm); seen from +X, +y to the right")
    ax.set_ylabel("z_S (mm)")
    ax.set_title(f"pose {pose} (tip {tip:.2f} z_S)", fontsize=9)


def section(mdir):
    fig = plt.figure(figsize=(17, 16), dpi=110)
    gs = fig.add_gridspec(1, 3, width_ratios=[1, 1, 0.55])
    numbers = {}
    for k, pose in enumerate(("load", "capture_end")):   # S5: both ends of travel
        section_panel(fig.add_subplot(gs[0, k]), pose, mdir, numbers)
    side = fig.add_subplot(gs[0, 2])
    side.axis("off")
    items = sorted(numbers.items(), key=lambda kv: kv[1])
    half = (len(items) + 1) // 2
    for col, chunk in enumerate((items[:half], items[half:])):
        side.text(0.02 + 0.5 * col, 0.99, "\n".join(f"{n:>3}  {i}" for i, n in chunk), fontsize=6.5, va="top",
                  family="monospace", transform=side.transAxes)
    fig.suptitle("Step 12.2 section x = 0 through the drill axis and screw c (theta 270), seen from +X; true cut, hatched; "
                 "colours as the isometric views; numbers keyed to the list", fontsize=10)
    fig.legend(handles=[Patch(facecolor=COL[k], label=t) for k, t in LEGEND], loc="lower right", fontsize=8)
    p = HERE / "section_screw_c.png"
    fig.savefig(p, bbox_inches="tight")
    plt.close(fig)
    return p


if __name__ == "__main__":
    md = sys.argv[1]
    marks = R.geometry_markers()
    for pose in POSES:
        p, off = iso(pose, md, marks)
        print(p.name, f"mesh-vs-solids bbox max diff {off:.3f}")
    print(section(md).name)
