"""Step 8.5 star members (work order 1.2 rows 1, 2; merge M-9): 30-6060 member C 559.96 square-cut through the drill axis, members A and B
377.68 long point with a 30 deg mitre against C's side faces. Replaces the retired Step 6 frame.py / frame_profiles.py rails (work order 1.5);
also rewrites results/frame_profiles.json from frame.members (T-018).
Jig frame z_S: member bottom z 21.05 (on the 2 floor pads over the 19.05 plywood), top at datum A 81.05.
Run:  freecadcmd build_parts/step8_build.py star   (or the whole 8.5 set)."""
import json
import math
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402
import step8lib as L  # noqa: E402

PRINT_PLACEMENT = {}          # cut stock, not printed
MATERIAL = {"star_member_c": "aluminium", "star_member_ab": "aluminium"}


def member_axis(theta):
    a = math.radians(theta)
    return (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))


def placed_profile(length, p, origin, u, t):
    """Extrusion of the measured section along local Z; local X -> t, local Y -> world Z, local Z -> u."""
    import FreeCAD as App
    sh = common.build_profile(length, p)
    X = App.Vector(t[0], t[1], 0)
    Y = App.Vector(0, 0, 1)
    Z = App.Vector(u[0], u[1], 0)
    m = App.Matrix(X.x, Y.x, Z.x, origin.x, X.y, Y.y, Z.y, origin.y, X.z, Y.z, Z.z, origin.z, 0, 0, 0, 1)
    return _apply(sh, m)


def _apply(sh, m):
    s = sh.copy()
    s.transformShape(m, True)              # copy: geometry moved, no shape location
    return s


def build(p=None):
    p = p or L.params()
    g = lambda k: L.G(p, k)
    D = g("jig.datum_a_above_floor")
    h = g("profile.height")
    zc = D - h / 2.0
    cut = {m["id"]: m["cut_mm"] for m in g("frame.members")}
    back = g("base.node_member_back")
    r_end = g("base.member_end_r")
    w2 = g("profile.width") / 2.0
    # C: along column c's radial (theta 270), from y = +node_member_back to y = -member_end_r
    uC, tC = member_axis(270.0)
    c_len = cut["C"]
    assert abs((back + r_end) - c_len) < 0.05, (back, r_end, c_len)
    C = placed_profile(c_len, p, L.V(0, back, zc), uC, tC)
    out = {"star_member_c": [("star_member_c", L.one_solid(C))]}
    ab = []
    for name, theta, sx in (("star_member_a", 150.0, -1.0), ("star_member_b", 30.0, 1.0)):
        u, t = member_axis(theta)
        s0 = w2 / math.tan(math.radians(60.0))          # long point s on the outer edge: 30 / tan 60 = 17.32
        a_len = cut["A/B"]
        assert abs((r_end - s0) - a_len) < 0.05, (r_end, s0, a_len)
        raw = placed_profile(a_len, p, L.V(u[0] * s0, u[1] * s0, zc), u, t)
        if sx < 0:
            tool = L.box(-w2, 60.0, -200.0, 300.0, 0.0, 120.0)
        else:
            tool = L.box(-60.0, w2, -200.0, 300.0, 0.0, 120.0)
        mit = raw.cut(tool).removeSplitter()
        ab.append((name, L.one_solid(mit)))
    out["star_member_ab"] = ab
    return out


def write_frame_profiles(p):
    """results/frame_profiles.json from frame.members (T-018 rebuild): unmitred section bbox and area per member; same contract as Step 6."""
    import FreeCAD as App
    t0 = time.time()
    res_m = []
    for m in L.G(p, "frame.members"):
        sh = common.build_profile(m["cut_mm"], p)
        bb = sh.BoundBox
        for i in range(m["qty"]):
            res_m.append({"name": f"{m['id']}_{i + 1}", "cut_mm": m["cut_mm"], "length_mm": bb.ZLength,
                          "bbox_mm": [round(bb.XLength, 4), round(bb.YLength, 4), round(bb.ZLength, 4)],
                          "volume_mm3": sh.Volume, "valid": sh.isValid(), "solids": len(sh.Solids), "area_mm2": sh.Volume / m["cut_mm"],
                          "built_by": "build_parts/star.py (Step 8.5; mitre on A/B applied in output/step8/star_member_ab.step)"})
    res = {"sentinel": "FRAME_PROFILES_OK", "run_started_epoch": t0, "members": res_m,
           "freecad_version": ".".join(App.Version()[:3]), "area_model_analytic_mm2": common.profile_area_model(p)}
    (common.RESULTS_DIR / "frame_profiles.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print("FRAME_PROFILES_OK", len(res_m), "members", flush=True)


def export(p=None):
    p = p or L.params()
    parts = build(p)
    meta = {"module": "build_parts/star.py", "make": "cut 8020 30-6060", "material": "aluminium",
            "features": ["measured 30-6060 section (common.build_profile)", "C square cut 559.96", "A/B 30 deg mitre, long point 377.68"]}
    for pid, inst in parts.items():
        L.export_part(pid, inst, dict(meta, part_material=MATERIAL[pid]))
    if not os.environ.get("STEP8_OUT_DEV"):
        write_frame_profiles(p)


if __name__ in ("__main__", "star"):
    export()
