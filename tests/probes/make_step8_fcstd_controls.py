"""Step 8.75 P-1 controls builder. Run under freecadcmd from the repo root with STEP8_FCSTD_CACHE set to an empty control directory:
    STEP8_FCSTD_CACHE=<ctrl dir> freecadcmd tests/probes/make_step8_fcstd_controls.py
Builds <ctrl dir>/<name>.FCStd and <name>.json for the controls of tests/test_step8_fcstd_parity.py, then runs probe_step8_fcstd.py on the
directory (STEP8_FCSTD_OUT names the result).
Step 8.75.8c: also plants the FP-9 / preflight faults (ctrl_pf_*: reference STEP of the good shape next to the faulty FCStd, probe records the xor) and
runs common.preflight_check on each (<ctrl dir>/preflight_controls.json: raised, divergences, xor_ratio; sha_* = stored-record cause controls)."""
import json
import os
import pathlib
import traceback

import sys

import FreeCAD as App
import Part
import Sketcher

D = pathlib.Path(os.environ["STEP8_FCSTD_CACHE"])
D.mkdir(parents=True, exist_ok=True)
ROOT = pathlib.Path(os.getcwd())
CUBE = [0.0, 0.0, 0.0, 10.0, 10.0, 10.0]


def rec(iid, vol=1000.0, bbox=CUBE, solids=1):
    return {"id": iid, "valid": True, "solids": solids, "volume_mm3": vol, "bbox": list(bbox)}


def body_doc(name, label, empty=False):
    doc = App.newDocument(name)
    b = doc.addObject("PartDesign::Body", "Body")
    b.Label = label
    if not empty:
        box = b.newObject("PartDesign::AdditiveBox", "Box")
        box.Length = box.Width = box.Height = 10
    doc.recompute()
    return doc, b


def emit(name, doc, instances, save=True):
    if save:
        doc.saveAs(str(D / f"{name}.FCStd"))
    App.closeDocument(doc.Name) if doc else None
    (D / f"{name}.json").write_text(json.dumps({"part": name, "instances": instances}, indent=1), encoding="utf-8")


def origin_plane(body, role):
    return [f for f in body.Origin.OriginFeatures if f.Role == role + "_Plane"][0]


def rect_sketch(body, name, x0, y0, x1, y1, z=0.0):
    import Sketcher
    sk = body.newObject("Sketcher::SketchObject", name)
    sk.AttachmentSupport = [(origin_plane(body, "XY"), "")]
    sk.MapMode = "FlatFace"
    sk.AttachmentOffset = App.Placement(App.Vector(0, 0, z), App.Rotation())
    pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for i in range(4):
        sk.addGeometry(Part.LineSegment(App.Vector(*pts[i], 0), App.Vector(*pts[(i + 1) % 4], 0)))
    sk.addConstraint([Sketcher.Constraint("Block", i) for i in range(4)])        # DoF 0 (FP-11)
    return sk


def plate(name, label, notch="E", hole=True, notch_on=True, reverse=False, rot=0.0, shift=0.0, length=10.0):
    """Plate 50 x 30 x 10 (x -20..30, y -15..15) with an end notch 6 x 6 x 4 (E: x 24..30; W: x -20..-14) and a D5 through hole at the origin."""
    doc = App.newDocument(name)
    b = doc.addObject("PartDesign::Body", label)                  # Name = Label = instance id, as step8pd names Bodies
    b.Label = label
    if rot:
        b.Placement = App.Placement(App.Vector(), App.Rotation(App.Vector(0, 0, 1), rot))
    sk = rect_sketch(b, "Plate", -20, -15, 30, 15, z=shift)
    doc.recompute()
    pad = b.newObject("PartDesign::Pad", "Pad")
    pad.Profile, pad.Length, pad.Reversed, pad.Refine = sk, length, reverse, True
    doc.recompute()
    if notch_on:
        x0, x1 = (24, 30) if notch == "E" else (-20, -14)
        sk2 = rect_sketch(b, "NotchSketch", x0, -3, x1, 3, z=10.0)
        doc.recompute()
        po = b.newObject("PartDesign::Pocket", "Notch")
        po.Profile, po.Length, po.Refine = sk2, 4.0, True
        doc.recompute()
    if hole:
        import Sketcher
        sk3 = b.newObject("Sketcher::SketchObject", "HoleSketch")
        sk3.AttachmentSupport = [(origin_plane(b, "XY"), "")]
        sk3.MapMode = "FlatFace"
        sk3.AttachmentOffset = App.Placement(App.Vector(0, 0, 10.0), App.Rotation())
        sk3.addGeometry(Part.Circle(App.Vector(0, 0, 0), App.Vector(0, 0, 1), 2.5))
        sk3.addConstraint(Sketcher.Constraint("Block", 0))
        doc.recompute()
        ho = b.newObject("PartDesign::Hole", "Hole")
        ho.Profile, ho.Threaded, ho.Diameter, ho.DrillPoint, ho.DepthType, ho.Refine = sk3, False, 5.0, "Flat", "ThroughAll", True
        doc.recompute()
    return doc, b


def baked_shape(sh):
    c = sh.copy()
    m = c.Placement.toMatrix()
    c.Placement = App.Placement()
    c.transformShape(m)
    return c


def write_step(name, label, shape):
    import Import
    d = App.newDocument(name + "_ref")
    o = d.addObject("Part::Feature", label)
    o.Label = label
    o.Shape = shape
    d.recompute()
    Import.export([o], str(D / f"{name}.step"))
    App.closeDocument(d.Name)


def planted(name, good_kw, bad_kw, pf_features):
    """FCStd of the faulty build next to the STEP and JSON of the good build; returns the good shape (jig frame)."""
    gd, gb = plate(name + "_g", name, **good_kw)
    good = baked_shape(gb.Shape)
    bb = good.BoundBox
    write_step(name, name, good)
    App.closeDocument(gd.Name)
    bd, bbody = plate(name + "_b", name, **bad_kw)
    emit(name, bd, [rec(name, vol=round(good.Volume, 3), bbox=[round(v, 3) for v in (bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax)])])
    return good


def run_pf(name, good, features, lookup=None, extra=None):
    from build_parts import common
    try:
        kw = dict(expected_shape=good, expected_features=features, body=name, params_lookup=lookup)
        rep = common.preflight_check(str(D / f"{name}.FCStd"), **kw)
        return {"raised": False, "divergences": [], "xor_ratio": rep.get("xor_ratio"), "params_sha": rep.get("params_sha")}
    except common.PreflightDivergence as e:
        r = e.report
        return {"raised": True, "divergences": [str(x) for x in r["divergences"]], "xor_ratio": r.get("xor_ratio"), "params_sha": r.get("params_sha")}
    except BaseException as e:  # noqa: BLE001 - recorded: the pre-8.75.8c preflight raises TypeError on expected_shape
        return {"error": repr(e)}


def pd_direction(feature):
    """step8pd.direction_problems of one feature (the build-time check), or the error text."""
    try:
        import step8pd as pd
        return pd.direction_problems(feature)
    except BaseException as e:  # noqa: BLE001
        return ["error: " + repr(e)]


def main():
    sys.path.insert(0, str(ROOT))
    FULL, PLATE = ["Pad", "Notch", "Hole"], ["Pad"]
    pf = {}
    cases = [("ctrl_pf_zero", {}, {}, FULL), ("ctrl_pf_pzero", dict(notch_on=False, hole=False), dict(notch_on=False, hole=False), PLATE),
             ("ctrl_pf_rev", dict(notch_on=False, hole=False), dict(notch_on=False, hole=False, reverse=True), PLATE),
             ("ctrl_pf_rot", {}, dict(rot=180.0), FULL), ("ctrl_pf_notch", {}, dict(notch="W"), FULL),
             ("ctrl_pf_hole", {}, dict(hole=False), ["Pad", "Notch"]), ("ctrl_pf_shift", {}, dict(shift=0.5), FULL)]
    goods = {}
    for name, gk, bk, feats in cases:
        goods[name] = planted(name, gk, bk, feats)
        pf[name] = run_pf(name, goods[name], FULL if name != "ctrl_pf_pzero" and name != "ctrl_pf_rev" else PLATE)
        pf[name]["xor_ratio"] = pf[name].get("xor_ratio")
    # stored-record causes: Body properties written at build time (ParamsSlice, ParamsSha256, RefVolume, RefCog, RefMin)
    import hashlib
    import json as _json
    base = dict(notch_on=False, hole=False)

    def stored(name, bad_kw, slice_):
        gd, gb = plate(name + "_g", name, **base)
        good = baked_shape(gb.Shape)
        App.closeDocument(gd.Name)
        bd, b = plate(name + "_b", name, **bad_kw)
        txt = _json.dumps(slice_, sort_keys=True)
        for pn, pt, val in (("ParamsSlice", "App::PropertyString", txt), ("ParamsSha256", "App::PropertyString", hashlib.sha256(txt.encode()).hexdigest()),
                            ("RefVolume", "App::PropertyFloat", good.Volume), ("RefCog", "App::PropertyVector", good.CenterOfMass),
                            ("RefMin", "App::PropertyVector", App.Vector(*[good.optimalBoundingBox(True, False).__getattribute__(a) for a in ("XMin", "YMin", "ZMin")]))):
            b.addProperty(pt, pn, "Build")
            setattr(b, pn, val)
        emit(name, bd, [rec(name)])
        return good

    sl = {"plate.x0": -20.0, "plate.t": 10.0, "plate.list": [1, 2]}
    same = lambda k: sl[k]
    g = stored("sha_ok", base, sl)
    pf["sha_ok"] = run_pf("sha_ok", g, PLATE, same)
    g = stored("sha_params", base, sl)                                   # params key changed, FCStd and reference equal
    pf["sha_params"] = run_pf("sha_params", g, PLATE, lambda k: {"plate.t": 10.5}.get(k, sl[k]))
    g = stored("sha_fcstd", dict(base, shift=0.5), sl)                   # FCStd edited, params as stored
    pf["sha_fcstd"] = run_pf("sha_fcstd", g, PLATE, same)
    gd, gb = plate("sha_cancel_ref", "sha_cancel", length=10.3, **base)   # params edit t 10 -> 10.3 rebuilt reference ...
    ref_new = baked_shape(gb.Shape)
    App.closeDocument(gd.Name)
    stored("sha_cancel", dict(base, length=10.3), sl)                    # ... and the FCStd carries the same +0.3: the comparison cancels
    pf["sha_cancel"] = run_pf("sha_cancel", ref_new, PLATE, lambda k: {"plate.t": 10.3}.get(k, sl[k]))
    # build-time direction invariant (step8pd.direction_problems) and the signature of PartBuild.pad
    try:
        import inspect
        sys.path.insert(0, str(ROOT / "build_parts"))
        import step8pd as pd
        zd, zb = plate("dir_zero", "dir_zero", notch_on=False, hole=False)
        rd, rb = plate("dir_rev", "dir_rev", notch_on=False, hole=False, reverse=True)
        pf["direction"] = {"zero": pd.direction_problems([o for o in zb.Group if o.TypeId == "PartDesign::Pad"][0]),
                           "reversed": pd.direction_problems([o for o in rb.Group if o.TypeId == "PartDesign::Pad"][0]),
                           "pad_reverse_arg_removed": "reverse" not in inspect.signature(pd.PartBuild.pad).parameters
                           and "reverse" not in inspect.signature(pd.PartBuild.pocket).parameters}
        zd.recompute()
    except BaseException as e:  # noqa: BLE001
        pf["direction"] = {"error": repr(e)}
    # Step 8.75 tooling (W5): a column-azimuth Body (Placement = Rz(37)) with a YZ sketch Pad: the feature Shape is Body-local, the sketch normal global
    for nm, rev in (("ctrl_az_yz", False), ("ctrl_az_yz_rev", True)):
        doc = App.newDocument(nm)
        b = doc.addObject("PartDesign::Body", "Body")
        b.Label = nm
        b.Placement = App.Placement(App.Vector(), App.Rotation(App.Vector(0, 0, 1), 37.0))
        sk = b.newObject("Sketcher::SketchObject", "Plate")
        sk.AttachmentSupport = [(origin_plane(b, "YZ"), "")]
        sk.MapMode = "FlatFace"
        sk.AttachmentOffset = App.Placement(App.Vector(0, 0, 100.0), App.Rotation())      # plane 100 mm out along the column radial (s), as a bracket flange
        pts = [(-15, 0), (15, 0), (15, 20), (-15, 20)]
        for i in range(4):
            sk.addGeometry(Part.LineSegment(App.Vector(*pts[i], 0), App.Vector(*pts[(i + 1) % 4], 0)))
        sk.addConstraint([Sketcher.Constraint("Block", i) for i in range(4)])
        doc.recompute()
        pad = b.newObject("PartDesign::Pad", "Pad")
        pad.Profile, pad.Length, pad.Reversed, pad.Refine = sk, 10.0, rev, True
        doc.recompute()
        bb = baked_shape(b.Shape).BoundBox
        pf[nm + "_build"] = pd_direction(pad)
        emit(nm, doc, [rec(nm, vol=round(b.Shape.Volume, 3), bbox=[round(v, 3) for v in (bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax)])])
    # Step 8.75 tooling (W5): step8lib.export_part writes the JSON bbox of a NURBS (thread-like) solid; the control reads it back against the tight bbox
    try:
        sys.path.insert(0, str(ROOT / "build_parts"))
        import step8lib as SL
        SL.STEP_DIR, SL.META_DIR = D / "_export_step", D / "_export_meta"
        nurbs = Part.makeCylinder(5.0, 10.0, App.Vector(100, 0, 0)).toNurbs()
        SL.export_part("ctrl_thread", [("c_thread", nurbs)], {"features": "NURBS cylinder"})
        row = json.loads((SL.META_DIR / "ctrl_thread.json").read_text(encoding="utf-8"))["instances"][0]
        tb = nurbs.optimalBoundingBox(False, False)
        pf["thread_bbox"] = {"json": row["bbox"], "optimal": [tb.XMin, tb.YMin, tb.ZMin, tb.XMax, tb.YMax, tb.ZMax],
                             "loose": [nurbs.BoundBox.XMin, nurbs.BoundBox.YMin, nurbs.BoundBox.ZMin, nurbs.BoundBox.XMax, nurbs.BoundBox.YMax, nurbs.BoundBox.ZMax]}
    except BaseException as e:  # noqa: BLE001
        pf["thread_bbox"] = {"error": repr(e)}
    # Revolution axis token after save and reload: a construction line (Axis0 -> stored "Axis") against V_Axis
    for nm, use_v in (("ctrl_pf_rev_axis", False), ("ctrl_pf_rev_vaxis", True)):
        doc = App.newDocument(nm)
        b = doc.addObject("PartDesign::Body", "Body")
        b.Label = nm
        sk = b.newObject("Sketcher::SketchObject", "Half")
        sk.AttachmentSupport = [(origin_plane(b, "XZ"), "")]
        sk.MapMode = "FlatFace"
        x0 = 0.0 if use_v else 5.0
        pts = [(x0, 0), (x0 + 3, 0), (x0 + 3, 10), (x0, 10)]
        for i in range(4):
            sk.addGeometry(Part.LineSegment(App.Vector(*pts[i], 0), App.Vector(*pts[(i + 1) % 4], 0)))
        if not use_v:
            sk.addGeometry(Part.LineSegment(App.Vector(x0, 0, 0), App.Vector(x0, 10, 0)), True)
        doc.recompute()
        rv = b.newObject("PartDesign::Revolution", "Screw")
        rv.Profile = sk
        rv.ReferenceAxis = (sk, ["V_Axis"] if use_v else ["Axis0"])
        rv.Angle = 360.0
        doc.recompute()
        emit(nm, doc, [rec(nm, vol=round(rv.Shape.Volume, 3), bbox=[round(v, 3) for v in (rv.Shape.BoundBox.XMin, rv.Shape.BoundBox.YMin, rv.Shape.BoundBox.ZMin, rv.Shape.BoundBox.XMax, rv.Shape.BoundBox.YMax, rv.Shape.BoundBox.ZMax)])])
    (D / "preflight_controls.json").write_text(_json.dumps(pf, indent=1), encoding="utf-8")
    doc, _ = body_doc("c0", "c_zero"); emit("ctrl_zero", doc, [rec("c_zero")])
    doc, _ = body_doc("c1", "c_vol"); emit("ctrl_vol", doc, [rec("c_vol", vol=1010.0)])                      # JSON volume 1.0 % above the FCStd
    doc, _ = body_doc("c2", "c_bbox"); emit("ctrl_bbox", doc, [rec("c_bbox", bbox=[0, 0, 0, 10.5, 10, 10])])  # x extent 0.5 mm off
    doc = App.newDocument("c3"); o = doc.addObject("Part::Feature", "Raw"); o.Shape = Part.makeBox(10, 10, 10); o.Label = "c_type"
    doc.recompute(); emit("ctrl_type", doc, [rec("c_type")])                                                   # Part::Feature, not an allowlisted part
    doc, _ = body_doc("c4", "c_present"); emit("ctrl_missing", doc, [rec("c_present"), rec("c_absent")])       # second id has no object
    doc, _ = body_doc("c5", "c_nofeat", empty=True); emit("ctrl_nofeat", doc, [rec("c_nofeat", vol=0.0, bbox=[0] * 6)])  # Body with no feature, no Tip
    doc, _ = body_doc("c6", "c_solids"); emit("ctrl_solids", doc, [rec("c_solids", solids=2)])                 # JSON expects 2 solids
    doc, b = body_doc("c7", "c_src")
    ln = doc.addObject("App::Link", "Lnk"); ln.LinkedObject = b; ln.Label = "c_link"; doc.recompute()
    emit("ctrl_link", doc, [rec("c_link")])                                                                    # App::Link to a Body
    doc, b = body_doc("c8", "c_src")
    ln = doc.addObject("App::Link", "Lnk"); ln.LinkedObject = b.Group[-1] if False else doc.addObject("Part::Feature", "Raw2"); ln.Label = "c_badlink"
    ln.LinkedObject.Shape = Part.makeBox(10, 10, 10); doc.recompute()
    emit("ctrl_badlink", doc, [rec("c_badlink")])                                                              # Link to a Part::Feature
    for nm, n_obj in (("ctrl_proxy_zero", 3), ("ctrl_proxy_missing", 3)):                                    # proxy parts: Part::Feature per head, no Body
        doc = App.newDocument(nm)
        heads = []
        for k in range(n_obj):
            o = doc.addObject("Part::Feature", f"H{k}")
            o.Shape = Part.makeBox(10, 10, 10, App.Vector(20 * k, 0, 0))
            o.Label = f"h_{k}"
            heads.append(rec(f"h_{k}", bbox=[20 * k, 0, 0, 20 * k + 10, 10, 10]))
        doc.recompute()
        if nm == "ctrl_proxy_missing":
            heads.append(rec("h_3", bbox=[60, 0, 0, 70, 10, 10]))                                              # JSON lists a fourth head the FCStd lacks (FP-2)
        emit(nm, doc, heads)
    (D / "ctrl_nofile.json").write_text(json.dumps({"part": "ctrl_nofile", "instances": [rec("c_none")]}), encoding="utf-8")  # no FCStd (FP-1)
    exec(compile((ROOT / "tests" / "probes" / "probe_step8_fcstd.py").read_text(encoding="utf-8"), "probe_step8_fcstd.py", "exec"), {"__name__": "probe"})


try:
    main()
except BaseException:
    traceback.print_exc()
    print("STEP8_FCSTD_CONTROLS_FAIL", flush=True)
