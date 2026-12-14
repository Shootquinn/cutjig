"""te_drill_flange: CF-PC drill flange with the integral 96T drill bevel (teeth down) and the lower race V groove printed in (DN 32 (a)), Step 12.6.4 lane C2.
Also the C2 bevel library: pd_te_iris_bevel.py, pd_te_pinion_drill.py and pd_te_pinion_iris.py load this file under the module name "c2lib"
(main() runs only when freecadcmd runs this file: __name__ is then the file stem).

Geometry: build_parts/te_geo_bevel.py (bevel(p, set), race(p), _member, _wrap); definition research/quinn/cr_scratch/step12.6.3_loftsman_geometry_bevel.md
with the Topologist FIXes (step12.6.3_topologist_crossreview.md, bevel 1 to 4). Frame z_F, +Z aft.

Tree, te_drill_flange (identity placement):
  blank and bore   Revolution of bevel()["half_section"] (10 edges, closed CCW, (r, z_F)) sketched on the XZ plane turned 16.875 deg about z_F
                   (seam on a tooth centre, te_bevel.seam_theta)
  race groove      Groove of the V triangle, apex (te_race.apex_r, te_race.lower_apex_z), 45 deg flanks, extended 1.0 past the z_F 12 race face
  bolt hole        Hole, 12 x Ø6.6 through, Ø11 x 6 counterbore from z_F 12 (te_flange.bolt_hole_d, bolt_cbore; PCD te_backcap.bolt_pcd, theta0 + 30n)
  teeth            PartDesign::Boolean Cut, one tool: 96 ruled-loft tooth-space solids fused (LLM-PLM 2.5 case 3, 2.6)

Tooth-space tool (one per space, then rotated to every space centre): developed space outline about the back-cone apex (root arc at rho_root,
involute flanks, radial strip below r_b on the pinion, closing arc at rho_tip + te_bevel.tool_ext_tip), wrapped onto the back cone (te_geo_bevel._wrap),
then each point slid along its ray from the pitch apex onto the plane normal to the pitch generator at distance A + tool_ext_end (heel wire) and
A - F - tool_ext_end (toe wire). The two wires are homothetic about the apex with the same parametrisation, so the ruled loft between them is a set of
cones through the pitch apex: the flanks, root and tips are the cones of the definition. The planar end caps lie in air past the back and front cones."""
import json
import math
import os
import pathlib
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
os.environ.setdefault("STEP8_PD_DIR", str(pathlib.Path(HERE).parent / "parts_cache" / "topend"))
import step8pd as pd  # noqa: E402
import common  # noqa: E402
import te_geo_bevel as G  # noqa: E402
G.common = common       # te_geo_bevel reads keys through the step8pd-recorded common.get: they land in the Body ParamsSlice

ROOT = pathlib.Path(HERE).parent
MATERIAL = "CF-PC"
DENSITY_CFPC = 1.20      # g/cm3, ASSUMED catalogue value for CF-PC filament (key proposal te_mass.cf_pc, step12.6.4_key_proposals_c2.md)
N_FLANK = 60             # points per involute flank (LLM-PLM 2.6: >= 40)
N_ARC = 15               # points per root / closing arc
GEAR_PARTS = {"drill": "te_drill_flange", "iris": "te_iris_bevel"}


def params():
    return common.load_params()


def g(p, k):
    return common.get(p, k)          # step8pd patches common.get: every key read lands in the Body ParamsSlice


def V(x=0.0, y=0.0, z=0.0):
    return pd.V(x, y, z)


class dup_labels:
    """FreeCAD DuplicateLabels on while building (the same feature labels in every Body of a part; TE-B6 compares them with the record)."""
    def __enter__(self):
        import FreeCAD as App
        self.pg = App.ParamGet("User parameter:BaseApp/Preferences/Document")
        self.old = self.pg.GetBool("DuplicateLabels", False)
        self.pg.SetBool("DuplicateLabels", True)

    def __exit__(self, *a):
        self.pg.SetBool("DuplicateLabels", self.old)
        return False


def lab(f, label):
    f.Label = label
    return f


# ------------------------------------------------------------------ tooth-space tool
def _space_edges(mb, ext_tip):
    """Developed (rho, phi) point lists of one tooth space centred on phi = 0, in loop order: root arc (-phi to +phi), +phi flank up,
    closing arc (+ to -), -phi flank down. The pinion flank is a radial line from rho_root to r_b, then the involute."""
    rb, half, zv = mb["rb"], mb["half"], mb["zv"]
    pitch_half = math.pi / zv

    def sp(rho):
        return pitch_half - half + (G.inv(math.acos(rb / rho)) if rho > rb else 0.0)
    r0, r1 = mb["r_root"], mb["r_tip"] + ext_tip
    arc = lambda rho, a0, a1: [(rho, a0 + (a1 - a0) * i / (N_ARC - 1)) for i in range(N_ARC)]  # noqa: E731
    lo = max(r0, rb)
    inv_pts = [(lo + (r1 - lo) * (i / (N_FLANK - 1)) ** (2 if r0 < rb else 1), 0.0) for i in range(N_FLANK)]
    if r0 < rb:
        inv_pts[0] = (rb, 0.0)
    up = [(r, sp(r)) for r, _ in inv_pts]
    edges = [("arc", arc(r0, -sp(r0), sp(r0)))]
    if r0 < rb:
        edges.append(("line", [(r0, sp(r0)), (rb, sp(rb))]))
    edges.append(("flank", up))
    edges.append(("arc", arc(r1, sp(r1), -sp(r1))))
    edges.append(("flank", [(r, -f) for r, f in reversed(up)]))
    if r0 < rb:
        edges.append(("line", [(rb, -sp(rb)), (r0, -sp(r0))]))
    return edges


def space_tool(p, s, which):
    """One tooth-space solid in the member-local frame: pitch apex at the origin, member axis +Z toward the heel, space centred on +X (psi 0)."""
    import Part
    mb = G._member(p, s, which)
    A, F, d = mb["A"], mb["F"], mb["delta"]
    ext_tip, ext_end = g(p, "te_bevel.tool_ext_tip"), g(p, "te_bevel.tool_ext_end")
    n = (math.sin(d), 0.0, math.cos(d))                               # pitch generator at psi 0

    def xyz(rho, phi, D):
        a, q, psi = G._wrap(mb, rho, phi)
        P = (q * math.cos(psi), q * math.sin(psi), a)
        k = D / (P[0] * n[0] + P[1] * n[1] + P[2] * n[2])
        return V(P[0] * k, P[1] * k, P[2] * k)

    edges = _space_edges(mb, ext_tip)
    wires = []
    for D in (A + ext_end, A - F - ext_end):
        es = []
        pts_all = [[xyz(r, f, D) for r, f in pts] for _, pts in edges]
        for i, (kind, _) in enumerate(edges):                          # shared end points: each edge starts where the previous one ends
            pts = pts_all[i]
            pts[-1] = pts_all[(i + 1) % len(edges)][0]
            if kind == "line":
                es.append(Part.LineSegment(pts[0], pts[-1]).toShape())
            else:
                bs = Part.BSplineCurve()
                bs.interpolate(pts)
                es.append(bs.toShape())
        wires.append(Part.Wire(es))
    sol = Part.makeLoft(wires, True, True)
    if sol.Volume < 0:
        sol.reverse()
    if not sol.isValid() or sol.Volume <= 0 or len(sol.Solids) != 1:
        raise RuntimeError(f"space tool {s}/{which}: valid {sol.isValid()}, volume {sol.Volume}, solids {len(sol.Solids)}")
    return sol


def gear_tool(p, s):
    """Fused tool of the 96 spaces of the set-s gear in z_F: spaces centred at 360 k / z_gear (TE pinion azimuths are space centres)."""
    import Part
    t0 = space_tool(p, s, "gear")
    if s == "iris":
        t0 = t0.mirror(V(), V(0, 0, 1))                                 # iris teeth face +Z: z = apex - a
    t0.translate(V(0, 0, g(p, f"te_bevel.apex_z_{s}")))
    zg = g(p, "te_bevel.z_gear")
    tools = []
    for k in range(zg):
        c = t0.copy()
        c.rotate(V(), V(0, 0, 1), 360.0 * k / zg)
        tools.append(c)
    return fuse_disjoint(tools), t0


def pinion_tool(p, s):
    """Fused tool of the 16 pinion spaces in the pinion-local frame (axis +Z = u, +X = w1 = the psi 0 tooth): spaces at 180 / z + 360 k / z."""
    t0 = space_tool(p, s, "pinion")
    z = g(p, "te_pinion.z")
    tools = []
    for k in range(z):
        c = t0.copy()
        c.rotate(V(), V(0, 0, 1), 180.0 / z + 360.0 * k / z)
        tools.append(c)
    return fuse_disjoint(tools), t0


def fuse_disjoint(tools):
    """Fuse first (LLM-PLM 2.5): the space tools are disjoint (half-angle at the tool tip > 0, te_geo_bevel), so the fuse is a compound of solids."""
    import Part
    f = tools[0].multiFuse(tools[1:]) if len(tools) > 1 else tools[0]
    if len(f.Solids) != len(tools):
        raise RuntimeError(f"tool fuse: {len(f.Solids)} solids from {len(tools)} disjoint tools")
    return Part.makeCompound(f.Solids)


# ------------------------------------------------------------------ sketches and features
def seam_offset(theta_deg, n=0.0):
    """AttachmentOffset of an XZ-plane sketch (sketch x = X, y = Z, normal -Y) turned theta about z_F: rotation about the sketch y axis."""
    import FreeCAD as App
    return App.Placement(V(0, 0, n), App.Rotation(V(0, 1, 0), theta_deg))


def groove(pb, body, sk, label):
    f = body.newObject("PartDesign::Groove", label.replace(" ", "_"))
    f.Profile = sk
    f.ReferenceAxis = (sk, ["V_Axis"])
    f.Angle = 360.0
    f.Refine = True
    return lab(pb._done(f), label)


def groove_tri(p, side):
    """V groove section (r, z_F): apex, flanks at 45 deg out to 1.0 past the race face (into air)."""
    R = g(p, "te_race.apex_r")
    half = math.radians(g(p, "te_race.groove_angle") / 2)
    if side == "lower":
        az, face, sg = g(p, "te_race.lower_apex_z"), g(p, "te_flange.z_top"), 1.0
    else:
        az, face, sg = g(p, "te_race.upper_apex_z"), g(p, "te_bevel.iris_underside_z"), -1.0
    zt = face + sg * 1.0
    w = abs(zt - az) * math.tan(half)
    pts = [(R, az), (R + w, zt), (R - w, zt)] if sg > 0 else [(R, az), (R - w, zt), (R + w, zt)]
    return pts, (R, az), face


def chamfer_tri(a, b):
    """Closed (r, z) triangle of an edge chamfer: a on the face, b on the adjacent surface, both legs measured from the corner.
    The chamfer line a-b is extended 1.0 past each end into air; the third vertex (b'.r, a'.z) sits on the air side of the corner."""
    ln = math.dist(a, b)
    ux, uz = (a[0] - b[0]) / ln, (a[1] - b[1]) / ln
    a2, b2 = (a[0] + ux, a[1] + uz), (b[0] - ux, b[1] - uz)
    return [a2, b2, (b2[0], a2[1])]


def gear_production(p, s, d):
    """12.6.5 production feature, additive on the 12.6.4 FCStd, te_drill_flange only (orchestrator ruling: G1 approved, G2 and G3 rejected):
    bed chamfer, te_bevel.bed_chamfer x 45 deg on the rod bore edge (r 10.25) of the race face z_F 12 (the bed face), so the first layers keep the
    Ø20.5 rod clearance bore open. Counterbores and bolt holes unchanged (Ø11 x 6 holds). te_iris_bevel: no feature."""
    c = g(p, "te_bevel.bed_chamfer")
    hs = d["b"]["half_section"]
    face_tag = "race face"
    i = [k for k, e in enumerate(hs) if face_tag in e[2]][0]
    if s == "drill":
        rim, cone_far, bore_r = hs[i], hs[i - 1], hs[-1][0]      # race face (165.33, 12) -> bore (10.25, 12); back cone runs from (168.32, -5.91)
    else:
        rim, cone_far, bore_r = hs[i + 1], hs[i + 2], hs[i][0]   # race face (114, 15.91) -> (165.33, 15.91); back cone up to (168.32, 33.82)
    zb = rim[1]
    sp = -1.0 if s == "drill" else 1.0                             # into the part from the bed face
    ln = math.dist(rim[:2], cone_far[:2])
    ur, uz = (cone_far[0] - rim[0]) / ln, (cone_far[1] - rim[1]) / ln
    tri_rim = chamfer_tri((rim[0] - c, zb), (rim[0] + c * ur, zb + c * uz))
    tri_bore = chamfer_tri((bore_r + c, zb), (bore_r, zb + sp * c))
    if s != "drill":                                               # orchestrator ruling 12.6.5 (G3 rejected): te_iris_bevel keeps its 12.6.4 FCStd
        return [], {"c": None, "note": "no production feature (G3 rejected: nothing seats on the bore or rim edge)"}
    return [("bed chamfer", "BedChamferSketch", [tri_bore])], {"c": c, "face_z": zb, "bore_r": bore_r, "edge": "rod bore only (G1; rim chamfer G2 rejected)"}


IRIS_PK = ("bore_d", "bore_across_flat", "shaft_flat_depth")     # 12.7 lane 10 (Quinn ruling 2026-12-13): te_pinion.<k>_iris on the D8 iris set


def pk(p, s, k):
    """te_pinion.<k>, or te_pinion.<k>_iris on the iris set for the D8 bore keys. The drill path reads only the original keys."""
    return g(p, f"te_pinion.{k}_iris") if s == "iris" and k in IRIS_PK else g(p, f"te_pinion.{k}")


def has_xpin(p, s):
    """D3 cross pin hole on the drill set only; iris torque by the ground flat (te_pinion.torque_iris, hardened D8 rod not drilled)."""
    if s == "drill":
        return True
    return "no cross hole" not in str(g(p, "te_pinion.torque_iris"))


def pinion_production(p, s, info, fd):
    """12.6.5 production features, additive on the 12.6.4 FCStd (pinion-local (q, a)):
    bore lead-in chamfer: te_pinion.bore_lead_in x 45 deg on the round bore at the hub face a 177.33 (hub face on the bed; the stub enters here).
    D flat lead-in: 45 deg cone from the flat (q 5.0) to the bore wall (q 6.0) at the flat entry a 168.83, depth te_pinion.shaft_flat_depth 1.0 at the
    flat centre, tapering to 0 at the chord ends; the stub flat engages it after the round hub bore. Line-to-line D-bore fit unchanged (bore_d 12.0,
    bore_across_flat 11.0 on the stub's 12.0 / 11.0)."""
    c = g(p, "te_pinion.bore_lead_in")
    lead = pk(p, s, "shaft_flat_depth")
    br, af = fd["bore_r"], info["hub"][1]
    a1, qf = fd["a1"], fd["q_flat"]
    tri_bore = chamfer_tri((br + c, af), (br, af - c))
    tri_flat = [(br, a1), (qf - 0.5, a1 - lead - 0.5), (qf - 0.5, a1 + 0.5)]   # hypotenuse q = qf + (a - (a1 - lead)); qf + lead = br
    return ([("bore lead-in chamfer", "BoreLeadInSketch", [tri_bore]), ("D flat lead-in", "FlatLeadInSketch", [tri_flat])],
            {"bore_lead_in": c, "hub_face_a": af, "flat_lead": lead, "flat_entry_a": a1})


def add_production(pb, b, prod, seam_deg, axes):
    """Append each production Groove (one sketch, closed triangles, revolved 360 about the sketch V axis) after the Tip."""
    for label, skname, polys in prod:
        sk = pb.sketch(b, skname, "XZ", seam_offset(seam_deg))
        for k, tri in enumerate(polys):
            pb.poly(sk, poly_ccw(tri), f"c{k}_", axes)
        groove(pb, b, sk, label)


def cut_production(ref, prod, seam_deg):
    for _, _, polys in prod:
        for tri in polys:
            ref = ref.cut(ref_revolve(poly_ccw(tri), seam_deg))
    return solid1(ref.removeSplitter())


def open_doc(ctx):
    """Additive edit (LLM-PLM 5.2.1): open the 12.6.4 FCStd that matched its preflight and hand its Bodies to the PartBuild."""
    import FreeCAD as App
    pb = ctx["pb"]
    with dup_labels():
        pb.doc = App.openDocument(str(pb.path))
    for iid in ctx["feats"]:
        pb.bodies[iid] = pb.doc.getObject(iid)
        assert pb.bodies[iid] is not None, iid
    return pb.doc


def poly_ccw(pts):
    a = 0.5 * sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))
    return pts if a > 0 else list(reversed(pts))


def ref_revolve(pts_rz, theta_deg=0.0):
    """OCCT reference: revolve a closed (r, z) polygon about z_F; the face lies in the XZ plane turned theta."""
    import Part
    w = Part.makePolygon([V(r, 0, z) for r, z in pts_rz] + [V(pts_rz[0][0], 0, pts_rz[0][1])])
    sol = Part.Face(w).revolve(V(), V(0, 0, 1), 360.0)
    sol.rotate(V(), V(0, 0, 1), theta_deg)
    return sol


def ref_cyl(d, z0, z1, x=0.0, y=0.0):
    import Part
    return Part.makeCylinder(d / 2.0, z1 - z0, V(x, y, z0), V(0, 0, 1))


def solid1(sh):
    return sh.Solids[0] if len(sh.Solids) == 1 else sh


# ------------------------------------------------------------------ gear part (drill flange, iris bevel)
def gear_dims(p, s):
    b = G.bevel(p, s)
    d = {"b": b, "poly": [(r, z) for r, z, _ in b["half_section"]], "edges": [e for _, _, e in b["half_section"]],
         "seam": g(p, "te_bevel.seam_theta"), "apex": g(p, f"te_bevel.apex_z_{s}")}
    if s == "drill":
        n, t0, pcd = g(p, "te_backcap.bolt_n"), g(p, "te_backcap.bolt_theta0"), g(p, "te_backcap.bolt_pcd")
        d["holes"] = [(pcd / 2 * math.cos(math.radians(t0 + 360.0 * i / n)), pcd / 2 * math.sin(math.radians(t0 + 360.0 * i / n))) for i in range(n)]
        d["hole_d"], d["cbore"] = g(p, "te_flange.bolt_hole_d"), tuple(g(p, "te_flange.bolt_cbore"))
        d["hole_face_z"] = g(p, "te_flange.z_top")
    else:
        r = g(p, "te_bevel.iris_flange_dowel_r")
        d["holes"] = [(r * math.cos(math.radians(t)), r * math.sin(math.radians(t))) for t in g(p, "te_bevel.iris_flange_dowel_theta")]
        d["hole_d"], d["depth"] = g(p, "te_bevel.iris_flange_dowel_d"), g(p, "te_bevel.iris_flange_dowel_depth_bevel")
        d["hole_face_z"] = g(p, "te_bevel.iris_flange_disc_z")[0]
    return d


def gear_reference(p, s, d, tool):
    """OCCT reference solid of the same params (PartBuild.save compares the Body with it: xor 1e-5, centre of mass 1e-3)."""
    ref = ref_revolve(poly_ccw(d["poly"]), d["seam"])
    tri, _, _ = groove_tri(p, "lower" if s == "drill" else "upper")
    ref = ref.cut(ref_revolve(poly_ccw(tri), d["seam"]))
    zf = d["hole_face_z"]
    for x, y in d["holes"]:
        if s == "drill":
            ref = ref.cut(ref_cyl(d["hole_d"], d["b"]["blank_z"][0] - 1.0, zf, x, y)).cut(ref_cyl(d["cbore"][0], zf - d["cbore"][1], zf + 1.0, x, y))
        else:
            ref = ref.cut(ref_cyl(d["hole_d"], zf - d["depth"], zf, x, y))
    return solid1(ref.cut(tool).removeSplitter())


def prepare_gear(s):
    """Tool, OCCT reference and PartBuild for te_drill_flange (s drill) or te_iris_bevel (s iris); no document yet (F-14: the part script's main() runs
    preflight_check, then new_doc, then make_gear)."""
    t_start = time.time()
    part = GEAR_PARTS[s]
    p = params()
    d = gear_dims(p, s)
    hole_label = "bolt hole" if s == "drill" else "dowel hole"
    feats = {part: ["blank and bore", "race groove", hole_label, "teeth"]}                 # 12.6.4 tree (preflight of the existing FCStd)
    prod, prod_info = gear_production(p, s, d)
    feats_prod = {part: feats[part] + [x[0] for x in prod]}
    pb = pd.PartBuild(part, feats_prod)
    tool, t0 = gear_tool(p, s)
    print(f"C2 {part}: tool {len(tool.Solids)} solids, one space {t0.Volume:.3f} mm3, {time.time() - t_start:.1f} s", flush=True)
    ref = gear_reference(p, s, d, tool)
    print(f"C2 {part}: reference volume {ref.Volume:.3f}, valid {ref.isValid()}, {time.time() - t_start:.1f} s", flush=True)
    ref_prod = cut_production(ref, prod, d["seam"])
    print(f"C2 {part}: production reference volume {ref_prod.Volume:.3f} (bed chamfer {ref.Volume - ref_prod.Volume:.3f} mm3), {time.time() - t_start:.1f} s", flush=True)
    pb.refs = {part: ref_prod}
    return {"s": s, "part": part, "p": p, "d": d, "pb": pb, "feats": feats, "refs": {part: ref}, "feats_prod": feats_prod, "refs_prod": {part: ref_prod},
            "prod": prod, "prod_info": prod_info, "tool": tool, "hole_label": hole_label, "t0": t_start, "additive": False}


def make_gear(ctx):
    s, part, p, d, pb, tool, hole_label, t_start = (ctx[k] for k in ("s", "part", "p", "d", "pb", "tool", "hole_label", "t0"))
    with dup_labels():
        if ctx["additive"]:
            b = pb.bodies[part]
            add_production(pb, b, ctx["prod"], d["seam"], ("r", "z"))
            print(f"C2 {part}: additive production features on the 12.6.4 FCStd, Body volume {b.Shape.Volume:.3f}, {time.time() - t_start:.1f} s", flush=True)
            pb.save()
            write_gear_record(p, s, d, ctx)
            return
        b = pb.body(part)
        sk = pb.sketch(b, "BlankSketch", "XZ", seam_offset(d["seam"]))
        pb.poly(sk, d["poly"], "p", ("r", "z"))
        lab(pb.revolve(b, sk, "blank_and_bore"), "blank and bore")
        tri, apex, face = groove_tri(p, "lower" if s == "drill" else "upper")
        sk = pb.sketch(b, "RaceGrooveSketch", "XZ", seam_offset(d["seam"]))
        pb.poly(sk, tri, "v", ("r", "z"))
        groove(pb, b, sk, "race groove")
        sk = pb.sketch(b, "HoleSketch", "XY", pd.off(0, 0, d["hole_face_z"]))
        for i, (x, y) in enumerate(d["holes"]):
            pb.circle(sk, x, y, d["hole_d"], f"h{i}")
        if s == "drill":
            lab(pb.hole(b, sk, d["hole_d"], "bolt_hole", None, d["cbore"]), "bolt hole")
        else:
            lab(pb.hole(b, sk, d["hole_d"], "dowel_hole", d["depth"]), "dowel hole")
        lab(pb.tool(b, tool, "teeth"), "teeth")
        add_production(pb, b, ctx["prod"], d["seam"], ("r", "z"))
        print(f"C2 {part}: Body volume {b.Shape.Volume:.3f}, {time.time() - t_start:.1f} s", flush=True)
        pb.save()
    write_gear_record(p, s, d, ctx)


def gear_teeth_entry(p, s, d):
    """TE-B7 shell for probe_topend.count_teeth: r 165 (between the root and tip cones near the heel), band below the root cone and inside the face cone."""
    if s == "drill":
        band = [-7.5, 0.5]
    else:
        mid = (g(p, "te_flange.z_top") + g(p, "te_bevel.iris_underside_z")) / 2
        band = [2 * mid - 0.5, 2 * mid + 7.5]
    return [{"name": "heel", "r": 165.0, "axis": [[0.0, 0.0, 0.0], [0.0, 0.0, 1.0]], "band": band}]


def write_gear_record(p, s, d, ctx):
    part = GEAR_PARTS[s]
    b = d["b"]
    pins = [f"te_pinion_{s}_{int(round(a)):03d}" for a in g(p, f"te_pinion.azimuths_{s}")]
    tri, apex, face = groove_tri(p, "lower" if s == "drill" else "upper")
    rec = {"part": part, "module": f"build_parts/pd_{part}.py", "make": "print", "material": MATERIAL, "rotates": True, "print_round": True,
           "features": ctx["feats_prod"][part],
           "rotates_axis": [[0.0, 0.0, 0.0], [0.0, 0.0, 1.0]],
           "teeth": gear_teeth_entry(p, s, d), "tooth_band_z": sorted([b["toe_tip"][1], b["heel_tip"][1]]),
           "record": {"set": s, "z_gear": g(p, "te_bevel.z_gear"), "seam_theta_deg": d["seam"], "pitch_apex_z": d["apex"],
                      "half_section": b["half_section"], "groove_apex_rz": list(apex), "groove_face_z": face, "groove_angle": g(p, "te_race.groove_angle"),
                      "holes_xy": [[round(x, 4), round(y, 4)] for x, y in d["holes"]], "hole_d": d["hole_d"],
                      "cbore": list(d.get("cbore", ())), "hole_depth": d.get("depth"), "hole_face_z": d["hole_face_z"],
                      "bed_chamfer": ctx["prod_info"], "production": "12.6.5 additive on the 12.6.4 FCStd: bed chamfer" if ctx["additive"] else "12.6.5 full build",
                      "print_orientation": "race face on the bed, round part, full bed (HR)"},
           "instance_extra": {part: {"meshes_with": pins}}}
    return write_record(part, [part], rec)


def write_record(part, ids, meta):
    """parts_cache/topend/<part>.json from the saved FCStd (Body Shape, global)."""
    import FreeCAD as App
    import Part
    path = pd.PART_DIR / f"{part}.FCStd"
    doc = App.openDocument(str(path))
    try:
        objs = {o.Label: o for o in doc.Objects if o.TypeId == "PartDesign::Body"}
        insts, vol = [], 0.0
        for iid in ids:
            sh = Part.getShape(objs[iid]).copy()
            bb = sh.optimalBoundingBox(True, False)    # tight box (R-B6-7): Shape.BoundBox runs loose on B-spline solids
            row = {"id": iid, "valid": bool(sh.isValid()), "solids": len(sh.Solids), "volume_mm3": round(sh.Volume, 3),
                   "bbox": [round(v, 3) for v in (bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax)]}
            row.update(meta.get("instance_extra", {}).get(iid, {}))
            insts.append(row)
            vol += sh.Volume
    finally:
        App.closeDocument(doc.Name)
    rec = {k: v for k, v in meta.items() if k != "instance_extra"}
    rec.update({"moves": True, "frame": "z_F", "mass_kg": round(vol * DENSITY_CFPC * 1e-6, 4), "volume_mm3": round(vol, 3),
                "bbox": [round(min(i["bbox"][k] for i in insts), 3) for k in range(3)] + [round(max(i["bbox"][k] for i in insts), 3) for k in range(3, 6)],
                "density_g_cm3": DENSITY_CFPC, "density_tag": "ASSUMED", "step": f"output/topend/{part}.step", "instances": insts})
    out = path.with_suffix(".json")
    out.write_text(json.dumps(rec, indent=1), encoding="utf-8")
    print(f"TE_C2_RECORD_OK {part} {len(insts)} instances volume {vol:.3f} mass {rec['mass_kg']} kg -> {out}", flush=True)
    return rec


# ------------------------------------------------------------------ pinion part
def pinion_profile(p, s):
    """Closed (q, a) half-section in the pinion-local frame (q radius about the pinion axis, a along it from the pitch apex), CCW:
    toe tip -> face cone -> heel tip -> back cone -> hub plane a 168.83 -> hub cylinder q 15 -> hub face a 177.33 -> bore q 6 -> front cone -> toe tip."""
    mb = G._member(p, s, "pinion")
    A, F, d = mb["A"], mb["F"], mb["delta"]
    f = (A - F) / A
    a_h, q_h, _ = G._wrap(mb, mb["r_tip"], 0.0)                 # heel tip
    a_t, q_t = a_h * f, q_h * f                                   # toe tip
    hub_r = g(p, "te_pinion.hub_d") / 2
    bore_r = pk(p, s, "bore_d") / 2
    sec = g(p, "te_pinion.section")
    shaft_r = g(p, "te_pinion.shaft_r")
    a_face = shaft_r[0] + sec[0]                                  # hub face r 177.33 = te_pinion.shaft_r[0] 137.72 + section 39.61, on the inner bushing flange
                                                                  # (toe tip a_t 137.7221 is 0.0021 past the key 137.72; a_t + 39.61 overlapped the bushing 0.57 mm3)
    a_hub0 = g(p, "te_pinion.cross_pin_r") * 2 - a_face           # hub boss start: hub centred on the cross pin (168.83 to 177.33)
    tn = math.tan(d)
    q_bc = q_h - (a_hub0 - a_h) / tn                              # back cone at the hub plane
    a_fc = a_t + (q_t - bore_r) * tn                              # front cone at the bore
    pts = [(q_t, a_t), (q_h, a_h), (q_bc, a_hub0), (hub_r, a_hub0), (hub_r, a_face), (bore_r, a_face), (bore_r, a_fc)]
    info = {"heel_tip": [a_h, q_h], "toe_tip": [a_t, q_t], "hub": [a_hub0, a_face, hub_r], "bore_r": bore_r, "front_cone_at_bore": a_fc,
            "back_cone_at_hub": q_bc, "shaft_r": list(shaft_r), "toe_tip_vs_shaft_end": a_t - shaft_r[0]}
    return poly_ccw(pts), info


def pinion_placement(p, s, az):
    """Instance placement: rotation columns [w1, w2, u], translation (0, 0, apex) (Topologist, placement composition)."""
    import FreeCAD as App
    th = math.radians(az)
    up = 1.0 if s == "drill" else -1.0
    u = (math.cos(th), math.sin(th), 0.0)
    w1 = (0.0, 0.0, up)
    w2 = (u[1] * w1[2] - u[2] * w1[1], u[2] * w1[0] - u[0] * w1[2], u[0] * w1[1] - u[1] * w1[0])
    m = App.Matrix(w1[0], w2[0], u[0], 0.0, w1[1], w2[1], u[1], 0.0, w1[2], w2[2], u[2], g(p, f"te_bevel.apex_z_{s}"), 0, 0, 0, 1)
    return App.Placement(m), (u, w1, w2)


def flat_dims(p, s):
    """D bore: flat at q = bore_across_flat - bore_r from the axis, normal +z_F on every stub (lane B1 clocking): +w1 (psi 0) on the drill set
    (w1 = +z_F), -w1 (psi 180) on the iris set (w1 = -z_F). Band a from the front cone at the bore (the bore starts there) to
    te_pinion.shaft_flat_r[1]. Stub flat on the same plane: line-to-line. The revolve seam sits on the tooth centre opposite the flat (psi_flat + 180)."""
    _, info = pinion_profile(p, s)
    bore_r = pk(p, s, "bore_d") / 2
    qf = pk(p, s, "bore_across_flat") - bore_r                         # drill 5.0, iris 3.33
    fr = g(p, "te_pinion.shaft_flat_r")
    return {"q_flat": qf, "a0": max(fr[0], info["front_cone_at_bore"]), "a1": fr[1], "bore_r": bore_r, "psi_deg": 0.0 if s == "drill" else 180.0, "seam_psi_deg": 180.0 if s == "drill" else 0.0,
            "half_chord": math.sqrt(bore_r ** 2 - qf ** 2)}


def flat_segment(fd):
    """OCCT segment of the Ø12 bore beyond the flat plane x = -q_flat (pinion-local), a0 to a1."""
    import Part
    r, qf = fd["bore_r"], fd["q_flat"]
    c = fd["half_chord"]
    arc = Part.Arc(V(-qf, c, fd["a0"]), V(-r, 0, fd["a0"]), V(-qf, -c, fd["a0"])).toShape()
    ln = Part.LineSegment(V(-qf, -c, fd["a0"]), V(-qf, c, fd["a0"])).toShape()
    seg = Part.Face(Part.Wire([arc, ln])).extrude(V(0, 0, fd["a1"] - fd["a0"]))
    seg.rotate(V(), V(0, 0, 1), fd["psi_deg"] - 180.0)
    return seg


def flat_sketch(pb, sk, fd):
    """Arc (centre on the origin, radius bore_r) closed by the vertical chord at x = -q_flat; DoF 0."""
    import Part
    import Sketcher
    r, qf, c = fd["bore_r"], fd["q_flat"], fd["half_chord"]
    al = math.acos(qf / r)
    ga = sk.addGeometry(Part.ArcOfCircle(Part.Circle(V(), V(0, 0, 1), r), math.pi - al, math.pi + al), False)
    gl = sk.addGeometry(Part.LineSegment(V(-qf, -c, 0), V(-qf, c, 0)), False)
    sk.addConstraint(Sketcher.Constraint("Coincident", ga, 3, -1, 1))
    i = sk.addConstraint(Sketcher.Constraint("Radius", ga, r))
    sk.renameConstraint(i, "bore_r")
    sk.addConstraint(Sketcher.Constraint("Coincident", gl, 1, ga, 2))
    sk.addConstraint(Sketcher.Constraint("Coincident", gl, 2, ga, 1))
    sk.addConstraint(Sketcher.Constraint("Vertical", gl))
    i = sk.addConstraint(Sketcher.Constraint("DistanceX", gl, 1, -1, 1, qf))
    sk.renameConstraint(i, "flat_q")


def pinion_reference(p, s, prof, tool):
    import Part
    ref = ref_revolve([(q, a) for q, a in prof], flat_dims(p, s)["seam_psi_deg"]).fuse(flat_segment(flat_dims(p, s))).removeSplitter()
    pin_d, pin_a = g(p, "te_pinion.cross_pin_d"), g(p, "te_pinion.cross_pin_r")
    hub_r = g(p, "te_pinion.hub_d") / 2
    if has_xpin(p, s):
        ref = ref.cut(Part.makeCylinder(pin_d / 2, 2 * hub_r + 2, V(0, -hub_r - 1, pin_a), V(0, 1, 0)))
    return ref.cut(tool).removeSplitter()


def prepare_pinion(s):
    """te_pinion_drill (s drill) or te_pinion_iris (s iris): one Body per azimuth, built in the pinion-local frame, Body.Placement = instance placement.
    Tool, references and PartBuild; no document yet."""
    t_start = time.time()
    part = f"te_pinion_{s}"
    p = params()
    azs = g(p, f"te_pinion.azimuths_{s}")
    ids = [(f"{part}_{int(round(a)):03d}", a) for a in azs]
    feat_list = ["blank and bore", "torque feature D bore flat"] + (["cross pin hole"] if has_xpin(p, s) else []) + ["teeth"]   # 12.6.4 tree (iris: no cross hole, 12.7 lane 10)
    feats = {i: feat_list for i, _ in ids}
    prof, info = pinion_profile(p, s)
    fd = flat_dims(p, s)
    prod, prod_info = pinion_production(p, s, info, fd)
    feat_prod = feat_list + [x[0] for x in prod]
    feats_prod = {i: feat_prod for i, _ in ids}
    tool, t0 = pinion_tool(p, s)
    print(f"C2 {part}: tool {len(tool.Solids)} solids, one space {t0.Volume:.3f} mm3", flush=True)
    ref_local = solid1(pinion_reference(p, s, prof, tool))
    ref_prod_local = cut_production(ref_local, prod, fd["seam_psi_deg"])
    print(f"C2 {part}: production reference {ref_prod_local.Volume:.3f} (lead-ins {ref_local.Volume - ref_prod_local.Volume:.3f} mm3 per pinion)", flush=True)
    refs, refs_prod = {}, {}
    for iid, a in ids:
        for src, dst in ((ref_local, refs), (ref_prod_local, refs_prod)):
            r = src.copy()
            r.Placement = pinion_placement(p, s, a)[0]
            dst[iid] = solid1(pd._baked(r))
    pb = pd.PartBuild(part, feats_prod)
    pb.refs = refs_prod
    return {"s": s, "part": part, "p": p, "pb": pb, "feats": feats, "refs": refs, "feats_prod": feats_prod, "refs_prod": refs_prod, "prod": prod,
            "prod_info": prod_info, "tool": tool, "ids": ids, "prof": prof, "info": info, "feat_list": feat_prod, "t0": t_start, "additive": False}


def make_pinion(ctx):
    s, part, p, pb, tool, ids, prof, info, feat_list, t_start = (ctx[k] for k in ("s", "part", "p", "pb", "tool", "ids", "prof", "info", "feat_list", "t0"))
    pin_d, pin_a = g(p, "te_pinion.cross_pin_d"), g(p, "te_pinion.cross_pin_r")
    hub_r = g(p, "te_pinion.hub_d") / 2
    with dup_labels():
        for iid, a in ids:
            fd = flat_dims(p, s)
            if ctx["additive"]:
                b = pb.bodies[iid]
                add_production(pb, b, ctx["prod"], fd["seam_psi_deg"], ("q", "a"))
                print(f"C2 {part}/{iid}: additive production features, Body volume {b.Shape.Volume:.3f} (ref {pb.refs[iid].Volume:.3f}), {time.time() - t_start:.1f} s", flush=True)
                continue
            pl = pinion_placement(p, s, a)[0]
            b = pb.body(iid, pl)
            sk = pb.sketch(b, "BlankSketch", "XZ", seam_offset(fd["seam_psi_deg"]))
            pb.poly(sk, prof, "p", ("q", "a"))
            lab(pb.revolve(b, sk, "blank_and_bore"), "blank and bore")
            sk = pb.sketch(b, "DBoreFlatSketch", "XY", pd.off(0, 0, fd["a0"], spin=fd["psi_deg"] - 180.0))
            flat_sketch(pb, sk, fd)
            lab(pb.pad(b, sk, fd["a1"] - fd["a0"], "torque_feature_D_bore_flat"), "torque feature D bore flat")
            # XZ sketch normal is -Y (local): offset hub_r + 1 puts it at y = -(hub_r + 1); the pocket runs +Y (w2, psi 90) through the hub
            if has_xpin(p, s):
                sk = pb.sketch(b, "CrossPinSketch", "XZ", pd.off(0, 0, hub_r + 1.0))
                pb.circle(sk, 0.0, pin_a, pin_d, "xpin")
                lab(pb.pocket(b, sk, 2 * hub_r + 2.0, "cross_pin_hole"), "cross pin hole")
            lab(pb.tool(b, tool, "teeth"), "teeth")        # Boolean reads the tool shape in Body coordinates (pinion-local frame), identity Placement
            add_production(pb, b, ctx["prod"], fd["seam_psi_deg"], ("q", "a"))
            print(f"C2 {part}/{iid}: Body volume {b.Shape.Volume:.3f} (ref {pb.refs[iid].Volume:.3f}), {time.time() - t_start:.1f} s", flush=True)
        pb.save()
    gear = GEAR_PARTS[s]
    teeth_r = 26.0
    insts = {}
    for iid, a in ids:
        _, (u, w1, w2) = pinion_placement(p, s, a)
        insts[iid] = {"set": s, "azimuth_deg": a, "axis_point": [0.0, 0.0, g(p, f"te_bevel.apex_z_{s}")], "axis_dir": list(u),
                      "w1": list(w1), "w2": list(w2),
                      "cross_pin_axis": {"point": [pin_a * u[0], pin_a * u[1], g(p, f"te_bevel.apex_z_{s}")], "dir": list(w2)} if has_xpin(p, s) else None,
                      "meshes_with": [gear],
                      "spin_axis": [[0.0, 0.0, g(p, f"te_bevel.apex_z_{s}")], list(u)],   # spin about its own radial axis (amendment P4a)
                      "teeth": [{"name": "heel", "r": teeth_r, "axis": [[0.0, 0.0, g(p, f"te_bevel.apex_z_{s}")], list(u)], "band": [145.0, 165.0]}]}
    rec = {"part": part, "module": f"build_parts/pd_{part}.py", "make": "print", "material": MATERIAL, "rotates": True, "print_round": False,
           "features": feat_list,
           "teeth": [{"name": "heel", "r": teeth_r, "axis": [[0.0, 0.0, g(p, f"te_bevel.apex_z_{s}")], list(insts[ids[0][0]]["axis_dir"])], "band": [145.0, 165.0],
                      "per_instance": True}],
           "record": {"set": s, "z": g(p, "te_pinion.z"), "seam_psi_deg": flat_dims(p, s)["seam_psi_deg"], "profile_qa": [list(x) for x in prof], "profile_info": info,
                      "cross_pin": None if not has_xpin(p, s) else {"d": pin_d, "a": pin_a, "psi_deg": g(p, "te_pinion.cross_pin_psi"), "dir": g(p, "te_pinion.cross_pin_dir"),
                                    "role": "axial location", "route": g(p, "te_pinion.cross_pin_route"),
                                    "make": "bench-drilled through pinion hub and stub together at subassembly, before the stub goes into the box: drill press, D flat down on parallels, toes flush, printed Ø3 hub hole as the guide (agreed with lane B1, 12.6.5)"},
                      "d_bore": dict(flat_dims(p, s), note="flat normal +z_F on all six (lane B1 stub clocking): psi 0 drill, psi 180 iris; perpendicular to the cross pin (w2, t)"),
                      "lead_ins": ctx["prod_info"], "production": "12.6.5 additive on the 12.6.4 FCStd: bore lead-in chamfer, D flat lead-in" if ctx["additive"] else "12.6.5 full build",
                      "print_orientation": "axis vertical, hub face on the bed (LR2 F11)"},
           "instance_extra": insts}
    out = write_record(part, [i for i, _ in ids], rec)
    return out


def new_doc(ctx):
    import FreeCAD as App
    ctx["pb"].doc = App.newDocument(ctx["pb"].part)
    return ctx["pb"].doc


def main():
    ctx = prepare_gear("drill")
    pb = ctx["pb"]
    done = False
    if pb.path.is_file() and not pd.REBUILD:
        try:                       # production tree already saved? feature names only (no booleans), then the full check below
            for iid in ctx["feats_prod"]:
                common.preflight_check(pb.path, expected_features=ctx["feats_prod"][iid], body=iid)
            done = True
        except common.PreflightDivergence:
            done = False
        feats, refs = (ctx["feats_prod"], ctx["refs_prod"]) if done else (ctx["feats"], ctx["refs"])
        for iid, ref in refs.items():
            common.preflight_check(pb.path, expected_features=feats[iid], body=iid, expected_shape=ref, params_lookup=pd.params_now)
        if done:
            print(f"PREFLIGHT {pb.part}: production FCStd matches params, nothing to build", flush=True)
            return
        ctx["additive"] = True     # 12.6.4 FCStd matches its params: additive edit (LLM-PLM 5.2.1), no rebuild of the teeth
        open_doc(ctx)
    else:
        new_doc(ctx)
    make_gear(ctx)


if __name__ in ("pd_te_drill_flange", "__main__"):
    pd.run(main)
