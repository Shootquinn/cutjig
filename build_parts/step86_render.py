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

R.OUT = pathlib.Path(os.environ["STEP86_OUT"]) if os.environ.get("STEP86_OUT") else ROOT / "docs" / "renders" / "step8.6"      # STEP86_OUT: render into another folder, copy only the PNGs that changed
R.COL.update({"column": "#9AA5B1", "tie_ring": "#7F8C8D", "rail": "#34495E", "drill_ring": "#5DADE2", "link_pipe": "#222222", "link_socket": "#E67E22", "tower": "#58D68D", "tie_seg": "#7F8C8D", "foot_saddle": "#E67E22", "t_": "#9AA5B1", "rail_": "#34495E",
              "top_bracket": "#E67E22", "bottom_bracket": "#E67E22", "stabilizer_ring": "#48C9B0", "roller_carrier": "#1F618D",
              "anchor": "#A569BD", "loadcell_carrier": "#7D3C98", "loadcell_seat": "#6C3483", "top_guide": "#D4AC0D", "descent_arm": "#CB4335", "descent_post": "#E74C3C", "cleat_block": "#8E44AD",
              "descent_pad": "#F1948A", "jackscrew": "#566573", "coupling_sleeve": "#AAB7B8", "liftmotor": "#F4D03F", "motor_keepout": "#FADBD8",
              "head_": "#111111", "nut_": "#555555", "lift_nut": "#B9770E", "Q carriage": "#2E4053", "Q stab_carriage": "#2E4053",
              "hgh": "#2E4053", "bolt_cleat": "#17202A", "Q home_switch": "#D35400", "Q camera": "#7B241C"})
V = App.Vector
O = V(0, 0, 0)
Z = V(0, 0, 1)
PARTS = ("t_crossbar", "t_stem", "foot_saddle", "t_joint", "column", "rail", "tower", "tie_segment", "link_pipe", "link_socket", "drill_ring",
         "top_bracket", "bottom_bracket", "stabilizer_ring", "roller_carrier", "anchor_block", "loadcell_carrier", "loadcell_seat", "top_guide",
         "descent_arm", "descent_post", "cleat_block", "descent_pad", "jackscrew", "liftmotor", "motor_keepout", "stand_receiver", "collet", "holder", "washer", "wingnut",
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
HGH_H, HGH_H1, HGH_W, HGH_L = 28.0, 4.3, 34.0, 61.4      # HIWIN HGH15CA block envelope: height over the rail base, rail-top gap, width, length (DECLARED catalogue)
RAIL_CUT_T = 4.2                                         # plane offset from a rail axis: clears the D7.5 counterbore rows so the rail section stays whole


def hgh_block(x, rail_t, zc):
    """Built HGH15CA block envelope in the world frame: s from the rail base R_COL - 30 less the block height, t centred on the rail, z centred on zc."""
    s1 = R_COL - 30.0 - HGH_H1
    return C.place(C.box(s1 - (HGH_H - HGH_H1), s1, rail_t - HGH_W / 2.0, rail_t + HGH_W / 2.0, zc - HGH_L / 2.0, zc + HGH_L / 2.0), x)


def ghost(ax, sh, origin, h, v, colour="#BFC9CA", alpha=0.35):
    """Fill the projected bounding rectangle of an axis-aligned bar so a 2.26 mm hollow-section cut reads as a bar (R1, R1b)."""
    b = sh.BoundBox
    pts = [(V(x_, y_, z_).sub(origin).dot(h), V(x_, y_, z_).sub(origin).dot(v)) for x_ in (b.XMin, b.XMax) for y_ in (b.YMin, b.YMax) for z_ in (b.ZMin, b.ZMax)]
    hs, vs = [a for a, _ in pts], [c for _, c in pts]
    ax.add_patch(Rectangle((min(hs), min(vs)), max(hs) - min(hs), max(vs) - min(vs), facecolor=colour, edgecolor="#34495E", lw=1.4, alpha=alpha, zorder=0))


def r2f(S, moves, p, Qs, x, dz, ylim=(1040.0, 1210.0), xlim=(-110.0, 110.0)):
    """R2f cleat block elevation of column x at pose offset dz (generator moved into the repo, Designer FIX 5): view from outboard (+s) looking inboard, t horizontal, z_S up, in the column frame.
    Solids: column, rails, arm, cleat block, pad, load cell (shifted by loadcell.cell_shift), seat, carrier, bolt shanks (render only), heads, strip, nut stacks, the two HGH15CA blocks,
    bottom and top bracket (the last four ride dz). The farther solid (smaller s) is painted first."""
    from matplotlib.collections import PolyCollection
    from matplotlib.patches import Patch
    rot = lambda sh: _to_col(sh, x)
    cell = Qs["Q loadcell_" + x].copy()
    shift = L.G(p, "loadcell.cell_shift")["abc".index(x)]
    cell = rot(cell)
    cell.translate(V(0, C.SIDE_SEAT[x] * shift, 0))
    cols = {"column": "#9AA5B1", "rail": "#34495E", "descent arm": "#CB4335", "descent post": "#E74C3C", "cleat block": "#8E44AD", "descent pad": "#F1948A", "load cell": "#F4D03F", "cell seat": "#6C3483",
            "cell carrier": "#7D3C98", "bolt, strip, nut": "#E67E22", "HGH15CA blocks": "#2E86C1", "bottom bracket": "#D68910", "top bracket": "#F5B041"}
    up = lambda sh, d: _shift(rot(sh), d)
    items = [("column", rot(S["column_" + x]), 0.3), ("rail", rot(S["rail_lift_" + x]), 0.9), ("rail", rot(S["rail_stab_" + x]), 0.9),
             ("descent arm", rot(S["descent_arm_" + x]), 0.9), ("descent post", rot(S["descent_post_" + x]), 0.9), ("cleat block", rot(S["cleat_block_" + x]), 0.9), ("descent pad", rot(S["descent_pad_" + x]), 0.9),
             ("load cell", cell, 0.9), ("cell seat", rot(S["loadcell_seat_" + x]), 0.9), ("cell carrier", rot(S["loadcell_carrier_" + x]), 0.9)]
    items += [("bolt, strip, nut", rot(S[k]), 0.9) for k in S if k.startswith(("bolt_cleat_%s_" % x, "head_cleat_%s_" % x, "nut_cleat_%s_" % x, "nut_cleat_strip_%s" % x))]
    items += [("HGH15CA blocks", up(S["hgh_stab_" + x], dz), 0.7), ("HGH15CA blocks", up(S["hgh_lift_" + x], dz), 0.7),
              ("bottom bracket", up(S["bottom_bracket_" + x], dz), 0.7), ("top bracket", up(S["top_bracket_" + x], dz), 0.5)]
    fig, ax = plt.subplots(figsize=(11, 9))
    polys = []
    for lab, sh, al in items:
        vtx, tri = sh.tessellate(0.5)
        for t3 in tri:
            P = [vtx[i] for i in t3]
            polys.append((sum(q_.x for q_ in P) / 3.0, [(q_.y, q_.z) for q_ in P], cols[lab], al))
    polys.sort(key=lambda a: a[0])
    for _, P, c, al in polys:
        ax.add_collection(PolyCollection([P], facecolors=c, edgecolors=c, linewidths=0.3, alpha=al))
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.grid(True, alpha=0.3)
    ax.set_xlabel("t (mm, column frame, tangential)", fontsize=FS)
    ax.set_ylabel("z_S (mm, up)", fontsize=FS)
    ax.set_title("R2f cleat block, column %s at dz %d: bolts M8 x 110 on s 311, strip 25 x 3 x 110, nuts\nview direction: -s (from outboard, looking inboard)   up: +z   (column frame, mm)" % (x, dz), fontsize=9)
    ax.legend(handles=[Patch(color=c, label=l) for l, c in cols.items()], loc="upper right", fontsize=8)
    fig.tight_layout()
    R.OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(str(R.OUT / ("R2f_cleat_block_col%s_dz%d.png" % (x, dz))), dpi=90)
    plt.close(fig)


def _to_col(sh, x):
    c = sh.copy()
    c.rotate(O, Z, -C.COL[x])
    return c


def _shift(sh, dz):
    sh.translate(V(0, 0, dz))
    return sh


def main():
    S, moves = {}, {}
    for pid in PARTS:
        meta = json.loads((L.META_DIR / f"{pid}.json").read_text(encoding="utf-8"))
        for k, sh in R.load(pid).items():
            S[k] = sh
            moves[k] = bool(meta.get("moves"))
    Q = quinn_shapes({"carriage_a", "stab_carriage_a", "home_switch_a", "camera", "carriage_c", "loadcell_a", "loadcell_c"})
    Qcell = {k: v for k, v in Q.items() if "loadcell" in k}
    for k, sh in Q.items():
        if "loadcell" in k:
            continue
        S[k] = sh
        moves[k] = "carriage" in k
    p = L.params()
    q = L.quinn("start")
    D_ = L.G(p, "jig.datum_a_above_floor")
    zt_ = (q["carriage_a"]["bbox"][2] + q["carriage_a"]["bbox"][5]) / 2.0                                  # lift block centre (start pose)
    zb_ = q["stabilizer_ring"]["bbox"][2] + L.G(p, "stabilizer.ring_thickness") + L.G(p, "guide.stab_stand_offset")   # stabilizer block centre
    for x in "abc":
        S["hgh_lift_" + x] = hgh_block(x, L.G(p, "guide.lift_rail_t"), zt_)
        S["hgh_stab_" + x] = hgh_block(x, L.G(p, "guide.stab_rail_t"), zb_)
        moves["hgh_lift_" + x] = moves["hgh_stab_" + x] = True
        sa_ = C.SIDE_ARM[x]
        for j, (s_, z_) in enumerate(zip(L.G(p, "descent.cleat_bolt_s"), L.G(p, "descent.cleat_bolt_z"))):      # M8 x 110 shank, render only: head underside t 62.5 to the tip
            S["bolt_cleat_%s_%d" % (x, j)] = C.place(C.tcyl(sa_ * 62.5, sa_ * (62.5 - 110.0), s_, z_ + D_, 4.0), x)
            moves["bolt_cleat_%s_%d" % (x, j)] = False
    for ps in ("start", "top_stop"):
        S["lift_nut_a@" + ps] = RG.build_nut(p, "a", C.POSE_DZ[ps] + (PARK_DZ if ps == "top_stop" else 0.0))
        moves["lift_nut_a@" + ps] = False
    T = at_pose(S, moves, "top_stop")

    ids = lambda pre: [k for k in S if k.startswith(pre)]
    # ---- R1 T frame and the three column feet: plan section 4 above the bar top
    R.VIEW[0] = "R1"
    fig, ax = plt.subplots(figsize=(11, 10))
    for bar in ("t_crossbar", "t_stem"):
        ghost(ax, S[bar], V(0, 0, 60.0), V(1, 0, 0), V(0, 1, 0))
    cut(ax, S, ["t_crossbar", "t_stem"] + ids("t_joint"), V(0, 0, 60.0), V(1, 0, 0), V(0, 1, 0), Z, alpha=0.9)
    cut(ax, S, ids("foot_saddle") + ids("column_") + ["stand_receiver"], V(0, 0, 150.0), V(1, 0, 0), V(0, 1, 0), Z)
    for x in "abc":
        a_ = math.radians(C.COL[x])
        ax.text(R_COL * math.cos(a_) * 1.28, R_COL * math.sin(a_) * 1.28, "column %s" % x, ha="center", fontsize=FS)
    ax.set_xlim(-520, 520)
    ax.set_ylim(-540, 260)
    leg(ax, "lower right")
    fin(fig, ax, "R1 T frame (bars shaded over their 60 x 60 section, joints and skins cut at z_S 60) and foot saddles with columns (cut at z_S 150)", "R1_t_frame_plan.png",
        "-z (from above)", "+y", "x (mm)", "y (mm)")
    # ---- R1b column foot: radial section of column c through the stem
    R.VIEW[0] = "R1b"
    h, n = radial("c")
    fig, ax = plt.subplots(figsize=(9, 6))
    ghost(ax, S["column_c"], O, h, Z)
    ghost(ax, S["t_stem"], O, h, Z)
    cut(ax, S, ["foot_saddle_c", "column_c", "t_stem"], O, h, Z, n)
    ax.text(30, 215, "socket 120 tall, wall 12; bar rib 12 x 50 taper to u 135; 12 x M6 on the stem slots", fontsize=FS)
    ax.set_xlim(-60, 420)
    ax.set_ylim(0, 260)
    leg(ax, "upper right")
    fin(fig, ax, "R1b column c foot: printed saddle on the stem, radial section (column and stem shaded over their 60 mm section)", "R1b_column_foot_section.png", "-t (normal to the radial plane of column c)", "+z",
        "s, radial from the jig axis (mm)", "z_S (mm)")
    # ---- R2 rail - carriage - bracket - ring stack at column a: plan, then radial sections at start and capture_end
    R.VIEW[0] = "R2"
    h, n = radial("a")
    u, tv = h, n
    zc = (q["carriage_a"]["bbox"][2] + q["carriage_a"]["bbox"][5]) / 2.0 + 13.0
    fig, ax = plt.subplots(figsize=(10, 8))
    cut(ax, S, ["column_a", "rail_lift_a", "hgh_lift_a", "top_bracket_a", "jackscrew_a"] + ["head_topbracket_a_%d" % j for j in range(4)], V(0, 0, zc), u, tv, Z)
    ax.set_xlim(140, 360)
    ax.set_ylim(-80, 80)
    leg(ax, "lower left")
    fin(fig, ax, "R2 rail, built HGH15CA block (34 x 28 x 61.4) and top bracket, plan at z_S %.2f (start), column a frame" % zc, "R2_rail_carriage_bracket_plan.png", "-z (from above)",
        "+t of column a", "s, radial from the jig axis (mm)", "t, tangential (mm)")
    for pose, fn in (("start", "R2b_stack_start.png"), ("capture_end", "R2c_stack_capture_end.png")):
        R.VIEW[0] = "R2" + pose
        Tp = at_pose(S, moves, pose)
        fig, ax = plt.subplots(figsize=(9, 11))
        lo, hi = (1560, 1800) if pose == "start" else (1100, 1340)
        cut(ax, Tp, ["column_a", "top_bracket_a", "drill_ring"], n * -15.0, h, Z, n)
        cut(ax, Tp, ["rail_lift_a", "hgh_lift_a"], n * -(15.0 - RAIL_CUT_T), h, Z, n)       # rail cut beside the hole rows, so it reads whole
        ax.set_xlim(150, 360)
        ax.set_ylim(lo, hi)
        leg(ax, "lower left")
        fin(fig, ax, "R2 rail - HGH15CA block - top bracket - ring at %s, radial section at t -15 (rail cut at t -10.8, off the hole rows), column a" % pose, fn, "-t", "+z",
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
    cut(ax, Tl, ["column_c", "rail_lift_c", "rail_stab_c", "descent_arm_c", "descent_post_c", "head_post_c_0", "head_post_c_1", "cleat_block_c", "descent_pad_c", "bottom_bracket_c"], V(0, 0, zl), V(1, 0, 0), V(0, 1, 0), Z)
    zbolt = L.G(p, "descent.cleat_bolt_z")[0] + D_                                  # lowest cleat bolt: head, shank, strip, washer and nut cut on the bolt axis
    cut(ax, Tl, ["cleat_block_c", "head_cleat_c_0", "bolt_cleat_c_0", "nut_cleat_strip_c", "nut_cleat_c_0"], V(0, 0, zbolt), V(1, 0, 0), V(0, 1, 0), Z, alpha=0.55)
    ax.set_xlim(-110, 170)
    ax.set_ylim(-350, -110)
    ax.text(66, -135, "bracket arm |t| 31.15 to 59.15; descent post (above this plane) from |t| 69.7: gap 10.55 in t, g_min 10", fontsize=9, wrap=True)
    leg(ax, "lower right")
    fin(fig, ax, "R2e column c at load, plan at z_S %.2f: arm tongue in the cleat block pocket, bottom-bracket arm, rails; faint: bolt axis z_S %.0f (head, M8 x 110 shank, strip, washer, nut)" % (zl, zbolt), "R2e_descent_arm_bracket_plan.png", "-z (from above)", "+y",
        "x (mm)", "y (mm)")
    R.VIEW[0] = "R3"
    T = at_pose(S, moves, "top_stop")
    fig, ax = plt.subplots(figsize=(9, 10))
    cut(ax, T, ["tower_a", "column_a", "top_guide_a", "drill_ring", "jackscrew_a", "lift_nut_a@top_stop", "top_bracket_a"] + ids("tie_seg_"), O, h, Z, n)
    cut(ax, T, ["rail_lift_a", "hgh_lift_a"], n * -(15.0 - RAIL_CUT_T), h, Z, n)
    zs = S["top_guide_a"].BoundBox.ZMin
    ax.axhline(zs, color="r", lw=0.8, ls=":")
    ax.annotate("stop face z_S %.2f" % zs, (210, zs), (250, zs + 50), fontsize=FS, color="r", arrowprops=dict(arrowstyle="->", color="r"))
    ax.set_xlim(130, 370)
    ax.set_ylim(1560, 1990)
    leg(ax, "lower right")
    fin(fig, ax, "R3 tower, tie arc, rail and block and stop set at top_stop, radial section column a (rail and block at t -10.8)", "R3_tower_stop_section.png", "-t (normal to the radial plane of column a)", "+z",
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
    cut(ax, S, ids("link_pipe_90") + ["link_socket_90_top", "drill_ring"], V(0, 0, S["link_socket_90_top"].BoundBox.ZMax - 4.0), V(1, 0, 0), V(0, 1, 0), Z)
    cut(ax, S, ["link_socket_90_bot", "stabilizer_ring"] + ids("link_pipe_90"), V(0, 0, S["link_socket_90_bot"].BoundBox.ZMin + 4.0), V(1, 0, 0), V(0, 1, 0), Z, alpha=0.5)
    ax.set_xlim(-80, 80)
    ax.set_ylim(100, 200)
    leg(ax, "lower left")
    fin(fig, ax, "R4b link 90 sockets: 2 x D26.97 bores, 4 x D6.4 M5 insert holes, plan 4 below the top socket face (top) over 4 above the bottom socket face (faint)", "R4b_link_socket_plan.png", "-z (from above)", "+y",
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
    fin(fig, ax, "R6b stabilizer ring, plan at z_S %.2f (start); bottom-bracket arms cut 5 above the ring top (holes on the ARM_SIDE table: +t on every leg, DN 63 (z))" % (zst + 6.0), "R6b_stabilizer_plan.png", "-z (from above)", "+y", "x (mm)", "y (mm)")
    for x_ in "ac":
        r2f(S, moves, p, Qcell, x_, -155)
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
