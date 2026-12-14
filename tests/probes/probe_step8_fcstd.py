"""Step 8.75 P-1 probe for tests/test_step8_fcstd_parity.py. Run under freecadcmd from the repo root:
    freecadcmd tests/probes/probe_step8_fcstd.py
Read-only on every FCStd (openDocument, closeDocument, never save). For each parts_cache/step8/<part>.json records whether
parts_cache/step8/<part>.FCStd exists and, per JSON instance id, the object whose Label equals the id: TypeId, linked TypeId (App::Link),
Body feature count (PartDesign::Feature objects in the Body Group), feature type names, Tip, volume, isValid, solid count and
optimalBoundingBox of the object's global shape. Step 8.75.8c adds, per instance: centre of mass and bbox minimum; the STEP instance of the same
Label (<STEP dir>/<part>.step, loaded read-only through Import.insert) with volume, centre of mass, bbox minimum and the symmetric difference
(common, STEP minus FCStd, FCStd minus STEP, ratio = (cut1 + cut2) / STEP volume); per Pad, Pocket and Hole the global sketch normal, nominal
and effective direction, Reversed, Midplane, half_space_ok (changed solid lies on the nominal side of the sketch plane) and dv_sign_ok; per sketch
the DoF after solve(); per Revolution the stored ReferenceAxis; the ParamsSha256 stored in the Body. Writes results/probes/step8_fcstd.json with sentinel STEP8_FCSTD_PROBE_OK.
Env: STEP8_FCSTD_CACHE (dir holding <part>.json and <part>.FCStd, default parts_cache/step8), STEP8_FCSTD_STEP (dir holding <part>.step,
default output/step8), STEP8_FCSTD_OUT (output json, default results/probes/step8_fcstd.json). The controls run the probe with all three set.
STEP8_FCSTD_NO_STEP=1 skips the STEP load and xor (FP-9 retired for the jig, Detail 12.7 check budget); unset, the probe is unchanged (test_topend TE-B10
reads the xor from its topend run)."""
import json
import os
import pathlib
import sys
import time
import traceback

import FreeCAD as App  # noqa: E402
import Part  # noqa: E402

ROOT = pathlib.Path(os.getcwd())
CACHE = pathlib.Path(os.environ.get("STEP8_FCSTD_CACHE") or ROOT / "parts_cache" / "step8")
OUT = pathlib.Path(os.environ.get("STEP8_FCSTD_OUT") or ROOT / "results" / "probes" / "step8_fcstd.json")
STEP_DIR = pathlib.Path(os.environ.get("STEP8_FCSTD_STEP") or ROOT / "output" / "step8")
V = App.Vector
HS_TOL = 1e-6          # mm; half-space test slack


def body_of(o):
    if o.TypeId == "PartDesign::Body":
        return o
    if o.TypeId == "App::Link" and o.LinkedObject is not None and o.LinkedObject.TypeId == "PartDesign::Body":
        return o.LinkedObject
    return None


def baked(sh):
    """Copy with the Placement folded into the geometry (jig frame)."""
    c = sh.copy()
    m = c.Placement.toMatrix()
    c.Placement = App.Placement()
    c.transformShape(m)
    return c.Solids[0] if len(c.Solids) == 1 else c      # a one-solid Compound (Part.getShape of a Body) has no CenterOfMass


def global_baked(sh, body):
    """Feature shape in the jig frame: baked(), then the Body.Placement (a PartDesign feature Shape is in the Body frame; sketch.getGlobalPlacement is global)."""
    c = baked(sh).copy()
    if body is not None:
        c.transformShape(body.Placement.toMatrix())
    return c


def solid_stats(sh):
    bb = sh.optimalBoundingBox(True, False)
    c = sh.CenterOfMass
    return {"volume": sh.Volume, "com": [c.x, c.y, c.z], "bbox_min": [bb.XMin, bb.YMin, bb.ZMin]}


def xor_stats(ref, fc):
    """ref = STEP shape, fc = FCStd shape (both baked)."""
    common = ref.common(fc).Volume
    c1, c2 = ref.cut(fc).Volume, fc.cut(ref).Volume
    return {"common": common, "step_minus_fcstd": c1, "fcstd_minus_step": c2, "ratio": (c1 + c2) / ref.Volume if ref.Volume else None}


def feature_rec(f):
    """Direction record of one Pad, Pocket or Hole (Topologist invariant): d_nominal = +n (Pad) or -n (Pocket, Hole) for the global sketch normal n; the
    changed solid D (Pad: f minus base, first Pad: f; Pocket, Hole: base minus f) lies on the d_nominal side of the sketch plane and dV has the nominal sign."""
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
           "reversed": rev, "midplane": (f.SideType != "One side") if "SideType" in f.PropertiesList else bool(getattr(f, "Midplane", False)), "half_space_ok": None, "dv_sign_ok": None}
    try:
        body = f.getParentGeoFeatureGroup()
        fs = global_baked(f.Shape, body)
        base = global_baked(f.BaseFeature.Shape, body) if getattr(f, "BaseFeature", None) is not None and not f.BaseFeature.Shape.isNull() else None
        if kind == "Pad":
            d = fs.cut(base) if base is not None else fs
            dv = fs.Volume - (base.Volume if base is not None else 0.0)
        else:
            d = base.cut(fs)
            dv = fs.Volume - base.Volume
        vs = [(v.Point - o).dot(nominal) for v in d.Vertexes]
        rec.update(dv=dv, changed_volume=d.Volume, half_space_ok=bool(vs) and min(vs) >= -HS_TOL,
                   along_min=min(vs) if vs else None, along_max=max(vs) if vs else None,
                   dv_sign_ok=(dv > 0) if kind == "Pad" else (dv < 0))
    except Exception as e:  # noqa: BLE001 - recorded, the row fails on None
        rec["error"] = repr(e)
    return rec


def measure(o):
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
        rec["features"] = [feature_rec(x) for x in feats if x.TypeId in ("PartDesign::Pad", "PartDesign::Pocket", "PartDesign::Hole")]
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
                "shells": len(sh.Shells), "closed": bool(sh.Shells) and all(x.isClosed() for x in sh.Shells),
                "solids_positive": bool(sh.Solids) and all(x.Volume > 0 for x in sh.Solids),
                "bbox": [bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax]})
    try:
        rec.update({k: v for k, v in solid_stats(baked(sh)).items() if k != "volume"})
    except Exception as e:  # noqa: BLE001
        rec["stats_error"] = repr(e)
    return rec


def step_instances(pid):
    """{Label: baked Part::Feature shape} of <STEP dir>/<pid>.step, loaded through Import.insert into a scratch document; None when the file is absent."""
    import Import
    sp = STEP_DIR / f"{pid}.step"
    if not sp.is_file():
        return None
    d = App.newDocument("step_" + pid)
    try:
        Import.insert(str(sp), d.Name)
        return {o.Label: baked(o.Shape) for o in d.Objects if o.TypeId == "Part::Feature" and not o.Shape.isNull() and o.Shape.Volume > 0}
    finally:
        App.closeDocument(d.Name)


def main():
    t0 = time.time()
    parts = {}
    for jp in sorted(CACHE.glob("*.json")):
        pid = jp.stem
        meta = json.loads(jp.read_text(encoding="utf-8"))
        ids = [i["id"] for i in meta.get("instances", [])]
        fp = CACHE / f"{pid}.FCStd"
        ent = {"fcstd": str(fp), "exists": fp.is_file(), "instances": {}}
        if ent["exists"]:
            ent["mtime"] = fp.stat().st_mtime
            doc = App.openDocument(str(fp))
            by = {}
            for o in doc.Objects:
                by.setdefault(o.Label, o)
            steps = None if os.environ.get("STEP8_FCSTD_NO_STEP") == "1" else step_instances(pid)
            ent["step_file"] = str(STEP_DIR / f"{pid}.step")
            ent["step_exists"] = steps is not None
            for iid in ids:
                o = by.get(iid)
                r = {"found": False} if o is None else dict(measure(o), found=True)
                if steps is not None and iid in steps:
                    r["step"] = dict(solid_stats(steps[iid]), found=True)
                    if o is not None and r.get("shape"):
                        try:
                            r["step"]["xor"] = xor_stats(steps[iid], baked(Part.getShape(o)))
                        except Exception as e:  # noqa: BLE001
                            r["step"]["xor_error"] = repr(e)
                else:
                    r["step"] = {"found": False}
                ent["instances"][iid] = r
            App.closeDocument(doc.Name)
        parts[pid] = ent
    data = {"sentinel": "STEP8_FCSTD_PROBE_OK", "run_started_epoch": t0, "freecad_version": ".".join(App.Version()[:3]),
            "cache": str(CACHE), "parts": parts}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=1), encoding="utf-8")
    n = sum(1 for p in parts.values() if p["exists"])
    print("STEP8_FCSTD_PROBE_OK %d parts, %d FCStd found %.1f s" % (len(parts), n, time.time() - t0), flush=True)


try:
    main()
except BaseException:
    traceback.print_exc()
    print("STEP8_FCSTD_PROBE_FAIL", flush=True)
