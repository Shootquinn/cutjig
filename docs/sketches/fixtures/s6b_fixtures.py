"""1.5 (c) fix pass (research/sean/cr_scratch/step1.5_engineer_redfirst_fixes.md; Software Engineer redfirst check FIX 1):
one B per S6 check branch that had none (tags a to w of the Software Engineer's branch-deletion script p5/scripts/mkdel.py;
tag g, record pair absent, is S6-6-B4). Each B plants one defect on the faithful S6 drawing (s6_fixtures.s6_ctx) or edits
the spec / records and draws faithfully; each is shown red by deleting its branch in a scratch copy."""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SK = HERE.parent
for p in (str(SK), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import sketch_common as sc  # noqa: E402
from matplotlib.patches import Circle  # noqa: E402
import s6_fixtures as s6  # noqa: E402
from s6_fixtures import FULL, MAIN, PLAN, _link, _shift_art, _zs, s6_ctx, spec_fixes  # noqa: E402,F401


def _row(sp, fid):
    return next(r for r in sp["features"] if r["id"] == fid)


def _plus(arts):
    return [a for a in arts if sum(v[0] for v in sc.artist_polys(a)[0]) / len(sc.artist_polys(a)[0]) > 0]


# ---------------------------------------------------------------- S6-1 (tags a to d)

def s6_1_b4():
    """S6-1 B (a): the +u pilot-lip piece of the drill flange not drawn (no flange piece below the cap aft face)."""
    def m(fig, ax, P, spec, stack, pid):
        zf = _zs(P, stack, pid, "tip + drill.cap_top_above_tip")
        for a in _plus(sc.tagged(ax[MAIN])["drill_flange"]):
            if sc.extent_z(sc.artist_polys(a))[0] < zf - sc.TOL_Z:
                a.remove()
    return s6_ctx(mutate=m)


def s6_1_b5():
    """S6-1 B (b): the +u flange bolt (head and shank) drawn 0.5 outboard of drill.flange_bolt_pcd / 2."""
    return s6_ctx(mutate=lambda fig, ax, *a: _shift_art(_plus(sc.tagged(ax[MAIN])["flange_bolts"]), du=0.5))


def s6_1_b6():
    """S6-1 B (c): the +u flange bolt drawn 1 high (head off the flange top; thread end still in the cap wall)."""
    return s6_ctx(mutate=lambda fig, ax, *a: _shift_art(_plus(sc.tagged(ax[MAIN])["flange_bolts"]), dz=1.0))


def s6_1_b7():
    """S6-1 B (d): the +u shank drawn from the cap aft face (thread end not below it)."""
    def m(fig, ax, P, spec, stack, pid):
        zf = _zs(P, stack, pid, "tip + drill.cap_top_above_tip")
        for a in _plus(sc.tagged(ax[MAIN])["flange_bolts"]):
            y0, h = a.get_y(), a.get_height()
            if y0 < zf - sc.TOL_Z:
                a.set_y(zf)
                a.set_height(y0 + h - zf)
    return s6_ctx(mutate=m)


# ---------------------------------------------------------------- S6-2 (tags r, w)

def s6_2_b5():
    """S6-2 B (r): the +u drill-bevel tooth rim not drawn (no tooth face)."""
    def m(fig, ax, *a):
        for art in _plus(sc.tagged(ax[MAIN])["drill_bevel"]):
            if len(sc.artist_polys(art)[0]) == 4 and not sc._is_rect(sc.artist_polys(art)[0]):
                art.remove()
    return s6_ctx(mutate=m)


def s6_2_b6():
    """S6-2 B (w): drill bevel drawn teeth up (the tooth rim mirrored about the flange underside)."""
    def m(fig, ax, P, spec, stack, pid):
        zb = _zs(P, stack, pid, "tip + drill.cap_top_above_tip")
        for art in sc.tagged(ax[MAIN])["drill_bevel"]:
            xy = art.get_xy()
            if min(y for _, y in xy) < zb - 1:
                art.set_xy([(x, 2 * zb - y) for x, y in xy])
    return s6_ctx(mutate=m)


# ---------------------------------------------------------------- chain evaluator (tags e, f, h, i, o, q)

def s6_6_b5():
    """Evaluator B (e): stop-sleeve face 1 above park + overtravel (stack certifier gap 1.00)."""
    def mut(sp):
        r = _row(sp, "stop_sleeve_c")
        r["z_rule"]["z_min"] = f"({r['z_rule']['z_min']}) + 1"
    return s6_ctx(spec_mut=mut)


def s6_4_b6():
    """Evaluator B (f): strut hanger_90_30 top node 1 below the ring underside (spec ends; drawn as specified)."""
    def mut(sp):
        e = _row(sp, "hanger_90_30")["ends"]["top"]
        e[2] = f"({e[2]}) - 1"
    return s6_ctx(spec_mut=mut)


def s6_3_b4():
    """Evaluator B (h): no accepted S4 record (the S4 r2 copy withheld): S4 record certifiers certify nothing."""
    c = s6_ctx()
    c.records_mem = [(p, r) for p, r in c.records_mem if not p.name.startswith("s4_")]
    return c


def s6_5_b9():
    """Evaluator B (i): S3 record with S3-3 fail: every 'S3 record S3-3 segment' certifier certifies nothing."""
    def mut(name, rec):
        if name.startswith("s3_"):
            for ch in rec["checks"]:
                if ch.get("id") == "S3-3":
                    ch["result"] = "fail"
    return s6_ctx(records=mut)


def s6_5_b10():
    """Evaluator B (o): the stall_down back_cap|drill_flange face block and the neighbour faces of that pair removed."""
    def mut(sp):
        lk = _link(sp, "stall_down", "back_cap", "drill_flange")
        lk.pop("face", None)
        for a, b in (("back_cap", "drill_flange"), ("drill_flange", "back_cap")):
            for nb in _row(sp, a).get("neighbours") or []:
                if nb.get("id") == b:
                    nb.pop("face", None)
    return s6_ctx(spec_mut=mut)


def s6_3_b5():
    """Evaluator B (q): torque ring|ring_lobe_c certified by 'S3 ring|ring_lobe_c' (an S3 head with no record form)."""
    def mut(sp):
        _link(sp, "torque", "ring", "ring_lobe_c")["certifiers"] = ["S3 ring|ring_lobe_c"]
    return s6_ctx(spec_mut=mut)


# ---------------------------------------------------------------- ball seat (tag n)

def s6_5_b11():
    """Ball-seat B (n): race ball circles drawn 10 lower (centre inside the v_insert body under the V floor)."""
    return s6_ctx(mutate=lambda fig, ax, *a: _shift_art(sc.tagged(ax[MAIN])["race:balls"], dz=-10.0))


# ---------------------------------------------------------------- S6-6 premise (tag p)

def s6_6_b6():
    """S6-6 B (p): the box tie ring row removed from the spec (absent from the park stack)."""
    def mut(sp):
        sp["features"] = [r for r in sp["features"] if r["id"] != "top_tie_plate"]
    return s6_ctx(spec_mut=mut)


# ---------------------------------------------------------------- S6-7 (tags j, s)

def s6_7_b4():
    """S6-7 B (j): roller_a drawn at theta 100 in the plan inset (rollers 30 / 100 / 270: adjacent gap 70)."""
    def m(fig, ax, *a):
        for art in sc.tagged(ax[PLAN])["roller_a"]:
            if isinstance(art, Circle):
                r = math.hypot(*art.center)
                art.center = (r * math.cos(math.radians(100)), r * math.sin(math.radians(100)))
    return s6_ctx(mutate=m, spec_mut=spec_fixes)


def s6_7_b5():
    """S6-7 B (s): rollers a and b not drawn (one roller in the plan inset)."""
    return s6_ctx(skip=("roller_a", "roller_b"), spec_mut=spec_fixes)


# ---------------------------------------------------------------- S6-9 (tag k)

def s6_9_b6():
    """S6-9 B (k): iris flange cross pin drawn 20 off the rod axis (outside the D8 rod)."""
    return s6_ctx(mutate=lambda fig, ax, *a: _shift_art(sc.tagged(ax[MAIN])["iris_flange:pin"], du=20.0))


# ---------------------------------------------------------------- S6-10 (tag l)

def s6_10_b3():
    """S6-10 B (l): the hexapod removed from the stabilizer ring constraints (no DOF covered)."""
    def mut(sp):
        sp["s6_checks"]["S6-10"]["constraints"]["stabilizer_ring"] = []
    return s6_ctx(spec_mut=mut)


# ---------------------------------------------------------------- S6-11 (tags m1, m2)

def s6_11_b3():
    """S6-11 B (m1): strut hanger_90_30 top node 1 below the ring underside (spec ends)."""
    return s6_4_b6()


def s6_11_b4():
    """S6-11 B (m2): strut hanger_90_30 bottom node 1 above the node-block top (spec ends)."""
    def mut(sp):
        e = _row(sp, "hanger_90_30")["ends"]["bottom"]
        e[2] = f"({e[2]}) + 1"
    return s6_ctx(spec_mut=mut)
