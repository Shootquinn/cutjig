"""Step 8.75 B5a extension helpers for step8pd (single use, wingnut): a sketch placed by a global frame. The PolarPattern helper moved to step8pd.PartBuild.polar.
Run under freecadcmd, on the PartBuild of build_parts/step8pd.py."""
import math


def frame(origin, xdir, ydir):
    """Placement whose origin is `origin` and whose x and y axes are `xdir`, `ydir` (jig frame); the normal is x cross y."""
    import FreeCAD as App
    x = App.Vector(*xdir)
    x.normalize()
    y = App.Vector(*ydir)
    y.normalize()
    z = x.cross(y)
    o = App.Vector(*origin)
    return App.Placement(App.Matrix(x.x, y.x, z.x, o.x, x.y, y.y, z.y, o.y, x.z, y.z, z.z, o.z, 0, 0, 0, 1))


def radial_frame(az_deg, r, z):
    """Sketch frame for a feature that runs radially at azimuth `az_deg`: origin at radius r and height z, normal = the outward radial direction.
    The sketch x axis is the jig z axis (a circle's seam line there, the same seam as Part.makeCylinder(..., axis along +x) after turning it to the azimuth:
    equal seams give equal face parametrisation and equal volume integrals), y = -(counter-clockwise tangent)."""
    a = math.radians(az_deg)
    return frame((r * math.cos(a), r * math.sin(a), z), (0.0, 0.0, 1.0), (math.sin(a), -math.cos(a), 0.0))


def sketch_at(pb, body, label, plane, placement):
    """Sketch on the Origin plane `plane` of the Body with the AttachmentOffset that puts it at the global (Body-frame) `placement`.
    The offset is the 6-number edit handle of the sketch position."""
    o = [f for f in body.Origin.OriginFeatures if f.Role == plane + "_Plane"][0]
    return pb.sketch(body, label, plane, o.Placement.inverse().multiply(placement))

