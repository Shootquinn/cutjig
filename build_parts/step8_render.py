"""Step 8.5 section renders for the M2 gate (docs/renders/step8.5/). Run under freecadcmd from the repo root after step8_build.py:
    freecadcmd build_parts/step8_render.py
Sections are cut from the STEP files in output/step8 (read-only) and from Quinn's start-pose boxes (research/quinn/sketch3d/out/solids_start.json)
for fixed items that are not 8.5 parts. Each PNG names its view direction and up axis."""
import json
import math
import os
import pathlib
import sys

# Step 8.5 render of the stand floor bolts, kept as drawn then. DN 63 (aa) removed the bolts and base.stand_node_bolts; the 8.5 positions and the M6 x 22 length are literals here, not params.
STAND_BOLTS_8_5 = [(-15.0, -25.0), (15.0, -25.0), (-15.0, 25.0), (15.0, 25.0)]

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


VIEW = ["?"]                         # current view id, named in section errors


def section(ax, sh, origin, hdir, vdir, normal, name, alpha=1.0, lw=0.6):
    """Cut sh with the plane through origin with normal; plot in (h, v) coordinates.
    The cut is Shape.section with a plane face, edges sorted into wires (sh.slice leaves open wires on the helical
    thread faces of the stand and wingnut). Any failure raises, naming the part and the view (render fix, Designer re-check)."""
    span = sh.BoundBox.DiagonalLength + sh.BoundBox.Center.sub(origin).Length + 10.0
    corners = [origin + hdir * a + vdir * b for a, b in ((-span, -span), (span, -span), (span, span), (-span, span), (-span, -span))]
    plane = Part.Face(Part.makePolygon(corners))
    try:
        edges = sh.section(plane).Edges
        wires = [Part.Wire(es) for es in Part.sortEdges(edges)] if edges else []
    except Exception as e:
        raise RuntimeError("section failed: part %s, view %s: %s" % (name, VIEW[0], e))
    if not wires:
        raise RuntimeError("section empty: part %s, view %s (the plane misses the solid)" % (name, VIEW[0]))
    open_w = [w for w in wires if not w.isClosed()]
    if open_w:
        raise RuntimeError("section failed: part %s, view %s: %d open wire(s)" % (name, VIEW[0], len(open_w)))
    try:
        faces = Part.makeFace(wires, "Part::FaceMakerBullseye").Faces
    except Exception as e:
        raise RuntimeError("section failed: part %s, view %s: face build: %s" % (name, VIEW[0], e))
    if not faces:
        raise RuntimeError("section failed: part %s, view %s: no faces" % (name, VIEW[0]))
    to2 = lambda pt: (pt.sub(origin).dot(hdir), pt.sub(origin).dot(vdir))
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
    VIEW[0] = "R1"
    bx, by = STAND_BOLTS_8_5[3]
    phi = math.degrees(math.atan2(by, bx))
    h, n = axial_plane(phi)
    fig, ax = plt.subplots(figsize=(10, 8))
    for k in ("star_member_c", "stand_node_pad", "stand_receiver"):
        section(ax, S[k], O, h, Z, n, k)
    r_bolt = math.hypot(bx, by)
    zc0 = q["pad_top"] + q["flange"]
    zc1 = zc0 + q["cavity"]
    rim = zf + q["rim"]
    wt, hh = 1.6, 6.0                                         # ISO 7093-1 M6 large washer (OD 18, 1.6) under the ISO 4762 head (D 10, k 6)
    head_top = zc0 + wt + hh
    bl = 22.0                               # M6 x 22 (8.5 fix pass, Designer gate FIX 1)
    for sgn in (1, -1):
        hb = sgn * r_bolt
        ax.add_patch(Rectangle((hb - 9.0, zc0), 18.0, wt, facecolor="#888888", edgecolor="k", lw=0.4))
        ax.add_patch(Rectangle((hb - 5.0, zc0 + wt), 10.0, hh, facecolor=COL["bolt"]))
        ax.add_patch(Rectangle((hb - 3.0, zc0 + wt - bl), 6.0, bl, facecolor=COL["bolt"]))
        ax.plot([hb, hb], [head_top, rim + 25.0], "k--", lw=1.0)
    ax.axhline(rim, color="b", lw=0.5, ls=":")
    ax.text(100, rim + 2, "stand rim z_S %.2f" % rim, fontsize=7, color="b")
    ax.annotate("", (r_bolt + 12, head_top), (r_bolt + 12, rim), arrowprops=dict(arrowstyle="<->"))
    ax.text(r_bolt + 15, (head_top + rim) / 2.0, "5 mm hex driver (bit on an extension),\nreach >= 165 below the rim\n(head top z_S %.2f is %.1f below the rim)\n"
            "collet, holder and nut out" % (head_top, rim - head_top), fontsize=8)
    ax.annotate("M6 x %.0f ISO 4762 8.8 on an ISO 7093-1 washer OD 18, 1.5 N m;\nheads and washers inside r %.2f + 9.00 = %.2f, under the open D%.0f floor hole (r %.1f);\ntip %.2f below the C top face"
                % (bl, r_bolt, r_bolt + 9.0, g("receiver.floor_hole_dia"), g("receiver.floor_hole_dia") / 2.0,
                   bl - wt - (zc0 - q["pad_top"]) - g("base.stand_node_size")[2]),
                (r_bolt + 5, zc0 + 4.0), (100.0, zc0 - 45.0), arrowprops=dict(arrowstyle="->"), fontsize=7)
    ax.annotate("PZRT 3030 roll-in M6 T-nut in C top slot", (r_bolt, zc0 - 22.0), (40.0, 22.0), arrowprops=dict(arrowstyle="->"), fontsize=7)
    for (z_lo_, z_hi_, lab), zt in zip(((q["pad_top"], zc0, "flange 6 (4 x 6.6)"), (zc0, zc1, "bolt cavity 8, r %.0f" % q["cavity_r"]),
                                        (zc1, zf, "upper floor 6, hole D%.0f" % g("receiver.floor_hole_dia"))), (60.0, 135.0, 165.0)):
        ax.annotate("%s, z_S %.2f to %.2f" % (lab, z_lo_, z_hi_), (-95.0, (z_lo_ + z_hi_) / 2.0), (-185.0, zt), fontsize=7,
                    arrowprops=dict(arrowstyle="->", lw=0.6))
    ax.text(-185, 35, "steel pad 8 on member C (z_S %.2f to %.2f)" % (q["pad_top"] - 8.0, q["pad_top"]), fontsize=7)
    ax.axhline(zf, color="g", lw=0.5, ls=":")
    ax.set_xlim(-190, 230)
    ax.set_ylim(10, 300)
    ax.set_xlabel("h along azimuth %.2f deg (through bolt [15, 25]) (mm)" % phi)
    ax.set_ylabel("z_S (mm)")
    finish(fig, ax, "R1 stand bolting reach: section through the drill axis and stand bolt [15, 25]", "R1_stand_bolting_section.png",
           "normal of the section plane, azimuth %.2f deg" % (phi + 90.0), "+Z (core upright)")

    # ---- R2 assembled stack through the key azimuth
    VIEW[0] = "R2"
    phi = q["key_az"]
    h, n = axial_plane(phi)
    fig, ax = plt.subplots(figsize=(9, 9))
    for k in ("star_member_c", "stand_node_pad", "stand_receiver", "collet_100p0", "holder", "washer", "wingnut"):
        section(ax, S[k], O, h, Z, n, k)
    section(ax, core, O, h, Z, n, "core", alpha=0.6)
    ax.text(0, zf + 300, "core d 100\n(stand-in, upright\non the collet seat)", ha="center", fontsize=8)
    ax.annotate("collet: cone wide at the floor, narrow at the top;\nthe holder cone closes it", (-(q["r_base"] - 8), zf + 10), (-235, zf + 60),
                arrowprops=dict(arrowstyle="->"), fontsize=8)
    ax.annotate("wingnut drives the holder down\nthrough the washer and the holder flange", (-q["nut_r_body"], q["nut_z0"] + 40), (-235, 330),
                arrowprops=dict(arrowstyle="->"), fontsize=8)
    ax.annotate("holder key in the stand key slot (%.0f deg)" % phi, (q["r_hold"] + 1.5, q["hold_bot"] + 20), (110, q["hold_bot"] + 10),
                arrowprops=dict(arrowstyle="->"), fontsize=8)
    ax.annotate("PTFE washer on the holder flange,\nnut pocket over it", (q["washer_ro"] - 2, q["hold_bot"] + q["holder_L"] + 9), (110, 320),
                arrowprops=dict(arrowstyle="->"), fontsize=8)
    ax.annotate("holder bottom %.2f above the floor" % q["z_hold"], (-q["r_cb"], q["hold_bot"]), (-235, zf - 40),
                arrowprops=dict(arrowstyle="->"), fontsize=7)
    zl = g("stop.height_z") - g("stop.g_stop") + q["D"]
    ax.axhline(zl, color="r", lw=0.6, ls="--")
    ax.text(-235, zl + 3, "collar limit stop.height_z - g_stop (z_S %.2f)" % zl, fontsize=7, color="r")
    ax.set_xlim(-240, 240)
    ax.set_ylim(15, 470)
    ax.set_xlabel("h along azimuth %.0f deg (receiver key) (mm)" % phi)
    ax.set_ylabel("z_S (mm)")
    finish(fig, ax, "R2 clamp stack and core: section through the drill axis at the key azimuth",
           "R2_stand_collet_stack_section.png", "normal of the section plane, azimuth %.0f deg" % (phi + 90.0), "+Z (core upright)")

    # ---- R3 collet: axial section through two segment centres, and the unrolled outer face (slits, relief holes, ligaments)
    VIEW[0] = "R3"
    nseg = int(g("collet.segment_count"))
    phi = 15.0 + 180.0 / nseg
    h, n = axial_plane(phi)
    fig, (ax, a2) = plt.subplots(1, 2, figsize=(14, 6.5), gridspec_kw={"width_ratios": [1, 1.25]})
    section(ax, S["collet_100p0"], O, h, Z, n, "collet_100p0")
    lig_z = zf + g("collet.slit_ligament") + g("collet.relief_hole_dia") / 2.0
    ax.annotate("core seat ledge %.1f x %.1f" % (g("collet.core_seat_height"), g("collet.core_seat_width")), (-47.0, zf + 1.2), (-150, zf - 25),
                arrowprops=dict(arrowstyle="->"), fontsize=8)
    ax.text(-150, zf + 140, "L %.0f, cone %.0f at %.0f deg\nbase r %.2f, top r %.2f, bore r %.2f\n%d segments, slits w %.1f at 15 + k x %.0f deg"
            % (q["L"], q["Lc"], g("cone.alpha"), q["r_base"], q["r_ctop"], 51.0, nseg, g("collet.slit_width_seed"), 360.0 / nseg), fontsize=7, va="top")
    ax.set_xlim(-160, 160)
    ax.set_ylim(zf - 35, zf + 150)
    ax.set_aspect("equal")
    ax.grid(True, lw=0.3, alpha=0.5)
    ax.set_xlabel("h along azimuth %.1f deg (segment centre) (mm)" % phi)
    ax.set_ylabel("z_S (mm)")
    ax.set_title("axial section, view: normal at azimuth %.1f deg, up +Z" % (phi + 90.0), fontsize=8)
    col = S["collet_100p0"]
    tn = math.tan(math.radians(g("cone.alpha")))
    th = [i * 0.5 for i in range(0, 241)]                      # 0 to 120 deg: four segments
    zz = [zf + 0.25 + j * (q["L"] - 0.5) / 120.0 for j in range(121)]
    xs, ys = [], []
    for zv in zz:
        r = q["r_base"] - (zv - zf) * tn - 1.0
        for tdeg in th:
            a = math.radians(tdeg)
            if not col.isInside(V(r * math.cos(a), r * math.sin(a), zv), 1e-3, True):
                xs.append(tdeg)
                ys.append(zv)
    a2.scatter(xs, ys, s=1.2, c="k")
    a2.set_xlim(0, 120)
    a2.set_ylim(zf - 3, zf + q["L"] + 3)
    a2.axhline(lig_z, color="r", lw=0.6, ls="--")
    a2.text(1, lig_z + 1, "top-open slit ends (relief D%.0f centre) z_S %.2f: ligament %.1f below the hole" % (g("collet.relief_hole_dia"), lig_z, g("collet.slit_ligament")), fontsize=7, color="r")
    a2.axhline(zf + q["L"] - (lig_z - zf), color="b", lw=0.6, ls="--")
    a2.text(1, zf + q["L"] - (lig_z - zf) - 4, "bottom-open slit ends z_S %.2f" % (zf + q["L"] - (lig_z - zf)), fontsize=7, color="b")
    a2.set_xlabel("azimuth on the outer face (deg), 1 mm inside the cone")
    a2.set_ylabel("z_S (mm)")
    a2.grid(True, lw=0.3, alpha=0.5)
    a2.set_title("outer face unrolled, 0 to 120 deg (open = black): view from outside, radially inward, up +Z", fontsize=8)
    fig.suptitle("R3 collet_100p0 (D5 B)\nview direction: see each panel   up: +Z (large end down)   (jig frame z_S, mm)", fontsize=9)
    fig.tight_layout()
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / "R3_collet_section.png", dpi=160)
    plt.close(fig)
    print("RENDER R3_collet_section.png", flush=True)

    # ---- R6 stand plan section at the bolt cavity: drain pockets, bolt holes, floor hole
    VIEW[0] = "R6"
    fig, ax = plt.subplots(figsize=(7.5, 7.5))
    zp = zc0 + 4.0
    section(ax, S["stand_receiver"], V(0, 0, zp), V(1, 0, 0), V(0, 1, 0), Z, "stand_receiver")
    for x_, y_ in STAND_BOLTS_8_5:
        ax.add_patch(plt.Circle((x_, y_), 5.0, fill=False, edgecolor="k", lw=0.8))
        ax.add_patch(plt.Circle((x_, y_), 9.0, fill=False, edgecolor="#888888", lw=0.6, ls="--"))
    ax.add_patch(plt.Circle((0, 0), g("receiver.floor_hole_dia") / 2.0, fill=False, edgecolor="g", lw=0.8, ls=":"))
    ax.text(-42, -48, "floor hole D%.0f above (dotted)" % g("receiver.floor_hole_dia"), fontsize=7, color="g")
    ax.text(-90, 100, "drain pockets %d x %.0f wide x %.0f tall at 0 / 90 / 180 / 270 deg,\ncavity r %.0f to the outside; M6 heads D10 (solid) on ISO 7093-1 washers D18 (dashed)"
            % tuple(g("stand.drain_pocket")[:3] + [q["cavity_r"]]), fontsize=7)
    ax.set_xlim(-110, 110)
    ax.set_ylim(-110, 115)
    ax.set_xlabel("x (mm)")
    ax.set_ylabel("y (mm)")
    finish(fig, ax, "R6 stand_receiver plan section at z_S %.2f (bolt cavity)" % zp, "R6_stand_cavity_plan.png", "-Z (from above)", "+Y")

    # ---- R4 load-cell box: plan and section
    VIEW[0] = "R4"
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
    section(a1, S["loadcell_box"], V(0, 0, 44.05), V(1, 0, 0), V(0, 1, 0), Z, "loadcell_box")
    a1.text(-78, -258, "foot_gusset_l_c", fontsize=6)
    a1.text(32, -258, "foot_gusset_r_c", fontsize=6)
    a1.annotate("M20 gland, hole D%.1f (+x wall)" % g("loadcell.cable_entry")[1], (210.0, sum(g("loadcell.box_xy")[2:]) / 2.0), (150.0, -230.0), arrowprops=dict(arrowstyle="->"), fontsize=7)
    bb = S["loadcell_box"].BoundBox
    a1.annotate("", (105.0, -285.0), (bb.XMin, -285.0), arrowprops=dict(arrowstyle="<->"))
    a1.text(108, -282, "%.1f to foot_plate_c" % (bb.XMin - 105.0), fontsize=7)
    a1.set_xlim(-130, 240)
    a1.set_ylim(-420, -170)
    a1.set_xlabel("x (mm)")
    a1.set_ylabel("y (mm)")
    a1.set_aspect("equal")
    a1.grid(True, lw=0.3)
    a1.set_title("plan: member C cut at z 50, gussets at z 96, box at z 44.05 (gland)\nview direction -Z (from above)   up: +Y", fontsize=9)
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
    VIEW[0] = "R5"
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13, 6))
    zsl = q["D"] - 60.0 + 45.0
    for k in ("star_member_c", "star_member_a", "star_member_b", "node_wedge_acute_a", "node_wedge_acute_b", "node_wedge_obtuse_a", "node_wedge_obtuse_b"):
        section(a1, S[k], V(0, 0, zsl), V(1, 0, 0), V(0, 1, 0), Z, k)
    a1.add_patch(Rectangle((-60, -60), 120, 120, fill=False, edgecolor="#555555", ls="--", lw=1.0))
    a1.text(-58, 62, "stand node pad above (z 81.05 to 89.05)", fontsize=7)
    for wk in ("acute", "obtuse"):                            # hole treatment labels from the part record (room DERIVED, 8.5 fix pass)
        for r in json.loads((ROOT / "parts_cache" / "step8" / f"node_wedge_{wk}.json").read_text(encoding="utf-8"))["driver_room"]:
            if abs(r["z"] - zsl) > 0.5:
                continue
            cb = r["treatment"].startswith("D")
            a1.plot(*r["xy"], marker="s" if cb else "o", ms=5, mfc="none", mec="r" if cb else "g", mew=1.2)
            a1.annotate("%s s %.0f: %s (room %.1f)" % (r["leg"], r["s"], "D11 CB through hyp." if cb else "in void", r["room"]), r["xy"],
                        (r["xy"][0] + (8 if r["xy"][0] >= 0 else -8), r["xy"][1] + 6), fontsize=5.5, color="r" if cb else "g",
                        ha="left" if r["xy"][0] >= 0 else "right")
    a1.set_xlim(-170, 170)
    a1.set_ylim(-150, 190)
    a1.set_aspect("equal")
    a1.grid(True, lw=0.3)
    a1.set_xlabel("x (mm)")
    a1.set_ylabel("y (mm)")
    a1.set_title("plan section z_S %.2f (upper T-nut slot line): wedges, M6 x 16 into C and A / B\ngreen o: head in the void; red square: D11 counterbore through the hypotenuse   view direction -Z   up: +Y" % zsl, fontsize=9)
    xw = -30.0 - 4.0
    section(a2, S["node_wedge_acute_a"], V(xw, 0, 0), V(0, 1, 0), Z, V(-1, 0, 0), "node_wedge_acute_a")
    a2.set_xlim(40, 165)
    a2.set_ylim(15, 90)
    a2.set_xlabel("y (mm)")
    a2.set_ylabel("z_S (mm)")
    finish(fig, a2, "acute wedge a, section x = %.1f (C-leg wall 8):\n4 x M6 at 35 / 85 from the corner, slot lines" % xw,
           "R5_node_wedge.png", "-X (section), -Z (plan)", "+Z (section), +Y (plan)")


try:
    main()
    print("RENDER_OK", flush=True)
except BaseException:
    import traceback
    traceback.print_exc()
    print("RENDER_FAIL", flush=True)
    os._exit(1)
