"""Step 12.6.6a helpers for the production builders pd_te_backcap.py, pd_te_psru_housing.py, pd_te_drill_flange.py (additive 12.6.6a pass) and
pd_te_spider_out.py (additive 12.6.6a pass). Runs under freecadcmd. Geometry follows the order item 2 layout
(research/quinn/cr_scratch/step12.6.6a_layout/layout.py; record research/quinn/cr_scratch/step12.6.6a_engineer_layout.md; Quinn picked B2 option A).

  C0 thread       Quinn's printed M6 form (CD Bearing Outer Race.step, MEASURED): core at r 2.46662 + helical 60 deg groove to r 3.05968, pitch 1.0.
                  The core and groove go into one PartDesign::Boolean as a compound and into the reference as one multi-tool cut (a sequential cut drops
                  the groove).
  sketch faces    planar faces with sketch fillets (arcs) transcribed by PartBuild.from_face (one Block per edge, DoF 0).
  fillet groups   small PartDesign::Fillet groups, edges picked by a geometric predicate on the tip shape, the same predicate on the reference; each
                  group validity-checked and logged with a stage sentinel TE6A_STAGE; a group that fails is taken off again and logged.
Keys are constants in each builder marked # PARAMS-PENDING (params.yaml has one writer)."""
import json
import math
import os
import pathlib
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_b2_common as B  # noqa: E402

pd, common = B.pd, B.common
B.DENSITY.setdefault("PLA", 1.24)      # PARAMS-PENDING te_mass.density PLA (catalogue, ASSUMED)
B.DENSITY.setdefault("CF-PC", 1.20)    # PARAMS-PENDING te_mass.density CF_PC 1.2 (already in params te_mass.density)

def material(part):
    """Print material from params te_mass.print_material (12.6.6a ruling A): CF-PC when listed, else the default (PLA)."""
    pm = common.get(B.params(), "te_mass.print_material")
    pm = pm.get("value", pm) if isinstance(pm, dict) and "value" in pm else pm
    return "CF-PC" if part in pm.get("CF-PC", []) else pm["default"]


THR = dict(rmin=2.46662, rmaj=3.05968, pitch=1.0, crest=0.125)   # PARAMS-PENDING te_c0.* (MEASURED, CD Bearing Outer Race.step)
LOG = []
T0 = time.time()


def stage(name, ok=True, **kw):
    LOG.append(dict(stage=name, ok=bool(ok), t=round(time.time() - T0, 1), **kw))
    print(f"TE6A_STAGE {name} {'OK' if ok else 'FAIL'} {kw if kw else ''}", flush=True)


def V(x=0.0, y=0.0, z=0.0):
    return pd.V(x, y, z)


# ------------------------------------------------------------------ 2D faces with sketch fillets
def fillet_wire_xy(pts, radii):
    """Closed polygon (x, y) with a tangent arc radii[i] at vertex i (0 = sharp); wire in the XY plane."""
    import Part
    n = len(pts)
    P = [V(p[0], p[1], 0) for p in pts]
    tp = []
    for i in range(n):
        p, a, b = P[i], P[i - 1], P[(i + 1) % n]
        r = radii[i]
        if r <= 0:
            tp.append((p, None, p))
            continue
        d1 = (p - a).normalize()
        d2 = (b - p).normalize()
        th = math.acos(max(-1.0, min(1.0, (-d1).dot(d2))))
        t = r / math.tan(th / 2)
        bis = (d2 - d1).normalize()
        c = p + bis * (r / math.sin(th / 2))
        tp.append((p - d1 * t, c - bis * r, p + d2 * t))
    edges = []
    for i in range(n):
        t1, mid, t2 = tp[i]
        if mid is not None:
            edges.append(Part.Arc(t1, mid, t2).toShape())
        nxt = tp[(i + 1) % n][0]
        if (nxt - t2).Length > 1e-7:
            edges.append(Part.LineSegment(t2, nxt).toShape())
    return Part.Wire(Part.__sortEdges__(edges))


def lobed_wire_xy(R, n, theta0, rl, f):
    """Base circle R with n lobes (radius rl, centred on the base circle) and concave sketch fillets f between lobe and base."""
    import Part
    d = R
    phi = math.acos((d * d + (R + f) ** 2 - (rl + f) ** 2) / (2 * d * (R + f)))
    pz = lambda r, a: V(r * math.cos(a), r * math.sin(a), 0)
    edges = []
    step = 2 * math.pi / n
    for k in range(n):
        a = math.radians(theta0) + k * step
        C = pz(d, a)
        Fm, Fp = pz(R + f, a - phi), pz(R + f, a + phi)
        Bm, Bp = pz(R, a - phi), pz(R, a + phi)
        Lm = C + (Fm - C).normalize() * rl
        Lp = C + (Fp - C).normalize() * rl
        mm = Fm + ((Bm - Fm) + (Lm - Fm)).normalize() * f
        mp = Fp + ((Bp - Fp) + (Lp - Fp)).normalize() * f
        edges += [Part.Arc(Bm, mm, Lm).toShape(), Part.Arc(Lm, pz(d + rl, a), Lp).toShape(), Part.Arc(Lp, mp, Bp).toShape(),
                  Part.Arc(Bp, pz(R, a + step / 2), pz(R, a + step - phi)).toShape()]
    return Part.Wire(Part.__sortEdges__(edges))


def xy_to_xz(sh):
    """(x, y, 0) -> (x, 0, y): a sketch face in the XZ plane of z_F (local x = r, local y = z_F)."""
    s = sh.copy()
    s.rotate(V(), V(1, 0, 0), 90)
    return s


def seam_off(deg):
    import FreeCAD as App
    return App.Placement(V(), App.Rotation(V(0, 1, 0), deg))


def radial_plane_off(theta, n):
    """XZ-plane sketch turned theta about z_F, shifted n along its own (turned) normal."""
    import FreeCAD as App
    rot = App.Rotation(V(0, 1, 0), theta)
    return App.Placement(rot.multVec(V(0, 0, n)), rot)


# ------------------------------------------------------------------ radial tools
def radial(shape_along_z, r_start, z, theta):
    """A tool built along +Z (start at z = 0) turned radial: +Z -> outward at azimuth theta, start at r_start, axis height z."""
    s = shape_along_z.copy()
    s.rotate(V(), V(0, 1, 0), 90)
    s.translate(V(r_start, 0, z))
    s.rotate(V(), V(0, 0, 1), theta)
    return s


def thread_pair(L):
    """C0 internal thread from z -1 to L + 1 along +Z: [core, groove]."""
    import Part
    rmin, rmaj, p, cr = THR["rmin"], THR["rmaj"], THR["pitch"], THR["crest"]
    r1 = rmin - 0.1
    a = cr / 2 + (rmaj - r1) * math.tan(math.radians(30))
    prof = Part.makePolygon([V(r1, 0, -a), V(rmaj, 0, -cr / 2), V(rmaj, 0, cr / 2), V(r1, 0, a), V(r1, 0, -a)])
    h = Part.makeHelix(p, L + 2, r1)
    h.translate(V(0, 0, -1))
    prof.translate(V(0, 0, -1))
    g = Part.Wire(h).makePipeShell([prof], True, True)
    return [Part.makeCylinder(rmin, L + 2, V(0, 0, -1)), g]


def radial_threads(r0, r1, z, thetas):
    """C0 threads from r0 to r1 at height z, one per azimuth: flat list of tool solids (cores and grooves)."""
    out = []
    for th in thetas:
        out += [radial(t, r0, z, th) for t in thread_pair(r1 - r0)]
    return out


def radial_cyl(d, r0, r1, z, theta):
    import Part
    return radial(Part.makeCylinder(d / 2.0, r1 - r0), r0, z, theta)


# ------------------------------------------------------------------ PartDesign steps with a mirrored OCCT reference
class Build:
    """Body plus its OCCT reference, kept in step. ref is the reference solid in z_F; feats the feature labels as they land."""

    def __init__(self, pb, body, ref=None, feats=None):
        self.pb, self.b, self.ref, self.feats = pb, body, ref, list(feats or [])

    def _land(self, f, label, ref_new):
        B.lab(f, label)
        self.feats.append(label)
        self.ref = ref_new
        sh = f.Shape
        ok = sh.isValid() and len(sh.Solids) == 1
        stage(label.replace(" ", "_"), ok, vol=round(sh.Volume, 1), ref=round(ref_new.Volume, 1))
        if not ok:
            raise RuntimeError(f"{label}: valid {sh.isValid()}, solids {len(sh.Solids)}")
        return f

    def sketch_face(self, label, plane, offset, face_xy, note):
        sk = self.pb.sketch(self.b, label, plane, offset)
        self.pb.from_face(sk, face_xy, note)
        self.pb.doc.recompute()
        return sk

    def revolve(self, label, sk_label, face_xy, seam, note):
        import Part
        sk = self.sketch_face(sk_label, "XZ", seam_off(seam), face_xy, note)
        f = self.pb.revolve(self.b, sk, label.replace(" ", "_"))
        add = xy_to_xz(face_xy).revolve(V(), V(0, 0, 1), 360.0)
        add.rotate(V(), V(0, 0, 1), -seam)
        ref = add if self.ref is None else self.ref.fuse(add).removeSplitter()
        return self._land(f, label, B.solid(ref))

    def pad(self, label, sk_label, plane, offset, face_xy, length, note):
        import Part
        sk = self.sketch_face(sk_label, plane, offset, face_xy, note)
        f = self.pb.pad(self.b, sk, length, label.replace(" ", "_"))
        gp = sk.getGlobalPlacement()
        fa = face_xy.copy()
        fa.Placement = gp.multiply(fa.Placement)
        add = fa.extrude(gp.Rotation.multVec(V(0, 0, 1)) * length)
        ref = add if self.ref is None else self.ref.fuse(add).removeSplitter()
        return self._land(f, label, B.solid(ref)), add

    def pocket(self, label, sk_label, plane, offset, face_xy, length, note):
        """PartDesign Pocket (cuts against the sketch normal); the reference loses the same prism."""
        sk = self.sketch_face(sk_label, plane, offset, face_xy, note)
        f = self.pb.pocket(self.b, sk, length, label.replace(" ", "_"))
        gp = sk.getGlobalPlacement()
        fa = face_xy.copy()
        fa.Placement = gp.multiply(fa.Placement)
        cut = fa.extrude(gp.Rotation.multVec(V(0, 0, -1)) * length)
        return self._land(f, label, B.solid(self.ref.cut(cut).removeSplitter())), cut

    def polar(self, label, feature, add_shape, count):
        f = self.pb.polar(self.b, feature, count, label.replace(" ", "_"))
        adds = []
        for k in range(1, count):
            s = add_shape.copy()
            s.rotate(V(), V(0, 0, 1), 360.0 * k / count)
            adds.append(s)
        return self._land(f, label, B.solid(self.ref.fuse(adds).removeSplitter()))

    def boolean(self, label, tools, fuse=False, groups=None):
        """One PartDesign::Boolean cut. groups = disjoint holes as index lists into tools (each hole: core, groove, spot face...).
        Independent check: removed volume = sum over holes of (pre-cut solid common fused hole tool), to 1e-4 of the part volume; the multi-tool OCCT cut of
        helical C0 tools is not reproducible between forms (a groove is dropped or kept), so the checked Body result becomes the reference.
        Tool forms tried until the check passes: compound of the tools; compound of per-hole fused tools (fuzzy 0.001); one fuzzy-fused tool."""
        import Part
        groups = groups or [[i] for i in range(len(tools))]
        holes = [tools[g[0]].fuse([tools[i] for i in g[1:]], 0.001) if len(g) > 1 else tools[g[0]] for g in groups]
        pre = self.ref
        expect = sum(pre.common(h).Volume for h in holes)
        forms = [("compound", lambda: Part.makeCompound(tools)), ("grouped", lambda: Part.makeCompound(holes)),
                 ("fused", lambda: holes[0].fuse(holes[1:], 0.001) if len(holes) > 1 else holes[0])]
        tip = self.b.Tip
        tip_vol = tip.Shape.Volume
        for name, mk in forms:
            f = self.pb.tool(self.b, mk(), label.replace(" ", "_"), fuse=fuse)
            sh = f.Shape
            removed = tip_vol - sh.Volume
            ok = sh.isValid() and len(sh.Solids) == 1 and abs(removed - expect) < 1e-4 * tip_vol
            stage(label.replace(" ", "_") + "_tool_form", ok, form=name, removed=round(removed, 2), expect=round(expect, 2))
            if ok:
                return self._land(f, label, B.solid(pd._baked(sh).copy()))
            t = f.Group[0] if f.Group else None
            self.b.removeObject(f)
            self.pb.doc.removeObject(f.Name)
            if t is not None:
                self.pb.doc.removeObject(t.Name)
            self.b.Tip = tip
            self.pb.doc.recompute()
        raise RuntimeError(f"{label}: no tool form passes the removed-volume check")

    def fillet(self, label, r, pred, sectors=1, phase=0.0):
        """Fillet groups by azimuth sector; edges re-picked on the current tip before each group. Returns the number of groups that landed."""
        landed = 0
        for gi in range(sectors):
            a0, a1 = 360.0 * gi / sectors, 360.0 * (gi + 1) / sectors

            def pick(sh):
                out = []
                for i, e in enumerate(sh.Edges):
                    c = e.BoundBox.Center
                    a = (math.degrees(math.atan2(c.y, c.x)) - phase) % 360
                    if (sectors == 1 or a0 <= a < a1) and pred(e):
                        out.append((i, e))
                return out
            tip = self.b.Tip
            mine = pick(tip.Shape)
            theirs = pick(self.ref)
            lb = label if sectors == 1 else f"{label} {gi}"
            lm, lt = sum(e.Length for _, e in mine), sum(e.Length for _, e in theirs)
            if not mine or abs(lm - lt) > 1e-6 * max(lm, lt, 1.0):     # same edge set by total length (seams split edges differently)
                stage("fillet_" + lb.replace(" ", "_"), False, why=f"edges body {len(mine)} ({lm:.3f}) ref {len(theirs)} ({lt:.3f})")
                continue
            t = time.time()
            try:
                rc = self.ref.copy()
                ref_new = rc.makeFillet(r, [rc.Edges[i] for i, _ in theirs])
                ok_ref = ref_new.isValid() and len(ref_new.Solids) == 1
            except Exception:  # noqa: BLE001
                ok_ref, ref_new = False, None
            try:                                   # trial on a copy: a failed OCC fillet can raise tolerances on the shared tip shape
                cp = tip.Shape.copy()
                trial = cp.makeFillet(r, [cp.Edges[i] for i, _ in mine])
                ok_trial = trial.isValid() and len(trial.Solids) == 1
            except Exception:  # noqa: BLE001
                ok_trial = False
            if not (ok_ref and ok_trial):
                stage("fillet_" + lb.replace(" ", "_"), False, r=r, n=len(mine), why=dict(ok_ref=ok_ref, ok_trial=ok_trial))
                continue
            f = self.b.newObject("PartDesign::Fillet", lb.replace(" ", "_"))
            f.Base = (tip, [f"Edge{i + 1}" for i, _ in mine])
            f.Radius = r
            f.Refine = False
            self.pb.doc.recompute()
            ok = ok_ref and "Invalid" not in f.State and not f.Shape.isNull() and f.Shape.isValid() and len(f.Shape.Solids) == 1
            why = dict(ok_ref=ok_ref, state=list(f.State), valid=(not f.Shape.isNull()) and f.Shape.isValid(),
                       solids=0 if f.Shape.isNull() else len(f.Shape.Solids))
            if ok:
                dv = abs(f.Shape.Volume - ref_new.Volume) / ref_new.Volume
                why["dv"] = dv
                ok = dv < 1e-4
            if not ok:
                self.b.removeObject(f)
                self.pb.doc.removeObject(f.Name)
                self.b.Tip = tip
                self.pb.doc.recompute()
                stage("fillet_" + lb.replace(" ", "_"), False, r=r, n=len(mine), s=round(time.time() - t, 1), why=why)
                continue
            B.lab(f, lb)
            self.feats.append(lb)
            self.ref = B.solid(ref_new)
            landed += 1
            stage("fillet_" + lb.replace(" ", "_"), True, r=r, n=len(mine), s=round(time.time() - t, 1))
        return landed


def finish(pb, iid, build):
    """Declare the landed feature list, hand the reference to PartBuild.save() (xor 1e-5, centre of mass, bbox minimum), save."""
    pb.features[iid] = list(build.feats)
    pb.refs[iid] = build.ref
    return pb.save()


def write_log(part):
    out = pathlib.Path(pd.PART_DIR) / f"{part}.build_log.json"
    out.write_text(json.dumps(LOG, indent=1), encoding="utf-8")


# ------------------------------------------------------------------ 12.6.8 TE-B11: preflight of a saved production FCStd (LLM-PLM 5.2.1)
def saved_expect(part):
    """preflight_check expectations from parts_cache/topend/<part>.json, written from the saved FCStd at build: exact feature labels, volume
    (relative 1e-5), optimalBoundingBox extents (record rounded to 1e-3 at both ends, so tol_bbox 2e-3). No reference shape: no xor (R-6A-1 on
    gear parts); the Body's stored RefVolume / RefCog / RefMin and ParamsSlice carry the edited / params-changed check."""
    rec = json.loads((pathlib.Path(pd.PART_DIR) / f"{part}.json").read_text(encoding="utf-8"))
    bb = rec["bbox"]
    return dict(expected_features=list(rec["features"]), expected_volume=float(rec["volume_mm3"]),
                expected_bbox=(bb[3] - bb[0], bb[4] - bb[1], bb[5] - bb[2]), tol_bbox=2e-3, params_lookup=pd.params_now)


def preflight_line(rep):
    """One line from a preflight_check report (status match: it raised otherwise)."""
    return (f"{rep['status']} body {rep['body']} features {len(rep['features'])} volume {rep['volume']:.3f} bbox {[round(v, 4) for v in rep['bbox']]} "
            f"params_sha {str(rep['params_sha'])[:12]} params_changed {rep.get('params_changed')} fcstd_edited {rep.get('fcstd_edited')}")


def load_parent(name):
    """Import build_parts/<name>.py under another module name, so its __main__ guard does not run its main()."""
    import importlib.util
    spec = importlib.util.spec_from_file_location(f"{name}_lib", os.path.join(HERE, f"{name}.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ------------------------------------------------------------------ 12.6.6a additive pass on an existing production FCStd (clipped check)
def has_feats(part, iid, feats):
    """True when the Body iid of parts_cache/topend/<part>.FCStd already ends with the feature labels feats."""
    import FreeCAD as App
    doc = App.openDocument(str(pd.PART_DIR / f"{part}.FCStd"))
    try:
        b = [o for o in doc.Objects if o.TypeId == "PartDesign::Body" and o.Label == iid][0]
        labs = [o.Label.rstrip("0123456789") for o in b.Group if o.isDerivedFrom("PartDesign::Feature")]
        want = [x.rstrip("0123456789") for x in feats]
        return labs[-len(want):] == want
    finally:
        App.closeDocument(doc.Name)


def has_label(part, iid, prefix):
    """True when the Body iid of parts_cache/topend/<part>.FCStd has a PartDesign feature whose label starts with prefix."""
    import FreeCAD as App
    doc = App.openDocument(str(pd.PART_DIR / f"{part}.FCStd"))
    try:
        b = [o for o in doc.Objects if o.TypeId == "PartDesign::Body" and o.Label == iid][0]
        return any(o.Label.startswith(prefix) for o in b.Group if o.isDerivedFrom("PartDesign::Feature"))
    finally:
        App.closeDocument(doc.Name)


def additive_pass(part, iid, ops, keep_region, tag="6a"):
    """Open parts_cache/topend/<part>.FCStd, put ops(bd) features on the tip of Body iid (bd = Build with ref = the pre-edit Body).
    Clipped check: inside keep_region (an OCCT solid covering everything that must not change: teeth, race groove, existing bores) the Body equals the
    pre-edit Body (xor <= 1e-3 mm3); the whole Body equals the reference built op by op (xor 1e-5 relative). Saves in place (FreeCAD keeps an FCBak),
    rewrites the Body build record, reload check. Returns (pre, post) shapes."""
    import FreeCAD as App
    import hashlib
    pb = pd.PartBuild(part, {iid: []})
    doc = App.openDocument(str(pb.path))
    pb.doc = doc
    b = [o for o in doc.Objects if o.TypeId == "PartDesign::Body" and o.Label == iid][0]
    pb.bodies[iid] = b
    pre = pd._baked(b.Shape).copy()
    feats0 = [o.Label for o in b.Group if o.isDerivedFrom("PartDesign::Feature")]
    bd = Build(pb, b, ref=pre, feats=feats0)
    with B.dup_labels():
        ops(bd)
    doc.recompute()
    sh = pd._baked(b.Shape)
    if sh.isNull() or not sh.isValid() or len(sh.Solids) != 1:
        raise RuntimeError(f"{iid}: valid {sh.isValid() if not sh.isNull() else None}, solids {len(sh.Solids)}")
    a, p0 = sh.common(keep_region), pre.common(keep_region)
    keep_x = a.cut(p0).Volume + p0.cut(a).Volume
    ref_x = sh.cut(bd.ref).Volume + bd.ref.cut(sh).Volume
    stage(f"{part}_clipped_check", keep_x <= 1e-3 and ref_x <= 1e-5 * sh.Volume, keep_xor=round(keep_x, 5), ref_xor=round(ref_x, 4),
          keep_vol=round(p0.Volume, 1))
    if keep_x > 1e-3 or ref_x > 1e-5 * sh.Volume:
        raise RuntimeError(f"{iid}: clipped check keep xor {keep_x:.4g} mm3, reference xor {ref_x:.4g} mm3")
    stored = json.loads(b.ParamsSlice) if "ParamsSlice" in b.PropertiesList else {}
    sl = json.dumps(dict(sorted(stored.items())), sort_keys=True)
    obb = sh.optimalBoundingBox(True, False)
    for name, typ, val in (("ParamsSlice", "App::PropertyString", sl), ("ParamsSha256", "App::PropertyString", hashlib.sha256(sl.encode()).hexdigest()),
                           ("RefVolume", "App::PropertyFloat", sh.Volume), ("RefCog", "App::PropertyVector", sh.CenterOfMass),
                           ("RefMin", "App::PropertyVector", V(obb.XMin, obb.YMin, obb.ZMin)), ("TE6ARevision", "App::PropertyString", "12.6.6a")):
        if name not in b.PropertiesList:
            b.addProperty(typ, name, "Build")
        setattr(b, name, val)
    post = sh.copy()
    doc.save()
    App.closeDocument(doc.Name)
    pb.doc = None
    pb._reload_check()
    print(f"{pd.SENTINEL} {part} additive 12.6.6a {iid}:{post.Volume:.3f} (pre {pre.Volume:.3f}) features {bd.feats[len(feats0):]}", flush=True)
    return pre, post, bd.feats


def merge_record(part, iid, material, features, record_update, extra=None, key="pass_12_6_6a", record_extra=None):
    """Rewrite parts_cache/topend/<part>.json keeping its existing fields: volume, mass, bbox, instances from the saved FCStd; features; material;
    record updated with record_update under key 'pass_12_6_6a'."""
    import FreeCAD as App
    import Part
    out = pathlib.Path(pd.PART_DIR) / f"{part}.json"
    rec = json.loads(out.read_text(encoding="utf-8"))
    doc = App.openDocument(str(pd.PART_DIR / f"{part}.FCStd"))
    try:
        b = [o for o in doc.Objects if o.TypeId == "PartDesign::Body" and o.Label == iid][0]
        sh = Part.getShape(b).copy()
    finally:
        App.closeDocument(doc.Name)
    bb = sh.optimalBoundingBox(True, False)   # tight box (R-B6-7): Shape.BoundBox runs loose on B-spline and revolved solids
    box = [round(v, 3) for v in (bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax)]
    rho = B.DENSITY[material]
    rec.update({"material": material, "features": features, "volume_mm3": round(sh.Volume, 3), "mass_kg": round(sh.Volume * rho * 1e-6, 4),
                "density_g_cm3": rho, "bbox": box,
                # instance extras of the earlier record (meshes_with, com, ...) carry over; the geometry fields are recomputed
                "instances": [dict({k: v for k, v in ((rec.get("instances") or [{}])[0]).items() if k not in ("mass_kg", "com")},
                                   id=iid, valid=bool(sh.isValid()), solids=len(sh.Solids), volume_mm3=round(sh.Volume, 3), bbox=box)]})
    rec.setdefault("record", {})[key] = record_update
    rec["record"].update(record_extra or {})
    for k, v in (extra or {}).items():
        rec[k] = v
    out.write_text(json.dumps(rec, indent=1), encoding="utf-8")
    print(f"TE6A_RECORD_OK {part} volume {sh.Volume:.3f} mass {rec['mass_kg']} kg -> {out}", flush=True)
    return rec
