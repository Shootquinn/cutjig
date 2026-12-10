"""Lane C2 renders (freecadcmd, repo root; read-only on the FCStds): output/topend/renders/c2_<part>.png per part, c2_mesh_drill_090.png and
c2_mesh_iris_090.png (gear sector and pinion at the drawn phase), c2_race_section.png (both bodies cut on the plane x = 0, race grooves and balls zone).
c2_te_pinion_<set>.png: one pinion (azimuth 90) with its stub shaft and any te_cross_pin solid on its pin axis: toe-end view and three sections
(normal to the axis through the D bore; the axis plane holding the flat normal; the axis plane holding the cross-pin axis).
Matplotlib shaded tessellation: freecadcmd has no GUI.
Env C2_RENDER_ONLY: comma list of parts, pinion, mesh, race (default all). Designer fix 5: C2_RENDER_ONLY=pinion,mesh."""
import json
import math
import os
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from mpl_toolkits.mplot3d.art3d import Poly3DCollection  # noqa: E402

ROOT = pathlib.Path(os.getcwd())
CACHE = ROOT / "parts_cache" / "topend"
RDIR = ROOT / "output" / "topend" / "renders"
MINE = ("te_drill_flange", "te_iris_bevel", "te_pinion_drill", "te_pinion_iris")
LIGHT = (0.4, -0.5, 0.75)
ONLY = set((os.environ.get("C2_RENDER_ONLY") or "parts,pinion,mesh,race").split(","))
GREY, PIN = "#8a8f96", "#202020"
COL = {"te_drill_flange": "#3a3f47", "te_iris_bevel": "#55606e", "te_pinion_drill": "#b5651d", "te_pinion_iris": "#c98b2f"}


def shapes_of(pid):
    import FreeCAD as App
    import Part
    doc = App.openDocument(str(CACHE / f"{pid}.FCStd"))
    try:
        return {o.Label: Part.getShape(o).copy() for o in doc.Objects if o.TypeId == "PartDesign::Body"}
    finally:
        App.closeDocument(doc.Name)


def add(ax, sh, col, defl):
    pts, tri = sh.tessellate(defl)
    rgb = [int(col[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    polys, cols = [], []
    for t in tri:
        P = [pts[i] for i in t]
        n = (P[1] - P[0]).cross(P[2] - P[0])
        s = abs((n.x * LIGHT[0] + n.y * LIGHT[1] + n.z * LIGHT[2]) / (n.Length or 1.0))
        polys.append([(q.x, q.y, q.z) for q in P])
        cols.append([c * (0.3 + 0.7 * s) for c in rgb])
    ax.add_collection3d(Poly3DCollection(polys, facecolors=cols, edgecolors="none"))


def frame(ax, bb, title, elev=28, azim=-60):
    c = [(bb.XMin + bb.XMax) / 2, (bb.YMin + bb.YMax) / 2, (bb.ZMin + bb.ZMax) / 2]
    h = max(bb.XLength, bb.YLength, bb.ZLength) / 2 * 1.05
    ax.set_xlim(c[0] - h, c[0] + h)
    ax.set_ylim(c[1] - h, c[1] + h)
    ax.set_zlim(c[2] - h, c[2] + h)
    ax.set_box_aspect((1, 1, 1))
    ax.view_init(elev=elev, azim=azim)
    ax.set_xlabel("x_F")
    ax.set_ylabel("y_F")
    ax.set_zlabel("z_F")
    ax.set_title(title, fontsize=9)


def others_on(P, pids):
    """Shapes of other parts' instances whose bbox meets the pinion bbox (stub shaft, cross pin)."""
    out = []
    for pid in pids:
        if not (CACHE / f"{pid}.FCStd").is_file():
            continue
        for iid, s in shapes_of_any(pid).items():
            if s.BoundBox.intersect(P.BoundBox):
                out.append((pid, iid, s))
    return out


def shapes_of_any(pid):
    import FreeCAD as App
    import Part
    doc = App.openDocument(str(CACHE / f"{pid}.FCStd"))
    try:
        return {o.Label: Part.getShape(o).copy() for o in doc.Objects
                if o.TypeId == "PartDesign::Body" or (o.TypeId == "Part::Feature" and not o.getParentGeoFeatureGroup() and not o.InList)}
    finally:
        App.closeDocument(doc.Name)


def section(ax, shapes, n, O, e1, e2, title):
    """Slice each (shape, colour) with the plane (normal n through O); plot in (e1, e2) coordinates."""
    for shp, col in shapes:
        try:
            wires = shp.slice(n, n.dot(O))
        except Exception:  # noqa: BLE001
            continue
        for w in wires:
            for e in w.Edges:
                pts = e.discretize(Number=60)
                ax.plot([(q - O).dot(e1) for q in pts], [(q - O).dot(e2) for q in pts], "-", lw=0.9, color=col)
    ax.set_aspect("equal")
    ax.grid(True, lw=0.3)
    ax.set_title(title, fontsize=8)


def pinion_sheet(pid, P, rec_inst):
    """Toe-end view and three sections of one pinion instance with its stub and pin."""
    import FreeCAD as App
    V = App.Vector
    O = V(*rec_inst["spin_axis"][0])
    u = V(*rec_inst["spin_axis"][1])
    w1, w2 = V(*rec_inst["w1"]), V(*rec_inst["w2"])
    rec = json.loads((CACHE / f"{pid}.json").read_text(encoding="utf-8"))
    db = rec["record"]["d_bore"]
    pin = rec["record"]["cross_pin"]
    oth = others_on(P, ("te_stub_shaft", "te_cross_pin"))
    sh_list = [(P, COL[pid])] + [(s, PIN if p == "te_cross_pin" else GREY) for p, _, s in oth]
    fig = plt.figure(figsize=(13, 10))
    ax = fig.add_subplot(221, projection="3d")
    add(ax, P, COL[pid], 0.03)
    for p, _, s in oth:
        add(ax, s, PIN if p == "te_cross_pin" else GREY, 0.03)
    bb = P.BoundBox
    c = bb.Center
    h = max(bb.XLength, bb.YLength, bb.ZLength) / 2 * 1.05
    ax.set_xlim(c.x - h, c.x + h); ax.set_ylim(c.y - h, c.y + h); ax.set_zlim(c.z - h, c.z + h)
    ax.set_box_aspect((1, 1, 1))
    az = math.degrees(math.atan2(-u.y, -u.x))
    ax.view_init(elev=12, azim=az)
    ax.set_title(f"{rec_inst['id']} from the toe end: D bore, flat normal +z_F; stub grey; pins {sum(1 for p, _, _ in oth if p == 'te_cross_pin')}", fontsize=8)
    a_mid = (db["a0"] + db["a1"]) / 2
    ax2 = fig.add_subplot(222)
    section(ax2, sh_list, u, O + u * a_mid, w2, w1, f"section normal to the axis at a {a_mid:.2f}: D bore (flat q {db['q_flat']:.2f}, bore r {db['bore_r']:.2f}), stub D, 16 teeth; up = w1")
    ax3 = fig.add_subplot(223)
    section(ax3, sh_list, w2, O, u, w1, f"axis plane (u, w1): flat a {db['a0']:.3f} to {db['a1']:.2f} on the +z_F side, hub to a 177.33; x = a, up = w1")
    ax3.set_xlim(130, 185)
    ax4 = fig.add_subplot(224)
    section(ax4, sh_list, w1, O, u, w2, f"axis plane (u, w2): Ø{pin['d']} cross-pin hole at a {pin['a']} along w2 (t), hub and stub; x = a")
    ax4.set_xlim(130, 185)
    fig.suptitle(f"{pid} (CF-PC, {rec['mass_kg']} kg for 3): torque through the D bore over the tooth band; Ø3 pin locates axially", fontsize=10)
    fig.tight_layout()
    fig.savefig(RDIR / f"c2_{pid}.png", dpi=120)
    plt.close(fig)


def main():
    import FreeCAD as App
    import Part
    V = App.Vector
    RDIR.mkdir(parents=True, exist_ok=True)
    sh = {pid: shapes_of(pid) for pid in MINE}
    for pid in [x for x in MINE if ("parts" in ONLY and "pinion" not in x) or ("pinion" in ONLY and "pinion" in x)]:
        rec = json.loads((CACHE / f"{pid}.json").read_text(encoding="utf-8"))
        if "pinion" in pid:
            ri = next(i for i in rec["instances"] if i["id"].endswith("_090"))
            pinion_sheet(pid, sh[pid][ri["id"]], ri)
            print("render", pid, flush=True)
            continue
        fig = plt.figure(figsize=(8, 7))
        ax = fig.add_subplot(111, projection="3d")
        bb = None
        for iid, s in sh[pid].items():
            add(ax, s, COL[pid], 0.3 if pid in ("te_drill_flange", "te_iris_bevel") else 0.1)
            bb = s.BoundBox if bb is None else bb.united(s.BoundBox)
        elev = -30 if pid == "te_drill_flange" else 30
        frame(ax, bb, f"{pid} ({len(sh[pid])} inst, {rec['material']}, {rec['mass_kg']} kg) z_F {bb.ZMin:.2f} to {bb.ZMax:.2f}", elev=elev)
        fig.savefig(RDIR / f"c2_{pid}.png", dpi=120)
        plt.close(fig)
        print("render", pid, flush=True)
    # mesh close-ups at the 90 deg pinions
    for s_, gear in ((("drill", "te_drill_flange"), ("iris", "te_iris_bevel")) if "mesh" in ONLY else ()):
        G = list(sh[gear].values())[0]
        z0 = G.BoundBox.ZMin
        clip = Part.makeBox(90, 70, 80, V(-45, 110, z0 - 25))
        gs = G.common(clip)
        P = sh[f"te_pinion_{s_}"][f"te_pinion_{s_}_090"]
        fig = plt.figure(figsize=(8, 7))
        ax = fig.add_subplot(111, projection="3d")
        add(ax, gs, COL[gear], 0.05)
        add(ax, P, COL[f"te_pinion_{s_}"], 0.05)
        for p_, _, o_ in others_on(P, ("te_stub_shaft", "te_cross_pin")):
            add(ax, o_, PIN if p_ == "te_cross_pin" else GREY, 0.05)
        bb = gs.BoundBox
        bb.add(P.BoundBox)
        frame(ax, bb, f"{s_} set: {gear} sector, te_pinion_{s_}_090 (D bore) with stub and pin, drawn phase, least flank 0.1161", elev=-25 if s_ == "drill" else 25, azim=-35)
        fig.savefig(RDIR / f"c2_mesh_{s_}_090.png", dpi=120)
        plt.close(fig)
        print("render mesh", s_, flush=True)
    # race half-section on x = 0, y > 0
    if "race" in ONLY:
        fig, ax = plt.subplots(figsize=(9, 5))
        for gear in ("te_drill_flange", "te_iris_bevel"):
            G = list(sh[gear].values())[0]
            for w in G.slice(V(1, 0, 0), 0.0):
                for e in w.Edges:
                    pts = e.discretize(Number=40)
                    if min(q.y for q in pts) > 100:
                        ax.plot([q.y for q in pts], [q.z for q in pts], "-", lw=0.8, color=COL[gear])
        th = [i * 2 * math.pi / 72 for i in range(73)]
        ax.plot([151 + 6.35 * math.cos(t) for t in th], [13.480256 + 6.35 * math.sin(t) for t in th], "-", color="#888", lw=0.8)
        ax.set_aspect("equal")
        ax.set_xlim(100, 175)
        ax.set_xlabel("y_F at x_F 0 (r)")
        ax.set_ylabel("z_F")
        ax.set_title("C2 race: drill flange (lower V, apex 151.00, 4.50) and iris bevel (upper V, apex 151.00, 22.46); ball Ø12.70 drawn", fontsize=8)
        fig.savefig(RDIR / "c2_race_section.png", dpi=150)
        plt.close(fig)
    print("C2_RENDER_OK", flush=True)


try:
    main()
except BaseException:
    import traceback
    traceback.print_exc()
    print("C2_RENDER_FAIL", flush=True)
