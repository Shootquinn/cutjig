"""S5 checks S5-1 to S5-5 (S5-5 added at 1.6 (h) r2 from M1 s5r1 F1 to F3; contributor gameplan (sean) detail 1.6 table; STOP S5-0 rulings, Design Note 53).
Skeleton written at 1.6 (b) by The Engineer from the spec blocks s5_checks, allocation and bought_table
(research/sean/cr_scratch/step1.6_engineer_spec.md). The key branches (arithmetic over the spec and the keys) are written
here; the drawn branches read the bar, segment and leftover rows and the bought_table inset and fail closed (cause
"absent") on the stub, so every S5-x is red on rev 0; the content evidence is the S5-x B fixtures at 1.6 (c).

Allocation hook (1.6 (c), STOP S5-0 item 4): allocation(ctx) returns the evaluated allocation list, one dict per spec
allocation entry: {member, class, stock, source, cut_mm (float or None), qty, rows, table, flag, hold_line,
source_length_mm, rip_mm, agree_mm, size_mm, specs}. check_sketch.record_allocation (called by run_sketch) stores it as
rec["allocation"] when the checks module defines allocation(); check_sketch.alloc_check (ALLOC) judges the record against
the spec allocation block; step2_check.py x2_3 reads member and stock. Controls ALLOC-Z, ALLOC-B1 (hook call deleted),
ALLOC-B2 (one member dropped) in fixtures/s5_fixtures.py (1.6 (c), The Engineer).

Record deps (1.6 (c)): S5-2 names the accepted S1, S2, S3, S6 records it resolves as certifiers (ctx.certifiers), and
their specs in ctx.specs_read, so --stale reports an S5 record whose source record was superseded or edited.

Expressions: the spec's string-subscript form stock.on_hand[i]['length'] is evaluated by check_stack.eval_expr (H-S5-1 (a),
1.6 (c)); _ev adds the None and number guards only.
"""
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import check_stack  # noqa: E402
import sketch_common as sc  # noqa: E402
from sketch_loader import find_root, load_spec  # noqa: E402
from matplotlib.text import Text  # noqa: E402

MAIN_AXES = "main"
TABLE_AXES = "bought_table"
TOL = 0.05


class Absent(Exception):
    pass


class Content(Exception):
    pass


def _cfg(ctx, cid):
    c = (ctx.spec.get("s5_checks") or {}).get(cid)
    if not c:
        raise Content(f"spec s5_checks has no {cid} block")
    return c


def _run(cid, fn, ctx):
    try:
        return fn(ctx)
    except Absent as e:
        return sc.result(cid, False, f"measured: none; {e}", cause="absent")
    except Content as e:
        return sc.result(cid, False, str(e), cause="content")


# ---------------------------------------------------------------- expressions and allocation (no drawing)

def _ev(P, expr):
    """check_stack.eval_expr (string subscripts key[i]['field'] included, H-S5-1 (a)) behind the None and number guards."""
    if expr is None:
        return None
    if isinstance(expr, (int, float)):
        return float(expr)
    return float(check_stack.eval_expr(str(expr), P, {}))


def bar_rows(spec):
    return {r["id"]: r for r in spec.get("features") or [] if r.get("kind") == "bar"}


def bar_length(P, row):
    b = row.get("bar") or {}
    oh = P.get("stock.on_hand")
    i = int(b.get("entry", -1))
    if not 0 <= i < len(oh):
        raise Content(f"bar row {row['id']}: entry {i} outside stock.on_hand")
    return float(oh[i]["length"])


def _from_row(P, fr, specs_read):
    """Length of a source-spec row by its z_rule (measure z_extent), evaluated on that spec's global stack names."""
    p = HERE / fr["spec"]
    sp = load_spec(p)
    specs_read.append(p)
    row = next((r for r in sp.get("features") or [] if r.get("id") == fr["row"]), None)
    if row is None or not row.get("z_rule"):
        raise Content(f"from_row {fr['spec']} {fr['row']}: no such row or no z_rule")
    g = check_stack.global_vars(P, sp)
    return check_stack.eval_expr(row["z_rule"]["z_max"], P, g) - check_stack.eval_expr(row["z_rule"]["z_min"], P, g)


def evaluate_allocation(P, spec, specs_read=None):
    """The evaluated allocation list (the hook's payload); specs_read collects source specs read (record deps)."""
    specs_read = specs_read if specs_read is not None else []
    out = []
    for a in spec.get("allocation") or []:
        cut = _from_row(P, a["from_row"], specs_read) if a.get("from_row") else _ev(P, a.get("cut"))
        out.append({"member": a["member"], "class": a.get("class"), "stock": a.get("stock"), "source": a.get("source"),
                    "cut_mm": None if cut is None else round(cut, 3), "qty": 1, "rows": list(a.get("rows") or []),
                    "table": a.get("table"), "flag": a.get("flag"), "hold_line": a.get("hold_line"), "specs": list(a.get("specs") or []),
                    "source_length_mm": _ev(P, a.get("source_length")) if a.get("source_length") else None,
                    "rip_mm": _ev(P, a.get("rip")) if a.get("rip") else None,
                    "agree_mm": _ev(P, a.get("agree")) if a.get("agree") else None,
                    "size_mm": [round(_ev(P, s), 3) for s in a.get("size") or []] or None})
    return out


def allocation(ctx):
    """1.6 (c) hook interface (see module docstring): the list the record writer stores as rec["allocation"]."""
    sr = getattr(ctx, "specs_read", None)
    if sr is None:
        ctx.specs_read = sr = []
    return evaluate_allocation(ctx.P, ctx.spec, sr)


def bar_plan(P, spec, alloc):
    """Per bar row: length, pieces [(member, cut)], kerfs, leftover. A piece equal to its bar length is whole (no kerf)."""
    rows = bar_rows(spec)
    kerf = P.get("stockmap.kerf")
    plan = {rid: {"length": bar_length(P, r), "pieces": [], "kerfs": 0, "unused": bool(r.get("unused"))} for rid, r in rows.items()}
    for a in alloc:
        if a["class"] != "on_hand":
            continue
        if a["source"] not in plan:
            raise Content(f"allocation {a['member']}: source {a['source']!r} is no bar row")
        plan[a["source"]]["pieces"].append((a["member"], a["cut_mm"]))
    for rid, b in plan.items():
        whole = len(b["pieces"]) == 1 and abs(b["pieces"][0][1] - b["length"]) <= TOL
        b["whole"] = whole
        b["kerfs"] = 0 if whole or not b["pieces"] else len(b["pieces"])
        b["used"] = sum(c for _, c in b["pieces"])
        b["left"] = b["length"] - b["used"] - b["kerfs"] * kerf
    return plan


# ---------------------------------------------------------------- drawn reads (fail closed on the stub)

def _main_ax(ctx):
    c = sc.axes_context(ctx, MAIN_AXES)
    if c is None or not c.figs:
        raise Absent("stock figure not built")
    fig = next(iter(c.figs.values()))
    return fig.axes[0]


def _drawn_x(ctx, rid):
    p = sc.pieces(_main_ax(ctx), rid)
    if not p:
        raise Absent(f"{rid} not drawn")
    return sc.extent_x(p)


# ---------------------------------------------------------------- checks

def s5_1(ctx):
    """Per stock length, distinct bars used at most the on-hand quantity; every bar row's entry and piece resolve; drawn
    bars at their lengths. B (1.6 (c)): one 1540 assigned five times."""
    c = _cfg(ctx, "S5-1")
    P, spec = ctx.P, ctx.spec
    oh = P.get(c["stock_key"])
    rows = bar_rows(spec)
    alloc = evaluate_allocation(P, spec)
    issues = []
    for rid, r in rows.items():
        b = r.get("bar") or {}
        i, n = int(b.get("entry", -1)), int(b.get("piece", 0))
        if not 0 <= i < len(oh) or not 1 <= n <= int(oh[i]["qty"]):
            issues.append(f"bar row {rid}: entry {i} piece {n} outside stock.on_hand")
    for i, e in enumerate(oh):   # every on-hand piece has its bar row
        have = sorted(int((r.get("bar") or {}).get("piece", 0)) for r in rows.values() if int((r.get("bar") or {}).get("entry", -1)) == i)
        if have != list(range(1, int(e["qty"]) + 1)):
            issues.append(f"stock.on_hand[{i}] ({e['length']} x {e['qty']}): bar rows carry pieces {have}")
    used = {}
    for a in alloc:
        if a["class"] != "on_hand":
            continue
        r = rows.get(a["source"])
        if r is None:
            issues.append(f"allocation {a['member']}: source {a['source']!r} is no bar row")
            continue
        used.setdefault(int(r["bar"]["entry"]), set()).add(a["source"])
    for i, bars in used.items():
        if len(bars) > int(oh[i]["qty"]):
            issues.append(f"stock.on_hand[{i}] length {oh[i]['length']}: {len(bars)} bars used, {oh[i]['qty']} on hand")
    if issues:
        return sc.result("S5-1", False, sc._summ(issues), measured=len(issues), threshold=0, n_issues=len(issues))
    for rid, r in rows.items():   # drawn branch
        x = _drawn_x(ctx, rid)
        L = bar_length(P, r)
        if abs(x[0]) > TOL or abs(x[1] - L) > TOL:
            issues.append(f"{rid}: drawn x {x[0]:.2f} to {x[1]:.2f} against 0 to {L:.2f}")
    n_used = sum(len(v) for v in used.values())
    return sc.result("S5-1", not issues, sc._summ(issues) if issues else f"{n_used} of {len(rows)} on-hand bars assigned, every length within its quantity; bars drawn at their lengths",
                     measured=len(issues), threshold=0, n_issues=len(issues))


def accepted_specs(ctx, sketches):
    """{sketch: (spec path, spec)} of the latest accepted, unsuperseded record per sketch in ctx.records_dir. Each record
    resolved is named in ctx.certifiers {sketch: record path} (record deps, 1.6 (c))."""
    import json
    d = Path(getattr(ctx, "records_dir", None) or HERE)
    out = {}
    for s in sketches:
        best = None
        for p in d.glob(f"{s}_checks_r*.json"):
            rec = json.loads(p.read_text(encoding="utf-8"))
            if not rec.get("accepted") or rec.get("superseded_by") is not None:
                continue
            k = int(p.stem.rsplit("_r", 1)[1])
            if best is None or k > best[0]:
                best = (k, rec)
        if best is None:
            raise Content(f"no accepted {s.upper()} record in {d}")
        sp_path = d / (best[1].get("spec") or f"{s}_spec.yaml")
        out[s] = (sp_path, load_spec(sp_path))
        cert = getattr(ctx, "certifiers", None)
        if cert is None:
            ctx.certifiers = cert = {}
        cert[s] = d / f"{s}_checks_r{best[0]}.json"
    return out


def step2_members(root, cfg):
    """Member ids named in the Step 2 record cells (the X2-3 reader's regex)."""
    p = root / cfg["path"]
    if not p.is_file():
        raise Content(f"Step 2 record {cfg['path']} absent")
    lines = p.read_text(encoding="utf-8").splitlines()
    out, col = [], None
    for ln in lines:
        cells = [x.strip() for x in ln.strip().strip("|").split("|")]
        if cells and cells[0] in ("ID", "Row", "#", "Item"):   # a table header: the column of this table, if any
            col = cells.index(cfg["column"]) if cfg["column"] in cells else None
            continue
        if col is not None and cells and cells[0] in cfg["rows"] and len(cells) > col:
            out += re.findall(cfg["member_re"], cells[col])
    return list(dict.fromkeys(out))


def _project_root():
    return find_root()


def s5_2(ctx):
    """Every scope row of the accepted S1, S2, S3, S6 specs and every Step 2 record member maps to an allocation entry;
    every member resolves; the one-tube premise of the columns. Drawn: every on_hand member has its segment row drawn."""
    c = _cfg(ctx, "S5-2")
    P, spec = ctx.P, ctx.spec
    specs = accepted_specs(ctx, c["specs"])
    ctx.specs_read = list(getattr(ctx, "specs_read", None) or []) + [p for p, _ in specs.values()]
    pats = [re.compile(x) for x in c["scope_patterns"]]
    scope = {}
    for s, (_, sp) in specs.items():
        for r in sp.get("features") or []:
            rid = str(r.get("id"))
            if any(pt.match(rid) for pt in pats):
                scope.setdefault(rid, []).append(s)
    alloc = spec.get("allocation") or []
    members = [a["member"] for a in alloc]
    issues = [f"allocation member {m} listed {members.count(m)} times" for m in sorted(set(members)) if members.count(m) > 1]
    covered = set()
    for a in alloc:
        covered.add(a["member"].split("/")[0])
        covered.update(a.get("rows") or [])
    for rid, ss in sorted(scope.items()):
        if rid not in covered:
            issues.append(f"{rid} ({', '.join(ss)}) maps to no allocation entry")
    pieces = c.get("pieces") or {}
    want_pieces = []
    for row, pc in pieces.items():
        if pc.get("from_key"):
            for e in P.get(pc["from_key"]):
                want_pieces += [pc["form"].format(id=e[pc["id_field"]], n=n) for n in range(1, int(e[pc["qty_field"]]) + 1)]
        else:
            want_pieces += [pc["form"].format(piece=x) for x in pc["list"]]
    for w in want_pieces:
        if w not in members:
            issues.append(f"piece {w} maps to no allocation entry")
    no_row = set()
    for nr in c.get("no_row_members") or []:
        var = next(k for k in nr if k.endswith("_from"))   # 1.6 (c) FIX 2: prefix rows read from the accepted spec rows
        rx = re.compile(nr[var])
        for v in [str(r.get("id")) for r in specs[nr["spec"]][1].get("features") or [] if rx.match(str(r.get("id")))]:
            m = nr["member"].format(**{var[:-5]: v})
            no_row.add(m)
            if m not in members:
                issues.append(f"no-row member {m} maps to no allocation entry")
    for m in members:
        if m not in scope and m not in want_pieces and m not in no_row:
            issues.append(f"allocation member {m} resolves to no scope row, piece or no-row member")
    for m in step2_members(_project_root(), c["step2_record"]):
        if m not in members:
            issues.append(f"Step 2 record member {m} ({', '.join(c['step2_record']['rows'])}) is not allocated")
    for pr in c.get("one_tube_premise") or []:
        rws = {str(r.get("id")): r for r in specs[pr["spec"]][1].get("features") or []}
        lo, up = rws.get(pr["lower"]), rws.get(pr["upper"])
        if lo is None or up is None:
            issues.append(f"one-tube premise {pr['member']}: {pr['lower']} or {pr['upper']} not in {pr['spec'].upper()}")
            continue
        z = {f"{t}_{e}": check_stack.eval_expr(r["z_rule"][e], P, {}) for t, r in (("lo", lo), ("up", up)) for e in ("z_min", "z_max")}
        L = _ev(P, pr["length"])
        if abs(z["lo_z_max"] - z["up_z_min"]) > TOL:
            issues.append(f"one-tube premise {pr['member']}: {pr['lower']} top {z['lo_z_max']:.2f} != {pr['upper']} bottom {z['up_z_min']:.2f}")
        tot = (z["lo_z_max"] - z["lo_z_min"]) + (z["up_z_max"] - z["up_z_min"])
        if abs(tot - L) > TOL:
            issues.append(f"one-tube premise {pr['member']}: rows sum {tot:.2f} != {pr['length']} {L:.2f}")
    if issues:
        return sc.result("S5-2", False, sc._summ(issues), measured=len(issues), threshold=0, n_issues=len(issues))
    segs = {(r.get("segment") or {}).get("member"): r["id"] for r in spec.get("features") or [] if r.get("kind") == "segment"}
    for a in alloc:   # drawn branch
        if a.get("class") == "on_hand":
            if a["member"] not in segs:
                issues.append(f"on_hand member {a['member']} has no segment row")
            else:
                _drawn_x(ctx, segs[a["member"]])
    return sc.result("S5-2", not issues, sc._summ(issues) if issues else f"{len(scope)} scope rows over {', '.join(c['specs'])} and the Step 2 members map to {len(alloc)} allocation entries; one-tube premise holds on {len(c.get('one_tube_premise') or [])} columns",
                     measured=len(issues), threshold=0, n_issues=len(issues))


def s5_3(ctx):
    """Each cut at most its source length after kerfs; agree premises; rip within the profile; bought tube plans.
    B (1.6 (c)): a 1000 mm member from a 980."""
    c = _cfg(ctx, "S5-3")
    P, spec = ctx.P, ctx.spec
    kerf = _ev(P, c["kerf"])
    alloc = evaluate_allocation(P, spec)
    plan = bar_plan(P, spec, alloc)
    issues = []
    for rid, b in plan.items():
        for m, cut in b["pieces"]:
            if cut > b["length"] + TOL:
                issues.append(f"{m}: cut {cut:.2f} from {rid} length {b['length']:.2f}")
        if b["left"] < -TOL:
            issues.append(f"{rid}: cuts {b['used']:.2f} + {b['kerfs']} kerfs exceed {b['length']:.2f} (left {b['left']:.2f})")
    for a in alloc:
        if a["agree_mm"] is not None and abs(a["cut_mm"] - a["agree_mm"]) > float(c["tol"]):
            issues.append(f"{a['member']}: cut {a['cut_mm']:.2f} vs agree {a['agree_mm']:.2f}")
        if a["rip_mm"] is not None and a["rip_mm"] > P.get("profile.height") - kerf + TOL:
            issues.append(f"{a['member']}: rip {a['rip_mm']:.2f} leaves less than one kerf of profile.height")
    groups = {}
    for a in alloc:
        if a["class"] == "bought_raw" and a["source_length_mm"] is not None:
            groups.setdefault(a["source"], []).append(a)
    for src, aa in groups.items():
        need = sum(a["cut_mm"] + kerf for a in aa)
        if need > aa[0]["source_length_mm"] + TOL:
            issues.append(f"{src}: {len(aa)} pieces need {need:.2f} of {aa[0]['source_length_mm']:.2f}")
    if issues:
        return sc.result("S5-3", False, sc._summ(issues), measured=len(issues), threshold=0, n_issues=len(issues))
    for r in spec.get("features") or []:   # drawn branch
        if r.get("kind") == "segment":
            sg = r["segment"]
            x = _drawn_x(ctx, r["id"])
            x0, L = _ev(P, sg.get("from", 0)), _ev(P, sg["cut"])
            if abs(x[0] - x0) > TOL or abs(x[1] - x0 - L) > TOL:
                issues.append(f"{r['id']}: drawn {x[0]:.2f} to {x[1]:.2f} against {x0:.2f} to {x0 + L:.2f}")
        elif r.get("kind") == "leftover":
            x = _drawn_x(ctx, r["id"])
            L = _ev(P, r["leftover"]["length"])
            if abs((x[1] - x[0]) - L) > TOL:
                issues.append(f"{r['id']}: drawn {x[1] - x[0]:.2f} against {L:.2f}")
    left = {rid: round(b["left"], 2) for rid, b in plan.items() if b["pieces"] and not b["whole"]}
    return sc.result("S5-3", not issues, sc._summ(issues) if issues else f"every cut within its source after kerfs {kerf:g}; cut bars left {left}; tube plans fit",
                     measured=len(issues), threshold=0, n_issues=len(issues))


_NUM = re.compile(r"-?\d+(?:\.\d+)?")


def _half_unit(txt):
    return 0.5 * 10 ** (-len(txt.split(".")[1])) if "." in txt else 0.5


def _numbers(cell, ignore):
    for f in ignore or []:
        cell = cell.replace(f, " ")
    return _NUM.findall(cell)


def sheet_rows(path, section, cols):
    """{row number: {column: cell}} of the first table under section in the block-out sheet."""
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    try:
        i = next(k for k, ln in enumerate(lines) if ln.strip() == section or ln.strip().startswith(section + " ("))
    except StopIteration:
        raise Content(f"{path}: no section {section!r}")
    head, out = None, {}
    for ln in lines[i + 1:]:
        if ln.startswith("## "):
            break
        if not ln.startswith("|"):
            if head is not None and out:
                break
            continue
        cells = [x.strip() for x in ln.strip().strip("|").split("|")]
        if head is None:
            head = cells
            continue
        if set("".join(cells)) <= set("-: "):
            continue
        rec = dict(zip(head, cells))
        try:
            out[int(rec[cols["row"]])] = rec
        except (KeyError, ValueError):
            continue
    return out


def s5_4(ctx):
    """Raw-stock rows of the bought table against the block-out cut list rows 1 to 9 (part, qty, stock, finished size within
    print rounding). B (1.6 (c)): column a at 1975.40."""
    c = _cfg(ctx, "S5-4")
    P, spec = ctx.P, ctx.spec
    sheet = Path(getattr(ctx, "blockout_path", None) or (_project_root() / c["sheet"]))
    if not sheet.is_file():
        raise Content(f"block-out sheet {c['sheet']} absent")
    rows = sheet_rows(sheet, c["section"], c["columns"])
    cols = c["columns"]
    tab = {t["bo_row"]: t for t in spec.get("bought_table") or [] if t.get("bo_row") is not None}
    alloc = spec.get("allocation") or []
    norm = lambda s: " ".join(str(s).split())  # noqa: E731
    issues = []
    for n in c["rows"]:
        t, s = tab.get(n), rows.get(n)
        if t is None or s is None:
            issues.append(f"row {n}: {'no bought_table entry' if t is None else 'not on the sheet'}")
            continue
        if norm(t["part"]) != norm(s[cols["part"]]):
            issues.append(f"row {n} part {t['part']!r} vs sheet {s[cols['part']]!r}")
        if norm(t["stock"]) != norm(s[cols["stock"]]):
            issues.append(f"row {n} stock {t['stock']!r} vs sheet {s[cols['stock']]!r}")
        qty = sum(1 for a in alloc if a.get("table") == t["id"])
        if str(qty) != s[cols["qty"]].strip():
            issues.append(f"row {n} qty {qty} (allocation entries) vs sheet {s[cols['qty']]!r}")
        for fld, exprs, ign in (("size", t.get("size"), t.get("ignore")), ("stock", t.get("stock_numbers"), t.get("stock_ignore"))):
            got = _numbers(s[cols[fld]], ign)
            want = [_ev(P, e) for e in exprs or []]
            if len(got) != len(want):
                issues.append(f"row {n} {fld}: sheet numbers {got} vs {len(want)} expressions")
                continue
            for g, w, e in zip(got, want, exprs):
                if abs(float(g) - w) > _half_unit(g) + 1e-9:
                    issues.append(f"row {n} {fld}: sheet {g} vs {e} = {w:.3f}")
    if issues:
        return sc.result("S5-4", False, sc._summ(issues), measured=len(issues), threshold=0, n_issues=len(issues))
    cx = sc.axes_context(ctx, TABLE_AXES)   # drawn branch: the table inset carries every bought_table row
    if cx is None or not cx.figs:
        raise Absent("bought_table inset not drawn")
    ax = next(iter(cx.figs.values())).axes[0]
    gids = {t.get_gid() for t in ax.texts if t.get_gid()}
    if not any(g.startswith("note:bought_table:") for g in gids):
        raise Absent("bought_table inset holds no table row")
    for t in spec.get("bought_table") or []:
        if f"note:bought_table:{t['id']}" not in gids:
            issues.append(f"bought_table row {t['id']} not drawn")
    return sc.result("S5-4", not issues, sc._summ(issues) if issues else f"bought table rows {c['rows'][0]} to {c['rows'][-1]} equal {c['sheet']} (part, qty, stock, size)",
                     measured=len(issues), threshold=0, n_issues=len(issues))


# ---------------------------------------------------------------- reported items (RPT)

# ---------------------------------------------------------------- S5-5 label layout (1.6 (h) r2, M1 s5r1 F1 to F3)

def _densify(pts, step):
    """Display points of a polyline with samples every step px along each segment (ends kept)."""
    out = []
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / step))
        out += [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n) for i in range(n)]
    return out + [tuple(pts[-1])]


def _pt_seg(p, a, b):
    ax_, ay_, bx, by = a[0], a[1], b[0], b[1]
    dx, dy = bx - ax_, by - ay_
    L2 = dx * dx + dy * dy
    t = 0.0 if L2 == 0 else max(0.0, min(1.0, ((p[0] - ax_) * dx + (p[1] - ay_) * dy) / L2))
    return math.hypot(p[0] - ax_ - t * dx, p[1] - ay_ - t * dy)


def _text_box(t, r):
    """Display box of a text without its leader (an annotation's positions updated first)."""
    if hasattr(t, "update_positions"):
        t.update_positions(r)
    return Text.get_window_extent(t, r)


def s5_5(ctx):
    """Label layout on the stock figure (M1 s5r1 F1 to F3, docs/sketches/wip/s5_visual_gate_r1.md). Premise: the labels are
    script-drawn annotations (gid label:<row>); a figure without one fails closed (cause absent).
    (a) F1: no sample (every NP_STEP_MM paper mm) of a drawn label leader (sketch_common.drawn_leader) or of a callout row's
        own leader line lies inside a bar row's outline deeper than NP_END_MM paper mm (a leader ends on its part's edge
        from outside the bar).
    (b) F2: each callout row's own leader has an end within NP_END_MM paper mm of a tick of its bar (<bar>:ticks), and every
        two label texts of the main Axes lie at least one text line apart (the smaller line height of the two; boxes shrunk
        by TEXT_TOL_PX), so no label reads as a line of another.
    (c) F3: every label and note text of the main Axes lies inside the Axes box by at least TEXT_LABEL_CLEAR_PX."""
    _cfg(ctx, "S5-5")
    ax = _main_ax(ctx)
    fig = ax.figure
    labels = [t for t in ax.texts if str(t.get_gid() or "").startswith("label:")]
    if not any(getattr(t, "arrow_patch", None) is not None for t in labels):
        raise Absent("no label annotation on the stock figure (script-drawn labels)")
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    pmm = fig.dpi / 25.4   # px per paper mm
    end_px = sc.NP_END_MM * pmm
    T = ax.transData
    issues = []
    bars = {}
    for rid in bar_rows(ctx.spec):
        for a in ax.patches:
            if a.get_gid() == rid:
                (x0, y0), (x1, y1) = T.transform([(a.get_x(), a.get_y()), (a.get_x() + a.get_width(), a.get_y() + a.get_height())])
                bars[rid] = (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
    rows = {f["id"]: f for f in ctx.spec.get("features") or []}
    callouts = [f for f in rows.values() if f.get("kind") == "callout"]
    paths = []
    for t in labels:
        pts = sc.drawn_leader(t, r) if getattr(t, "arrow_patch", None) is not None else None
        if pts is not None:
            paths.append((t.get_gid().split(":", 1)[1], [tuple(p) for p in pts]))
    lines = {}
    for c in callouts:
        own = [ln for ln in ax.lines if ln.get_gid() == c["id"]]
        lines[c["id"]] = [[tuple(p) for p in T.transform(ln.get_xydata())] for ln in own]
        paths += [(c["id"] + " (callout line)", p) for p in lines[c["id"]]]
    for name, pts in paths:   # (a)
        deep = {}
        for p in _densify(pts, sc.NP_STEP_MM * pmm):
            for rid, (x0, y0, x1, y1) in bars.items():
                d = min(p[0] - x0, x1 - p[0], p[1] - y0, y1 - p[1])
                if d > end_px:
                    deep[rid] = max(deep.get(rid, 0.0), d)
        for rid, d in deep.items():
            issues.append(f"{name}: leader inside bar {rid} by {d / pmm:.2f} paper mm ({d:.1f} px; limit {sc.NP_END_MM} mm)")
    for c in callouts:   # (b) callout end on a tick
        bar = c["callout"]["bar_row"]
        ticks = [[tuple(p) for p in T.transform(ln.get_xydata())] for ln in ax.lines if ln.get_gid() == f"{bar}:ticks"]
        if not lines[c["id"]]:
            issues.append(f"callout {c['id']}: no own leader line drawn")
            continue
        ends = [p for pl in lines[c["id"]] for p in (pl[0], pl[-1])]
        d = min((_pt_seg(e, tk[i], tk[i + 1]) for e in ends for tk in ticks for i in range(len(tk) - 1)), default=float("inf"))
        if d > end_px:
            issues.append(f"callout {c['id']}: leader ends {d / pmm:.2f} paper mm from the nearest tick of {bar} (limit {sc.NP_END_MM} mm)")
    tol = sc.TEXT_TOL_PX
    boxes = []
    for t in labels:   # (b) label texts one line apart (the text box, leader excluded)
        e = _text_box(t, r)
        n = max(1, len(t.get_text().splitlines()))
        boxes.append((t.get_gid().split(":", 1)[1], e.x0 + tol, e.y0 + tol, e.x1 - tol, e.y1 - tol, (e.height - tol * 2) / n))
    boxes.sort()
    for i, a in enumerate(boxes):
        for b in boxes[i + 1:]:
            sep = max(b[1] - a[3], a[1] - b[3], b[2] - a[4], a[2] - b[4])
            line = min(a[5], b[5])
            if sep < line:
                issues.append(f"labels {a[0]} and {b[0]}: {max(sep, 0.0):.1f} px apart, under one text line {line:.1f} px")
    A = ax.get_window_extent(r)
    clear = sc.TEXT_LABEL_CLEAR_PX
    for t in ax.texts:   # (c)
        g = str(t.get_gid() or "")
        if not (g.startswith("label:") or g.startswith("note:")) or not t.get_text():
            continue
        e = _text_box(t, r)
        for side, d in (("left", e.x0 - A.x0), ("right", A.x1 - e.x1), ("bottom", e.y0 - A.y0), ("top", A.y1 - e.y1)):
            if d < clear:
                issues.append(f"{g}: text {d:.1f} px inside the Axes {side} edge, under {clear:g} px (TEXT_LABEL_CLEAR_PX)")
    n_lab = len(labels)
    ok = f"{n_lab} labels: no leader inside a bar, callout leaders end on a tick, label texts one line apart; every label and note text inside the Axes by {clear:g} px"
    return sc.result("S5-5", not issues, sc._summ(issues) if issues else ok, measured=len(issues), threshold=0, n_issues=len(issues))


def reported(ctx):
    P, spec = ctx.P, ctx.spec
    alloc = evaluate_allocation(P, spec)
    plan = bar_plan(P, spec, alloc)
    kerf = P.get("stockmap.kerf")
    items = {}
    by_len = {}
    for rid, b in plan.items():
        by_len.setdefault(b["length"], []).append((rid, b))
    parts = []
    for L in sorted(by_len, reverse=True):
        parts.append(f"{L:.0f}: " + ", ".join(f"{rid} {'whole' if b['whole'] else ('unused' if not b['pieces'] else 'cut')} left {b['left']:.2f}" for rid, b in by_len[L]))
    used = sum(b["used"] for b in plan.values())
    kerfs = sum(b["kerfs"] for b in plan.values()) * kerf
    total = sum(b["length"] for b in plan.values())
    items["s5_leftovers"] = {"value": "; ".join(parts) + f"; used {used:.2f} + kerf {kerfs:.2f} of {total:.2f}, {total - used - kerfs:.2f} left with the shared stock",
                             "basis": "stock.on_hand - cuts - stockmap.kerf per cut (a whole length takes no kerf)", "tag": "DERIVED"}
    oh = [a for a in alloc if a["class"] == "on_hand"]
    whole = [a["member"] for a in oh if plan[a["source"]]["whole"]]
    cut = [a["member"] for a in oh if not plan[a["source"]]["whole"]]
    rips = [a["member"] for a in oh if a["rip_mm"] is not None]
    raw_cut = [a["member"] for a in alloc if a["class"] == "bought_raw" and a["cut_mm"] is not None]
    blanks = [a["member"] for a in alloc if a["class"] == "bought_raw" and a["cut_mm"] is None]
    vend = [a["member"] for a in alloc if a["class"] == "bought_component" and a["cut_mm"] is not None]
    items["s5_cut_whole"] = {"value": f"on-hand 30-6060: {len(whole)} whole ({', '.join(whole)}), {len(cut)} cut ({', '.join(cut)}), {len(rips)} rips; "
                                      f"bought raw: {len(raw_cut)} saw cuts, {len(blanks)} blanks; vendor-cut {len(vend)}; R16 met by {len(whole)} of {len(oh)} on-hand pieces",
                             "basis": "allocation classes and bar_plan", "tag": "DERIVED"}
    n1540 = [rid for rid, b in plan.items() if abs(b["length"] - max(e["length"] for e in P.get("stock.on_hand"))) <= TOL and b["pieces"]]
    items["s5_1540"] = {"value": f"{len(n1540)} longest on-hand pieces assigned" + (f" ({', '.join(n1540)})" if n1540 else " (test_P3_1540_unused stays green; reservation text to the Step 4a list)"),
                        "basis": "allocation sources", "tag": "DERIVED"}
    T, Lc, Ls = P.get("stockmap.tube_length"), P.get("stockmap.column_length"), P.get("stockmap.stub_length")
    n = P.get("jackscrew.count")
    rem = T - n * (Lc + kerf)
    fit = int((rem + 1e-9) // (Ls + kerf))
    items["s5_tube_plan"] = {"value": f"columns {n:g} x {Lc:.2f} from tube length 1 ({T:g}, ASSUMED): {rem:.2f} left after {n:g} kerfs; stubs need {n * (Ls + kerf):.2f} ({n:g} x ({Ls:g} + kerf)); "
                                      f"{min(fit, n)} fit in the remnant, the rest from a second length",
                             "basis": "stockmap.tube_length, column_length, stub_length, kerf", "tag": "DERIVED"}
    lines = list(dict.fromkeys(a["stock"].split(" (")[0].replace(", bought", "") for a in alloc if a["class"] in ("on_hand", "bought_raw", "bought_component")))
    items["s5_stock_lines"] = {"value": f"{len(lines)} stock lines on the map: " + "; ".join(lines), "basis": "allocation stock text (on_hand, bought_raw, bought_component), parenthesised notes and ', bought' dropped", "tag": "DERIVED"}
    items["s5_simpler_stock"] = {"value": "; ".join(f"{f['id']}: {', '.join(f['members'])} ({f['ruling']})" for f in spec.get("simpler_stock_flags") or []),
                                 "basis": "spec simpler_stock_flags (Step 4a list lines; no new part, no drawn change)", "tag": "DECLARED"}
    items["s5_drawn_bars"] = {"value": None, "basis": "needs the drawing (1.6 (d))", "tag": None}
    try:
        ax = _main_ax(ctx)
        vals, missing = [], []
        for r in spec.get("features") or []:
            p = sc.pieces(ax, r["id"])
            if p:
                x = sc.extent_x(p)
                vals.append(f"{r['id']} {x[1] - x[0]:.2f}")
            else:
                missing.append(r["id"])
        if vals and not missing:   # every row drawn, else the item stays absent (red on the stub)
            items["s5_drawn_bars"] = {"value": "; ".join(vals), "basis": "drawn x extents (MEASURED)", "tag": "MEASURED"}
    except Absent:
        pass
    rows = [(k, v["value"], v["basis"]) for k, v in items.items()]
    return {"id": "reported", "result": "pass", "rows": rows, "items": items}


# ---------------------------------------------------------------- tables read by check_sketch.py

_ABS = ("absent", "red (absent, fail-closed; content evidence run 1, S5-x B fixtures 1.6 (c))")
_ABS_K = ("absent", "red (absent, fail-closed; content evidence run 1)")
STUB_EXPECT = {"guard": ["K1", "K2", "K3", "X1", "ALLOC"],
               "red": ["K4", "K9", "S5-1", "S5-2", "S5-3", "S5-4", "S5-5", "RPT"]}
STUB_CAUSE = {"RPT": _ABS_K, **{k: _ABS for k in ("S5-1", "S5-2", "S5-3", "S5-4")},
              "S5-5": ("absent", "red (absent, fail-closed; no label annotation on the stub; content evidence S5-5 B fixtures 1.6 (h))")}   # K4, K9 red by content on the stub (as S4)
SOURCES = {
    "S5-1": "stock.on_hand DECLARED (step0_human_stock_80-20.md); Design Note 53 (8); gameplan detail 1.6 S5-1",
    "S5-2": "accepted S1, S2, S3, S6 specs; research/sean/cr_scratch/step2_lift_decision.md R2-4; Design Note 53 (2), (4); Designer 1.6 (a) section 1",
    "S5-3": "stock.on_hand DECLARED; stockmap.kerf ASSUMED (Designer 1.6 (a) section 3); gameplan detail 1.6 S5-3",
    "S5-4": "docs/blockout/blockout_2026-12-04.md rows 1 to 9; overlay keys; Design Note 53 (3)",
    "S5-5": "docs/sketches/wip/s5_visual_gate_r1.md F1 to F3 (M1 s5r1); sketch_common NP_END_MM, NP_STEP_MM, TEXT_TOL_PX, TEXT_LABEL_CLEAR_PX (signed values)",
}
# K_CHECKS: none (check_sketch.K_BY_SKETCH["s5"] = K1, K2, K3, K4, K9).
RECORD_SET = ()   # the allocation travels inside s5_checks_r<k>.json; S5 writes no side file

CHECKS = [("S5-1", s5_1), ("S5-2", s5_2), ("S5-3", s5_3), ("S5-4", s5_4), ("S5-5", s5_5)]


def run(ctx):
    return [_run(cid, fn, ctx) for cid, fn in CHECKS]
