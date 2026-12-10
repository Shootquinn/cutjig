"""Batch B2a helper extension for step8pd (candidate for step8pd): upward drilling from a bottom face.
Hole and Pocket cut toward -normal of the sketch. A hole drilled up from the underside of a part needs a sketch whose normal points down:
off_flip_x() turns an XY-plane sketch over about the sketch x axis (normal -z, sketch y = -t of the column frame, x unchanged)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402


def off_flip_x(u=0.0, v=0.0, n=0.0):
    """AttachmentOffset for a sketch turned over by 180 deg about the sketch x axis: normal reversed, sketch y reversed, x unchanged. (u, v, n) as pd.off."""
    import FreeCAD as App
    return App.Placement(pd.V(u, v, n), App.Rotation(pd.V(1, 0, 0), 180.0))


def _global_baked(sh, body):
    """Feature shape into the jig frame: its own Placement, then the Body.Placement (a PartDesign feature Shape is in the Body frame)."""
    c = pd._baked(sh)
    c = c.copy()
    c.transformShape(body.Placement.toMatrix())
    return c


def direction_problems_global(f):
    """step8pd.direction_problems with the feature shapes taken to the jig frame. step8pd (and tests/probes/probe_step8_fcstd.py) compare a Body-frame feature
    shape with the GLOBAL sketch placement (sketch.getGlobalPlacement includes Body.Placement): exact for Bodies with identity Placement and for rotations about z
    with sketch normals along z; wrong for a sketch normal in the plane of the rotation (YZ or XZ sketch under a column azimuth), where the half-space test reads
    a false 'wrong side'. Candidate fix for step8pd and the probe."""
    kind = f.TypeId.split("::")[-1]
    sk = f.Profile[0] if isinstance(f.Profile, (list, tuple)) else f.Profile
    body = f.getParentGeoFeatureGroup()
    gp = sk.getGlobalPlacement()
    n = gp.Rotation.multVec(pd.V(0, 0, 1))
    o = gp.Base
    sg = 1.0 if kind == "Pad" else -1.0
    d = pd.V(n.x * sg, n.y * sg, n.z * sg)
    out = []
    if f.Reversed:
        out.append("Reversed is set")
    if (f.SideType != "One side") if "SideType" in f.PropertiesList else getattr(f, "Midplane", False):
        out.append("Midplane / symmetric side type is set")
    fs = _global_baked(f.Shape, body)
    base = _global_baked(f.BaseFeature.Shape, body) if getattr(f, "BaseFeature", None) is not None and not f.BaseFeature.Shape.isNull() else None
    if kind == "Pad":
        ch = fs.cut(base) if base is not None else fs
        dv = fs.Volume - (base.Volume if base is not None else 0.0)
    else:
        ch = base.cut(fs)
        dv = fs.Volume - base.Volume
    vs = [(v.Point - o).dot(d) for v in ch.Vertexes]
    if not vs or min(vs) < -pd.HS_TOL:
        out.append(f"changed solid is not on the nominal side of the sketch plane (min {min(vs) if vs else None})")
    if (dv <= 0) if kind == "Pad" else (dv >= 0):
        out.append(f"dV {dv:.6g} has the wrong sign")
    return out


def install():
    """Replace step8pd.direction_problems by the jig-frame version for this process (call first in main)."""
    pd.direction_problems = direction_problems_global
