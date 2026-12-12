"""Ruling R-B6-3 (gameplan 12.6.5, stage B6): te_sun_shaft record in Sean's probe_step8_fcstd.py format, written by this scratch script.
Sean's measure() runs feature_rec on every Pad / Pocket / Hole, and feature_rec subtracts the whole body before and after the feature
(base.cut(f.Shape)); on te_sun_shaft those two solids share every helical tooth face, and the boolean reached 42 to 45 GB in under 30 s
(B5-3d, B5-3g). Here the subtraction is limited to a box around the feature: the feature's tool solid (AddSubShape, placed in the jig
frame) bbox grown GROW mm. Base and feature shapes are identical outside the tool, so (base ∩ box) − (f ∩ box) is the same changed solid D;
dv comes from the full volumes (no boolean). Every other field is Sean's measure() line for line (copied below, source
tests/probes/probe_step8_fcstd.py at 82958a7). STEP parity is not done here: step_parity_invariants.py fills it (closed list in TE-B10).

Run under freecadcmd from the repo root:
    freecadcmd research/quinn/cr_scratch/step12.6.5_probe/sun_record.py
        -> results/probes/topend_fcstd_parts/te_sun_shaft.json (sentinel STEP8_FCSTD_PROBE_OK, recorder SCRATCH_RECORDER); prints SUN_RECORD_OK
    SUN_RECORD_CONTROL=1 freecadcmd ...
        -> results/probes/topend_sun_record_controls.json: a pad with a pocket from a mid-height sketch, the same with the pocket Reversed;
           clipped and full (Sean's) records of both; prints SUN_RECORD_CONTROL_OK"""
import json
import os
import pathlib
import time
import traceback

import FreeCAD as App
import Part

ROOT = pathlib.Path(os.getcwd())
CACHE = ROOT / "parts_cache" / "topend"
DURABLE = ROOT / "results" / "probes" / "topend_fcstd_parts"
CTRL_OUT = ROOT / "results" / "probes" / "topend_sun_record_controls.json"
PID = "te_sun_shaft"
RECORDER = "research/quinn/cr_scratch/step12.6.5_probe/sun_record.py (R-B6-3)"
V = App.Vector
HS_TOL = 1e-6
GROW = 1.0


# ---- Sean's probe_step8_fcstd.py helpers, unchanged
def body_of(o):
    if o.TypeId == "PartDesign::Body":
        return o
    if o.TypeId == "App::Link" and o.LinkedObject is not None and o.LinkedObject.TypeId == "PartDesign::Body":
        return o.LinkedObject
    return None


def baked(sh):
    c = sh.copy()
    m = c.Placement.toMatrix()
    c.Placement = App.Placement()
    c.transformShape(m)
    return c.Solids[0] if len(c.Solids) == 1 else c


def global_baked(sh, body):
    c = baked(sh).copy()
    if body is not None:
        c.transformShape(body.Placement.toMatrix())
    return c


def solid_stats(sh):
    bb = sh.optimalBoundingBox(True, False)
    c = sh.CenterOfMass
    return {"volume": sh.Volume, "com": [c.x, c.y, c.z], "bbox_min": [bb.XMin, bb.YMin, bb.ZMin]}


# ---- feature_rec: Sean's, with the changed-solid boolean clipped (clip=True) or full (clip=False, Sean's exact line)
def changed_solid(kind, fs, base, tool, clip):
    if not clip:
        return fs.cut(base) if (kind == "Pad" and base is not None) else (fs if kind == "Pad" else base.cut(fs))
    bb = tool.BoundBox
    box = Part.makeBox(bb.XLength + 2 * GROW, bb.YLength + 2 * GROW, bb.ZLength + 2 * GROW, V(bb.XMin - GROW, bb.YMin - GROW, bb.ZMin - GROW))
    if kind == "Pad":
        return fs.common(box).cut(base.common(box)) if base is not None else fs
    return base.common(box).cut(fs.common(box))


def feature_rec(f, clip=True):
    kind = f.TypeId.split("::")[-1]
    sk = f.Profile[0] if isinstance(f.Profile, (list, tuple)) else f.Profile
    gp = sk.getGlobalPlacement()
    n = gp.Rotation.multVec(V(0, 0, 1))
    o = gp.Base
    sign = 1.0 if kind == "Pad" else -1.0
    nominal = V(n.x * sign, n.y * sign, n.z * sign)
    rev = bool(f.Reversed)
    eff = V(-nominal.x, -nominal.y, -nominal.z) if rev else nominal
    rec = {"name": f.Name, "type": kind, "sketch": sk.Name, "normal": [n.x, n.y, n.z], "origin": [o.x, o.y, o.z],
           "nominal_dir": [nominal.x, nominal.y, nominal.z], "effective_dir": [eff.x, eff.y, eff.z],
           "reversed": rev, "midplane": (f.SideType != "One side") if "SideType" in f.PropertiesList else bool(getattr(f, "Midplane", False)),
           "half_space_ok": None, "dv_sign_ok": None, "clipped": clip}
    try:
        body = f.getParentGeoFeatureGroup()
        fs = global_baked(f.Shape, body)
        base = global_baked(f.BaseFeature.Shape, body) if getattr(f, "BaseFeature", None) is not None and not f.BaseFeature.Shape.isNull() else None
        tool = global_baked(f.AddSubShape, body) if clip else None
        d = changed_solid(kind, fs, base, tool, clip)
        dv = fs.Volume - (base.Volume if base is not None else 0.0)
        vs = [(v.Point - o).dot(nominal) for v in d.Vertexes]
        rec.update(dv=dv, changed_volume=d.Volume, half_space_ok=bool(vs) and min(vs) >= -HS_TOL,
                   along_min=min(vs) if vs else None, along_max=max(vs) if vs else None,
                   dv_sign_ok=(dv > 0) if kind == "Pad" else (dv < 0))
    except Exception as e:  # noqa: BLE001
        rec["error"] = repr(e)
    return rec


def measure(o, clip=True):
    """Sean's measure() with feature_rec(clip)."""
    rec = {"type": o.TypeId}
    if o.TypeId == "App::Link":
        lo = o.LinkedObject
        rec["linked_type"] = lo.TypeId if lo is not None else None
        rec["linked_label"] = lo.Label if lo is not None else None
    b = body_of(o)
    if b is not None:
        feats = [x for x in b.Group if x.isDerivedFrom("PartDesign::Feature")]
        rec["n_features"] = len(feats)
        rec["feature_types"] = [x.TypeId for x in feats]
        rec["tip"] = b.Tip.Name if b.Tip is not None else None
        rec["features"] = [feature_rec(x, clip) for x in feats if x.TypeId in ("PartDesign::Pad", "PartDesign::Pocket", "PartDesign::Hole")]
        rec["revolutions"] = [{"name": x.Name, "axis_object": (x.ReferenceAxis[0].Name if x.ReferenceAxis and x.ReferenceAxis[0] is not None else None),
                               "axis_subs": list(x.ReferenceAxis[1]) if x.ReferenceAxis else []} for x in feats if x.TypeId == "PartDesign::Revolution"]
        sks = []
        for x in b.Group:
            if x.TypeId == "Sketcher::SketchObject":
                x.solve()
                sks.append({"name": x.Name, "dof": x.DoF, "geometry": x.GeometryCount, "constraints": x.ConstraintCount})
        rec["sketches"] = sks
        rec["params_sha"] = b.ParamsSha256 if "ParamsSha256" in b.PropertiesList else None
    try:
        sh = Part.getShape(o)
    except Exception:
        sh = getattr(o, "Shape", None)
    if sh is None or sh.isNull():
        rec.update({"shape": False, "volume": None, "valid": False, "solids": 0, "shells": 0, "closed": False, "solids_positive": False, "bbox": None})
        return rec
    try:
        bb = sh.optimalBoundingBox(False, False)
    except Exception:
        bb = sh.BoundBox
    rec.update({"shape": True, "volume": sh.Volume, "valid": bool(sh.isValid()), "solids": len(sh.Solids),
                # FP-7 shell fields, as Sean's probe_step8_fcstd.py (11e5b2c)
                "shells": len(sh.Shells), "closed": bool(sh.Shells) and all(x.isClosed() for x in sh.Shells),
                "solids_positive": bool(sh.Solids) and all(x.Volume > 0 for x in sh.Solids),
                "bbox": [bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax]})
    try:
        rec.update({k: v for k, v in solid_stats(baked(sh)).items() if k != "volume"})
    except Exception as e:  # noqa: BLE001
        rec["stats_error"] = repr(e)
    return rec


def run():
    t0 = time.time()
    meta = json.loads((CACHE / f"{PID}.json").read_text(encoding="utf-8"))
    ids = [i["id"] for i in meta.get("instances", [])]
    fp = CACHE / f"{PID}.FCStd"
    ent = {"fcstd": str(fp), "exists": fp.is_file(), "instances": {}, "recorder": RECORDER}
    if ent["exists"]:
        ent["mtime"] = fp.stat().st_mtime
        doc = App.openDocument(str(fp))
        by = {}
        for o in doc.Objects:
            by.setdefault(o.Label, o)
        ent["step_file"] = None
        ent["step_exists"] = False
        for iid in ids:
            o = by.get(iid)
            r = {"found": False} if o is None else dict(measure(o), found=True)
            r["step"] = {"found": False}
            ent["instances"][iid] = r
        App.closeDocument(doc.Name)
    data = {"sentinel": "STEP8_FCSTD_PROBE_OK", "run_started_epoch": t0, "freecad_version": ".".join(App.Version()[:3]),
            "cache": str(CACHE), "parts": {PID: ent}, "recorder": RECORDER}
    DURABLE.mkdir(parents=True, exist_ok=True)
    (DURABLE / f"{PID}.json").write_text(json.dumps(data, indent=1), encoding="utf-8")
    print(f"SUN_RECORD_OK {len(ids)} instance(s) {time.time() - t0:.1f} s", flush=True)


def control():
    """Pad 20 x 20 x 10; pocket from a sketch at z 5 (square 6 x 6, length 3). Nominal: the pocket cuts z 2..5 (below the sketch, -n);
    Reversed: z 5..8 (above). Records clipped and full for both."""
    import Sketcher  # noqa: F401  (registers Sketcher::SketchObject)
    out = {"sentinel": "SUN_RECORD_CONTROL_OK"}
    for name, rev in (("nominal", False), ("reversed", True)):
        doc = App.newDocument("sunctl_" + name)
        b = doc.addObject("PartDesign::Body", "Body")
        xy = [x for x in b.Origin.OriginFeatures if getattr(x, "Role", "") == "XY_Plane"][0]
        s1 = b.newObject("Sketcher::SketchObject", "PadSketch")
        s1.AttachmentSupport = [(xy, "")]
        s1.MapMode = "FlatFace"
        pts = [V(-10, -10, 0), V(10, -10, 0), V(10, 10, 0), V(-10, 10, 0)]
        for i in range(4):
            s1.addGeometry(Part.LineSegment(pts[i], pts[(i + 1) % 4]))
        pad = b.newObject("PartDesign::Pad", "Pad")
        pad.Profile = s1
        pad.Length = 10.0
        doc.recompute()
        s2 = b.newObject("Sketcher::SketchObject", "PocketSketch")
        s2.AttachmentSupport = [(xy, "")]
        s2.MapMode = "FlatFace"
        s2.AttachmentOffset = App.Placement(V(0, 0, 5), App.Rotation())
        q = [V(-3, -3, 0), V(3, -3, 0), V(3, 3, 0), V(-3, 3, 0)]
        for i in range(4):
            s2.addGeometry(Part.LineSegment(q[i], q[(i + 1) % 4]))
        pk = b.newObject("PartDesign::Pocket", "Pocket")
        pk.Profile = s2
        pk.Length = 3.0
        pk.Reversed = rev
        doc.recompute()
        out[name] = {"clipped": feature_rec(pk, True), "full": feature_rec(pk, False)}
        App.closeDocument(doc.Name)
    CTRL_OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("SUN_RECORD_CONTROL_OK", flush=True)


try:
    if os.environ.get("SUN_RECORD_CONTROL"):
        control()
    else:
        run()
except BaseException:
    traceback.print_exc()
    print("SUN_RECORD_FAIL", flush=True)
