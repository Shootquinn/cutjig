"""S6 checks S6-1 to S6-11 (contributor gameplan (sean) detail 1.5 table as rewritten at 1.5 (b), Design Note 37 A6:
the Designer's P1 set and the Systems Engineer's P1S set merged). Skeleton written at 1.5 (b) from the spec blocks
s6_checks and chains; the drawn readers, the chain evaluator (with the link kinds mesh, rolling, journal, interface and
the exclude list) and the record readers land at 1.5 (c) with the S6-x fixtures, each with its own Z and B (rule (h)).
Every check here fails closed: cause "absent" when the figure or a part it needs is not drawn (so the checks are red on
the drill-axis-only stub), cause "content" for a spec error. Heights z_A from check_stack unless stated.

Record reads (Design Note 37 A5, A7, B1): S6-5 reads the S3 record (the S3-3 local-segment verdict for the screw segment)
and the S4 record (short-core route); S6-3, S6-4, S6-7 read S1 / S2 / S3 record contacts named in the chains. The specs a
check reads are recorded on ctx.specs_read only when it reads them (A7): s3_spec.yaml through checks_s3.loads for the
stall-down and lateral forces (s6_race_fault, s6_pinion_forces, s6_W).
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import re  # noqa: E402
import math  # noqa: E402
import check_stack  # noqa: E402
import sketch_common as sc  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

SECTION_AXES = "section"          # Axes 1: top-end close-up (main Axes of the section_yz figure)
FULL_AXES = "section_full"        # Axes 2: whole drill (inset, view section_yz)
PLAN_AXES = "inset_plan"          # Axes 3: end view (inset, view plan_xy)
CHAIN_KINDS = ("face", "face_record", "thread", "one_body", "fastened", "declared", "mesh", "rolling", "journal", "interface")
CERT_HEADS = ("S1", "S2", "S3", "S4", "S6", "declared", "none")


class Absent(Exception):
    pass


class Content(Exception):
    pass


def _cfg(ctx, cid):
    c = (ctx.spec.get("s6_checks") or {}).get(cid)
    if not c:
        raise Content(f"spec s6_checks has no {cid} block")
    return c


def _fig_pose(ctx):
    pf = (ctx.spec.get("section_figure") or {}).get("pose", "capture_end")
    if not ctx.figs or pf not in ctx.figs:
        raise Absent(f"section figure (pose {pf}) not built")
    return pf


def _axes(ctx, aid):
    """The sub-context of Axes aid (TP-7)."""
    c = sc.axes_context(ctx, aid)
    if c is None:
        raise Content(f"spec declares no Axes {aid}")
    return c


def _ax(ctx, aid=SECTION_AXES):
    pose = _fig_pose(ctx)
    c = _axes(ctx, aid)
    if pose not in c.figs:
        raise Absent(f"Axes {aid} absent from figure {pose}")
    return c.figs[pose].axes[0], pose


def _pieces(ctx, fid, aid=SECTION_AXES):
    ax, _ = _ax(ctx, aid)
    p = sc.pieces(ax, fid)
    if not p:
        raise Absent(f"{fid} not drawn in Axes {aid}")
    return p


def _run(cid, fn, ctx):
    try:
        return fn(ctx)
    except Absent as e:
        return sc.result(cid, False, f"measured: none; {e}", cause="absent")
    except Content as e:
        return sc.result(cid, False, str(e), cause="content")


# ---------------------------------------------------------------- spec lints (no drawing)

def chain_spec_issues(spec):
    """Every chain link has a pair of two row ids or record ids, a kind in CHAIN_KINDS and at least one certifier whose head
    is in CERT_HEADS; a face link names a face {z} (own certifier S6) or a record certifier. A pair a chain names that is not
    a row of this spec must have a record certifier or be declared. 1.5 (c) fix pass: a link of kind declared carries no
    S1 to S6 certifier (Systems Engineer FIX 5); an S6 face link names face.upper, one of its pair, and in an open chain
    (chain_closure.open, written load-side first) the main-path upper is the load-side member pair[0] (Topologist
    TP1.5c-6)."""
    rows = {r["id"] for r in spec.get("features", [])}
    opened = set((spec.get("chain_closure") or {}).get("open") or [])
    out = []
    for ch, lst in (spec.get("chains") or {}).items():
        if not isinstance(lst, list):
            out.append(f"chain {ch}: spec error, not a list of links")
            continue
        for link in lst:
            pr = link.get("pair") or []
            if len(pr) != 2:
                out.append(f"chain {ch}: spec error, pair {pr!r}")
                continue
            k = link.get("kind")
            if k not in CHAIN_KINDS:
                out.append(f"chain {ch}: {pr[0]}|{pr[1]} spec error, kind {k!r}")
            heads = [str(q).split()[0].rstrip(":") for q in link.get("certifiers") or [] if str(q).split()]
            if not heads or any(h not in CERT_HEADS for h in heads):
                out.append(f"chain {ch}: {pr[0]}|{pr[1]} spec error, certifier heads {heads}")
            if "S6" in heads and any(p not in rows for p in pr):
                out.append(f"chain {ch}: {pr[0]}|{pr[1]} certified by S6 but not both rows are S6 rows")
            rec_heads = [h for h in heads if h in ("S1", "S2", "S3", "S4", "S6")]
            if k == "declared" and rec_heads:   # Systems Engineer 1.5 (c) FIX 5: a declared link passes whatever a record says
                out.append(f"chain {ch}: {pr[0]}|{pr[1]} spec error, kind declared with a {rec_heads[0]} certifier (declared links carry declared text only)")
            if k == "face" and "S6" in heads:   # Topologist 1.5 (c) TP1.5c-6: the face sense is read, not prose
                fb = link.get("face") if isinstance(link.get("face"), dict) else {}
                up = fb.get("upper")
                if up is None:
                    out.append(f"chain {ch}: {pr[0]}|{pr[1]} spec error, S6 face link without face.upper (load sense)")
                elif up not in pr:
                    out.append(f"chain {ch}: {pr[0]}|{pr[1]} spec error, face.upper {up} not in the pair")
                elif ch in opened and up != pr[0] and not link.get("branch"):
                    out.append(f"chain {ch}: {pr[0]}|{pr[1]} load sense, upper {up} is not the load-side member {pr[0]} (open chain written load-side first: F(lower on upper) . z > 0)")
    return out + chain_continuity_issues(spec)


def _members(links):
    return {p for l in links for p in l["pair"]}


def _seq_breaks(links):
    return [(links[i - 1]["pair"], links[i]["pair"]) for i in range(1, len(links))
            if not set(links[i - 1]["pair"]) & set(links[i]["pair"])]


def _path_ends(links):
    """Members met an odd number of times: the two ends of an open path (orientation-free)."""
    n = {}
    for l in links:
        for p in l["pair"]:
            n[p] = n.get(p, 0) + 1
    return sorted(p for p, c in n.items() if c % 2)


def chain_continuity_issues(spec):
    """Continuity lint (Systems Engineer 1.5 (b) FIX 1, P2 re-check FIX 1, 2, 7; orchestrator ruling A.4, P2f2).
    Main path = links with no branch, route or parallel. route = alternatives (one per configuration), parallel = members
    all present at once. (1) main links consecutive except at a break that a route bridges (one end in each link); (2)
    every route and every parallel is one connected path whose BOTH ends lie on its host (the main path, or main path plus
    its branch when the route is inside a branch); (3) a branch is connected, its joins member is on the main path and is
    an end of the branch; closes_on (if given) appears in the branch and lies on the main path or another branch; a branch
    of a closed chain carries closes_on or ends on an interface link (other developer's face); (4) a
    chain named in chain_closure.closed returns to its first member: first and last main links share a member, or a
    route joins them, or a branch joins one and closes_on the other."""
    out = []
    closed = set((spec.get("chain_closure") or {}).get("closed") or [])
    for ch, lst in (spec.get("chains") or {}).items():
        if not isinstance(lst, list):
            continue
        lst = [l for l in lst if len(l.get("pair") or []) == 2]
        main = [l for l in lst if not (l.get("branch") or l.get("route") or l.get("parallel"))]
        mm = _members(main)
        groups = {}
        for l in lst:
            if l.get("route"):
                groups.setdefault(("route", l["route"], l.get("branch")), []).append(l)
            elif l.get("parallel"):
                groups.setdefault(("parallel", l["parallel"], l.get("branch")), []).append(l)
            elif l.get("branch"):
                groups.setdefault(("branch", l["branch"], None), []).append(l)
        bmem = {k[1]: _members(g) for k, g in groups.items() if k[0] == "branch"}   # branch body: no route or parallel links
        routes = []
        for (kind, name, host_b), g in groups.items():
            br = _seq_breaks(g)
            if br:
                out.append(f"chain {ch}: continuity, {kind} {name} broken between {br[0][0][0]}|{br[0][0][1]} and {br[0][1][0]}|{br[0][1][1]}")
            if kind in ("route", "parallel"):
                host = mm | (bmem.get(host_b, set()) if host_b else set())
                ends = _path_ends(g)
                off = [e for e in ends if e not in host]
                if len(ends) != 2 or off:
                    out.append(f"chain {ch}: continuity, {kind} {name} joins the {'branch ' + host_b if host_b else 'main path'} at "
                               f"{'one end only' if len(off) == 1 else 'neither end'} (ends {ends}; off the path: {off})")
                if kind == "route":
                    routes.append((name, ends))
            else:
                j = g[0].get("joins") or next((l.get("joins") for l in g if l.get("joins")), None)
                ends = _path_ends([l for l in g])
                if j is None or j not in mm:
                    out.append(f"chain {ch}: continuity, branch {name} joins {j!r}, not a main-path member")
                elif j not in ends:
                    out.append(f"chain {ch}: continuity, branch {name} joins at {j}, not an end of the branch (ends {ends})")
                co = next((l.get("closes_on") for l in g if l.get("closes_on")), None)
                if co is None and ch in closed and not any(l.get("kind") == "interface" for l in g):
                    far = [e for e in ends if e != j]
                    out.append(f"chain {ch}: continuity, branch {name} of a closed chain ends at {far[0] if far else '?'} with no closes_on and no interface link")
                if co is not None:
                    allb = bmem[name] | _members([l for l in lst if l.get("branch") == name])
                    others = set().union(*[v for k, v in bmem.items() if k != name]) if len(bmem) > 1 else set()
                    if co not in allb or co not in (mm | others):
                        out.append(f"chain {ch}: continuity, branch {name} closes_on {co}, not reached by the branch or not on the main path or another branch")
        for a, b in _seq_breaks(main):
            if not any((e[0] in a and e[1] in b) or (e[1] in a and e[0] in b) for _, e in routes if len(e) == 2):
                out.append(f"chain {ch}: continuity, main path broken between {a[0]}|{a[1]} and {b[0]}|{b[1]} (no route bridges it)")
        if ch in closed and main:
            f, z = set(main[0]["pair"]), set(main[-1]["pair"])
            ok = bool(f & z) or any((e[0] in f and e[1] in z) or (e[1] in f and e[0] in z) for _, e in routes if len(e) == 2)
            for (kind, name, _), g in groups.items():
                if kind == "branch":
                    j = next((l.get("joins") for l in g if l.get("joins")), None)
                    co = next((l.get("closes_on") for l in g if l.get("closes_on")), None)
                    if j and co and ((j in z and co in f) or (j in f and co in z)):
                        ok = True
            if not ok:
                out.append(f"chain {ch}: continuity, closed chain does not return to its first member ({main[0]['pair'][0]}): "
                           f"first link {main[0]['pair'][0]}|{main[0]['pair'][1]}, last link {main[-1]['pair'][0]}|{main[-1]['pair'][1]}")
    return out


# ---------------------------------------------------------------- drawn readers (1.5 (c))

C_STATES = ("C", "z-contact", "plan-contact")   # K7 pass states of a class C pair in a record (as checks_s3)
_RE_PAIR = None


def _zS(ctx, expr, pose=None):
    """An expression in z_A at the figure pose, returned in z_S (plot frame)."""
    pose = pose or (ctx.spec.get("section_figure") or {}).get("pose", "capture_end")
    names = ctx.stack["poses"][pose]["vars_z_A"]
    return check_stack.to_shop_floor(float(check_stack.eval_expr(str(expr), ctx.P, names)), ctx.P)


def _ev(ctx, expr, pose=None):
    pose = pose or (ctx.spec.get("section_figure") or {}).get("pose", "capture_end")
    return float(check_stack.eval_expr(str(expr), ctx.P, ctx.stack["poses"][pose]["vars_z_A"]))


def _rows(ctx):
    return {r["id"]: r for r in ctx.spec.get("features", [])}


def _maybe(ctx, fid, aid):
    try:
        ax, _ = _ax(ctx, aid)
    except (Absent, Content):
        return []
    return sc.pieces(ax, fid)


def _sub(ctx, fid, sub, aid=SECTION_AXES):
    ax, _ = _ax(ctx, aid)
    return sc.tagged(ax).get(f"{fid}:{sub}", [])


def _hedges(polys, z, side=None):
    """u spans of the horizontal edges of polys at z (within TOL_Z). side 'below' keeps edges whose piece lies above z
    (bottom edges), 'above' keeps edges whose piece lies below z (top edges)."""
    out = []
    for P in polys:
        zmid = sum(sc.extent_z([P])) / 2
        for i in range(len(P)):
            a, b = P[i], P[(i + 1) % len(P)]
            if abs(a[1] - b[1]) <= sc.TOL_Z and abs(a[1] - z) <= sc.TOL_Z:
                if side == "bottom" and zmid < z:
                    continue
                if side == "top" and zmid > z:
                    continue
                out.append((min(a[0], b[0]), max(a[0], b[0])))
    return out


def _overlap_u(sa, sb):
    return max([min(a1, b1) - max(a0, b0) for a0, a1 in sa for b0, b1 in sb] or [0.0])


def face_issue(PX, PY, z, x, y, upper=None):
    """A named axial face at z (z_S): one row has a bottom edge at z (its piece above) and the other a top edge at z (its
    piece below), overlapping in u by more than TOL_Z (a corner is no seat). With upper (Topologist 1.5 (c) TP1.5c-6,
    the load sense of the face) the named row must be the one above (its bottom edge at z) and the other below; without
    upper either row may be the upper one (S6-1 reads the joint geometry only)."""
    order = ((PX, PY, x, y), (PY, PX, y, x))
    if upper is not None:
        order = tuple(o for o in order if o[2] == upper)
        if not order:
            return f"face sense: upper {upper!r} is neither {x} nor {y}"
    for up, lo, nu, nl in order:
        su, sl = _hedges(up, z, "bottom"), _hedges(lo, z, "top")
        if su and sl:
            ov = _overlap_u(su, sl)
            if ov > sc.TOL_Z:
                return None
            return f"faces of {nu} and {nl} at z {z:.2f} overlap by {ov:.2f} in u (no more than {sc.TOL_Z}: a corner is no seat)"
    if upper is not None:
        other = y if upper == x else x
        return f"face sense: {upper} not above / {other} not below the face z {z:.2f} z_S (no bottom edge of {upper} over a top edge of {other})"
    return f"no pair of a bottom edge and a top edge of {x} and {y} at the face z {z:.2f} z_S"


def _touch(PX, PY):
    """Least distance between two drawn piece sets and whether they overlap (convex pieces; sketch_common.pair_measure)."""
    PX = [p for p in PX if len(p) >= 2]
    PY = [p for p in PY if len(p) >= 2]
    if not PX or not PY:
        return None, 0.0
    return sc.pair_measure(PX, PY)


def _in_poly(p, poly):
    x, y, inside = p[0], p[1], False
    n = len(poly)
    for i in range(n):
        (x0, y0), (x1, y1) = poly[i], poly[(i + 1) % n]
        if (y0 > y) != (y1 > y) and x < x0 + (y - y0) * (x1 - x0) / (y1 - y0):
            inside = not inside
    return inside


def _pt_poly_dist(p, poly):
    n = len(poly)
    return min(sc._pt_seg(p, poly[i], poly[(i + 1) % n]) for i in range(n))


def _contacts(c, polys, r, tol):
    """Boundary points of polys at distance r from c within tol: per edge, the closest point when it lies within tol of r
    (a run of arc chords near tangency each gives one)."""
    out = []
    for P in polys:
        for i in range(len(P)):
            a, b = P[i], P[(i + 1) % len(P)]
            dx, dy = b[0] - a[0], b[1] - a[1]
            L2 = dx * dx + dy * dy
            t = 0.0 if L2 <= 1e-18 else max(0.0, min(1.0, ((c[0] - a[0]) * dx + (c[1] - a[1]) * dy) / L2))
            q = (a[0] + t * dx, a[1] + t * dy)
            if abs(math.dist(q, c) - r) <= tol:
                out.append(q)
    return out


def ball_seat_issue(ctx, ball_row, seat_row, aid=SECTION_AXES):
    """Rolling link through a race ball (row with sub-artist balls): every drawn ball circle on the +u side sits on the seat
    row's drawn groove: the ball centre lies outside every seat piece and the least distance from the centre to a seat piece
    boundary equals the ball radius within TOL_C (tangent; penetration or a gap fails). The groove surfaces are the
    section-piece types section_poly (V) and section_arc (arc notch) (sketch_common.groove_section_polys).
    1.5 (c) Topologist TP1.5c-3 (contact sense): the contacts are the seat boundary points at distance r from the centre o
    (within TOL_C); every contact c has sign((c - o) . z) = the groove's seat side (sketch_common.groove_seat_side: V -1,
    arc open underside +1); a V seat has contacts with (c - o) . r of both signs (one on each flank)."""
    ax, _ = _ax(ctx, aid)
    balls = [a for a in sc.tagged(ax).get(f"{ball_row}:balls", []) if hasattr(a, "center")]
    if not balls:
        raise Absent(f"{ball_row}:balls not drawn")
    seat = sc.pieces(ax, seat_row)
    if not seat:
        raise Absent(f"{seat_row} not drawn in Axes {aid}")
    srow = _rows(ctx).get(seat_row) or {}
    try:
        side = sc.groove_seat_side(srow)
    except ValueError as e:
        return f"{seat_row}: spec error, {e}"
    out = []
    for b in balls:
        (cx, cz), r = b.center, b.radius
        if cx <= 0:
            continue
        near = [P for P in seat if min(abs(v[0] - cx) for v in P) < 3 * r + 30]
        if any(_in_poly((cx, cz), P) for P in near):
            out.append(f"ball of {ball_row} at u {cx:.2f} lies inside {seat_row}")
            continue
        d = min(_pt_poly_dist((cx, cz), P) for P in near) if near else None
        if d is None or abs(d - r) > sc.TOL_C:
            out.append(f"ball of {ball_row} (r {r:.2f}) to {seat_row}: least distance {d if d is None else round(d, 3)} "
                       f"({'penetrates the seat' if d is not None and d < r else 'clear of the seat'}; groove not drawn as its section piece)")
            continue
        if side is None:
            out.append(f"ball of {ball_row} to {seat_row}: seat row has no groove type (section_poly or section_arc), contact sense unread")
            continue
        cs_ = _contacts((cx, cz), near, r, sc.TOL_C)
        wrong = [q for q in cs_ if (q[1] - cz) * side <= 0]
        if wrong:
            out.append(f"ball of {ball_row} to {seat_row}: contact at z {wrong[0][1] - cz:+.2f} from the centre, seat side {'+' if side > 0 else '-'}")
        if srow.get("section_poly"):
            flanks = {1 if q[0] - cx > sc.TOL_Z else -1 if q[0] - cx < -sc.TOL_Z else 0 for q in cs_} - {0}
            if len(flanks) < 2:
                out.append(f"ball of {ball_row} to {seat_row}: V seat contacts on {len(flanks)} flank(s)")
    return "; ".join(out) or None


# ---------------------------------------------------------------- records (S6-3 to S6-7: the cross-record certifiers)

def _records(ctx):
    """{sketch: (path, record, stale diffs)}: the latest accepted, unsuperseded record of each sketch in ctx.records_dir
    (check_sketch.stale_records), as checks_s3 at 1.3. A stale record certifies nothing."""
    if getattr(ctx, "_s6_recs", None) is not None:
        return ctx._s6_recs
    import check_sketch as cs
    docs = Path(getattr(ctx, "records_dir", None) or HERE)
    wip = Path(getattr(ctx, "wip_dir", None) or (docs / "wip"))
    out = {}
    mem = getattr(ctx, "records_mem", None)   # fixtures: [(path, record)] held in memory (no temporary directory)
    for p, rec in (mem if mem is not None else cs.stale_records(docs, wip)):
        acc = dict(ctx.P.accessed)
        d = cs.stale_diffs(ctx.P, [(p, rec)])
        ctx.P.accessed.clear()
        ctx.P.accessed.update(acc)
        out[rec.get("sketch", Path(p).name.split("_")[0]).upper()] = (Path(p), rec, d)
    try:
        ctx._s6_recs = out
    except AttributeError:
        pass
    return out


def _k7_tests(rec):
    k7 = next((c for c in rec.get("checks", []) if c.get("id") == "K7"), None) or {}
    f = k7.get("test_fields") or sc.K7_TEST_FIELDS
    return [dict(zip(f, t)) for t in (k7.get("tests") or [])]


def _rec_pair(rec, x, y):
    """(found, ok, states) for x|y in the record's K7 tests at any single pose (not the swept entries)."""
    st = [t["state"] for t in _k7_tests(rec) if not str(t.get("pose", "")).startswith("swept") and t.get("pair") in (f"{x}|{y}", f"{y}|{x}")]
    return bool(st), bool(st) and all(s in C_STATES for s in st), st


def _cert_pair(text):
    import re
    m = re.search(r"([a-z][a-z0-9_]*)\|([a-z][a-z0-9_]*)", text)
    if m:
        return m.group(1), m.group(2)
    m = re.search(r"([a-z][a-z0-9_]*) to ([a-z][a-z0-9_]*)", text)
    return (m.group(1), m.group(2)) if m else None


def record_cert(ctx, head, text):
    """(ok, why) for a record certifier 'S<n> record ...'. 'S3 record S3-3 segment ...' reads the S3-3 verdict (local
    segment, Design Note 37 B1) of the S3 record; a named pair x|y must also be C in the record's K7 when the record tests
    it. '(SYM)' certifies an a / b counterpart from the c pair named. Other forms read the pair's K7 state."""
    recs = _records(ctx)
    if head not in recs:
        return False, f"{head}: no accepted record"
    p, rec, diffs = recs[head]
    if not hasattr(ctx, "certifiers"):
        ctx.certifiers = {}
    ctx.certifiers[head.lower()] = p
    if diffs:
        return False, f"{head} {p.name} stale ({len(diffs)} key(s), e.g. {diffs[0].split(': ', 1)[-1]})"
    pr = _cert_pair(text) if "|" in text else None   # 'segment a to b' names a range of the S3-3 chain, not a pair
    if "S3-3 segment" in text:
        v = next((c for c in rec.get("checks", []) if c.get("id") == "S3-3"), None)
        if not v or v.get("result") != "pass":
            return False, f"{head} {p.name}: S3-3 {v.get('result') if v else 'absent'}"
        if pr:
            found, good, st = _rec_pair(rec, *pr)
            if found and not good:
                return False, f"{head} {p.name}: {pr[0]}|{pr[1]} states {sorted(set(st))}"
        return True, None
    if not pr:
        return False, f"{head}: certifier names no pair ({text!r})"
    found, good, st = _rec_pair(rec, *pr)
    if not found:
        return False, f"{head} {p.name}: pair {pr[0]}|{pr[1]} absent"
    if not good:
        return False, f"{head} {p.name}: {pr[0]}|{pr[1]} states {sorted(set(st))}"
    return True, None


# ---------------------------------------------------------------- the chain evaluator (S6-3 to S6-7, S6-9)

def _face_of(ctx, link, x, y):
    if isinstance(link.get("face"), dict) and link["face"].get("z"):
        return link["face"]["z"]
    rows = _rows(ctx)
    for a, b in ((x, y), (y, x)):
        for nb in rows.get(a, {}).get("neighbours") or []:
            if nb.get("id") == b and isinstance(nb.get("face"), dict) and nb["face"].get("z"):
                return nb["face"]["z"]
    return None


def _strut_issue(ctx, sid):
    """A hanger strut closed at both nodes: the drawn line in Axes section_full (or the plan strip in the inset when the
    strut is drawn in the inset only) runs from the top node (ends.top: ring underside) to the bottom node (ends.bottom:
    node-block top); each drawn end equals the spec end (u = plan y, z_S) within TOL_Z."""
    row = _rows(ctx).get(sid)
    if not row or not row.get("ends"):
        return f"{sid}: spec error, strut row without ends"
    pose = (ctx.spec.get("section_figure") or {}).get("pose", "capture_end")
    names = ctx.stack["poses"][pose]["vars_z_A"]
    ev = lambda e: float(check_stack.eval_expr(str(e), ctx.P, names))  # noqa: E731
    want = [(ev(row["ends"][k][1]), check_stack.to_shop_floor(ev(row["ends"][k][2]), ctx.P)) for k in ("top", "bottom")]
    if FULL_AXES not in (row.get("axes") or []):   # 1.5 (d) P6b (Topologist P6i-top R-ST): an omitted strut, its inset strip
        try:
            axp, _ = _ax(ctx, PLAN_AXES)
        except (Absent, Content):
            return f"{sid}: Axes inset_plan absent"
        want_p = ctx.stack["poses"][pose]["features"].get(sid, {}).get("plan_pieces") or []
        got_p = [q for a in sc.tagged(axp).get(sid, []) for q in sc.artist_polys(a) if len(q) >= 3]
        if want_p and got_p and all(any(sc.poly_match(g, list(w)) for g in got_p) for w in want_p):
            return None
        return f"{sid}: inset strip ({len(got_p)} piece(s)) differs from the spec plan_poly strip ({len(want_p)}) (omitted from section_full, R-ST)"
    try:
        ax, _ = _ax(ctx, FULL_AXES)
    except (Absent, Content):
        return f"{sid}: Axes section_full absent"
    lines = [sc.artist_polys(a)[0] for a in sc.tagged(ax).get(sid, []) if isinstance(a, Line2D)]
    if not lines:
        return f"{sid}: strut not drawn (section_full)"
    for ln in lines:
        e0, e1 = ln[0], ln[-1]
        ok = all(min(math.dist(e, w) for e in (e0, e1)) <= sc.TOL_Z for w in want)
        if ok:
            return None
    got = ", ".join(f"({ln[0][0]:.2f}, {ln[0][1]:.2f}) to ({ln[-1][0]:.2f}, {ln[-1][1]:.2f})" for ln in lines)
    return (f"{sid}: drawn {got} does not run from the top node ({want[0][0]:.2f}, {want[0][1]:.2f}) to the bottom node "
            f"({want[1][0]:.2f}, {want[1][1]:.2f}) (u, z_S)")


def _node_issue(ctx, sid):
    """A hanger strut's spec ends on its node faces: top end z on the ring underside (row ring z_min) under the ring or a
    lobe in plan (r <= ring.lobe_r_out); bottom end z on the node-block top (stabilizer ring top + hanger.node_block_height)
    over the stabilizer annulus (stabilizer.ring_id / 2 <= r <= stabilizer.ring_od / 2). The node blocks and clevises are
    not drawn (not_drawn, The Designer)."""
    row = _rows(ctx).get(sid)
    if not row or not row.get("ends"):
        return f"{sid}: spec error, strut row without ends"
    pose = (ctx.spec.get("section_figure") or {}).get("pose", "capture_end")
    feats = ctx.stack["poses"][pose]["features"]
    if "ring" not in feats or "stabilizer_ring" not in feats:
        return f"{sid}: ring or stabilizer_ring absent from the stack"
    P = ctx.P
    t = [_ev(ctx, v) for v in row["ends"]["top"]]
    b = [_ev(ctx, v) for v in row["ends"]["bottom"]]
    out = []
    zt, zb = check_stack.to_shop_floor(t[2], P), check_stack.to_shop_floor(b[2], P)
    if abs(zt - feats["ring"]["z_min"]) > sc.TOL_Z or math.hypot(t[0], t[1]) > P.get("ring.lobe_r_out") + sc.TOL_Z:
        out.append(f"{sid} top node ({math.hypot(t[0], t[1]):.2f}, {zt:.2f}) not on the ring underside {feats['ring']['z_min']:.2f}")
    nb = feats["stabilizer_ring"]["z_max"] + P.get("hanger.node_block_height")
    rb = math.hypot(b[0], b[1])
    if abs(zb - nb) > sc.TOL_Z or not (P.get("stabilizer.ring_id") / 2 - sc.TOL_Z <= rb <= P.get("stabilizer.ring_od") / 2 + sc.TOL_Z):
        out.append(f"{sid} bottom node ({rb:.2f}, {zb:.2f}) not on a node-block top {nb:.2f} over the stabilizer ring")
    return "; ".join(out) or None


def _s6_cert(ctx, link, text):
    """(ok, why) for an 'S6 x|y' certifier: the two rows drawn in one Axes (the inset when the text says '(inset)', else
    section, then section_full) and in contact there (least distance <= TOL_C or overlapping); a face link reads its named
    face; a rolling link through a ball row reads the ball seat."""
    x, y = link["pair"]
    kind = link.get("kind")
    if "stack park+overtravel" in text:
        return stack_stop_cert(ctx, x, y)
    if "stack park " in text:
        pr = _cert_pair(text) or (x, y)
        why = stack_pin_issue(ctx.spec, ctx.P, ctx.stack, pr[0], pr[1])
        return (why is None), (f"S6 stack park: {why}" if why else None)
    if link.get("all_of"):   # hexapod (Systems Engineer 1.5 (b) FIX 7): every strut closes at both nodes (node blocks not drawn)
        bad = [w for w in (_node_issue(ctx, s) for s in link["all_of"]) if w]
        return (not bad), ("S6 nodes: " + "; ".join(bad) if bad else None)
    pr = _cert_pair(text) or (x, y)
    aids = [PLAN_AXES] if "(inset)" in text else [SECTION_AXES, FULL_AXES]
    for aid in aids:
        PX, PY = _maybe(ctx, pr[0], aid), _maybe(ctx, pr[1], aid)
        if not PX or not PY:
            continue
        rows = _rows(ctx)
        if kind == "rolling" and any("balls" in (rows.get(f, {}).get("sub_artists") or []) for f in pr):
            br = next(f for f in pr if "balls" in (rows.get(f, {}).get("sub_artists") or []))
            other = pr[1] if br == pr[0] else pr[0]
            why = ball_seat_issue(ctx, br, other, aid)
            return (why is None), (f"S6 {aid}: {why}" if why else None)
        if kind == "face":
            fz = _face_of(ctx, link, x, y)
            if fz is None:
                return False, f"S6 face link names no face z ({x} -> {y})"
            up = (link.get("face") or {}).get("upper") if isinstance(link.get("face"), dict) else None
            why = face_issue(PX, PY, _zS(ctx, fz), pr[0], pr[1], upper=up)
            if why is None:
                why = support_sense_issue(ctx, link, aid)
            return (why is None), (f"S6 {aid} face: {why}" if why else None)
        d, area = _touch(PX, PY)
        if d is not None and (d <= sc.TOL_C or area > sc.TOL_AREA):
            return True, None
        return False, f"S6 {aid}: {pr[0]}|{pr[1]} {d:.2f} apart"
    return False, f"S6: {pr[0]}|{pr[1]} not both drawn in Axes {' or '.join(aids)}"


SUPPORT_SENSE_OFF = False   # 1.5 (h) r2 (Topologist TP1.5e-1): True is the pre-change code (SUPS-B1, B2 silent)


def _journals(ctx, shaft):
    """Rows that declare a journal neighbour entry on shaft (the shaft's supports)."""
    return [r for r, row in _rows(ctx).items() if any(nb.get("id") == shaft and nb.get("kind") == "journal" for nb in row.get("neighbours") or [])]


SUPSP_OFF = False   # P9b (Systems Engineer FIX SE1.5r2-1): True drops the lever-clause premise tests (SUPSP-B1, B2 by deletion)


def k_lever(um, uk, uj):
    """Systems Engineer r2 inputs 3a: the share of a shaft load F at u_m borne by support k of a rigid two-support shaft
    (supports at u_k, u_j): k_lever = (u_j - u_m) / (u_j - u_k). The bushing load is k_lever x F (support_sense_issue
    and RPT s6_pinion_forces call this one function)."""
    return (uj - um) / (uj - uk)


def support_sense_issue(ctx, link, aid):
    """1.5 (h) r2 (Topologist 1.5 (e) TP1.5e-1): a face link between a shaft and one of its two journal supports. The load F on
    the shaft acts at u_m (centre of the drawn load sub-artist, face.support.load); the supports' drawn centres are u_k
    (the named support) and u_j (face.support.other). The shaft bears on support k with k_lever * F, k_lever =
    (u_j - u_m) / (u_j - u_k) (statics of a two-support shaft). With s = sign(k_lever) * sign(F) (face.support.load_sense
    up +1, down -1), the face sense must read: s > 0, the support above the face (upper: support); s < 0, the shaft above.
    A face link on a shaft with two or more journal supports and no face.support is a spec error."""
    if SUPPORT_SENSE_OFF:
        return None
    x, y = link["pair"]
    face = link.get("face") if isinstance(link.get("face"), dict) else {}
    shaft = next((f for f in (x, y) if len(_journals(ctx, f)) >= 2), None)
    if shaft is None:
        return None
    sup = face.get("support")
    if not sup:
        return f"support sense: {x}|{y} face on shaft {shaft} with supports {_journals(ctx, shaft)} names no face.support (load, other, load_sense)"
    named = y if shaft == x else x
    if not SUPSP_OFF:   # P9b (Systems Engineer FIX SE1.5r2-1): premise of the lever clause (rigid stub, exactly two journals, other = the other one)
        js = _journals(ctx, shaft)
        if len(js) != 2:
            return f"support sense: spec error, shaft {shaft} has {len(js)} journal supports {js}; the lever clause needs exactly two (SUPSP premise)"
        if named not in js or sup.get("other") not in js or sup.get("other") == named:
            return (f"support sense: spec error, face.support.other {sup.get('other')!r} is not the journal of {shaft} other than {named} "
                    f"(journals {js}; SUPSP premise)")
    cu = lambda polys: (min(p[0] for q in polys for p in q) + max(p[0] for q in polys for p in q)) / 2  # noqa: E731
    ld = sup["load"].split(":")
    la = [a for a in _sub(ctx, ld[0], ld[1], aid) if isinstance(a, Line2D)] if len(ld) == 2 else []
    lp = [sc.artist_polys(a)[0] for a in la]
    lp = [q for q in lp if sum(v[0] for v in q) / len(q) > 0]
    PK, PJ = _maybe(ctx, named, aid), _maybe(ctx, sup["other"], aid)
    if not lp or not PK or not PJ:
        return f"support sense: load {sup['load']} or supports {named}, {sup['other']} not drawn in {aid}"
    um, uk, uj = cu(lp[:1]), cu(PK), cu(PJ)
    k = k_lever(um, uk, uj)
    sF = 1 if sup["load_sense"] == "up" else -1
    want_upper = named if k * sF > 0 else shaft
    if face.get("upper") != want_upper:
        return (f"support sense: {shaft} bears {'up' if k * sF > 0 else 'down'} on {named} (k_lever {k:+.3f}, load at u {um:.2f}, "
                f"{named} at {uk:.2f}, {sup['other']} at {uj:.2f}); upper must be {want_upper}, spec names {face.get('upper')}")
    return None


def stack_stop_cert(ctx, x, y):
    """S6-6 stack certifier (Systems Engineer 1.5 (b) FIX 6 (a)): at pose park shifted up by jackscrew.top_stop_overtravel,
    the top of the moving row x meets the underside of the fixed row y within TOL_Z, and they overlap in plan (round
    footprints on one screw axis)."""
    pk = ctx.stack["poses"].get("park", {}).get("features", {})
    fx, fy = pk.get(x), pk.get(y)
    if not fx or not fy:
        return False, f"S6 stack: {x if not fx else y} absent from the park stack"
    ot = ctx.P.get("jackscrew.top_stop_overtravel")
    gap = fy["z_min"] - (fx["z_max"] + ot)
    px, py = fx.get("place") or {}, fy.get("place") or {}
    plan = (px and py and abs(px.get("theta", 0) - py.get("theta", 0)) < 1e-6 and abs(px.get("r_c", 0) - py.get("r_c", 0)) < 1e-6)
    if abs(gap) > sc.TOL_Z or not plan:
        return False, f"S6 stack park+overtravel: {x} top + {ot:g} to {y} underside {gap:.2f}" + ("" if plan else " (not on one axis in plan)")
    return True, None


def _pin_cfg(spec):
    return ((spec.get("s6_checks") or {}).get("S6-14") or {}).get("pin") or {}


def _s_extent(rec, ang):
    """Extent of a plan_poly record along the member radial s at azimuth ang (deg): (s_min, s_max)."""
    c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    vals = [x * c + y * s for pc in rec.get("plan_pieces") or [] for x, y in pc]
    return (min(vals), max(vals)) if vals else None


def stack_pin_issue(spec, P, stack, x, y):
    """2.R R1s (Systems Engineer FIX 5): park-pin engagement read from the park stack (z_S, plan pieces), not the capture_end
    figure. lug|pin: the pin z band inside the lug z band, and the engaged depth (lug outer s less the pin tip s) at least
    the engagement key; pin|block: the pin z band inside the block z band, the pin through the block in s. None when it
    holds, else the cause."""
    c = _pin_cfg(spec)
    pk = stack["poses"].get(c.get("pose", "park"), {}).get("features", {})
    lug, pin, blk = c.get("lug", "park_pin_lug"), c.get("pin", "park_pin"), c.get("block", "park_pin_block")
    other = ({x, y} - {pin}).pop() if pin in (x, y) else None
    if other not in (lug, blk):
        return f"{x}|{y} is not a pin link (S6-14 pin: lug {lug}, pin {pin}, block {blk})"
    fp, fo = pk.get(pin), pk.get(other)
    if not fp or not fo:
        return f"{pin if not fp else other} absent from the park stack"
    if fp["z_min"] < fo["z_min"] - sc.TOL_Z or fp["z_max"] > fo["z_max"] + sc.TOL_Z:
        return (f"pin z band {fp['z_min']:.2f} to {fp['z_max']:.2f} z_S not inside the {other} band {fo['z_min']:.2f} to "
                f"{fo['z_max']:.2f} at park")
    ang = float(check_stack.eval_expr(str(c.get("angle", "jackscrew.angle[1]")), P, {}))
    sp_, so = _s_extent(fp, ang), _s_extent(fo, ang)
    if not sp_ or not so:
        return f"{pin if not sp_ else other} has no plan pieces at park"
    if other == lug:
        eng = so[1] - sp_[0]
        want = float(P.get(c.get("engagement", "park_pin.engagement")))
        if eng < want - sc.TOL_Z:
            return f"engagement {eng:.2f} (lug outer s {so[1]:.2f} less pin tip s {sp_[0]:.2f}) below {c.get('engagement', 'park_pin.engagement')} {want:g}"
    elif not (sp_[0] <= so[0] + sc.TOL_Z and sp_[1] >= so[1] - sc.TOL_Z):
        return f"pin s {sp_[0]:.2f} to {sp_[1]:.2f} not through the block s {so[0]:.2f} to {so[1]:.2f}"
    return None


def evaluate_chain(ctx, name, exclude=()):
    """Every link of chain `name` (main path, routes, parallels, branches) closed in at least one certifier: 'S6 ...' this
    figure, 'S<n> record ...' the latest accepted unstale record, 'declared ...' listed; a link of kind declared passes as
    declared and is listed. all_of names struts each closed at both nodes. An excluded pair (unordered) on any link fails.
    Returns (issues, listed, n_links)."""
    chains = ctx.spec.get("chains") or {}
    lst = chains.get(name)
    if not isinstance(lst, list):
        raise Content(f"spec has no chain {name}")
    issues, listed = [], []
    exc = {frozenset(p) for p in exclude}
    struts_done = set()
    for link in lst:
        pr = link.get("pair") or []
        if len(pr) != 2:
            continue
        x, y = pr
        if frozenset(pr) in exc:
            issues.append(f"chain {name}: excluded pair {x}|{y} on the path")
            continue
        ok, why, decl = False, [], link.get("kind") == "declared"
        for cert in link.get("certifiers") or []:
            w = str(cert).split()
            head = w[0].rstrip(":") if w else ""
            if head == "S6":
                good, wy = _s6_cert(ctx, link, str(cert))
            elif head in ("S1", "S2", "S3", "S4") and len(w) > 1 and w[1] == "record":
                good, wy = record_cert(ctx, head, str(cert))
            elif head == "declared":
                decl, good, wy = True, False, None
            else:
                good, wy = False, f"certifier {cert!r}"
            if good:
                ok = True
            elif wy:
                why.append(wy)
        if not ok and decl:
            ok = True
            listed.append(f"{name} {x}|{y} declared")
        elif ok and link.get("kind") in ("fastened", "face_record", "declared", "interface"):
            listed.append(f"{name} {x}|{y} {link.get('kind')}")
        for sid in link.get("all_of") or []:
            if sid in struts_done:
                continue
            struts_done.add(sid)
            si = _strut_issue(ctx, sid)
            if si:
                issues.append(f"chain {name}: all_of {si}")
        if not ok:
            issues.append(f"chain {name}: {x}|{y} not certified ({'; '.join(why) or 'no certifier'})")
    return issues, listed, len([l for l in lst if len(l.get("pair") or []) == 2])


CHAIN_NEED = {   # rows a chain check needs drawn before it reads (fail closed, cause absent, on the stub)
    "S6-3": [("pinion_c", SECTION_AXES), ("rail_c", PLAN_AXES)], "S6-4": [("support_box_c", SECTION_AXES), ("pinion_c", SECTION_AXES)],
    "S6-5": [("v_insert", SECTION_AXES), ("iris_pinion_c", SECTION_AXES)], "S6-6": [("nut_housing_c", FULL_AXES), ("guide_c", FULL_AXES)],
    "S6-7": [("roller_c", FULL_AXES), ("stabilizer_ring", FULL_AXES)], "S6-9": [("rod", SECTION_AXES), ("iris_flange", SECTION_AXES)],
    "S6-13": [("descent_stop_b", PLAN_AXES)], "S6-14": [("park_pin_lug", PLAN_AXES)]}


def _chain_check(cid, extra=None):
    def fn(ctx):
        c = _cfg(ctx, cid)
        _fig_pose(ctx)
        for fid, aid in CHAIN_NEED.get(cid, []):
            _pieces(ctx, fid, aid)
        lint = [i for i in chain_spec_issues(ctx.spec) if i.startswith(f"chain {c['chain']}:")]
        issues, listed, n = evaluate_chain(ctx, c["chain"], c.get("exclude") or ())
        issues = lint + issues
        if extra:
            issues += extra(ctx, c)
        return sc.result(cid, not issues, sc._summ(issues) if issues else
                         f"chain {c['chain']}: {n} link(s) closed; listed: {'; '.join(listed) or 'none'}",
                         measured=len(issues), threshold=0, n_issues=len(issues), listed=listed)
    return fn


def _centre_z(polys):
    return sum(sc.extent_z(polys)) / 2


def _plus_u(polys):
    return [P for P in polys if sum(v[0] for v in P) / len(P) > 0]


def _s6_4_extra(ctx, c):
    """S6-4: the drill pinion lies below the drill bevel (the bevel pushes the pinion down: mesh sense up on the bevel)."""
    pb, pp = _pieces(ctx, "drill_bevel"), _pieces(ctx, "pinion_c")
    return [] if _centre_z(pp) < _centre_z(_plus_u(pb) or pb) else [
        f"pinion_c centre {_centre_z(pp):.2f} not below drill_bevel centre {_centre_z(_plus_u(pb) or pb):.2f} (weight mesh sense)"]


def _s6_5_extra(ctx, c):
    """S6-5: the iris pinion lies above the iris bevel (it pushes the bevel down in the stall-down fault); the short-core
    route carries an S4 record certifier on every link (Design Note 37 A5)."""
    out = []
    pb, pp = _pieces(ctx, "iris_bevel"), _pieces(ctx, "iris_pinion_c")
    if not _centre_z(pp) > _centre_z(_plus_u(pb) or pb):
        out.append(f"iris_pinion_c centre {_centre_z(pp):.2f} not above iris_bevel centre {_centre_z(_plus_u(pb) or pb):.2f} (stall-down mesh sense)")
    for link in ctx.spec["chains"].get(c["chain"]) or []:
        if link.get("route") == "short_core" and link.get("kind") != "declared":
            if not any(str(q).split()[:2] == ["S4", "record"] for q in link.get("certifiers") or []):
                out.append(f"route short_core {link['pair'][0]}|{link['pair'][1]}: no S4 record certifier (Design Note 37 A5)")
    return out


def _roller_gaps(ctx):
    """Azimuths (deg) of the drawn roller circles in the plan inset (rows roller_a, roller_b, roller_c)."""
    out = []
    for fid in ("roller_a", "roller_b", "roller_c"):
        for P in _maybe(ctx, fid, PLAN_AXES):
            cx, cy = sum(v[0] for v in P) / len(P), sum(v[1] for v in P) / len(P)
            out.append(math.degrees(math.atan2(cy, cx)) % 360)
            break
    return sorted(out)


def _s6_7_extra(ctx, c):
    """S6-7: at least three rollers; every adjacent pair at least 90 deg apart and no gap of 180 deg or more (a gap that
    wide leaves one lateral direction free)."""
    th = _roller_gaps(ctx)
    if len(th) < 2:
        return [f"{len(th)} roller(s) drawn in the plan inset (needs 3)"]
    gaps = [(th[(i + 1) % len(th)] - th[i]) % 360 for i in range(len(th))]
    out = []
    if len(th) < 3 or max(gaps) >= 180:
        out.append(f"rollers at {', '.join(f'{t:.1f}' for t in th)} deg: largest gap {max(gaps):.1f} >= 180 (one lateral direction free)")
    if min(gaps) < 90:
        out.append(f"rollers at {', '.join(f'{t:.1f}' for t in th)} deg: adjacent gap {min(gaps):.1f} < 90")
    return out


def s6_1(ctx):
    """Flange-to-cap joint (Quinn 12.1 H8): flange underside on the cap aft face (face z = tip + drill.cap_top_above_tip,
    overlap in u above TOL_Z); pilot lip inner radius - drill.cap_od / 2 within the H7 band [0, 0.046]; two in-plane flange
    bolts at u = +- drill.flange_bolt_pcd / 2 (each within TOL_Z), heads on the flange top, thread below the cap aft face."""
    c = _cfg(ctx, "S6-1")
    fl, cap, bolts = _pieces(ctx, "drill_flange"), _pieces(ctx, "back_cap"), _pieces(ctx, "flange_bolts")
    P = ctx.P
    z_face = _zS(ctx, "tip + drill.cap_top_above_tip")
    z_top = _zS(ctx, "tip + drill.flange_top_above_tip")
    issues = []
    fi = face_issue(fl, cap, z_face, "drill_flange", "back_cap")
    if fi:
        issues.append(f"flange on the cap aft face: {fi}")
    lip = [Q for Q in fl if sc.extent_z([Q])[0] < z_face - sc.TOL_Z and sum(v[0] for v in Q) > 0]
    if not lip:
        issues.append("pilot lip: no flange piece below the cap aft face (+u side)")
    else:
        r_in = min(v[0] for Q in lip for v in Q)
        dev = r_in - P.get("drill.cap_od") / 2
        if not (-1e-6 <= dev <= 0.046 + 1e-6):
            issues.append(f"pilot lip inner radius {r_in:.3f} - cap OD / 2 {P.get('drill.cap_od') / 2:.3f} = {dev:.3f} outside the H7 band [0, 0.046]")
    half = P.get("drill.flange_bolt_pcd") / 2
    for s in (1, -1):
        mine = [Q for Q in bolts if abs(sum(v[0] for v in Q) / len(Q) - s * half) <= P.get("drill.flange_bolt_head_d") / 2 + sc.TOL_Z]
        if not mine:
            issues.append(f"flange bolt at u {s * half:+.2f}: not drawn")
            continue
        uc = [sum(sc.extent_x([Q])) / 2 for Q in mine]
        if any(abs(u - s * half) > sc.TOL_Z for u in uc):
            issues.append(f"flange bolt at u {s * half:+.2f}: drawn centre {uc[0]:.2f}")
        zlo, zhi = sc.extent_z(mine)
        if not _hedges(mine, z_top, "bottom"):
            issues.append(f"flange bolt at u {s * half:+.2f}: no head on the flange top {z_top:.2f}")
        if not zlo < z_face - sc.TOL_Z:
            issues.append(f"flange bolt at u {s * half:+.2f}: thread end {zlo:.2f} not below the cap aft face {z_face:.2f}")
    return sc.result("S6-1", not issues, sc._summ(issues) if issues else
                     f"flange on the cap aft face at {z_face:.2f} z_S; pilot lip in the H7 band; two in-plane bolts at u +-{half:.2f}",
                     measured=len(issues), threshold=0, n_issues=len(issues))


def _line_apex(pts):
    """(apex z at r 0, |dr / dz|) of the line through the first and last points of a drawn line (u, z)."""
    (r0, z0), (r1, z1) = pts[0], pts[-1]
    if abs(r1 - r0) <= 1e-9:
        return None, None
    z_at0 = z0 + (0 - r0) * (z1 - z0) / (r1 - r0)
    return z_at0, (abs((r1 - r0) / (z1 - z0)) if abs(z1 - z0) > 1e-12 else float("inf"))


def _pitch_line(ctx, fid):
    arts = [a for a in _sub(ctx, fid, "pitch") if isinstance(a, Line2D)]
    pl = [sc.artist_polys(a)[0] for a in arts]
    pl = [p for p in pl if sum(v[0] for v in p) / len(p) > 0]
    if not pl:
        raise Absent(f"{fid}:pitch (pitch line) not drawn on the +u side")
    return pl[0]


def _tooth_face(ctx, fid, body_z):
    """The two vertices of the drawn +u tooth-rim piece off the body plane body_z (the tooth corners), sorted by r. The
    tooth piece is the one whose off-plane corners include one at r = gear.toe_tip_r within TOL_Z (Topologist 1.5 (c)
    TP1.5c-2: chosen by its toe corner, so a ledge or rim rectangle drawn before or after it is never read)."""
    toe = abs(ctx.P.get("gear.toe_tip_r"))
    for Q in _plus_u(_pieces(ctx, fid)):
        off = [v for v in Q if abs(v[1] - body_z) > sc.TOL_Z]
        on = [v for v in Q if abs(v[1] - body_z) <= sc.TOL_Z]
        if len(off) == 2 and len(on) == 2 and any(abs(abs(v[0]) - toe) <= sc.TOL_Z for v in off):
            return sorted(off)
    return None


def s6_2(ctx):
    """Bevel geometry, both sets, from the drawn pitch lines (sub-artist pitch) and the drawn tooth corners: three apex
    estimates per set within 0.5 of check_against ((i) tip line through the drawn tooth corners, (ii) the gear pitch line,
    (iii) the pinion pitch line); tan(gear pitch angle) from (ii) = gear.tooth_count / pinion.tooth_count within 0.5
    percent; the drill bevel teeth face down (tooth corners below the flange plane), the iris bevel teeth up."""
    _cfg(ctx, "S6-2")
    P = ctx.P
    want_tan = P.get("gear.tooth_count") / P.get("pinion.tooth_count")
    rows = _rows(ctx)
    issues, got = [], []
    for gear, pin, body, sense in (("drill_bevel", "pinion_c", "tip + drill.cap_top_above_tip", "down"),
                                   ("iris_bevel", "iris_pinion_c", "tip + gear.iris_rim_top_above_tip", "up")):
        apex = _zS(ctx, rows[gear]["pitch"]["check_against"])
        zb = _zS(ctx, body)
        face = _tooth_face(ctx, gear, zb)
        if face is None:
            issues.append(f"{gear}: no tooth face (two corners off the body plane {zb:.2f}) on the +u piece")
        else:
            below = all(v[1] < zb for v in face)
            above = all(v[1] > zb for v in face)
            if (sense == "down" and not below) or (sense == "up" and not above):
                issues.append(f"{gear}: teeth not drawn {sense} (tooth corners at z {face[0][1]:.2f}, {face[1][1]:.2f} against the body plane {zb:.2f})")
            za, _ = _line_apex(face)
            if za is None or abs(za - apex) > 0.5:
                issues.append(f"{gear}: (i) tip-line apex {za if za is None else round(za, 3)} against {apex:.3f} (miss over 0.5)")
            else:
                got.append(f"{gear} (i) {za - apex:+.3f}")
        za, tn = _line_apex(_pitch_line(ctx, gear))
        if za is None or abs(za - apex) > 0.5:
            issues.append(f"{gear}: (ii) pitch-line apex {za if za is None else round(za, 3)} against {apex:.3f} (miss over 0.5)")
        else:
            got.append(f"{gear} (ii) {za - apex:+.3f}")
        if tn is None or abs(tn - want_tan) > 0.005 * want_tan:
            issues.append(f"{gear}: tan(pitch angle) {tn if tn is None else round(tn, 4)} against {want_tan:.4f} (over 0.5 percent)")
        zp, _ = _line_apex(_pitch_line(ctx, pin))
        if zp is None or abs(zp - apex) > 0.5:
            issues.append(f"{pin}: (iii) pinion pitch-line apex {zp if zp is None else round(zp, 3)} against {apex:.3f} (miss over 0.5)")
        else:
            got.append(f"{pin} (iii) {zp - apex:+.3f}")
    return sc.result("S6-2", not issues, sc._summ(issues) if issues else
                     f"apex estimates within 0.5 ({'; '.join(got)}); tan {want_tan:.3f}; drill teeth down, iris teeth up",
                     measured=len(issues), threshold=0, n_issues=len(issues))


def s6_6_extra(ctx, c):
    """S6-6 premise (rule (h), Designer 1.5 (b) FIX 3): at pose park + overtravel every moving row whose plan footprint
    reaches past the box-ring opening (r > frame_upper.tie_plate_r_in) clears the box-ring underside by at least the
    neighbour g_min (10, seed l.148); the stop pair is the designed first contact."""
    pk = ctx.stack["poses"].get("park", {}).get("features", {})
    rows = _rows(ctx)
    tie = pk.get("top_tie_plate")
    if not tie:
        return ["top_tie_plate absent from the park stack"]
    ot, g = ctx.P.get("jackscrew.top_stop_overtravel"), 10.0
    r_open = ctx.P.get("frame_upper.tie_plate_r_in")
    out = []
    for fid, f in pk.items():
        r = rows.get(fid, {})
        if not r.get("moves") or f.get("z_max") is None or fid.startswith("frame_upper"):
            continue
        pl = f.get("place") or {}
        if pl.get("footprint") == "radial":
            rmax = pl.get("r_out") or 0
        elif pl:
            rmax = (pl.get("r_c") or 0) + (pl.get("half_width") or 0)
        else:
            rmax = max(abs(v) for v in f.get("depth") or [0])
        if rmax <= r_open:
            continue
        gap = tie["z_min"] - (f["z_max"] + ot)
        if gap < g - sc.TOL_Z:
            out.append(f"premise: {fid} top at park + overtravel {f['z_max'] + ot:.2f} is {gap:.2f} under the box-ring underside {tie['z_min']:.2f} (needs {g:g})")
    return out


def guide_lateral(kt, E, I, a, L, F=100.0, R=274.0, phase=60.0, base="fixed", moment=0.0):
    """Ring translation at the carriages (lateral term) for F (N) at the ring height a on three steel columns of height L
    (fixed or pinned base), tops joined by a tie rigid in plan with a per-top rotational restraint kt (N mm/rad, both
    bending axes), carriages tangential at the column azimuths (phase + 120 k, radius R). Returns (lateral, rotation)
    for the ring; with moment (N mm) the ring rotation is the torque term basis. Form of the Systems Engineer P2
    re-check N3 FE (p2rs/s68.py); reproduces 0.222 fixed, 0.302 at 2.4e8, 0.613 at 1.066e7, 0.700 free, 0.263 at 5.12e8."""
    import numpy as np

    def beam(EI, l):
        return EI / l ** 3 * np.array([[12, 6 * l, -12, 6 * l], [6 * l, 4 * l * l, -6 * l, 2 * l * l],
                                      [-12, -6 * l, 12, -6 * l], [6 * l, 2 * l * l, -6 * l, 4 * l * l]])
    K = np.zeros((6, 6))
    K[0:4, 0:4] += beam(E * I, a)
    K[2:6, 2:6] += beam(E * I, L - a)
    K[5, 5] += kt
    f = [1, 2, 3, 4, 5] if base == "pinned" else [2, 3, 4, 5]
    K = K[np.ix_(f, f)]
    m = [f.index(2), f.index(4)]
    s = [i for i in range(len(f)) if i not in m]
    Kc = K[np.ix_(m, m)] - K[np.ix_(m, s)] @ np.linalg.solve(K[np.ix_(s, s)], K[np.ix_(s, m)])
    n, pen = 12, 1e12
    KK = np.zeros((n, n))
    for i in range(3):
        th = math.radians(phase + 120 * i)
        r, t = np.array([math.cos(th), math.sin(th)]), np.array([-math.sin(th), math.cos(th)])
        ia = 3 + 2 * i
        for d in range(2):
            ga = np.zeros(n)
            ga[ia + d] = 1
            gL = np.zeros(n)
            gL[9 + d] = 1
            gL[11] = -R * r[1] if d == 0 else R * r[0]
            G = np.vstack([ga, gL])
            KK += G.T @ Kc @ G
        g = np.zeros(n)
        g[ia:ia + 2] = t
        g[0:2] -= t
        g[2] -= R
        KK += pen * np.outer(g, g)
    fv = np.zeros(n)
    fv[0], fv[2] = F, moment
    x = np.linalg.solve(KK, fv)
    return math.hypot(x[0], x[1]), x[2]


def guide_numbers(ctx, c=None):
    """S6-8 quantities from the keys: lateral term at the park ring height (gated), torque term (reported), limit."""
    c = c or _cfg(ctx, "S6-8")
    P = ctx.P
    E, I = P.get("frame_upper.member_E"), P.get("frame_upper.member_I")
    a = _ev(ctx, "park_tip + ring.position_above_tip + ring.thickness / 2", "park")
    L = P.get("frame_upper.top_tie_z")
    kt = P.get("frame_upper.top_restraint_plate")
    base = c.get("base", "fixed")
    lat, _ = guide_lateral(kt, E, I, a, L, F=P.get("stabilizer.lateral_tip_load"), R=P.get("frame_upper.radius"), base=base)
    _, rot = guide_lateral(kt, E, I, a, L, F=0.0, R=P.get("frame_upper.radius"), base=base, moment=P.get("loads.torque_design") * 1000.0)
    tor = abs(rot) * P.get("jackscrew.pitch_radius")
    lim = min(P.get("guide.lateral_allowance"), P.get("ring.nut_float") - P.get("guide.e_align"))
    return {"lateral": lat, "torque": tor, "sum": lat + tor, "limit": lim, "kt": kt, "kt_min": P.get("frame_upper.top_restraint_min"),
            "a": a, "L": L, "E": E, "I": I, "base": base}


def s6_8(ctx):
    """Ring-guide displacement gate (Design Notes 31 floating-nut premise; Sean addendum after P2f2, Lateral term only):
    the lateral term at the park ring height (guide_lateral, from frame_upper.member_E / member_I, the column height to
    frame_upper.top_tie_z and the drawn top restraint frame_upper.top_restraint_plate) at most min(guide.lateral_allowance,
    ring.nut_float - guide.e_align); premise 2 (rule (h)): the drawn top restraint at least frame_upper.top_restraint_min;
    premise 1: the column base fixed (s6_checks.S6-8.base, default fixed). The rail and column rows must be drawn (inset).
    The torque term and the rule sum are reported."""
    c = _cfg(ctx, "S6-8")
    for fid in ("rail_c", "frame_upper_c", "carriage_c"):
        _pieces(ctx, fid, PLAN_AXES)
    g = guide_numbers(ctx, c)
    issues = []
    if g["base"] != "fixed":
        issues.append(f"premise 1: column base {g['base']} (moment-fixed base required)")
    if not g["kt"] >= g["kt_min"]:
        issues.append(f"premise 2: top restraint {g['kt']:.3g} N mm/rad below frame_upper.top_restraint_min {g['kt_min']:.3g}")
    if g["lateral"] > g["limit"] + 1e-9:
        issues.append(f"lateral term {g['lateral']:.3f} mm at park against {g['limit']:.2f} (top restraint {g['kt']:.3g}, E {g['E']:g}, I {g['I']:g}, base {g['base']})")
    return sc.result("S6-8", not issues, sc._summ(issues) if issues else
                     f"lateral term {g['lateral']:.3f} mm at park against {g['limit']:.2f} (top restraint {g['kt']:.3g} >= {g['kt_min']:.3g}); torque term {g['torque']:.3f}, sum {g['sum']:.3f} (reported)",
                     measured=round(g["lateral"], 4), threshold=g["limit"], n_issues=len(issues))


def s6_9_extra(ctx, c):
    """S6-9: drawn hex engagement (socket mouth tip + rod top - rod length + hex engagement, minus the drawn rod bottom) at
    least drill.hex_engagement; the D3 cross pin (iris_flange:pin) drawn inside the rod; callout_iris present (K9)."""
    out = []
    P = ctx.P
    rod = _pieces(ctx, "rod")
    mouth = _zS(ctx, "tip + drill.rod_top_above_tip - drill.rod_length + drill.hex_engagement")
    eng = mouth - sc.extent_z(rod)[0]
    if eng < P.get("drill.hex_engagement") - sc.TOL_Z:
        out.append(f"hex engagement {eng:.2f} below drill.hex_engagement {P.get('drill.hex_engagement'):g} (drawn rod bottom {sc.extent_z(rod)[0]:.2f})")
    pins = [a for a in _sub(ctx, "iris_flange", "pin") if hasattr(a, "center")]
    if not pins:
        out.append("iris_flange:pin (D3 cross pin) not drawn")
    else:
        rx = sc.extent_x(rod)
        if not any(rx[0] - sc.TOL_Z <= p.center[0] <= rx[1] + sc.TOL_Z for p in pins):
            out.append("iris_flange:pin not through the rod")
    try:
        ax, _ = _ax(ctx, FULL_AXES)
        has = any(getattr(t, "get_gid", lambda: None)() in ("callout_iris", "label:callout_iris") for t in ax.texts + list(ax.artists) + list(ax.patches))   # 1.5 (d) P6c: drawn as its leader
        has = has or bool(sc.tagged(ax).get("callout_iris"))
    except (Absent, Content):
        has = False
    if not has:
        out.append("callout_iris (iris and spider-to-inner-barrel joint: other developer) not drawn (K9)")
    return out


def s6_10(ctx):
    """Constraint tally (spec s6_checks.S6-10.constraints): per moving body, the DOF covered by the members not marked
    driven equal the six DOF less the driven DOF; a DOF covered by more than one member is a redundancy and must be named
    by a '(shared)' or '(weak)' tag on at least one of its entries (the stated stiffness split)."""
    c = _cfg(ctx, "S6-10")
    for fid, aid in (("ring", SECTION_AXES), ("nut_housing_c", FULL_AXES), ("carriage_c", PLAN_AXES), ("pinion_c", SECTION_AXES),
                     ("roller_c", FULL_AXES), ("race", SECTION_AXES)):   # the constraining members drawn (fail closed on the stub)
        _pieces(ctx, fid, aid)
    all6 = {"x", "y", "z", "rx", "ry", "rz"}
    issues, tally = [], []
    for body, members in (c.get("constraints") or {}).items():
        cover, driven, tags = {}, set(), {}
        for m in members:
            dofs = [str(d).split()[0] for d in m.get("dof") or []]
            tagged = {str(d).split()[0] for d in m.get("dof") or [] if "(shared)" in str(d) or "(weak)" in str(d)}
            if "driven" in str(m.get("note", "")):
                driven |= set(dofs)
                continue
            for d in dofs:
                cover.setdefault(d, []).append(m.get("member"))
                if d in tagged:
                    tags.setdefault(d, True)
        miss = all6 - driven - set(cover)
        if miss:
            issues.append(f"{body}: DOF {sorted(miss)} not covered (6 less driven {sorted(driven)})")
        for d, ms in sorted(cover.items()):
            if len(ms) > 1 and not tags.get(d):
                issues.append(f"{body}: {d} covered by {len(ms)} members ({'; '.join(ms)}) with no release or stiffness split named")
        tally.append(f"{body} {len(cover)} covered + {len(driven)} driven")
    return sc.result("S6-10", not issues, sc._summ(issues) if issues else "; ".join(tally),
                     measured=len(issues), threshold=0, n_issues=len(issues))


def s6_11(ctx):
    """Senses from the drawn pieces: drill pinion below the drill bevel; iris pinion above the iris bevel; race between
    the bevels; NEMA 23 below NEMA 17 on the motor plate (theta 90 set); stabilizer ring below the back cap and above the
    head (section_full); hanger nodes: every strut top on the ring underside and bottom on the node-block top (ends)."""
    _cfg(ctx, "S6-11")
    z = lambda fid, aid=SECTION_AXES: _centre_z(_plus_u(_pieces(ctx, fid, aid)) or _pieces(ctx, fid, aid))  # noqa: E731
    issues = []
    tests = [("pinion_c", "below", "drill_bevel", SECTION_AXES), ("iris_pinion_c", "above", "iris_bevel", SECTION_AXES),
             ("race", "above", "drill_bevel", SECTION_AXES), ("race", "below", "iris_bevel", SECTION_AXES),
             ("motor23_c", "below", "motor17_c", SECTION_AXES), ("stabilizer_ring", "below", "back_cap", FULL_AXES),
             ("stabilizer_ring", "above", "drill_head", FULL_AXES)]
    for a, rel, b, aid in tests:
        za, zb = z(a, aid), z(b, aid)
        if (rel == "below" and not za < zb) or (rel == "above" and not za > zb):
            issues.append(f"{a} (centre {za:.2f}) not {rel} {b} (centre {zb:.2f})")
    rows = _rows(ctx)
    pose = (ctx.spec.get("section_figure") or {}).get("pose", "capture_end")
    feats = ctx.stack["poses"][pose]["features"]
    for sid in [r for r in rows if rows[r].get("kind") == "strut"]:
        e = rows[sid]["ends"]
        zt = check_stack.to_shop_floor(_ev(ctx, e["top"][2]), ctx.P)
        zb_ = check_stack.to_shop_floor(_ev(ctx, e["bottom"][2]), ctx.P)
        if abs(zt - feats["ring"]["z_min"]) > sc.TOL_Z:
            issues.append(f"{sid}: top node {zt:.2f} not on the ring underside {feats['ring']['z_min']:.2f}")
        nb = feats["stabilizer_ring"]["z_max"] + ctx.P.get("hanger.node_block_height")
        if abs(zb_ - nb) > sc.TOL_Z:
            issues.append(f"{sid}: bottom node {zb_:.2f} not on the node-block top {nb:.2f}")
    return sc.result("S6-11", not issues, sc._summ(issues) if issues else
                     f"{len(tests)} drawn senses hold; hanger nodes on the ring underside and the node-block tops",
                     measured=len(issues), threshold=0, n_issues=len(issues))


def s6_12(ctx):
    """2.R R1 (Design Note 46 D9 B; Design Note 37 A12): the designed-hanger gate. Every strut row listed is drawn in the
    end view, carries no stand-in field (stand_in, stand_in_owner: the gate certifies the designed hanger, not a stand-in),
    and the struts-only stiffness, evaluated from its overlay expression on the live keys, is at least the minimum."""
    c = _cfg(ctx, "S6-12")
    P = ctx.P
    rows = _rows(ctx)
    issues = []
    for sid in c["struts"]:
        row = rows.get(sid)
        if row is None:
            issues.append(f"{sid}: no spec row")
            continue
        if row.get("stand_in") or row.get("stand_in_owner"):
            issues.append(f"{sid}: carries a stand-in field (the A12 gate certifies the designed hanger)")
        _pieces(ctx, sid, c.get("axes", PLAN_AXES))
    leaf = P.leaf(c["stiffness"])
    k = float(check_stack.eval_expr(leaf["expr"], P, {})) if leaf.get("expr") else float(P.get(c["stiffness"]))
    kmin = float(P.get(c["min"]))
    if k < kmin:   # 2.R R1s: the expr inputs named, so a B on struts and a B on joints read apart (sibling_lint)
        ins = []
        for key in dict.fromkeys(re.findall(r"[A-Za-z_]\w*\.[A-Za-z_]\w*", leaf.get("expr") or "")):
            try:
                ins.append(f"{key} {float(P.get(key)):g}")
            except Exception:  # noqa: BLE001
                pass
        issues.append(f"{c['stiffness']} {k:.2f} N/um below {c['min']} {kmin:g}" + (f" (from {', '.join(ins)})" if ins else ""))
    res = ""
    if c.get("residual"):   # 2.R R1s (Systems Engineer NOTE N1; Designer R1j): the series requirement on the rest of the chain, open
        rl = P.leaf(c["residual"])
        kr = float(check_stack.eval_expr(rl["expr"], P, {})) if rl.get("expr") else float(P.get(c["residual"]))
        res = f"; rest of chain needs {kr:.2f} N/um in series ({c['residual']}), open, owner {c.get('residual_owner', 'Quinn')}"
    return sc.result("S6-12", not issues, sc._summ(issues) + res if issues else
                     f"{len(c['struts'])} designed struts drawn; {c['stiffness']} {k:.2f} N/um against {c['min']} {kmin:g}{res}",
                     measured=round(k, 2), threshold=kmin, n_issues=len(issues))


def _bolt_points(P, foot):
    """2.R R1s (Systems Engineer FIX 1, 3; Design Note 47 addendum 3 (i)): the bolt points of one foot from its groups:
    x0 +- dx_i, y0 +- dy_j (dx, dy keys, scalars or lists), or x0 +- dx_i at each y_j (y key)."""
    pts = []
    for g in foot["groups"]:
        def lst(k):
            v = P.get(g[k])
            return [float(q) for q in (v if isinstance(v, list) else [v])]
        x0 = float(check_stack.eval_expr(str(g.get("x0", 0)), P, {}))
        xs = [x0 + s * d for d in lst("dx") for s in (1, -1)]
        if "y" in g:
            ys = lst("y")
        else:
            y0 = float(check_stack.eval_expr(str(g.get("y0", 0)), P, {}))
            ys = [y0 + s * d for d in lst("dy") for s in (1, -1)]
        pts += [(x, y) for x in xs for y in ys]
    return pts


def _bolt_tmax(F, pad, pts):
    """Corner-bound bolt tension (N) for a load F (N) at the plan point pad (mm) on the bolt points pts (mm), elastic about
    the bolt-point centroid, heel ignored: Mx = F |dy|, My = F |dx| (dx, dy pad to centroid); T_max = Mx y_max / sum(y^2) +
    My x_max / sum(x^2) (Systems Engineer 2.R R1s FIX 1 (b); Designer 2.R R0 1.2, R1d Correction 1). A sum of zero with a
    non-zero moment about that axis reads inf. Returns (T_max, Mx N m, My N m, centroid)."""
    n = len(pts)
    xc, yc = sum(p[0] for p in pts) / n, sum(p[1] for p in pts) / n
    dx, dy = pad[0] - xc, pad[1] - yc
    sx = sum((p[0] - xc) ** 2 for p in pts)
    sy = sum((p[1] - yc) ** 2 for p in pts)
    Mx, My = F * abs(dy), F * abs(dx)
    tx = (Mx * max(abs(p[1] - yc) for p in pts) / sy) if sy > 1e-9 else (float("inf") if Mx > 1e-9 else 0.0)
    ty = (My * max(abs(p[0] - xc) for p in pts) / sx) if sx > 1e-9 else (float("inf") if My > 1e-9 else 0.0)
    return tx + ty, Mx / 1000.0, My / 1000.0, (xc, yc)


def _n5(P):
    """One-pad bound load: n F_stall + W at the low end of thread_mu (the larger F_stall), from checks_s3.loads on s3_spec."""
    import importlib
    from sketch_loader import load_spec
    ld = importlib.import_module("checks_s3").loads(P, load_spec(HERE / "s3_spec.yaml"))
    return ld["n"] * ld["F_stall_max"] + ld["W"]


def s6_13_spec_issues(spec, P, c=None, n5=None):
    """S6-13 spec half (no drawing read): chain count against the pad count, chain lint (continuity, branch, joins,
    closure), the foot moment branch on every landing chain, and the bolt-group gate per foot (a, b, c) at the one-pad
    bound. Returns (issues, present, T_max worst, capacity, per-foot text)."""
    c = c or spec["s6_checks"]["S6-13"]
    chains = spec.get("chains") or {}
    npads = int(round(float(P.get(c["pads"]))))
    present = [n for n in c["chains"] if n in chains]
    issues = []
    if len(present) != npads:
        issues.append(f"{len(present)} landing chain(s) for {c['pads']} {npads} pads (missing: {', '.join(n for n in c['chains'] if n not in chains) or 'none'})")
    lint = chain_spec_issues(spec)
    for name in present:
        issues += [i for i in lint if i.startswith(f"chain {name}:")]
    feet = c["feet"]
    for k in feet:
        name = f"landing_{k}"
        if name in chains and not any(l.get("branch") and l.get("moment") for l in chains[name]):
            issues.append(f"chain {name}: no foot moment branch")
    cap = float(P.get(c["capacity"]))
    F = float(n5) if n5 is not None else _n5(P)
    rm = sum(float(P.get(k)) for k in c["pad_r"]) / len(c["pad_r"])
    th = P.get(c["pad_theta"])
    worst, txt = 0.0, []
    for k, foot in feet.items():
        pts = _bolt_points(P, foot)
        cnt = int(round(float(P.get(foot["count"]))))
        if len(pts) != cnt:
            issues.append(f"foot {k}: {len(pts)} bolt points against {foot['count']} {cnt}")
        a = math.radians(float(th[foot["pad"]]))
        tm, mx, my, cen = _bolt_tmax(F, (rm * math.cos(a), rm * math.sin(a)), pts)
        worst = max(worst, tm)
        txt.append(f"{k} {tm:.1f} N (Mx {mx:.2f}, My {my:.2f} N m, {len(pts)} bolts)")
        if tm > cap:
            issues.append(f"foot {k}: bolt T_max {tm:.1f} N over {len(pts)} bolts at the one-pad N5 {F:.2f} N (Mx {mx:.2f}, My {my:.2f} N m) above {c['capacity']} {cap:g} N")
    return issues, present, worst, cap, "; ".join(txt)


def s6_13(ctx):
    """2.R R1b (Design Note 47 addendum (a), (d)): one landing chain per pad, each certified from the ring to the base; the
    a / b chains carry the foot moment branch; the foot bolt group holds the one-pad moment bound within the slot-lip
    elastic capacity."""
    c = _cfg(ctx, "S6-13")
    _fig_pose(ctx)
    for fid, aid in CHAIN_NEED.get("S6-13", []):
        _pieces(ctx, fid, aid)
    issues, present, tm, cap, ftxt = s6_13_spec_issues(ctx.spec, ctx.P, c)
    listed_all, nl = [], 0
    for name in present:
        iss, listed, n = evaluate_chain(ctx, name, ())
        issues += iss
        listed_all += listed
        nl += n
    return sc.result("S6-13", not issues, sc._summ(issues) if issues else
                     f"{len(present)} landing chain(s), {nl} link(s) closed; foot bolt T_max {ftxt} against {cap:g} N",
                     measured=round(tm, 1), threshold=cap, n_issues=len(issues), listed=listed_all)

def s6_14_spec_issues(spec, P, stack=None):
    """2.R R1s S6-14 spec half (no drawing read; Systems Engineer FIX 4, 5, 6): both park-pin chains lint clean and closed,
    screws b and c in parallel in each, no certifier of the other load sense; the pin links at park (stack); the withdrawn
    tip outside the lug by the switch clearance and inside the block; the enable trip (lug outer s from the park stack +
    park_pin.switch_withdrawn_clear) outside the lug band, window 0."""
    c = spec["s6_checks"]["S6-14"]
    chains = spec.get("chains") or {}
    issues = []
    lint = chain_spec_issues(spec)
    forbid = c.get("sense_forbid") or {}
    for name, sense in c["chains"].items():
        if name not in chains:
            issues.append(f"no chain {name}")
            continue
        issues += [i for i in lint if i.startswith(f"chain {name}:")]
        par = {l.get("parallel") for l in chains[name] if l.get("parallel")}
        for q in c.get("parallels") or []:
            if q not in par:
                issues.append(f"chain {name}: parallel {q} missing (the screw {q[-1]} share returns through no link)")
        for l in chains[name]:
            for cert in l.get("certifiers") or []:
                bad = [f for f in forbid.get(sense, []) if f in str(cert)]
                if bad:
                    issues.append(f"chain {name}: sense, {l['pair'][0]}|{l['pair'][1]} certifier {cert!r} is a {'lifting' if sense == 'down' else 'stall-down'} certifier in the {sense} chain")
    pc = c["pin"]
    stack = stack or check_stack.evaluate_spec(P, spec)
    for x, y in ((pc["lug"], pc["pin"]), (pc["pin"], pc["block"])):
        why = stack_pin_issue(spec, P, stack, x, y)
        if why:
            issues.append(f"pin at park: {why}")
    s_out, s_bin, s_bout = float(P.get("park_pin.lug_s_out")), float(P.get("park_pin.block_s_in")), float(P.get("park_pin.block_s_out"))
    tip_in = s_out - float(P.get(pc["engagement"]))
    tip_w = tip_in + float(P.get(pc["stroke"]))
    clear = float(P.get(pc["clear"]))
    if tip_w - s_out < clear - sc.TOL_Z:
        issues.append(f"withdrawn tip s {tip_w:g} only {tip_w - s_out:g} outside the lug (s {s_out:g}), want {pc['clear']} {clear:g}")
    if tip_w > s_bout or tip_w < s_bin:
        issues.append(f"withdrawn tip s {tip_w:g} outside the block s {s_bin:g} to {s_bout:g}")
    # enable trip against the lug band (2.R redraw, orchestrator A.4 on Software Engineer R1s re-sign NEW 1): the trip s is
    # the lug outer s read from the park stack (the lug as drawn) plus park_pin.switch_withdrawn_clear; the window is the
    # tip travel inside the lug band [lug s_min, lug s_max] at which the enable is closed. A retired switch_engagement
    # leaf, when present, is read as a trip inside the lug by its value (R1s FIX 6).
    ang = float(check_stack.eval_expr(str(pc.get("angle", "jackscrew.angle[1]")), P, {}))
    flug = stack["poses"].get(pc.get("pose", "park"), {}).get("features", {}).get(pc["lug"])
    band = _s_extent(flug, ang) if flug else None
    if band is None:
        issues.append(f"enable trip: {pc['lug']} has no plan pieces at park (no lug band to read the trip against)")
        return issues, f"withdrawn tip {tip_w - s_out:g} outside the lug, {tip_w - s_bin:g} into the block; no lug band"
    if P.has("park_pin.switch_engagement"):
        trip = band[1] - float(P.get("park_pin.switch_engagement"))
        window = max(0.0, min(band[1], tip_w) - max(band[0], trip))
        if window > 0:
            issues.append(f"enable window {window:g} mm: the lift is enabled with the pin tip inside the lug band (park_pin.switch_engagement trip; latched-out enable wants 0, Design Note 47 addendum 2 (g))")
    else:
        trip = band[1] + clear
        window = max(0.0, min(band[1], tip_w) - max(band[0], trip))
        if window > 0:
            issues.append(f"enable trip s {trip:.2f} (lug outer s {band[1]:.2f} + {pc['clear']} {clear:g}) inside the lug band s {band[0]:.2f} to {band[1]:.2f}: enable window {window:.2f} with the tip in the lug (latched-out enable wants 0, Design Note 47 addendum 2 (g))")
    return issues, (f"withdrawn tip {tip_w - s_out:g} outside the lug, {tip_w - s_bin:g} into the block; enable trip s {trip:.2f} "
                    f"against the lug band s {band[0]:.2f} to {band[1]:.2f}, window {window:g}")


def s6_14(ctx):
    """2.R R1s (Design Note 46 D6 C; Design Note 47 addendum 2 (g); Systems Engineer FIX 4, 5, 6): park-pin chains by load
    sense, each closed in its certifiers (the pin links read at park from the stack), plus the spec half."""
    c = _cfg(ctx, "S6-14")
    _fig_pose(ctx)
    for fid, aid in CHAIN_NEED.get("S6-14", []):
        _pieces(ctx, fid, aid)
    issues, txt = s6_14_spec_issues(ctx.spec, ctx.P, ctx.stack)
    listed_all, nl = [], 0
    for name in c["chains"]:
        if name in (ctx.spec.get("chains") or {}):
            iss, listed, n = evaluate_chain(ctx, name, ())
            issues += iss
            listed_all += listed
            nl += n
    return sc.result("S6-14", not issues, sc._summ(issues) if issues else f"{len(c['chains'])} park-pin chains, {nl} link(s) closed; {txt}",
                     measured=len(issues), threshold=0, n_issues=len(issues), listed=listed_all)


def _seg_dist(p, a, b):
    vx, vy = b[0] - a[0], b[1] - a[1]
    L2 = vx * vx + vy * vy
    t_ = 0.0 if L2 <= 0 else max(0.0, min(1.0, ((p[0] - a[0]) * vx + (p[1] - a[1]) * vy) / L2))
    return math.hypot(p[0] - a[0] - t_ * vx, p[1] - a[1] - t_ * vy)


def _segs_cross(a, b, c_, d):
    def o(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    return (o(a, b, c_) * o(a, b, d) < 0) and (o(c_, d, a) * o(c_, d, b) < 0)


def s6_15_spec_issues(spec, P, stack=None):
    """2.R R1s (Loftsman FIX LF2R-2; Design Note 47 addendum 3 (l)): least plan distance from each carrier plan_poly outline
    to each strut axis (the strut row's strip from-to) less strut_d / 2, against g_min. Returns (issues, least, pair)."""
    c = spec["s6_checks"]["S6-15"]
    rows = {r["id"]: r for r in spec.get("features", [])}
    pose = (spec.get("section_figure") or {}).get("pose", "capture_end")
    stack = stack or check_stack.evaluate_spec(P, spec)
    names = stack["poses"][pose]["vars_z_A"]
    r_od = float(P.get(c["strut_d"])) / 2
    best, issues = None, []
    for cid in c["carriers"]:
        pcs = (stack["poses"][pose]["features"].get(cid) or {}).get("plan_pieces")
        if not pcs:
            issues.append(f"{cid}: no plan_poly outline (lift-off needs the carrier plan)")
            continue
        for sid in c["struts"]:
            st = rows[sid]["plan_poly"][0]["strip"]
            a = tuple(float(check_stack.eval_expr(str(v), P, names)) for v in st["from"])
            b = tuple(float(check_stack.eval_expr(str(v), P, names)) for v in st["to"])
            for pc in pcs:
                n = len(pc)
                d = min(min(_seg_dist(pc[i], a, b), _seg_dist(pc[(i + 1) % n], a, b), _seg_dist(a, pc[i], pc[(i + 1) % n]),
                            _seg_dist(b, pc[i], pc[(i + 1) % n])) if not _segs_cross(pc[i], pc[(i + 1) % n], a, b) else 0.0
                        for i in range(n)) - r_od
                if best is None or d < best[0]:
                    best = (d, cid, sid)
    if best and best[0] < float(c["g_min"]) - 0.005:
        issues.append(f"lift-off: {best[1]} to {best[2]} {best[0]:.2f} (axis distance less {c['strut_d']} / 2) below g_min {c['g_min']}")
    return issues, best


def s6_15(ctx):
    """2.R R1s: roller-carrier lift-off past the struts (spec half on the live stack; the carrier outline read drawn at the
    redraw by K7)."""
    c = _cfg(ctx, "S6-15")
    _pieces(ctx, c["carriers"][-1], PLAN_AXES)
    issues, best = s6_15_spec_issues(ctx.spec, ctx.P, ctx.stack)
    return sc.result("S6-15", not issues, sc._summ(issues) if issues else
                     f"least lift-off clearance {best[0]:.2f} ({best[1]} to {best[2]}) against g_min {c['g_min']}",
                     measured=round(best[0], 2) if best else None, threshold=c["g_min"], n_issues=len(issues))


CHECKS = [
    ("S6-1", s6_1),
    ("S6-2", s6_2),
    ("S6-3", _chain_check("S6-3")),
    ("S6-4", _chain_check("S6-4", _s6_4_extra)),
    ("S6-5", _chain_check("S6-5", _s6_5_extra)),
    ("S6-6", _chain_check("S6-6", s6_6_extra)),
    ("S6-7", _chain_check("S6-7", _s6_7_extra)),
    ("S6-8", s6_8),
    ("S6-9", _chain_check("S6-9", s6_9_extra)),
    ("S6-10", s6_10),
    ("S6-11", s6_11),
    ("S6-12", s6_12),
    ("S6-13", s6_13),
    ("S6-14", s6_14),
    ("S6-15", s6_15),
]


def run(ctx):
    return [_run(cid, fn, ctx) for cid, fn in CHECKS]


# ---------------------------------------------------------------- reported (RPT items; no threshold, never asserted)

def _s3_loads(ctx):
    """checks_s3.loads on s3_spec.yaml (the computing function of the S3 load table, Design Note 37 A9); records the spec
    read on ctx.specs_read (A7: records name only the specs a check reads)."""
    import importlib
    from sketch_loader import load_spec
    p = HERE / "s3_spec.yaml"
    sr = getattr(ctx, "specs_read", None)
    if sr is None:
        sr = []
        try:
            ctx.specs_read = sr
        except AttributeError:
            pass
    if p not in sr:
        sr.append(p)
    m = importlib.import_module("checks_s3")
    return m.loads(ctx.P, load_spec(p))


def spin_text(ctx):
    """RPT s6_spin (Topologist 1.5 (c) TP1.5c-5): per set, dz = z of the drawn pinion pitch line's heel end (the pitch
    contact) - the drawn pinion axis z (outline centre); w_p / w_g = -R / dz about the outward radial axis, R the gear
    pitch radius. Reported only."""
    R = ctx.P.get("gear.pitch_diameter") / 2
    out = []
    for name, pin in (("drill", "pinion_c"), ("iris", "iris_pinion_c")):
        try:
            pl = _pitch_line(ctx, pin)
        except Absent:
            return None
        heel = max(pl, key=lambda v: abs(v[0]))
        dz = heel[1] - _centre_z(_pieces(ctx, pin))
        out.append(f"{name} set dz {dz:+.2f}, w_p / w_g {-R / dz:+.2f}")
    return "; ".join(out) + " (about the outward radial axis)"


def reported(ctx):
    """RPT values: key-only items from the overlay and the S3 load table (checks_s3.loads, the computing function);
    needs_drawing items from the drawn rows, 'not drawn' when the figure lacks them (the stub)."""
    P = ctx.P
    items = {}
    spec_items = {it["id"]: it for it in ctx.spec.get("reported_items") or []}

    def put(k, v, basis, tag="DERIVED"):
        if k in spec_items:
            items[k] = {"value": v, "basis": basis, "tag": tag if v is not None else None}
    ratio = P.get("gear.tooth_count") / P.get("pinion.tooth_count")
    put("s6_ratio", f"{P.get('gear.tooth_count'):g} / {P.get('pinion.tooth_count'):g} = {ratio:g} (both sets)", "gear.tooth_count, pinion.tooth_count")
    put("s6_drill_torque", f"driver cap {P.get('loads.torque_design'):g} N m at the core against loads.torque_design {P.get('loads.torque_design'):g} N m (handoff H11)", "params loads.torque_design; Quinn 12.1 H11", "DECLARED")
    put("s6_iris_torque", spec_items.get("s6_iris_torque", {}).get("text"), "Quinn 12.1 feasibility (info, DECLARED)", "DECLARED")
    put("s6_wear_drop", spec_items.get("s6_wear_drop", {}).get("text"), "handoff configuration (A) (DECLARED)", "DECLARED")
    put("s6_coax_a", spec_items.get("s6_coax_a", {}).get("text"), "Quinn 12.1 feasibility (DECLARED)", "DECLARED")
    try:
        ld = _s3_loads(ctx)
        th = ld["thread"]
        side = ld["ring_side"]
        race = {mu: ld["n"] * v["F_stall_per_screw"] + side for mu, v in th.items()}
        up = sorted(ld["n"] * v["F_stall_up_per_screw"] for v in th.values())
        dn = sorted(ld["n"] * v["F_stall_per_screw"] for v in th.values())
        put("s6_race_fault", "; ".join(f"mu {mu}: {race[mu]:.2f} N ({race[mu] / 3:.2f} per iris pinion)" for mu in th)
            + f" (3 F_stall + ring-side weight {ld['ring_side_kg']:.2f} kg); stall-up band {up[0]:.2f} to {up[-1]:.2f} N at T {ld['T_up']:g}, stall-down band {dn[0]:.2f} to {dn[-1]:.2f} N at T {ld['T']:g}; Quinn 933 N {933 - up[-1]:+.2f} against the stall-up band top",
            "checks_s3.loads on s3_spec.yaml (load_cases.ring_side_kg, F_stall)")
        put("s6_W", f"W {ld['W_kg']:.3f} kg ({ld['W']:.2f} N, {ld['W'] / ld['n']:.2f} per screw); lift torque per screw static "
            + ", ".join(f"mu {mu} {ld['per_screw']['static'] * ld['lead'] / 1000 / (2 * math.pi * v['eta']):.3f}" for mu, v in th.items())
            + ", capture lift " + ", ".join(f"mu {mu} {ld['per_screw']['capture_lift'] * ld['lead'] / 1000 / (2 * math.pi * v['eta']):.3f}" for mu, v in th.items())
            + f" N m against {ld['T']:g} N m holding", "checks_s3.loads (load_cases.W_kg)")
        vert = P.get("drill.mass") * 9.81 / P.get("pinion.count")
        Gam = math.atan(P.get("gear.tooth_count") / P.get("pinion.tooth_count"))
        rm = P.get("gear.pitch_diameter") / 2 - P.get("gear.face_width") / 2 * math.sin(Gam)
        tang = P.get("loads.torque_design") * 1000 / (P.get("pinion.count") * rm)
        pinion_txt = (f"drill pinion static vertical {vert:.2f} N at drill.mass {P.get('drill.mass'):g} kg, axial thrust {vert / math.tan(Gam):.2f}, cone normal {vert / math.sin(Gam):.2f}, tangential {tang:.2f} at the driver cap (mean pitch r {rm:.2f}); iris pinion stall-down "
                      + ", ".join(f"mu {mu} vertical {race[mu] / 3:.2f} N, axial thrust {race[mu] / 3 / math.tan(Gam):.2f}" for mu in th))   # 1.5 (h) r2 (Loftsman 1.5 (e) FIX 4)
        ui, uo = P.get("pinion.bushing_r")   # P9b (Systems Engineer r2 inputs 3a): both bushing loads, k_lever x F at the mean point
        ki, ko = k_lever(rm, ui, uo), k_lever(rm, uo, ui)
        ab = P.get("pinion.stub_shaft_d") * P.get("pinion.bushing_length")
        pinion_txt += (f"; bushing loads k_lever x F (load at u {rm:.2f}, sleeve centres {ui:g} / {uo:g}; k {ki:+.3f} / {ko:+.3f}): "
                       f"drill pinion static inner {ki * vert:.1f} N, outer {abs(ko) * vert:.1f} N; iris pinion stall-down "
                       + ", ".join(f"mu {mu} inner {ki * race[mu] / 3:.1f} N ({ki * race[mu] / 3 / ab:.2f} MPa on {ab:g} mm2), outer {abs(ko) * race[mu] / 3:.1f} N" for mu in th)
                       + " (reported, no threshold)")
    except Exception as e:  # noqa: BLE001
        put("s6_race_fault", None, f"checks_s3.loads failed: {type(e).__name__}: {e}")
        put("s6_W", None, f"checks_s3.loads failed: {type(e).__name__}: {e}")
        pinion_txt = None
    _kl = P.leaf("hanger.stiffness_lateral")
    _kr = P.leaf("hanger.residual_stiffness_min")
    put("s6_hanger_stiffness", f"with friction-grip joints {float(check_stack.eval_expr(_kl['expr'], P, {})):.2f} N/um (joints {P.get('hanger.stiffness_joints'):g} N/um per end), struts only {P.get('hanger.stiffness_struts'):g}, Loftsman geometry {P.get('hanger.stiffness_loftsman'):g} N/um against {P.get('stabilizer.stiffness_min'):g} N/um (gated by S6-12, Design Note 37 A12); rest of chain needs {float(check_stack.eval_expr(_kr['expr'], P, {})):.2f} N/um in series, open, owner Quinn; strut mass {P.get('hanger.mass'):g} kg, end fittings {P.get('hanger.end_fitting_mass'):g} kg, top-node cheeks {P.get('hanger.top_node_mass'):g} kg in W",
        "hanger.stiffness_lateral, hanger.stiffness_joints, hanger.residual_stiffness_min, hanger.stiffness_struts, hanger.stiffness_loftsman, hanger.mass, hanger.end_fitting_mass, hanger.top_node_mass, stabilizer.stiffness_min")
    try:
        g = guide_numbers(ctx)
        put("s6_frame_sway", f"lateral term {g['lateral']:.3f} mm at the park ring height (a {g['a']:.2f}, L {g['L']:.2f}, top restraint {g['kt']:.3g}); torque term {g['torque']:.3f}, sum {g['sum']:.3f}",
            "checks_s6.guide_lateral (frame_upper.member_E, member_I, top_tie_z, top_restraint_plate)")
    except Exception as e:  # noqa: BLE001
        put("s6_frame_sway", None, f"guide model failed: {type(e).__name__}: {e}")
    oh = P.get("stock.on_hand") if P.has("stock.on_hand") else None
    lens = [v for d in (oh if isinstance(oh, list) else []) for k, v in (d.items() if isinstance(d, dict) else []) if "length" in str(k) and isinstance(v, (int, float))]
    put("s6_members_stock", f"columns a, b {P.get('frame_upper.top_tie_z') - P.get('base.plate_thickness'):.2f} and c {P.get('frame_upper.top_tie_z'):.2f} long ({P.get('frame_upper.member_material')}); box tie ring {P.get('frame_upper.tie_box_mass'):g} kg; on-hand stock longest {max(lens) if lens else 'n/a'}; columns {2 * (P.get('frame_upper.top_tie_z') - P.get('base.plate_thickness')) + P.get('frame_upper.top_tie_z'):.2f} from one 6 m length, three 60 x 60 x 4 stubs 40 long from a second length or offcut",   # P9b (Loftsman FIX 6, Designer-signed)
        "frame_upper.top_tie_z, base.plate_thickness, member_material, tie_box_mass; params stock.on_hand")
    # needs_drawing items
    drawn = bool(ctx.figs) and bool(_maybe(ctx, "pinion_c", SECTION_AXES))
    if drawn:
        try:
            g = guide_numbers(ctx)
            put("s6_guide_deflection", f"lateral term {g['lateral']:.3f} mm at park (gated) against {g['limit']:.2f}; torque term {g['torque']:.3f} (reported), sum {g['sum']:.3f}",
                "checks_s6.guide_numbers; drawn rails and columns (inset)")
        except Exception as e:  # noqa: BLE001
            put("s6_guide_deflection", None, f"guide model failed: {e}")
        put("s6_pinion_forces", pinion_txt, "drill.mass; S3 load table; drawn pitch radius")
        rp = [sum(v[0] for v in Q) / len(Q) for Q in _maybe(ctx, "carriage_c", PLAN_AXES)]
        cr = None
        for Q in _maybe(ctx, "carriage_c", PLAN_AXES):
            cx, cy = sum(v[0] for v in Q) / len(Q), sum(v[1] for v in Q) / len(Q)
            th = math.atan2(cy, cx)
            thm = min((math.radians(x) for x in P.get("jackscrew.angle")), key=lambda x: abs(math.remainder(th - x, 2 * math.pi)))
            cr = cx * math.cos(thm) + cy * math.sin(thm)   # 1.5 (h) r2 (Loftsman 1.5 (e) FIX 3): arm of a tangential force = radial coordinate of the carriage
        put("s6_reaction_torque", f"{P.get('loads.torque_design') * 1000 / (3 * cr):.2f} N per carriage at arm {cr:.2f} (10 N m driver cap over three carriages)" if cr else None,
            "drawn carriage_c radius (inset)", "MEASURED" if cr else None)
        hi = []
        for fid, f in ctx.stack["poses"]["park"]["features"].items():
            if _rows(ctx).get(fid, {}).get("moves") and f.get("z_max") is not None and not fid.startswith("frame_upper"):
                hi.append((f["z_max"], fid))
        top = max(hi) if hi else None
        put("s6_highest", f"highest moving point at park {top[0]:.2f} z_S ({top[1]}); frame top {ctx.stack['poses']['park']['features']['top_tie_plate']['z_max']:.2f} z_S" if top else None,
            "check_stack park features (parts only)")
        put("s6_spin", spin_text(ctx), "drawn pitch sub-artists of pinion_c and iris_pinion_c (pitch contact z) and the drawn pinion axis "
            "(outline centre); R gear.pitch_diameter / 2 (Topologist 1.5 (c) TP1.5c-5)", "MEASURED")
        put("s6_f6", spec_items.get("s6_f6", {}).get("text"), "S2 f6_eye_limits rule (Loftsman 1.5 (e) FIX 5); DECLARED text", "DECLARED")
        put("s6_clearances", spec_items.get("s6_clearances", {}).get("text"), "drawn K7 measure at (d) (DECLARED values from the dry runs)", "DECLARED")
    else:
        for k, it in spec_items.items():
            if it.get("needs_drawing") and k not in items:
                items[k] = {"value": None, "basis": "not drawn", "tag": None}
    for k in spec_items:
        items.setdefault(k, {"value": None, "basis": "no reader", "tag": None})
    rows = [(k, v["value"], v["basis"]) for k, v in items.items()]
    return {"id": "reported", "result": "pass", "rows": rows, "items": items}


# Per-sketch tables (check_sketch.sketch_table). Every S6 check reads drawn patches and fails closed on the drill-axis
# stub; the content evidence is the S6-x B fixtures in run 1 (1.5 (c)).
_ABS = ("absent", "red (absent, fail-closed; content evidence run 1, S6-x B fixtures 1.5 (c))")
_ABS_K = ("absent", "red (absent, fail-closed; content evidence run 1)")
_CON = ("absent", "red (absent: the needs_drawing reported items read 'not drawn' on the stub; key-only items valued at 1.5 (c))")
STUB_EXPECT = {"guard": ["K1", "K2", "K3", "K5", "X1", "SYM", "SYM-P"],
               "red": ["K4", "K6", "K7", "K8", "K9", "S6-1", "S6-2", "S6-3", "S6-4", "S6-5", "S6-6", "S6-7", "S6-8", "S6-9", "S6-10", "S6-11", "S6-12", "S6-13", "S6-14", "S6-15", "RPT"]}
_K8C = ("content", "red (content: section convention 4 converse reads the Axes 1 crop as the whole band, so rows drawn in section_full only read as missing; harness item 1.5 (c))")
STUB_CAUSE = {"K6": _ABS_K, "K7": _ABS_K, "K8": _K8C, "RPT": _CON,
              **{k: _ABS for k in ("S6-1", "S6-2", "S6-3", "S6-4", "S6-5", "S6-6", "S6-7", "S6-8", "S6-9", "S6-10", "S6-11", "S6-12", "S6-13", "S6-14", "S6-15")}}
SOURCES = {
    "S6-1": "Quinn 12.1 handoff H8; Designer 1.5 (a) 7; Systems Engineer 1.5 (a) 3",
    "S6-2": "Quinn 12.1 handoff H1, H2, H3; Loftsman 1.5 (a) 4",
    "S6-3": "Design Notes 11; SE-5; Quinn 12.1 H11; Design Note 37 B2 (rails)",
    "S6-4": "Quinn 12.1 R9 (A); [DN23]; Systems Engineer 1.5 (a) 1.2",
    "S6-5": "Quinn 12.1 H5, H6, H12; Design Note 37 A5, B1; Systems Engineer 1.5 (a) 1.3",
    "S6-6": "Quinn 12.1 H12 homing; Design Note 37 A10; Systems Engineer 1.5 (a) 1.4",
    "S6-7": "Quinn 12.1 R12; Notes from Quinn item 7; Design Note 37 A8, B3",
    "S6-8": "12.1b finding 7; Design Notes 31; Design Note 37 B2 (P2 dry run, both models); rule (h)",
    "S6-9": "Quinn 12.1 H10, R14, R15; Notes from Quinn item 7",
    "S6-10": "Design Notes 11, 31; Systems Engineer 1.5 (a) 3, 5",
    "S6-11": "Quinn 12.1 handoff H3, H4; Designer 1.5 (a) 7",
    "S6-12": "Design Note 46 D9 B (hexapod 48.3 x 4); Design Note 37 A12 (gate at the designed-hanger revision); Design Note 47 addendum 4 (m) (friction-grip joints, Designer 2.R R1j); stabilizer.stiffness_min 22.5",
    "S6-13": "Design Note 47 addendum (a) 8 x M8, (d) full current always, addendum 3 (i) 12 x M8 bridging; Design Note 46 D5 B; Designer 2.R R0 1.1, 1.2, R1d 1; Systems Engineer 2.R R1s FIX 1, 2, 3",
    "S6-14": "Design Note 46 D6 C; Design Note 47 addendum 2 (g); Designer 2.R R0 1.4, R1d 2; Systems Engineer 2.R R1s FIX 4, 5, 6",
    "S6-15": "Design Note 47 addendum 2 (h), addendum 3 (l); Loftsman 2.R R1s FIX LF2R-2; Designer 2.R R1d 3",
}
K_CHECKS = ["K1", "K2", "K3", "K4", "K5", "K6", "K7", "K8", "K9"]

# 1.5 step 0 R4: the record set of an S6 revision. No side file of S6 is read downstream (S6 is drawn last, Design
# Notes 5); the figure and the checks record are the revision outputs.
RECORD_SET = ()
