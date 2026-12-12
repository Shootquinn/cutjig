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
    "foot_saddle":    dict(walls=4, infill=0.10, zone=70.0, why="12 M6 washer faces (D22 x 14) and the rib roots; ratings use skin only (4 x 0.45 per face)"),
    "tower":          dict(walls=3, infill=0.05, zone=55.0, why="collars D14 x 12 round 8 rail inserts, 4 cap inserts, the 2 rod nut pockets, 2 T-nut bolts"),
    "tie_seg":        dict(walls=3, infill=0.05, zone=10.0, why="DN 63 (aa): two half-laps, a solid strip 57 wide x 14.6 along the arc x 6 thick (5 cm3 per lap) centred on the M5 bolt; was 25.0 (both laps solid, 30 x 57 x 6); tie_segment_lap SF 4.17 on the M5 bearing (D5.5 x 6, not on the zone), shear-out of the strip SF 6.6"),
    "holder":         dict(walls=3, infill=0.05, zone=0.0, why="cone and thread surfaces in the shell"),
    "stand_receiver": dict(walls=3, infill=0.10, zone=0.0, why="N5 path stand_path_n5 SF 3.78 is arithmetic on the shell area (not on infill)"),
    "wingnut":        dict(walls=3, infill=0.10, zone=0.0, why="thread and wings in the shell"),
    "link_socket":    dict(walls=3, infill=0.05, zone=12.0, why="insert collars (4 x D14 x 12) and the bore walls"),
    "bottom_bracket": dict(walls=3, infill=0.15, zone=20.0, why="8 insert collars in the arm, flange pull-through plate zone"),
    "top_bracket":    dict(walls=3, infill=0.15, zone=25.0, why="4 insert collars, flange bolt zone"),
    "stand_saddle":   dict(walls=3, infill=0.10, zone=10.0, why="DN 63 (aa): bolt bosses (3 x D6.6 through the cheek) and the tower bearing under the bar; saddle_hold_x / _y SF 2.06 / 2.57 are arithmetic on the bar bending (13.4 x 7.6 bar, bar zone), not on infill"),
    "saddle_bar":     dict(walls=3, infill=0.20, zone=3.0, why="DN 63 (aa): tab bearing on the flange top and the M4 tap bore; bar bending in the 13.4 x 7.6 section is the governing element of saddle_hold_x"),
}


# supports and brim (Step 8.6.4 close, Topologist F7). Down-facing overhang areas above the bed in the recorded print orientation, cm2: (flat, steep, mean support
# height cm), MEASURED by the cross-review (overhang.py: normals below -45 degrees); the mean height is ASSUMED. Support volume = (flat + 0.5 steep) x height x
# SUPPORT_FILL (grid support with a dense interface, ASSUMED 0.10 of the swept volume). Brim: 5 mm, one layer, 0.1 h per instance (ASSUMED). Collets, holder, brackets,
# link sockets and tie arcs print native or flat with no measured overhang (0); the bracket gussets and arm are in the layer plane (print_orientation text).
SUPPORT_FILL = 0.10
BRIM_CM3 = 2.0
SUPPORT_AREAS = {"foot_saddle_a": (71.06, 184.87, 5.0), "foot_saddle_b": (71.06, 184.87, 5.0), "foot_saddle_c": (232.65, 21.73, 5.0),
                 "stand_receiver": (52.58, 115.97, 4.0), "stand_saddle": (51.74, 0.0, 2.71), "saddle_bar": (2.07, 0.0, 0.73), "tower": (35.36, 40.10, 2.0), "wingnut": (157.22, 147.23, 3.0)}


def support_cm3(iid):
    for k in sorted(SUPPORT_AREAS, key=len, reverse=True):
        if iid.startswith(k):
            a_f, a_s, h = SUPPORT_AREAS[k]
            return (a_f + 0.5 * a_s) * h * SUPPORT_FILL
    return 0.0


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
        if f.stem == "jig_assembly":                              # the assembly STEP is not a part design (no parts_cache record)
            continue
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
        r = rows.setdefault(k, {"count": 0, "solid_cm3": 0.0, "extruded_cm3": 0.0, "support_cm3": 0.0, "brim_cm3": 0.0})
        r["count"] += 1
        r["solid_cm3"] += V
        r["extruded_cm3"] += ext
        r["support_cm3"] += support_cm3(iid)
        r["brim_cm3"] += BRIM_CM3
    for k, r in rows.items():
        r.update(plan[k])
        r["fraction"] = round(r["extruded_cm3"] / r["solid_cm3"], 3)
        r["part_h"] = round(r["extruded_cm3"] / RATE, 1)
        r["support_h"] = round(r["support_cm3"] / RATE, 1)
        r["brim_h"] = round(r["brim_cm3"] / RATE, 1)
        r["machine_h"] = round((r["extruded_cm3"] + r["support_cm3"] + r["brim_cm3"]) / RATE, 1)
        r["solid_cm3"], r["extruded_cm3"] = round(r["solid_cm3"], 1), round(r["extruded_cm3"], 1)
        r["support_cm3"], r["brim_cm3"] = round(r["support_cm3"], 1), round(r["brim_cm3"], 1)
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
        print(f"{k:15s} n{r['count']:2d} solid {r['solid_cm3']:7.0f} cm3  walls {r['walls']} infill {r['infill']:.2f}  f {r['fraction']:.2f}  part {r['part_h']:6.1f} + support {r['support_h']:5.1f} + brim {r['brim_h']:4.1f} = {r['machine_h']:6.1f} h")
    print("TOTAL", tot, "h; one collet size", one, "h")


if __name__ in ("__main__", "print_plan"):
    try:
        import FreeCAD  # noqa: F401
        measure()
    except ImportError:
        if __name__ == "__main__":
            main()
