"""Step 12.7 lane 2 (Drive) helpers: jackscrew, top guide and lift stack on the column +t side face (params jig2.drive, research/quinn/cr_scratch/top_frame_alt/study.md
section 3). Runs under freecadcmd. Each Body is built in the column frame (s radial = x, t tangential = y, z_S) with identity placement, then its Placement is set to
the column azimuth, so the Body Shape is in the jig frame. Sketch faces (fillet arcs) through te_6a_common.Build; cross holes as PartDesign::Boolean tools.
Records: parts_cache/step8/<part>.json in the step8 shape (instances id / valid / solids / volume_mm3 / bbox, fixed parts) plus output/step8/<part>.step."""
import json
import math
import os
import pathlib
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
ROOT = pathlib.Path(HERE).parent
os.environ["STEP8_PD_DIR"] = str(ROOT / "parts_cache" / "step8")
import step8pd as pd  # noqa: E402
import te_6a_common as C6  # noqa: E402
import step8col as COLS  # noqa: E402

B = C6.B
L = pd.L
COL = COLS.COL
S_AX, T_AX = 311.0, 70.0
EDGE, JUNC = 1.0, 5.0


def params():
    return L.params()


def g(p, k):
    return L.G(p, k)


def V(x=0.0, y=0.0, z=0.0):
    return pd.V(x, y, z)


def face(pts, radii):
    import Part
    return Part.Face(C6.fillet_wire_xy(pts, radii))


def circles(cs):
    """Compound of circular faces [(x, y, d)] (one sketch, several closed profiles)."""
    import Part
    return Part.makeCompound([Part.Face(Part.Wire(Part.makeCircle(d / 2.0, V(x, y, 0)))) for x, y, d in cs])


def zcyl(s, t, d, z0, z1):
    import Part
    return Part.makeCylinder(d / 2.0, z1 - z0, V(s, t, z0))


def tcyl(s, z, d, t0, t1):
    import Part
    return Part.makeCylinder(d / 2.0, t1 - t0, V(s, t0, z), V(0, 1, 0))


def scyl(t, z, d, s0, s1):
    import Part
    return Part.makeCylinder(d / 2.0, s1 - s0, V(s0, t, z), V(1, 0, 0))


def xy(z):
    return pd.off(0, 0, z)


def xy_down(z):
    """XY sketch at height z turned over: normal -z, so a Pad grows downward and a Pocket cuts upward."""
    return pd.off(0, 0, z, flip=True)


def flipped(f):
    """A face drawn in (x, y) mirrored in x, for a flipped sketch (flip turns the sketch x axis over)."""
    import FreeCAD as App
    m = App.Matrix()
    m.A11 = -1.0
    return f.transformGeometry(m)


class Inst:
    """One Body built in the column frame."""

    def __init__(self, pb, iid, ref=None):
        self.iid = iid
        self.b = pb.body(iid)
        self.bd = C6.Build(pb, self.b)

    def edge_z(self, label, z, r=EDGE, outline=False):
        """Edge break on the edges lying in the plane z (top or bottom face); outline=True leaves the hole circles sharp."""
        def pred(e):
            bb = e.BoundBox
            return abs(bb.ZMin - z) < 1e-4 and abs(bb.ZMax - z) < 1e-4 and not (outline and e.isClosed())
        return self.bd.fillet(label, r, pred)


def finish(pb, insts, azim):
    """Feature lists from the landed steps, Body Placement = column azimuth, save (no reference: each Body is checked valid / one solid)."""
    for x, ins in insts.items():
        pb.features[ins.iid] = list(ins.bd.feats)
        ins.b.Placement = pd.azimuth(azim[x])
    pb.doc.recompute()
    return pb.save()


def new_build(part, ids):
    import FreeCAD as App
    pb = pd.PartBuild(part, {i: [] for i in ids})
    if pb.path.is_file() and not pd.REBUILD:
        raise RuntimeError(f"{pb.path} exists: STEP8_PD_REBUILD=1 authorizes the overwrite")
    pb.doc = App.newDocument(part)
    return pb


def write_record(part, meta, ids):
    """parts_cache/step8/<part>.json from the saved FCStd (Body Shapes in the jig frame) and output/step8/<part>.step."""
    import FreeCAD as App
    import Import
    import Part
    path = pd.PART_DIR / f"{part}.FCStd"
    doc = App.openDocument(str(path))
    try:
        objs = {o.Label: o for o in doc.Objects if o.TypeId == "PartDesign::Body"}
        rows = []
        for iid in ids:
            sh = Part.getShape(objs[iid]).copy()
            bb = sh.optimalBoundingBox(True, False)
            rows.append({"id": iid, "valid": bool(sh.isValid()), "solids": len(sh.Solids), "volume_mm3": round(sh.Volume, 3),
                         "bbox": [round(v, 3) for v in (bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax)]})
        out = ROOT / "output" / "step8" / f"{part}.step"
        Import.export([objs[i] for i in ids], str(out))
    finally:
        App.closeDocument(doc.Name)
    m = dict(meta)
    m.update({"part": part, "step": f"output/step8/{part}.step", "instances": rows})
    (pd.PART_DIR / f"{part}.json").write_text(json.dumps(m, indent=1), encoding="utf-8")
    print(f"DRIVE2_RECORD_OK {part} {len(rows)} instances valid {[r['valid'] for r in rows]}", flush=True)
    return m
