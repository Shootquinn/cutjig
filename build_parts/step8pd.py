"""Step 8.75 PartDesign helper: converts a Step 8 part from Part primitives to PartDesign Body FCStd (supplements/llm_plm_cad.md 2.4 to 2.7, 5.2.1).
Runs under freecadcmd. One script per part (build_parts/pd_<part>.py) calls this module; step8lib.py is read-only here (params, G, derived).

Pattern (reasons in research/sean/cr_scratch/step8.75_engineer_pilot.md):
  * One PartDesign::Body per instance. Name and Label equal the instance id of parts_cache/step8/<part>.json. No App::Link inside a part FCStd.
  * Body.Placement carries the instance rotation about the jig axis (column azimuth); it is identity for jig-frame parts. Heights live in the sketch
    AttachmentOffset (support = an Origin plane of the Body). The Body Shape is in the jig frame, as the STEP is.
  * Feature tree: Sketch (coincident + named DistanceX/DistanceY/Diameter constraints) -> Pad / Revolution / Pocket / Hole. OCCT tool shapes through
    PartDesign::Boolean (tool()) only where a sketch feature cannot express the geometry.
  * preflight_check (common.py) runs before any existing FCStd is rebuilt; a divergence stops the script with the report (STEP8_PD_REBUILD=1 authorizes).

A part script, in outline:
    pb = pd.PartBuild("washer", {"washer": ["Ring", "TabNotch"]})       # feature labels expected per instance (preflight and end check)
    pb.preflight({"washer": reference_solid})                          # reference = the step8lib solid of the same params
    b = pb.body("washer")
    sk = pb.sketch(b, "Ring", "XZ"); pb.poly(sk, pts_rz, "p", ("r", "z")); pb.revolve(b, sk, "Ring")
    ...
    pb.save()                                                          # recompute, check, saveAs, sentinel STEP8_PD_OK
    run via pd.run(main) as the last line of the script."""
import importlib.util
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

    # ------------------------------------------------------------------ pre-flight (LLM-PLM 5.2.1)
    def preflight(self, refs):
        """refs: {instance id: reference OCCT solid} built from the same params by the step8lib module. No FCStd yet: nothing to check.
        FCStd present: every Body is compared with its reference (volume 0.1 %, bbox extents 0.1 %, feature list); any divergence stops the build."""
        if not self.path.is_file():
            print(f"PREFLIGHT {self.part}: no FCStd at {self.path}, build from params", flush=True)
            return
        for iid, ref in refs.items():
            bb = ref.optimalBoundingBox(True, False)
            try:
                rep = common.preflight_check(self.path, expected_volume=ref.Volume, expected_features=self.features[iid],
                                             expected_bbox=(bb.XLength, bb.YLength, bb.ZLength), body=iid)
                print(f"PREFLIGHT {self.part}/{iid}: match (volume {rep['volume']:.3f}, {len(rep['features'])} features)", flush=True)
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
    def _pin(self, sk, g, pos, x, y, nx, ny):
        """Fix a sketch point: DistanceX / DistanceY from the origin, named; a coordinate of 0 is PointOnObject on the axis."""
        import Sketcher
        for val, kind, name, axis in ((x, "DistanceX", nx, -2), (y, "DistanceY", ny, -1)):
            if abs(val) < 1e-9:
                sk.addConstraint(Sketcher.Constraint("PointOnObject", g, pos, axis))
                continue
            if val > 0:
                i = sk.addConstraint(Sketcher.Constraint(kind, -1, 1, g, pos, val))
            else:
                i = sk.addConstraint(Sketcher.Constraint(kind, g, pos, -1, 1, -val))
            if name:
                sk.renameConstraint(i, name)

    def poly(self, sk, pts, prefix, axes=("x", "y"), construction=False):
        """Closed polygon: lines, coincident joints, every vertex pinned by named constraints <prefix><i>_<axis> (names are the edit handles)."""
        import Part
        import Sketcher
        n = len(pts)
        ids = [sk.addGeometry(Part.LineSegment(V(*a, 0), V(*b, 0)), construction) for a, b in zip(pts, pts[1:] + pts[:1])]
        for i in range(n):
            sk.addConstraint(Sketcher.Constraint("Coincident", ids[i], 2, ids[(i + 1) % n], 1))
        for i, (x, y) in enumerate(pts):
            self._pin(sk, ids[i], 1, x, y, f"{prefix}{i}_{axes[0]}", f"{prefix}{i}_{axes[1]}")
        return ids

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

    def from_face(self, sk, face, tol=1e-5):
        """Transcribe a planar face in the XY plane (outer wire and holes) into sketch lines and arcs, joined by coincident constraints.
        Used for the 30-6060 section (build_profile). Constraints: coincident only (the section is a transcription, not a dimensioned drawing)."""
        import Part
        import Sketcher
        ends = {}
        n = 0
        for w in face.Wires:
            for e in w.Edges:
                c = e.Curve
                a, b = e.valueAt(e.FirstParameter), e.valueAt(e.LastParameter)
                if type(c).__name__ == "Line":
                    g = sk.addGeometry(Part.LineSegment(V(a.x, a.y, 0), V(b.x, b.y, 0)), False)
                    s, t = a, b
                elif type(c).__name__ == "Circle":
                    ctr = c.Center
                    if e.isClosed():
                        sk.addGeometry(Part.Circle(V(ctr.x, ctr.y, 0), V(0, 0, 1), c.Radius), False)
                        n += 1
                        continue
                    s, t = (a, b) if c.Axis.z > 0 else (b, a)                  # counter-clockwise from s to t
                    a0 = math.atan2(s.y - ctr.y, s.x - ctr.x)
                    a1 = math.atan2(t.y - ctr.y, t.x - ctr.x)
                    if a1 <= a0:
                        a1 += 2 * math.pi
                    g = sk.addGeometry(Part.ArcOfCircle(Part.Circle(V(ctr.x, ctr.y, 0), V(0, 0, 1), c.Radius), a0, a1), False)
                else:
                    raise RuntimeError("from_face: unsupported edge curve " + type(c).__name__)
                n += 1
                for pos, pt in ((1, s), (2, t)):
                    ends.setdefault((round(pt.x / tol), round(pt.y / tol)), []).append((g, pos))
        joined = 0
        for k, lst in ends.items():
            for (g1, p1), (g2, p2) in zip(lst, lst[1:]):
                sk.addConstraint(Sketcher.Constraint("Coincident", g1, p1, g2, p2))
                joined += 1
        return n, joined

    # ------------------------------------------------------------------ features
    def _feat(self, body, typ, label, sk):
        f = body.newObject(typ, label)
        f.Profile = sk
        return f

    def _done(self, f):
        self.doc.recompute()
        if "Invalid" in f.State or f.Shape.isNull():
            raise RuntimeError(f"feature {f.Label} ({f.TypeId}) failed: {f.getStatusString()}")
        return f

    def pad(self, body, sk, length, label, reverse=False):
        f = self._feat(body, "PartDesign::Pad", label, sk)
        f.Type, f.Length, f.Reversed, f.Refine = 0, length, reverse, True
        return self._done(f)

    def pocket(self, body, sk, length, label, reverse=False):
        f = self._feat(body, "PartDesign::Pocket", label, sk)
        f.Type, f.Length, f.Reversed, f.Refine = 0, length, reverse, True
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
        doc = self._doc()
        doc.recompute()
        out = []
        for iid, b in self.bodies.items():
            feats = [o.Label for o in b.Group if o.isDerivedFrom("PartDesign::Feature")]
            want = self.features[iid]
            if [x.rstrip("0123456789") for x in feats] != [x.rstrip("0123456789") for x in want]:
                raise RuntimeError(f"{iid}: feature list {feats} differs from the declared {want}")
            sh = b.Shape
            if b.Tip is None or sh.isNull() or not sh.isValid() or len(sh.Solids) != 1:
                raise RuntimeError(f"{iid}: Tip {b.Tip}, valid {sh.isValid() if not sh.isNull() else None}, solids {len(sh.Solids)}")
            out.append((iid, sh.Volume))
        PART_DIR.mkdir(parents=True, exist_ok=True)
        doc.saveAs(str(self.path))
        print(f"{SENTINEL} {self.part} {len(out)} bodies " + " ".join(f"{i}:{v:.3f}" for i, v in out) + f" {os.path.getsize(self.path) / 1024:.1f} KB {time.time() - self.t0:.1f} s", flush=True)
        return out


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
