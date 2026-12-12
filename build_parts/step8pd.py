"""Step 8.75 PartDesign helper: converts a Step 8 part from Part primitives to PartDesign Body FCStd (supplements/llm_plm_cad.md 2.4 to 2.7, 5.2.1).
Runs under freecadcmd. One script per part (build_parts/pd_<part>.py) calls this module; step8lib.py is read-only here (params, G, derived).

Pattern (reasons in research/sean/cr_scratch/step8.75_engineer_pilot.md):
  * One PartDesign::Body per instance. Name and Label equal the instance id of parts_cache/step8/<part>.json. No App::Link inside a part FCStd.
  * Body.Placement carries the instance rotation about the jig axis (column azimuth); it is identity for jig-frame parts. Heights live in the sketch
    AttachmentOffset (support = an Origin plane of the Body). The Body Shape is in the jig frame, as the STEP is.
  * Feature tree: Sketch (coincident + named DistanceX/DistanceY/Diameter constraints) -> Pad / Revolution / Pocket / Hole. OCCT tool shapes through
    PartDesign::Boolean (tool()) only where a sketch feature cannot express the geometry.
  * preflight_check (common.py) runs before any existing FCStd is rebuilt: volume 1e-5, bbox extents and minimum corner 1e-3 mm, centre of mass 1e-3 mm,
    symmetric difference with the reference solid 1e-5, exact feature names, and the stored build record (ParamsSlice, ParamsSha256, RefVolume, RefCog, RefMin on the Body)
    against the current params. A divergence stops the script with the report and its cause (params changed / FCStd edited / both); STEP8_PD_REBUILD=1 authorizes.
  * Feature direction (Step 8.75.8c): pad, pocket and hole take no `reverse`; Reversed and Midplane are False and the invariant (changed solid on the nominal
    side of the sketch plane, dV of the nominal sign) is checked at build time. Revolutions use V_Axis (fixed name): a sketch is offset so the screw axis is its V_Axis.
  * 30-6060 sections (from_face) are frozen catalogue profiles: one Block constraint per edge; Pad Bar.Length and the sketch AttachmentOffset are the edit handles.

A part script, in outline:
    pb = pd.PartBuild("washer", {"washer": ["Ring", "TabNotch"]})       # feature labels expected per instance (preflight and end check)
    pb.preflight({"washer": reference_solid})                          # reference = the step8lib solid of the same params
    b = pb.body("washer")
    sk = pb.sketch(b, "Ring", "XZ"); pb.poly(sk, pts_rz, "p", ("r", "z")); pb.revolve(b, sk, "Ring")
    ...
    pb.save()                                                          # recompute, check, saveAs, sentinel STEP8_PD_OK
    run via pd.run(main) as the last line of the script."""
import hashlib
import importlib.util
import json
import math
import os
import pathlib
import sys
import time
import traceback

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import common  # noqa: E402
import step8lib as L  # noqa: E402

# ---- params slice read by the build (ParamsSlice / ParamsSha256 on each Body). Every common.get (L.G, profile primitives) records key and value.
_READ = {}
_get_orig = common.get


def _get_recorded(params, key):
    v = _get_orig(params, key)
    _READ[key] = json.loads(json.dumps(v, default=str))
    return v


common.get = _get_recorded


def params_slice():
    """{key: value} of every params key read since this module was imported, JSON-normalised."""
    return dict(sorted(_READ.items()))


_NOW = []


def params_now(key):
    """Current value of a params key from the layered params, loaded once (preflight: compare with the stored slice)."""
    if not _NOW:
        _NOW.append(L.params())
    return _get_orig(_NOW[0], key)


PART_DIR = pathlib.Path(os.environ["STEP8_PD_DIR"]) if os.environ.get("STEP8_PD_DIR") else common.ROOT / "parts_cache" / "step8"
SENTINEL = "STEP8_PD_OK"
REBUILD = os.environ.get("STEP8_PD_REBUILD") == "1"
PLANES = ("XY", "XZ", "YZ")


def load_module(name):
    """Load build_parts/<name>.py under a private module name, so its Step 7 build guard (__name__ == '<name>') does not run."""
    spec = importlib.util.spec_from_file_location("pd_" + name, os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _App():
    import FreeCAD as App
    return App


def V(x=0.0, y=0.0, z=0.0):
    import FreeCAD as App
    return App.Vector(x, y, z)


def off(u=0.0, v=0.0, n=0.0, spin=0.0, flip=False):
    """Sketch AttachmentOffset: sketch origin at (u, v) in the support plane, n along the plane normal; spin degrees about the sketch normal;
    flip turns the sketch over (normal reversed, x reversed) by 180 deg about the sketch y axis."""
    import FreeCAD as App
    rot = App.Rotation(V(0, 0, 1), spin)
    if flip:
        rot = App.Rotation(V(0, 1, 0), 180.0).multiply(rot)
    return App.Placement(V(u, v, n), rot)


def azimuth(deg):
    """Body.Placement for a column instance: rotation about the jig axis."""
    import FreeCAD as App
    return App.Placement(V(), App.Rotation(V(0, 0, 1), deg))


def section_face(p):
    """30-6060 section as a planar face in the XY plane (z = 0), from common.build_profile."""
    sol = common.build_profile(1.0, p)
    return [f for f in sol.Faces if abs(f.BoundBox.ZMax) < 1e-6][0]


DIRECTIONAL = ("PartDesign::Pad", "PartDesign::Pocket", "PartDesign::Hole")
HS_TOL = 1e-6


def _baked(sh):
    c = sh.copy()
    m = c.Placement.toMatrix()
    c.Placement = _App().Placement()
    c.transformShape(m)
    return c.Solids[0] if len(c.Solids) == 1 else c     # a one-solid Compound has no CenterOfMass


def _global_baked(sh, body):
    """Feature shape in the jig frame: its own Placement folded in, then the Body.Placement (a PartDesign feature Shape is in the Body frame, a sketch's
    getGlobalPlacement is not). Without the second step a YZ or XZ sketch under a column-azimuth Body reads on the wrong side."""
    c = _baked(sh).copy()
    if body is not None:
        c.transformShape(body.Placement.toMatrix())
    return c


def direction_problems(f):
    """Feature direction invariant (Topologist finding 3). n = global sketch normal, o = sketch origin; nominal direction d = +n (Pad), -n (Pocket, Hole).
    The changed solid (Pad: feature minus base, first Pad: the feature; Pocket, Hole: base minus feature) lies on the d side of the sketch plane
    (min over its vertices of (v - o).d >= 0) and dV has the sign of the feature (+ Pad, - Pocket and Hole). Reversed and Midplane must be False.
    Returns the list of problems (empty = ok)."""
    kind = f.TypeId.split("::")[-1]
    sk = f.Profile[0] if isinstance(f.Profile, (list, tuple)) else f.Profile
    gp = sk.getGlobalPlacement()
    n = gp.Rotation.multVec(V(0, 0, 1))
    o = gp.Base
    sg = 1.0 if kind == "Pad" else -1.0
    d = V(n.x * sg, n.y * sg, n.z * sg)
    out = []
    if f.Reversed:
        out.append("Reversed is set")
    if (f.SideType != "One side") if "SideType" in f.PropertiesList else getattr(f, "Midplane", False):
        out.append("Midplane / symmetric side type is set")
    body = f.getParentGeoFeatureGroup()
    fs = _global_baked(f.Shape, body)
    base = _global_baked(f.BaseFeature.Shape, body) if getattr(f, "BaseFeature", None) is not None and not f.BaseFeature.Shape.isNull() else None
    if kind == "Pad":
        ch = fs.cut(base) if base is not None else fs
        dv = fs.Volume - (base.Volume if base is not None else 0.0)
    else:
        ch = base.cut(fs)
        dv = fs.Volume - base.Volume
    vs = [(v.Point - o).dot(d) for v in ch.Vertexes]
    if not vs or min(vs) < -HS_TOL:
        out.append(f"changed solid is not on the nominal side of the sketch plane (min {min(vs) if vs else None})")
    if (dv <= 0) if kind == "Pad" else (dv >= 0):
        out.append(f"dV {dv:.6g} has the wrong sign")
    return out


class PreflightStop(RuntimeError):
    pass


class PartBuild:
    def __init__(self, part, features):
        """features: {instance id: [feature labels in tree order]} (PartDesign features only, sketches excluded)."""
        import FreeCAD as App
        self.App = App
        self.part = part
        self.features = features
        self.path = PART_DIR / f"{part}.FCStd"
        self.t0 = time.time()
        self.doc = None
        self.bodies = {}
        self.refs = {}

    # ------------------------------------------------------------------ pre-flight (LLM-PLM 5.2.1)
    def preflight(self, refs):
        """refs: {instance id: reference OCCT solid} built from the same params by the step8lib module (jig frame). Kept for the end-of-build check and the
        Ref* properties. No FCStd yet: nothing to check. FCStd present: every Body is compared with its reference (volume 1e-5, bbox extents and minimum corner
        1e-3 mm, centre of mass 1e-3 mm, symmetric difference 1e-5, exact feature names) and with the stored build record (params changed / FCStd edited);
        any divergence stops the build."""
        self.refs = dict(refs)
        if not self.path.is_file():
            print(f"PREFLIGHT {self.part}: no FCStd at {self.path}, build from params", flush=True)
            return
        for iid, ref in refs.items():
            try:
                rep = common.preflight_check(self.path, expected_features=self.features[iid], body=iid, expected_shape=ref, params_lookup=params_now)
                print(f"PREFLIGHT {self.part}/{iid}: match (volume {rep['volume']:.3f}, xor {rep.get('xor_ratio', 0.0):.2e}, {len(rep['features'])} features, params {rep['params_sha'][:12]})", flush=True)
            except common.PreflightDivergence as e:
                if REBUILD:
                    print(f"PREFLIGHT {self.part}/{iid}: DIVERGED {e.report['divergences']}; STEP8_PD_REBUILD=1 authorizes the overwrite of {self.path}", flush=True)
                    continue
                raise

    # ------------------------------------------------------------------ document, body, sketch
    def _doc(self):
        if self.doc is None:
            self.doc = self.App.newDocument(self.part)
        return self.doc

    def body(self, iid, placement=None):
        doc = self._doc()
        b = doc.addObject("PartDesign::Body", iid)
        b.Label = iid
        if placement is not None:
            b.Placement = placement
        self.bodies[iid] = b
        return b

    def sketch(self, body, label, plane="XY", offset=None):
        """Sketch supported on an Origin plane of the Body (FlatFace); offset = off(...) places it (height, azimuth, flip)."""
        assert plane in PLANES, plane
        sk = body.newObject("Sketcher::SketchObject", label)
        o = [f for f in body.Origin.OriginFeatures if f.Role == plane + "_Plane"][0]
        sk.AttachmentSupport = [(o, "")]
        sk.MapMode = "FlatFace"
        if offset is not None:
            sk.AttachmentOffset = offset
        return sk

    # ------------------------------------------------------------------ sketch geometry with constraints
    def _pin(self, sk, g, pos, x, y, nx, ny, free=()):
        """Fix a sketch point: DistanceX / DistanceY from the origin, named; a coordinate of 0 is PointOnObject on the axis.
        A name in `free` is left unpinned (another constraint, e.g. an Angle, fixes that coordinate)."""
        import Sketcher
        for val, kind, name, axis in ((x, "DistanceX", nx, -2), (y, "DistanceY", ny, -1)):
            if name in free:
                continue
            if abs(val) < 1e-9:
                sk.addConstraint(Sketcher.Constraint("PointOnObject", g, pos, axis))
                continue
            if val > 0:
                i = sk.addConstraint(Sketcher.Constraint(kind, -1, 1, g, pos, val))
            else:
                i = sk.addConstraint(Sketcher.Constraint(kind, g, pos, -1, 1, -val))
            if name:
                sk.renameConstraint(i, name)

    def poly(self, sk, pts, prefix, axes=("x", "y"), construction=False, free=()):
        """Closed polygon: lines, coincident joints, every vertex pinned by named constraints <prefix><i>_<axis> (names are the edit handles);
        names listed in `free` are not pinned (the caller adds the constraint that fixes them)."""
        import Part
        import Sketcher
        n = len(pts)
        ids = [sk.addGeometry(Part.LineSegment(V(*a, 0), V(*b, 0)), construction) for a, b in zip(pts, pts[1:] + pts[:1])]
        for i in range(n):
            sk.addConstraint(Sketcher.Constraint("Coincident", ids[i], 2, ids[(i + 1) % n], 1))
        for i, (x, y) in enumerate(pts):
            self._pin(sk, ids[i], 1, x, y, f"{prefix}{i}_{axes[0]}", f"{prefix}{i}_{axes[1]}", free)
        return ids

    def angle_to_axis(self, sk, geo, pos, deg, name, axis=-2):
        """Named Angle constraint between a sketch axis (-2 = V axis, -1 = H axis) and the line `geo` at its point `pos` (1 start, 2 end), signed like Sketcher."""
        import Sketcher
        i = sk.addConstraint(Sketcher.Constraint("Angle", axis, 1, geo, pos, math.radians(deg)))
        sk.renameConstraint(i, name)
        return i

    def axis_line(self, sk, p0, p1, prefix):
        """Construction line (revolution axis, Axis0 of the sketch): endpoints pinned like poly()."""
        import Part
        g = sk.addGeometry(Part.LineSegment(V(*p0, 0), V(*p1, 0)), True)
        self._pin(sk, g, 1, p0[0], p0[1], prefix + "0_x", prefix + "0_y")
        self._pin(sk, g, 2, p1[0], p1[1], prefix + "1_x", prefix + "1_y")
        return g

    def circle(self, sk, cx, cy, d, name):
        """Circle with named diameter <name>_d and named centre <name>_x / <name>_y (hole centres, annulus rings)."""
        import Part
        import Sketcher
        g = sk.addGeometry(Part.Circle(V(cx, cy, 0), V(0, 0, 1), d / 2.0), False)
        i = sk.addConstraint(Sketcher.Constraint("Diameter", g, d))
        sk.renameConstraint(i, name + "_d")
        self._pin(sk, g, 3, cx, cy, name + "_x", name + "_y")
        return g

    def from_face(self, sk, face, note=None):
        """Transcribe a planar face in the XY plane (outer wire and holes) into sketch lines, arcs and circles, one Block constraint per edge, no Coincident
        constraints (DoF 0). Used for the 30-6060 section (build_profile): a frozen catalogue profile; Pad Bar.Length and the sketch AttachmentOffset are the edit
        handles. Geometry and constraints go in as lists (one solver pass each). Returns (edges, blocks)."""
        import Part
        import Sketcher
        geo = []
        for w in face.Wires:
            for e in w.Edges:
                c = e.Curve
                a, b = e.valueAt(e.FirstParameter), e.valueAt(e.LastParameter)
                if type(c).__name__ == "Line":
                    geo.append(Part.LineSegment(V(a.x, a.y, 0), V(b.x, b.y, 0)))
                elif type(c).__name__ == "Circle":
                    ctr = c.Center
                    if e.isClosed():
                        geo.append(Part.Circle(V(ctr.x, ctr.y, 0), V(0, 0, 1), c.Radius))
                        continue
                    s, t = (a, b) if c.Axis.z > 0 else (b, a)                  # counter-clockwise from s to t
                    a0 = math.atan2(s.y - ctr.y, s.x - ctr.x)
                    a1 = math.atan2(t.y - ctr.y, t.x - ctr.x)
                    if a1 <= a0:
                        a1 += 2 * math.pi
                    geo.append(Part.ArcOfCircle(Part.Circle(V(ctr.x, ctr.y, 0), V(0, 0, 1), c.Radius), a0, a1))
                else:
                    raise RuntimeError("from_face: unsupported edge curve " + type(c).__name__)
        ids = sk.addGeometry(geo, False)
        sk.addConstraint([Sketcher.Constraint("Block", i) for i in ids])
        txt = note or f"Frozen catalogue profile ({len(ids)} edges, one Block each, DoF 0). Edit handles: Pad Bar.Length and the sketch AttachmentOffset."
        sk.Label2 = txt
        return len(ids), len(ids)

    # ------------------------------------------------------------------ features
    def _feat(self, body, typ, label, sk):
        f = body.newObject(typ, label)
        f.Profile = sk
        return f

    def _done(self, f):
        self.doc.recompute()
        if "Invalid" in f.State or f.Shape.isNull():
            raise RuntimeError(f"feature {f.Label} ({f.TypeId}) failed: {f.getStatusString()}")
        if f.TypeId in DIRECTIONAL:
            bad = direction_problems(f)
            if bad:
                raise RuntimeError(f"feature {f.Label} ({f.TypeId}) direction invariant: " + "; ".join(bad))
        return f

    def pad(self, body, sk, length, label):
        f = self._feat(body, "PartDesign::Pad", label, sk)
        f.Type, f.Length, f.Reversed, f.Refine = 0, length, False, True      # SideType stays 'One side' (Midplane is deprecated)
        return self._done(f)

    def pocket(self, body, sk, length, label):
        f = self._feat(body, "PartDesign::Pocket", label, sk)
        f.Type, f.Length, f.Reversed, f.Refine = 0, length, False, True      # SideType stays 'One side' (Midplane is deprecated)
        return self._done(f)

    def revolve(self, body, sk, label, axis=("V_Axis",)):
        f = self._feat(body, "PartDesign::Revolution", label, sk)
        f.ReferenceAxis = (sk, list(axis))
        f.Angle, f.Refine = 360.0, True
        return self._done(f)

    def hole(self, body, sk, dia, label, depth=None, cbore=None):
        """Hole at every circle centre of sk. depth None = through all; cbore = (diameter, depth) counterbore from the sketch plane."""
        f = self._feat(body, "PartDesign::Hole", label, sk)
        f.Threaded = False
        f.Reversed = False
        f.Diameter = dia
        f.DrillPoint = "Flat"
        if depth is None:
            f.DepthType = "ThroughAll"
        else:
            f.DepthType, f.Depth = "Dimension", depth
        if cbore:
            f.HoleCutType, f.HoleCutDiameter, f.HoleCutDepth = "Counterbore", cbore[0], cbore[1]
        f.Refine = True
        return self._done(f)

    def polar(self, body, feature, count, label, angle=360.0, axis_sketch=None):
        """PartDesign::PolarPattern of `feature` (a Pad or Pocket): `count` occurrences over `angle` degrees (360 = full circle, spacing 360/count). The axis is the
        normal axis (N_Axis) of `axis_sketch` when given (a plan sketch whose origin sits on the pattern axis, e.g. a column off the jig axis), else the Body Z axis.
        occurrences and angle are the edit handles. A Transformed feature does not take the Tip itself; the next feature must follow it."""
        pp = body.newObject("PartDesign::PolarPattern", label)
        pp.Originals = [feature]
        if axis_sketch is not None:
            pp.Axis = (axis_sketch, ["N_Axis"])
        else:
            pp.Axis = ([f for f in body.Origin.OriginFeatures if f.Role == "Z_Axis"][0], [""])
        pp.Angle = angle
        pp.Occurrences = count
        pp.Refine = True
        body.Tip = pp
        return self._done(pp)

    def tool(self, body, shape, label, fuse=False):
        """PartDesign::Boolean with an OCCT tool shape (2.5 case 3, 'fuse tools first, one Boolean per Body'): the caller passes ONE fused shape.
        Not used by the six pilot parts."""
        doc = self._doc()
        t = doc.addObject("Part::Feature", label + "Tool")
        t.Shape = shape
        f = body.newObject("PartDesign::Boolean", label)
        f.Type = "Fuse" if fuse else "Cut"
        f.Group = [t]
        return self._done(f)

    # ------------------------------------------------------------------ end of part
    def save(self):
        """Recompute, check each Body (feature list, validity, one solid, equality with the reference solid), store the build record on the Body
        (ParamsSlice, ParamsSha256, RefVolume, RefCog, RefMin), saveAs, reload and check every Revolution axis token, print the sentinel."""
        doc = self._doc()
        doc.recompute()
        out = []
        sl = json.dumps(params_slice(), sort_keys=True)
        sha = hashlib.sha256(sl.encode()).hexdigest()
        for iid, b in self.bodies.items():
            feats = [o.Label for o in b.Group if o.isDerivedFrom("PartDesign::Feature")]
            want = self.features[iid]
            if [x.rstrip("0123456789") for x in feats] != [x.rstrip("0123456789") for x in want]:
                raise RuntimeError(f"{iid}: feature list {feats} differs from the declared {want}")
            sh = b.Shape
            if b.Tip is None or sh.isNull() or not sh.isValid() or len(sh.Solids) != 1:
                raise RuntimeError(f"{iid}: Tip {b.Tip}, valid {sh.isValid() if not sh.isNull() else None}, solids {len(sh.Solids)}")
            mine = _baked(sh)
            ref = _baked(self.refs[iid]) if iid in self.refs else mine
            if iid in self.refs:
                if os.environ.get("STEP8_PD_SAVE_XOR", "1") == "0":   # R-6A-1: coincident helical teeth; volume to 1e-6 relative stands in for the xor
                    c1 = c2 = abs(ref.Volume - mine.Volume) * 5.0
                else:
                    c1, c2 = ref.cut(mine).Volume, mine.cut(ref).Volume
                bbm, bbr = mine.optimalBoundingBox(True, False), ref.optimalBoundingBox(True, False)
                dcom = mine.CenterOfMass.distanceToPoint(ref.CenterOfMass)
                dmin = max(abs(bbm.XMin - bbr.XMin), abs(bbm.YMin - bbr.YMin), abs(bbm.ZMin - bbr.ZMin))
                if (c1 + c2) / ref.Volume > 1e-5 or dcom > 1e-3 or dmin > 1e-3:
                    raise RuntimeError(f"{iid}: Body differs from its reference solid (xor {(c1 + c2) / ref.Volume:.3e} = {c1:.4g} + {c2:.4g} mm3, centre of mass {dcom:.4g} mm, bbox minimum {dmin:.4g} mm)")
            rbb = ref.optimalBoundingBox(True, False)
            for name, typ, val in (("ParamsSlice", "App::PropertyString", sl), ("ParamsSha256", "App::PropertyString", sha),
                                   ("RefVolume", "App::PropertyFloat", ref.Volume), ("RefCog", "App::PropertyVector", ref.CenterOfMass),
                                   ("RefMin", "App::PropertyVector", V(rbb.XMin, rbb.YMin, rbb.ZMin))):
                if name not in b.PropertiesList:
                    b.addProperty(typ, name, "Build")
                setattr(b, name, val)
            out.append((iid, sh.Volume))
        PART_DIR.mkdir(parents=True, exist_ok=True)
        doc.saveAs(str(self.path))
        self.App.closeDocument(doc.Name)
        self.doc = None
        self._reload_check()
        print(f"{SENTINEL} {self.part} {len(out)} bodies " + " ".join(f"{i}:{v:.3f}" for i, v in out) + f" params {sha[:12]} ({len(_READ)} keys) {os.path.getsize(self.path) / 1024:.1f} KB {time.time() - self.t0:.1f} s", flush=True)
        return out

    def _reload_check(self):
        """Open the saved file: every Revolution ReferenceAxis must still be a named axis (V_Axis, H_Axis, N_Axis); a bare 'Axis' lost its ordinal on save."""
        doc = self.App.openDocument(str(self.path))
        try:
            for o in doc.Objects:
                if o.TypeId == "PartDesign::Revolution":
                    subs = list(o.ReferenceAxis[1])
                    if not subs or subs[0] not in ("V_Axis", "H_Axis", "N_Axis"):
                        raise RuntimeError(f"{o.Name}: ReferenceAxis {subs} does not survive save and reload (use V_Axis)")
        finally:
            self.App.closeDocument(doc.Name)


def proxy_part(part, shapes, source):
    """Proxy part as Part::Feature compounds, no Body (supplements/llm_plm_cad.md 2.5 case 1, frozen proxy solids; manager table B7).
    shapes: [(instance id, shape in the jig frame)]. One Part::Feature per instance, Name and Label = the id, in one App::DocumentObjectGroup named after the part.
    Each object carries ParamsSha256 (the params slice of the build) and Source. Saves PART_DIR/<part>.FCStd, reloads it, checks every id and volume, prints the sentinel."""
    App = _App()
    t0 = time.time()
    doc = App.newDocument(part)
    grp = doc.addObject("App::DocumentObjectGroup", "Group")
    grp.Label = part
    sl = json.dumps(params_slice(), sort_keys=True)
    sha = hashlib.sha256(sl.encode()).hexdigest()
    want = {}
    for iid, sh in shapes:
        o = doc.addObject("Part::Feature", iid)
        o.Label = iid
        o.Shape = _baked(sh)
        for name, typ, val in (("ParamsSha256", "App::PropertyString", sha), ("Source", "App::PropertyString", source)):
            o.addProperty(typ, name, "Build")
            setattr(o, name, val)
        grp.addObject(o)
        want[iid] = o.Shape.Volume
    doc.recompute()
    PART_DIR.mkdir(parents=True, exist_ok=True)
    path = PART_DIR / f"{part}.FCStd"
    doc.saveAs(str(path))
    App.closeDocument(doc.Name)
    d2 = App.openDocument(str(path))
    try:
        got = {o.Label: o.Shape.Volume for o in d2.Objects if o.TypeId == "Part::Feature"}
        bodies = [o for o in d2.Objects if o.TypeId == "PartDesign::Body"]
    finally:
        App.closeDocument(d2.Name)
    if bodies or set(got) != set(want) or any(abs(got[i] - want[i]) > 1e-6 * max(1.0, want[i]) for i in want):
        raise RuntimeError(f"{part}: reload check failed ({len(got)} of {len(want)} instances, {len(bodies)} Bodies)")
    print(f"{SENTINEL} {part} {len(want)} Part::Feature, no Body, params {sha[:12]} ({len(_READ)} keys) {os.path.getsize(path) / 1024:.1f} KB {time.time() - t0:.1f} s", flush=True)
    return len(want)


def run(main):
    """Top-level wrapper: a preflight divergence prints the report and stops without writing; any other error prints the traceback and STEP8_PD_FAIL."""
    try:
        main()
    except common.PreflightDivergence as e:
        print("STEP8_PD_DIVERGED", flush=True)
        print("PREFLIGHT DIVERGENCE (LLM-PLM 5.2.1: the FCStd wins; the script did not write):", flush=True)
        for d in e.report["divergences"]:
            print("  - " + str(d), flush=True)
        print(f"  body {e.report.get('body')}, FCStd mtime {e.report.get('mtime')}", flush=True)
        print("  Sync params from the FCStd, or set STEP8_PD_REBUILD=1 to authorize an overwrite (logged).", flush=True)
        print("STEP8_PD_FAIL", flush=True)
    except BaseException:
        traceback.print_exc()
        print("STEP8_PD_FAIL", flush=True)
