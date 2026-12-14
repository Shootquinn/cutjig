"""Quinn's printed foot saddles (root `Foot Saddle AB.step`, 2026-12-11 02:15) as the foot_saddle record, and their links in output/step8/jig_assembly.FCStd.
The root STEP is Quinn's whole-jig export (554 solids). Taken from it: saddle A at column a and saddle C (rev 2) at column c, matched by plan position at the bar top.
B is A mirrored through the vertical plane on column b's radial line (one design, printed mirrored for b). Shapes are kept exactly as exported (BREP, ~250 faces each).
Each Part::Feature holds its shape in the column frame (column centre at (R, 0), z world) with Placement = column azimuth, the same frame as the PartDesign stand-ins.
Writes: parts_cache/step8/foot_saddle.FCStd and .json (stand-ins moved to parts_cache/step8/superseded/), output/step8/foot_saddle.step,
the three foot_saddle links in output/step8/jig_assembly.FCStd, and their rows in results/step8_assembly_ledger.json.
Run: freecadcmd build_parts/foot_saddle_quinn.py from anywhere. Sentinel FOOT_SADDLE_Q_OK / FOOT_SADDLE_Q_FAIL in research/quinn/cr_scratch/foot_saddle/build_log.txt."""
import json
import math
import os
import shutil
import sys
import time
import traceback

ROOT = "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/"
SRC = ROOT + "Foot Saddle AB.step"
PC = ROOT + "parts_cache/step8/"
OUT = ROOT + "output/step8/"
ASM = OUT + "jig_assembly.FCStd"
LEDGER = ROOT + "results/step8_assembly_ledger.json"
LOGF = ROOT + "research/quinn/cr_scratch/foot_saddle/build_log.txt"
R_COL = 311.0
COL_DEG = {"a": 150.0, "b": 30.0, "c": 270.0}
Z_BAR_TOP = 81.05
NEIGH = {"a": ["t_crossbar", "column_a", "t_joint_1"], "b": ["t_crossbar", "column_b", "t_joint_0"], "c": ["t_stem", "column_c", "loadcell_box", "stand_receiver"]}
LOG = open(LOGF, "w")


def log(s):
    LOG.write(s + "\n")
    LOG.flush()


def rows(pl):
    a = pl.Matrix.A
    return [[round(a[4 * i + j], 9) for j in range(4)] for i in range(4)]


def ledger_sha(led):
    """Same as build_parts/step8_assemble.py ledger_sha (that module runs on import)."""
    import hashlib
    body = json.dumps({"poses": led["poses"], "instances": led["instances"]}, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(body.encode("utf-8")).hexdigest()


def main():
    import FreeCAD as App
    import Part
    t0 = time.time()
    s = Part.Shape()
    s.read(SRC)
    log("read %s: %d solids, %.0f s" % (os.path.basename(SRC), len(s.Solids), time.time() - t0))
    world = {}
    for x in "ac":
        th = math.radians(COL_DEG[x])
        cx, cy = R_COL * math.cos(th), R_COL * math.sin(th)
        hits = []
        for so in s.Solids:
            b = so.BoundBox
            if abs(b.ZMin - Z_BAR_TOP) < 0.1 and b.ZMax < 300 and so.Volume > 5e5 and len(so.Faces) > 100:
                c = so.CenterOfMass
                if math.hypot(c.x - cx, c.y - cy) < 60:
                    hits.append(so)
        assert len(hits) == 1, (x, len(hits))
        world[x] = hits[0].copy()
    # column frame: rotate world by -azimuth about z
    loc = {}
    for x in "ac":
        sh = world[x].copy()
        sh.rotate(App.Vector(0, 0, 0), App.Vector(0, 0, 1), -COL_DEG[x])
        loc[x] = sh
    mb = loc["a"].mirror(App.Vector(0, 0, 0), App.Vector(0, 1, 0))     # y -> -y in the column frame
    loc["b"] = mb
    # stand-ins out of the way
    os.makedirs(PC + "superseded", exist_ok=True)
    os.makedirs(OUT + "superseded", exist_ok=True)
    for src, dst in [(PC + "foot_saddle.FCStd", PC + "superseded/foot_saddle_standin.FCStd"), (PC + "foot_saddle.json", PC + "superseded/foot_saddle_standin.json"),
                     (OUT + "foot_saddle.step", OUT + "superseded/foot_saddle_standin.step")]:
        if os.path.exists(src) and not os.path.exists(dst):
            shutil.copy2(src, dst)
    d = App.newDocument("foot_saddle")
    inst, objs = [], {}
    for x in "abc":
        o = d.addObject("Part::Feature", "foot_saddle_" + x)
        o.Label = "foot_saddle_" + x
        o.Shape = loc[x]
        o.Placement = App.Placement(App.Vector(0, 0, 0), App.Rotation(App.Vector(0, 0, 1), COL_DEG[x]))
        objs[x] = o
    d.recompute()
    for x in "abc":
        w = objs[x].Shape          # Part::Feature Shape carries its Placement: world position
        bb = w.optimalBoundingBox(False, False)
        inst.append({"id": "foot_saddle_" + x, "valid": w.isValid(), "solids": len(w.Solids), "faces": len(w.Faces), "volume_mm3": round(w.Volume, 3),
                     "bbox": [round(v, 3) for v in (bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax)]})
        log("%s valid %s solids %d faces %d vol %.0f bbox %s" % (inst[-1]["id"], inst[-1]["valid"], inst[-1]["solids"], inst[-1]["faces"], inst[-1]["volume_mm3"], inst[-1]["bbox"]))
    # b against the world mirror of a through x = 0
    am = world["a"].mirror(App.Vector(0, 0, 0), App.Vector(1, 0, 0))
    dv = objs["b"].Shape.cut(am).Volume + am.cut(objs["b"].Shape).Volume
    log("b vs world mirror of a: symmetric difference %.3f mm3" % dv)
    if os.path.exists(PC + "foot_saddle.FCStd"):
        os.remove(PC + "foot_saddle.FCStd")
    d.saveAs(PC + "foot_saddle.FCStd")
    import Import
    if os.path.exists(OUT + "foot_saddle.step"):
        os.remove(OUT + "foot_saddle.step")
    Import.export([objs[x] for x in "abc"], OUT + "foot_saddle.step")
    rec = {
        "module": "build_parts/foot_saddle_quinn.py",
        "source": "root Foot Saddle AB.step (Quinn, 2026-12-11 02:15, whole-jig export): saddle A at column a and saddle C rev 2 at column c, shapes as exported; B = A mirrored",
        "make": "printed PLA (Quinn's design), 3 saddles: A, B = A mirrored (print A mirrored in the slicer), C; printed upright, socket up, on the plate (Quinn's 3mf)",
        "material": "printed",
        "print_placement": {"foot_saddle_a": [[[0, 0, 1], 0.0]], "foot_saddle_b": [[[0, 0, 1], 0.0]], "foot_saddle_c": [[[0, 0, 1], 0.0]]},
        "features": ["Quinn's design: lobed plate on the bar top with bolt lobes, socket 84.6 outside on the column azimuth, filleted gussets; see research/quinn/cr_scratch/foot_saddle_engineer.md"],
        "part": "foot_saddle",
        "step": "output/step8/foot_saddle.step",
        "instances": inst,
    }
    with open(PC + "foot_saddle.json", "w", encoding="utf-8") as f:
        json.dump(rec, f, indent=1)
    # assembly links
    A = App.openDocument(ASM)
    old = {}
    for x in "abc":
        l = A.getObject("foot_saddle_" + x)
        if l is not None:
            old[x] = rows(l.Placement)
            A.removeObject(l.Name)
    A.recompute()
    src = App.getDocument(d.Name)
    new_rows = {}
    for x in "abc":
        l = A.addObject("App::Link", "foot_saddle_" + x)
        l.Label = "foot_saddle_" + x
        l.LinkTransform = False
        l.LinkedObject = src.getObject("foot_saddle_" + x)
        l.Placement = objs[x].Placement
        new_rows[x] = rows(l.Placement)
        log("link %s name %s placement unchanged %s" % (x, l.Name, old.get(x) == new_rows[x]))
    A.recompute()
    bad = [o.Name for o in A.Objects if "Invalid" in o.State or "Error" in o.State]
    assert not bad, bad
    # neighbour check (common volume) with the links that meet each saddle
    for x in "abc":
        sh = A.getObject("foot_saddle_" + x).Shape
        log("  link %s world bbox %s" % (x, [round(v, 2) for v in (sh.BoundBox.XMin, sh.BoundBox.YMin, sh.BoundBox.ZMin, sh.BoundBox.XMax, sh.BoundBox.YMax, sh.BoundBox.ZMax)]))
        for n in NEIGH[x]:
            o = A.getObject(n)
            if o is None:
                log("  neighbour %s missing" % n)
                continue
            ns = o.Shape
            if not sh.BoundBox.intersect(ns.BoundBox):
                log("  %s x %s: bboxes apart" % (x, n))
                continue
            cv = sh.common(ns).Volume
            dist = sh.distToShape(ns)[0]
            log("  %s x %s: common %.3f mm3, min distance %.3f" % (x, n, cv, dist))
    # ledger rows and assembly comment
    led = json.load(open(LEDGER, encoding="utf-8"))
    old_sha = led["sha256"]
    byid = {i["id"]: i for i in inst}
    for r in led["instances"]:
        if r["part"] == "foot_saddle":
            x = r["id"][-1]
            o = objs[x]
            bb = o.Shape.optimalBoundingBox(False, False)
            r.update({"source_type": "Part::Feature", "json_bbox": byid[r["id"]]["bbox"], "json_bbox_min": byid[r["id"]]["bbox"][:3], "source_placement": rows(o.Placement),
                      "link_placement_start": rows(o.Placement), "source_volume": round(o.Shape.Volume, 6),
                      "source_extent": [round(bb.XLength, 6), round(bb.YLength, 6), round(bb.ZLength, 6)]})
    led["sha256"] = ledger_sha(led)
    with open(LEDGER, "w", encoding="utf-8") as f:
        f.write(json.dumps(led, indent=1))
    if ("ledger_sha256=" + old_sha) in A.Comment:
        A.Comment = A.Comment.replace(old_sha, led["sha256"])
        log("assembly comment sha updated")
    else:
        log("assembly comment did not carry the ledger sha (left as is): %r" % A.Comment)
    A.save()
    log("saved assembly, ledger sha %s -> %s; %.0f s" % (old_sha[:12], led["sha256"][:12], time.time() - t0))
    log("FOOT_SADDLE_Q_OK")


try:
    main()
except Exception:
    log(traceback.format_exc())
    log("FOOT_SADDLE_Q_FAIL")
LOG.close()
os._exit(0)
