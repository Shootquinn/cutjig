"""Step 12.2 / 12.3 renders (system Python, matplotlib): five isometric PNGs from the FreeCAD tessellation of each pose,
the section through screw c (plane x = 0 holds the drill axis and the screw c axis at theta 270) and through the column-c
rail centreline (plane s = frame_upper.radius at theta 270) at load and capture_end, and (12.3) the column-a stabilizer
bracket close-up at load with its t-z elevation at load and capture_end. Designer visual-gate fixes I1 to I5, S1 to S5
(step12.2_visual_gate.md) and F1 to F7 (step12.3_visual_gate.md). Usage: python s3d_render.py <mesh dir>. Placement
check first: each mesh's vertex box against solids_<pose>.json.
"""
import json
import math
import textwrap
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Patch, PathPatch, Polygon, Rectangle  # noqa: E402
from matplotlib.path import Path as MPath  # noqa: E402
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
          ("rotated_copy", "rotated copies (screw a, b)"), ("assumed_envelope", "ASSUMED envelopes"),
          ("design_rail", "Step 12.3 / 12.4 rails (fixed)"),
          ("design_fixed", "Step 12.3 / 12.4 fixed rows (base, feet, gussets, stand node, descent re-ties)"),
          ("design_moves", "Step 12.3 / 12.4 moving rows (carriages, printed brackets, links, lug; alpha 0.4)")]


def key(s):
    if s["form"] in ("base_part", "assumed_envelope", "rotated_copy"):
        return s["form"]
    if s.get("revision") in ("12.3", "12.4"):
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
            ax.text(c[0], c[1], s["bbox"][5] + 150, f"screw {L}", fontsize=12, weight="bold", color="k", zorder=12)
    zt = sols["base_member_c"]["bbox"][5] if "base_member_c" in sols else 60   # 12.3: base plate deleted, frame top
    ax.quiver(0, 0, zt + 2, 330, 0, 0, color="k", linewidth=1.5, arrow_length_ratio=0.12)   # +X axis
    ax.text(345, 0, zt + 10, "+X", fontsize=11)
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
        ax.text(lx, ly, lz, f"G{n}", fontsize=12, weight="bold", color="k", zorder=11,
                bbox=dict(boxstyle="round,pad=0.15", fc="yellow", ec="k", lw=0.5))
    ax.set_xlim(-700, 700)
    ax.set_ylim(-700, 700)
    ax.set_zlim(0, 2150)
    ax.set_box_aspect((1400, 1400, 2150))
    ax.view_init(elev=25, azim=-40)   # I1
    ax.set_xlabel("x (mm)", fontsize=11)
    ax.set_ylabel("y (mm)", fontsize=11)
    ax.set_zlabel("z_S (mm)", fontsize=11)
    extra = "; top_stop = park + 5 (jackscrew.top_stop_overtravel)" if pose == "top_stop" else ""   # I5
    ax.set_title(f"Step 12.4 (R2) 3D sketch assembly, pose {pose} (tip {sj['tip_z_S']:.2f} z_S){extra}\n"
                 "G-numbered markers: geometry findings in clash_report.md (receiver-area markers led out to the left)", fontsize=12)
    ax.tick_params(labelsize=10)
    ax.legend(handles=legend_handles() + [Patch(facecolor="yellow", edgecolor="k", label="geometry finding marker")],
              loc="upper center", bbox_to_anchor=(0.5, -0.01), ncol=2, fontsize=11)   # r2: below the model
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


def rings(wires):
    """Closed section wires -> [(outer shapely polygon, [hole rings])]; a wire inside a larger one is its hole."""
    ps = sorted((SPoly(w) for w in wires if len(w) >= 3), key=lambda q: -abs(q.area))
    ps = [q if q.is_valid else q.buffer(0) for q in ps]
    ps = [q for q in ps if q.geom_type == "Polygon" and q.area > 1e-6]
    out = []
    for q in ps:
        pt = q.representative_point()
        host = next((o for o in out if o[0].contains(pt) and not any(h_.contains(pt) for h_ in o[2])), None)
        if host:
            host[1].append(q.exterior); host[2].append(q)
        else:
            out.append((q, [], []))
    return [(o, h) for o, h, _ in out]


def section_panel(ax, pose, mdir, numbers, plane, xlim, title, tfs=7):
    sec = json.loads((Path(mdir) / f"section_{plane}_{pose}.json").read_text())
    sj = json.loads((OUT / f"solids_{pose}.json").read_text(encoding="utf-8"))
    sols = {s["id"]: s for s in sj["solids"]}
    labels = []
    for i, wires in sorted(sec.items()):
        k = key(sols[i])
        polys = []
        for sp, holes in rings(wires):   # 6b Y1: inner wires inside an outer wire are holes (hollow torsion box)
            path = MPath.make_compound_path(*[MPath(list(r.coords)) for r in [sp.exterior] + holes])
            ax.add_patch(PathPatch(path, facecolor=COL[k], edgecolor="k", linewidth=0.3, alpha=0.75,
                                   hatch="////" if k != "assumed_envelope" else "xx"))   # S2: cut faces hatched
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
            # r2: screw c axis label low on its line, clear of the guide labels (27, 26) at the screw top
            ax.text(y + 4, 2120 if y == 0.0 else 820, f"{lab} (y {y:.1f})", fontsize=tfs, rotation=90, va="top")
        for aid in ("receiver_seat_angle_px", "receiver_seat_angle_nx"):   # F3: seat angles lie behind the cut (x +-52 to 82)
            a = sols.get(aid)
            if a:
                b = a["bbox"]
                ax.add_patch(Rectangle((b[1], b[2]), b[4] - b[1], b[5] - b[2], fill=False, edgecolor=COL["assumed_envelope"],
                                       linestyle="--", linewidth=0.8))
        a = sols.get("receiver_seat_angle_px")
        if a:
            ax.annotate(f"receiver-seat angles\nbehind the cut\n(x +-{a['bbox'][0]:.0f} to {a['bbox'][3]:.0f}), ASSUMED",
                        xy=(a["bbox"][4], a["bbox"][5]), xytext=(xlim[1] - 8, 300), textcoords="data", fontsize=tfs - 0.5, va="bottom", ha="right",
                        color=COL["assumed_envelope"], arrowprops=dict(arrowstyle="-", color=COL["assumed_envelope"], lw=0.6))
    tip = sj["tip_z_S"]   # S4
    ax.axhline(0, color="k", linewidth=1.2)
    ax.text(xlim[0] + 5, 8, "floor z_S 0", fontsize=tfs)
    ax.axhline(tip, color="#444", linewidth=0.6, linestyle="--")
    ax.text(xlim[1] - 5, tip - 8, f"tip {tip:.2f}", fontsize=tfs, ha="right", va="top",   # 6b Y8: right edge, below the line, off the labels
            bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none", alpha=0.9))
    ax.set_xlim(*xlim)
    ax.set_ylim(-30, 2150)
    ax.set_aspect("equal")
    ax.set_title(title, fontsize=tfs + 1.5)
    return labels


RAIL_PLANE = "s_c_rail"   # 12.4: plane through rail c on the column inboard face


def _s_plane(P):
    return P.get("frame_upper.radius") - P.get("profile.width") / 2 - P.get("guide.rail_height") / 2


def section(mdir):
    P = SP.params13()
    th, s_c = P.get("jackscrew.angle")[2], _s_plane(P)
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
        panels.append((ax, section_panel(ax, pose, mdir, numbers, RAIL_PLANE, (-140, 280),
                                         f"s = {s_c:g} at theta {th:g}\n(rail c and carriages c), {pose}")))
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
    fig.suptitle("Step 12.4 sections: x = 0 through the drill axis and screw c (theta 270), seen from +X; and s = R - 30 - 7.5 "
                 "through rail c and carriages c on the column-c inboard face (brackets c end at s 232, inboard of this cut). True cut, hatched; colours as the isometric views; "
                 "numbers keyed to the list", fontsize=10)
    fig.legend(handles=[Patch(facecolor=COL[k], label=t) for k, t in LEGEND], loc="lower right", fontsize=8)
    p = HERE / "section_screw_c.png"
    fig.savefig(p, bbox_inches="tight")
    plt.close(fig)
    return p, numbers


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


BLADE_COL = "#f2c200"   # r2 X3: flexure blades, apart from the red L40 cleats


def _cross(p1, p2, p3, p4):
    def o(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return o(p1, p2, p3) * o(p1, p2, p4) < 0 and o(p3, p4, p1) * o(p3, p4, p2) < 0


def untangle(ax, order, pts, slots):
    """r2 X3: swap label slots while the count of crossing leaders drops (display coordinates, leader to the box's left edge)."""
    tA, tD = ax.transAxes, ax.transData
    A = {n: tD.transform(pts[n]) for n in order}
    S = [tA.transform(s) for s in slots]

    def count(o):
        seg = [(A[n], S[q]) for q, n in enumerate(o)]
        return sum(_cross(*seg[i], *seg[j]) for i in range(len(seg)) for j in range(i + 1, len(seg)))
    o, best = list(order), count(order)
    improved = True
    while improved and best:
        improved = False
        for i in range(len(o)):
            for j in range(i + 1, len(o)):
                o[i], o[j] = o[j], o[i]
                c = count(o)
                if c < best:
                    best, improved = c, True
                else:
                    o[i], o[j] = o[j], o[i]
    print(f"closeup leaders: {count(order)} crossings in screen order, {best} after untangle")
    return o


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
    fig = plt.figure(figsize=(11, 14), dpi=110)   # r2 X1: narrower figure, larger type, so the print scale keeps the labels legible
    ax = fig.add_axes([0.0, 0.03, 0.62, 0.86], projection="3d", computed_zorder=False)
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
        # F5: link in its legend colour, no facet lines; r2 X3: ring and stabilizer ring without facet lines too
        ec, lw = ("none", 0) if i.startswith("link_") or i in ("ring", "stabilizer_ring") else ("k", 0.08)
        ax.add_collection3d(Poly3DCollection(tris, facecolor=COL[k], edgecolor=ec, alpha=a, linewidth=lw))
    # F4: the two HGH15CA blocks as separate outlined solids (footprint from the mesh, split at guide.carriage_length)
    cm = mesh["stab_carriage_a"]
    hull = list(MultiPoint([(v[0], v[1]) for v in cm["v"]]).convex_hull.exterior.coords)[:-1]
    sb = sols["stab_carriage_a"]["bbox"]
    zm = sb[2] + P.get("guide.carriage_length")
    for z0, z1, fc, nm in ((sb[2], zm, "#e88fc0", "stab_carriage_a block 1 (lower)"),
                           (zm, sb[5], "#a01462", "stab_carriage_a block 2 (upper)")):
        lo3 = [(x, y, z0) for x, y in hull]
        hi3 = [(x, y, z1) for x, y in hull]
        faces = [lo3, hi3] + [[lo3[k], lo3[(k + 1) % len(hull)], hi3[(k + 1) % len(hull)], hi3[k]] for k in range(len(hull))]
        ax.add_collection3d(Poly3DCollection(faces, facecolor=fc, edgecolor="k", alpha=0.95, linewidth=0.8))
        cx, cy = sum(p[0] for p in hull) / len(hull), sum(p[1] for p in hull) / len(hull)
        anchors[nm] = (cx, cy, (z0 + z1) / 2)
    # F5: ASSUMED envelopes; r2 X3: cleats red, flexure blades gold so the two read apart at the post foot
    cl, bl = envelopes(P, sols)
    for kind, (s0, s1, t0, t1, z0, z1) in cl + bl:
        fc, ec = (COL["assumed_envelope"], "#7a0000") if kind == "cleat" else (BLADE_COL, "#5a4500")
        ax.add_collection3d(Poly3DCollection(box_faces(xy, s0, s1, t0, t1, z0, z1), facecolor=fc, edgecolor=ec,
                                             alpha=0.55 if kind == "cleat" else 0.95, linewidth=0.4 if kind == "cleat" else 0.8))
    s_lo = P.get("frame_upper.radius") - P.get("stab_bracket.tube") / 2
    tm = P.get("stab_bracket.post_t_outer") - P.get("stab_bracket.tube") / 2
    pz0, pz1 = sols["stab_post_a"]["bbox"][2], sols["stab_post_a"]["bbox"][5]
    # r2 X3: the five low anchors spread over distinct visible spots: cleat on the +s post face, ear arm low on the -s side,
    # descent_stop_post up its shaft above the ear (set below)
    anchors["L40 cleats, post foot (ASSUMED, L9)"] = (*xy(s_lo + P.get("stab_bracket.tube") + 20, tm), pz0 + 2)
    anchors["L40 straps, post / top joint (ASSUMED)"] = (*xy(s_lo - 2, tm), pz1 + 20)
    rs, rt = P.get("stab_bracket.ear_root_s"), P.get("stab_bracket.ear_root_t")
    anchors["flexure blades 0.5 x 20 (ASSUMED, L8)"] = (*xy(rs[0] + 5, (rt[0] + rt[1]) / 2), sols["stab_ear_a"]["bbox"][2] + 18)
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
    ez0, ez1 = sols["stab_ear_a"]["bbox"][2], sols["stab_ear_a"]["bbox"][5]
    anchors["stab_ear_a"] = (*xy(s_lo - 25, tm), ez0 + 4)
    dp = anchors["descent_stop_post"]
    anchors["descent_stop_post"] = (dp[0], dp[1], (ez1 + sols["descent_stop_post"]["bbox"][5]) / 2)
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
    slots = [(1.03 if q % 2 == 0 else 1.10, 0.97 - q * (0.94 / max(len(order) - 1, 1))) for q in range(len(order))]
    order = untangle(ax, order, pts, slots)
    for q, n in enumerate(order):   # F4: staggered side column, leaders to the parts; r2 X3: slot order with the fewest crossings
        xf, yf = slots[q]
        ax.annotate(n, xy=pts[n], xycoords="data", xytext=(xf, yf), textcoords="axes fraction", fontsize=12, va="center",
                    bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="0.6", lw=0.4),
                    arrowprops=dict(arrowstyle="-", color="k", lw=0.5, shrinkA=0, shrinkB=0))
        ax.plot([pts[n][0]], [pts[n][1]], marker="o", markersize=2.5, color="k")
    ax.set_title(f"Step 12.3 close-up, column a, pose {pose}: two HGH15CA blocks on rail_a under the lift carriage,\nplate, SHS top member "
                 "and post (post alpha 0.3, rail drawn through it), ear on the stabilizer top.\nASSUMED envelopes drawn in this view only: "
                 "L40 cleats red, flexure blades gold. Triangles clipped to the box.", fontsize=12, loc="left")
    ax.tick_params(labelsize=10)
    ax.legend(handles=legend_handles() + [Patch(facecolor=COL["assumed_envelope"], edgecolor="#7a0000", alpha=0.55, label="L40 cleats and straps (ASSUMED)"),
                                          Patch(facecolor=BLADE_COL, edgecolor="#5a4500", label="flexure blades (ASSUMED)"),
                                          Patch(facecolor="#e88fc0", edgecolor="k", label="stabilizer carriage block 1 (lower)"),
                                          Patch(facecolor="#a01462", edgecolor="k", label="stabilizer carriage block 2 (upper)")],
              loc="upper left", bbox_to_anchor=(0.0, -0.01), ncol=2, fontsize=9.5)   # r2: below the axes, off the parts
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
    fig, axs = plt.subplots(1, 2, figsize=(10, 13), dpi=110)   # r2 X1: smaller figure, larger type, for the print scale
    fig.subplots_adjust(top=0.85, bottom=0.07, wspace=0.3)
    tzd = {}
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
                    # r2 X4: pair 11 (descent_arm / rail_a, on the rail face) takes its box down-left over frame_upper, clear of
                    # the stab_plate_a and descent_stop_post labels above it
                    off = (-95, -45) if pr == ("descent_arm", "rail_a") else (-80 if t_ > 120 else 14 + 60 * (nmark % 2), 18 + 20 * nmark)
                    ax.annotate(f"({n}) {r['dist']:.2f}", xy=(t_, z_), xytext=off,
                                textcoords="offset points", fontsize=11, weight="bold", zorder=9,
                                bbox=dict(boxstyle="round,pad=0.1", fc="yellow", ec="k", lw=0.4),
                                arrowprops=dict(arrowstyle="-", lw=0.5))   # stacked: coincident points do not overprint
                    nmark += 1
        # r2 X1: the distance list moves out of the image (print scale) to out/tz_distances.json, a table in the DOCX
        tzd["pairs"] = [f"{a} / {b}" for a, b in ELEV_PAIRS]
        tzd[pose] = [ln.split(": ", 1)[1] for ln in lines]
        ax.set_xlim(-60, 230)
        ax.set_ylim(zlo, zhi)
        ax.set_aspect("equal")
        ax.set_xlabel("t (mm), column-a local, rail side +;\nview along -s (from outside the column)", fontsize=11)
        ax.set_ylabel("z_S (mm)", fontsize=11)
        ax.set_title(f"pose {pose} (tip {sj['tip_z_S']:.2f} z_S)", fontsize=12)
        ax.tick_params(labelsize=10)
        place_labels(ax, plabels, fs=10)
    fig.suptitle("Step 12.3 column-a stabilizer bracket, t-z elevation: ear-to-descent-post gap\nand post-to-descent-arm clearance "
                 "(outlines are projections; numbers (n) at the closest-point midpoints;\nfull pair list: out/tz_distances.json)",
                 fontsize=12, y=0.995)
    fig.legend(handles=legend_handles(), loc="upper center", bbox_to_anchor=(0.5, 0.94), ncol=2, fontsize=9.5)
    (OUT / "tz_distances.json").write_text(json.dumps(tzd, indent=1), encoding="utf-8")
    p = HERE / "closeup_stab_bracket_a_tz.png"
    fig.savefig(p, bbox_inches="tight")
    plt.close(fig)
    return p


SEAT_IDS = ("receiver_seat", "receiver_spigot", "receiver_seat_angle_px", "receiver_seat_angle_nx")


def seat_plan(mdir):
    """r2 X2: plan view (from +Z) of the receiver seat at pose load. Dimensions from out/seat_plan.json (s3d_seat_plan.py under
    freecadcmd, read off out/jig3d_load.FCStd): seat-hole polygon, spigot radius, angle legs and the spigot-bottom / horizontal-leg
    overlap. Checks: mesh vertex boxes and seat_plan.json boxes against solids_load.json."""
    mesh, sj, sols = load_pose("load", mdir)
    off = check_placement({i: mesh[i] for i in SEAT_IDS}, sols)
    sp = json.loads((OUT / "seat_plan.json").read_text(encoding="utf-8"))
    off_fc = max(abs(a - b) for a, b in zip(sp["seat_bbox"] + sp["spigot_bbox"], sols["receiver_seat"]["bbox"] + sols["receiver_spigot"]["bbox"]))
    for aid, a in sp["angles"].items():
        off_fc = max(off_fc, max(abs(p - q) for p, q in zip(a["bbox"], sols[aid]["bbox"])))
    sb, hole, r_sp = sp["seat_bbox"], sp["seat_hole"], sp["spigot_r"]
    fig, ax = plt.subplots(figsize=(7.6, 8.4), dpi=150)
    fs = 9
    for aid, a in sp["angles"].items():
        h, v = a["horizontal_leg"], a["vertical_leg"]
        ax.add_patch(Rectangle((h[0], h[1]), h[2] - h[0], h[3] - h[1], facecolor=COL["assumed_envelope"], alpha=0.25, edgecolor="#7a0000", lw=0.8))
        ax.add_patch(Rectangle((v[0], v[1]), v[2] - v[0], v[3] - v[1], facecolor="#7a0000", alpha=0.8, edgecolor="#7a0000", lw=0.8))
        if a.get("overlap_outline"):
            ax.add_patch(Polygon(a["overlap_outline"], closed=True, facecolor="none", edgecolor="k", hatch="////", lw=1.0, zorder=4))
    seat = SPoly([(sb[0], sb[1]), (sb[3], sb[1]), (sb[3], sb[4]), (sb[0], sb[4])], [hole["outline"]])
    ax.add_patch(Polygon(list(seat.exterior.coords), closed=True, facecolor=COL["design_fixed"], alpha=0.12, edgecolor=COL["design_fixed"], lw=1.2))
    ax.add_patch(Polygon(hole["outline"], closed=True, facecolor="none", edgecolor=COL["design_fixed"], lw=1.2))
    th = [k * math.pi / 180 for k in range(361)]
    ax.plot([r_sp * math.cos(t) for t in th], [r_sp * math.sin(t) for t in th], color="k", lw=1.0, ls=(0, (8, 3, 2, 3)))
    px = sp["angles"]["receiver_seat_angle_px"]
    ob, uh = px["overlap_bbox"], px["under_hole_bbox"]
    y_ov, y_uh, x_in = ob[3], uh[3], px["horizontal_leg"][0]
    # dimensions
    arr = dict(arrowstyle="<->", lw=0.7, shrinkA=0, shrinkB=0)
    ax.annotate("", xy=(-hole["inradius"], 0), xytext=(hole["inradius"], 0), arrowprops=arr)
    ax.text(0, 6, f"seat hole D{2 * hole['inradius']:.1f}\n({hole['sides']}-gon, inradius {hole['inradius']:.1f})", fontsize=fs, ha="center",
            va="bottom", bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
    a_sp = math.radians(250)
    ax.annotate(f"spigot bottom face\nr {r_sp:.1f} (z_S {sp['spigot_bbox'][2]:.0f})", xy=(r_sp * math.cos(a_sp), r_sp * math.sin(a_sp)), xytext=(0, -30),
                fontsize=fs, ha="center", va="center", bbox=dict(fc="white", ec="none", alpha=0.85, pad=1),
                arrowprops=dict(arrowstyle="->", lw=0.7))
    xd = 104
    ax.annotate("", xy=(xd, -y_ov), xytext=(xd, y_ov), arrowprops=arr)
    for y in (y_ov, -y_ov):
        ax.plot([x_in, xd + 4], [y, y], color="k", lw=0.4)
    ax.text(xd + 3, 0, f"overlap |y| < {y_ov:.2f}\n(spigot r {r_sp:.0f} on leg\nfrom x {x_in:.0f})", fontsize=fs, va="center", ha="left")
    xd2 = 116
    ax.annotate("", xy=(xd2, -y_uh), xytext=(xd2, y_uh), arrowprops=dict(arrowstyle="<->", lw=0.5, color="0.35", shrinkA=0, shrinkB=0))
    ax.text(xd2, -y_uh - 4, f"leg under hole\n|y| < {y_uh:.2f}", fontsize=fs - 1, ha="center", va="top", color="0.25")
    yd = -124
    hl, vl = px["horizontal_leg"], px["vertical_leg"]
    ax.annotate("", xy=(hl[0], yd), xytext=(hl[2], yd), arrowprops=arr)
    ax.text((hl[0] + hl[2]) / 2, yd - 3, f"horizontal leg\nx {hl[0]:.0f} to {hl[2]:.0f}", fontsize=fs, ha="center", va="top")
    for x in (hl[0], hl[2]):
        ax.plot([x, x], [sb[1], yd - 2], color="k", lw=0.4)
    ax.annotate(f"vertical leg x {vl[0]:.0f} to {vl[2]:.0f}\non the support inner face\n(x +-{sb[3]:.0f})", xy=(vl[0], 95), xytext=(30, 128),
                fontsize=fs, ha="center", va="bottom", arrowprops=dict(arrowstyle="-", lw=0.6))
    ax.annotate(f"seat plate {sb[3] - sb[0]:.0f} x {sb[4] - sb[1]:.0f},\nz_S {sb[2]:.0f} to {sb[5]:.0f}", xy=(-40, 100), xytext=(-95, 128),
                fontsize=fs, ha="center", va="bottom", arrowprops=dict(arrowstyle="-", lw=0.6))
    ax.set_xlim(-140, 150)
    ax.set_ylim(-150, 160)
    ax.set_aspect("equal")
    ax.set_xlabel("x (mm), slot line C +X", fontsize=fs)
    ax.set_ylabel("y (mm)", fontsize=fs)
    ax.tick_params(labelsize=fs - 1)
    ax.legend(handles=[Patch(facecolor=COL["design_fixed"], alpha=0.3, edgecolor=COL["design_fixed"], label="receiver_seat (translucent, over the angles)"),
                       Patch(facecolor=COL["assumed_envelope"], alpha=0.3, edgecolor="#7a0000", label="angle horizontal leg, z_S 45 to 48 (ASSUMED)"),
                       Patch(facecolor="#7a0000", label="angle vertical leg, z_S 18 to 48 (ASSUMED)"),
                       Patch(facecolor="none", edgecolor="k", hatch="////", label=f"spigot bottom on the leg, {px['overlap_area']:.0f} mm2 per angle")],
              loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=2, fontsize=fs - 1, framealpha=0.95)
    ax.set_title("Receiver seat, plan from +Z, pose load (all poses alike: fixed parts)\nDimensions read off the built solids (jig3d_load.FCStd)",
                 fontsize=fs + 1)
    p = HERE / "plan_receiver_seat.png"
    fig.savefig(p, bbox_inches="tight")
    plt.close(fig)
    return p, off, off_fc


def section_pair(mdir, numbers, plane):
    """r2 X1: one section pair per figure (load, capture_end), sized for a full-width page, numbers as section_screw_c.png.
    Writes the pair's key to out/section_keys.json for the DOCX table."""
    P = SP.params13()
    th, s_c = P.get("jackscrew.angle")[2], _s_plane(P)
    if plane == "x0":
        fig, axs = plt.subplots(1, 2, figsize=(9.4, 12.6), dpi=150)
        xlim, xl = (-420, 420), "y (mm); seen from +X"
    else:
        fig, axs = plt.subplots(1, 2, figsize=(6.4, 12.6), dpi=150)
        xlim, xl = (-140, 280), "t (mm) = x; from the drill axis"
    fig.subplots_adjust(wspace=0.18, left=0.09, right=0.99, top=0.94, bottom=0.05)
    used = {}
    for ax, pose in zip(axs, ("load", "capture_end")):
        title = f"x = 0, pose {pose}" if plane == "x0" else f"s = {s_c:g}, theta {th:g}, {pose}"
        before = set(numbers)
        labels = section_panel(ax, pose, mdir, numbers, plane, xlim, title, tfs=9.5)
        assert set(numbers) == before, "section_pair: a part not numbered in section_screw_c.png"
        used.update({t: True for t, _, _ in labels})
        ax.set_xlabel(xl, fontsize=10)
        ax.title.set_fontsize(11)
        ax.tick_params(labelsize=9)
        place_labels(ax, labels, fs=10)
    axs[0].set_ylabel("z_S (mm)", fontsize=10)
    keys = json.loads((OUT / "section_keys.json").read_text(encoding="utf-8")) if (OUT / "section_keys.json").exists() else {}
    keys[plane] = sorted([[n, i] for i, n in numbers.items() if str(n) in used])
    (OUT / "section_keys.json").write_text(json.dumps(keys, indent=1), encoding="utf-8")
    p = HERE / f"section_screw_c_{plane}.png"
    fig.savefig(p, bbox_inches="tight")
    plt.close(fig)
    return p


# ---------------------------------------------------------------- 12.4: bracket and gusset close-ups, base plan

PRINT_ARROW = "#00a0e0"


def _mesh_ax(ax, mesh, sols, ids, R3, alpha_override=None, hi=()):
    """Draw meshes of ids in a frame given by R3 (world xyz -> frame (s, t, z))."""
    for i in ids:
        m = mesh.get(i)
        if not m:
            continue
        tris = [[R3(m["v"][k]) for k in f] for f in m["f"]]
        k = key(sols[i])
        col = "#1f9e4a" if i in hi else COL[k]
        a = 0.95 if i in hi else (alpha_override if alpha_override is not None else max(ALPHA[k], 0.25))
        ax.add_collection3d(Poly3DCollection(tris, facecolor=col, edgecolor="k" if i in hi else "none", linewidth=0.1, alpha=a))


def _col_frame(P, x):
    th = math.radians(P.get("jackscrew.angle")[{"b": 0, "a": 1, "c": 2}[x]])
    c, s_ = math.cos(th), math.sin(th)
    return lambda v: (v[0] * c + v[1] * s_, -v[0] * s_ + v[1] * c, v[2])


def _label(ax, text, xy=(0.02, 0.97)):
    """6b Y6: figure labels in black on a white box, off the part (axes coordinates)."""
    ax.text2D(xy[0], xy[1], text, transform=ax.transAxes, fontsize=10, color="k", va="top",
              bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="0.4", lw=0.6))


HOLE = {"M4": ("#d62728", "o"), "M5": ("#1f3fbf", "s"), "M6": ("#7b3fa0", "^"), "M8": ("#ff7f0e", "D")}


def bracket_holes(P, role, sols, x, b, zb):
    """6b Y2: hole positions in the column frame (s, t, z): M4 block bolts (B 26 x C 26 per HGH15CA block, heads counterbored
    guide.block_bolt_cbore in the flange; drawn on the flange inboard face) and M5 foot through-bolts (two per foot)."""
    face = P.get("frame_upper.radius") - P.get("profile.width") / 2 - P.get("guide.carriage_height")
    fl = face - P.get("printed.flange_thickness")
    L = P.get("guide.carriage_length")
    car = sols[("carriage_" if role == "top_bracket" else "stab_carriage_") + x]["bbox"]
    if role == "top_bracket":
        zc = [(car[2] + car[5]) / 2]
        fs, ft = P.get("top_bracket.foot_s"), P.get("top_bracket.foot_t")
    else:
        zc = [car[2] + L / 2, car[5] - L / 2]
        fs = P.get("bottom_bracket.body_s")
        ft = [P.get("camera.body")[0] / 2 + P.get("guide.stack_clear"), P.get("bottom_bracket.half_width")]
    m4 = [(fl, tt, z + dz) for z in zc for tt in (-13.0, 13.0) for dz in (-13.0, 13.0)]
    sm, tm = (fs[0] + fs[1]) / 2, (ft[0] + ft[1]) / 2
    m5 = [(sm + ds, sg * tm, zb[1]) for sg in (-1, 1) for ds in (-8.0, 8.0)]
    return {"M4": m4, "M5": m5}


def bracket_closeup(mdir, role, pose="load", x="a"):
    """Printed bracket of column x in its column frame (s radial, t tangential), neighbours translucent. 6b: printer-Z label
    in black on white off the part (Y6), bed face shaded (Y6), blade zones in a distinct shade (Y6), hole positions (Y2),
    box in fixed part-frame order s x t x z (Y8)."""
    P = SP.params13()
    mesh, sj, sols = load_pose(pose, mdir)
    R3 = _col_frame(P, x)
    i = f"{role}_{x}"
    b = sols[i]["col_box"]
    zb = sols[i]["bbox"][2], sols[i]["bbox"][5]
    lo = [b["s"][0] - 60, b["t"][0] - 60, zb[0] - 60]
    hi_ = [b["s"][1] + 80, b["t"][1] + 60, zb[1] + 60]
    near = []
    for j, sd in sols.items():
        if j == i or j not in mesh:
            continue
        cb = sd.get("col_box") if sd.get("col_box", {}).get("col") == x else None
        if cb is None:
            vs = [R3(v) for v in mesh[j]["v"]]
            cb = {"s": [min(v[0] for v in vs), max(v[0] for v in vs)], "t": [min(v[1] for v in vs), max(v[1] for v in vs)]}
        if cb["s"][1] < lo[0] or cb["s"][0] > hi_[0] or cb["t"][1] < lo[1] or cb["t"][0] > hi_[1] or sd["bbox"][5] < lo[2] or sd["bbox"][2] > hi_[2]:
            continue
        near.append(j)
    fig = plt.figure(figsize=(10, 9), dpi=120)
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    _mesh_ax(ax, mesh, sols, near, R3, alpha_override=0.12)
    _mesh_ax(ax, mesh, sols, [i], R3, hi=(i,))
    # bed face: the flange face on the HGH15CA block (s max of the part), the faces of the mesh lying on it
    vs = [R3(v) for v in mesh[i]["v"]]
    s1 = max(v[0] for v in vs)
    bed = [v for v in vs if v[0] > s1 - 0.05]
    tb = (min(v[1] for v in bed), max(v[1] for v in bed)); zbed = (min(v[2] for v in bed), max(v[2] for v in bed))
    ax.add_collection3d(Poly3DCollection([[(s1 + 0.5, tb[0], zbed[0]), (s1 + 0.5, tb[1], zbed[0]), (s1 + 0.5, tb[1], zbed[1]), (s1 + 0.5, tb[0], zbed[1])]],
                                         facecolor="#00a0e0", edgecolor="#005f87", linewidth=1.2, alpha=0.45))
    # printer Z: out of the bed face, toward -s
    zc = (zbed[0] + zbed[1]) / 2; tc = (tb[0] + tb[1]) / 2
    ax.quiver(s1 + 2, tc, zc, -70, 0, 0, color=PRINT_ARROW, linewidth=3, arrow_length_ratio=0.25)
    # flexure blade zones (radial blades: thin in s, across the foot in t, under the bolting pad)
    if role == "top_bracket":
        fs, ft, bh, bt, pad = P.get("top_bracket.foot_s"), P.get("top_bracket.foot_t"), P.get("top_bracket.blade_height"), P.get("top_bracket.blade_thickness"), 0.0
    else:
        fs = P.get("bottom_bracket.body_s"); ft = [P.get("camera.body")[0] / 2 + P.get("guide.stack_clear"), P.get("bottom_bracket.half_width")]
        bh, bt, pad = P.get("bottom_bracket.blade_height"), P.get("bottom_bracket.blade_thickness"), 8.0
    sm = (fs[0] + fs[1]) / 2
    for sg in (-1, 1):
        t0, t1 = sorted((sg * ft[0], sg * ft[1]))
        ax.add_collection3d(Poly3DCollection(box_faces(lambda s, t: (s, t), sm - bt / 2, sm + bt / 2, t0, t1, zb[1] - pad - bh, zb[1] - pad),
                                             facecolor="#f2c200", edgecolor="#8a6d00", linewidth=0.6, alpha=0.95))
    holes = bracket_holes(P, role, sols, x, b, zb)
    for k, pts in holes.items():
        c, mk = HOLE[k]
        ax.scatter([q[0] for q in pts], [q[1] for q in pts], [q[2] for q in pts], color=c, marker=mk, s=40, depthshade=False, edgecolors="k", linewidths=0.5)
    ax.set_xlim(lo[0], hi_[0]); ax.set_ylim(lo[1], hi_[1]); ax.set_zlim(lo[2], hi_[2])
    ax.set_box_aspect((hi_[0] - lo[0], hi_[1] - lo[1], hi_[2] - lo[2]))
    ax.view_init(elev=20, azim=-60)
    ax.set_xlabel(f"s, column {x} radial (mm)"); ax.set_ylabel("t (mm)"); ax.set_zlabel("z_S (mm)")
    ext = (b["s"][1] - b["s"][0], b["t"][1] - b["t"][0], zb[1] - zb[0])
    orient = P.get(f"{role}.print_orientation") if P.has(f"{role}.print_orientation") else ""
    _label(ax, "printer Z along -s, out of the bed face (blue arrow)\nblue face: bed face (flange on the HGH15CA block)\n"
               "yellow: radial flexure blades (zone)\n"
               f"red circles: M4 into the block, heads counterbored {P.get('guide.block_bolt_cbore'):g} deep\n"
               "blue squares: M5 through-bolts, washer plate on the ring" + (" / stabilizer" if role == "bottom_bracket" else ""))
    ax.set_title(f"{i} (printed CF-PC, green) at {pose}, column-{x} frame; b and c identical in their column frames; neighbours translucent\n"
                 f"box s x t x z = {ext[0]:.1f} x {ext[1]:.1f} x {ext[2]:.1f} mm (part frame)" + (", torsion box hollow (see cutaway)" if role == "bottom_bracket" else "")
                 + "\n" + "\n".join(textwrap.wrap(f"orientation: {orient}", 110)), fontsize=9)
    out = HERE / f"closeup_{role}_{x}_{pose}.png"
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)
    return out


def bottom_bracket_cutaway(mdir, pose="load", x="c"):
    """6b Y1: the bottom-bracket torsion box, true cuts from the FreeCAD solid: s-z at t 0 (plane x = 0 for column c) and t-z
    through cell 2 (plane bb_cell). Walls, the three diaphragms (gussets, R2-8) and the closed cells read off the cut."""
    P = SP.params13()
    i = f"bottom_bracket_{x}"
    sx = json.loads((Path(mdir) / f"section_x0_{pose}.json").read_text())[i]
    st = json.loads((Path(mdir) / f"section_bb_cell_{pose}.json").read_text())[i]
    fig, axs = plt.subplots(1, 2, figsize=(12, 8), dpi=130, gridspec_kw={"width_ratios": [1.1, 1]})
    for ax, wires, flip, xl in ((axs[0], sx, True, "s, column c radial (mm)"), (axs[1], st, False, "t (mm)")):
        ws = [[(-u if flip else u, z) for u, z in w] for w in wires]
        for sp, holes in rings(ws):
            path = MPath.make_compound_path(*[MPath(list(r.coords)) for r in [sp.exterior] + holes])
            ax.add_patch(PathPatch(path, facecolor="#1f9e4a", edgecolor="k", linewidth=0.8, alpha=0.85, hatch="///"))
            for h in holes:
                hb = SPoly(h).bounds
                ax.text((hb[0] + hb[2]) / 2, (hb[1] + hb[3]) / 2, f"cell {hb[2] - hb[0]:.1f} x {hb[3] - hb[1]:.1f}", ha="center", va="center", fontsize=8,
                        rotation=90 if hb[2] - hb[0] < 40 else 0)
        ax.set_aspect("equal"); ax.autoscale_view(); ax.set_xlabel(xl); ax.set_ylabel("z_S (mm)")
        ax.grid(True, linewidth=0.3)
    d = P.get("bottom_bracket.diaphragms")
    z0 = min(z for w in sx for _, z in w)
    for k, s in enumerate(d):
        axs[0].annotate(f"diaphragm s {s:g}", xy=(s, z0), xytext=(s, z0 - 18 - 16 * k), ha="center", fontsize=8, arrowprops=dict(arrowstyle="->", lw=0.6))
    axs[0].set_ylim(z0 - 70, None)
    axs[0].set_title(f"s-z cut at t 0 (plane x = 0), pose {pose}\nwalls {P.get('bottom_bracket.box_wall'):g}; 6 mm diaphragms (gussets, R2-8)\n"
                     f"at s {', '.join(f'{v:g}' for v in d)}; 222 merges with the flange", fontsize=9)
    sc = (d[0] + d[1]) / 2
    axs[1].set_title(f"t-z cut at s {sc:g} (cell 2)\nclosed box, walls {P.get('bottom_bracket.box_wall'):g}", fontsize=9)
    fig.suptitle(f"{i}: printed CF-PC torsion box, true cuts of the built solid (MEASURED off the FreeCAD section)", fontsize=11)
    out = HERE / f"cutaway_bottom_bracket_{x}.png"
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)
    return out


def gusset_closeup(mdir, pose="load", x="c"):
    """Column-foot printed gussets of column x with the foot plate, arm and column; printer-Z arrow along t."""
    P = SP.params13()
    mesh, sj, sols = load_pose(pose, mdir)
    R3 = _col_frame(P, x)
    ids = [f"foot_gusset_l_{x}", f"foot_gusset_r_{x}"]
    ctx = [f"foot_plate_{x}", f"base_member_{x}", f"frame_upper_{x}", f"rail_low_{x}", f"floor_pad_{x}", "plywood_base"]
    fig = plt.figure(figsize=(10, 8), dpi=120)
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    def clip(i):
        m = mesh.get(i)
        if not m:
            return
        # context parts are prisms: draw their column-frame box clipped to the view window
        vs = [R3(v) for v in m["v"]]
        lo = [max(min(v[0] for v in vs), 150), max(min(v[1] for v in vs), -140), max(min(v[2] for v in vs), 0)]
        hi = [min(max(v[0] for v in vs), 420), min(max(v[1] for v in vs), 140), min(max(v[2] for v in vs), 290)]
        if any(lo[k] >= hi[k] for k in range(3)):
            return
        c = [[(lo[0] if q & 1 == 0 else hi[0]), (lo[1] if q & 2 == 0 else hi[1]), (lo[2] if q & 4 == 0 else hi[2])] for q in range(8)]
        faces = [[c[0], c[1], c[3], c[2]], [c[4], c[5], c[7], c[6]], [c[0], c[1], c[5], c[4]], [c[2], c[3], c[7], c[6]],
                 [c[0], c[2], c[6], c[4]], [c[1], c[3], c[7], c[5]]]
        col = {"foot_plate": "#9aa5ae", "base_member": "#5b6670", "frame_upper": "#d9822b", "rail_low": "#2aa198", "floor_pad": "#d62728", "plywood": "#e3c58f"}
        ax.add_collection3d(Poly3DCollection(faces, facecolor=next(v for k_, v in col.items() if i.startswith(k_)), edgecolor="k",
                                             linewidth=0.2, alpha=0.25))
    for i in ctx:
        clip(i)
    _mesh_ax(ax, mesh, sols, ids, R3, alpha_override=0.15)
    g = sols[ids[1]]["col_box"]
    gz0, gz1 = sols[ids[1]]["bbox"][2], sols[ids[1]]["bbox"][5]
    tube_s1 = P.get("frame_upper.radius") + P.get("profile.width") / 2
    leg = 12.0   # leg and web thickness drawn (DECLARED drawing value)
    for sg in (-1, 1):   # 6b Y7: the gusset as drawn parts inside the envelope: vertical leg on the tube, foot leg on the plate, triangular web
        ta, tb_ = sorted((sg * g["t"][0] if sg > 0 else -g["t"][1], sg * g["t"][1] if sg > 0 else -g["t"][0]))
        tm = (ta + tb_) / 2
        web = [[(g["s"][0], tm - 3, gz0), (g["s"][1], tm - 3, gz0), (g["s"][0], tm - 3, gz1)], [(g["s"][0], tm + 3, gz0), (g["s"][1], tm + 3, gz0), (g["s"][0], tm + 3, gz1)]]
        web += [[(g["s"][1], tm - 3, gz0), (g["s"][0], tm - 3, gz1), (g["s"][0], tm + 3, gz1), (g["s"][1], tm + 3, gz0)]]
        ax.add_collection3d(Poly3DCollection(web, facecolor="#1f9e4a", edgecolor="k", linewidth=0.4, alpha=0.95))
        tin = ta if sg > 0 else tb_ - leg
        ax.add_collection3d(Poly3DCollection(box_faces(lambda s, t: (s, t), g["s"][0], tube_s1, tin, tin + leg, gz0, gz1), facecolor="#1f9e4a", edgecolor="k", linewidth=0.3, alpha=0.95))
        ax.add_collection3d(Poly3DCollection(box_faces(lambda s, t: (s, t), g["s"][0], g["s"][1], ta, tb_, gz0, gz0 + leg), facecolor="#1f9e4a", edgecolor="k", linewidth=0.3, alpha=0.95))
        m8 = [((g["s"][0] + tube_s1) / 2, sg * g["t"][0], gz0 + dz) for dz in (35.0, 80.0)] + [(s, tm, gz0 + leg) for s in (g["s"][1] - 50.0, g["s"][1] - 15.0)]
        c, mk = HOLE["M8"]
        ax.scatter([q[0] for q in m8], [q[1] for q in m8], [q[2] for q in m8], color=c, marker=mk, s=45, depthshade=False, edgecolors="k", linewidths=0.5)
    ax.quiver((g["s"][0] + g["s"][1]) / 2, g["t"][1] + 5, gz1 + 20, 0, 60, 0, color=PRINT_ARROW, linewidth=3, arrow_length_ratio=0.25)
    _label(ax, "printer Z along t (blue arrow): web face on the bed\ngreen: vertical leg on the tube side face, foot leg on the plate, triangular web\n"
               "orange diamonds: M8, 2 through the tube (vertical leg), 2 through the plate overhang (foot leg), nuts under the plate\n"
               "translucent: the 130 x 50 x 100 envelope used in the clash check")
    ax.set_xlim(150, 420); ax.set_ylim(-140, 140); ax.set_zlim(0, 290)
    ax.set_box_aspect((270, 280, 290))
    ax.view_init(elev=22, azim=-55)
    ax.set_xlabel(f"s, column {x} radial (mm)"); ax.set_ylabel("t (mm)"); ax.set_zlabel("z_S (mm)")
    ob = sols[ids[0]].get("obb") or [0, 0, 0]
    ax.set_title(f"Column {x} foot: printed CF-PC gussets, envelope {ob[0]:.0f} x {ob[1]:.0f} x {ob[2]:.0f} mm (translucent), legs and web drawn "
                 "schematically (12 thick, DECLARED), on the steel foot plate and the 30-6060 arm", fontsize=9)
    out = HERE / f"closeup_foot_gusset_{x}.png"
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)
    return out


BASE_IDS = ("base_member_a", "base_member_b", "base_member_c", "foot_plate_a", "foot_plate_b", "foot_plate_c", "node_bracket_acute_a", "node_bracket_obtuse_a",
            "node_bracket_acute_b", "node_bracket_obtuse_b", "foot_gusset_l_a", "foot_gusset_r_a", "foot_gusset_l_b", "foot_gusset_r_b", "foot_gusset_l_c", "foot_gusset_r_c",
            "stand_node", "frame_upper_a", "frame_upper_b", "frame_upper_c", "receiver", "floor_pad_a", "floor_pad_b", "floor_pad_c", "plywood_base")
BASE_COL = {"base_member": "#5b6670", "node_bracket": "#7cc47f", "foot_plate": "#9aa5ae", "foot_gusset": "#1f9e4a", "stand_node": "#c2187a",
            "frame_upper": "#d9822b", "receiver": "#2f6fd0", "floor_pad": "#d62728", "plywood": "#e3c58f"}


MARGIN = {}


def plywood_margin(mesh, sols):
    """Least plan distance from any vertex of a part below z_S 200 to the plywood edge, in the sheet frame (MEASURED off the
    FreeCAD tessellation of the built solids)."""
    P = SP.params13()
    c, s = math.cos(math.radians(P.get("base.plywood_rot"))), math.sin(math.radians(P.get("base.plywood_rot")))
    cx, cy = P.get("base.plywood_centre"); h = P.get("base.plywood")[0] / 2
    best = None
    for i, m in mesh.items():
        if i == "plywood_base" or i not in sols or sols[i]["bbox"][2] > 200:
            continue
        for x, y, z in m["v"]:
            u, w = (x - cx) * c + (y - cy) * s, -(x - cx) * s + (y - cy) * c
            d = h - max(abs(u), abs(w))
            if best is None or d < best[0]:
                best = (d, i)
    return best


def base_plan(mdir, pose="load"):
    """Plan view (z_S below 200) of the base on the floor: arms, node brackets, feet, gussets, stand node, column tubes, receiver."""
    P = SP.params13()
    mesh, sj, sols = load_pose(pose, mdir)
    if "plywood_base" in sols:
        MARGIN.update(zip(("least", "part"), plywood_margin(mesh, sols)))
        (OUT / "plywood_margin.json").write_text(json.dumps({"least_mm": round(MARGIN["least"], 2), "part": MARGIN["part"], "pose": pose,
                                                             "basis": "plan distance, vertices of every solid below z_S 200, sheet frame"}), encoding="utf-8")
    fig, ax = plt.subplots(figsize=(10, 10), dpi=130)
    order = ["plywood", "base_member", "node_bracket", "foot_plate", "frame_upper", "foot_gusset", "stand_node", "receiver", "floor_pad"]
    for grp in order:
        for i in BASE_IDS:
            if not i.startswith(grp) or i not in mesh:
                continue
            m = mesh[i]
            tris = [[(m["v"][k][0], m["v"][k][1]) for k in f] for f in m["f"] if min(m["v"][k][2] for k in f) < 200]
            if not tris:
                continue
            u = unary_union([SPoly(t).buffer(0.01) for t in tris if SPoly(t).area > 1e-6])
            geoms = getattr(u, "geoms", [u])
            for gg in geoms:
                if grp == "receiver":   # 6b Y3: receiver as an outline only, so the stand node pad reads magenta
                    ax.add_patch(Polygon(list(gg.exterior.coords), closed=True, fill=False, edgecolor=BASE_COL[grp], linewidth=1.0, linestyle="--", zorder=7))
                elif grp == "node_bracket":   # 6b Y3: each wedge outlined dark and labelled, T-nut positions dotted
                    ax.add_patch(Polygon(list(gg.exterior.coords), closed=True, facecolor=BASE_COL[grp], edgecolor="#123d14", linewidth=1.6, alpha=0.9, zorder=3))
                    tri = list(gg.simplify(0.5).exterior.coords)[:-1]
                    if len(tri) == 3:
                        L_ = [math.dist(tri[(k + 1) % 3], tri[(k + 2) % 3]) for k in range(3)]
                        kc = L_.index(max(L_)); cpt = tri[kc]
                        for q in (tri[(kc + 1) % 3], tri[(kc + 2) % 3]):
                            for dd in (30.0, 80.0):
                                f_ = dd / math.dist(cpt, q)
                                ax.plot(cpt[0] + f_ * (q[0] - cpt[0]), cpt[1] + f_ * (q[1] - cpt[1]), "o", ms=3.5, mfc="white", mec="#123d14", zorder=8)
                    nm = i.replace("node_bracket_", "").replace("_", " ")
                    cx_, cy_ = gg.centroid.x, gg.centroid.y
                    ax.annotate(nm, xy=(cx_, cy_), xytext=(cx_ * 1.9 + (40 if cx_ > 0 else -40), cy_ * 1.25 + (25 if cy_ > 0 else -15)), fontsize=8.5, ha="center",
                                arrowprops=dict(arrowstyle="-", lw=0.6), bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="0.4", lw=0.4), zorder=9)
                elif grp == "plywood":
                    ax.add_patch(Polygon(list(gg.exterior.coords), closed=True, facecolor=BASE_COL[grp], edgecolor="#8a6a2f", linewidth=1.2, alpha=0.6, zorder=0))
                elif grp == "floor_pad":
                    ax.add_patch(Polygon(list(gg.exterior.coords), closed=True, fill=False, edgecolor=BASE_COL[grp], linewidth=1.4, zorder=6))
                else:
                    ax.add_patch(Polygon(list(gg.exterior.coords), closed=True, facecolor=BASE_COL[grp], edgecolor="k", linewidth=0.4, alpha=0.85))
    for x, i in (("a", 1), ("b", 0), ("c", 2)):
        for (bx, by) in P.get(f"frame_upper.foot_bolts_{x}"):
            ax.add_patch(plt.Circle((bx, by), 4.5, facecolor="white", edgecolor="k", linewidth=0.6, zorder=5))
        th = math.radians(P.get("jackscrew.angle")[i])
        ax.text(480 * math.cos(th), 480 * math.sin(th), f"column {x}", ha="center", fontsize=11, weight="bold")
    ax.plot([0], [0], marker="+", color="k", markersize=14)
    ax.annotate("drill axis", xy=(0, 0), xytext=(-300, -60), fontsize=9, arrowprops=dict(arrowstyle="-", lw=0.6), zorder=9,
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="0.4", lw=0.4))
    ax.annotate("stand node pad on C\n120 x 120 x 8 (magenta)", xy=(45, -45), xytext=(-330, -150), fontsize=8.5, arrowprops=dict(arrowstyle="-", lw=0.6),
                zorder=9, bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="0.4", lw=0.4))
    Rr = P.get("frame_upper.radius"); thc = math.radians(P.get("jackscrew.angle")[2])   # 6b Y5: R dimension, axis to the column c centre
    off = 75.0
    ax.annotate("", xy=(off, Rr * math.sin(thc)), xytext=(off, 0), arrowprops=dict(arrowstyle="<->", lw=0.9), zorder=9)
    ax.plot([0, off + 8], [Rr * math.sin(thc)] * 2, color="k", lw=0.5, zorder=9)
    ax.plot([0, off + 8], [0, 0], color="k", lw=0.5, zorder=9)
    ax.text(off + 6, Rr * math.sin(thc) / 2, f"R {Rr:g}\n(axis to column c centre)", fontsize=9, va="center", zorder=9,
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="0.4", lw=0.4))
    r_h = P.get("frame_upper.radius") + 90.0
    hull = [(r_h * math.cos(math.radians(a)), r_h * math.sin(math.radians(a))) for a in (30, 150, 270, 30)]
    ax.plot(*zip(*hull), color="#d62728", linestyle="--", linewidth=0.8)
    for x, i in (("a", 1), ("b", 0), ("c", 2)):   # floor contact under each foot: the arm bottom, R - 105 to R + 105 along the radial
        th = math.radians(P.get("jackscrew.angle")[i]); c_, s_ = math.cos(th), math.sin(th)
        r0, r1 = P.get("frame_upper.radius") - 105, P.get("frame_upper.radius") + 105
        ax.plot([r0 * c_, r1 * c_], [r0 * s_, r1 * s_], color="#d62728", linewidth=3, alpha=0.6, zorder=6)
    for (bx, by) in P.get("base.plywood_bolts"):   # plywood bolts from below (M6, counterbored in the sheet underside)
        ax.add_patch(plt.Circle((bx, by), 6.0, facecolor="#8a6a2f", edgecolor="k", linewidth=0.6, zorder=10))
    pw = sols.get("plywood_base")
    if pw:
        ax.text(P.get("base.plywood_centre")[0], P.get("base.plywood_centre")[1] - 520, f"plywood 914.4 x 914.4 x 19.05, turned {P.get('base.plywood_rot'):g} deg, "
                f"centre ({P.get('base.plywood_centre')[0]:g}, {P.get('base.plywood_centre')[1]:g}); least edge margin {MARGIN.get('least', float('nan')):.2f} to {MARGIN.get('part', '?')}",
                ha="center", fontsize=8.5, bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="0.4", lw=0.4), zorder=11)
    ax.set_xlim(-640, 700); ax.set_ylim(-700, 640)
    ax.set_aspect("equal")
    ax.set_xlabel("x (mm)"); ax.set_ylabel("y (mm)")
    ax.legend(handles=[Patch(facecolor=BASE_COL[g], label=t) for g, t in (
        ("base_member", "30-6060 arms (R2-7 star)"), ("node_bracket", "printed CF-PC node wedges (4)"),
        ("foot_plate", "column foot plates 210 x 210 x 10"), ("foot_gusset", "printed CF-PC foot gussets"),
        ("stand_node", "stand node pad 120 x 120 x 8"), ("frame_upper", "column tubes"))]
        + [Patch(facecolor="white", edgecolor="k", label="M8 foot bolts in the top slots (8 per foot)"),
           Patch(facecolor="#d62728", alpha=0.6, label="floor pads 210 x 60 x 2 under each foot (member contact on the plywood)"),
           plt.Line2D([], [], color="#d62728", linestyle="--", lw=0.8, label=f"tipping hull (outer pad contact, R + 90), edge {P.get('base.footprint_tip_edge'):.1f} from the axis"),
           plt.Line2D([], [], marker="o", ms=4, mfc="white", mec="#123d14", lw=0, label="wedge M6 roll-in T-nuts (30, 80 from the corner; z 15 and 45)"),
           plt.Line2D([], [], color="#2f6fd0", linestyle="--", lw=1.0, label="receiver placeholder outline (Sean)"),
           Patch(facecolor="#e3c58f", edgecolor="#8a6a2f", label="3/4 in plywood sheet, loose on the floor"),
           plt.Line2D([], [], marker="o", ms=5, mfc="#8a6a2f", mec="k", lw=0, label="M6 plywood bolts into the member bottom slots (19)")], loc="upper left", fontsize=7.5)
    ax.set_title("Step 12.4 base, plan (bolted to a 3/4 in plywood sheet loose on the floor, no floor anchors): z_S below 200", fontsize=11)
    out = HERE / "plan_base.png"
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)
    return out


if __name__ == "__main__":
    md = sys.argv[1]
    marks = R.geometry_markers()
    for pose in POSES:
        p, off = iso(pose, md, marks)
        print(p.name, f"mesh-vs-solids bbox max diff {off:.3f}")
    sp_, nums = section(md)
    print(sp_.name)
    for pl in ("x0", RAIL_PLANE):
        print(section_pair(md, nums, pl).name)
    for role in ("top_bracket", "bottom_bracket"):   # 6b Y9: one close-up per bracket type (b, c identical in their column frames)
        print(bracket_closeup(md, role, "load", "a").name)
    print(bottom_bracket_cutaway(md, "load", "c").name)
    print(gusset_closeup(md, "load", "c").name)
    print(base_plan(md).name)
