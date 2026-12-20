"""Jig release check (Detail 12.7 lane 9 rules). Reads the shop release tables in release/ and checks them against the build of record.

    python release/release_check.py [--dir RELEASE_DIR]      exit 0 clean, 1 on any failure; one FAIL line per failure

Inputs (read only): release/*.md tables; parts_cache/step8/*.json and output/step8/*.step (what was built); params.yaml (plywood bolts, PLA density);
bom_stock_allocation.md (8020 on hand); bom_purchased.md (buy list).
Families: C1 BOM, C2 cut list, C3 print list, C4 drilling templates, C5 welds, C6 assembly order, C7 basement hours.
Rules (Quinn 2026-12-13): fasteners and on-hand items are never purchases; retired parts never appear; 30-6060 members whole; the only rail cut is 3 x 200 from one 1200.
No FreeCAD import: the check runs in the plain venv."""
import json
import math
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
FAMILIES = ["C1_bom", "C2_cut_list", "C3_print_list", "C4_drilling", "C5_welds", "C6_assembly", "C7_hours"]
PRINT_MAX = 300.0          # mm per axis (printed.envelope_max)
HOURS_CAP = 300.0          # machine hours, build set (one collet size)
HOURS_TOL = 0.1            # h: hours total vs hours each x qty
MASS_TOL = 0.02            # print_list mass vs record volume x density
DENS = {"printed": 1.24e-6, "PLA": 1.24e-6, "CF-PC": 1.2e-6}      # kg/mm3 (PLA printed_pla.density 1240 kg/m3; CF-PC 1.2 g/cm3 ASSUMED)
RETIRED = ("descent", "cleat", "anchor block", "anchor_block", "loadcell", "load cell seat", "load cell group", "load washer", "roller carrier", "roller_carrier", "kre32", "tr14x3", "ebfm",
           "turned", "14089", "top ring", "top_ring", "tower", "top bracket", "top_bracket", "tie segment", "tie_segment", "tie arc")
# Jig-column load cells retired 2026-12-13 ("loadcell" stems, seat, group); the Step 21 holder beam load cell (bom.md "Beam load cell") is live.
ON_HAND = ("lead screw", "lead nut", "ptfe", "drill tube", "v-wheel", "lift motor", "30-6060", "linear rail", "rail block", "pvc", "steel ball")   # steel ball: Quinn's 100 x 12.7 on hand (2026-12-13)
FASTENER_WORDS = ("screw", "nut", "washer", "bolt", "t-nut", "insert", "collar", "shim")
BUYS = ("5 to 10", "chrome rod 12", "plywood 20", "plate 12")        # Quinn's cart, final (gameplan G STATUS BUY); 6000-2RS, Anndason, uxcell 12 x 16 x 15, SpinCo bought
REQUIRED_PHRASES = ("frame build", "roll-in", "drop-in", "rail stop", "foot saddle", "power loss")


# ------------------------------------------------------------------ parsing
def read_tables(path):
    """{heading: [row dict]} for the first table under each '## heading' (or '### heading'); None when the file is absent."""
    path = pathlib.Path(path)
    if not path.is_file():
        return None
    out, head, cols, rows = {}, None, None, None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## ") or line.startswith("### "):
            head, cols, rows = line.lstrip("#").strip().lower(), None, None
            continue
        if head is None or not line.startswith("|"):
            if rows is not None:
                cols, rows = None, None
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cols is None and head not in out:
            cols, rows = [c.lower() for c in cells], []
            out[head] = rows
        elif cols is None:
            continue
        elif set("".join(cells)) <= set("-: "):
            continue
        else:
            rows.append(dict(zip(cols, cells)))
    return out


def num(s):
    try:
        return float(str(s).replace("`", "").replace(",", "").strip())
    except ValueError:
        return None


def words(s):
    return str(s).lower().replace("_", " ")


def load_json(rel):
    p = ROOT / rel
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else None


# ------------------------------------------------------------------ the build of record
def built_parts():
    out = {}
    for f in sorted((ROOT / "parts_cache" / "step8").glob("*.json")):
        out[f.stem] = json.loads(f.read_text(encoding="utf-8"))
    return out


def real_parts(parts):
    """material 'none' (keep-outs) is not a part."""
    return {k: m for k, m in parts.items() if m.get("material") != "none"}


def printed_parts(parts):
    return {k: m for k, m in parts.items() if m.get("material") in DENS}


def probe_instances():
    """kept for callers of the pre-12.7 API; the checks no longer read the probe (stale since 2026-12-11)."""
    d = load_json("results/probes/step8_parts.json")
    return d["instances"] if d else {}


def params():
    return yaml.safe_load((ROOT / "params.yaml").read_text(encoding="utf-8"))


def leaf(p, dotted):
    v = p
    for k in dotted.split("."):
        v = v[k]
    return v["value"] if isinstance(v, dict) and "value" in v else v


def on_hand():
    t = read_tables(ROOT / "bom_stock_allocation.md")
    rows = (t or {}).get("on hand", [])
    return {int(num(r["length_mm"])): int(num(r["qty"])) for r in rows}


def allocation():
    t = read_tables(ROOT / "bom_stock_allocation.md")
    return (t or {}).get("allocation", [])


def need(tables, name, heading, failures, family):
    if tables is None:
        failures.append(f"FAIL {family} {name}: file absent (table {heading})")
        return None
    rows = tables.get(heading)
    if rows is None:
        failures.append(f"FAIL {family} {name}: table '{heading}' absent")
        return None
    if not rows:
        failures.append(f"FAIL {family} {name}: table '{heading}' has a header and no rows")
        return None
    return rows


def is_fastener(item):
    w = item.lower().replace(",", " ").split()
    return any(x in w for x in FASTENER_WORDS) and "lead" not in w


# ------------------------------------------------------------------ C1 BOM
def check_bom(rel, parts, p, probe):
    f, fam = [], FAMILIES[0]
    t = read_tables(rel / "bom.md")
    built = need(t, "bom.md", "built parts", f, fam)
    if built is not None:
        by_cache = {}
        for r in built:
            q = num(r.get("qty"))
            if q is None or q < 0 or q != int(q):
                f.append(f"FAIL {fam} bom.md: row '{r.get('part')}' has no integer count")
                continue
            by_cache[r.get("cache part", "")] = by_cache.get(r.get("cache part", ""), 0) + int(q)
        for stem, m in real_parts(parts).items():
            n = len(m.get("instances", []))
            if stem not in by_cache:
                f.append(f"FAIL {fam} bom.md: built part {stem} has no BOM row")
            elif by_cache[stem] != n:
                f.append(f"FAIL {fam} bom.md: built part {stem} counted {by_cache[stem]}, the build has {n} instances")
        step_files = {q.stem for q in (ROOT / "output" / "step8").glob("*.step") if q.stem != "jig_assembly"}
        for stem in sorted(step_files - set(parts)):
            f.append(f"FAIL {fam} bom.md: output/step8/{stem}.step has no parts_cache record")
        for stem in sorted(set(parts) - step_files):
            f.append(f"FAIL {fam} bom.md: parts_cache/step8/{stem}.json has no STEP")
        classes = {"printed", "whole-8020", "plate-jigsaw", "bought", "sheet"}
        for r in built:
            if r.get("class") not in classes:
                f.append(f"FAIL {fam} bom.md: row '{r.get('part')}' class '{r.get('class')}' is not one of {sorted(classes)}")
    bought = need(t, "bom.md", "bought", f, fam)
    if bought is not None:
        text = " ".join(" ".join(r.values()) for r in bought).lower()
        for tok in ("100:1 planetary", "DM556", "RZ028", "6000-2RS", "HGR15", "HGH15CA", "Anndason", "V-wheel"):
            if tok.lower() not in text:
                f.append(f"FAIL {fam} bom.md: bought or on-hand part {tok} is not in the Bought table")
        for r in bought:
            item, buy = r.get("item", ""), r.get("buy", "").strip()
            if num(r.get("qty")) is None or num(r.get("spares")) is None:
                f.append(f"FAIL {fam} bom.md: Bought row '{item}' needs numeric qty and spares")
            if buy not in ("", "0") and any(w in item.lower() for w in ON_HAND):
                f.append(f"FAIL {fam} bom.md: on-hand item '{item}' is marked as a purchase ({buy})")
            if buy not in ("", "0") and is_fastener(item):
                f.append(f"FAIL {fam} bom.md: fastener '{item}' is marked as a purchase")

        def row_of(tok):
            return [r for r in bought if tok.lower() in (r.get("sku or standard", "") + " " + r.get("item", "")).lower()]
        rail_ids = [i["id"] for i in parts.get("rail", {}).get("instances", [])]
        want = sum(1 for i in rail_ids if "up" in i) + math.ceil(sum(1 for i in rail_ids if "low" in i) / 3)
        rails, blocks = row_of("HGR15"), row_of("HGH15CA")
        if not rails or num(rails[0].get("qty")) != want:
            f.append(f"FAIL {fam} bom.md: HGR15 rails used must be {want} (whole uppers + one 1200 per 3 lower pieces)")
        nb = len(parts.get("cage_block", {}).get("instances", []))
        if not blocks or num(blocks[0].get("qty")) != nb:
            f.append(f"FAIL {fam} bom.md: HGH15CA blocks must be qty {nb}")
        for tok in BUYS:
            rr = row_of(tok)
            if not rr or rr[0].get("buy", "").strip() in ("", "0"):
                f.append(f"FAIL {fam} bom.md: purchase '{tok}' has no Bought row with a Buy entry")
    fast = need(t, "bom.md", "fasteners and hardware", f, fam)
    if fast and any("buy" in k for k in fast[0]):
        f.append(f"FAIL {fam} bom.md: the Fasteners and hardware table carries a buy column")
    need(t, "bom.md", "stock", f, fam)
    pur = ROOT / "bom_purchased.md"
    texts = [("bom.md", (rel / "bom.md").read_text(encoding="utf-8").lower() if (rel / "bom.md").is_file() else ""),
             ("bom_purchased.md", pur.read_text(encoding="utf-8").lower() if pur.is_file() else "")]
    for name, txt in texts:
        for w in RETIRED:
            if re.search(r"\b" + re.escape(w) + r"\b", txt):
                f.append(f"FAIL {fam} {name}: retired item '{w}' appears")
    pt = read_tables(pur)
    buys = (pt or {}).get("to buy")
    if not buys:
        f.append(f"FAIL {fam} bom_purchased.md: table 'to buy' absent or empty")
    else:
        for r in buys:
            item = r.get("item", "")
            if is_fastener(item):
                f.append(f"FAIL {fam} bom_purchased.md: fastener '{item}' is on the buy list")
            if any(w in item.lower() for w in ON_HAND):
                f.append(f"FAIL {fam} bom_purchased.md: on-hand item '{item}' is on the buy list")
    share = printed_share(rel, parts)
    if share and (rel / "bom.md").is_file():
        txt = (rel / "bom.md").read_text(encoding="utf-8")
        m = re.search(r"pieces printed (\d+) of (\d+) shop-made.*?= ([\d.]+) %; \d+ of (\d+) all pieces.*?= ([\d.]+) %", share)
        if m:
            pr, made, p1, allp, p2 = m.groups()
            for tail in (f"{pr} of {made} shop-made pieces = {p1} %", f"{pr} of {allp} all pieces = {p2} %"):
                if tail not in txt:
                    f.append(f"FAIL {fam} bom.md: printed share text does not contain the computed '{tail}'")
    return f


# ------------------------------------------------------------------ C2 cut list
def check_cut_list(rel, parts, p, probe):
    f, fam = [], FAMILIES[1]
    t = read_tables(rel / "cut_list.md")
    rows = need(t, "cut_list.md", "cuts", f, fam)
    if rows is None:
        return f
    hand = on_hand()
    used = {}
    rail_ids = [i["id"] for i in parts.get("rail", {}).get("instances", [])]
    n_low = sum(1 for i in rail_ids if "low" in i)
    low_len = leaf(p, "jig2.frame.rail_pieces")[0]
    rail_cut = 0
    for r in rows:
        label = f"row '{r.get('part')}'"
        q, cut = num(r.get("qty")), num(r.get("cut mm"))
        if q is None or q <= 0 or cut is None or cut <= 0:
            f.append(f"FAIL {fam} cut_list.md: {label} needs a cut length and a count")
            continue
        stock = r.get("stock", "")
        if "hgr15" in words(stock + " " + r.get("part", "") + " " + r.get("name", "")):
            src = num(r.get("source mm"))
            if cut != src:
                if cut != low_len:
                    f.append(f"FAIL {fam} cut_list.md: {label} cuts a rail to {cut:g}; the only rail cut is {low_len:g} (jig2.frame.rail_pieces)")
                rail_cut += int(q)
        if "30-6060" in stock:
            src = num(r.get("source mm"))
            if src is None or int(src) not in hand:
                f.append(f"FAIL {fam} cut_list.md: {label} source {r.get('source mm')} is not an 8020 length on hand {sorted(hand)}")
                continue
            if cut != src:
                f.append(f"FAIL {fam} cut_list.md: {label} cuts 8020 ({cut:g} from {src:g}); whole members only")
            used[int(src)] = used.get(int(src), 0) + int(q)
    if rail_cut != n_low:
        f.append(f"FAIL {fam} cut_list.md: rail cut pieces {rail_cut}, the build has {n_low} lower pieces")
    for ln, n in sorted(used.items()):
        if n > hand.get(ln, 0):
            f.append(f"FAIL {fam} cut_list.md: 8020 length {ln} used {n}, on hand {hand.get(ln, 0)} (bom_stock_allocation.md)")
    for a in allocation():
        ln = num(a.get("source_mm"))
        if ln and not any(num(r.get("source mm")) == ln and "30-6060" in r.get("stock", "") for r in rows):
            f.append(f"FAIL {fam} cut_list.md: allocation member {a.get('member')} ({a.get('source_mm')}) is not on the cut list")
    return f


# ------------------------------------------------------------------ C3 print list
def check_print_list(rel, parts, p, probe):
    f, fam = [], FAMILIES[2]
    t = read_tables(rel / "print_list.md")
    rows = need(t, "print_list.md", "printed parts", f, fam)
    if rows is None:
        return f
    printed = printed_parts(parts)
    got, total_h = {}, 0.0
    for r in rows:
        nm = r.get("part", "")
        got[nm] = r
        if not r.get("orientation", "").strip():
            f.append(f"FAIL {fam} print_list.md: {nm} has no orientation")
        box = [num(r.get(k)) for k in ("bbox x", "bbox y", "bbox z")]
        if any(b is None for b in box):
            f.append(f"FAIL {fam} print_list.md: {nm} has no bbox")
        elif max(box) > PRINT_MAX:
            f.append(f"FAIL {fam} print_list.md: {nm} bbox {box} exceeds {PRINT_MAX:g} on an axis")
        if not (num(r.get("mass kg each")) or 0) > 0:
            f.append(f"FAIL {fam} print_list.md: {nm} has no mass")
        h, ht, q = num(r.get("hours each")), num(r.get("hours total")), num(r.get("qty"))
        if not (h or 0) > 0 or ht is None or q is None:
            f.append(f"FAIL {fam} print_list.md: {nm} has no hours")
        else:
            total_h += ht if nm != "collet" else h
            if abs(ht - h * q) > HOURS_TOL:
                f.append(f"FAIL {fam} print_list.md: {nm} hours total {ht:g} differs from hours each {h:g} x qty {q:g} = {h * q:.2f}")
    for stem, m in printed.items():
        n = len(m.get("instances", []))
        if stem not in got:
            f.append(f"FAIL {fam} print_list.md: printed part {stem} is not on the print list")
            continue
        if num(got[stem].get("qty")) != n:
            f.append(f"FAIL {fam} print_list.md: {stem} qty {got[stem].get('qty')}, the build has {n}")
            continue
        ms = num(got[stem].get("mass kg each"))
        if isinstance(m.get("mass_kg"), dict):
            vm = sum(m["mass_kg"].values()) / len(m["mass_kg"])
        else:
            vm = sum(i["volume_mm3"] for i in m["instances"]) / n * DENS[m["material"]]
        if ms and abs(ms - vm) > MASS_TOL * vm:
            f.append(f"FAIL {fam} print_list.md: {stem} mass {ms:g} kg differs from the record mass {vm:.3f} kg by more than {MASS_TOL * 100:g} %")
        bbs = [sorted([i["bbox"][3] - i["bbox"][0], i["bbox"][4] - i["bbox"][1], i["bbox"][5] - i["bbox"][2]], reverse=True) for i in m["instances"]]
        want = min(bbs, key=lambda d: d[0] * d[1] * d[2])
        box = [num(got[stem].get(k)) for k in ("bbox x", "bbox y", "bbox z")]
        if all(b is not None for b in box) and any(abs(a - b) > 0.1 for a, b in zip(want, box)):
            f.append(f"FAIL {fam} print_list.md: {stem} bbox {box} differs from the record box {[round(v, 1) for v in want]}")
    if total_h > HOURS_CAP:
        f.append(f"FAIL {fam} print_list.md: hours total {total_h:.1f} (one collet size) exceeds the {HOURS_CAP:g} h cap")
    return f


def printed_share(rel, parts):
    t = read_tables(rel / "bom.md")
    rows = (t or {}).get("built parts") or []
    if not rows:
        return None
    pieces = {"printed": 0, "made": 0, "whole": 0, "bought": 0}
    types = {"printed": 0, "made": 0, "whole": 0, "bought": 0}
    for r in rows:
        q = int(num(r.get("qty")) or 0)
        c = r.get("class")
        k = "printed" if c == "printed" else "bought" if c == "bought" else "whole" if c == "whole-8020" else "made"
        pieces[k] += q
        types[k] += 1
    made_all = pieces["printed"] + pieces["made"]
    allp = sum(pieces.values())
    ta = types["printed"] + types["made"]
    return ("printed share by part count: pieces printed %d of %d shop-made (printed + plate + sheet) = %.1f %%; %d of %d all pieces incl. whole 8020 and bought = %.1f %%; "
            "part types printed %d of %d shop-made = %.1f %%" % (pieces["printed"], made_all, 100.0 * pieces["printed"] / max(made_all, 1), pieces["printed"], allp,
                                                                100.0 * pieces["printed"] / max(allp, 1), types["printed"], ta, 100.0 * types["printed"] / max(ta, 1)))


# ------------------------------------------------------------------ C4 drilling
def drilled_members(parts):
    """shop-made metal plates (aluminium, make text 'drilled'); 30-6060 members take no holes."""
    return [k for k, m in parts.items() if m.get("material") == "aluminium" and "drilled" in str(m.get("make", "")).lower()]


def check_drilling(rel, parts, p, probe):
    f, fam = [], FAMILIES[3]
    t = read_tables(rel / "drilling_templates.md")
    members = need(t, "drilling_templates.md", "members", f, fam)
    holes = need(t, "drilling_templates.md", "holes", f, fam)
    if members is None or holes is None:
        return f
    mem = {r.get("member"): r for r in members}
    for stem in drilled_members(parts) + ["plywood"]:
        if stem not in mem:
            f.append(f"FAIL {fam} drilling_templates.md: drilled member {stem} has no template row")
            continue
        for k in ("datum", "method"):
            if not mem[stem].get(k, "").strip():
                f.append(f"FAIL {fam} drilling_templates.md: {stem} has no {k}")
        if not any(h.get("member") == stem for h in holes):
            f.append(f"FAIL {fam} drilling_templates.md: {stem} has no hole rows")
    want = len(leaf(p, "base.plywood_bolts"))
    have = sum(1 for h in holes if h.get("member") == "plywood")
    if have != want:
        f.append(f"FAIL {fam} drilling_templates.md: plywood hole rows {have}, base.plywood_bolts has {want}")
    for stem, m in parts.items():
        if "30-6060" in str(m.get("make", "")) and any(h.get("member") == stem for h in holes):
            f.append(f"FAIL {fam} drilling_templates.md: {stem} is a whole 30-6060 member and takes no holes")
    return f


# ------------------------------------------------------------------ C5 welds
def check_welds(rel, parts, p, probe):
    f, fam = [], FAMILIES[4]
    path = rel / "weld_list.md"
    t = read_tables(path)
    if t is None:
        return [f"FAIL {fam} weld_list.md: file absent"]
    rows = t.get("welds")
    if rows is None:
        return [f"FAIL {fam} weld_list.md: table 'welds' absent"]
    if not rows:
        txt = path.read_text(encoding="utf-8").lower()
        if "no weld" not in txt and "empty" not in txt:
            f.append(f"FAIL {fam} weld_list.md: the list is empty and does not say so")
    for r in rows:
        if not r.get("reason", "").strip():
            f.append(f"FAIL {fam} weld_list.md: weld '{r.get('weld')}' has no reason")
    return f


# ------------------------------------------------------------------ C6 assembly
def check_assembly(rel, parts, p, probe):
    f, fam = [], FAMILIES[5]
    path = rel / "assembly_order.md"
    t = read_tables(path)
    rows = need(t, "assembly_order.md", "steps", f, fam)
    if rows is None:
        return f
    nos = [num(r.get("no")) for r in rows]
    if any(n is None for n in nos) or nos != sorted(nos) or len(set(nos)) != len(nos):
        f.append(f"FAIL {fam} assembly_order.md: step numbers must be unique, numeric and ascending")
    named = set()
    for r in rows:
        for s in r.get("parts", "").split(","):
            named.add(s.strip())
    for stem in real_parts(parts):
        if stem not in named:
            f.append(f"FAIL {fam} assembly_order.md: part {stem} has no assembly-order step")
    text = path.read_text(encoding="utf-8")
    low = text.lower()
    if not low.split("\n## ")[1].startswith("frame build"):
        f.append(f"FAIL {fam} assembly_order.md: the first section is not the frame build")
    for phrase in REQUIRED_PHRASES:
        if phrase not in low:
            f.append(f"FAIL {fam} assembly_order.md: required text '{phrase}' is absent")
    for heading in ("members", "cut list (rails only)", "brackets per joint", "rail installation", "foot saddles", "rail stops"):
        if not (t or {}).get(heading):
            f.append(f"FAIL {fam} assembly_order.md: frame build table '{heading}' absent")
    if not any(k.startswith("m6 roll-in t-nuts per face") for k in (t or {})):
        f.append(f"FAIL {fam} assembly_order.md: frame build table 'M6 roll-in T-nuts per face' absent")
    for w in RETIRED:
        if re.search(r"\b" + re.escape(w) + r"\b", low):
            f.append(f"FAIL {fam} assembly_order.md: retired item '{w}' appears")
    return f


# ------------------------------------------------------------------ C7 hours
def check_hours(rel, parts, p, probe):
    f, fam = [], FAMILIES[6]
    t = read_tables(rel / "basement_hours.md")
    ops = need(t, "basement_hours.md", "operations", f, fam)
    if ops is None:
        return f
    tot = {}
    for r in ops:
        mins, q = num(r.get("min each")), num(r.get("qty"))
        if mins is None or mins <= 0 or q is None or q <= 0:
            f.append(f"FAIL {fam} basement_hours.md: operation '{r.get('operation')}' ({r.get('part')}) has no minutes or count")
            continue
        tot[r.get("process", "")] = tot.get(r.get("process", ""), 0.0) + mins * q / 60.0
    totals = need(t, "basement_hours.md", "totals", f, fam)
    if totals:
        stated = {r.get("process"): num(r.get("hours")) for r in totals}
        for k, v in tot.items():
            if stated.get(k) is None or abs(stated[k] - v) > 0.06:
                f.append(f"FAIL {fam} basement_hours.md: process {k} totals {v:.2f} h from the operations, table says {stated.get(k)}")
        grand = stated.get("grand total")
        if grand is None or abs(grand - sum(tot.values())) > 0.1:
            f.append(f"FAIL {fam} basement_hours.md: grand total {grand} differs from the operations sum {sum(tot.values()):.2f} h")
        if not any("printer" in str(k).lower() for k in stated):
            f.append(f"FAIL {fam} basement_hours.md: printer machine hours line is absent")
    steps = (read_tables(rel / "assembly_order.md") or {}).get("steps") or []
    have = {r.get("step") for r in ops if r.get("process") == "assembly"}
    for s in steps:
        if s.get("no") not in have:
            f.append(f"FAIL {fam} basement_hours.md: assembly step {s.get('no')} has no hours row")
    if not (t or {}).get("day plan"):
        f.append(f"FAIL {fam} basement_hours.md: day plan table absent")
    return f


CHECKS = [check_bom, check_cut_list, check_print_list, check_drilling, check_welds, check_assembly, check_hours]


def run_all(rel=None):
    """{family: [failure lines]} for the release directory rel (default release/)."""
    rel = pathlib.Path(rel) if rel else ROOT / "release"
    parts, p = built_parts(), params()
    return {fam: fn(rel, parts, p, {}) for fam, fn in zip(FAMILIES, CHECKS)}


def main(argv):
    rel = ROOT / "release"
    if "--dir" in argv:
        rel = pathlib.Path(argv[argv.index("--dir") + 1])
    res = run_all(rel)
    fails = [x for v in res.values() for x in v]
    share = printed_share(rel, built_parts())
    for line in fails:
        print(line)
    print(share if share else "printed share by part count: not computable (bom.md Built parts table absent or empty)")
    n_parts = len(real_parts(built_parts()))
    print(f"release_check: {len(fails)} failures in {sum(1 for v in res.values() if v)} of {len(FAMILIES)} families; {n_parts} built parts read; release dir {rel}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
