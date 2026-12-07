"""Block-out sheet check (Step 8.1).

Parses the cut-list table of a block-out sheet (section "## 1 Cut list") and checks
each row's part, qty, stock and finished size against values computed from the
layered parameters: params.yaml + docs/sketches/proposed_params.yaml +
research/quinn/sketch3d/proposed_overlay_12.3.yaml + proposed_overlay_12.4.yaml
(last wins), plus the rail ruling of Design Note 55 (3).

Also checks: rail runs pack into the ruled rail supply (six HGR15 1200); every
30-6060 row names an on-hand length from bom_stock_allocation.md "On hand" and
the pieces fit the stock; no retired part (base plate, column c foot plate
220 x 130, hexapod strut, park-pin block) is on the cut list; the banner is present.

Usage:
    python docs/blockout/blockout_check.py SHEET.md      exit 0 pass, 1 fail
    python docs/blockout/blockout_check.py --self-test   Z and B fixtures
"""
import math
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
LAYERS = [
    ROOT / "params.yaml",
    ROOT / "docs/sketches/proposed_params.yaml",
    ROOT / "research/quinn/sketch3d/proposed_overlay_12.3.yaml",
    ROOT / "research/quinn/sketch3d/proposed_overlay_12.4.yaml",
]
STOCK_MD = ROOT / "bom_stock_allocation.md"
FIXTURES = Path(__file__).resolve().parent / "fixtures"

BANNER = "CONCEPT: BLOCK-OUT ONLY. NOT FOR MACHINING."
RAILS_RULED = 6          # Design Note 55 (3): six HGR15 1200 (four kit, two bought), DECLARED
KERF = 3.0               # saw kerf, ASSUMED (Quinn 12.4 stock fit uses kerf 3)
TOL = 0.011              # size match tolerance, mm (values quoted to 2 dp)


# ---------------------------------------------------------------- parameters
def load_layers():
    merged = {}
    for path in LAYERS:
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        for group, keys in data.items():
            if not isinstance(keys, dict):
                continue
            g = merged.setdefault(group, {})
            for key, entry in keys.items():
                if isinstance(entry, dict) and "value" in entry:
                    g[key] = entry["value"]
    return merged


def val(p, dotted):
    group, key = dotted.split(".", 1)
    try:
        return p[group][key]
    except KeyError:
        raise SystemExit(f"blockout_check: key {dotted} not found in the layered params")


def sind(a):
    return math.sin(math.radians(a))


def cosd(a):
    return math.cos(math.radians(a))


def expected_rows(p):
    """Each expected cut-list row, computed from the layered keys."""
    w = val(p, "profile.width")
    r = val(p, "frame_upper.radius")
    angles = val(p, "jackscrew.angle")                 # [b 30, a 150, c 270]
    n_col = len(angles)
    foot_t = val(p, "frame_upper.foot_plate_thickness")
    foot_x = val(p, "frame_upper.foot_plate_x")
    foot_y = val(p, "frame_upper.foot_plate_y")
    tie_z = val(p, "frame_upper.top_tie_z")
    plate_t = val(p, "base.plate_thickness")
    box_h = val(p, "frame_upper.tie_box_height")
    fl_t = val(p, "frame_upper.tie_flange_thickness")
    web_t = val(p, "frame_upper.tie_web_thickness")
    r_in = val(p, "frame_upper.tie_plate_r_in")
    r_out = val(p, "frame_upper.tie_plate_r_out")
    # recompute the derived overlay keys; a stale overlay value is a failure of the source
    consist = []
    r_out_calc = r + w / 2 + 6
    consist.append(("frame_upper.tie_plate_r_out", r_out, r_out_calc))
    end_r = val(p, "base.member_end_r")
    consist.append(("base.member_end_r", end_r, r + foot_y / 2))
    a1 = angles[1]                                      # column a radial, 150
    back = val(p, "base.node_member_back")
    back_calc = w / 2 * (1 + sind(a1)) / (0 - cosd(a1)) + val(p, "base.node_bracket_leg") + 13
    consist.append(("base.node_member_back", back, back_calc))
    c_len = back + end_r
    s_long = (-w / 2 + (w / 2) * sind(a1)) / cosd(a1)   # mitre face on C's side face x = -w/2
    s_short = (-w / 2 - (w / 2) * sind(a1)) / cosd(a1)
    ab_long = end_r - s_long
    ab_short = end_r - s_short
    sep = abs((a1 - angles[2]) % 180)                   # angle between A's axis and C's axis line
    sep = min(sep, 180 - sep)
    mitre = 90 - sep                                    # saw angle from square
    members = val(p, "frame.members")
    m_by_id = {m["id"]: m for m in members}
    consist.append(("frame.members C cut_mm", m_by_id["C"]["cut_mm"], c_len))
    consist.append(("frame.members A/B cut_mm", m_by_id["A/B"]["cut_mm"], ab_long))
    stroke = val(p, "guide.stroke")
    over = val(p, "jackscrew.top_stop_overtravel")
    margin = val(p, "guide.rail_end_margin")
    carr = val(p, "guide.carriage_length")
    span = val(p, "guide.stab_carriage_span")
    rail_up = val(p, "guide.rail_length")
    rail_lo = val(p, "guide.rail_length_low")
    consist.append(("guide.rail_length", rail_up,
                    stroke + over + val(p, "guide.lift_block_count") * carr + 2 * margin))
    consist.append(("guide.rail_length_low", rail_lo, stroke + over + span + 2 * margin))
    pad = val(p, "base.floor_pad")
    node = val(p, "base.stand_node_size")
    ply = val(p, "base.plywood")
    col_len = tie_z - plate_t - foot_t
    web_h = box_h - 2 * fl_t
    dev_in = 2 * math.pi * (r_in + web_t / 2)
    dev_out = 2 * math.pi * (r_out - web_t / 2)

    def thick(t):
        return rf"\b{fmt(t)} thick"

    rows = [
        dict(id="column", qty=n_col, stock=r"60 x 60 x 4", primary=[col_len], src="top_tie_z"),
        dict(id="stub", qty=n_col, stock=r"60 x 60 x 4", primary=[web_h], src="tie_box_height"),
        dict(id="tie_flange", qty=2, stock=thick(fl_t), primary=[2 * r_out, 2 * r_in],
             src="tie_plate_r_out"),
        dict(id="inner_web", qty=1, stock=thick(web_t), primary=[web_h, r_in, r_in + web_t],
             secondary=[(dev_in, 2.0)], src="tie_plate_r_in"),
        dict(id="outer_web", qty=1, stock=thick(web_t), primary=[web_h, r_out - web_t, r_out],
             secondary=[(dev_out, 2.0)], src="tie_plate_r_out"),
        dict(id="foot_plate", qty=n_col, stock=thick(foot_t), primary=[foot_y, foot_x],
             src="foot_plate_x"),
        dict(id="member_c", qty=1, stock=r"30-6060", primary=[c_len], cut=c_len, src="frame.members"),
        dict(id="member_ab", qty=2, stock=r"30-6060", primary=[ab_long, ab_short],
             secondary=[(mitre, TOL)], cut=ab_long, src="frame.members"),
        dict(id="floor_pad", qty=n_col, stock=thick(pad[2]), primary=[pad[0], pad[1]],
             src="base.floor_pad"),
        dict(id="stand_node", qty=1, stock=thick(node[2]), primary=[node[0], node[1]],
             src="stand_node_size"),
        dict(id="plywood", qty=1, stock=r"3/4 in", primary=[ply[0], ply[1]], src="base.plywood"),
        dict(id="rail_upper", qty=n_col, stock=r"HGR15", primary=[rail_up], rail=rail_up,
             src="guide.rail_length"),
        dict(id="rail_lower", qty=n_col, stock=r"HGR15", primary=[rail_lo], rail=rail_lo,
             src="guide.rail_length_low"),
    ]
    info = dict(col_len=col_len, web_h=web_h, dev_in=dev_in, dev_out=dev_out, c_len=c_len,
                ab_long=ab_long, ab_short=ab_short, mitre=mitre, s_long=s_long, s_short=s_short,
                kit_rail=val(p, "guide.kit_rail_length"), consist=consist)
    return rows, info


def fmt(x):
    return f"{x:.2f}".rstrip("0").rstrip(".")


# ---------------------------------------------------------------- sheet parsing
PART_RULES = [  # (id, regex on the Part cell); first match wins; retired parts checked before these
    ("stub", r"stub"),
    ("tie_flange", r"flange"),
    ("inner_web", r"inner web"),
    ("outer_web", r"outer web"),
    ("foot_plate", r"foot plate"),
    ("member_c", r"member c\b"),
    ("member_ab", r"members? a\b"),
    ("floor_pad", r"floor pad"),
    ("stand_node", r"stand node"),
    ("plywood", r"plywood"),
    ("rail_upper", r"rail.*upper"),
    ("rail_lower", r"rail.*lower"),
    ("column", r"\bcolumn"),
]
RETIRED = [  # (label, regex on Part, optional regex on Size)
    ("base plate", r"base plate", None),
    ("column c foot plate 220 x 130", r"foot plate,? column c|column c foot plate", None),
    ("column c foot plate 220 x 130", r"foot plate", r"\b220\b.*\b130\b"),
    ("hexapod strut", r"hexapod|strut", None),
    ("park-pin block", r"park[- ]pin", None),
]


def strip_md(s):
    return re.sub(r"\*\*[^*]*\*\*", "", s).strip()


def parse_sheet(text):
    m = re.search(r"^## 1 Cut list.*?$(.*?)(?=^## )", text, re.S | re.M)
    if not m:
        return None, []
    lines = []  # first contiguous table of the section only
    for ln in m.group(1).splitlines():
        if ln.strip().startswith("|"):
            lines.append(ln)
        elif lines:
            break
    if len(lines) < 3:
        return [], []
    header = [h.strip().lower() for h in lines[0].strip().strip("|").split("|")]
    rows = []
    for ln in lines[2:]:
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        rows.append(dict(zip(header, cells)))
    return header, rows


def col(row, name):
    for k, v in row.items():
        if k.startswith(name):
            return v
    return ""


def numbers(s):
    return [float(x) for x in re.findall(r"\d+(?:\.\d+)?", s)]


def on_hand():
    text = STOCK_MD.read_text(encoding="utf-8")
    sec = re.search(r"^## On hand(.*?)(?=^## )", text, re.S | re.M).group(1)
    stock = {}
    for ln in sec.splitlines():
        mm = re.match(r"\|\s*(\d+)\s*\|\s*(\d+)\s*\|", ln)
        if mm:
            stock[float(mm.group(1))] = int(mm.group(2))
    return stock


def pack(runs, length, kerf):
    """First-fit decreasing: number of stock lengths needed for the runs."""
    bins = []
    for run in sorted(runs, reverse=True):
        for i, used in enumerate(bins):
            if used + kerf + run <= length:
                bins[i] = used + kerf + run
                break
        else:
            bins.append(run)
    return len(bins)


# ---------------------------------------------------------------- check
def check(path, verbose=True):
    text = Path(path).read_text(encoding="utf-8")
    p = load_layers()
    exp, info = expected_rows(p)
    by_id = {e["id"]: e for e in exp}
    fails = []
    for key, stated, calc in info["consist"]:
        if abs(stated - calc) > TOL:
            fails.append(f"source: {key} states {fmt(stated)}, recomputed {fmt(calc)}")
    if BANNER not in text:
        fails.append("banner missing: " + BANNER)
    header, rows = parse_sheet(text)
    if header is None:
        fails.append("cut-list section '## 1 Cut list' not found")
        rows = []
    seen = {}
    pieces_6060 = {}
    rail_runs = []
    for row in rows:
        num = col(row, "#")
        part_raw = col(row, "part")
        part = strip_md(part_raw).lower()
        size = col(row, "size")
        stock = col(row, "stock")
        tag = f"[row {num}]"
        retired = None
        for label, rx, size_rx in RETIRED:
            if re.search(rx, part) and (size_rx is None or re.search(size_rx, size)):
                retired = label
                break
        if retired:
            fails.append(f"{tag} retired part on cut list: {retired} ({strip_md(part_raw)})")
            continue
        rid = next((i for i, rx in PART_RULES if re.search(rx, part)), None)
        if rid is None:
            fails.append(f"{tag} unrecognised part: {strip_md(part_raw)}")
            continue
        if rid in seen:
            fails.append(f"{tag} {rid}: duplicate of row {seen[rid]}")
            continue
        seen[rid] = num
        e = by_id[rid]
        try:
            qty = int(col(row, "qty"))
        except ValueError:
            qty = None
        if qty != e["qty"]:
            fails.append(f"{tag} {rid}: qty {col(row, 'qty')} != {e['qty']}")
        if not re.search(e["stock"], stock, re.I):
            fails.append(f"{tag} {rid}: stock '{stock}' does not match /{e['stock']}/")
        got = numbers(size)
        for i, want in enumerate(e["primary"]):
            if i >= len(got):
                fails.append(f"{tag} {rid}: size missing value {fmt(want)} (position {i + 1})")
            elif abs(got[i] - want) > TOL:
                fails.append(f"{tag} {rid}: size {fmt(got[i])} != {fmt(want)} (position {i + 1})")
        for want, tol in e.get("secondary", []):
            if not any(abs(g - want) <= tol for g in got):
                fails.append(f"{tag} {rid}: size lacks {fmt(want)} (+-{fmt(tol)})")
        if e["src"] not in col(row, "source"):
            fails.append(f"{tag} {rid}: source does not cite {e['src']}")
        if "cut" in e:
            mm = re.search(r"on-hand (\d+)", stock)
            if not mm:
                fails.append(f"{tag} {rid}: 30-6060 row names no on-hand length")
            else:
                src_len = float(mm.group(1))
                pieces_6060.setdefault(src_len, []).extend([e["cut"]] * (qty or 0))
        if "rail" in e:
            rail_runs.extend([e["rail"]] * (qty or 0))
    for e in exp:
        if e["id"] not in seen:
            fails.append(f"missing row: {e['id']}")
    # on-hand 30-6060
    stock = on_hand()
    for src_len, cuts in sorted(pieces_6060.items()):
        if src_len not in stock:
            fails.append(f"30-6060: no on-hand length {fmt(src_len)} in bom_stock_allocation.md")
            continue
        if len(cuts) > stock[src_len]:
            fails.append(f"30-6060: {len(cuts)} pieces from on-hand {fmt(src_len)}, only {stock[src_len]} on hand")
        for c in cuts:
            if c + KERF > src_len:
                fails.append(f"30-6060: cut {fmt(c)} + kerf {fmt(KERF)} exceeds on-hand {fmt(src_len)}")
    # rails
    mm = re.search(r"Rail supply:\s*(\d+)\s*x\s*HGR15\s*(\d+(?:\.\d+)?)", text)
    if not mm:
        fails.append("rail supply line missing ('Rail supply: N x HGR15 L')")
    else:
        n_sup, l_sup = int(mm.group(1)), float(mm.group(2))
        if abs(l_sup - info["kit_rail"]) > TOL:
            fails.append(f"rail supply length {fmt(l_sup)} != guide.kit_rail_length {fmt(info['kit_rail'])}")
        if n_sup != RAILS_RULED:
            fails.append(f"rail supply {n_sup} != {RAILS_RULED} ruled (Design Note 55 (3))")
        need = pack(rail_runs, l_sup, KERF)
        if need > n_sup:
            fails.append(f"rail runs need {need} rails, sheet supplies {n_sup}")
        for run in rail_runs:
            if run > l_sup:
                fails.append(f"rail run {fmt(run)} longer than rail {fmt(l_sup)}")
    if verbose:
        print(f"blockout_check: {path}")
        print("  layers: " + ", ".join(str(x.relative_to(ROOT)) for x in LAYERS))
        print("  expected: column {col_len:.2f}; stub {web_h:.2f}; web dev in {dev_in:.1f} out {dev_out:.1f}; "
              "member C {c_len:.2f}; A/B long {ab_long:.2f} short {ab_short:.2f} mitre {mitre:.2f} deg "
              "(mitre face s {s_long:.2f} to {s_short:.2f})".format(**info))
        print(f"  rows parsed {len(rows)}; rail runs {len(rail_runs)}; 30-6060 pieces "
              + str({fmt(k): len(v) for k, v in pieces_6060.items()}))
        for f in fails:
            print("  FAIL " + f)
        print(f"  RESULT: {'PASS' if not fails else 'FAIL'} ({len(fails)} failures)")
    return fails


SELF_TEST = [  # (fixture, expected reason substring); Z must pass
    ("z_clean.md", None),
    ("b1_flange_od620.md", "tie_flange: size 620 != 652"),
    ("b2_foot_210x90.md", "foot_plate: size 90 != 210"),
    ("b3_rails_from_4.md", "rail runs need 6 rails, sheet supplies 4"),
    ("b4_base_plate.md", "retired part on cut list: base plate"),
]


def self_test():
    bad = 0
    for name, want in SELF_TEST:
        fails = check(FIXTURES / name, verbose=False)
        if want is None:
            ok = not fails
        else:
            hits = [f for f in fails if want in f]
            ok = len(hits) == 1 and all(want in f or "rail supply 4 != 6" in f for f in fails)
        bad += not ok
        print(f"  {'ok  ' if ok else 'BAD '} {name}: {len(fails)} failures"
              + (f"; want '{want}'" if want else "; want pass") + "".join(f"\n        {f}" for f in fails))
    print(f"self-test: {'PASS' if not bad else 'FAIL'} ({len(SELF_TEST) - bad}/{len(SELF_TEST)})")
    return bad


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--self-test":
        sys.exit(1 if self_test() else 0)
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(1 if check(sys.argv[1]) else 0)
