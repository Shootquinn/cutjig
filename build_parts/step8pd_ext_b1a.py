"""Batch B1a helpers (Step 8.75.11), candidates for step8pd. Imports step8pd; step8pd.py itself is unchanged.
Why no Body.Placement here: step8pd.direction_problems (and tests/probes/probe_step8_fcstd.feature_rec) read the changed solid from the feature Shape, which FreeCAD keeps in the
Body-local frame, and compare it with the GLOBAL sketch normal and origin. That agrees when the Body placement only turns about z and the sketch normal is vertical (the pilot
column parts); a vertical sketch in a turned or shifted Body reads on the wrong side. A part with vertical sketches off the jig axis therefore keeps an identity Body.Placement
and carries its position in the sketch AttachmentOffset."""
import step8pd as pd


def off_vertical(body, plane, cx, cy, v=0.0, n=0.0, az=0.0):
    """AttachmentOffset for a sketch on the XZ or YZ Origin plane of an identity-placement Body: the sketch is first set up as pd.sketch would (origin v up the plane, n along the
    plane normal), then the whole sketch is turned az degrees about the vertical axis through the world point (cx, cy)."""
    import FreeCAD as App
    p0 = [f for f in body.Origin.OriginFeatures if f.Role == plane + "_Plane"][0].Placement
    g = App.Placement(pd.V(cx, cy, 0.0), App.Rotation()).multiply(App.Placement(pd.V(), App.Rotation(pd.V(0, 0, 1), az)))
    return p0.inverse().multiply(g).multiply(p0).multiply(App.Placement(pd.V(0.0, v, n), App.Rotation()))


def polar_pattern(pb, body, original, label, occurrences, axis_sketch, angle=360.0):
    """PartDesign::PolarPattern of one Pad / Pocket about the normal axis (N_Axis) of a plan sketch whose origin sits on the pattern axis; occurrences and angle are the edit handles."""
    f = body.newObject("PartDesign::PolarPattern", label)
    f.Originals = [original]
    f.Axis = (axis_sketch, ["N_Axis"])
    f.Angle = angle
    f.Occurrences = occurrences
    f.Refine = True
    body.Tip = f                      # newObject on a pattern leaves the Tip on the original; later features would be inserted before the pattern
    return pb._done(f)
