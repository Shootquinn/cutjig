"""Step 8.5 section renders for the M2 gate (docs/renders/step8.5/). Run under freecadcmd from the repo root after step8_build.py:
    freecadcmd build_parts/step8_render.py
Sections are cut from the STEP files in output/step8 (read-only) and from Quinn's start-pose boxes (research/quinn/sketch3d/out/solids_start.json)
for fixed items that are not 8.5 parts. Each PNG names its view direction and up axis."""
import json
import math
import os
import pathlib
import sys

ROOT = pathlib.Path(os.getcwd())
sys.path.insert(0, str(ROOT / "build_parts"))
import FreeCAD as App  # noqa: E402
import Import  # noqa: E402
import Part  # noqa: E402
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Polygon, Rectangle  # noqa: E402
import step8lib as L  # noqa: E402

OUT = ROOT / "docs" / "renders" / "step8.5"
V = App.Vector
COL = {"stand_receiver": "#4C72B0", "stand_node_pad": "#555555", "star_member_c": "#B0B0B0", "star_member_a": "#B0B0B0", "star_member_b": "#B0B0B0",
       "collet": "#DD8452", "holder": "#55A868", "washer": "#C44E52", "wingnut": "#8172B3", "core": "#E8D8A8", "bolt": "#222222",
       "node_wedge": "#64B5CD", "foot_gusset": "#64B5CD", "loadcell_box": "#CCB974"}


def load(pid):
    doc = App.newDocument("r_" + pid)
    Import.insert(str(ROOT / "output" / "step8" / f"{pid}.step"), doc.Name)
    return {o.Label: o.Shape.copy() for o in doc.Objects if o.TypeId == "Part::Feature" and o.Shape.Solids}


def colour(name):
    for k, c in COL.items():
        if name.startswith(k):
            return c
    return "#999999"


def section(ax, sh, origin, hdir, vdir, normal, name, alpha=1.0, lw=0.6):
    """Cut sh with the plane through origin with normal; plot in (h, v) coordinates."""
    d = normal.dot(origin)
    wires = sh.slice(normal, d)
    if not wires:
        return False
    try:
        faces = Part.makeFace(wires, "Part::FaceMakerBullseye").Faces
    except Exception:
        faces = []
    to2 = lambda pt: (pt.sub(origin).dot(hdir), pt.sub(origin).dot(vdir))
    if not faces:
        for w in wires:
            pts = [to2(x) for x in w.discretize(Deflection=0.05)]
            ax.plot([a for a, _ in pts], [b for _, b in pts], color=colour(name), lw=lw)
        return True
    for f in faces:
        outer = [to2(x) for x in f.OuterWire.discretize(Deflection=0.05)]
        ax.add_patch(Polygon(outer, closed=True, facecolor=colour(name), edgecolor="k", lw=lw, alpha=alpha))
        for w in f.Wires:
            if w.isSame(f.OuterWire):
                continue
            inner = [to2(x) for x in w.discretize(Deflection=0.05)]
            ax.add_patch(Polygon(inner, closed=True, facecolor="white", edgecolor="k", lw=lw * 0.8))
    return True


def finish(fig, ax, title, fname, view, up):
    ax.set_aspect("equal")
    ax.grid(True, lw=0.3, alpha=0.5)
    ax.set_title(title + "\nview direction: %s   up: %s   (jig frame z_S, mm)" % (view, up), fontsize=9)
    fig.tight_layout()
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / fname, dpi=160)
    plt.close(fig)
    print("RENDER", fname, flush=True)


def axial_plane(phi):
    a = math.radians(phi)
    h = V(math.cos(a), math.sin(a), 0)
    n = V(-math.sin(a), math.cos(a), 0)
    return h, n


def main():
    p = L.params()
    q = L.derived(p)
    g = lambda k: L.G(p, k)
    S = {}
    for pid in ("star_member_c", "stand_node_pad", "stand_receiver", "collet", "holder", "washer", "wingnut", "node_wedge_acute", "node_wedge_obtuse",
                "star_member_ab", "foot_gusset", "loadcell_box"):
        S.update(load(pid))
    zf = q["floor_top"]
    core = Part.makeCylinder(50.0, 330.0, V(0, 0, zf + g("collet.core_seat_height")))
    O = V(0, 0, 0)
    Z = V(0, 0, 1)

    # ---- R1 stand bolting reach: plane through the axis and bolt (15, 25); collet, holder, nut out
    bx, by = g("base.stand_node_bolts")[3]
    phi = math.degrees(math.atan2(by, bx))
    h, n = axial_plane(phi)
    fig, ax = plt.subplots(figsize=(8, 7))
    for k in ("star_member_c", "stand_node_pad", "stand_receiver"):
        section(ax, S[k], O, h, Z, n, k)
    r_bolt = math.hypot(bx, by)
    zc0 = q["pad_top"] + q["flange"]
    for sgn in (1, -1):
        hb = sgn * r_bolt
        ax.add_patch(Rectangle((hb - 5.0, zc0), 10.0, 6.0, facecolor=COL["bolt"]))
        ax.add_patch(Rectangle((hb - 3.0, zc0 - 25.0), 6.0, 25.0, facecolor=COL["bolt"]))
        ax.plot([hb, hb], [zc0 + 6.0, zf + 130.0], "k--", lw=1.0)
    ax.annotate("hex key path (collet, holder, nut out)", (r_bolt, zf + 80.0), (r_bolt + 30.0, zf + 120.0), arrowprops=dict(arrowstyle="->"), fontsize=8)
    ax.annotate("M6 ISO 4762 head in the plinth cavity\nr %.2f + head 5.00 = %.2f < floor hole r %.1f" % (r_bolt, r_bolt + 5.0, g("receiver.floor_hole_dia") / 2.0),
                (r_bolt, zc0 + 3.0), (110.0, zc0 - 30.0), arrowprops=dict(arrowstyle="->"), fontsize=8)
    ax.annotate("roll-in T-nut in C top slot", (r_bolt, zc0 - 22.0), (60.0, 30.0), arrowprops=dict(arrowstyle="->"), fontsize=8)
    ax.axhline(zf, color="g", lw=0.5, ls=":")
    ax.text(-140, zf + 2, "floor top z_S %.2f (= z_A 28)" % zf, fontsize=7, color="g")
    ax.set_xlim(-150, 190)
    ax.set_ylim(10, 290)
    ax.set_xlabel("h along azimuth %.2f deg (through bolt [15, 25]) (mm)" % phi)
    ax.set_ylabel("z_S (mm)")
    finish(fig, ax, "R1 stand_receiver bolting reach: section through the drill axis and one stand bolt", "R1_stand_bolting_section.png",
           "normal of the section plane, azimuth %.2f deg (looking toward -n)" % (phi + 90.0), "+Z (core upright)")

    # ---- R2 assembled stack through the key azimuth
    phi = q["key_az"]
    h, n = axial_plane(phi)
    fig, ax = plt.subplots(figsize=(8, 9))
    for k in ("star_member_c", "stand_node_pad", "stand_receiver", "collet_100p0", "holder", "washer", "wingnut"):
        section(ax, S[k], O, h, Z, n, k)
    section(ax, core, O, h, Z, n, "core", alpha=0.6)
    ax.text(0, zf + 300, "core d 100\n(stand-in, upright\non the collet seat)", ha="center", fontsize=8)
    ax.annotate("collet: cone wide at the floor,\nnarrow at the top (holder pulls down)", (q["r_base"] - 8, zf + 10), (-230, zf + 60),
                arrowprops=dict(arrowstyle="->"), fontsize=8)
    ax.annotate("holder key in the stand key slot (%.0f deg)" % phi, (q["r_hold"] + 1.5, q["hold_bot"] + 20), (110, q["hold_bot"] + 10),
                arrowprops=dict(arrowstyle="->"), fontsize=8)
    ax.annotate("washer on the holder flange,\nnut pocket over it", (q["washer_ro"] - 2, q["hold_bot"] + q["holder_L"] + 9), (110, 320),
                arrowprops=dict(arrowstyle="->"), fontsize=8)
    ax.axhline(g("stop.height_z") - g("stop.g_stop") + q["D"], color="r", lw=0.6, ls="--")
    ax.text(-230, g("stop.height_z") - g("stop.g_stop") + q["D"] + 3, "collar limit stop.height_z - g_stop (z_S %.2f)" % (g("stop.height_z") - g("stop.g_stop") + q["D"]), fontsize=7, color="r")
    ax.set_xlim(-240, 240)
    ax.set_ylim(15, 470)
    ax.set_xlabel("h along azimuth %.0f deg (receiver key) (mm)" % phi)
    ax.set_ylabel("z_S (mm)")
    finish(fig, ax, "R2 stand, collet 100, holder, washer, wing nut and core: section through the drill axis at the key azimuth",
           "R2_stand_collet_stack_section.png", "normal of the section plane, azimuth %.0f deg" % (phi + 90.0), "+Z (core upright)")

    # ---- R3 collet alone through two segment centres (slits at 15 + k 360 / n; even k top-open)
    nseg = g("collet.segment_count")
    phi = 15.0 + 180.0 / nseg
    h, n = axial_plane(phi)
    fig, ax = plt.subplots(figsize=(7, 6))
    section(ax, S["collet_100p0"], O, h, Z, n, "collet_100p0")
    lig_z = zf + g("collet.slit_ligament") + g("collet.relief_hole_dia") / 2.0
    ax.annotate("core seat ledge %.1f x %.1f" % (g("collet.core_seat_height"), g("collet.core_seat_width")), (-49.5, zf + 1.2), (-150, zf - 25),
                arrowprops=dict(arrowstyle="->"), fontsize=8)
    ax.text(-150, zf + 110, "L %.0f, cone %.0f at %.0f deg\nbase r %.2f, top r %.2f, bore r %.2f\n%d segments; slits at 15 + k x %.0f deg, w %.1f;\n"
            "top-open slits end at z_S %.2f, bottom-open at z_S %.2f (D%.0f relief holes)"
            % (q["L"], q["Lc"], g("cone.alpha"), q["r_base"], q["r_ctop"], 51.0, nseg, 360.0 / nseg, g("collet.slit_width_seed"), lig_z, zf + q["Lc"] - (lig_z - zf),
               g("collet.relief_hole_dia")), fontsize=7)
    ax.set_xlim(-160, 160)
    ax.set_ylim(zf - 35, zf + 130)
    ax.set_xlabel("h along azimuth %.1f deg (segment centre) (mm)" % phi)
    ax.set_ylabel("z_S (mm)")
    finish(fig, ax, "R3 collet_100p0 (D5 B): section through the axis at two segment centres", "R3_collet_section.png",
           "normal of the section plane, azimuth %.1f deg" % (phi + 90.0), "+Z (large end down)")

    # ---- R4 load-cell box: plan and section
    qs = L.quinn("start")
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 5.5))
    for oid, c in (("foot_plate_c", "#DDDDDD"), ("floor_pad_c", "#AAAAAA"), ("frame_upper_c", "#888888")):
        b = qs[oid]["bbox"]
        a1.add_patch(Rectangle((b[0], b[1]), b[3] - b[0], b[4] - b[1], facecolor=c, edgecolor="k", lw=0.5, alpha=0.6))
        a1.text(b[0] + 2, b[1] + 2, oid, fontsize=6)
    zs = 50.0
    section(a1, S["star_member_c"], V(0, 0, zs), V(1, 0, 0), V(0, 1, 0), Z, "star_member_c")
    for k in ("foot_gusset_l_c", "foot_gusset_r_c"):
        section(a1, S[k], V(0, 0, 96.0), V(1, 0, 0), V(0, 1, 0), Z, k)
    section(a1, S["loadcell_box"], V(0, 0, 25.0), V(1, 0, 0), V(0, 1, 0), Z, "loadcell_box")
    bb = S["loadcell_box"].BoundBox
    a1.annotate("", (105.0, -285.0), (bb.XMin, -285.0), arrowprops=dict(arrowstyle="<->"))
    a1.text(108, -282, "%.1f to foot_plate_c" % (bb.XMin - 105.0), fontsize=7)
    a1.set_xlim(-130, 240)
    a1.set_ylim(-420, -170)
    a1.set_xlabel("x (mm)")
    a1.set_ylabel("y (mm)")
    a1.set_aspect("equal")
    a1.grid(True, lw=0.3)
    a1.set_title("plan: member C cut at z 50, gussets at z 96, box at z 25\nview direction -Z (from above)   up: +Y", fontsize=9)
    yc = (bb.YMin + bb.YMax) / 2.0
    section(a2, S["loadcell_box"], V(0, yc, 0), V(1, 0, 0), Z, V(0, 1, 0), "loadcell_box")
    a2.axhline(g("base.plywood")[2], color="saddlebrown", lw=1.5)
    a2.text(132, g("base.plywood")[2] - 4, "plywood top z_S 19.05", fontsize=7, color="saddlebrown")
    a2.annotate("enable lamp hole D%.0f in the lid (M-6)" % g("loadcell.lamp_hole_d"), (170, bb.ZMax), (150, bb.ZMax + 15), arrowprops=dict(arrowstyle="->"), fontsize=8)
    a2.set_xlim(120, 220)
    a2.set_ylim(5, 90)
    a2.set_xlabel("x (mm)")
    a2.set_ylabel("z_S (mm)")
    finish(fig, a2, "section y = %.1f" % yc, "R4_loadcell_box.png", "+Y (section), -Z (plan)", "+Z (section), +Y (plan)")

    # ---- R5 node wedges: plan at the upper slot line and the acute wedge C-leg wall
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13, 6))
    zsl = q["D"] - 60.0 + 45.0
    for k in ("star_member_c", "star_member_a", "star_member_b", "node_wedge_acute_a", "node_wedge_acute_b", "node_wedge_obtuse_a", "node_wedge_obtuse_b"):
        section(a1, S[k], V(0, 0, zsl), V(1, 0, 0), V(0, 1, 0), Z, k)
    a1.add_patch(Rectangle((-60, -60), 120, 120, fill=False, edgecolor="#555555", ls="--", lw=1.0))
    a1.text(-58, 62, "stand node pad above (z 81.05 to 89.05)", fontsize=7)
    a1.set_xlim(-170, 170)
    a1.set_ylim(-150, 190)
    a1.set_aspect("equal")
    a1.grid(True, lw=0.3)
    a1.set_xlabel("x (mm)")
    a1.set_ylabel("y (mm)")
    a1.set_title("plan section z_S %.2f (upper T-nut slot line): wedges, M6 bores into C and A / B\nview direction -Z   up: +Y" % zsl, fontsize=9)
    xw = -30.0 - 4.0
    section(a2, S["node_wedge_acute_a"], V(xw, 0, 0), V(0, 1, 0), Z, V(-1, 0, 0), "node_wedge_acute_a")
    a2.set_xlim(40, 165)
    a2.set_ylim(15, 90)
    a2.set_xlabel("y (mm)")
    a2.set_ylabel("z_S (mm)")
    finish(fig, a2, "acute wedge a, section x = %.1f (C-leg wall 8):\n4 x M6 at 30 / 80 from the corner, slot lines" % xw,
           "R5_node_wedge.png", "-X (section), -Z (plan)", "+Z (section), +Y (plan)")


try:
    main()
    print("RENDER_OK", flush=True)
except BaseException:
    import traceback
    traceback.print_exc()
    print("RENDER_FAIL", flush=True)
