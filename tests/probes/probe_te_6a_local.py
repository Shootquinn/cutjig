"""12.6.6a local interference check for one changed part against its declared neighbours only (no all-pairs sweep). Silent: writes JSON, prints sentinels.
Run: set TE6A_PART=<part>; freecadcmd tests/probes/probe_te_6a_local.py
Frame z_F at the start pose. Every top-end part and every ring-borne Sean part moves with the drill ring, so their relative placement is the same at all
five poses; the fixed Sean parts nearest the axis sit at z_F <= -1523 at start (layout record), outside every changed part at every pose.
Per neighbour: Part.common volume (overlap) and distToShape gap. Rules: overlap <= 0.01 mm3 for every neighbour; gap >= te_join.min_gap_moving 7.0 to
ring-borne Sean parts (the cap turns inside them); 'fit' neighbours (seated parts) report their gap only.
Barrel proxies (not cached parts): outer barrel r 73.025 to 76.2 and PTFE sleeve r 69.85 to 73.025 from the tube end z_F -138.0 down to -300; inner barrel
r 66.675 to 69.85 from z_F -114.3 down to -300.
Output results/topend/te6a_local_<part>.json. Sentinel TE6A_LOCAL_OK <part> (all rules pass) or TE6A_LOCAL_FAIL <part>."""
import json
import os
import pathlib
import traceback

import FreeCAD as App
import Part

ROOT = pathlib.Path("C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig")
TE = ROOT / "parts_cache" / "topend"
S8 = ROOT / "parts_cache" / "step8"
PART = os.environ.get("TE6A_PART", "te_backcap")
J = 1832.39                 # join_dz, results/topend/assembly_ledger.json
MIN_GAP_MOVING = 7.0        # te_join.min_gap_moving
V = App.Vector

SEAN = ["drill_ring", "link_socket_90_top", "link_socket_210_top", "link_socket_330_top", "link_pipe_210_0", "link_pipe_210_1", "link_pipe_330_0",
        "link_pipe_330_1"]
NEIGH = {
    "te_backcap": dict(te=["te_psru_housing", "te_drill_flange", "te_spider_out", "te_ptfe_washer", "te_support_box", "te_pinion_drill"],
                       proxies=["outer_barrel", "ptfe_sleeve", "inner_barrel"], sean=SEAN, fit=["te_psru_housing", "te_drill_flange", "outer_barrel"]),
    "te_psru_housing": dict(te=["te_backcap", "te_planet_in", "te_planet_out", "te_spider_in", "te_spider_out", "te_carrier_out_top", "te_sun_shaft"],
                            proxies=[], sean=[], fit=["te_backcap"]),
    "te_drill_flange": dict(te=["te_backcap", "te_spider_in", "te_ptfe_washer", "te_pinion_drill", "te_support_box", "te_race_ball", "te_iris_bevel",
                                "te_iris_flange", "te_rod"], proxies=[], sean=SEAN, fit=["te_backcap", "te_race_ball"]),
    "te_spider_out": dict(te=["te_backcap", "te_psru_housing", "te_planet_out", "te_sun_shaft", "te_carrier_out_top", "te_ptfe_washer"],
                          proxies=["inner_barrel", "outer_barrel", "ptfe_sleeve"], sean=[], fit=["inner_barrel", "te_sun_shaft"]),
}


def ring(r0, r1, z0, z1):
    return Part.makeCylinder(r1, z1 - z0, V(0, 0, z0)).cut(Part.makeCylinder(r0, z1 - z0 + 2, V(0, 0, z0 - 1)))


PROXY = {"outer_barrel": lambda: ring(73.025, 76.2, -300.0, -138.0), "ptfe_sleeve": lambda: ring(69.85, 73.025, -300.0, -138.0),
         "inner_barrel": lambda: ring(66.675, 69.85, -300.0, -114.3)}


def te_shapes(part):
    d = App.openDocument(str(TE / f"{part}.FCStd"))
    try:
        out = {}
        for o in d.Objects:
            if o.TypeId == "PartDesign::Body" or (o.TypeId == "Part::Feature" and not o.getParentGeoFeatureGroup() and not o.Name.endswith("Tool")
                                                   and o.InList == []):
                if o.Shape.isNull() or not o.Shape.Solids:
                    continue
                out[o.Label] = o.Shape.copy()
        return out
    finally:
        App.closeDocument(d.Name)


def sean_shape(name, s8):
    L = s8["links"][name]
    d = App.openDocument(str(S8 / os.path.basename(L["linked_doc"])))
    try:
        o = [x for x in d.Objects if x.Label == L["linked_label"] or x.Name == L["linked_label"]]
        o = o[0] if o else [x for x in d.Objects if x.TypeId == "PartDesign::Body"][0]
        sh = o.Shape.copy()
        sh.Placement = App.Placement()
        sh.transformShape(App.Matrix(*[c for row in L["placement"]["start"] for c in row]))
        sh.translate(V(0, 0, -J))
        return sh
    finally:
        App.closeDocument(d.Name)


def main():
    res = {"part": PART, "rule": __doc__.splitlines()[5:7], "pairs": [], "ok": True}
    me = te_shapes(PART)
    if PART not in me:
        raise RuntimeError(f"{PART}: no Body labelled {PART}")
    sh = me[PART]
    bb = sh.BoundBox
    res["self"] = dict(valid=sh.isValid(), solids=len(sh.Solids), bbox=[round(x, 3) for x in (bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax)],
                       fits_360=bool(max(bb.XLength, bb.YLength, bb.ZLength) <= 360.0))
    res["ok"] &= res["self"]["valid"] and res["self"]["solids"] == 1 and res["self"]["fits_360"]
    nb = NEIGH[PART]
    others = {}
    for p in nb["te"]:
        if not (TE / f"{p}.FCStd").is_file():
            res["pairs"].append(dict(neighbour=p, missing=True))
            continue
        for iid, s in te_shapes(p).items():
            others[(p, iid)] = s
    for p in nb["proxies"]:
        others[(p, p)] = PROXY[p]()
    s8 = json.loads((ROOT / "results/probes/step8_assembly.json").read_text(encoding="utf-8"))
    for p in nb["sean"]:
        others[(p, p)] = sean_shape(p, s8)
    for (p, iid), o in others.items():
        if not bb.intersect(o.BoundBox) and sh.distToShape(o)[0] > 50:
            res["pairs"].append(dict(neighbour=p, id=iid, overlap=0.0, gap=">50"))
            continue
        ov = sh.common(o).Volume if bb.intersect(o.BoundBox) else 0.0
        gap = sh.distToShape(o)[0]
        row = dict(neighbour=p, id=iid, overlap=round(ov, 4), gap=round(gap, 3), fit=p in nb["fit"])
        ok = ov <= 0.01
        if p in nb["sean"]:
            ok = ok and gap >= MIN_GAP_MOVING - 1e-6
            row["min_gap"] = MIN_GAP_MOVING
        row["ok"] = bool(ok)
        res["ok"] &= ok
        res["pairs"].append(row)
    out = ROOT / "results" / "topend" / f"te6a_local_{PART}.json"
    out.write_text(json.dumps(res, indent=1), encoding="utf-8")
    bad = [r for r in res["pairs"] if r.get("ok") is False]
    print(f"{'TE6A_LOCAL_OK' if res['ok'] else 'TE6A_LOCAL_FAIL'} {PART} {len(res['pairs'])} pairs, {len(bad)} failing -> {out}", flush=True)


try:
    main()
except Exception:
    traceback.print_exc()
    print(f"TE6A_LOCAL_FAIL {PART} (exception)", flush=True)
