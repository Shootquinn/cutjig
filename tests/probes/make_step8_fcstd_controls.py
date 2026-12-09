"""Step 8.75 P-1 controls builder. Run under freecadcmd from the repo root with STEP8_FCSTD_CACHE set to an empty control directory:
    STEP8_FCSTD_CACHE=<ctrl dir> freecadcmd tests/probes/make_step8_fcstd_controls.py
Builds <ctrl dir>/<name>.FCStd and <name>.json for the controls of tests/test_step8_fcstd_parity.py, then runs probe_step8_fcstd.py on the
directory (STEP8_FCSTD_OUT names the result)."""
import json
import os
import pathlib
import traceback

import FreeCAD as App
import Part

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


def main():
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
    (D / "ctrl_nofile.json").write_text(json.dumps({"part": "ctrl_nofile", "instances": [rec("c_none")]}), encoding="utf-8")  # no FCStd (FP-1)
    exec(compile((ROOT / "tests" / "probes" / "probe_step8_fcstd.py").read_text(encoding="utf-8"), "probe_step8_fcstd.py", "exec"), {"__name__": "probe"})


try:
    main()
except BaseException:
    traceback.print_exc()
    print("STEP8_FCSTD_CONTROLS_FAIL", flush=True)
