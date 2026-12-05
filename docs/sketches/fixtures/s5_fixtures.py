"""Controls for 1.6 (c) (The Engineer): the S5-x fixtures from the signed s5_spec.yaml (S5-1 to S5-4; Designer sign-off
research/sean/cr_scratch/step1.6_designer_recheck.md) and the allocation hook (ALLOC: check_sketch.record_allocation and
alloc_check; STOP S5-0 item 4, Design Note 53 (4)).

The S5 fixture draws every feature row of the signed spec faithfully from the keys (s5_stock_map.py is the 1.6 (d)
drawing): Axes main holds each bar row at x 0 to its stock.on_hand length, bar pitch stock_figure.bar_pitch, longest at the
top; each segment row on its bar_row from its `from` at its cut (height its `height`, else profile.height); the leftover
row; the rip offcut over the arm segments; the kerf callout (a line); the cut ticks sub-artist oh_728_1:ticks. Axes
bought_table holds one text per bought_table entry (gid note:bought_table:<id>). Each B plants one defect on that drawing,
or edits a copy of the spec, the block-out sheet or the Step 2 record and draws faithfully.

S5-2 resolves the accepted S1, S2, S3, S6 specs through the live accepted records (checks_s5.accepted_specs, as run_sketch
does): its controls carry reads_live.

1.6 (c) fix pass (research/sean/cr_scratch/step1.6_engineer_fixes2.md): Software Engineer FIX 1 (9 Bs, one plant per
uncovered branch), FIX 3 (ALLOC through attach_allocation, the run_sketch copy site), H-S5-1 (K4-S5-Z, K4-S5-B: labels
from sketch_common.label_text), H-S5-2 (K3-T-Z, K3-T-B: the table Axes at FIGURE_LAYOUTS["s5"]). A fixture's file copies
live in a folder removed when its context is released (_own_dir), inside or outside the runner.
"""
import copy
import shutil
import sys
import tempfile
import types
import weakref
from pathlib import Path

HERE = Path(__file__).resolve().parent
SK = HERE.parent
for p in (str(SK), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import check_stack  # noqa: E402
import sketch_common as sc  # noqa: E402
from sketch_loader import Params, find_root, load_spec  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

S5_SPEC = SK / "s5_spec.yaml"
TABLE = "bought_table"


def _c5():
    """checks_s5 as loaded by the harness (check_sketch.load_module registers it under its path); a plain import outside."""
    cs = _cs(required=False)
    if cs is not None:
        return cs.load_module(SK / "checks_s5.py", "checks_s5")
    import checks_s5
    return checks_s5


def _cs(required=True):
    """The running check_sketch module (a control runs inside it: __main__, __mp_main__ in a worker, or the import)."""
    live = (SK / "check_sketch.py").resolve()
    for n in ("check_sketch", "__main__", "__mp_main__"):   # the live file only (a DEPS fixture may import a frozen copy)
        m = sys.modules.get(n)
        f = getattr(m, "__file__", None)
        if m is not None and f and Path(f).resolve() == live and hasattr(m, "run_sketch"):
            return m
    if not required:
        return None
    import check_sketch
    return check_sketch


def _ev(P, e):
    return _c5()._ev(P, e)


def _own_dir(owner, prefix):
    """A temporary folder removed when owner (the returned context) is released, and at exit at the latest."""
    d = Path(tempfile.mkdtemp(prefix=prefix))
    weakref.finalize(owner, shutil.rmtree, str(d), True)
    return d


def _main_ax(ctx):
    return next(iter(ctx.figs.values())).axes[0]


# ---------------------------------------------------------------- the faithful drawing

def draw_s5(P, spec, bar_dx=None, seg_dx=None, left_dx=None, skip_table=(), layout="s5", labels=False, label_plant=None):
    """The S5 figure drawn faithfully from the keys. Plants: bar_dx {bar row: mm added to its drawn length}; seg_dx
    {segment row: mm added to its drawn cut}; left_dx {leftover row: mm added}; skip_table: bought_table ids not written;
    layout: FIGURE_LAYOUTS key (None: INSET_RECT, the table over the bars); labels: one text per labelled row from
    sketch_common.label_text (gid label:<id>, at the row's lower left) and the figure note; label_plant (row, old, new):
    that label's text edited. The table Axes is drawn as a table: axis off, no grids, no (mm) labels, auto aspect."""
    bar_dx, seg_dx, left_dx = bar_dx or {}, seg_dx or {}, left_dx or {}
    fig, ax = sc.setup_figure(spec["view"], title="S5 fixture, on-hand 30-6060 stock map", insets=spec.get("insets"), layout=layout)
    tab = next(a for a in fig.axes if getattr(a, "sketch_axes", None) == TABLE)
    tab.set_xlabel("")
    tab.set_ylabel("")
    tab.grid(False, which="both")
    tab.set_aspect("auto")
    tab.axis("off")
    oh = P.get("stock.on_hand")
    h = P.get("profile.height")
    pitch = _ev(P, spec["stock_figure"]["bar_pitch"])
    feats = spec.get("features") or []
    bars = [r for r in feats if r.get("kind") == "bar"]
    y = {r["id"]: -i * pitch for i, r in enumerate(bars)}
    for r in bars:
        L = float(oh[r["bar"]["entry"]]["length"]) + bar_dx.get(r["id"], 0.0)
        sc.draw(r["id"], Rectangle((0, y[r["id"]]), L, h, fill=not r.get("unused")), ax)
        tk = r.get("ticks")
        if tk:
            n, tp = int(P.get(tk["count"])), _ev(P, tk["pitch"])
            for k in range(1, n + 1):
                sc.draw(f"{r['id']}:ticks", Line2D([k * tp, k * tp], [y[r["id"]], y[r["id"]] + h]), ax)
    segs = {}
    for r in feats:
        k = r.get("kind")
        if k == "segment":
            sg = r["segment"]
            x0, L = _ev(P, sg.get("from", 0)), _ev(P, sg["cut"]) + seg_dx.get(r["id"], 0.0)
            hh = _ev(P, sg["height"]) if sg.get("height") else h
            segs[r["id"]] = (x0, L)
            sc.draw(r["id"], Rectangle((x0, y[sg["bar_row"]]), L, hh, fill=True), ax)
        elif k == "leftover":
            lo = r["leftover"]
            sc.draw(r["id"], Rectangle((_ev(P, lo["from"]), y[lo["bar_row"]]), _ev(P, lo["length"]) + left_dx.get(r["id"], 0.0), h, fill=False, hatch="//"), ax)
    for r in feats:
        k = r.get("kind")
        if k == "offcut":
            oc = r["offcut"]
            xs = [segs[s] for s in oc["of"]]
            x0, x1 = min(a for a, _ in xs), max(a + b for a, b in xs)
            sc.draw(r["id"], Rectangle((x0, y[oc["bar_row"]] + _ev(P, oc["z_from"])), x1 - x0, _ev(P, oc["height"]), fill=False, hatch="x"), ax)
        elif k == "callout":
            yb = y[r["callout"]["bar_row"]]
            xk = P.get("stockmap.arm_length")
            sc.draw(r["id"], Line2D([xk, xk + P.get("stockmap.kerf")], [yb + h, yb + h + h / 2]), ax)
    rows = spec.get("bought_table") or []
    for i, t in enumerate(rows):
        if t["id"] in skip_table:
            continue
        tab.text(0.02, 1 - (i + 1) / (len(rows) + 1), f"{t['part']}: {t['stock']}", transform=tab.transAxes, fontsize=4,
                 gid=f"note:bought_table:{t['id']}")
    if labels:
        for r in feats:
            if not r.get("label"):
                continue
            txt = sc.label_text(r, P, spec=spec)
            if label_plant and r["id"] == label_plant[0]:
                txt = txt.replace(label_plant[1], label_plant[2])
            pc = sc.pieces(ax, r["id"])
            x0 = min((q[0] for poly in pc for q in poly), default=0.0)
            y0 = min((q[1] for poly in pc for q in poly), default=0.0)
            ax.text(x0, y0, txt, fontsize=3, gid=f"label:{r['id']}")
        ax.text(0, y[bars[-1]["id"]] - 2 * pitch, spec["figure_note"], fontsize=3, gid="note:figure_note")
    sc.finish_axes(ax)
    return {spec["stock_figure"]["name"]: fig}


def s5_ctx(spec=None, P=None, **draw_kw):
    P = P or Params()
    spec = spec if spec is not None else load_spec(S5_SPEC)
    stack = check_stack.evaluate_spec(P, spec)
    figs = draw_s5(P, spec, **draw_kw)
    ctx = sc.Ctx(P=P, spec=spec, figs=figs, stack=stack, view=spec["view"], script_paths=[],
                 overlay_path=P.overlay_path, check_stack_path=SK / "check_stack.py")
    ctx.records_dir = SK
    return ctx


def _spec():
    return copy.deepcopy(load_spec(S5_SPEC))


# ---------------------------------------------------------------- Z

def s5_live():
    """Live params, the signed spec, the faithful drawing (S5-1 to S5-4 Z)."""
    return s5_ctx()


# ---------------------------------------------------------------- S5-1

def s5_1_b1():
    """One 1540 assigned five times: five on_hand entries with sources oh_1540_1 .. oh_1540_5, and the fifth bar row
    oh_1540_5 {entry 0, piece 5} (spec s5_checks S5-1 b)."""
    sp = _spec()
    for n in range(1, 6):
        sp["allocation"].append({"member": f"plant_1540_{n}", "class": "on_hand", "stock": "30-6060 on hand", "source": f"oh_1540_{n}",
                                 "cut": "stockmap.arm_length", "rows": []})
    sp["features"].insert(4, {"id": "oh_1540_5", "name": "on-hand 30-6060", "kind": "bar", "keys": ["stock.on_hand"],
                              "bar": {"entry": 0, "piece": 5}, "unused": True})
    return s5_ctx(sp)


def s5_1_b2():
    """Bar oh_644_1 drawn 10 short (drawn branch)."""
    return s5_ctx(bar_dx={"oh_644_1": -10.0})


# ---------------------------------------------------------------- S5-2

def s5_2_b1():
    """A spec row unmapped: the allocation without bracket_guide_c (spec s5_checks S5-2 b)."""
    sp = _spec()
    sp["allocation"] = [a for a in sp["allocation"] if a["member"] != "bracket_guide_c"]
    return s5_ctx(sp)


def s5_2_b2():
    """A Step 2 record member unmapped: a copy of step2_lift_decision.md whose R2-4 Choice names rail_d beside rail_c (the
    X2-3 reader's member form); the spec copy points step2_record at it."""
    sp = _spec()
    src = find_root() / sp["s5_checks"]["S5-2"]["step2_record"]["path"]
    lines = src.read_text(encoding="utf-8").splitlines(keepends=True)
    i = next(k for k, ln in enumerate(lines) if ln.startswith("| R2-4 |"))
    assert "HGR15 rail rail_c and" in lines[i]
    lines[i] = lines[i].replace("HGR15 rail rail_c and", "HGR15 rail rail_c, rail_d and", 1)
    ctx = s5_ctx(sp)
    dst = _own_dir(ctx, "s5_2_b2_") / "step2_lift_decision.md"
    dst.write_text("".join(lines), encoding="utf-8")
    sp["s5_checks"]["S5-2"]["step2_record"]["path"] = str(dst)
    return ctx


def s5_2_b3():
    """One-tube premise: frame_upper_a's premise length one kerf over the two rows (stockmap.column_length + stockmap.kerf)."""
    sp = _spec()
    pr = next(p for p in sp["s5_checks"]["S5-2"]["one_tube_premise"] if p["member"] == "frame_upper_a")
    pr["length"] = "stockmap.column_length + stockmap.kerf"
    return s5_ctx(sp)


# ---------------------------------------------------------------- S5-3

def s5_3_b1():
    """A 1000 mm member from a 980: one on_hand entry plant_1000, cut 1000, source oh_980_1 (spec s5_checks S5-3 b)."""
    sp = _spec()
    sp["allocation"].append({"member": "plant_1000", "class": "on_hand", "stock": "30-6060 on hand", "source": "oh_980_1",
                             "cut": 1000, "rows": []})
    return s5_ctx(sp)


def s5_3_b2():
    """Segment seg_bracket_guide_b drawn 5 long (drawn branch)."""
    return s5_ctx(seg_dx={"seg_bracket_guide_b": 5.0})


# ---------------------------------------------------------------- S5-4

def s5_4_b1():
    """Column a at 1975.40: a copy of the block-out sheet with row 1 size 1975.40 (spec s5_checks S5-4 b)."""
    sp = _spec()
    src = find_root() / sp["s5_checks"]["S5-4"]["sheet"]
    t = src.read_text(encoding="utf-8")
    assert t.count("| 1965.40 long") == 1
    ctx = s5_ctx(sp)
    dst = _own_dir(ctx, "s5_4_b1_") / src.name
    dst.write_text(t.replace("| 1965.40 long", "| 1975.40 long", 1), encoding="utf-8")
    ctx.blockout_path = dst
    return ctx


def s5_4_b2():
    """Bought-table row hld_l34 not written in the table inset (drawn branch)."""
    return s5_ctx(skip_table=("hld_l34",))


# ---------------------------------------------------------------- ALLOC (allocation hook)

def _alloc(drop=None, disable=False, blank_stock=None):
    """The hook on the live spec: an S5 record dict through check_sketch.record_allocation, judged by alloc_check.
    drop: a member the checks module's allocation() leaves out; disable: ALLOC_B (the hook call deleted)."""
    cs = _cs()
    P, spec = Params(), load_spec(S5_SPEC)
    smod = _c5()
    ctx = sc.Ctx(P=P, spec=spec, figs={}, view=spec["view"])
    ctx.records_dir = SK
    def lst(c):
        out = [a for a in smod.allocation(c) if a["member"] != drop]
        for a in out:
            if a["member"] == blank_stock:
                a["stock"] = ""
        return out
    mod = smod if drop is None and blank_stock is None else types.SimpleNamespace(allocation=lst)
    hook_d = {"sketch": "s5", "rev": 0}
    hook = cs.record_allocation
    g = hook.__globals__   # the flag in the namespace the hook reads (one module object per worker is not assumed)
    old = g["ALLOC_B"]
    g["ALLOC_B"] = disable
    try:
        hook(hook_d, mod, ctx)
    finally:
        g["ALLOC_B"] = old
    rec = g["attach_allocation"]({"sketch": "s5", "rev": 0}, hook_d)   # the run_sketch copy site (FIX 3)
    return g["alloc_check"](spec, rec)


def alloc_z():
    """Live spec: the record carries allocation, one entry per spec member (76; rail_c, carriage_c, ring_ear_c among them)."""
    return _alloc()


def alloc_b1():
    """Hook call deleted (ALLOC_B): the record has no allocation field."""
    return _alloc(disable=True)


def alloc_b2():
    """One member dropped from the hook's list: bracket_guide_c."""
    return _alloc(drop="bracket_guide_c")


def alloc_b3():
    """FIX 1 (U19): carriage_a's stock blank in the hook list (lacks member or stock; absent from the members)."""
    return _alloc(blank_stock="carriage_a")


# ---------------------------------------------------------------- FIX 1: one plant per uncovered branch

def s5_1_b3():
    """U1: an on_hand entry whose source oh_999_1 is no bar row."""
    sp = _spec()
    sp["allocation"].append({"member": "plant_x", "class": "on_hand", "stock": "30-6060 on hand", "source": "oh_999_1", "cut": 100, "rows": []})
    return s5_ctx(sp)


def s5_2_b4():
    """U2, U6: bracket_guide_a's entry twice; a held member plant_x outside scope."""
    sp = _spec()
    sp["allocation"].append(copy.deepcopy(next(a for a in sp["allocation"] if a["member"] == "bracket_guide_a")))
    sp["allocation"].append({"member": "plant_x", "class": "held", "stock": "held, no stock on file", "source": "none", "cut": None, "rows": []})
    return s5_ctx(sp)


def s5_2_b5():
    """U3, U5: the piece base_frame/end_2 and the no-row member home_switch_b/bracket dropped."""
    sp = _spec()
    sp["allocation"] = [a for a in sp["allocation"] if a["member"] not in ("base_frame/end_2", "home_switch_b/bracket")]
    return s5_ctx(sp)


def s5_2_b6():
    """U8: frame_upper_b's one-tube premise with lower and upper swapped (rows not contiguous)."""
    sp = _spec()
    pr = next(p for p in sp["s5_checks"]["S5-2"]["one_tube_premise"] if p["member"] == "frame_upper_b")
    pr["lower"], pr["upper"] = pr["upper"], pr["lower"]
    return s5_ctx(sp)


def s5_2_b7():
    """U9: the segment row seg_base_frame_end_1 removed from the spec (and so from the drawing)."""
    sp = _spec()
    sp["features"] = [r for r in sp["features"] if r["id"] != "seg_base_frame_end_1"]
    return s5_ctx(sp)


def s5_3_b3():
    """U10, U11, U12: base_frame/rail_1 agree icd.footprint_x + 1; bracket_guide_a rip profile.height; a fourth column
    frame_upper_d on tube length 1."""
    sp = _spec()
    next(a for a in sp["allocation"] if a["member"] == "base_frame/rail_1")["agree"] = "icd.footprint_x + 1"
    next(a for a in sp["allocation"] if a["member"] == "bracket_guide_a")["rip"] = "profile.height"
    sp["allocation"].append({"member": "frame_upper_d", "class": "bought_raw", "table": None, "stock": "steel tube 60 x 60 x 4, bought",
                             "source": "tube length 1 (stockmap.tube_length)", "source_length": "stockmap.tube_length",
                             "cut": "stockmap.column_length", "rows": []})
    return s5_ctx(sp)


def s5_3_b4():
    """U13: the leftover left_oh_728_1 drawn 5 long."""
    return s5_ctx(left_dx={"left_oh_728_1": 5.0})


def s5_4_b3():
    """U15 to U18: a sheet copy with row 2 part, row 4 stock thickness, row 6 qty and row 7 size number count changed."""
    sp = _spec()
    src = find_root() / sp["s5_checks"]["S5-4"]["sheet"]
    t = src.read_text(encoding="utf-8")
    for a, b in (("| 2 | Column-top stub (inside the tie ring box) |", "| 2 | Column top stub (inside the tie ring box) |"),
                 ("| 4 | Tie ring inner web | 1 | Steel strip 3 thick |", "| 4 | Tie ring inner web | 1 | Steel strip 4 thick |"),
                 ("| 6 | Foot plate, columns a and b | 2 |", "| 6 | Foot plate, columns a and b | 3 |"),
                 ("| 220 (x) x 130 (y) |", "| 220 (x) x 130 (y) x 10 |")):
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    ctx = s5_ctx(sp)
    dst = _own_dir(ctx, "s5_4_b3_") / src.name
    dst.write_text(t, encoding="utf-8")
    ctx.blockout_path = dst
    return ctx


# ---------------------------------------------------------------- H-S5-1: K4 on the labelled S5 drawing

def k4_s5_z():
    """Every labelled row printed by sketch_common.label_text (string-subscript expr labels included) and the figure note."""
    return s5_ctx(labels=True)


def k4_s5_b():
    """oh_1540_1's label printing 1504 for 1540."""
    return s5_ctx(labels=True, label_plant=("oh_1540_1", "1540", "1504"))


# ---------------------------------------------------------------- H-S5-2: K3 on the table Axes

def k3_t_z():
    """The table Axes drawn as a table (axis off, no grids, no (mm) labels) at its FIGURE_LAYOUTS["s5"] rectangle."""
    return s5_ctx()


def k3_t_b():
    """The table Axes at INSET_RECT (no s5 layout), over the bars."""
    return s5_ctx(layout=None)


# ---------------------------------------------------------------- S5-5: label layout on the script drawing (1.6 (h) r2)
# M1 s5r1 F1 to F3 (docs/sketches/wip/s5_visual_gate_r1.md) as a predicate (rule (h)). Z is the live s5_stock_map.py
# build; each B plants the r1 error on that build (B1 F1, B2 and B3 F2, B4 F3).

def _script():
    cs = _cs(required=False)
    if cs is not None:
        return cs.load_module(SK / "s5_stock_map.py", "s5_script")
    import s5_stock_map
    return s5_stock_map


def s5_script_ctx():
    P = Params()
    spec = load_spec(S5_SPEC)
    stack = check_stack.evaluate_spec(P, spec)
    script = SK / "s5_stock_map.py"
    figs = _script().build(P, spec, stack)
    ctx = sc.Ctx(P=P, spec=spec, figs=figs, stack=stack, view=spec["view"], script_paths=[script],
                 overlay_path=P.overlay_path, check_stack_path=SK / "check_stack.py")
    ctx.records_dir = SK
    return ctx


def _text(ax, gid):
    return next(t for t in ax.texts if t.get_gid() == gid)


def _bar_y(ctx, rid):
    ax = _main_ax(ctx)
    a = next(p for p in ax.patches if p.get_gid() == rid)
    return a.get_y(), a.get_width(), a.get_height()


def s5_5_z():
    """The live s5_stock_map.py build (r2)."""
    return s5_script_ctx()


def s5_5_b1():
    """F1 (r1): the rail_1 leader ends on the fill top edge, a quarter of profile.height inside oh_644_1, from the right."""
    ctx = s5_script_ctx()
    ax = _main_ax(ctx)
    P = ctx.P
    yb, L, h = _bar_y(ctx, "oh_644_1")
    t = _text(ax, "label:seg_base_frame_rail_1")
    t.xy = (L - L / 2 / 2 / 2, yb + h - P.get("profile.height") / 2 / 2)
    return ctx


def s5_5_b2():
    """F2 (r1): the kerf label right under the arm label, its box touching the arm block (paragraph spacing)."""
    ctx = s5_script_ctx()
    ax = _main_ax(ctx)
    fig = ax.figure
    r = fig.canvas.get_renderer()
    arm = _text(ax, "label:seg_bracket_guide_a")
    kerf = _text(ax, "label:callout_kerf")
    inv = ax.transData.inverted()
    for t in (arm, kerf):
        t.update_positions(r)
    from matplotlib.text import Text
    ea = inv.transform(Text.get_window_extent(arm, r))
    ek = inv.transform(Text.get_window_extent(kerf, r))
    x, y = kerf.get_position()
    kerf.set_position((x, y + (ea[0][1] - ek[1][1])))
    return ctx


def s5_5_b3():
    """F2 (r1): the callout leader ends at the bar's bottom-left corner, x 0, where there is no cut."""
    ctx = s5_script_ctx()
    ax = _main_ax(ctx)
    ln = next(l_ for l_ in ax.lines if l_.get_gid() == "callout_kerf")
    xs, ys = list(ln.get_xdata()), list(ln.get_ydata())
    xs[0] = 0.0
    xs[1] = 0.0
    ln.set_data(xs, ys)
    return ctx


def s5_5_b4():
    """F3 (r1): the key note wrapped by the r1 rule (room to the right spine, no clearance)."""
    ctx = s5_script_ctx()
    ax = _main_ax(ctx)
    mod = _script()
    r = ax.figure.canvas.get_renderer()
    t = _text(ax, "note:key")
    room = ax.get_window_extent(r).x1 - ax.transData.transform([(0, 0)])[0][0]
    t.set_text(t.raw)
    w = t.get_window_extent(r).width
    t.set_text(mod.wrap(t.raw, int(len(t.raw) * room / w) - 1))
    return ctx
