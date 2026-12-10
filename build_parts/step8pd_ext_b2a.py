"""Batch B2a helper extension for step8pd (single use, descent_post): upward drilling from a bottom face. The jig-frame direction check moved into step8pd.direction_problems.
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

