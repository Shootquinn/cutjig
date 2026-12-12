"""Step 12.6.4 lane B2 helpers for build_parts/pd_te_<part>.py (rod, iris flange, carrier ring, pins, dowels, washers, bushings, retainers, heads).
Runs under freecadcmd. Imported by each pd_te_ script after it sets STEP8_PD_DIR to parts_cache/topend, so step8pd.PartBuild writes there.

  mk_ref_*      OCCT reference solids in z_F (the PartBuild save() check compares each Body with its reference: xor 1e-5, centre of mass 1e-3)
  write_record  reopens the saved FCStd and writes parts_cache/topend/<part>.json from the stored shapes (volume, bbox, solids, valid per instance)
  DENSITY       g/cm3 for mass_kg (ASSUMED catalogue values; key proposal te_mass.* in step12.6.4_key_proposals_b2.md)"""
import contextlib
import json
import math
import os
import pathlib
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
os.environ.setdefault("STEP8_PD_DIR", str(pathlib.Path(HERE).parent / "parts_cache" / "topend"))
import step8pd as pd  # noqa: E402
import common  # noqa: E402

DENSITY = {"PETG": 1.27, "steel": 7.85, "aluminium": 2.70, "sintered bronze": 7.0, "PTFE": 2.20}   # g/cm3, ASSUMED (catalogue)


def params():
    return pd.L.params()


def g(p, k):
    return common.get(p, k)


def V(x=0.0, y=0.0, z=0.0):
    return pd.V(x, y, z)


def polar(r, deg):
    a = math.radians(deg)
    return r * math.cos(a), r * math.sin(a)


def placement_xy(x, y, rot_deg=0.0, z=0.0):
    import FreeCAD as App
    return App.Placement(V(x, y, z), App.Rotation(V(0, 0, 1), rot_deg))


# ------------------------------------------------------------------ reference solids (OCCT, z_F)
def cyl_z(r, z0, z1, x=0.0, y=0.0):
    import Part
    return Part.makeCylinder(r, z1 - z0, V(x, y, z0), V(0, 0, 1))


def annulus_z(r_in, r_out, z0, z1, x=0.0, y=0.0):
    return cyl_z(r_out, z0, z1, x, y).cut(cyl_z(r_in, z0, z1, x, y))


def cyl_radial(d, r0, r1, z, deg):
    """Cylinder of diameter d along the radial line at azimuth deg, from radius r0 to r1, axis height z."""
    import Part
    a = math.radians(deg)
    u = V(math.cos(a), math.sin(a), 0)
    return Part.makeCylinder(d / 2.0, r1 - r0, V(u.x * r0, u.y * r0, z), u)


def cyl_x(d, x0, x1, y, z):
    import Part
    return Part.makeCylinder(d / 2.0, x1 - x0, V(x0, y, z), V(1, 0, 0))


def hex_prism(af, z0, z1, rot_deg=0.0, x=0.0, y=0.0):
    """Hex prism, across flats af; rot_deg = azimuth of the first corner."""
    import Part
    R = af / 2.0 / math.cos(math.radians(30))
    pts = [V(x + R * math.cos(math.radians(rot_deg + 60 * k)), y + R * math.sin(math.radians(rot_deg + 60 * k)), z0) for k in range(6)]
    w = Part.makePolygon(pts + [pts[0]])
    return Part.Face(w).extrude(V(0, 0, z1 - z0))


def hex_pts(af, rot_deg=0.0):
    R = af / 2.0 / math.cos(math.radians(30))
    out = []
    for k in range(6):
        a = math.radians(rot_deg + 60 * k)
        x, y = R * math.cos(a), R * math.sin(a)
        out.append((0.0 if abs(x) < 1e-9 else x, 0.0 if abs(y) < 1e-9 else y))
    return out


def solid(sh):
    return sh.Solids[0] if len(sh.Solids) == 1 else sh


# ------------------------------------------------------------------ build steps shared by the scripts
def preflight_refs(pb, feats, refs):
    """Ref solids kept for the save() check. The preflight_check call itself sits in each script's main() (TE-B11 / F-14 reads it there)."""
    pb.refs = dict(refs)


@contextlib.contextmanager
def dup_labels():
    """FreeCAD DuplicateLabels on while building, so every Body of a part carries the same feature labels (TE-B6); the user preference is restored."""
    import FreeCAD as App
    pg = App.ParamGet("User parameter:BaseApp/Preferences/Document")
    old = pg.GetBool("DuplicateLabels", False)
    pg.SetBool("DuplicateLabels", True)
    try:
        yield
    finally:
        pg.SetBool("DuplicateLabels", old)


def lab(f, label):
    """Set the feature Label with spaces (body.newObject turns spaces into underscores); FreeCAD appends 001.. on repeats across Bodies."""
    f.Label = label
    return f


def new_doc(pb):
    import FreeCAD as App
    pb.doc = App.newDocument(pb.part)
    return pb.doc


def hole_feature(pb, body, sk, dia, label, depth=None, csk=None):
    """PartDesign::Hole at every circle centre of sk, cutting along -normal. depth None = through all; csk = (diameter at the face, included angle)."""
    f = pb._feat(body, "PartDesign::Hole", label, sk)
    f.Threaded = False
    f.Reversed = False
    f.Diameter = dia
    f.DrillPoint = "Flat"
    if depth is None:
        f.DepthType = "ThroughAll"
    else:
        f.DepthType, f.Depth = "Dimension", depth
    if csk:
        f.HoleCutType = "Countersink"
        f.HoleCutDiameter = csk[0]
        f.HoleCutCountersinkAngle = csk[1]
    f.Refine = True
    return pb._done(f)


def sphere_feature(pb, body, radius, label):
    f = body.newObject("PartDesign::AdditiveSphere", label)
    f.Radius = radius
    pb.doc.recompute()
    if "Invalid" in f.State or f.Shape.isNull():
        raise RuntimeError(f"feature {label} failed")
    return f


def build_ops(pb, inst):
    """inst: {"id", "placement" (x, y, rot_deg) or None, "ops": [op]}; op: {"label", "kind" pad|pocket|hole|revolve|sphere, "plane", "off" (off() kwargs),
    "circles" [(cx, cy, d, name)], "poly" [(u, v)], "axes", "len", "dia", "depth", "csk", "radius"}. Sketch labels are <Label>Sketch with spaces removed."""
    pl = inst.get("placement")
    b = pb.body(inst["id"], placement_xy(*pl) if pl else None)
    for op in inst["ops"]:
        lb = op["label"]
        if op["kind"] == "sphere":
            lab(sphere_feature(pb, b, op["radius"], lb.replace(" ", "_")), lb)
            continue
        sk = pb.sketch(b, "".join(w.capitalize() for w in lb.split()) + "Sketch", op.get("plane", "XY"), pd.off(**op.get("off", {})))
        for (cx, cy, d, nm) in op.get("circles", []):
            pb.circle(sk, cx, cy, d, nm)
        if op.get("poly"):
            pb.poly(sk, op["poly"], "p", op.get("axes", ("x", "y")))
        k = op["kind"]
        if k == "pad":
            f = pb.pad(b, sk, op["len"], lb.replace(" ", "_"))
        elif k == "pocket":
            f = pb.pocket(b, sk, op["len"], lb.replace(" ", "_"))
        elif k == "revolve":
            f = pb.revolve(b, sk, lb.replace(" ", "_"))
        elif k == "hole":
            f = hole_feature(pb, b, sk, op["dia"], lb.replace(" ", "_"), op.get("depth"), op.get("csk"))
        else:
            raise ValueError(k)
        lab(f, lb)
    return b


def write_record(part, meta, path=None):
    """meta: module, make, material, rotates, features, record (dims), print_round (printed only), extra per-part fields; instance extras in
    meta['instance_extra'][iid]. Shapes and numbers come from the saved FCStd (Body Shape or Part::Feature Shape, global)."""
    import FreeCAD as App
    import Part
    path = pathlib.Path(path or pd.PART_DIR / f"{part}.FCStd")
    doc = App.openDocument(str(path))
    try:
        objs = {o.Label: o for o in doc.Objects if o.TypeId == "PartDesign::Body" or (o.TypeId == "Part::Feature" and not o.getParentGeoFeatureGroup())}
        insts, vol = [], 0.0
        for iid in meta["ids"]:
            sh = Part.getShape(objs[iid]).copy()
            b = sh.optimalBoundingBox(True, False)   # tight box (R-B6-7)
            row = {"id": iid, "valid": bool(sh.isValid()), "solids": len(sh.Solids), "volume_mm3": round(sh.Volume, 3),
                   "bbox": [round(v, 3) for v in (b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax)]}
            row.update((meta.get("instance_extra") or {}).get(iid, {}))
            insts.append(row)
            vol += sh.Volume
    finally:
        App.closeDocument(doc.Name)
    rho = DENSITY.get(meta["material"]) or DENSITY[meta["mass_material"]]
    rec = {"module": meta["module"], "part": part, "make": meta["make"], "material": meta["material"], "moves": True, "rotates": meta["rotates"],
           "frame": "z_F", "features": meta["features"], "mass_kg": round(vol * rho * 1e-6, 4), "volume_mm3": round(vol, 3),
           "bbox": [round(min(i["bbox"][k] for i in insts), 3) for k in range(3)] + [round(max(i["bbox"][k] for i in insts), 3) for k in range(3, 6)],
           "density_g_cm3": rho, "step": f"output/topend/{part}.step", "record": meta.get("record", {}), "instances": insts}
    rec["rotates_axis"] = meta.get("rotates_axis", [[0.0, 0.0, 0.0], [0.0, 0.0, 1.0]])   # z_F axis: every B2 part turns with the drill or a carrier about z_F
    if meta["make"] == "print":
        rec["print_round"] = meta["print_round"]
    for k in ("stock", "seats", "purchase", "note", "make_detail", "teeth", "mounts_on"):
        if k in meta:
            rec[k] = meta[k]
    out = path.with_suffix(".json")
    out.write_text(json.dumps(rec, indent=1), encoding="utf-8")
    print(f"TE_B2_RECORD_OK {part} {len(insts)} instances volume {vol:.3f} mass {rec['mass_kg']} kg -> {out}", flush=True)
    return rec
