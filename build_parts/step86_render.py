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
R.COL.update({"column": "#9AA5B1", "tie_ring": "#7F8C8D", "rail": "#34495E", "drill_ring": "#5DADE2", "link_pipe": "#222222", "link_socket": "#E67E22", "tower": "#58D68D", "tie_seg": "#7F8C8D", "foot_saddle": "#E67E22", "t_": "#9AA5B1", "rail_": "#34495E",
              "top_bracket": "#E67E22", "bottom_bracket": "#E67E22", "stabilizer_ring": "#48C9B0", "roller_carrier": "#1F618D",
              "anchor": "#A569BD", "loadcell_carrier": "#7D3C98", "loadcell_seat": "#6C3483", "top_guide": "#58D68D", "descent_arm": "#CB4335", "cleat_block": "#8E44AD",
              "descent_pad": "#F1948A", "jackscrew": "#566573", "coupling_sleeve": "#AAB7B8", "liftmotor": "#F4D03F", "motor_keepout": "#FADBD8",
              "head_": "#111111", "nut_": "#555555", "lift_nut": "#B9770E", "Q carriage": "#2E4053", "Q stab_carriage": "#2E4053",
              "Q home_switch": "#D35400", "Q camera": "#7B241C"})
V = App.Vector
O = V(0, 0, 0)
Z = V(0, 0, 1)
PARTS = ("t_crossbar", "t_stem", "foot_saddle", "t_joint", "column", "rail", "tower", "tie_segment", "link_pipe", "link_socket", "drill_ring",
         "top_bracket", "bottom_bracket", "stabilizer_ring", "roller_carrier", "anchor_block", "loadcell_carrier", "loadcell_seat", "top_guide",
         "descent_arm", "cleat_block", "descent_pad", "jackscrew", "liftmotor", "motor_keepout", "stand_receiver", "collet", "holder", "washer", "wingnut",
         "fastener_heads", "fastener_heads_mov")
LOG = []


import importlib.util  # noqa: E402
import Import  # noqa: E402
_spec = importlib.util.spec_from_file_location("ring_render", str(ROOT / "build_parts" / "ring.py"))
RG = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(RG)
FS = 11                                          # label font (Sean: fewer, larger labels; one idea per panel)


def fin(fig, ax, title, fname, view, up, hl, vl):
    """R.finish plus the axis labels on every panel (O9)."""
    ax.set_xlabel(hl, fontsize=FS)
    ax.set_ylabel(vl, fontsize=FS)
    R.finish(fig, ax, title, fname, view, up)


def quinn_shapes(names):
    doc = App.newDocument("q86")
    Import.insert(str(ROOT / "research" / "quinn" / "sketch3d" / "out" / "jig3d_start.step"), doc.Name)
    out = {}
    for o in doc.Objects:
        lab = o.Label.split("|")[0]
        if o.TypeId == "Part::Feature" and o.Shape.Solids and lab in names:
            out["Q " + lab] = o.Shape.copy()
    return out


PARK_DZ = L.park_dz(L.params())          # Design Note 63 (h): the upper stack rides 5.16 above Quinn's park and top_stop poses


def at_pose(S, moves, pose):
    out = {}
    for k, sh in S.items():
        c = sh.copy()
        if moves.get(k):
            c.translate(V(0, 0, C.POSE_DZ[pose] + (PARK_DZ if pose in ("park", "top_stop") else 0.0)))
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


R_COL = 311.0


def main():
    S, moves = {}, {}
    for pid in PARTS:
        meta = json.loads((L.META_DIR / f"{pid}.json").read_text(encoding="utf-8"))
        for k, sh in R.load(pid).items():
            S[k] = sh
            moves[k] = bool(meta.get("moves"))
    Q = quinn_shapes({"carriage_a", "stab_carriage_a", "home_switch_a", "camera", "carriage_c"})
    for k, sh in Q.items():
        S[k] = sh
        moves[k] = "carriage" in k
    p = L.params()
    for ps in ("start", "top_stop"):
        S["lift_nut_a@" + ps] = RG.build_nut(p, "a", C.POSE_DZ[ps] + (PARK_DZ if ps == "top_stop" else 0.0))
        moves["lift_nut_a@" + ps] = False
    q = L.quinn("start")
    T = at_pose(S, moves, "top_stop")

    ids = lambda pre: [k for k in S if k.startswith(pre)]
    # ---- R1 T frame and the three column feet: plan section 4 above the bar top
    R.VIEW[0] = "R1"
    fig, ax = plt.subplots(figsize=(11, 10))
    cut(ax, S, ["t_crossbar", "t_stem"] + ids("t_joint"), V(0, 0, 60.0), V(1, 0, 0), V(0, 1, 0), Z, alpha=0.6)
    cut(ax, S, ids("foot_saddle") + ids("column_") + ["stand_receiver"], V(0, 0, 150.0), V(1, 0, 0), V(0, 1, 0), Z)
    for x in "abc":
        a_ = math.radians(C.COL[x])
        ax.text(R_COL * math.cos(a_) * 1.28, R_COL * math.sin(a_) * 1.28, "column %s" % x, ha="center", fontsize=FS)
    ax.set_xlim(-520, 520)
    ax.set_ylim(-540, 260)
    leg(ax, "lower right")
    fin(fig, ax, "R1 T frame (bars and joint cut at z_S 60) and foot saddles with columns (cut at z_S 150)", "R1_t_frame_plan.png",
        "-z (from above)", "+y", "x (mm)", "y (mm)")
    # ---- R1b column foot: radial section of column c through the stem
    R.VIEW[0] = "R1b"
    h, n = radial("c")
    fig, ax = plt.subplots(figsize=(9, 6))
    cut(ax, S, ["foot_saddle_c", "column_c", "t_stem"], O, h, Z, n)
    ax.text(30, 215, "socket 120 tall, wall 12; bar rib 12 x 50 taper to u 135; 12 x M6 on the stem slots", fontsize=FS)
    ax.set_xlim(-60, 420)
    ax.set_ylim(0, 260)
    leg(ax, "upper right")
    fin(fig, ax, "R1b column c foot: printed saddle on the stem, radial section", "R1b_column_foot_section.png", "-t (normal to the radial plane of column c)", "+z",
        "s, radial from the jig axis (mm)", "z_S (mm)")
    # ---- R2 rail - carriage - bracket - ring stack at column a: plan, then radial sections at start and capture_end
    R.VIEW[0] = "R2"
    h, n = radial("a")
    u, tv = h, n
    zc = (q["carriage_a"]["bbox"][2] + q["carriage_a"]["bbox"][5]) / 2.0 + 13.0
    fig, ax = plt.subplots(figsize=(10, 8))
    cut(ax, S, ["column_a", "rail_lift_a", "Q carriage_a", "top_bracket_a", "jackscrew_a"] + ["head_topbracket_a_%d" % j for j in range(4)], V(0, 0, zc), u, tv, Z)
    ax.set_xlim(140, 360)
    ax.set_ylim(-80, 80)
    leg(ax, "lower left")
    fin(fig, ax, "R2 rail, carriage and top bracket, plan at z_S %.2f (start), column a frame" % zc, "R2_rail_carriage_bracket_plan.png", "-z (from above)",
        "+t of column a", "s, radial from the jig axis (mm)", "t, tangential (mm)")
    for pose, fn in (("start", "R2b_stack_start.png"), ("capture_end", "R2c_stack_capture_end.png")):
        R.VIEW[0] = "R2" + pose
        Tp = at_pose(S, moves, pose)
        fig, ax = plt.subplots(figsize=(9, 11))
        lo, hi = (1560, 1800) if pose == "start" else (940, 1180)
        cut(ax, Tp, ["column_a", "rail_lift_a", "Q carriage_a", "top_bracket_a", "drill_ring"] + (["Q carriage_a"] if False else []), n * -15.0, h, Z, n)
        ax.set_xlim(150, 360)
        ax.set_ylim(lo, hi)
        leg(ax, "lower left")
        fin(fig, ax, "R2 rail - carriage - top bracket - ring at %s, radial section at t -15 (rail line), column a" % pose, fn, "-t", "+z",
            "s, radial from the jig axis (mm)", "z_S (mm)")
    R.VIEW[0] = "R2d"
    fig, ax = plt.subplots(figsize=(9, 9))
    cut(ax, S, ["column_a", "top_bracket_a", "drill_ring", "jackscrew_a", "lift_nut_a@start", "tower_a"], n * 47.35, h, Z, n)
    ax.set_xlim(150, 360)
    ax.set_ylim(1640, 1790)
    leg(ax, "lower left")
    fin(fig, ax, "R2d top bracket bar from the flange to the ring, radial section at t +47.35 (foot inserts), start", "R2d_bracket_to_ring_section.png", "-t", "+z",
        "s, radial from the jig axis (mm)", "z_S (mm)")
    # ---- R3 tie ring and tower at top_stop: radial section column a; plan of the nine arcs
    R.VIEW[0] = "R2e"
    Tl = at_pose(S, moves, "load")
    zl = Tl["bottom_bracket_c"].BoundBox.ZMin + 4.0
    fig, ax = plt.subplots(figsize=(10, 9))
    cut(ax, Tl, ["column_c", "rail_lift_c", "rail_stab_c", "descent_arm_c", "descent_pad_c", "bottom_bracket_c"], V(0, 0, zl), V(1, 0, 0), V(0, 1, 0), Z)
    ax.set_xlim(-40, 170)
    ax.set_ylim(-350, -110)
    ax.text(66, -135, "bracket arm |t| 31.15 to 59.15; descent post (above this plane) from |t| 69.7: gap 10.55 in t, g_min 10", fontsize=9, wrap=True)
    leg(ax, "lower right")
    fin(fig, ax, "R2e column c at load, plan at z_S %.2f: descent arm (to s 330), bottom-bracket arm (28 wide), post and rails" % zl, "R2e_descent_arm_bracket_plan.png", "-z (from above)", "+y",
        "x (mm)", "y (mm)")
    R.VIEW[0] = "R3"
    T = at_pose(S, moves, "top_stop")
    fig, ax = plt.subplots(figsize=(9, 10))
    cut(ax, T, ["tower_a", "column_a", "top_guide_a", "drill_ring", "jackscrew_a", "lift_nut_a@top_stop", "rail_lift_a", "top_bracket_a", "Q carriage_a"] + ids("tie_seg_"), O, h, Z, n)
    zs = S["top_guide_a"].BoundBox.ZMin
    ax.axhline(zs, color="r", lw=0.8, ls=":")
    ax.annotate("stop face z_S %.2f" % zs, (210, zs), (250, zs + 50), fontsize=FS, color="r", arrowprops=dict(arrowstyle="->", color="r"))
    ax.set_xlim(130, 370)
    ax.set_ylim(1560, 1990)
    leg(ax, "lower right")
    fin(fig, ax, "R3 tower, tie arc and stop set at top_stop, radial section column a", "R3_tower_stop_section.png", "-t (normal to the radial plane of column a)", "+z",
        "s, radial from the jig axis (mm)", "z_S (mm)")
    R.VIEW[0] = "R3b"
    fig, ax = plt.subplots(figsize=(10, 10))
    cut(ax, S, ids("tie_seg_") + ["tower_a", "tower_b", "tower_c", "column_a", "column_b", "column_c", "drill_ring"], V(0, 0, 1615.0), V(1, 0, 0), V(0, 1, 0), Z)
    ax.set_xlim(-400, 400)
    ax.set_ylim(-400, 400)
    leg(ax, "lower left")
    fin(fig, ax, "R3b nine tie arcs r 290 to 347 between the towers, plan at z_S 1615", "R3b_tie_arcs_plan.png", "-z (from above)", "+y", "x (mm)", "y (mm)")
    # ---- R4 PVC links and sockets: vertical section through link 90 (plane x = 0), then plan at the pipes
    R.VIEW[0] = "R4"
    fig, ax = plt.subplots(figsize=(9, 11))
    cut(ax, S, ids("link_pipe_90") + ["link_socket_90_top", "link_socket_90_bot", "drill_ring", "stabilizer_ring", "head_linksocket_90_top_0", "head_linksocket_90_bot_0"],
        V(20, 0, 0), V(0, 1, 0), Z, V(1, 0, 0))
    ax.set_xlim(90, 210)
    ax.set_ylim(980, 1770)
    leg(ax, "center right")
    fin(fig, ax, "R4 PVC link 90: two 3/4 in pipes in printed sockets, section at x +20 (one pipe axis)", "R4_pvc_link_section.png", "-x (normal to the plane x = 20)", "+z",
        "y (mm)", "z_S (mm)")
    R.VIEW[0] = "R4b"
    fig, ax = plt.subplots(figsize=(9, 9))
    cut(ax, S, ids("link_pipe_90") + ["link_socket_90_top", "drill_ring"], V(0, 0, 1720.0), V(1, 0, 0), V(0, 1, 0), Z)
    cut(ax, S, ["link_socket_90_bot", "stabilizer_ring"] + ids("link_pipe_90"), V(0, 0, 1030.0), V(1, 0, 0), V(0, 1, 0), Z, alpha=0.5)
    ax.set_xlim(-80, 80)
    ax.set_ylim(100, 200)
    leg(ax, "lower left")
    fin(fig, ax, "R4b link 90 sockets: 2 x D26.97 bores, 4 x M5, plan at z_S 1720 (top) over z_S 1030 (bottom, faint)", "R4b_link_socket_plan.png", "-z (from above)", "+y",
        "x (mm)", "y (mm)")
    # ---- R5 collet stack at L 112: axial section, x-z plane
    R.VIEW[0] = "R5"
    fig, ax = plt.subplots(figsize=(9, 10))
    cut(ax, S, ["stand_receiver", "collet_090p0", "holder", "washer", "wingnut"], V(0, 0.7, 0), V(1, 0, 0), Z, V(0, 1, 0))
    ax.set_xlim(-110, 110)
    ax.set_ylim(70, 320)
    leg(ax, "lower right")
    fin(fig, ax, "R5 collet stack L 112 (d 90) in the receiver, axial section y = 0", "R5_collet_stack_L112.png", "-y (normal to the x-z plane)", "+z", "x (mm)", "z_S (mm)")
    # ---- R6 drill ring and stabilizer ring forms: plan sections
    R.VIEW[0] = "R6"
    zr = (S["drill_ring"].BoundBox.ZMin + S["drill_ring"].BoundBox.ZMax) / 2.0
    fig, ax = plt.subplots(figsize=(10, 10))
    cut(ax, S, ["drill_ring", "column_a", "column_b", "column_c", "rail_lift_a", "rail_lift_b", "rail_lift_c"], V(0, 0, zr), V(1, 0, 0), V(0, 1, 0), Z)
    ax.add_patch(Circle((0, 0), 235.0, fill=False, ls="--", color="r", lw=1.0))
    ax.set_xlim(-400, 400)
    ax.set_ylim(-400, 400)
    leg(ax, "lower left")
    fin(fig, ax, "R6 drill ring, plan at z_S %.2f (start); dashed r 235" % zr, "R6_drill_ring_plan.png", "-z (from above)", "+y", "x (mm)", "y (mm)")
    R.VIEW[0] = "R6b"
    zst = (S["stabilizer_ring"].BoundBox.ZMin + S["stabilizer_ring"].BoundBox.ZMax) / 2.0
    fig, ax = plt.subplots(figsize=(10, 10))
    cut(ax, S, ["stabilizer_ring", "column_a", "column_b", "column_c", "rail_stab_a", "rail_stab_b", "rail_stab_c", "bottom_bracket_a", "bottom_bracket_b", "bottom_bracket_c"] + ids("link_socket_") , V(0, 0, zst + 6.0), V(1, 0, 0), V(0, 1, 0), Z)
    cut(ax, S, ["roller_carrier_a", "roller_carrier_b", "roller_carrier_c"], V(0, 0, S["roller_carrier_a"].BoundBox.ZMin + 5.0), V(1, 0, 0), V(0, 1, 0), Z, alpha=0.7)
    cut(ax, S, ["bottom_bracket_a", "bottom_bracket_b", "bottom_bracket_c"], V(0, 0, S["stabilizer_ring"].BoundBox.ZMax + 5.0), V(1, 0, 0), V(0, 1, 0), Z, alpha=0.8)
    ax.set_xlim(-400, 400)
    ax.set_ylim(-400, 400)
    leg(ax, "lower left")
    fin(fig, ax, "R6b stabilizer ring, plan at z_S %.2f (start); bottom-bracket arms cut 5 above the ring top (holes on the ARM_SIDE table: a -t, b and c +t)" % (zst + 6.0), "R6b_stabilizer_plan.png", "-z (from above)", "+y", "x (mm)", "y (mm)")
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
