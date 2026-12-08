"""Step 8.6 section renders (docs/renders/step8.6/). Run under freecadcmd from the repo root after step8_build.py:
    freecadcmd build_parts/step86_render.py
Sections are cut from the STEP files in output/step8 with step8_render.section (closed-wire check, raises on failure). Moving parts (record
"moves") are drawn at the named pose (step8col.POSE_DZ). Each PNG names its view direction and up axis. Prints RENDER_OK when every view is written."""
import json
import math
import os
import pathlib
import sys

ROOT = pathlib.Path(os.getcwd())
sys.path.insert(0, str(ROOT / "build_parts"))
import FreeCAD as App  # noqa: E402
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, Rectangle  # noqa: E402
import types  # noqa: E402
_src = (ROOT / "build_parts" / "step8_render.py").read_text(encoding="utf-8")
R = types.ModuleType("step8_render_defs")      # the 8.5 helpers without its module-level main() run
R.__file__ = str(ROOT / "build_parts" / "step8_render.py")
exec(compile(_src[:_src.index("\ntry:\n    main()")], R.__file__, "exec"), R.__dict__)
import step8col as C  # noqa: E402
import step8lib as L  # noqa: E402

R.OUT = ROOT / "docs" / "renders" / "step8.6"
R.COL.update({"column": "#9AA5B1", "tie_ring": "#7F8C8D", "rail": "#34495E", "drill_ring": "#5DADE2", "link_rod": "#222222",
              "top_bracket": "#E67E22", "bottom_bracket": "#E67E22", "stabilizer_ring": "#48C9B0", "roller_carrier": "#1F618D",
              "anchor": "#A569BD", "loadcell_carrier": "#7D3C98", "loadcell_seat": "#6C3483", "top_guide": "#58D68D", "descent_arm": "#CB4335",
              "descent_pad": "#F1948A", "jackscrew": "#566573", "coupling_sleeve": "#AAB7B8", "liftmotor": "#F4D03F", "motor_keepout": "#FADBD8"})
V = App.Vector
O = V(0, 0, 0)
Z = V(0, 0, 1)
PARTS = ("column", "tie_ring", "rail", "drill_ring", "link_rod", "top_bracket", "bottom_bracket", "stabilizer_ring", "roller_carrier", "anchor_block",
         "loadcell_carrier", "loadcell_seat", "top_guide", "descent_arm", "descent_pad", "jackscrew", "coupling_sleeve", "liftmotor", "motor_keepout",
         "foot_gusset")
LOG = []


def at_pose(S, moves, pose):
    out = {}
    for k, sh in S.items():
        c = sh.copy()
        if moves.get(k):
            c.translate(V(0, 0, C.POSE_DZ[pose]))
        out[k] = c
    return out


def cut(ax, S, names, origin, h, v, n, alpha=1.0):
    if not hasattr(ax, "_drawn"):
        ax._drawn = []
    for k in names:
        try:
            R.section(ax, S[k], origin, h, v, n, k, alpha=alpha)
            ax._drawn.append(k)
        except RuntimeError as e:
            if "section empty" in str(e):
                LOG.append("skip (plane misses) %s %s" % (R.VIEW[0], k))
                continue
            raise


def leg(ax, loc="upper left"):
    from matplotlib.patches import Patch
    seen = {}
    for k in getattr(ax, "_drawn", []):
        seen.setdefault(k, R.colour(k))
    ax.legend(handles=[Patch(facecolor=c, edgecolor="k", label=k) for k, c in seen.items()], loc=loc, fontsize=7, framealpha=0.9)


def radial(x):
    a = math.radians(C.COL[x])
    return V(math.cos(a), math.sin(a), 0), V(-math.sin(a), math.cos(a), 0)


def main():
    S, moves = {}, {}
    for pid in PARTS:
        meta = json.loads((L.META_DIR / f"{pid}.json").read_text(encoding="utf-8"))
        for k, sh in R.load(pid).items():
            S[k] = sh
            moves[k] = bool(meta.get("moves"))
    q = L.quinn("start")

    # ---- V1 drill ring at the rails: plan section through the ring mid-plane, start pose
    R.VIEW[0] = "V1"
    zr = (S["drill_ring"].BoundBox.ZMin + S["drill_ring"].BoundBox.ZMax) / 2.0
    fig, ax = plt.subplots(figsize=(10, 10))
    cut(ax, S, ["drill_ring", "column_a", "column_b", "column_c", "rail_upper_a", "rail_upper_b", "rail_upper_c"], V(0, 0, zr), V(1, 0, 0), V(0, 1, 0), Z)
    ax.add_patch(Circle((0, 0), 235.0, fill=False, ls="--", color="r", lw=1.0))
    ax.text(0, -248, "r 235 (ring limit at the rails)", ha="center", fontsize=8, color="r")
    for x in "abc":
        a = math.radians(C.COL[x])
        ax.text(360 * math.cos(a), 360 * math.sin(a), "column %s\n(%.0f deg)" % (x, C.COL[x]), ha="center", fontsize=8)
    ax.text(-380, 370, "plate 12, base r 230, lobes r 262 at 90 / 210 / 330\nrail face s 245; ring edge to rail >= 10 at r 235", fontsize=8)
    ax.set_xlim(-400, 400)
    ax.set_ylim(-400, 400)
    leg(ax, "lower left")
    R.finish(fig, ax, "8.6 drill ring and upper rails, plan section at z_S %.2f (start pose)" % zr, "V1_ring_at_rails_plan.png", "-z (from above)", "+y")

    # ---- V2 stabilizer, bottom bracket and motor keep-out: radial section column a, top_stop pose (keep-out tightest)
    R.VIEW[0] = "V2"
    T = at_pose(S, moves, "top_stop")
    h, n = radial("a")
    fig, ax = plt.subplots(figsize=(9, 11))
    cut(ax, T, ["motor_keepout_a"], O, h, Z, n, alpha=0.5)
    cut(ax, T, ["bottom_bracket_a", "stabilizer_ring", "roller_carrier_a", "liftmotor_a", "coupling_sleeve_a", "column_a", "jackscrew_a",
                "loadcell_seat_a", "anchor_block_a", "anchor_cover_a"], O, h, Z, n)
    bb = T["bottom_bracket_a"].BoundBox
    ko = S["motor_keepout_a"].BoundBox
    gap = T["bottom_bracket_a"].distToShape(S["motor_keepout_a"])[0]
    ax.axhline(ko.ZMin, color="r", lw=0.6, ls=":")
    ax.text(236, ko.ZMin + 3, "keep-out bottom\nz_S %.2f\n(95 below the\nmotor face)" % ko.ZMin, fontsize=7, color="r")
    ax.annotate("torsion-box top to keep-out\n%.2f (g_min 10)" % gap, (205, ko.ZMin - 5), (35, 900), fontsize=8, color="r",
                arrowprops=dict(arrowstyle="->", color="r"))
    ax.text(35, 885, "bottom bracket, stabilizer and roller\ncarrier at top_stop (+130); motor,\nanchor and column fixed", fontsize=7)
    leg(ax, "upper left")
    ax.set_xlim(30, 340)
    ax.set_ylim(870, 1160)
    R.finish(fig, ax, "8.6 stabilizer, bottom bracket a and lift-motor keep-out, radial section column a (150 deg), top_stop",
             "V2_stabilizer_bottom_bracket_keepout.png", "-t (normal to the radial plane of column a)", "+z")

    # ---- V3 top guide and stop: radial section column a, top_stop
    R.VIEW[0] = "V3"
    fig, ax = plt.subplots(figsize=(9, 9))
    cut(ax, T, ["top_guide_a", "jackscrew_a", "column_a", "drill_ring", "top_bracket_a", "tie_ring"], O, h, Z, n)
    zs = q["stop_sleeve_a"]["bbox"][2]
    ax.axhline(zs, color="r", lw=0.6, ls=":")
    ax.annotate("stop face z_S %.2f: the nut body top\nlands here at top_stop (nut: Quinn solid,\nnot drawn); ring top 9.0 below the boss" % zs, (205, zs), (135, 2025), fontsize=7, color="r", arrowprops=dict(arrowstyle="->", color="r"))
    ax.text(135, 1975, "6000-2RS seat D26 x 8 (mid z_S 1929.55)\n2 x M8 radial through the column at t +-15\n(outside this plane)", fontsize=7)
    leg(ax, "lower left")
    ax.set_xlim(130, 340)
    ax.set_ylim(1660, 2120)
    R.finish(fig, ax, "8.6 top guide (M-4) and stop, radial section column a, top_stop pose", "V3_top_guide_stop.png",
             "-t (normal to the radial plane of column a)", "+z")

    # ---- V4 column foot and tie ring: two windows, radial section column c (270 deg)
    R.VIEW[0] = "V4"
    h, n = radial("c")
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(14, 7))
    cut(a1, S, ["column_c", "tie_ring"], O, h, Z, n)
    a1.set_xlim(150, 420)
    a1.set_ylim(1990, 2140)
    a1.set_title("column top and tie-ring box (r 200 to 326, 50 tall)", fontsize=8)
    a1.set_aspect("equal")
    a1.grid(True, lw=0.3, alpha=0.5)
    gus = [k for k in S if k.startswith("foot_gusset") and k.endswith("_c")]
    cut(a2, S, ["column_c"] + gus, O, h, Z, n)
    a2.set_xlim(150, 430)
    a2.set_ylim(60, 220)
    a2.set_title("column foot: plate 210 x 210 x 10, 8 x M8 into the member slots", fontsize=8)
    a2.text(160, 200, "printed foot gussets at |t| 30 to 80:\noutside this plane (t = 0)\nweld: plate to tube a4 all round", fontsize=7)
    leg(a1, "upper right")
    leg(a2, "upper right")
    R.finish(fig, a2, "8.6 column c foot and tie ring, radial section (270 deg)", "V4_column_foot_tie_ring.png",
             "-t (normal to the radial plane of column c)", "+z")

    # ---- V5 descent arm and pad: plan section through the arm mid-plane (start pose) and elevation along the arm, column a
    R.VIEW[0] = "V5"
    za = (S["descent_arm_a"].BoundBox.ZMin + 10.0)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(14, 7))
    xs = ["descent_arm_a", "column_a", "loadcell_carrier_a", "anchor_block_a", "jackscrew_a", "rail_lower_a", "rail_upper_a"]
    cut(a1, S, xs, V(0, 0, za), V(1, 0, 0), V(0, 1, 0), Z)
    bx = S["descent_arm_a"].BoundBox
    bx.add(S["column_a"].common(S["descent_arm_a"].BoundBox.isValid() and __import__("Part").makeBox(800, 800, 30, V(-400, -400, za - 15))).BoundBox)
    cx, cy = (bx.XMin + bx.XMax) / 2.0, (bx.YMin + bx.YMax) / 2.0
    hw = max(bx.XLength, bx.YLength) / 2.0 + 20.0
    a1.set_xlim(cx - hw, cx + hw)
    a1.set_ylim(cy - hw, cy + hw)
    leg(a1, "upper right")
    a1.set_aspect("equal")
    a1.grid(True, lw=0.3, alpha=0.5)
    a1.set_title("plan at z_S %.2f, view -z, up +y (column a at 150 deg)" % za, fontsize=8)
    sa = C.SIDE_ARM["a"]
    wx, wy = C.to_world("a", 0.0, sa * 90.96)
    th = math.radians(C.COL["a"])
    hh = V(math.cos(th), math.sin(th), 0)
    nn = V(-math.sin(th), math.cos(th), 0)
    org = V(wx, wy, 0)
    R.VIEW[0] = "V5b"
    cut(a2, at_pose(S, moves, "top_stop"), ["descent_arm_a", "descent_pad_a", "drill_ring", "link_rod_90", "link_rod_210", "link_rod_330"], org, hh, Z, nn)
    a2.set_xlim(150, 330)
    a2.set_ylim(1100, 1270)
    a2.text(200, 1250, "pad top z_S %.2f (descent stop face); ring at top_stop above" % S["descent_pad_a"].BoundBox.ZMax, fontsize=7)
    a2.text(255, 1100 + 6, "2 x M8 x 150 through the column (s 280 / 300)", fontsize=7)
    leg(a2, "center right")
    a2.set_title("elevation on the arm centreline t %.2f (column a frame), top_stop pose" % (sa * 90.96), fontsize=8)
    R.finish(fig, a2, "8.6 descent arm a (M-5) and pad", "V5_descent_arm_pad.png", "left: -z; right: -t (normal to the arm plane)", "left: +y; right: +z")

    # ---- V6 lift stack axial section, column a, start pose
    R.VIEW[0] = "V6"
    h, n = radial("a")
    fig, ax = plt.subplots(figsize=(8, 16))
    cut(ax, S, ["motor_keepout_a"], O, h, Z, n, alpha=0.4)
    cut(ax, S, ["liftmotor_a", "coupling_sleeve_a", "anchor_block_a", "anchor_cover_a", "jackscrew_a", "top_guide_a", "column_a", "drill_ring",
                "top_bracket_a", "bottom_bracket_a", "stabilizer_ring", "tie_ring"], O, h, Z, n)
    for lab, z in (("motor face", 1087.99), ("anchor pair", 1138.99), ("guide bearing", 1929.55), ("screw end", 1112.99)):
        ax.text(150, z, "%s z_S %.2f" % (lab, z), fontsize=7, ha="right")
    leg(ax, "center left")
    ax.set_xlim(60, 340)
    ax.set_ylim(940, 2120)
    R.finish(fig, ax, "8.6 lift stack, radial section through the screw axis, column a, start pose", "V6_lift_stack_axial.png",
             "-t (normal to the radial plane of column a)", "+z")
    for l_ in LOG:
        print(l_)
    print("RENDER_OK", flush=True)


try:
    main()
except BaseException:
    import traceback
    traceback.print_exc()
    print("RENDER_FAIL", flush=True)
    os._exit(1)
