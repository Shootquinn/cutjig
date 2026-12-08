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
              "descent_pad": "#F1948A", "jackscrew": "#566573", "coupling_sleeve": "#AAB7B8", "liftmotor": "#F4D03F", "motor_keepout": "#FADBD8",
              "head_": "#111111", "nut_": "#555555", "lift_nut": "#B9770E", "Q carriage": "#2E4053", "Q stab_carriage": "#2E4053",
              "Q home_switch": "#D35400", "Q camera": "#7B241C"})
V = App.Vector
O = V(0, 0, 0)
Z = V(0, 0, 1)
PARTS = ("column", "tie_ring", "rail", "drill_ring", "link_rod", "top_bracket", "bottom_bracket", "stabilizer_ring", "roller_carrier", "anchor_block",
         "loadcell_carrier", "loadcell_seat", "top_guide", "descent_arm", "descent_pad", "jackscrew", "coupling_sleeve", "liftmotor", "motor_keepout",
         "foot_gusset", "fastener_heads", "fastener_heads_mov")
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
    Q = quinn_shapes({"carriage_a", "stab_carriage_a", "home_switch_a", "camera", "carriage_c"})
    for k, sh in Q.items():
        S[k] = sh
        moves[k] = "carriage" in k
    p = L.params()
    for ps in ("start", "top_stop"):
        S["lift_nut_a@" + ps] = RG.build_nut(p, "a", C.POSE_DZ[ps])
        moves["lift_nut_a@" + ps] = False
    q = L.quinn("start")
    T = at_pose(S, moves, "top_stop")

    # ---- V1 drill ring at the rails: plan section through the ring mid-plane, start pose
    R.VIEW[0] = "V1"
    zr = (S["drill_ring"].BoundBox.ZMin + S["drill_ring"].BoundBox.ZMax) / 2.0
    fig, ax = plt.subplots(figsize=(10, 10))
    cut(ax, S, ["drill_ring", "column_a", "column_b", "column_c", "rail_upper_a", "rail_upper_b", "rail_upper_c"], V(0, 0, zr), V(1, 0, 0), V(0, 1, 0), Z)
    ax.add_patch(Circle((0, 0), 235.0, fill=False, ls="--", color="r", lw=1.0))
    ax.text(0, -250, "r 235: ring limit at the rails", ha="center", fontsize=FS, color="r")
    for x in "abc":
        a = math.radians(C.COL[x])
        ax.text(360 * math.cos(a), 360 * math.sin(a), "column %s" % x, ha="center", fontsize=FS)
    ax.set_xlim(-400, 400)
    ax.set_ylim(-400, 400)
    leg(ax, "lower left")
    fin(fig, ax, "V1 drill ring and upper rails, plan at z_S %.2f (start)" % zr, "V1_ring_at_rails_plan.png", "-z (from above)", "+y",
        "x (mm)", "y (mm)")

    # ---- V2 bottom bracket with its mates (one HGH15CA, lower rail, stabilizer) and the motor keep-out: radial section column a, top_stop
    R.VIEW[0] = "V2"
    h, n = radial("a")
    fig, ax = plt.subplots(figsize=(9, 11))
    cut(ax, T, ["motor_keepout_a"], O, h, Z, n, alpha=0.5)
    cut(ax, T, ["bottom_bracket_a", "Q stab_carriage_a", "rail_lower_a", "stabilizer_ring", "roller_carrier_a", "liftmotor_a", "coupling_sleeve_a",
                "column_a", "jackscrew_a", "anchor_block_a"], O, h, Z, n)
    ko = S["motor_keepout_a"].BoundBox
    gap = T["bottom_bracket_a"].distToShape(S["motor_keepout_a"])[0]
    ax.axhline(ko.ZMin, color="r", lw=0.8, ls=":")
    ax.annotate("bracket to keep-out %.2f" % gap, (205, ko.ZMin - 5), (40, 905), fontsize=FS, color="r", arrowprops=dict(arrowstyle="->", color="r"))
    leg(ax, "upper left")
    ax.set_xlim(30, 340)
    ax.set_ylim(700, 1160)
    fin(fig, ax, "V2 bottom bracket a on its carriage and the stabilizer, radial section, top_stop", "V2_stabilizer_bottom_bracket_keepout.png",
        "-t (normal to the radial plane of column a)", "+z", "s, radial from the jig axis (mm)", "z_S (mm)")

    # ---- V3 stop set: top guide, declared Dold nut, ring, top bracket on its carriage and rail; radial section column a, top_stop
    R.VIEW[0] = "V3"
    fig, ax = plt.subplots(figsize=(9, 10))
    cut(ax, T, ["top_guide_a", "lift_nut_a@top_stop", "jackscrew_a", "column_a", "drill_ring", "top_bracket_a", "Q carriage_a", "rail_upper_a",
                "tie_ring"], O, h, Z, n)
    zs = S["top_guide_a"].BoundBox.ZMin
    nz = S["lift_nut_a@top_stop"].BoundBox.ZMax
    rz = T["drill_ring"].BoundBox.ZMax
    ax.axhline(zs, color="r", lw=0.8, ls=":")
    ax.annotate("nut lands on the boss: z_S %.2f" % zs, (205, zs), (240, zs + 40), fontsize=FS, color="r", arrowprops=dict(arrowstyle="->", color="r"))
    ax.annotate("ring to boss %.2f" % (zs - rz), (175, rz), (140, rz - 45), fontsize=FS, color="b", arrowprops=dict(arrowstyle="->", color="b"))
    leg(ax, "lower right")
    ax.set_xlim(130, 340)
    ax.set_ylim(1640, 2090)
    fin(fig, ax, "V3 stop set at top_stop: Dold EBFM14x3 nut, boss, ring; radial section column a (nut top z_S %.2f)" % nz, "V3_top_guide_stop.png",
        "-t (normal to the radial plane of column a)", "+z", "s, radial from the jig axis (mm)", "z_S (mm)")

    # ---- V4 column top: cap plate and flat tie ring; section at t +18 through two tie bolts, column c
    R.VIEW[0] = "V4"
    h, n = radial("c")
    fig, ax = plt.subplots(figsize=(10, 6))
    cut(ax, S, ["column_c", "tie_ring", "head_tie_c_1", "head_tie_c_3"], n * 18.0, h, Z, n)
    ax.text(205, 2085, "flat ring 12 on a 12 cap plate, 4 x M8 per column", fontsize=FS)
    leg(ax, "lower left")
    ax.set_xlim(190, 340)
    ax.set_ylim(2010, 2100)
    fin(fig, ax, "V4 column c top: flat tie ring bolted to the cap plate, section at t +18", "V4_column_top_tie_ring.png",
        "-t (normal to the radial plane of column c)", "+z", "s, radial from the jig axis (mm)", "z_S (mm)")

    # ---- V4b foot gusset inner chamfer: section normal to s at s 340, column c
    R.VIEW[0] = "V4b"
    fig, ax = plt.subplots(figsize=(10, 6))
    gus = [k for k in S if k.startswith("foot_gusset") and k.endswith("_c")]
    cut(ax, S, ["column_c"] + gus, h * 340.0, n, Z, h)
    ax.text(-85, 190, "6 x 45 chamfer on each gusset's inner corner\nclears the a4 foot weld (leg 5.66)", fontsize=FS)
    leg(ax, "upper right")
    ax.set_xlim(-100, 100)
    ax.set_ylim(70, 210)
    fin(fig, ax, "V4b column c foot gussets, section normal to s at s 340", "V4b_foot_gusset_chamfer.png", "-s (towards the jig axis)", "+z",
        "t, tangential (mm)", "z_S (mm)")

    # ---- V5 descent arm, plan in the column a frame at the arm mid-height (start)
    R.VIEW[0] = "V5"
    za = S["descent_arm_a"].BoundBox.ZMin + (L.G(p, "descent.arm_z") + 81.05 - S["descent_arm_a"].BoundBox.ZMin) + 10.0
    u, tv = radial("a")
    fig, ax = plt.subplots(figsize=(10, 10))
    cut(ax, S, ["descent_arm_a", "column_a", "jackscrew_a", "rail_lower_a", "head_cleat_a_0", "nut_cleat_a_0"], V(0, 0, za), u, tv, Z)
    sa = C.SIDE_ARM["a"]
    ax.text(178, sa * 125, "post and pad", fontsize=FS)
    ax.text(268, sa * 55, "cleat plate 12\nbolted to the column", fontsize=FS)
    ax.text(262, -sa * 40, "column", fontsize=FS)
    ax.set_xlim(140, 340)
    ax.set_ylim(-100, 100) if sa > 0 else ax.set_ylim(-140, 60)
    ax.set_ylim(min(-60, sa * 140), max(60, sa * 140))
    leg(ax, "lower left")
    fin(fig, ax, "V5 descent arm a, plan at z_S %.1f (column a frame)" % za, "V5_descent_arm_plan.png", "-z (from above)", "+t of column a",
        "s, radial from the jig axis (mm)", "t, tangential (mm)")

    # ---- V5b cleat plate and bolts: section normal to t through the plate (|t| 36), column a
    R.VIEW[0] = "V5b"
    fig, ax = plt.subplots(figsize=(8, 8))
    cut(ax, S, ["descent_arm_a", "column_a", "head_cleat_a_0", "head_cleat_a_1"], tv * (sa * 36.0), u, Z, tv)
    ax.text(262, 1180, "2 x M8 at s 290, z_S 1100.5 / 1150.5", fontsize=FS)
    leg(ax, "lower left")
    ax.set_xlim(160, 340)
    ax.set_ylim(1060, 1200)
    fin(fig, ax, "V5b cleat plate 12 x 40 x 80 on column a, section at |t| 36", "V5b_cleat_plate.png", "+-t (normal to the plate)", "+z",
        "s, radial from the jig axis (mm)", "z_S (mm)")

    # ---- V6 lift stack axial section with the declared nut, column a, start
    R.VIEW[0] = "V6"
    h, n = radial("a")
    fig, ax = plt.subplots(figsize=(8, 16))
    cut(ax, S, ["motor_keepout_a"], O, h, Z, n, alpha=0.4)
    cut(ax, S, ["liftmotor_a", "coupling_sleeve_a", "anchor_block_a", "anchor_cover_a", "jackscrew_a", "lift_nut_a@start", "top_guide_a", "column_a",
                "drill_ring", "top_bracket_a", "Q carriage_a", "bottom_bracket_a", "Q stab_carriage_a", "stabilizer_ring", "tie_ring"], O, h, Z, n)
    leg(ax, "center left")
    ax.set_xlim(60, 340)
    ax.set_ylim(940, 2100)
    fin(fig, ax, "V6 lift stack through the screw axis, column a, start", "V6_lift_stack_axial.png", "-t (normal to the radial plane of column a)",
        "+z", "s, radial from the jig axis (mm)", "z_S (mm)")

    # ---- V7 rail - carriage - top bracket - ring joint: plan at the carriage mid-height, column a frame, start
    R.VIEW[0] = "V7"
    zc = (q["carriage_a"]["bbox"][2] + q["carriage_a"]["bbox"][5]) / 2.0 + 13.0
    fig, ax = plt.subplots(figsize=(10, 8))
    cut(ax, S, ["column_a", "rail_upper_a", "Q carriage_a", "top_bracket_a", "jackscrew_a"] + ["head_topbracket_a_%d" % j for j in range(4)],
        V(0, 0, zc), u, tv, Z)
    ax.text(150, 62, "column - rail - carriage - bracket flange (DIN 7984 heads on the washer plate)", fontsize=FS)
    leg(ax, "lower left")
    ax.set_xlim(140, 340)
    ax.set_ylim(-80, 80)
    fin(fig, ax, "V7 upper rail joint, plan at z_S %.2f (top bolt row), column a frame" % zc, "V7_rail_carriage_bracket_plan.png", "-z (from above)",
        "+t of column a", "s, radial from the jig axis (mm)", "t, tangential (mm)")

    # ---- V7b same joint in the radial section: bracket up to the ring
    R.VIEW[0] = "V7b"
    fig, ax = plt.subplots(figsize=(9, 9))
    cut(ax, S, ["column_a", "rail_upper_a", "Q carriage_a", "top_bracket_a", "drill_ring", "jackscrew_a", "lift_nut_a@start"], n * 47.35, h, Z, n)
    leg(ax, "lower left")
    ax.set_xlim(150, 340)
    ax.set_ylim(1640, 1790)
    fin(fig, ax, "V7b top bracket from the carriage to the ring, radial section at t +47.35 (foot bolts), start", "V7b_bracket_to_ring_section.png",
        "-t", "+z", "s, radial from the jig axis (mm)", "z_S (mm)")

    # ---- V8 stabilizer plan at its mid-plane, start
    R.VIEW[0] = "V8"
    zst = (S["stabilizer_ring"].BoundBox.ZMin + S["stabilizer_ring"].BoundBox.ZMax) / 2.0
    fig, ax = plt.subplots(figsize=(10, 10))
    cut(ax, S, ["stabilizer_ring", "link_rod_90", "link_rod_210", "link_rod_330", "column_a", "column_b", "column_c", "rail_lower_a",
                "rail_lower_b", "rail_lower_c"], V(0, 0, zst), V(1, 0, 0), V(0, 1, 0), Z)
    cut(ax, S, ["roller_carrier_a", "roller_carrier_b", "roller_carrier_c"], V(0, 0, S["roller_carrier_a"].BoundBox.ZMin + 5.0), V(1, 0, 0), V(0, 1, 0), Z, alpha=0.7)
    ax.text(-380, 370, "stabilizer ring OD 330, links r 150, roller carriers on top (drawn at their mid-plane)", fontsize=FS)
    leg(ax, "lower left")
    ax.set_xlim(-400, 400)
    ax.set_ylim(-400, 400)
    fin(fig, ax, "V8 stabilizer ring, plan at z_S %.2f (start)" % zst, "V8_stabilizer_plan.png", "-z (from above)", "+y", "x (mm)", "y (mm)")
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
