"""Step 12.2 / 12.3 renders (system Python, matplotlib): five isometric PNGs from the FreeCAD tessellation of each pose,
the section through screw c (plane x = 0 holds the drill axis and the screw c axis at theta 270) and through the column-c
rail centreline (plane s = frame_upper.radius at theta 270) at load and capture_end, and (12.3) the column-a stabilizer
bracket close-up at load with its t-z elevation at load and capture_end. Designer visual-gate fixes I1 to I5, S1 to S5
(step12.2_visual_gate.md) and F1 to F7 (step12.3_visual_gate.md). Usage: python s3d_render.py <mesh dir>. Placement
check first: each mesh's vertex box against solids_<pose>.json.
"""
import json
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Patch, Polygon, Rectangle  # noqa: E402
from mpl_toolkits.mplot3d import proj3d  # noqa: E402
from mpl_toolkits.mplot3d.art3d import Poly3DCollection  # noqa: E402
from shapely.geometry import MultiPoint  # noqa: E402
from shapely.geometry import Polygon as SPoly  # noqa: E402
from shapely.ops import unary_union  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s3d_plan as SP  # noqa: E402
import s3d_report as R  # noqa: E402

OUT = HERE / "out"
POSES = ("load", "start", "capture_end", "park", "top_stop")
COL = {"fixed": "#8c96a0", "moves": "#d9822b", "base_part": "#2f6fd0", "assumed_envelope": "#d62728", "rotated_copy": "#5aa02c",
       "design_rail": "#0f8a7e", "design_fixed": "#7b3fa0", "design_moves": "#c2187a"}   # F1: fixed and moving 12.3 rows apart
ALPHA = {"fixed": 1.0, "moves": 0.4, "base_part": 1.0, "assumed_envelope": 0.6, "rotated_copy": 1.0,
         "design_rail": 1.0, "design_fixed": 0.7, "design_moves": 0.4}   # I4; F1: moving design rows at 0.4 like other moving parts
LEGEND = [("fixed", "fixed parts"), ("moves", "moving parts (alpha 0.4)"), ("base_part", "Step 7 base parts"),
          ("rotated_copy", "rotated copies (screw a, b)"), ("assumed_envelope", "ASSUMED envelopes (incl. receiver-seat angles)"),
          ("design_rail", "Step 12.3 rails (fixed)"),
          ("design_fixed", "Step 12.3 fixed rows (receiver seat, descent re-ties)"),
          ("design_moves", "Step 12.3 moving rows (stabilizer carriages, brackets, links; alpha 0.4)")]


def key(s):
    if s["form"] in ("base_part", "assumed_envelope", "rotated_copy"):
        return s["form"]
    if s.get("revision") == "12.3":
        if s["id"].startswith("rail_"):
            return "design_rail"
        return "design_moves" if s["moves"] else "design_fixed"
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


def load_pose(pose, mdir):
    mesh = json.loads((Path(mdir) / f"mesh_{pose}.json").read_text())
    sj = json.loads((OUT / f"solids_{pose}.json").read_text(encoding="utf-8"))
    return mesh, sj, {s["id"]: s for s in sj["solids"]}


def legend_handles():
    return [Patch(facecolor=COL[k], alpha=max(ALPHA[k], 0.6), label=t) for k, t in LEGEND]


def iso(pose, mdir, markers):
    mesh, sj, sols = load_pose(pose, mdir)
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
    zt = sols["base_frame"]["bbox"][5] if "base_frame" in sols else 60   # 12.3: base plate deleted, frame top
    ax.quiver(0, 0, zt + 2, 330, 0, 0, color="k", linewidth=1.5, arrow_length_ratio=0.12)   # I2: slot line C, +X
    ax.text(345, 0, zt + 10, "slot line C (+X)", fontsize=8)
    # I3, F2: markers in the receiver area (r < 250, z_S < 400) take leaders to a column off the seat footprint, to the
    # screen-left of the receiver (azim -40: screen-left is (-0.64, -0.77)); the others keep the staggered short leaders
    near = sorted({n for n, (p_, loc) in markers if p_ == pose and loc and math.hypot(loc[0], loc[1]) < 250 and loc[2] < 400})
    for n, (pose_, loc) in markers:
        if pose_ != pose or not loc:
            continue
        ax.scatter([loc[0]], [loc[1]], [loc[2]], s=90, c="yellow", edgecolors="k", depthshade=False, zorder=10)
        if n in near:
            k = near.index(n)
            lx, ly, lz = -380.0, -460.0, 260.0 + 120.0 * k
        else:
            dx, dz = (60, 30 + 55 * (n - 1)) if n % 2 else (-140, 30 + 55 * (n - 1))
            lx, ly, lz = loc[0] + dx, loc[1], loc[2] + dz
        ax.plot([loc[0], lx], [loc[1], ly], [loc[2], lz], color="k", linewidth=0.6, zorder=10)
        ax.text(lx, ly, lz, f"G{n}", fontsize=9, weight="bold", color="k", zorder=11,
                bbox=dict(boxstyle="round,pad=0.15", fc="yellow", ec="k", lw=0.5))
    ax.set_xlim(-700, 700)
    ax.set_ylim(-700, 700)
    ax.set_zlim(0, 2150)
    ax.set_box_aspect((1400, 1400, 2150))
    ax.view_init(elev=25, azim=-40)   # I1
    ax.set_xlabel("x (mm)")
    ax.set_ylabel("y (mm)")
    ax.set_zlabel("z_S (mm)")
    extra = "; top_stop = park + 5 (jackscrew.top_stop_overtravel)" if pose == "top_stop" else ""   # I5
    ax.set_title(f"Step 12.3 3D sketch assembly, pose {pose} (tip {sj['tip_z_S']:.2f} z_S){extra}\n"
                 "G-numbered markers: geometry findings in clash_report.md (receiver-area markers led out to the left)", fontsize=10)
    ax.legend(handles=legend_handles() + [Patch(facecolor="yellow", edgecolor="k", label="geometry finding marker")],
              loc="upper left", fontsize=8)
    p = HERE / f"iso_{pose}.png"
    fig.savefig(p, bbox_inches="tight")
    plt.close(fig)
    return p, off


# ---------------------------------------------------------------- sections

def place_labels(ax, items, fs=7):
    """F7: greedy label placement. items: [(text, x, y)] anchors in data units. A label that cannot sit on its anchor
    moves to the nearest free slot (steps of one label height / width) and takes a thin leader."""
    fig = ax.figure
    ax.apply_aspect()
    bb = ax.get_window_extent(fig.canvas.get_renderer())
    (x0, x1), (y0, y1) = ax.get_xlim(), ax.get_ylim()
    upx, upy = (x1 - x0) / bb.width, (y1 - y0) / bb.height
    hpx = fs / 72 * fig.dpi * 1.35
    taken = []
    order = sorted(range(len(items)), key=lambda q: (-items[q][2], items[q][1]))
    for q in order:
        t, x, y = items[q]
        w, h = (0.62 * len(t) * fs / 72 * fig.dpi + 4) * upx, hpx * upy
        best = None
        for rad in range(0, 14):
            cands = [(0, 0)] if rad == 0 else [(0, rad), (0, -rad), (rad * 0.7, 0), (-rad * 0.7, 0), (rad * 0.7, rad), (-rad * 0.7, -rad),
                                               (rad * 0.7, -rad), (-rad * 0.7, rad)]
            for cx, cy in cands:
                lx, ly = x + cx * w, y + cy * h
                if not (x0 + w / 2 <= lx <= x1 - w / 2 and y0 + h / 2 <= ly <= y1 - h / 2):
                    continue
                if all(abs(lx - a) >= (w + ww) / 2 or abs(ly - b) >= (h + hh) / 2 for a, b, ww, hh in taken):
                    best = (lx, ly)
                    break
            if best:
                break
        if best is None:
            best = (min(max(x, x0 + w / 2), x1 - w / 2), y)
        taken.append((best[0], best[1], w, h))
        if abs(best[0] - x) > 1e-9 or abs(best[1] - y) > 1e-9:
            ax.plot([x, best[0]], [y, best[1]], color="k", linewidth=0.4, zorder=5)
        ax.text(best[0], best[1], t, fontsize=fs, ha="center", va="center", zorder=6,
                bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="0.5", lw=0.3, alpha=0.9))


def section_panel(ax, pose, mdir, numbers, plane, xlim, title):
    sec = json.loads((Path(mdir) / f"section_{plane}_{pose}.json").read_text())
    sj = json.loads((OUT / f"solids_{pose}.json").read_text(encoding="utf-8"))
    sols = {s["id"]: s for s in sj["solids"]}
    labels = []
    for i, wires in sorted(sec.items()):
        k = key(sols[i])
        polys = []
        for w in wires:
            if len(w) < 3:
                continue
            ax.add_patch(Polygon(w, closed=True, facecolor=COL[k], edgecolor="k", linewidth=0.3, alpha=0.75,
                                 hatch="////" if k != "assumed_envelope" else "xx"))   # S2: cut faces hatched
            sp = SPoly(w)
            polys.append((abs(sp.area), sp))
        if not polys:
            continue
        n = numbers.setdefault(i, len(numbers) + 1)   # S1: numbers keyed to the side list
        area, big = max(polys, key=lambda q: q[0])   # F7: label the largest cut piece (two-piece cuts no longer label the gap)
        pt = big.representative_point() if big.is_valid else big.centroid
        labels.append((str(n), min(max(pt.x, xlim[0] + 15), xlim[1] - 15), pt.y))
    if plane == "x0":
        sc = sols.get("screw_c")
        yc = centre(sc["bbox"])[1] if sc else None
        for y, lab in ((0.0, "drill axis"), (yc, "screw c axis")):   # S3
            if y is None:
                continue
            ax.plot([y, y], [0, 2150], color="k", linestyle=(0, (12, 3, 2, 3)), linewidth=0.8)
            ax.text(y + 4, 2120, f"{lab} (y {y:.1f})", fontsize=7, rotation=90, va="top")
        for aid in ("receiver_seat_angle_px", "receiver_seat_angle_nx"):   # F3: seat angles lie behind the cut (x +-52 to 82)
            a = sols.get(aid)
            if a:
                b = a["bbox"]
                ax.add_patch(Rectangle((b[1], b[2]), b[4] - b[1], b[5] - b[2], fill=False, edgecolor=COL["assumed_envelope"],
                                       linestyle="--", linewidth=0.8))
        a = sols.get("receiver_seat_angle_px")
        if a:
            ax.annotate(f"receiver-seat angles\nbehind the cut\n(x +-{a['bbox'][0]:.0f} to {a['bbox'][3]:.0f}), ASSUMED",
                        xy=(a["bbox"][4], a["bbox"][5]), xytext=(150, 300), textcoords="data", fontsize=6.5, va="bottom",
                        color=COL["assumed_envelope"], arrowprops=dict(arrowstyle="-", color=COL["assumed_envelope"], lw=0.6))
    tip = sj["tip_z_S"]   # S4
    ax.axhline(0, color="k", linewidth=1.2)
    ax.text(xlim[0] + 5, 8, "floor z_S 0", fontsize=7)
    ax.axhline(tip, color="#444", linewidth=0.6, linestyle="--")
    ax.text(xlim[0] + 5, tip + 8, f"tip {tip:.2f}", fontsize=7)
    ax.set_xlim(*xlim)
    ax.set_ylim(-30, 2150)
    ax.set_aspect("equal")
    ax.set_title(title, fontsize=8.5)
    return labels


def section(mdir):
    P = SP.params13()
    th, s_c = P.get("jackscrew.angle")[2], P.get("frame_upper.radius")
    fig = plt.figure(figsize=(22, 17), dpi=110)
    gs = fig.add_gridspec(1, 5, width_ratios=[840, 840, 420, 420, 520], wspace=0.12)
    numbers, panels = {}, []
    for k, pose in enumerate(("load", "capture_end")):   # S5: both ends of travel
        ax = fig.add_subplot(gs[0, k])
        panels.append((ax, section_panel(ax, pose, mdir, numbers, "x0", (-420, 420), f"x = 0 (drill axis, screw c), pose {pose}")))
        ax.set_xlabel("y (mm); seen from +X, +y to the right")
        ax.set_ylabel("z_S (mm)")
    for k, pose in enumerate(("load", "capture_end")):   # F7: cut at the rail-c centreline through bracket c
        ax = fig.add_subplot(gs[0, 2 + k])
        panels.append((ax, section_panel(ax, pose, mdir, numbers, "s_c", (-140, 280),
                                         f"s = {s_c:g} at theta {th:g}\n(rail_c centreline, bracket c), {pose}")))
        ax.set_xlabel("t (mm) = x; seen from the drill axis")
    for ax, labels in panels:
        place_labels(ax, labels)
    side = fig.add_subplot(gs[0, 4])
    side.axis("off")
    items = sorted(numbers.items(), key=lambda kv: kv[1])
    half = (len(items) + 1) // 2
    for col, chunk in enumerate((items[:half], items[half:])):
        side.text(0.0 + 0.5 * col, 0.99, "\n".join(f"{n:>3}  {i}" for i, n in chunk), fontsize=6.3, va="top",
                  family="monospace", transform=side.transAxes)
    fig.suptitle("Step 12.3 sections: x = 0 through the drill axis and screw c (theta 270), seen from +X; and s = frame_upper.radius "
                 "through the column-c rail centreline and stabilizer bracket c. True cut, hatched; colours as the isometric views; "
                 "numbers keyed to the list", fontsize=10)
    fig.legend(handles=[Patch(facecolor=COL[k], label=t) for k, t in LEGEND], loc="lower right", fontsize=8)
    p = HERE / "section_screw_c.png"
    fig.savefig(p, bbox_inches="tight")
    plt.close(fig)
    return p


# ---------------------------------------------------------------- column-a close-up and its t-z elevation

CLOSE_IDS = ("frame_upper_a", "ring", "stabilizer_ring", "ring_ear_a", "roller_carrier_a", "roller_a", "descent_arm", "descent_stop_post",
             "descent_stop", "link_90", "link_210", "stab_ear_a", "stab_top_a", "stab_plate_a", "stab_post_a", "carriage_a", "rail_a")
COLUMN = "a"


def column_frame(P, col=COLUMN):
    """Column-local (s, t) -> (x, y), as make_layer.rect_expr (guide.rail_side sign on t)."""
    j = {"a": 1, "b": 0, "c": 2}[col]
    a = math.radians(P.get("jackscrew.angle")[j])
    side = P.get("guide.rail_side")[j]

    def xy(s, t):
        return (s * math.cos(a) - side * t * math.sin(a), s * math.sin(a) + side * t * math.cos(a))

    def st(x, y):
        return (x * math.cos(a) + y * math.sin(a), side * (-x * math.sin(a) + y * math.cos(a)))
    return xy, st


def box_faces(xy, s0, s1, t0, t1, z0, z1):
    c = [xy(s, t) for s, t in ((s0, t0), (s1, t0), (s1, t1), (s0, t1))]
    lo = [(x, y, z0) for x, y in c]
    hi = [(x, y, z1) for x, y in c]
    return [lo, hi] + [[lo[k], lo[(k + 1) % 4], hi[(k + 1) % 4], hi[k]] for k in range(4)]


def envelopes(P, sols):
    """F5: ASSUMED envelopes drawn in the close-up only (not build solids). L40 x 40 x 4 cleats on the +-s post faces
    (L9): an L at the post foot (vertical leg on the post face, horizontal leg along the ear-arm top) and a flat 4 x 40 x 80
    strap across the post / top-member joint (faces coplanar). Flexure blades (L8): two 0.5 x 20 blades in t-z planes at
    s 95 and 125 under the ear root, drawn over the ear-root band (blade height not in the ear z_rule)."""
    R_, tube = P.get("frame_upper.radius"), P.get("stab_bracket.tube")
    t1 = P.get("stab_bracket.post_t_outer")
    tm = t1 - tube / 2
    rs, rt = P.get("stab_bracket.ear_root_s"), P.get("stab_bracket.ear_root_t")
    pz0, pz1 = sols["stab_post_a"]["bbox"][2], sols["stab_post_a"]["bbox"][5]
    ez0 = sols["stab_ear_a"]["bbox"][2]
    s_lo, s_hi = R_ - tube / 2, R_ + tube / 2
    cl = []
    for sg, face in ((-1, s_lo), (1, s_hi)):
        sa, sb = sorted((face, face + sg * 4))
        sc, sd = sorted((face, face + sg * 40))
        cl.append(("cleat", (sa, sb, tm - 20, tm + 20, pz0, pz0 + 40)))
        cl.append(("cleat", (sc, sd, tm - 20, tm + 20, pz0, pz0 + 4)))
        cl.append(("cleat", (sa, sb, tm - 20, tm + 20, pz1 - 40, pz1 + 40)))
    bl = [("blade", (s - 0.25, s + 0.25, rt[0], rt[1], ez0, ez0 + 20)) for s in (rs[0] + 5, rs[1] - 5)]
    return cl, bl


def proj2(ax, p):
    x, y, _ = proj3d.proj_transform(p[0], p[1], p[2], ax.get_proj())
    return x, y


def closeup(pose, mdir):
    """Column-a stabilizer carriage (two blocks), bracket, ear, cleat and blade envelopes with their neighbours, clipped to a
    box around the bracket; labels on a staggered side column with leaders (F4, F5)."""
    P = SP.params13()
    xy, st = column_frame(P)
    mesh, sj, sols = load_pose(pose, mdir)
    ids = ("stab_carriage_a", "stab_plate_a", "stab_top_a", "stab_post_a", "stab_ear_a")
    lo = [min(sols[i]["bbox"][k] for i in ids) - 60 for k in range(3)]
    hi = [max(sols[i]["bbox"][k + 3] for i in ids) + 60 for k in range(3)]
    lo[2] = sols["stab_ear_a"]["bbox"][2] - 40
    hi[2] = sols["carriage_a"]["bbox"][5] + 30
    fig = plt.figure(figsize=(14, 15), dpi=110)
    ax = fig.add_axes([0.02, 0.03, 0.66, 0.9], projection="3d", computed_zorder=False)
    anchors = {}

    def clip(tris):
        return [t for t in tris if all(lo[k] - 1 <= sum(v[k] for v in t) / 3 <= hi[k] + 1 for k in range(3))]
    for i in CLOSE_IDS:
        m = mesh.get(i)
        if not m or i not in sols:
            continue
        tris = clip([[m["v"][k] for k in f] for f in m["f"]])
        if not tris:
            continue
        k = key(sols[i])
        a = {"ring": 0.15, "stabilizer_ring": 0.2, "frame_upper_a": 0.2, "stab_post_a": 0.3}.get(i, max(ALPHA[k], 0.75))
        ec, lw = ("none", 0) if i.startswith("link_") else ("k", 0.08)   # F5: link in its legend colour, no facet lines
        ax.add_collection3d(Poly3DCollection(tris, facecolor=COL[k], edgecolor=ec, alpha=a, linewidth=lw))
    # F4: the two HGH15CA blocks as separate outlined solids (footprint from the mesh, split at guide.carriage_length)
    cm = mesh["stab_carriage_a"]
    hull = list(MultiPoint([(v[0], v[1]) for v in cm["v"]]).convex_hull.exterior.coords)[:-1]
    sb = sols["stab_carriage_a"]["bbox"]
    zm = sb[2] + P.get("guide.carriage_length")
    for z0, z1, fc, nm in ((sb[2], zm, "#e88fc0", "stab_carriage_a block 1 (lower, HGH15CA)"),
                           (zm, sb[5], "#a01462", "stab_carriage_a block 2 (upper, HGH15CA)")):
        lo3 = [(x, y, z0) for x, y in hull]
        hi3 = [(x, y, z1) for x, y in hull]
        faces = [lo3, hi3] + [[lo3[k], lo3[(k + 1) % len(hull)], hi3[(k + 1) % len(hull)], hi3[k]] for k in range(len(hull))]
        ax.add_collection3d(Poly3DCollection(faces, facecolor=fc, edgecolor="k", alpha=0.95, linewidth=0.8))
        cx, cy = sum(p[0] for p in hull) / len(hull), sum(p[1] for p in hull) / len(hull)
        anchors[nm] = (cx, cy, (z0 + z1) / 2)
    # F5: ASSUMED envelopes (cleats, blades), red
    cl, bl = envelopes(P, sols)
    for kind, (s0, s1, t0, t1, z0, z1) in cl + bl:
        ax.add_collection3d(Poly3DCollection(box_faces(xy, s0, s1, t0, t1, z0, z1), facecolor=COL["assumed_envelope"], edgecolor="#7a0000",
                                             alpha=0.55, linewidth=0.4))
    s_lo = P.get("frame_upper.radius") - P.get("stab_bracket.tube") / 2
    tm = P.get("stab_bracket.post_t_outer") - P.get("stab_bracket.tube") / 2
    pz0, pz1 = sols["stab_post_a"]["bbox"][2], sols["stab_post_a"]["bbox"][5]
    anchors["L40 cleats at the post foot (ASSUMED envelope, L9)"] = (*xy(s_lo - 20, tm), pz0 + 2)
    anchors["L40 straps at the post / top joint (ASSUMED envelope)"] = (*xy(s_lo - 2, tm), pz1 + 20)
    rs, rt = P.get("stab_bracket.ear_root_s"), P.get("stab_bracket.ear_root_t")
    anchors["flexure blades 0.5 x 20, free along s (ASSUMED, L8)"] = (*xy(rs[0] + 5, (rt[0] + rt[1]) / 2), sols["stab_ear_a"]["bbox"][2] + 18)
    for i, (s_, t_) in {"stab_post_a": (s_lo, tm), "stab_top_a": (s_lo, (tm + 70) / 2)}.items():
        b = sols[i]["bbox"]
        anchors[i] = (*xy(s_, t_), (b[2] + b[5]) / 2 if i == "stab_post_a" else b[5])
    for i in ("rail_a", "carriage_a", "stab_plate_a", "stab_ear_a", "descent_arm", "descent_stop_post", "descent_stop", "roller_carrier_a",
              "link_210", "frame_upper_a"):
        if i in sols:
            b = sols[i]["bbox"]
            c = [min(max((b[k] + b[k + 3]) / 2, lo[k] + 5), hi[k] - 5) for k in range(3)]
            if i == "rail_a":
                c[2] = (sb[5] + sols["carriage_a"]["bbox"][2]) / 2   # between the stabilizer and lift carriages, where it is in view
            anchors[i] = tuple(c)
    ax.set_xlim(lo[0], hi[0])
    ax.set_ylim(lo[1], hi[1])
    ax.set_zlim(lo[2], hi[2])
    ax.set_box_aspect((hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]))
    ax.view_init(elev=18, azim=60)
    ax.set_xlabel("x (mm)")
    ax.set_ylabel("y (mm)")
    ax.set_zlabel("z_S (mm)")
    fig.canvas.draw()
    pts = {n: proj2(ax, p) for n, p in anchors.items()}
    order = sorted(pts, key=lambda n: -pts[n][1])
    for q, n in enumerate(order):   # F4: staggered side column, leaders to the parts, top-to-bottom in screen order
        yf = 0.97 - q * (0.94 / max(len(order) - 1, 1))
        xf = 1.03 if q % 2 == 0 else 1.10
        ax.annotate(n, xy=pts[n], xycoords="data", xytext=(xf, yf), textcoords="axes fraction", fontsize=8, va="center",
                    bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="0.6", lw=0.4),
                    arrowprops=dict(arrowstyle="-", color="k", lw=0.5, shrinkA=0, shrinkB=0))
        ax.plot([pts[n][0]], [pts[n][1]], marker="o", markersize=2.5, color="k")
    ax.set_title(f"Step 12.3 close-up, column a, pose {pose}: two HGH15CA blocks on rail_a under the lift carriage, plate, SHS top member "
                 "and post (post alpha 0.3, rail drawn through it), ear on the stabilizer top\nRed: ASSUMED envelopes drawn in this view only "
                 "(L40 cleats, flexure blades). Triangles clipped to the box. t-z elevation: closeup_stab_bracket_a_tz.png", fontsize=9, loc="left")
    ax.legend(handles=legend_handles() + [Patch(facecolor="#e88fc0", edgecolor="k", label="stabilizer carriage block 1 (lower)"),
                                          Patch(facecolor="#a01462", edgecolor="k", label="stabilizer carriage block 2 (upper)")],
              loc="upper left", fontsize=7)
    p = HERE / f"closeup_stab_bracket_a_{pose}.png"
    fig.savefig(p, bbox_inches="tight")
    plt.close(fig)
    return p


ELEV_IDS = ("frame_upper_a", "rail_a", "carriage_a", "ring_ear_a", "roller_carrier_a", "stabilizer_ring", "descent_arm", "descent_stop_post",
            "descent_stop", "link_210", "stab_carriage_a", "stab_plate_a", "stab_top_a", "stab_post_a", "stab_ear_a")
ELEV_PAIRS = (("descent_arm", "stab_post_a"), ("descent_stop_post", "stab_post_a"), ("descent_stop_post", "stab_ear_a"),
              ("descent_stop", "stab_top_a"), ("descent_arm", "stab_top_a"), ("roller_carrier_a", "stab_ear_a"), ("link_210", "stab_ear_a"),
              ("descent_arm", "stab_ear_a"), ("rail_a", "stab_plate_a"), ("carriage_a", "stab_carriage_a"), ("descent_arm", "rail_a"))


def elevation(mdir):
    """F6: column-a t-z elevation (seen along -s, from outside the column) at load and capture_end: each part's outline
    projected on t-z; the clash-table distance of each listed pair at that pose, numbered at its closest-point midpoint."""
    P = SP.params13()
    xy, st = column_frame(P)
    fig, axs = plt.subplots(1, 2, figsize=(16, 15), dpi=110)
    fig.subplots_adjust(top=0.86, bottom=0.2, wspace=0.25)
    for ax, pose in zip(axs, ("load", "capture_end")):
        mesh, sj, sols = load_pose(pose, mdir)
        plabels, nmark = [], 0
        b = sols["stab_ear_a"]["bbox"]
        zlo, zhi = b[2] - 60, sols["carriage_a"]["bbox"][5] + 30
        order = sorted((i for i in ELEV_IDS if i in mesh), key=lambda i: -sum(st(v[0], v[1])[0] for v in mesh[i]["v"]) / len(mesh[i]["v"]))
        for i in order:   # far side (large s) first
            m = mesh[i]
            tris = []
            for f in m["f"]:
                q = [(st(m["v"][k][0], m["v"][k][1])[1], m["v"][k][2]) for k in f]
                sp = SPoly(q)
                if sp.area > 1e-6:
                    tris.append(sp)
            if not tris:
                continue
            u = unary_union(tris).intersection(SPoly([(-200, zlo), (400, zlo), (400, zhi), (-200, zhi)]))
            k = key(sols[i])
            for g in getattr(u, "geoms", [u]):
                if g.is_empty or not hasattr(g, "exterior"):
                    continue
                ax.add_patch(Polygon(list(g.exterior.coords), closed=True, facecolor=COL[k], edgecolor="k", linewidth=0.6,
                                     alpha={"stabilizer_ring": 0.15, "frame_upper_a": 0.2}.get(i, 0.45)))
            c = u.representative_point() if not u.is_empty else None
            if c is not None:   # placed by place_labels after the limits are set
                plabels.append((i, c.x, c.y))
        rows = {tuple(sorted(r["pair"])): r for r in json.loads((OUT / f"clash_{pose}.json").read_text(encoding="utf-8"))["rows"]}
        lines = []
        for n, pr in enumerate(ELEV_PAIRS, 1):
            r = rows.get(tuple(sorted(pr)))
            if r is None:
                lines.append(f"({n}) {pr[0]} / {pr[1]}: > prefilter (no row)")
                continue
            lines.append(f"({n}) {pr[0]} / {pr[1]}: {r['dist']:.2f}  {r['class']}" + (f" g_min {r['g_min']:g}" if r.get("g_min") is not None else "")
                         + f" {r['verdict']}")
            if r.get("location"):
                t_, z_ = st(r["location"][0], r["location"][1])[1], r["location"][2]
                if zlo <= z_ <= zhi:
                    ax.plot([t_], [z_], marker="o", markersize=5, color="yellow", markeredgecolor="k", zorder=8)
                    ax.annotate(f"({n}) {r['dist']:.2f}", xy=(t_, z_), xytext=(-80 if t_ > 120 else 14 + 60 * (nmark % 2), 18 + 20 * nmark),
                                textcoords="offset points", fontsize=8, weight="bold", zorder=9,
                                bbox=dict(boxstyle="round,pad=0.1", fc="yellow", ec="k", lw=0.4),
                                arrowprops=dict(arrowstyle="-", lw=0.5))   # stacked: coincident points do not overprint
                    nmark += 1
        ax.text(0.0, -0.07, "Clash-table least distances at this pose (mm, MEASURED):\n" + "\n".join(lines), transform=ax.transAxes, fontsize=6.8,
                va="top", family="monospace", bbox=dict(fc="white", ec="0.6", alpha=0.9))
        ax.set_xlim(-60, 230)
        ax.set_ylim(zlo, zhi)
        ax.set_aspect("equal")
        ax.set_xlabel("t (mm), column-a local, rail side +; view along -s (from outside the column)")
        ax.set_ylabel("z_S (mm)")
        ax.set_title(f"pose {pose} (tip {sj['tip_z_S']:.2f} z_S)", fontsize=9)
        place_labels(ax, plabels, fs=6.5)
    fig.suptitle("Step 12.3 column-a stabilizer bracket, t-z elevation: ear-to-descent-post gap and post-to-descent-arm clearance "
                 "(outlines are projections; numbers at the closest-point midpoints)", fontsize=10, y=0.985)
    fig.legend(handles=legend_handles(), loc="upper center", bbox_to_anchor=(0.5, 0.965), ncol=3, fontsize=7)
    p = HERE / "closeup_stab_bracket_a_tz.png"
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
    print(closeup("load", md).name)
    print(elevation(md).name)
