"""Step 12.2 / 12.3 planner (system Python): T3D-0 input gate, jig poses, source rows, solid recipes, pair classes, cross-sketch rows.

Writes <out>/plan.json for the FreeCAD stage (s3d_fc.py) plus input_gate.json, not_modelled.json, cross_sketch.json.
Every number comes from params.yaml + overlay through sketch_loader.Params and check_stack.evaluate_spec; recipes carry
evaluated coordinates only (mm, z_S). Detail 12.2 build rules 1 to 8; test plan step12.2_test_plan.md rules.
Step 12.3 (step12.3_test_plan.md interface (a) to (c), Amendment R1): DELETE ids are not modelled; design_12.3.yaml rows
merge into their host spec (replace geometry, keep spec neighbours, add design neighbours; other sketches' rows of the
id superseded; a design neighbour entry governs its pair); proposed_overlay_12.3.yaml is a layer applied after T3D-0
(params + proposed + overlay, overlay winning) for every expectation except the input gate.
"""
import copy
import hashlib
import json
import math
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SK = ROOT / "docs" / "sketches"
if str(SK) not in sys.path:
    sys.path.insert(0, str(SK))
import check_stack as C  # noqa: E402
import sketch_loader as L  # noqa: E402
import sketch_common as SC  # noqa: E402

POSES = ("load", "start", "capture_end", "park", "top_stop")
ORDER = ("s4", "s3", "s6", "s2", "s1")
REV = {"s4": "r8", "s3": "r14", "s6": "r7", "s2": "r16", "s1": "r16"}
ANNOT = ("line", "arrow", "callout")
SEC = ("section", "section_true", "section_poly", "section_arc")
BASE_PARTS = {"receiver": "receiver.FCStd", "holder": "holder.FCStd", "wingnut": "nut.FCStd", "collet": None}
GROW = 10.0
SENTINEL = "SKETCH3D BUILD COMPLETE"
# Amendment A2 (orchestrator rulings, 2026-12-05): not modelled, with these reasons
EXCLUDE = {
    "drill_tube_stub": "S4 figure crop (cut line at z_A 330), not a part extent",
    **{f"foot_bolt_{k}": "fastener (Detail 12.2 rule 4)" for k in "abc"},
    "standoffs_c": "fastener, M3 hex standoffs (Detail 12.2 rule 4); screw a and b copies not built",
    # Amendment A3-2
    "core_100": "S4 figure configuration (Q10 core on the carrier), not a jig-pose part",
    "carrier": "S4 figure configuration (Q10 core on the carrier), not a jig-pose part",
    "flange_bolts": "fastener (Detail 12.2 rule 4)",
    **{f"nut_screws_{k}": "fastener (Detail 12.2 rule 4)" for k in "abc"},
    "race": "balls (Detail 12.2 rule 4)",
}
# A3-5: C pairs whose open gap is the designed clearance (other views G 0): verdict ok, tag view_disagreement
VIEW_DISAGREE = {"back_cap|drill_tube": "(drill.barrel_socket_d - drill.tube_od) / 2"}
# A3-4: nesting tags build_artefact only when the outer solid has one of these full-fill forms, and (12.3 cross-review T6)
# the outer row is not a 12.3 design row (revision '12.3' rows are exact geometry)
STANDIN_FORMS = ("place_round", "place_radial", "plan_poly", "depth", "assumed_envelope")
STANDIN_EXEMPT_REVISION = "12.3"
# Simplifications that name a feature the 2D row omits (A3-4; cross-review section 2). 12.3 cross-review T6: a ROW_OMITS
# stand-in tags a finding only when its location lies in the omitted feature (zone below, evaluated keys)
ROW_OMITS = {"stabilizer_ring": "revolved section omits the roller pockets r 100 to 112 (cross-review 2: not in the 2D section row)"}
ROW_OMIT_ZONES = {"stabilizer_ring": {"r": ["stabilizer.ring_id / 2", "stabilizer.pocket_r_out"], "angles": "stabilizer.roller_angle",
                                      "half_width": "stabilizer.pocket_half_width"}}
# 12.3 visual gate F7: second section plane, column c radial s = frame_upper.radius (rail_c centreline, bracket c)
SECTION_PLANES = {"s_c": {"theta": "jackscrew.angle[2]", "s": "frame_upper.radius"},
                  # 12.4 (R2-1): rail c on the column inboard face; plane through the rail centre
                  "s_c_rail": {"theta": "jackscrew.angle[2]", "s": "frame_upper.radius - profile.width / 2 - guide.rail_height / 2"},
                  # 12.4 6b Y1: t-z cut through cell 2 of the bottom-bracket torsion box (column c)
                  "bb_cell": {"theta": "jackscrew.angle[2]", "s": "(bottom_bracket.diaphragms[0] + bottom_bracket.diaphragms[1]) / 2"}}
PINION_FAMILY = {"pinion": "pinion_c", "iris_pinion": "iris_pinion_c"}
# Step 12.3 (a): deleted ids, reason as the test plan (T3D-1 compares exactly)
DELETE = {i: "deleted, Design Notes 26" for i in ("base_plate", "gear_guard_1", "gear_guard_2", "gear_guard_3")}
DELETE.update({i: "superseded, Detail 12.3 R1" for i in ("hanger_210_150", "hanger_210_270", "hanger_330_270", "hanger_330_30",
                                                         "hanger_90_150", "hanger_90_30")})
OVL13 = HERE / "proposed_overlay_12.3.yaml"
DESIGN = HERE / "design_12.3.yaml"
DESIGN_REV = "12.3"
# Step 12.4 (step12.4_test_plan.md interface): second overlay and design layer, last wins
OVL14 = HERE / "proposed_overlay_12.4.yaml"
DESIGN14 = HERE / "design_12.4.yaml"
DESIGN_REV14 = "12.4"
R2_REASON = "superseded, Detail 12.4 R2"
SEAT_REASON = "deleted, Design Notes 28"
DELETE.update({f"stab_{k}_{x}": R2_REASON for k in ("plate", "top", "post", "ear") for x in "abc"})
DELETE.update({i: SEAT_REASON for i in ("receiver_seat", "receiver_seat_angle_px", "receiver_seat_angle_nx")})


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


# ---------------------------------------------------------------- inputs

def load_inputs():
    P = L.Params()
    raw = {s: L.load_spec(SK / f"{s}_spec.yaml") for s in ORDER}
    return P, raw


def overlay13():
    return L.flatten(L.load_yaml(OVL13)) if OVL13.is_file() else {}


def overlay14():
    return L.flatten(L.load_yaml(OVL14)) if OVL14.is_file() else {}


def design():
    """design_12.3 then design_12.4: a 12.4 row with an existing id replaces it; rows carry `_rev`; other 12.4 top-level
    keys win except `delete` (12.4 only)."""
    d13 = L.load_yaml(DESIGN) if DESIGN.is_file() else {}
    d14 = L.load_yaml(DESIGN14) if DESIGN14.is_file() else {}
    out = {**(d13 or {}), **{k: v for k, v in (d14 or {}).items() if k not in ("rows", "delete")}}
    rows = {r["id"]: {**r, "_rev": DESIGN_REV} for r in (d13 or {}).get("rows") or []}
    rows.update({r["id"]: {**r, "_rev": DESIGN_REV14} for r in (d14 or {}).get("rows") or []})
    out["rows"] = list(rows.values())
    out["delete"] = list((d14 or {}).get("delete") or [])
    return out


def _delete14():
    for d in design_rows():
        if d.get("role") == "receiver_support":
            DELETE[d["id"]] = SEAT_REASON
    for e in design().get("delete") or []:
        if isinstance(e, dict) and e.get("id"):
            DELETE[e["id"]] = e["reason"] if e.get("reason") in (R2_REASON, SEAT_REASON) else R2_REASON


def design_rows():
    return list(design().get("rows") or [])


def params13():
    """12.3 (c) + 12.4: params.yaml + proposed_params with the 12.3 then the 12.4 overlay leaves applied last; they win."""
    P = L.Params()
    P.leaves = {**P.leaves, **overlay13(), **overlay14()}
    return P


def keys_changed14(ovl14):
    P = L.Params()
    P.leaves = {**P.leaves, **overlay13()}
    return sorted(k for k, v in ovl14.items() if not P.has(k) or P.get(k) != v.get("value"))


def keys_changed(ovl):
    P = L.Params()
    return sorted(k for k, v in ovl.items() if not P.has(k) or P.get(k) != v.get("value"))


def apply_design(s, feats):
    """12.3 (b) merge rule: a design row replaces its id's geometry in its host sketch (spec neighbours kept, design
    neighbours added and flagged _design); the id's rows in other sketches are _superseded; a new id is appended."""
    dr = {d["id"]: d for d in design_rows()}
    out, have = [], set()
    for row in feats:
        d = dr.get(row["id"])
        if d is None:
            out.append(row)
            continue
        if d.get("sketch") == s:
            new = copy.deepcopy({k: v for k, v in d.items() if k != "neighbours"})
            new["neighbours"] = list(row.get("neighbours") or []) + [{**nb, "_design": True} for nb in d.get("neighbours") or []]
            new["_design"] = True
            out.append(new)
            have.add(row["id"])
        else:
            out.append({**row, "_superseded": True})
    for d in design_rows():
        if d.get("sketch") == s and d["id"] not in have:
            new = copy.deepcopy(d)
            new["neighbours"] = [{**nb, "_design": True} for nb in d.get("neighbours") or []]
            new["_design"] = True
            out.append(new)
    return out


def records():
    return {s: SK / f"{s}_checks_{REV[s]}.json" for s in ORDER}


def input_gate(P, perturb=None):
    """T3D-0: each keys_read key of the five records evaluated here against its recorded value. perturb: key whose
    evaluated value is changed (control keys_read)."""
    rows = []
    for s, path in records().items():
        for k, v in json.loads(path.read_text(encoding="utf-8"))["keys_read"].items():
            ev = P.get(k)
            if perturb == k:
                ev = (ev + 1.0) if isinstance(ev, (int, float)) and not isinstance(ev, bool) else f"{ev}__control"
            rows.append({"sketch": s, "key": k, "recorded": v["value"], "evaluated": ev, "ok": ev == v["value"]})
    return {"rows": rows, "ok": all(r["ok"] for r in rows)}


def _remap(obj, table):
    if obj.get("stop_overtravel"):   # A3-3: flagged neighbour entries apply at top_stop only
        table = {**table, "park": ["top_stop"]}
    if obj.get("poses"):
        new = sorted({q for p in obj["poses"] for q in table.get(p, [p])})
        obj["poses"] = new or ["__absent__"]


def jig_specs(P, raw):
    """Rule 6 poses: the four S1 pose-table poses and top_stop = park + jackscrew.top_stop_overtravel. S4 (poses carrier,
    liner) takes the S1 tips and vars as numbers; carrier rows apply at every jig pose, liner rows at none."""
    out = {}
    s1 = C.evaluate_spec(P, raw["s1"])
    for s, spec in raw.items():
        sp = copy.deepcopy(spec)
        sp["features"] = apply_design(s, sp["features"])
        if s == "s4":
            base = []
            for p in raw["s1"]["poses"]:
                ps = s1["poses"][p["id"]]
                base.append({"id": p["id"], "tip_z": ps["tip_z_A"], "vars": {k: ps["vars_z_A"][k] for k in (p.get("vars") or {})}})
            table = {"carrier": list(POSES), "liner": []}
        else:
            base, table = [p for p in sp["poses"] if p["id"] in POSES], {"park": ["park", "top_stop"]}
        park = next(p for p in base if p["id"] == "park")
        ts = copy.deepcopy(park)
        ts["id"] = "top_stop"
        ts["tip_z"] = f"({park['tip_z']}) + jackscrew.top_stop_overtravel"
        sp["poses"] = base + [ts]
        nb_table = {**table, "park": ["park"]} if "park" in table else table   # A3-3: park entries not carried to top_stop
        for row in sp["features"]:
            _remap(row, table)
            for nb in row.get("neighbours") or []:
                _remap(nb, nb_table)
        out[s] = sp
    return out


def usable_form(row):
    if row.get("kind") in ANNOT or not row.get("z_rule") or row.get("_superseded"):
        return None
    if any(row.get(k) is not None for k in SEC):
        return "section"
    if row.get("plan_poly"):
        return "plan_poly"
    if row.get("_design") and row.get("ends"):   # 12.3 (b): design strut between its ends, no plan form
        return "ends"
    if row.get("place"):
        return "place_" + row["place"].get("footprint", "round")
    if row.get("depth") is not None and row.get("axis") in ("Z", None):
        return "depth"
    return None


def nm_reason(rows):
    s, row = rows[0]
    k = row.get("kind")
    if k in ANNOT:
        return f"annotation (kind {k}, {s})"
    why = []
    for s, row in rows:
        if row.get("deleted"):   # 12.3 design row with no geometry (R1 gate item 4)
            return row["deleted"]
        if row.get("_superseded"):
            continue
        f = usable_form(row)
        if not row.get("z_rule"):
            why.append(f"{s}: no z_rule")
        elif f is None:
            why.append(f"{s}: no usable form (kind {row.get('kind')}, fields " + ", ".join(sorted(x for x in ("sector", "vertices", "depth", "place", "plan_poly") if row.get(x) is not None)) + ")")
        else:
            why.append(f"{s}: {f} row applies at no jig pose (poses {row.get('poses')})")
    return "; ".join(why)


# ---------------------------------------------------------------- recipes (evaluated geometry; z in z_S)

def _names(stack, pose):
    return stack["poses"][pose]["vars_z_A"]


def _zs(P, v):
    return C.to_shop_floor(float(v), P)


def section_profile(P, names, row, rec):
    """Half-section polygons [(r, z_S)] of a drill-axis row (rule 2 (a), rule 4 bevel rim)."""
    zr = (rec["z_min"], rec["z_max"])
    if row.get("section_poly") or row.get("section_arc"):
        return [pts for side, pts in SC.groove_section_polys(P, names, row) if side > 0], "groove_section_polys"
    if row.get("section_true"):   # S4 true section (the drawn piece) before the plain section annulus
        return [pts for name, side, pts in SC.section_true_polys(P, names, row) if side > 0], "section_true_polys"
    return [list(p) for p in SC.top_end_half_pieces(P, names, row, zr)], "top_end_half_pieces"


def place_prims(rec, zband):
    pl = rec["place"]
    if pl["footprint"] == "radial":
        pts = C.radial_corners(pl["r_in"], pl["r_out"], pl["theta"], pl["half_width"], pl["rot"])
        return [{"type": "prism", "polys": [pts], "z": zband}]
    th, w = pl["theta"], pl["half_width"]
    p0 = (pl["r_in"] * C.cosd(th), pl["r_in"] * C.sind(th))
    p1 = (pl["r_out"] * C.cosd(th), pl["r_out"] * C.sind(th))
    if abs(pl["r_out"] - pl["r_in"]) < 1e-9:
        return [{"type": "cyl", "c": p0, "r": w, "z": zband}]
    return [{"type": "cyl", "c": p0, "r": w, "z": zband}, {"type": "cyl", "c": p1, "r": w, "z": zband},
            {"type": "prism", "polys": [C.radial_corners(pl["r_in"], pl["r_out"], th, w, 0)], "z": zband}]


def pinion_vertices_row(specs, fid):
    fam = PINION_FAMILY.get(fid[:-2])
    for s in ORDER:
        for i in ([fid, fam] if fam else [fid]):
            for row in specs[s]["features"]:
                if row["id"] == i and row.get("vertices"):
                    return s, row
    return None, None


def recipe(P, specs, stacks, sketch, form, row, pose):
    """(prims, extras) of a source row at a pose. extras: simplification, xy_exempt, axis_theta, notes."""
    st = stacks[sketch]
    rec = st["poses"][pose]["features"][row["id"]]
    names = _names(st, pose)
    lo, hi = rec["z_min"], rec["z_max"]
    ext = {"axis_theta": None}
    if lo > hi:
        ext["note"] = f"z band inverted in evaluate_spec ({lo:.2f} > {hi:.2f}); solid spans the sorted band"
    zband = [min(lo, hi), max(lo, hi)]
    if "place" in rec and rec["place"]["footprint"] == "radial" or ("place" in rec and abs(rec["place"]["r_c"]) > 1e-9):
        ext["axis_theta"] = rec["place"]["theta"]
    kind, fid = row.get("kind"), row["id"]
    if isinstance(row.get("ends"), dict):   # B1 (cross-review Q1): strut cylinder D hanger.strut_od between the spec ends
        b = [float(C.eval_expr(e, P, names)) for e in row["ends"]["bottom"]]
        tp = [float(C.eval_expr(e, P, names)) for e in row["ends"]["top"]]
        b[2], tp[2] = C.to_shop_floor(b[2], P), C.to_shop_floor(tp[2], P)
        ext["built_as"] = ("B1: cylinder D hanger.strut_od from ends.bottom to ends.top (inclined strut), ends cut on the "
                           "row's z band (node-block top, ring underside)")
        return [{"type": "strut", "a": b, "b": tp, "r": P.get("hanger.strut_od") / 2, "z": zband}], ext
    if form == "section":
        polys, how = section_profile(P, names, row, rec)
        prims = [{"type": "revolve_z", "polys": polys}]
        ext["builder"] = how
        if fid in ROW_OMITS:
            ext["simplification"] = ROW_OMITS[fid]
        if kind == "gear":
            ext["simplification"] = "rule 4: bevel gear as its revolved half-section with the tooth rim (top_end_half_pieces, bevel_tooth_rim)"
        return prims, ext
    if form == "plan_poly" and row.get("bodies"):   # 12.4: one solid fused from several prisms
        prims = []
        for b in row["bodies"]:
            z = sorted(C.to_shop_floor(float(C.eval_expr(b["z_rule"][k], P, names)), P) for k in ("z_min", "z_max"))
            polys = [[(float(C.eval_expr(v[0], P, names)), float(C.eval_expr(v[1], P, names))) for v in poly] for poly in b["plan_poly"]]
            prims.append({"type": "prism", "polys": polys, "z": z, **({"cut": True} if b.get("void") else {})})
        ext["built_as"] = ("bodies: " + "; ".join(b["part"] for b in row["bodies"] if not b.get("void")) + " (fused)"
                           + ("; less " + "; ".join(b["part"] for b in row["bodies"] if b.get("void")) if any(b.get("void") for b in row["bodies"]) else ""))
        return prims, ext
    if form == "plan_poly":
        pcs = rec["plan_pieces"]
        polys = [list(p) for p in pcs if len(p) >= 3]
        ext["dropped_segments"] = len(pcs) - len(polys)
        return [{"type": "prism", "polys": polys, "z": zband}], ext
    if form.startswith("place_"):
        if fid.startswith("liftmotor_") and row.get("place", {}).get("footprint") == "round":
            pl, b = rec["place"], P.get("liftmotor.body")
            rot = P.get("liftmotor.plan_rot")
            pts = C.radial_corners(pl["r_c"] - b / 2, pl["r_c"] + b / 2, pl["theta"], b / 2, rot)
            ext.update(simplification="rule 4: lift motor as the liftmotor.body frame box at plan rot liftmotor.plan_rot",
                       xy_exempt=True)
            return [{"type": "prism", "polys": [pts], "z": zband}], ext
        if kind == "gear" and rec["place"]["footprint"] == "radial":
            vs, vrow = pinion_vertices_row(specs, fid)
            if vrow is not None:
                pcs = SC.pinion_section_pieces(P, names, vrow, rec)
                zc = (rec["z_min"] + rec["z_max"]) / 2
                # upper pieces as (u, h) about the pinion axis; revolved 360 deg about the radial axis
                prof = []
                for nm, pts in pcs:
                    if nm.endswith("upper"):
                        prof.append([(abs(u), z - zc) for u, z in pts])
                ext.update(simplification=f"rule 4: pinion trapezoid ({vrow['id']} vertices, {vs}) revolved about the radial axis",
                           xy_exempt=True)
                return [{"type": "revolve_radial", "theta": rec["place"]["theta"], "zc": zc, "polys": prof}], ext
        if kind == "gear":
            ext["simplification"] = "rule 4: gear blank at its drawn footprint (tip diameter)"
        if kind == "screw":
            ext["simplification"] = "rule 4: screw as a cylinder at its drawn footprint (major diameter)"
        return place_prims(rec, zband), ext
    if form == "depth":
        r = max(abs(v) for v in rec["depth"])
        ext["simplification"] = "rule 2 (d): depth-only row, cylinder of radius max |depth| on the drill axis (containment bound)"
        return [{"type": "cyl", "c": (0.0, 0.0), "r": r, "z": zband}], ext
    raise ValueError(form)


def seat_angles(P):
    """12.3 visual gate F3: the two receiver-seat hanger angles (receiver_seat.form) as ASSUMED envelopes: L section
    receiver_seat.angle_leg x angle_thickness, vertical leg on the plate-support inner face, horizontal leg under the
    seat, length receiver_seat.size_y. Fixed. Only when the design file carries the receiver seat."""
    if (design().get("receiver_seat") or {}).get("seat_id") != "receiver_seat" or "receiver_seat" in DELETE:
        return []
    hx = P.get("frame.support_x") - P.get("profile.width") / 2
    leg, t, hy = P.get("receiver_seat.angle_leg"), P.get("receiver_seat.angle_thickness"), P.get("receiver_seat.size_y") / 2
    zb = -P.get("receiver_seat.thickness")
    zs = lambda v: C.to_shop_floor(v, P)  # noqa: E731
    out = []
    for sg, nm in ((1, "px"), (-1, "nx")):
        def box(x0, x1):
            a, b = sorted((sg * x0, sg * x1))
            return [[a, -hy], [b, -hy], [b, hy], [a, hy]]
        out.append({"id": f"receiver_seat_angle_{nm}", "source_sketch": "s2", "revision": DESIGN_REV, "form": "assumed_envelope", "status": "ASSUMED",
                    "moves": False, "kind": "envelope", "axis_theta": None,
                    "simplification": f"12.3 F3: receiver-seat hanger angle {leg:g} x {leg:g} x {t:g} (receiver_seat.form), L section on the support inner face x {sg * hx:+g}, bolts not drawn",
                    "prims": [{"type": "prism", "polys": [box(hx - t, hx)], "z": [zs(zb - leg), zs(zb)]},
                              {"type": "prism", "polys": [box(hx - leg, hx)], "z": [zs(zb - t), zs(zb)]}]})
    return out


def exp_box(rec, form):
    z = [rec["z_min"], rec["z_max"]]
    if form == "plan_poly":
        return rec["plan_x"], rec["plan_y"], z
    if "place" in rec:
        return rec["place"]["x"], rec["place"]["y"], z
    r = max(abs(v) for v in rec["depth"])
    return [-r, r], [-r, r], z


# ---------------------------------------------------------------- classes (T3D-3)

def views(P, specs, pose, ids):
    idx, gov = {}, {}
    dpairs = {tuple(sorted((d["id"], nb["id"]))) for d in design_rows() for nb in d.get("neighbours") or []}
    for s in ORDER:
        for row in specs[s]["features"]:
            if not C.applies(row, pose) or row["id"] in DELETE:
                continue
            for nb in row.get("neighbours") or []:
                if not C.applies(nb, pose) or nb.get("id") == row["id"] or nb.get("id") in DELETE:
                    continue
                pair = tuple(sorted((row["id"], nb["id"])))
                if pair in dpairs and not nb.get("_design"):   # 12.3 (b): a design entry governs its pair
                    continue
                g = nb.get("g_min")
                g = float(g) if isinstance(g, (int, float)) else (C.eval_expr(g, P, {}) if g is not None else None)
                e = idx.setdefault(pair, [])
                e.append((s, nb["class"], g, str(nb.get("source", "")).lower()))
                if nb.get("stop_overtravel"):
                    gov.setdefault(pair, []).append(e[-1])
                for ax, cl in (nb.get("class_by_axes") or {}).items():
                    e.append((f"{s}:{ax}", cl, g, ""))
    for pair, ents in gov.items():   # A3-3: flagged entries are the only views of their pair and its _a/_b counterparts
        idx[pair] = list(ents)
        for k in "ab":
            alt = tuple(sorted(x[:-1] + k if x.endswith("_c") else x for x in pair))
            if alt != pair and set(alt) <= ids:
                idx[alt] = list(ents)
    return idx


def class3d(entries):
    cls = {e[1] for e in entries}
    if "C" in cls:
        return "C", None
    if any(e[1] == "N" and "mesh" in e[3] for e in entries):
        return "M", None
    if "N" in cls:
        return "N", None
    if "G" in cls:
        return "G", max(e[2] for e in entries if e[1] == "G" and e[2] is not None)
    return "F", None


def class_key(a, b):
    def k(x, y):
        if x.get("copy_of"):
            return x["copy_of"]
        sc = y.get("screw") if y.get("copy_of") else None
        return x["id"][:-1] + "c" if sc and x["id"].endswith("_" + sc) else x["id"]
    return tuple(sorted((k(a, b), k(b, a))))


# ---------------------------------------------------------------- plan

def head_sha():
    return subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()


def build_plan(control=None, target=None):
    _, raw = load_inputs()
    _delete14()
    P = params13()   # 12.3 (c): every expectation after T3D-0 reads the overlay layer
    specs = jig_specs(P, raw)
    stacks = {s: C.evaluate_spec(P, sp) for s, sp in specs.items()}
    rows_by_id = {}
    for s in ORDER:
        for row in specs[s]["features"]:
            rows_by_id.setdefault(row["id"], []).append((s, row))
    spec_ids = {r["id"] for sp in raw.values() for r in sp["features"]}
    raw_ids = sorted(spec_ids | {d["id"] for d in design_rows()})
    source, nm = {}, []
    for i in raw_ids:
        source[i] = None
        if i in EXCLUDE:
            nm.append({"id": i, "reason": EXCLUDE[i]})
            continue
        if i in DELETE:
            nm.append({"id": i, "reason": DELETE[i]})
            continue
        for s, row in rows_by_id[i]:
            f = usable_form(row)
            if f and any(C.applies(row, p) for p in POSES):
                source[i] = (s, f, row)
                break
        if source[i] is None:
            nm.append({"id": i, "reason": nm_reason(rows_by_id[i])})
    for i in ("receiver_seat_angle_px", "receiver_seat_angle_nx"):   # 12.4 G2: generated seat angles, deleted with the seat
        if i in DELETE and i not in source:
            nm.append({"id": i, "reason": DELETE[i]})

    # rule 4: screw-train rows drawn for screw c only, rotated to a and b through the S2 screw angles
    s2 = stacks["s2"]["poses"]["load"]["features"]
    rot = {k: s2[f"screw_{k}"]["place"]["theta"] - s2["screw_c"]["place"]["theta"] for k in "ab"}
    copies = []
    for i, src in source.items():
        if src and i.endswith("_c") and not any(i[:-1] + k in source for k in "ab"):
            if "jackscrew.angle[2]" in json.dumps(src[2].get("place") or src[2].get("plan_poly"), default=str):
                copies.append(i)

    base_files = {}
    for i, f in BASE_PARTS.items():
        if f is None:
            d = P.get("core.diameter_nominal")
            f = f"collet_{int(d):03d}p{int(round((d - int(d)) * 10))}_clamped_Kd1.FCStd"   # B2: Kd1, as the holder
        base_files[i] = f"parts_cache/{f}"

    poses = {}
    for pose in POSES:
        sols = []
        for i in raw_ids:
            if source[i] is None:
                continue
            # A3-1: geometry at a pose from the first usable row in ORDER that applies there
            src = next(((s_, usable_form(r_), r_) for s_, r_ in rows_by_id[i] if usable_form(r_) and C.applies(r_, pose)), None)
            if src is None:
                continue
            s, f, row = src
            if control == "drop_row" and i == target["id"]:
                continue
            rec = stacks[s]["poses"][pose]["features"][i]
            sol = {"id": i, "source_sketch": s, "revision": row.get("_rev", DESIGN_REV) if row.get("_design") else REV[s], "form": f,
                   "moves": bool(row.get("moves")), "kind": row.get("kind")}
            if row.get("_design"):
                sol["design_role"] = row.get("role")
            if i in BASE_PARTS:
                s1rec = stacks["s1"]["poses"][pose]["features"][i]
                s1row = next(r for ss, r in rows_by_id[i] if ss == "s1")
                ex = exp_box(s1rec, usable_form(s1row))
                # B2 (cross-review 3.4): receiver and collet on the receiver-floor datum (model z 0 = floor); holder and
                # wing nut on their S1 row bottoms (Step 7 placements agree)
                datum = C.to_shop_floor(_names(stacks["s1"], pose)["receiver_floor"], P) if i in ("receiver", "collet")                     else min(s1rec["z_min"], s1rec["z_max"])
                sol.update(form="base_part", source_sketch="step7", revision=None, axis_theta=None,
                           base={"file": base_files[i], "s1_box": ex, "datum_z": datum,
                                 "datum": "receiver_floor (model z 0)" if i in ("receiver", "collet") else "model z_min on the S1 row z_min"})
                sols.append(sol)
                continue
            prims, ext = recipe(P, specs, stacks, s, f, row, pose)
            sol.update(ext)
            sol["prims"] = prims
            sol["expected_box"] = exp_box(rec, f)
            if control == "shift_band" and i == target["id"] and pose == target["pose"]:
                sol["translate"] = [0.0, 0.0, target["dz"]]
            sols.append(sol)
            if i in copies:
                for k in "ab":
                    c = copy.deepcopy(sol)
                    c.update(id=i[:-1] + k, form="rotated_copy", copy_of=i, screw=k, rotate_z=rot[k])
                    c.pop("expected_box", None)
                    if c.get("axis_theta") is not None:
                        c["axis_theta"] = (c["axis_theta"] + rot[k]) % 360
                    sols.append(c)
        # rule 5: ASSUMED envelopes (other developer); extents are Engineer stand-ins read from drill keys
        g = _names(stacks["s6"], pose)
        tip = g["tip"]
        zs = lambda v: C.to_shop_floor(v, P)  # noqa: E731
        env = [
            ("iris_envelope", "iris (other developer): annulus iris.throat_open_radius to drill.inner_barrel_id / 2 over the head band tip to head_top",
             P.get("iris.throat_open_radius"), P.get("drill.inner_barrel_id") / 2, zs(tip), zs(g["head_top"])),
            ("spider_joint_envelope", "spider-to-inner-barrel joint (other developer): disc r drill.inner_barrel_id / 2 from drill_top to the barrel socket floor",
             0.0, P.get("drill.inner_barrel_id") / 2, zs(g["drill_top"]), zs(tip + P.get("drill.barrel_socket_floor_above_tip"))),
        ]
        for eid, why, r0, r1, z0, z1 in env:
            prof = [[(r0, z0), (r1, z0), (r1, z1), (r0, z1)]]
            sols.append({"id": eid, "source_sketch": "s6", "revision": REV["s6"], "form": "assumed_envelope", "status": "ASSUMED",
                         "moves": True, "kind": "envelope", "axis_theta": None, "simplification": "rule 5: " + why,
                         "prims": [{"type": "revolve_z", "polys": prof}]})
        sols += seat_angles(P)
        if control == "move_part" and pose == target["pose"]:
            for sdict in sols:
                if sdict["id"] == target["pair"][0]:
                    sdict["translate"] = target["translate"]
        if control == "push_c" and pose == target["pose"]:
            for sdict in sols:
                if sdict["id"] == target["pair"][0]:
                    sdict["translate"] = target["translate"]
        # classes of every solid pair at the pose
        vw = views(P, specs, pose, set(raw_ids))
        cls = {}
        for x in range(len(sols)):
            for y in range(x + 1, len(sols)):
                a, b = sols[x], sols[y]
                e = vw.get(class_key(a, b), [])
                if not e:
                    continue
                c, gm = class3d(e)
                cls["|".join(sorted((a["id"], b["id"])))] = {"class": c, "g_min": gm,
                                                              "views": sorted({(v, k) for v, k, _, _ in e}),
                                                              "sources": sorted({src for _, _, _, src in e if src})[:3]}
        poses[pose] = {"tip_z_S": stacks["s1"]["poses"][pose]["tip_z_S"], "solids": sols, "classes": cls}

    # cross-sketch rows (T3D-2): comparison rows of the same id in other specs, differences above 0.01
    fields = (("z_min", lambda r: r.get("z_min")), ("z_max", lambda r: r.get("z_max")),
              ("place_x", lambda r: r.get("place", {}).get("x")), ("place_y", lambda r: r.get("place", {}).get("y")),
              ("plan_x", lambda r: r.get("plan_x")), ("plan_y", lambda r: r.get("plan_y")))

    def delta(a, b):
        if isinstance(a, list):
            return max((b[k] - a[k] for k in (0, 1)), key=abs)
        return b - a
    cross = []
    for i, src0 in source.items():
        if src0 is None:
            continue
        for p in POSES:   # A3-1: the source sketch at each pose
            src = next(((s_, r_) for s_, r_ in rows_by_id[i] if usable_form(r_) and C.applies(r_, p)), None)
            if src is None:
                continue
            for s, row in rows_by_id[i]:
                if s == src[0] or row.get("kind") in ANNOT or row.get("_superseded"):
                    continue
                a, b = stacks[src[0]]["poses"][p]["features"].get(i), stacks[s]["poses"][p]["features"].get(i)
                if a is None or b is None:
                    continue
                for name, get in fields:
                    va, vb = get(a), get(b)
                    if va is not None and vb is not None and abs(delta(va, vb)) > 0.01:
                        cross.append({"id": i, "specs": [src[0], s], "pose": p, "field": name, "delta": delta(va, vb)})
    s23 = raw["s2"]["s2_checks"]["S2-3"]
    inputs = {"params.yaml": sha(ROOT / "params.yaml"), "docs/sketches/proposed_params.yaml": sha(SK / "proposed_params.yaml")}
    layer = {"overlay_12_3": {"path": OVL13.relative_to(ROOT).as_posix(), "sha256": L.sha256(OVL13), "keys_changed": keys_changed(overlay13())},
             "design_12_3": {"path": DESIGN.relative_to(ROOT).as_posix(), "sha256": L.sha256(DESIGN)}} if OVL13.is_file() and DESIGN.is_file() else {}
    if OVL14.is_file() and DESIGN14.is_file():
        layer.update({"overlay_12_4": {"path": OVL14.relative_to(ROOT).as_posix(), "sha256": L.sha256(OVL14), "keys_changed": keys_changed14(overlay14())},
                      "design_12_4": {"path": DESIGN14.relative_to(ROOT).as_posix(), "sha256": L.sha256(DESIGN14)}})
    for s in ORDER:
        inputs[f"docs/sketches/{s}_spec.yaml"] = sha(SK / f"{s}_spec.yaml")
        inputs[records()[s].relative_to(ROOT).as_posix()] = sha(records()[s])
    return {
        "root": str(ROOT), "head_sha": head_sha(), "inputs": inputs, "unique_id_count": len(raw_ids), "poses_order": list(POSES), **layer,
        "poses": poses, "not_modelled": nm, "cross": cross, "copies": copies, "screw_rot": rot,
        "s23": {"pinions": s23["pinions"], "pitch_r": C.eval_expr(s23["pitch_r"], P, {}),
                "heel_offset": C.eval_expr(s23["heel_offset"], P, {})},
        "view_disagree": {k: C.eval_expr(v, P, {}) for k, v in VIEW_DISAGREE.items()}, "standin_forms": list(STANDIN_FORMS),
        "standin_exempt_revision": STANDIN_EXEMPT_REVISION,
        "row_omit_zones": {i: {"r": [C.eval_expr(e, P, {}) for e in z["r"]], "angles": list(P.get(z["angles"])),
                               "half_width": C.eval_expr(z["half_width"], P, {})} for i, z in ROW_OMIT_ZONES.items()},
        "section_planes": {k: {"theta": C.eval_expr(v["theta"], P, {}), "s": C.eval_expr(v["s"], P, {})} for k, v in SECTION_PLANES.items()},
        "col_theta": {x: P.get("jackscrew.angle")[i] for x, i in (("a", 1), ("b", 0), ("c", 2))},
        "grow": GROW, "control": control, "target": target, "sentinel": SENTINEL,
    }
