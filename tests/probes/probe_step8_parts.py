"""Step 8.5 probe for tests/test_step8_parts.py (contract in the suite docstring). Run under freecadcmd from the repo root:
    freecadcmd tests/probes/probe_step8_parts.py
Read-only on output/step8/*.step: opens each STEP, takes each named instance, and measures valid, solids, volume, mass (density by make),
bbox (z_S, start pose), min_dist at the five poses to the ids each instance is checked against plus near neighbours (built instances: the
solid; Quinn ids: the box of the Quinn solid at that pose from solids_<pose>.json, a lower bound on the true distance), holes (concave
cylindrical faces grouped by axis line and radius; c = midpoint of the bore inside the solid), print_bbox (after the module's print
placement, recorded in parts_cache/step8/<part>.json) and the W1 datums measured from the solids as the suite's DATUMS states.
Writes results/probes/step8_parts.json with sentinel PROBE_OK."""
import json
import math
import os
import pathlib
import sys
import time

ROOT = pathlib.Path(os.getcwd())
sys.path.insert(0, str(ROOT / "build_parts"))
import FreeCAD as App  # noqa: E402
import Import  # noqa: E402
import Part  # noqa: E402
import step8lib as L  # noqa: E402

POSES = ("load", "start", "capture_end", "park", "top_stop")
OUT = pathlib.Path(os.environ["STEP8_OUT_DEV"]) / "step8_parts.json" if os.environ.get("STEP8_OUT_DEV") else ROOT / "results" / "probes" / "step8_parts.json"
PARTS85 = ("star_member_c", "star_member_ab", "node_wedge_acute", "node_wedge_obtuse", "foot_gusset", "stand_node_pad", "stand_receiver",
           "collet", "holder", "wingnut", "washer", "loadcell_box")
# built ids that shadow a Quinn id of the same name (suite ALL_INST): the probe never measures the Quinn solid for these
SHADOW = {"loadcell_box", "holder", "wingnut", "washer", "stabilizer_ring"} | {f"foot_gusset_{s}_{x}" for s in "lr" for x in "abc"} | \
         {f"{b}_{x}" for b in ("top_bracket", "bottom_bracket", "roller_carrier", "coupling_sleeve") for x in "abc"}
# Quinn ids every 8.5 instance is measured against when within NEAR of it (plus the suite's clearance ids)
NEAR = 150.0
CLEAR = {"star_member_c": ["loadcell_box"], "foot_gusset_l_c": ["loadcell_box"], "foot_gusset_r_c": ["loadcell_box"],
         "wingnut": ["base_member_a", "base_member_b", "base_member_c", "stand_node"],
         "loadcell_box": ["foot_plate_c", "foot_gusset_l_c", "foot_gusset_r_c", "base_member_c", "floor_pad_c"]}


def load_part(pid):
    doc = App.newDocument("p_" + pid)
    Import.insert(str(L.STEP_DIR / f"{pid}.step"), doc.Name)
    out = {}
    for o in doc.Objects:
        if o.TypeId == "Part::Feature" and o.Shape.Solids:
            sh = o.Shape.copy()
            out[o.Label] = sh
    return out


def _mul(v, k):
    return App.Vector(v.x * k, v.y * k, v.z * k)


def concave_cyl_holes(sh):
    raw = []
    for f in sh.Faces:
        s = f.Surface
        if type(s).__name__ != "Cylinder":
            continue
        u0, u1, v0, v1 = f.ParameterRange
        um, vm = (u0 + u1) / 2.0, (v0 + v1) / 2.0
        pt = f.valueAt(um, vm)
        n = f.normalAt(um, vm)
        ax = s.Axis
        c = s.Center
        rel = pt.sub(c)
        radial = rel.sub(_mul(ax, rel.dot(ax)))
        ax = s.Axis
        if n.dot(radial) >= 0:            # normal away from the axis: a boss, not a bore
            continue
        ts = [v.Point.sub(c).dot(ax) for v in f.Vertexes] or [0.0]
        raw.append({"r": s.Radius, "c": c, "ax": ax, "t0": min(ts), "t1": max(ts)})
    groups = []
    for h in raw:
        for gq in groups:
            if abs(gq["r"] - h["r"]) < 1e-4 and abs(abs(gq["ax"].dot(h["ax"])) - 1.0) < 1e-6:
                d = h["c"].sub(gq["c"])
                off = d.sub(_mul(gq["ax"], d.dot(gq["ax"])))
                if off.Length < 1e-3:
                    sgn = 1.0 if gq["ax"].dot(h["ax"]) > 0 else -1.0
                    base = d.dot(gq["ax"])
                    gq["t0"] = min(gq["t0"], base + sgn * h["t0"], base + sgn * h["t1"])
                    gq["t1"] = max(gq["t1"], base + sgn * h["t0"], base + sgn * h["t1"])
                    break
        else:
            groups.append(dict(h))
    out = []
    for gq in groups:
        mid = gq["c"].add(_mul(gq["ax"], (gq["t0"] + gq["t1"]) / 2.0))
        out.append({"d": round(2.0 * gq["r"], 4), "c": [round(mid.x, 4), round(mid.y, 4), round(mid.z, 4)],
                    "axis": [round(gq["ax"].x, 6), round(gq["ax"].y, 6), round(gq["ax"].z, 6)]})
    return out


def rot_bbox(sh, rots):
    s = sh.copy()
    for ax, ang in rots:
        s.rotate(App.Vector(0, 0, 0), App.Vector(*ax), ang)
    b = s.BoundBox
    return [round(b.XLength, 3), round(b.YLength, 3), round(b.ZLength, 3)]


def ivals(sh, p0, p1):
    e = Part.makeLine(p0, p1)
    com = sh.common(e)
    return sorted((min(p0.distanceToPoint(ed.Vertexes[0].Point), p0.distanceToPoint(ed.Vertexes[-1].Point)),
                   max(p0.distanceToPoint(ed.Vertexes[0].Point), p0.distanceToPoint(ed.Vertexes[-1].Point))) for ed in com.Edges)


def bbox_list(sh):
    try:
        b = sh.optimalBoundingBox(True, False)
    except Exception:
        b = sh.BoundBox
    return [round(v, 4) for v in (b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax)]


def box_gap(a, b):
    dx = max(0.0, max(a[0], b[0]) - min(a[3], b[3]))
    dy = max(0.0, max(a[1], b[1]) - min(a[4], b[4]))
    dz = max(0.0, max(a[2], b[2]) - min(a[5], b[5]))
    return math.sqrt(dx * dx + dy * dy + dz * dz)


def qbox(bb):
    return Part.makeBox(bb[3] - bb[0], bb[4] - bb[1], bb[5] - bb[2], App.Vector(bb[0], bb[1], bb[2]))


def longest_edge_dir(sh):
    e = max((e for e in sh.Edges if type(e.Curve).__name__ in ("Line", "LineSegment")), key=lambda e: e.Length)
    d = e.Vertexes[-1].Point.sub(e.Vertexes[0].Point)
    return d.normalize()


def extent_along(sh, d):
    ts = [v.Point.dot(d) for v in sh.Vertexes]
    return max(ts) - min(ts)


def main():
    t0 = time.time()
    p = L.params()
    g = lambda k: L.G(p, k)
    q = L.derived(p)
    D = g("jig.datum_a_above_floor")
    dens = {"printed": g("printed.density"), "steel": L.DENSITY_NOTE["steel"], "aluminium": L.DENSITY_NOTE["aluminium"], "ptfe": L.DENSITY_NOTE["ptfe"]}
    quinn = {ps: L.quinn(ps) for ps in POSES}
    shapes, meta, owner = {}, {}, {}
    for pid in PARTS85:
        fp = L.STEP_DIR / f"{pid}.step"
        if not fp.exists():
            continue
        meta[pid] = json.loads((L.META_DIR / f"{pid}.json").read_text(encoding="utf-8"))
        for iid, sh in load_part(pid).items():
            shapes[iid] = sh
            owner[iid] = pid
    inst = {}
    for iid, sh in shapes.items():
        pid = owner[iid]
        m = meta[pid]
        mat = m.get("part_material") or m.get("material")
        vol = sh.Volume
        mass = g("loadcell.box_mass") if mat == "bought" else vol * 1e-9 * dens[mat]
        e = {"part": pid, "valid": bool(sh.isValid()), "solids": len(sh.Solids), "volume_mm3": round(vol, 3), "mass_kg": round(mass, 5),
             "material": mat, "bbox": bbox_list(sh), "holes": concave_cyl_holes(sh), "datums": {}, "min_dist": {}}
        pp = m.get("print_placement")
        if pp is not None and mat == "printed":
            e["print_bbox"] = rot_bbox(sh, pp.get(iid, []))
        inst[iid] = e
    # ---------------- min_dist
    for iid, sh in shapes.items():
        e = inst[iid]
        bb = e["bbox"]
        md = {}
        cache = {}
        for oid, osh in shapes.items():
            named = oid in CLEAR.get(iid, []) or iid in CLEAR.get(oid, [])
            if oid == iid or owner[oid] == owner[iid] or (box_gap(bb, inst[oid]["bbox"]) > NEAR and not named):
                continue
            if "collet" in (owner[oid], owner[iid]) and not ({owner[oid], owner[iid]} & {"stand_receiver", "holder"}):
                continue
            d = sh.distToShape(osh)[0]
            md[oid] = {ps: round(d, 4) for ps in POSES}
        for oid in set(quinn["start"]) | set(CLEAR.get(iid, [])):
            if oid in SHADOW or oid in shapes or oid not in quinn["start"]:
                continue
            if box_gap(bb, quinn["start"][oid]["bbox"]) > NEAR and oid not in CLEAR.get(iid, []):
                continue
            row = {}
            for ps in POSES:
                qs = quinn[ps].get(oid)
                if qs is None:
                    continue
                gap = box_gap(bb, qs["bbox"])
                if gap >= 1e-9:
                    row[ps] = round(gap, 4)
                    continue
                key = tuple(round(v, 4) for v in qs["bbox"])          # fixed Quinn items: one solve for every pose
                if key not in cache:
                    cache[key] = round(sh.distToShape(qbox(qs["bbox"]))[0], 4)
                row[ps] = cache[key]
            md[oid] = row
        e["min_dist"] = md
        print("DIST %s %d ids %.1f s" % (iid, len(md), time.time() - t0), flush=True)
    # ---------------- datums (measured from the solids; suite DATUMS)
    V = App.Vector
    for iid in ("star_member_c", "star_member_a", "star_member_b"):
        if iid in shapes:
            sh = shapes[iid]
            inst[iid]["datums"] = {"length": round(extent_along(sh, longest_edge_dir(sh)), 4), "top_z": round(sh.BoundBox.ZMax, 4)}
    w2 = g("profile.width") / 2.0
    for iid, sh in shapes.items():
        if not iid.startswith("node_wedge_"):
            continue
        faces = [f for f in sh.Faces if type(f.Surface).__name__ == "Plane" and abs(abs(f.normalAt(0, 0).x) - 1.0) < 1e-6
                 and abs(abs(f.CenterOfMass.x) - w2) < 1e-4]
        leg = max(f.BoundBox.YLength for f in faces) if faces else None
        inst[iid]["datums"] = {"top_z": round(sh.BoundBox.ZMax, 4), "leg": None if leg is None else round(leg, 4)}
    for iid, sh in shapes.items():
        if not iid.startswith("foot_gusset_"):
            continue
        x = iid[-1]
        th = math.radians({"a": 150.0, "b": 30.0, "c": 270.0}[x])
        u = V(math.cos(th), math.sin(th), 0)
        t = V(-math.sin(th), math.cos(th), 0)
        sg = -1.0 if "_l_" in iid else 1.0
        t0_, t1_ = g("base.foot_gusset_t")
        s0, s1 = g("base.foot_gusset_s")
        wmid = (t0_ + t1_) / 2.0
        zp = sh.BoundBox.ZMin
        thk = []
        for z in (12.0, 20.0, 30.0, 45.0):                  # lines along s on the mid-t section
            a = _mul(u, s0 - 5.0).add(_mul(t, sg * wmid)).add(V(0, 0, zp + z))
            b = _mul(u, s1 + 5.0).add(_mul(t, sg * wmid)).add(V(0, 0, zp + z))
            thk += [iv[1] - iv[0] for iv in ivals(sh, a, b)]
        for s in (300.0, 340.0, 370.0):                     # lines along z on the mid-t section
            a = _mul(u, s).add(_mul(t, sg * wmid)).add(V(0, 0, zp - 5.0))
            b = _mul(u, s).add(_mul(t, sg * wmid)).add(V(0, 0, zp + 120.0))
            thk += [iv[1] - iv[0] for iv in ivals(sh, a, b)]
        inst[iid]["datums"] = {"height": round(sh.BoundBox.ZLength, 4), "wall": round(min(thk), 4) if thk else None}
    if "stand_node_pad" in shapes:
        sh = shapes["stand_node_pad"]
        c = sh.BoundBox.Center
        inst["stand_node_pad"]["datums"] = {"top_z": round(sh.BoundBox.ZMax, 4), "axis_r": round(math.hypot(c.x, c.y), 4)}
    if "stand_receiver" in shapes:
        sh = shapes["stand_receiver"]
        reg = [f for f in sh.Faces if type(f.Surface).__name__ == "Cylinder" and abs(f.Surface.Radius - q["r_reg"]) < 0.01]
        ax = reg[0].Surface.Center if reg else None
        bx, by = g("base.stand_node_bolts")[3]
        z0 = sh.BoundBox.ZMin
        fl = ivals(sh, V(bx + 4.5, by, z0 - 2.0), V(bx + 4.5, by, z0 + 40.0))
        r_pk = (q["cavity_r"] + q["plinth_r"]) / 2.0
        pk = ivals(sh, V(r_pk, 0, z0 - 2.0), V(r_pk, 0, z0 + 40.0))
        inst["stand_receiver"]["datums"] = {"bottom_z": round(z0, 4), "axis_r": None if ax is None else round(math.hypot(ax.x, ax.y), 4),
                                            "flange_thickness": round(fl[0][1] - fl[0][0], 4) if fl else None,
                                            "pocket_floor": round(pk[0][1] - pk[0][0], 4) if pk else None}
    for iid, sh in shapes.items():
        if not iid.startswith("collet_"):
            continue
        cones = [f for f in sh.Faces if type(f.Surface).__name__ == "Cone"]
        zc0 = min(f.BoundBox.ZMin for f in cones) if cones else None
        zc1 = max(f.BoundBox.ZMax for f in cones) if cones else None
        rec = meta["collet"]["records"][iid]
        zmid = rec["z0"] + rec["length"] / 2.0
        slab = Part.makeBox(400, 400, 0.2, V(-200, -200, zmid - 0.1))
        seg = len(sh.common(slab).Solids)
        inst[iid]["datums"] = {"length": round(sh.BoundBox.ZLength, 4), "cone_length": None if cones is None or zc0 is None else round(zc1 - zc0, 4),
                               "segment_count": seg}
        if "holder" in shapes:                                                    # W12: declared clamp contact with the holder (start pose)
            hs = shapes["holder"]
            com = sh.common(hs)
            vol = com.Volume
            hc = {"overlap_mm3": round(vol, 3), "holder_floor_gap": round(hs.BoundBox.ZMin - q["floor_top"], 4)}
            if vol > 1e-6:
                cb = com.BoundBox
                nseg = g("collet.segment_count")
                depth = 0.0
                for k in range(int(nseg)):
                    a = math.radians(15.0 + (k + 0.5) * 360.0 / nseg)
                    u = V(math.cos(a), math.sin(a), 0)
                    for j in range(9):
                        z = cb.ZMin + 0.25 + j * (cb.ZLength - 0.5) / 8.0
                        for iv in ivals(com, V(u.x * 30.0, u.y * 30.0, z), V(u.x * 110.0, u.y * 110.0, z)):
                            depth = max(depth, iv[1] - iv[0])
                hc.update({"z_lo": round(cb.ZMin, 4), "z_hi": round(cb.ZMax, 4), "depth_max": round(depth, 4)})
            else:
                hc.update({"z_lo": None, "z_hi": None, "depth_max": 0.0})
            inst[iid]["datums"]["holder_contact"] = hc
    if "holder" in shapes:
        sh = shapes["holder"]
        d = sh.distToShape(shapes["stand_receiver"])[0] if "stand_receiver" in shapes else None
        inst["holder"]["datums"] = {"collar_top_z": round(sh.BoundBox.ZMax, 4), "receiver_gap": None if d is None else round(d, 4)}
    if "wingnut" in shapes:
        sh = shapes["wingnut"]
        bore = [f for f in sh.Faces if type(f.Surface).__name__ == "Cylinder" and abs(f.Surface.Radius - q["nut_r_crest"]) < 0.01]
        c = bore[0].Surface.Center if bore else None
        inst["wingnut"]["datums"] = {"axis_r": None if c is None else round(math.hypot(c.x, c.y), 4)}
    if "washer" in shapes and "holder" in shapes:
        ws, hs = shapes["washer"], shapes["holder"]
        z = (ws.BoundBox.ZMin + ws.BoundBox.ZMax) / 2.0
        r_w = max(iv[1] for iv in ivals(ws, V(0, 0, z), V(0, -150, z)))          # washer outer edge on the clear azimuth (-90 deg)
        zs = ws.BoundBox.ZMin - 0.5                                               # holder flange just below the washer: its seat edge
        r_s = max(iv[1] for iv in ivals(hs, V(0, 0, zs), V(0, -150, zs)))
        inst["washer"]["datums"] = {"seat_overlap": round(r_w - r_s, 4), "seat_edge_r": round(r_s, 4), "washer_r_out": round(r_w, 4),
                                    "nut_seat_gap": None}
        if "wingnut" in shapes:
            ns = shapes["wingnut"]
            zt = ws.BoundBox.ZMax
            r_mid = (q["washer_ri"] + q["washer_ro"]) / 2.0
            iv = ivals(ns, V(0, -r_mid, zt - 2.0), V(0, -r_mid, zt + 10.0))
            inst["washer"]["datums"]["nut_seat_gap"] = round(iv[0][0] - 2.0, 4) if iv else None   # G11: washer top to the pocket ceiling
            inst["washer"]["datums"]["pad_overlap_mm3"] = round(ws.common(ns).Volume, 3)                 # R2-18b: class P press-pad overlap
    if "loadcell_box" in shapes:
        inst["loadcell_box"]["datums"] = {"bottom_z": round(shapes["loadcell_box"].BoundBox.ZMin, 4)}
    data = {"sentinel": "PROBE_OK", "run_started_epoch": t0, "freecad_version": ".".join(App.Version()[:3]), "instances": inst,
            "notes": ["Quinn ids: distance to the box of the Quinn solid at each pose (lower bound)", "8.5 parts are fixed: built-built distances equal at every pose"]}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=1), encoding="utf-8")
    print("PROBE_OK %d instances %.1f s" % (len(inst), time.time() - t0), flush=True)


try:
    main()
except BaseException:
    import traceback
    traceback.print_exc()
    print("PROBE_FAIL", flush=True)
