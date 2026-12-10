"""Batch B1a helper (Step 8.75.11, single use, foot_saddle). Imports step8pd; the PolarPattern helper moved to step8pd.PartBuild.polar."""
import step8pd as pd


def off_vertical(body, plane, cx, cy, v=0.0, n=0.0, az=0.0):
    """AttachmentOffset for a sketch on the XZ or YZ Origin plane of a Body: the sketch is first set up as pd.sketch would (origin v up the plane, n along the
    plane normal), then the whole sketch is turned az degrees about the vertical axis through the Body-frame point (cx, cy)."""
    import FreeCAD as App
    p0 = [f for f in body.Origin.OriginFeatures if f.Role == plane + "_Plane"][0].Placement
    g = App.Placement(pd.V(cx, cy, 0.0), App.Rotation()).multiply(App.Placement(pd.V(), App.Rotation(pd.V(0, 0, 1), az)))
    return p0.inverse().multiply(g).multiply(p0).multiply(App.Placement(pd.V(0.0, v, n), App.Rotation()))

