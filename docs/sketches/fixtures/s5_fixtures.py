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
"""
import copy
import sys
import tempfile
import types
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


# ---------------------------------------------------------------- the faithful drawing

def draw_s5(P, spec, bar_dx=None, seg_dx=None, skip_table=()):
    """The S5 figure drawn faithfully from the keys. Plants: bar_dx {bar row: mm added to its drawn length}; seg_dx
    {segment row: mm added to its drawn cut}; skip_table: bought_table ids not written."""
    bar_dx, seg_dx = bar_dx or {}, seg_dx or {}
    fig, ax = sc.setup_figure(spec["view"], title="S5 fixture, on-hand 30-6060 stock map", insets=spec.get("insets"))
    tab = next(a for a in fig.axes if getattr(a, "sketch_axes", None) == TABLE)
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
            sc.draw(r["id"], Rectangle((_ev(P, lo["from"]), y[lo["bar_row"]]), _ev(P, lo["length"]), h, fill=False, hatch="//"), ax)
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
    d = Path(tempfile.mkdtemp(prefix="s5_2_b2_"))
    dst = d / "step2_lift_decision.md"
    dst.write_text("".join(lines), encoding="utf-8")
    sp["s5_checks"]["S5-2"]["step2_record"]["path"] = str(dst)
    return s5_ctx(sp)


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
    d = Path(tempfile.mkdtemp(prefix="s5_4_b1_"))
    dst = d / src.name
    dst.write_text(t.replace("| 1965.40 long", "| 1975.40 long", 1), encoding="utf-8")
    ctx = s5_ctx(sp)
    ctx.blockout_path = dst
    return ctx


def s5_4_b2():
    """Bought-table row hld_l34 not written in the table inset (drawn branch)."""
    return s5_ctx(skip_table=("hld_l34",))


# ---------------------------------------------------------------- ALLOC (allocation hook)

def _alloc(drop=None, disable=False):
    """The hook on the live spec: an S5 record dict through check_sketch.record_allocation, judged by alloc_check.
    drop: a member the checks module's allocation() leaves out; disable: ALLOC_B (the hook call deleted)."""
    cs = _cs()
    P, spec = Params(), load_spec(S5_SPEC)
    smod = _c5()
    ctx = sc.Ctx(P=P, spec=spec, figs={}, view=spec["view"])
    ctx.records_dir = SK
    mod = smod if drop is None else types.SimpleNamespace(allocation=lambda c: [a for a in smod.allocation(c) if a["member"] != drop])
    rec = {"sketch": "s5", "rev": 0}
    hook = cs.record_allocation
    g = hook.__globals__   # the flag in the namespace the hook reads (one module object per worker is not assumed)
    old = g["ALLOC_B"]
    g["ALLOC_B"] = disable
    try:
        hook(rec, mod, ctx)
    finally:
        g["ALLOC_B"] = old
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
