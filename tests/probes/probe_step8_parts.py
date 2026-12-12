"""Step 8.5 / 8.6 probe for tests/test_step8_parts.py (contract in the suite docstring). Run under freecadcmd from the repo root:
    freecadcmd tests/probes/probe_step8_parts.py
Read-only on output/step8/*.step: opens each STEP, takes each named instance, and measures valid, solids, volume, mass (density by make),
bbox (z_S, start pose), min_dist at the five poses to the ids each instance is checked against plus near neighbours (built instances: the
solid; Quinn ids: the box of the Quinn solid at that pose from solids_<pose>.json, a lower bound on the true distance), holes (concave
cylindrical faces grouped by axis line and radius; c = midpoint of the bore inside the solid), print_bbox (after the module's print
placement, recorded in parts_cache/step8/<part>.json) and the W1 datums measured from the solids as the suite's DATUMS states.
Writes results/probes/step8_parts.json with sentinel PROBE_OK.

Step 8.6.2 re-pin (2026-12-08, Design Notes 62, 63): retired parts leave PARTS85 (star members, node wedges, foot gussets, stand node pad, tie ring,
link rods, coupling sleeve); new parts t_crossbar, t_stem, foot_saddle, t_joint, tower, tie_segment, link_pipe, link_socket; rails are rail_lift_<x> and
rail_stab_<x>; brackets carry flange_face_s and the block centre (block_zc, block_t) read from their own block bolt holes; the bought-carriage mates built
from Quinn's carriage solids are gone (the carriages ride at t -15 / +15 now). The datum code for the new parts has not run on a build yet.

Step 8.6 additions (2026-12-08): the 8.6 part STEPs and motor_keepout.step (W11 prism, not a part); built parts whose record says "moves"
ride the lift and are translated by the pose offset (step8col.POSE_DZ, checked against Quinn's ring); Quinn ids are measured to the Quinn solid
itself (research/quinn/sketch3d/out/jig3d_start.step, moving Quinn solids translated by their solids_<pose>.json offset) where the box gap is
under EXACT, else the box gap (a lower bound) is recorded; coaxial bores of one radius that are not contiguous along their axis (two walls of a
tube) are separate holes."""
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
import step8col as C  # noqa: E402
sys.path.insert(0, str(ROOT / "tests" / "probes"))
import leg_copy as LEG  # noqa: E402  (DN 63 (z): legs a and c read leg b's Quinn solids rotated)

POSES = ("load", "start", "capture_end", "park", "top_stop")
OUT = pathlib.Path(os.environ["STEP8_OUT_DEV"]) / "step8_parts.json" if os.environ.get("STEP8_OUT_DEV") else ROOT / "results" / "probes" / "step8_parts.json"
PARTS85 = ("t_crossbar", "t_stem", "foot_saddle", "t_joint", "stand_receiver", "stand_saddle", "saddle_bar",
           "collet", "holder", "wingnut", "washer", "loadcell_box",
           "column", "tower", "tie_segment", "rail", "drill_ring", "link_pipe", "link_socket", "top_bracket", "bottom_bracket", "stabilizer_ring",
           "roller_carrier", "anchor_block", "loadcell_carrier", "loadcell_seat", "top_guide", "descent_arm", "descent_post", "cleat_block", "descent_pad", "jackscrew",
           "liftmotor", "motor_keepout", "fastener_heads", "fastener_heads_mov")
HEADS = ("fastener_heads", "fastener_heads_mov")      # O7: head proxies; measured against everything, never as a neighbour of a non-head
# built ids that shadow a Quinn id of the same name (suite ALL_INST): the probe never measures the Quinn solid for these
SHADOW = {"loadcell_box", "holder", "wingnut", "washer", "stabilizer_ring"} | \
         {f"{b}_{x}" for b in ("top_bracket", "bottom_bracket", "roller_carrier") for x in "abc"}
# Quinn and built ids every instance is measured against when the box gap is within NEAR at some pose (covers every suite clearance pair:
# the widest, tie_ring | drill_ring and top_bracket | top_tie_plate, sit under 200); exact distance only under EXACT
NEAR = 400.0
EXACT = 25.0
QSTEP = ROOT / "research" / "quinn" / "sketch3d" / "out" / "jig3d_start.step"
CLEAR = {"t_stem": ["loadcell_box"], "foot_saddle_c": ["loadcell_box"], "wingnut": ["t_stem", "t_crossbar"], "loadcell_box": ["foot_saddle_c", "t_stem"]}
TIE_IDS = [f"tie_seg_{k}" for k in range(1, 10)]      # same list as the suite TIE_IDS (T-118)
# M7 (T-119): the top-bracket heads moved more than 12 mm from the jackscrew; the pair is named so min_dist is written at any gap (4 heads per column)
CLEAR.update({f"head_topbracket_{x}_{j}": [f"jackscrew_{x}"] for x in "abc" for j in range(4)})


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
                    a, b = sorted((base + sgn * h["t0"], base + sgn * h["t1"]))
                    gq["parts"].append((a, b))
                    break
        else:
            g2 = dict(h)
            g2["parts"] = [(h["t0"], h["t1"])]
            groups.append(g2)
    for gq in groups:                     # contiguous spans along the axis are one bore; a gap (two tube walls) makes two holes
        sp = []
        for a, b in sorted(gq["parts"]):
            if sp and a <= sp[-1][1] + 1e-3:
                sp[-1] = (sp[-1][0], max(sp[-1][1], b))
            else:
                sp.append((a, b))
        gq["spans"] = sp
    out = []
    for gq in groups:
        for t0, t1 in gq["spans"]:
            mid = gq["c"].add(_mul(gq["ax"], (t0 + t1) / 2.0))
            out.append({"d": round(2.0 * gq["r"], 4), "c": [round(mid.x, 4), round(mid.y, 4), round(mid.z, 4)],
                        "axis": [round(gq["ax"].x, 6), round(gq["ax"].y, 6), round(gq["ax"].z, 6)], "len": round(t1 - t0, 4)})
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
    dens = {"printed": g("printed_pla.density"), "steel": L.DENSITY_NOTE["steel"], "aluminium": L.DENSITY_NOTE["aluminium"], "ptfe": L.DENSITY_NOTE["ptfe"]}
    quinn = {ps: LEG.apply_json(L.quinn(ps)) for ps in POSES}      # DN 63 (z) named exception
    shapes, meta, owner = {}, {}, {}
    for pid in PARTS85:
        fp = L.STEP_DIR / f"{pid}.step"
        if not fp.exists():
            continue
        meta[pid] = json.loads((L.META_DIR / f"{pid}.json").read_text(encoding="utf-8"))
        for iid, sh in load_part(pid).items():
            shapes[iid] = sh
            owner[iid] = pid
    # pose offsets: built parts whose record says "moves" ride with Quinn's moving group (ring, carriages, brackets, stabilizer, links)
    dz_ring = {ps: quinn[ps]["ring"]["bbox"][2] - quinn["start"]["ring"]["bbox"][2] for ps in POSES}
    for ps in POSES:
        assert abs(dz_ring[ps] - C.POSE_DZ[ps]) < 1e-6, ("pose offset", ps, dz_ring[ps])      # Quinn's ring offsets (MEASURED), asserted as before
    # T-130 (Step 8.6.5): the BUILT moving group rides park_dz above Quinn's solids at park and top_stop (125 + park_dz, 130 + park_dz; DN 63 (h)), read from params.
    # Built-to-built gaps are unchanged (all moving parts shift together); built-to-Quinn gaps use qdz (Quinn's own offsets) against these.
    pdz = L.park_dz(p)
    built_dz = {ps: dz_ring[ps] + (pdz if ps in ("park", "top_stop") else 0.0) for ps in POSES}
    bdz = {iid: (built_dz if meta[owner[iid]].get("moves") else {ps: 0.0 for ps in POSES}) for iid in shapes}
    inst = {}
    for iid, sh in shapes.items():
        pid = owner[iid]
        m = meta[pid]
        mat = m.get("part_material") or m.get("material")
        vol = sh.Volume
        if iid in (m.get("mass_kg") or {}):
            mass = m["mass_kg"][iid]
        elif mat == "bought":
            mass = g("loadcell.box_mass")
        elif mat == "none":
            mass = 0.0
        else:
            mass = vol * 1e-9 * dens[mat]
        e = {"part": pid, "valid": bool(sh.isValid()), "solids": len(sh.Solids), "volume_mm3": round(vol, 3), "mass_kg": round(mass, 5),
             "material": mat, "moves": bool(m.get("moves")), "bbox": bbox_list(sh), "holes": concave_cyl_holes(sh), "datums": {}, "min_dist": {}}
        pp = m.get("print_placement")
        if pp is not None and mat == "printed":
            e["print_bbox"] = rot_bbox(sh, pp.get(iid, []))
        inst[iid] = e
    # Quinn solids (true geometry, start pose) and their per-pose offsets
    qdoc = App.newDocument("quinn_start")
    Import.insert(str(QSTEP), qdoc.Name)
    qshape = {}
    for o in qdoc.Objects:
        if o.TypeId == "Part::Feature" and o.Shape.Solids:
            qshape[o.Label.split("|")[0]] = o.Shape.copy()
    LEG.apply_shapes(qshape, App)                                      # DN 63 (z) named exception
    qdz = {}
    for oid, qs0 in quinn["start"].items():
        row = {}
        for ps in POSES:
            qs = quinn[ps].get(oid)
            if qs is None:
                continue
            b0, b1 = qs0["bbox"], qs["bbox"]
            same_plan = all(abs(b0[k] - b1[k]) < 1e-3 for k in (0, 1, 3, 4)) and abs((b1[5] - b1[2]) - (b0[5] - b0[2])) < 1e-3
            row[ps] = (b1[2] - b0[2]) if same_plan else None          # None: the solid changes shape with the pose, box gap only
        qdz[oid] = row
    shadow = set(shapes) & set(quinn["start"])
    print("QUINN %d solids, %d shadowed by built ids %.1f s" % (len(qshape), len(shadow), time.time() - t0), flush=True)

    def shifted(bbx, dz):
        return [bbx[0], bbx[1], bbx[2] + dz, bbx[3], bbx[4], bbx[5] + dz]

    # ---------------- min_dist (per pose; exact under EXACT, else the box gap)
    for iid, sh in shapes.items():
        e = inst[iid]
        bb = e["bbox"]
        md = {}
        cache = {}
        is_head = owner[iid] in HEADS
        for oid, osh in shapes.items():
            named = oid in CLEAR.get(iid, []) or iid in CLEAR.get(oid, [])
            decl = is_head and oid in meta[owner[iid]].get("seats", {}).get(iid, [])        # a seat that is itself a proxy of the same part (spreader strip under a nut or head)
            if oid == iid or (owner[oid] == owner[iid] and not decl) or (owner[oid] in HEADS and not is_head) or (is_head and owner[oid] in HEADS and not decl):
                continue
            if "collet" in (owner[oid], owner[iid]) and not ({owner[oid], owner[iid]} & {"stand_receiver", "holder", "motor_keepout"}):
                continue
            gaps = {ps: box_gap(shifted(bb, bdz[iid][ps]), shifted(inst[oid]["bbox"], bdz[oid][ps])) for ps in POSES}
            if min(gaps.values()) > (12.0 if is_head else NEAR) and not named and owner[iid] != "motor_keepout":
                continue
            row = {}
            for ps in POSES:
                rel = round(bdz[oid][ps] - bdz[iid][ps], 6)
                if gaps[ps] > EXACT:
                    row[ps] = round(gaps[ps], 4)
                    continue
                if (oid, rel) not in cache:
                    o2 = osh.copy()
                    if rel:
                        o2.translate(App.Vector(0, 0, rel))
                    cache[(oid, rel)] = round(sh.distToShape(o2)[0], 4)
                row[ps] = cache[(oid, rel)]
            md[oid] = row
        for oid in set(quinn["start"]) | set(CLEAR.get(iid, [])):
            if oid in shadow or oid not in quinn["start"]:
                continue
            row = {}
            qcache = {}
            for ps in POSES:
                qs = quinn[ps].get(oid)
                if qs is None:
                    continue
                my = shifted(bb, bdz[iid][ps])
                gap = box_gap(my, qs["bbox"])
                if gap > EXACT:
                    row[ps] = round(gap, 4)
                    continue
                dzq = qdz[oid].get(ps)
                if dzq is None or oid not in qshape:
                    key = ("box",) + tuple(round(v - (bdz[iid][ps] if k in (2, 5) else 0.0), 4) for k, v in enumerate(qs["bbox"]))
                    if key not in qcache:
                        qcache[key] = round(sh.distToShape(qbox([v - (bdz[iid][ps] if k in (2, 5) else 0.0) for k, v in enumerate(qs["bbox"])]))[0], 4)
                    row[ps] = qcache[key]
                    continue
                rel = round(dzq - bdz[iid][ps], 6)
                if rel not in qcache:
                    o2 = qshape[oid].copy()
                    if rel:
                        o2.translate(App.Vector(0, 0, rel))
                    qcache[rel] = round(sh.distToShape(o2)[0], 4)
                row[ps] = qcache[rel]
            if row and (min(row.values()) <= (12.0 if is_head else NEAR) or oid in CLEAR.get(iid, []) or owner[iid] == "motor_keepout"):
                md[oid] = row
        e["min_dist"] = md
        if is_head:                                   # O7: overlap volume with every neighbour at distance 0 (pose of the minimum)
            e["seats"] = meta[owner[iid]].get("seats", {}).get(iid, [])
            ov = {}
            for oid, row in md.items():
                for ps, dv in row.items():
                    if dv > 1e-6:
                        continue
                    if oid in shapes:
                        o2 = shapes[oid].copy()
                        rel = bdz[oid][ps] - bdz[iid][ps]
                    elif oid in qshape and qdz[oid].get(ps) is not None:
                        o2 = qshape[oid].copy()
                        rel = qdz[oid][ps] - bdz[iid][ps]
                    else:
                        continue
                    if rel:
                        o2.translate(App.Vector(0, 0, rel))
                    v = sh.common(o2).Volume
                    ov.setdefault(oid, {})[ps] = round(v, 3)
            e["overlap_mm3"] = ov
        print("DIST %s %d ids %.1f s" % (iid, len(md), time.time() - t0), flush=True)
    # ---------------- datums (measured from the solids; suite DATUMS)
    V = App.Vector
    for iid, key in (("t_crossbar", "t_crossbar"), ("t_stem", "t_stem")):                                  # whole 30-6060 lengths (ruling 17)
        if iid in shapes:
            sh = shapes[iid]
            inst[iid]["datums"] = {"length": round(extent_along(sh, longest_edge_dir(sh)), 4), "top_z": round(sh.BoundBox.ZMax, 4)}
    for x in "abc":                                                                                         # foot saddle: socket axis and height
        iid = f"foot_saddle_{x}"
        if iid in shapes:
            sh = shapes[iid]
            zmid = (sh.BoundBox.ZMin + sh.BoundBox.ZMax) / 2.0
            sl = sh.common(Part.makeBox(800, 800, 0.2, V(-400, -400, zmid - 0.1)))
            cm = sl.BoundBox.Center
            inst[iid]["datums"] = {"socket_axis_r": round(math.hypot(cm.x, cm.y), 4), "height": round(sh.BoundBox.ZLength, 4)}
    if "stand_receiver" in shapes:
        sh = shapes["stand_receiver"]
        reg = [f for f in sh.Faces if type(f.Surface).__name__ == "Cylinder" and abs(f.Surface.Radius - q["r_reg"]) < 0.01]
        ax = reg[0].Surface.Center if reg else None
        bx, by = 15.0, 25.0                                                  # a flange point inside the cavity radius, clear of the key hole (DN 63 (aa): the 4 floor bolt holes are gone; the line sat 4.5 beside one)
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
        # D-1 (Step 8.75, Design Note 63 (m)): collar outer radius on the clear azimuth (-90 deg), collar underside z, and the collar underside
        # overlap area on the wingnut plate top (underside faces of the holder against the plate-top faces of the wingnut moved down by the gap)
        ct_h = g("collar.thickness")
        zc_u = sh.BoundBox.ZMax - ct_h
        iv_c = ivals(sh, V(0, 0, sh.BoundBox.ZMax - ct_h / 2.0), V(0, -150, sh.BoundBox.ZMax - ct_h / 2.0))
        inst["holder"]["datums"].update({"collar_r_out": round(max(i[1] for i in iv_c), 4) if iv_c else None, "collar_underside_z": round(zc_u, 4)})
        if "wingnut" in shapes:
            ns_ = shapes["wingnut"]
            zp = ns_.BoundBox.ZMax
            unders = [f for f in sh.Faces if type(f.Surface).__name__ == "Plane" and f.normalAt(0, 0).z < -0.999 and abs(f.BoundBox.ZMin - zc_u) < 1e-3]
            tops = [f for f in ns_.Faces if type(f.Surface).__name__ == "Plane" and f.normalAt(0, 0).z > 0.999 and abs(f.BoundBox.ZMax - zp) < 1e-3]
            area = 0.0
            for fu in unders:
                for ft in tops:
                    mv = ft.copy()
                    mv.translate(V(0, 0, zc_u - zp))
                    area += fu.common(mv).Area
            inst["holder"]["datums"]["plate_contact_area_mm2"] = round(area, 3)
    if "wingnut" in shapes:
        sh = shapes["wingnut"]
        bore = [f for f in sh.Faces if type(f.Surface).__name__ == "Cylinder" and abs(f.Surface.Radius - q["nut_r_crest"]) < 0.01]
        c = bore[0].Surface.Center if bore else None
        inst["wingnut"]["datums"] = {"axis_r": None if c is None else round(math.hypot(c.x, c.y), 4)}
        zp_ = sh.BoundBox.ZMax
        iv_h = ivals(sh, V(0, 0, zp_ - 1.0), V(0, -150, zp_ - 1.0))
        inst["wingnut"]["datums"].update({"plate_top_z": round(zp_, 4), "plate_hole_r": round(min(i[0] for i in iv_h), 4) if iv_h else None})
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
    # ---------------- 8.6 datums (measured from the solids; suite DATUMS)
    def colframe(sh, x):
        c = sh.copy()
        c.rotate(V(0, 0, 0), V(0, 0, 1), -C.COL[x])
        return c

    def holes_of(iid, dmin=0.0, dmax=1e9, vertical=None):
        out = []
        for h in inst[iid]["holes"]:
            if dmin <= h["d"] <= dmax and (vertical is None or (abs(h["axis"][2]) > 0.99) == vertical):
                out.append(h)
        return out

    for x in "abc":
        th = math.radians(C.COL[x])
        u = V(math.cos(th), math.sin(th), 0)
        if f"column_{x}" in shapes:
            sh = shapes[f"column_{x}"]
            sl = sh.common(Part.makeBox(800, 800, 0.2, V(-400, -400, 599.9)))
            cm = sl.BoundBox.Center
            inst[f"column_{x}"]["datums"] = {"axis_r": round(math.hypot(cm.x, cm.y), 4), "foot_bottom_z": round(sh.BoundBox.ZMin, 4),
                                             "length": round(sh.BoundBox.ZLength, 4)}
        for kind in ("lift", "stab"):
            iid = f"rail_{kind}_{x}"
            if iid in shapes:
                sh = shapes[iid]
                tc = colframe(sh, x).BoundBox.Center.y
                inst[iid]["datums"] = {"length": round(sh.BoundBox.ZLength, 4), "bottom_z": round(sh.BoundBox.ZMin, 4), "top_z": round(sh.BoundBox.ZMax, 4),
                                       "rail_t": round(tc, 4), "rail_abs_t": round(abs(tc), 4)}
        for b in ("top_bracket", "bottom_bracket"):
            iid = f"{b}_{x}"
            if iid in shapes:
                dat = {"flange_face_s": round(colframe(shapes[iid], x).BoundBox.XMax, 4), "height": round(shapes[iid].BoundBox.ZLength, 4)}
                bh = [h for h in inst[iid]["holes"] if abs(h["d"] - g("guide.block_bolt_hole")) <= 0.05 and abs(h["axis"][0] * math.cos(th) + h["axis"][1] * math.sin(th)) > 0.99]
                if len(bh) >= 4:                                   # the 4 block bolt holes: their mean is the HGH15CA block centre
                    cs = [C.to_col(x, h["c"][0], h["c"][1]) for h in bh]
                    dat.update({"block_zc": round(sum(h["c"][2] for h in bh) / len(bh), 4), "block_t": round(sum(c[1] for c in cs) / len(cs), 4),
                                "block_s": round(sum(c[0] for c in cs) / len(cs), 4)})
                inst[iid]["datums"] = dat
        if f"roller_carrier_{x}" in shapes:
            hs = holes_of(f"roller_carrier_{x}", g("stabilizer.stud_d") - 0.05, g("stabilizer.stud_d") + 0.05, True)      # collar bore = stud D (M5 pass, 8.6 production)
            inst[f"roller_carrier_{x}"]["datums"] = {"stud_r": round(math.hypot(hs[0]["c"][0], hs[0]["c"][1]), 4) if hs else None}
        for iid, (dlo, dhi) in ((f"anchor_block_{x}", (25.9, 26.1)), (f"anchor_cover_{x}", (15.9, 16.1))):
            if iid in shapes:
                hs = holes_of(iid, dlo, dhi, True)
                inst[iid]["datums"] = {"axis_r": round(math.hypot(hs[0]["c"][0], hs[0]["c"][1]), 4) if hs else None}
        iid = f"loadcell_seat_{x}"
        if iid in shapes:
            sg = C.SIDE_SEAT[x]
            wx, wy = C.to_world(x, 304.0, sg * 57.0)
            iv = ivals(shapes[iid], V(wx, wy, 900.0), V(wx, wy, 1200.0))
            inst[iid]["datums"] = {"shelf_bottom_z": round(900.0 + iv[0][0], 4) if iv else None}
        iid = f"top_guide_{x}"
        if iid in shapes:
            hs = holes_of(iid, 25.9, 26.1, True)
            inst[iid]["datums"] = {"bearing_z": round(hs[0]["c"][2], 4) if hs else None,
                                   "axis_r": round(math.hypot(hs[0]["c"][0], hs[0]["c"][1]), 4) if hs else None,
                                   "stop_face_z": round(shapes[iid].BoundBox.ZMin, 4)}
        iid = f"tower_{x}"
        if iid in shapes:
            inst[iid]["datums"] = {"top_z": round(shapes[iid].BoundBox.ZMax, 4)}
        for b, key, fn in (("descent_arm", "bottom_z", lambda sh: sh.BoundBox.ZMin), ("descent_pad", "face_z", lambda sh: sh.BoundBox.ZMax),
                           ("descent_post", "top_z", lambda sh: sh.BoundBox.ZMax)):
            iid = f"{b}_{x}"
            if iid in shapes:
                inst[iid]["datums"] = {key: round(fn(shapes[iid]), 4)}
        if f"descent_post_{x}" in shapes and f"descent_arm_{x}" in shapes:           # Step 8.7: bolted post and plate share no volume
            inst[f"descent_post_{x}"]["datums"]["arm_overlap_mm3"] = round(shapes[f"descent_post_{x}"].common(shapes[f"descent_arm_{x}"]).Volume, 4)
        iid = f"jackscrew_{x}"
        if iid in shapes:
            bbj = shapes[iid].BoundBox
            inst[iid]["datums"] = {"bar_length": round(bbj.ZLength, 4), "axis_r": round(math.hypot(bbj.Center.x, bbj.Center.y), 4)}
        iid = f"liftmotor_{x}"
        if iid in shapes:
            sh = shapes[iid]
            tops = [f for f in sh.Faces if type(f.Surface).__name__ == "Plane" and f.normalAt(0, 0).z > 0.999]
            fz = max(tops, key=lambda f: f.Area).CenterOfMass.z
            body = colframe(sh.common(Part.makeBox(800, 800, 1.0, V(-400, -400, fz - 2.0))), x).BoundBox
            m3 = holes_of(iid, 2.4, 2.6)
            sq = min(math.dist(a_["c"], b_["c"]) for a_ in m3 for b_ in m3 if a_ is not b_) if len(m3) > 1 else None
            conv = [f for f in sh.Faces if type(f.Surface).__name__ == "Cylinder" and abs(abs(f.Surface.Axis.z) - 1) < 1e-6
                    and f.BoundBox.ZMin >= fz - 1e-3]
            rads = sorted({round(f.Surface.Radius, 4) for f in conv})
            inst[iid]["datums"] = {"face": round(max(body.XLength, body.YLength), 4), "bolt_square": None if sq is None else round(sq, 4),
                                   "pilot_d": round(2 * max(rads), 4) if rads else None, "shaft_d": round(2 * min(rads), 4) if rads else None,
                                   "face_z": round(fz, 4)}
    for iid in TIE_IDS:                                                                                     # printed tie segments, 9 arcs (DN 63 (a); T-118)
        if iid in shapes:
            sh = shapes[iid]
            cyl = [f.Surface.Radius for f in sh.Faces if type(f.Surface).__name__ == "Cylinder" and math.hypot(f.Surface.Center.x, f.Surface.Center.y) < 1e-6]
            inst[iid]["datums"] = {"r_out": round(max(cyl), 4) if cyl else None, "r_in": round(min(cyl), 4) if cyl else None,
                                   "bottom_z": round(sh.BoundBox.ZMin, 4)}
    if "drill_ring" in shapes:
        sh = shapes["drill_ring"]
        zm = (sh.BoundBox.ZMin + sh.BoundBox.ZMax) / 2.0
        rmax = 0.0
        for thd in (30.0, 150.0, 270.0):
            for dth in (-3.0, 0.0, 3.0):            # the rail azimuth and +-3 deg (rail half width 7.5 at r 245)
                a_ = math.radians(thd + dth)
                iv = ivals(sh, V(0, 0, zm), V(400 * math.cos(a_), 400 * math.sin(a_), zm))
                if iv:
                    rmax = max(rmax, max(b_ for _, b_ in iv))
        inst["drill_ring"]["datums"] = {"r_at_rail_max": round(rmax, 4), "thickness": round(sh.BoundBox.ZLength, 4)}
    if "stabilizer_ring" in shapes:
        inst["stabilizer_ring"]["datums"] = {"od": round(shapes["stabilizer_ring"].BoundBox.XLength, 4)}
    for a_ in (90, 210, 330):                                                                               # PVC pipes and printed sockets of the three links
        for k in (0, 1):
            iid = f"link_pipe_{a_}_{k}"
            if iid in shapes:
                bl = shapes[iid].BoundBox
                inst[iid]["datums"] = {"length": round(bl.ZLength, 4), "od": round(bl.XLength, 4), "axis_r": round(math.hypot(bl.Center.x, bl.Center.y), 4)}
        for e_ in ("top", "bot"):
            iid = f"link_socket_{a_}_{e_}"
            if iid in shapes:
                inst[iid]["datums"] = {"height": round(shapes[iid].BoundBox.ZLength, 4)}
    data = {"sentinel": "PROBE_OK", "run_started_epoch": t0, "freecad_version": ".".join(App.Version()[:3]), "instances": inst,
            "notes": ["Quinn ids: exact distance to the Quinn solid (jig3d_start.step, moving solids translated per pose) when the box gap is under %.0f, else the box gap (a lower bound)" % EXACT,
                       "built parts with moves=True ride the lift (offsets %s; park and top_stop include park_dz, T-130)" % built_dz]}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=1), encoding="utf-8")
    print("PROBE_OK %d instances %.1f s" % (len(inst), time.time() - t0), flush=True)


try:
    main()
except BaseException:
    import traceback
    traceback.print_exc()
    print("PROBE_FAIL", flush=True)
