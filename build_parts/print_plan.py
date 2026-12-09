"""Step 8.6.4 print plan and machine hours for the printed CF-PC parts (one printer, 300 mm bed).
Two entry points:
  freecadcmd build_parts/print_plan.py     measures volume and surface area of every printed instance in output/step8 and writes results/step8_print_geom.json
  python build_parts/print_plan.py         reads that file, applies PLAN, writes results/step8_print_time.json and prints the table
Extruded fraction of an instance: shell = min(1, A x walls x LINE_W / V), f = shell + infill x (1 - shell); the solid zones (collars round heat-set inserts and
bolt holes, laps, bearing faces; modifier volumes in the slicer) are printed at 100 percent: extruded = min(V, V f + zone (1 - f)).
Machine hours = extruded volume / RATE. LINE_W, RATE and every PLAN row are ASSUMED (working values; the slicer sets the real ones)."""
import json
import os
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent if "__file__" in globals() else pathlib.Path(os.getcwd())
LINE_W = 0.45          # mm extrusion width, 0.2 mm layer (ASSUMED)
RATE = 20.0            # cm3 per hour at the extruded fraction (ASSUMED, brief)
GEOM = ROOT / "results" / "step8_print_geom.json"
OUT = ROOT / "results" / "step8_print_time.json"

# group: perimeters, sparse infill (gyroid), solid zone cm3 per instance, what the zone is
PLAN = {
    "collet":         dict(walls=2, infill=0.08, zone=0.0, why="12 slit fingers: contact pressure 0.1 MPa (collet_length case); key bearing zone solid in the shell"),
    "foot_saddle":    dict(walls=4, infill=0.20, zone=70.0, why="12 M6 washer faces (D22 x 14) and the rib roots; ratings use skin only (4 x 0.45 per face)"),
    "tower":          dict(walls=3, infill=0.05, zone=55.0, why="collars D14 x 12 round 12 rail inserts, 4 cap inserts, the rod nut pocket, 2 T-nut bolts"),
    "tie_seg":        dict(walls=3, infill=0.05, zone=25.0, why="two half-laps 30 x 57 x 6 at 100 percent (M5 bearing in the 6 mm tongue)"),
    "holder":         dict(walls=3, infill=0.08, zone=0.0, why="cone and thread surfaces in the shell"),
    "stand_receiver": dict(walls=3, infill=0.10, zone=0.0, why="N5 path stand_path_n5 SF 3.78 is arithmetic on the shell area (not on infill)"),
    "wingnut":        dict(walls=3, infill=0.10, zone=0.0, why="thread and wings in the shell"),
    "link_socket":    dict(walls=3, infill=0.10, zone=12.0, why="insert collars (4 x D14 x 12) and the bore walls"),
    "t_joint":        dict(walls=3, infill=0.10, zone=70.0, why="12 M6 washer faces on the legs"),
    "bottom_bracket": dict(walls=3, infill=0.15, zone=20.0, why="8 insert collars in the arm, flange pull-through plate zone"),
    "top_bracket":    dict(walls=3, infill=0.15, zone=25.0, why="4 insert collars, flange bolt zone"),
}


def group_of(iid):
    for k in PLAN:
        if iid.startswith(k):
            return k
    raise KeyError(iid)


def measure():
    sys.path.insert(0, str(ROOT / "build_parts"))
    import FreeCAD as App  # noqa: E402
    import Import  # noqa: E402
    out = {}
    for f in sorted((ROOT / "output" / "step8").glob("*.step")):
        meta = json.loads((ROOT / "parts_cache" / "step8" / (f.stem + ".json")).read_text(encoding="utf-8"))
        if meta.get("material") != "printed":
            continue
        doc = App.newDocument("pp")
        Import.insert(str(f), doc.Name)
        for o in doc.Objects:
            if o.TypeId == "Part::Feature" and o.Shape.Solids:
                sh = o.Shape
                out[o.Label] = {"part": f.stem, "V_cm3": sh.Volume / 1e3, "A_cm2": sh.Area / 1e2}
        App.closeDocument(doc.Name)
    GEOM.write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("PRINT_GEOM_OK", len(out))


def hours(plan=None, only=None):
    plan = plan or PLAN
    geom = json.loads(GEOM.read_text(encoding="utf-8"))
    rows = {}
    for iid, v in geom.items():
        k = group_of(iid)
        if only and k not in only:
            continue
        p = plan[k]
        V, A = v["V_cm3"], v["A_cm2"]
        shell = min(1.0, A * (p["walls"] * LINE_W / 10.0) / V)
        f = shell + p["infill"] * (1.0 - shell)
        ext = min(V, V * f + p["zone"] * (1.0 - f))
        r = rows.setdefault(k, {"count": 0, "solid_cm3": 0.0, "extruded_cm3": 0.0})
        r["count"] += 1
        r["solid_cm3"] += V
        r["extruded_cm3"] += ext
    for k, r in rows.items():
        r.update(plan[k])
        r["fraction"] = round(r["extruded_cm3"] / r["solid_cm3"], 3)
        r["machine_h"] = round(r["extruded_cm3"] / RATE, 1)
        r["solid_cm3"], r["extruded_cm3"] = round(r["solid_cm3"], 1), round(r["extruded_cm3"], 1)
    return rows


def main():
    rows = hours()
    tot = round(sum(r["machine_h"] for r in rows.values()), 1)
    one = round(tot - rows["collet"]["machine_h"] * 6.0 / 7.0, 1)
    out = {"rate_cm3_per_h": RATE, "line_w_mm": LINE_W, "groups": rows, "total_machine_h": tot, "total_machine_h_one_collet_size": one,
           "solid_total_cm3": round(sum(r["solid_cm3"] for r in rows.values()), 1),
           "extruded_total_cm3": round(sum(r["extruded_cm3"] for r in rows.values()), 1)}
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    for k, r in sorted(rows.items(), key=lambda a: -a[1]["machine_h"]):
        print(f"{k:15s} n{r['count']:2d} solid {r['solid_cm3']:7.0f} cm3  walls {r['walls']} infill {r['infill']:.2f}  f {r['fraction']:.2f}  {r['machine_h']:6.1f} h")
    print("TOTAL", tot, "h; one collet size", one, "h")


if __name__ in ("__main__", "print_plan"):
    try:
        import FreeCAD  # noqa: F401
        measure()
    except ImportError:
        if __name__ == "__main__":
            main()
