"""DN 63 (z) named exception: Quinn's layout solids of the handed leg parts (load cell, its foot, seat, seat leg, clamps, carrier wall, descent arm, stop, stop post) are
drawn with legs a and c on the other side of the column than leg b (research/quinn/, read only). Sean's ruling makes all three legs copies of leg b, so every probe and
test that compares a built part with one of these Quinn solids reads leg b's solid rotated onto a and c instead. Pure python (json records); `apply_shapes` takes the
FreeCAD module for the STEP shapes. Quinn ids: leg a of the three descent families has no suffix (descent_arm, descent_stop, descent_stop_post)."""
import copy
import math

COL = {"a": 150.0, "b": 30.0, "c": 270.0}      # step8col.COL
FAMILIES = ("loadcell", "loadcell_foot", "loadcell_seat", "loadcell_seat_leg", "loadcell_clamp", "loadcell_clamp_low", "bracket_anchor",
            "descent_arm", "descent_stop", "descent_stop_post")
# Quinn boxes that are the same in every column frame; only their world bounding boxes differ by leg. A built part that is leg b's part rotated (top_guide: one saw cut in the
# column frame, DN 63 (z)) is judged against leg b's envelope rotated, not against the bounding box of Quinn's rotated box. JSON bbox only (apply_json(..., envelope=True)).
ENVELOPE_FAMILIES = ("guide", "bracket_guide", "stop_sleeve", "home_switch")
UNSUFFIXED_A = {"descent_arm", "descent_stop", "descent_stop_post"}
CITE = "DN 63 (z)"


def qid(fam, x):
    return fam if (x == "a" and fam in UNSUFFIXED_A) else f"{fam}_{x}"


def replaced(envelope=False):
    """{Quinn id of leg a or c: (Quinn id of leg b, rotation in degrees from b onto that leg)}; `envelope` adds ENVELOPE_FAMILIES."""
    return {qid(f, x): (qid(f, "b"), COL[x] - COL["b"]) for f in FAMILIES + (ENVELOPE_FAMILIES if envelope else ()) for x in "ac"}


def _rot_bbox(b, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    pts = [(x * c - y * s, x * s + y * c) for x in (b[0], b[3]) for y in (b[1], b[4])]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return [min(xs), min(ys), b[2], max(xs), max(ys), b[5]]


def apply_json(solids, envelope=False):
    """solids: {id: record} of one pose (step8lib.quinn). Returns a copy in which leg a and c records of FAMILIES are leg b's record rotated onto the leg
    (bbox = box of the rotated corners, col_box and obb of leg b, `leg_copy` = CITE)."""
    out = dict(solids)
    for new, (src, deg) in replaced(envelope).items():
        if new in solids and src in solids:
            r = copy.deepcopy(solids[src])
            r["id"] = new
            r["bbox"] = _rot_bbox(r["bbox"], deg)
            r["axis_theta"] = solids[new].get("axis_theta", r.get("axis_theta"))
            if r.get("col_box"):
                leg = "a" if new in UNSUFFIXED_A else new.rsplit("_", 1)[-1]
                r["col_box"] = dict(r["col_box"], col=leg, theta=int(COL[leg]))
            r["leg_copy"] = CITE
            out[new] = r
    return out


def apply_shapes(shapes, App):
    """shapes: {Quinn id: Part shape} (in place): leg a and c shapes of FAMILIES become leg b's shape rotated about the jig axis."""
    for new, (src, deg) in replaced().items():
        if src in shapes:
            s = shapes[src].copy()
            s.rotate(App.Vector(0, 0, 0), App.Vector(0, 0, 1), deg)
            shapes[new] = s
    return shapes
