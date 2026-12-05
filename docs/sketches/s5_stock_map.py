"""S5 stock map (contributor gameplan (sean) detail 1.6; spec s5_spec.yaml, signed at 1.6 (b) and re-signed at 1.6 (c);
STOP S5-0 rulings, Design Note 53). View `stock`: one figure, two Axes.

Axes main: every on-hand 30-6060 bar of stock.on_hand to scale (x along the bar, y the profile height, so the rip reads
to scale), in stock.on_hand order, longest at the top, at pitch stock_figure.bar_pitch. Every bar is an outline (black
when a piece is cut from it, grey when unused); a piece cut from it is a filled segment (orange when its allocation entry
carries a simpler-stock flag), the leftover is hatched "//", the rip offcut is cross-hatched, the saw cuts are ticks at
the kerf centres (sub-artist <bar>:ticks) and the kerf callout is drawn in the own-artist form, one end on the bar it
names (Designer 1.6 (a) section 6; re-sign NOTE: allocated solid, leftover hatched, unused outline). Labels are leader
annotations (gid label:<id>) printed from the keys by sketch_common.label_text, laid out per place_labels (1.6 (h) r2,
S5-5); offsets are px at the saved scale (rule (l) text clearance sketch_common.TEXT_LABEL_CLEAR_PX), converted to mm
once the Axes limits are set.

Axes bought_table (spec inset, table: true): one text row per spec bought_table entry (gid note:bought_table:<id>):
part, stock, qty (the count of allocation entries naming the row, never a literal), finished size (size_text, every
{expression:fmt} field evaluated from the keys; a vendor-cut row prints the cut its allocation evaluates), shop note
(rough, with rough_expr evaluated).

Every length comes from the keys through the loader (sketch_loader.Params, check_stack.eval_expr on the spec
expressions; the rail cut through checks_s5.evaluate_allocation, from_row on s6_spec.yaml).

  python s5_stock_map.py [--rev k]   writes s5_stock_map_r<k>.png to wip/
"""
import argparse
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import check_stack  # noqa: E402
import checks_s5  # noqa: E402
import sketch_common as sc  # noqa: E402
from sketch_loader import Params, load_spec, output_path  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402
from matplotlib.text import Text  # noqa: E402

MAIN = "main"
TABLE = "bought_table"
INK = "black"
UNUSED = "grey"
PIECE = "steelblue"
FLAGGED = "darkorange"
LEFT_HATCH = "//"
RIP_HATCH = "x"
FIELD = re.compile(r"\{([^{}:]+)(?::([^{}]*))?\}")
TABLE_HEAD = ("Part", "Stock", "Qty", "Finished size (mm, from the keys)", "Shop note")


def ev(P, e):
    return float(check_stack.eval_expr(str(e), P, {}))


def fill_fields(P, text):
    """Every {expression:fmt} field of a spec text, evaluated on the keys (check_stack.eval_expr)."""
    return FIELD.sub(lambda m: format(ev(P, m.group(1)), m.group(2) or "g"), str(text))


# ---------------------------------------------------------------- the bars Axes

def draw_bars(ax, P, spec, alloc):
    """Bars, segments, leftover, rip offcut, ticks; returns {bar row: y of its bottom edge}, the bar rows in order, the
    pitch, the profile height and the top inset of a full-height piece. A piece of full profile height (a segment with no
    `height`, the leftover) is drawn from the bar bottom to a quarter of the profile height below its top, so the bar
    outline reads above it and a label can end on the bar's own edge there; x extents are the cut lengths."""
    oh = P.get("stock.on_hand")
    h = P.get("profile.height")
    inset = h / 2 / 2
    pitch = ev(P, spec["stock_figure"]["bar_pitch"])
    feats = spec.get("features") or []
    bars = [r for r in feats if r.get("kind") == "bar"]
    y = {r["id"]: -i * pitch for i, r in enumerate(bars)}
    flagged = {a["member"] for a in alloc if a.get("flag")}
    top = sc.LEADER_ZORDER / 2   # bar outlines above the piece fills
    for r in bars:
        L = float(oh[r["bar"]["entry"]]["length"])
        sc.draw(r["id"], Rectangle((0, y[r["id"]]), L, h, fill=False, edgecolor=UNUSED if r.get("unused") else INK,
                                   linewidth=1, zorder=top), ax)
        tk = r.get("ticks")
        if tk:   # one tick per saw cut, at the kerf centre
            n, tp, kerf = int(P.get(tk["count"])), ev(P, tk["pitch"]), P.get("stockmap.kerf")
            for k in range(1, n + 1):
                x = k * tp - kerf / 2
                sc.draw(f"{r['id']}:ticks", Line2D([x, x], [y[r["id"]], y[r["id"]] + h], color=INK, linewidth=1, zorder=top), ax)
    segs = {}
    for r in feats:
        if r.get("kind") == "segment":
            sg = r["segment"]
            x0, L = ev(P, sg.get("from", 0)), ev(P, sg["cut"])
            hh = ev(P, sg["height"]) if sg.get("height") else h - inset
            segs[r["id"]] = (x0, L)
            sc.draw(r["id"], Rectangle((x0, y[sg["bar_row"]]), L, hh, facecolor=FLAGGED if sg["member"] in flagged else PIECE,
                                       edgecolor=INK, linewidth=0.5), ax)
        elif r.get("kind") == "leftover":
            lo = r["leftover"]
            sc.draw(r["id"], Rectangle((ev(P, lo["from"]), y[lo["bar_row"]]), ev(P, lo["length"]), h - inset, fill=False,
                                       hatch=LEFT_HATCH, edgecolor=INK, linewidth=0.5), ax)
    for r in feats:
        if r.get("kind") == "offcut":
            oc = r["offcut"]
            xs = [segs[s] for s in oc["of"]]
            x0, x1 = min(a for a, _ in xs), max(a + b for a, b in xs)
            sc.draw(r["id"], Rectangle((x0, y[oc["bar_row"]] + ev(P, oc["z_from"])), x1 - x0, ev(P, oc["height"]), fill=False,
                                       hatch=RIP_HATCH, edgecolor=INK, linewidth=0.5), ax)
    return y, bars, pitch, h, inset, segs


def px_per_mm(ax):
    ax.apply_aspect()
    a, b = ax.transData.transform([(0, 0), (1, 0)])
    return abs(b[0] - a[0])


def annotate(ax, P, spec, row, xy, xyt, ha, text=None, first_line=False):
    """A label annotation (gid label:<row>) from text position xyt to anchor xy, one straight leader ('-'). first_line:
    xyt is the centre of the first line of a several-line text and the leader leaves from it."""
    text = text or sc.label_text(row, P, spec=spec)
    n = len(text.splitlines())
    va, ry = ("top", 1 - 0.5 / n) if first_line else ("center", 0.5)
    if first_line:
        probe = ax.text(0, 0, text, fontsize=sc.LABEL_FONTSIZE)
        r_ = ax.figure.canvas.get_renderer()
        e = ax.transData.inverted().transform(probe.get_window_extent(r_))
        probe.remove()
        xyt = (xyt[0], xyt[1] + (e[1][1] - e[0][1]) / n / 2)
    t = ax.annotate(text, xy=xy, xytext=xyt, fontsize=sc.LABEL_FONTSIZE, ha=ha, va=va,
                    zorder=sc.LEADER_ZORDER, annotation_clip=False,
                    arrowprops=sc._leader_arrowprops({"arrowstyle": "-", "linewidth": 0.5, "color": INK,
                                                      "relpos": (0 if ha == "left" else 1, ry)}))
    t.set_gid(f"label:{row['id']}")
    return t


def place_labels(ax, P, spec, y, bars, pitch, h, inset, segs):
    """Leaders end on an edge of their row from outside the bar (S5-5 (a), M1 s5r1 F1); a piece label's leader ends on an
    edge the piece shares with its bar, which the spec's label_with makes the piece's own ink for K4 (p). Whole bars: the
    bar label left of x 0, its leader ending on the bar's left edge in the open quarter above the piece; the piece label
    right of the bar, a level leader ending on the piece's right end. The cut bar (the bar a callout names): its bar label
    right of the bar, its leader ending on the bar's right edge in the open quarter; the leftover label right of the bar,
    a level leader ending on the leftover's right end; the rows at its left end (arm, rip offcut) labelled left of x 0,
    ending on their left edges; the kerf label left of x 0 below the arm label, at the end of the callout leader, which
    leaves the first tick's bottom end straight down into the gap under the bar (own-artist form, S5-5 (b), F2). Label
    texts stacked in one column sit one text line apart at least (S5-5 (b)). Offsets are px at the saved scale (rule (l)
    clearance TEXT_LABEL_CLEAR_PX; pad, two of them). Returns the artists placed (texts and the callout leader)."""
    rows = {r["id"]: r for r in spec.get("features") or []}
    oh = P.get("stock.on_hand")
    k = px_per_mm(ax)
    pad = sc.TEXT_LABEL_CLEAR_PX * 2 / k
    clear = (sc.TEXT_LABEL_CLEAR_PX + sc.TEXT_TOL_PX * 2) / k
    tol = sc.TEXT_TOL_PX * 2 / k
    probe = ax.text(0, 0, "30-6060 (mm)", fontsize=sc.LABEL_FONTSIZE)
    th = probe.get_window_extent(ax.figure.canvas.get_renderer()).height / 2 / k   # half a text line, mm
    probe.remove()
    gap = pitch - h
    placed = []
    rnd = ax.figure.canvas.get_renderer()
    inv = ax.transData.inverted()
    claimed = []   # y intervals (mm) of texts left of x 0

    def box(t):   # the text box, leader excluded (positions updated first)
        t.update_positions(rnd)
        e = inv.transform(Text.get_window_extent(t, rnd))
        return e[0][1], e[1][1]

    def left(t):
        claimed.append(box(t))
        return t

    def mine_of(b):
        return [r for r in rows.values() if r.get("label") and r.get("kind") in ("segment", "leftover", "offcut", "callout")
                and r[r["kind"]]["bar_row"] == b["id"]]

    def mid(lo, hi):
        return level(ax, lo, hi, near=(lo + hi) / 2)

    order = sorted(bars, key=lambda b: not any(r["kind"] == "callout" for r in mine_of(b)))   # the cut bar first
    for b in order:
        L = float(oh[b["bar"]["entry"]]["length"])
        yb = y[b["id"]]
        mine = mine_of(b)
        cut = any(r["kind"] == "callout" for r in mine)
        y_piece = mid(yb, yb + h - inset)   # level of a full-height piece's leader (its right end)
        if cut:   # the cut bar: right of the bar, two text lines above the leftover label (one line clear)
            placed.append(annotate(ax, P, spec, b, (L, yb + h - inset / 2), (L + pad, y_piece + th * 2 * 2 + tol), "left"))
        else:
            lo_, hi_ = yb + h - th - clear, yb + h + th + clear
            if b.get("unused") and any(a < hi_ and c > lo_ for a, c in claimed):   # left column taken: right edge
                placed.append(annotate(ax, P, spec, b, (L, yb + h / 2), (L + pad, yb + h), "left"))
            else:
                placed.append(left(annotate(ax, P, spec, b, (0, yb + h - inset / 2), (-pad, yb + h), "right")))
        arm = None
        for r in mine:
            kd = r["kind"]
            if kd == "leftover" or kd == "segment" and not r["segment"].get("height"):
                lo = r[kd]
                x1 = ev(P, lo.get("from", 0)) + ev(P, lo["length"] if kd == "leftover" else lo["cut"])
                placed.append(annotate(ax, P, spec, r, (x1, y_piece), (L + pad, y_piece), "left"))
            elif kd == "segment":   # a part-height piece at the bar's left end: a level leader to its left edge
                x0, w = segs[r["id"]]
                ya = mid(yb, yb + ev(P, r["segment"]["height"]))
                txt = sc.label_text(r, P, spec=spec)
                arm = left(annotate(ax, P, spec, r, (x0, ya), (-pad, ya), "right",
                                    text=wrap(txt, len(txt) / 2 - len(txt) / 2 / 2 / 2)))
                placed.append(arm)
            elif kd == "offcut":   # to the rip's left edge, the text one line clear above the arm label
                oc = r["offcut"]
                xs = [segs[s] for s in oc["of"]]
                x0 = min(a for a, _ in xs)
                z0, zh = ev(P, oc["z_from"]), ev(P, oc["height"])
                yr = mid(yb + z0, yb + z0 + zh)
                yt = max(yr, box(arm)[1] + th * 2 + th + tol) if arm is not None else yr
                placed.append(left(annotate(ax, P, spec, r, (x0, yr), (-pad, yt), "right")))
            else:   # callout, own-artist form: down from the first tick's bottom end, then left past x 0
                xt = P.get("stockmap.arm_length") + P.get("stockmap.kerf") / 2
                ym = yb - gap / 2
                xe = -sc.TEXT_LABEL_CLEAR_PX / 2 / k
                placed.append(sc.draw(r["id"], Line2D([xt, xt, xe], [yb, ym, ym], color=INK, linewidth=0.5), ax))
                yt = min(ym, box(arm)[0] - th * 2 - th - tol) if arm is not None else ym
                placed.append(left(annotate(ax, P, spec, r, (xe, ym), (-pad, yt), "right")))
    return placed


def level(ax, lo, hi, low=True, near=None):
    """The lowest (low) or highest level in [lo, hi], or the one nearest `near` when given, at least the rule (l) distance
    D (collinear_scale) plus one text tolerance from every y gridline of ax (major and minor tick locations); else the
    level farthest from them."""
    locs = sorted(list(ax.yaxis.get_majorticklocs()) + list(ax.yaxis.get_minorticklocs()))
    D = sc.collinear_scale(ax)[0] + sc.TEXT_TOL_PX / px_per_mm(ax)
    edges = [lo, hi, (lo + hi) / 2] + [g + s * D for g in locs for s in (-1, 1)]
    ok = [c for c in edges if lo <= c <= hi and min(abs(c - g) for g in locs) >= D - sc.TOL_Z]
    if not ok:
        return off_grid(ax, lo, hi)
    if near is not None:
        return min(ok, key=lambda c: abs(c - near))
    return min(ok) if low else max(ok)


def off_grid(ax, lo, hi):
    """The level in [lo, hi] farthest from every y gridline (major and minor tick locations) of ax."""
    locs = list(ax.yaxis.get_majorticklocs()) + list(ax.yaxis.get_minorticklocs())
    cands = sorted(set([lo, hi] + [(a + b) / 2 for a, b in zip(sorted(locs), sorted(locs)[1:])]))
    cands = [c for c in cands if lo <= c <= hi] or [(lo + hi) / 2]
    return max(cands, key=lambda c: min(abs(c - g) for g in locs))


def wrap(s, limit):
    """s broken at its separators ("; ", then ", ", then a space) into lines of at most limit characters where it can."""
    out, cur = [], ""
    for tok in re.split(r"(?<=; )|(?<=, )|(?<= )", s):
        if cur and len(cur) + len(tok) > limit:
            out.append(cur.rstrip())
            cur = ""
        cur += tok
    return "\n".join(out + [cur.rstrip()])


def figure_notes(ax, P, spec, y_bottom, pitch, h):
    """Figure note (gid note:figure_note) and the key to the bar marks (gid note:key), below the last bar, wrapped to the
    Axes width."""
    flags = "; ".join(f"{f['id']}: {', '.join(f['members'])}" for f in spec.get("simpler_stock_flags") or [])
    key = (f"key: outline = on-hand 30-6060 bar, {P.get('profile.height'):.0f} tall to scale (grey: unused); filled = piece cut "
           f"from it, length to scale (a full-height piece is drawn to a quarter of the profile height below the bar top so the "
           f"bar outline reads; ripped pieces to scale); orange = simpler-stock flag, Step 4a list ({flags}); hatched "
           f"{LEFT_HATCH} = leftover after kerfs; cross-hatched = rip offcut, scrap; ticks = saw cuts at the kerf centre "
           f"(stockmap.kerf {P.get('stockmap.kerf'):g}, ASSUMED); bought stock in the table below")
    t1 = ax.text(0, y_bottom - (pitch - h), key, fontsize=sc.LABEL_FONTSIZE, ha="left", va="top", gid="note:key")
    t2 = ax.text(0, y_bottom - (pitch - h), spec["figure_note"], fontsize=sc.LABEL_FONTSIZE, ha="left", va="top", gid=sc.NOTE_GID)
    t1.raw, t2.raw = key, spec["figure_note"]
    return t1, t2


def rewrap(ax, notes):
    """Each note wrapped to the room from x 0 to the Axes' right edge less the rule (l) clearance TEXT_LABEL_CLEAR_PX, at
    the current limits: the line limit drops one character at a time until the text box ends inside (S5-5 (c), M1 s5r1
    F3)."""
    r = ax.figure.canvas.get_renderer()
    edge = ax.get_window_extent(r).x1 - sc.TEXT_LABEL_CLEAR_PX
    room = edge - ax.transData.transform([(0, 0)])[0][0]
    for t in notes:
        t.set_text(t.raw)
        n = int(len(t.raw) * room / t.get_window_extent(r).width)
        while n > 1:
            t.set_text(wrap(t.raw, n))
            if t.get_window_extent(r).x1 <= edge:
                break
            n -= 1


# ---------------------------------------------------------------- the bought-stock table Axes

def table_cells(P, spec, alloc):
    """[(row id, [part, stock, qty, size, note])] per spec bought_table entry."""
    out = []
    for t in spec.get("bought_table") or []:
        mine = [a for a in alloc if a.get("table") == t["id"]]
        size = fill_fields(P, t.get("size_text", ""))
        cuts = sorted({a["cut_mm"] for a in mine if a["cut_mm"] is not None})
        if cuts and not FIELD.search(str(t.get("size_text", ""))):   # vendor cut: the evaluated cut (from_row)
            size = f"{', '.join(f'{c:.2f}' for c in cuts)} ({size})"
        note = str(t.get("rough", ""))
        for name, e in (t.get("rough_expr") or {}).items():
            note += f"; {name.replace('_', ' ')} {ev(P, e):.2f}"
        hold = f" (hold l.{t['hold_line']})" if t.get("hold_line") is not None and "hold l." not in note else ""
        out.append((t["id"], [t["part"], t["stock"], str(len(mine)), size, note + hold]))
    return out


def two_lines(s):
    """s broken once, at the separator nearest its middle ("; ", ", ", " (", then a space)."""
    if "\n" in s:
        return s
    for sep in ("; ", ", ", " (", " "):
        cut = [m.start() for m in re.finditer(re.escape(sep), s)]
        if cut:
            c = min(cut, key=lambda q: abs(q - len(s) / 2))
            if sep == " (":
                return s[:c] + "\n(" + s[c + len(sep):]
            return s[:c] + sep.rstrip() + "\n" + s[c + len(sep):]
    return s


def draw_table(tab, P, spec, alloc):
    tab.set_xlabel("")
    tab.set_ylabel("")
    tab.axis("off")
    fig = tab.figure   # equal aspect kept (K4 rule (l) premise): data units are the rectangle's px, so the box fills it
    pos = tab.get_position(original=True)
    tab.set_xlim(0, pos.width * fig.get_figwidth() * fig.dpi)
    tab.set_ylim(0, pos.height * fig.get_figheight() * fig.dpi)
    tab.apply_aspect()
    rows = table_cells(P, spec, alloc)
    n = len(rows) + 1
    fs = sc.LABEL_FONTSIZE
    r = tab.figure.canvas.get_renderer()
    wax = tab.get_window_extent(r).width
    texts = []
    for j, cells in enumerate([("head", list(TABLE_HEAD))] + rows):
        gid = "note:bought_table_head" if j == 0 else f"note:bought_table:{cells[0]}"
        yy = 1 - (j + 0.5) / n
        texts.append([tab.text(0, yy, c, transform=tab.transAxes, fontsize=fs, ha="left", va="center", gid=gid,
                               fontweight="bold" if j == 0 else "normal") for c in cells[1]])
    least = sc.TEXT_LABEL_CLEAR_PX * 2   # px between columns
    width = lambda i: max(row[i].get_window_extent(r).width for row in texts)  # noqa: E731
    for _ in range(sum(len(row) for row in texts)):   # the widest cell of the widest column on two lines, until the row fits
        widths = [width(i) for i in range(len(TABLE_HEAD))]
        if sum(widths) + least * (len(widths) - 1) <= wax:
            break
        i = widths.index(max(widths))
        cell = max((row[i] for row in texts), key=lambda c: c.get_window_extent(r).width)
        cell.set_text(two_lines(cell.get_text()))
    widths = [width(i) for i in range(len(TABLE_HEAD))]
    gap = (wax - sum(widths)) / (len(widths) - 1) if len(widths) > 1 else 0.0
    x = 0.0
    for i, w in enumerate(widths):
        for row in texts:
            row[i].set_x(x / wax)
        x += w + gap
    for j in range(n + 1):   # rules between the rows (untagged: not a part line)
        tab.plot([0, 1], [1 - j / n] * 2, transform=tab.transAxes, color=UNUSED, linewidth=0.5)
    return gap


# ---------------------------------------------------------------- build

def build(P, spec, stack):
    """check_sketch.py entry point: {stock_figure name: Figure}."""
    alloc = checks_s5.evaluate_allocation(P, spec)
    n_bars = sum(1 for r in spec.get("features") or [] if r.get("kind") == "bar")
    title = (f"S5 stock map: {n_bars} on-hand 30-6060 bars to scale, the pieces cut from them and the leftovers after kerfs; "
             f"bought stock in the table")
    fig, ax = sc.setup_figure(spec["view"], title=title, insets=spec.get("insets"), layout=spec["sketch"])
    tab = next(a for a in fig.axes if getattr(a, "sketch_axes", None) == TABLE)
    y, bars, pitch, h, inset, segs = draw_bars(ax, P, spec, alloc)
    gap = pitch - h
    y_bottom = min(y.values())
    Lmax = max(float(e["length"]) for e in P.get("stock.on_hand"))
    notes = figure_notes(ax, P, spec, y_bottom, pitch, h)
    ax.set_xlim(-gap, Lmax + gap)
    ax.set_ylim(y_bottom - pitch, h + gap)
    placed = []
    for _ in range(sc.PLACER_PASSES):   # the label extents in mm depend on the scale, the scale on the limits
        for a in placed:
            a.remove()
        placed = place_labels(ax, P, spec, y, bars, pitch, h, inset, segs)
        k = px_per_mm(ax)
        r = fig.canvas.get_renderer()
        inv = ax.transData.inverted()
        ext = [inv.transform(t.get_window_extent(r)) for t in placed if hasattr(t, "get_text")]
        left = min(e[0][0] for e in ext)
        right = max(e[1][0] for e in ext)
        rewrap(ax, notes)
        note_h = max(t.get_window_extent(r).height for t in notes) / k
        key_h = notes[0].get_window_extent(r).height / k
        notes[1].set_y(y_bottom - gap - key_h - gap / 2)
        ax.set_xlim(min(-gap, left - gap), max(Lmax, right) + gap)
        ax.set_ylim(y_bottom - gap - key_h - gap / 2 - note_h - gap, h + gap)
    rewrap(ax, notes)
    draw_table(tab, P, spec, alloc)
    sc.finish_axes(ax)
    return {spec["stock_figure"]["name"]: fig}


def main(argv=None):
    ap = argparse.ArgumentParser(description="S5 stock map: write the stock-map PNG")
    ap.add_argument("--rev", type=int, default=1)
    a = ap.parse_args(argv)
    P = Params()
    spec = load_spec(HERE / "s5_spec.yaml")
    stack = check_stack.evaluate_spec(P, spec)
    out = []
    for name, fig in build(P, spec, stack).items():
        path = output_path(f"{name}_r{a.rev}.png")   # wip/ (sketch_loader output rule)
        fig.savefig(path, bbox_inches="tight")
        out.append(path)
    for p in out:
        print(p)
    return 0


if __name__ == "__main__":
    sys.exit(main())
