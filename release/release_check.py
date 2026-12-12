"""Step 8.7.1 release check. Reads the shop release tables in release/ and checks them against the build of record.

    python release/release_check.py [--dir RELEASE_DIR]      exit 0 clean, 1 on any failure; one FAIL line per failure

Inputs (read only): release/*.md tables; parts_cache/step8/*.json and output/step8/*.step (what was built); params.yaml (bought part names, plywood bolt
count); bom_stock_allocation.md (8020 on hand); results/step8_print_time.json (print hours); results/probes/step8_parts.json (print bbox, hole diameters).
Families: C1 BOM, C2 cut list, C3 print list, C4 drilling templates, C5 welds, C6 assembly order, C7 basement hours.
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
HOURS_CAP = 300.0          # machine hours (ruling 62 (g), Design Note 63 (g))
NATIVE_BORES = (7.06, 2.144)   # the 30-6060 extrusion's own cell and corner bores: not drilled
HOURS_TOL = 0.1            # h: print_list hours total vs hours each x qty (rounding of 2 decimals x qty)
MASS_TOL = 0.02            # print_list mass vs probe STEP volume x printed_pla.density (table rounds to 3 decimals)


# ------------------------------------------------------------------ parsing
def read_tables(path):
    """{heading: [row dict]} for the first table under each '## heading'; None when the file is absent."""
    path = pathlib.Path(path)
    if not path.is_file():
        return None
    out, head, cols, rows = {}, None, None, None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            head, cols, rows = line[3:].strip().lower(), None, None
            continue
        if head is None or not line.startswith("|"):
            if rows is not None:        # table ended; the first table per heading wins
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
    """{stem: meta} from parts_cache/step8; material 'none' (fastener proxies, keep-outs) is not a part."""
    out = {}
    for f in sorted((ROOT / "parts_cache" / "step8").glob("*.json")):
        m = json.loads(f.read_text(encoding="utf-8"))
        out[f.stem] = m
    return out


def real_parts(parts):
    return {k: m for k, m in parts.items() if m.get("material") != "none"}


def probe_instances():
    d = load_json("results/probes/step8_parts.json")
    return d["instances"] if d else {}


def params():
    return yaml.safe_load((ROOT / "params.yaml").read_text(encoding="utf-8"))


def leaf(p, dotted):
    a, b = dotted.split(".", 1)
    v = p[a][b]
    return v["value"] if isinstance(v, dict) and "value" in v else v


def leaf_source(p, dotted):
    a, b = dotted.split(".", 1)
    v = p[a][b]
    return str(v.get("source", "")) if isinstance(v, dict) else ""


def bought_tokens(p):
    """Names of bought parts that params.yaml gives (each must appear in the BOM)."""
    toks = {}
    m = re.search(r"\b\d{2}HS\d+-\w+", str(leaf(p, "liftmotor.model")))
    toks["lift motor"] = m.group(0) if m else "17HS19-2004S1"
    m = re.search(r"EBFM\d+x\d+", str(leaf(p, "jackscrew.nut_model")))
    toks["lift nut"] = m.group(0) if m else "EBFM14x3"
    toks["t_joint bracket"] = str(leaf(p, "hardware.bracket_sku"))
    m = re.search(r"PZRT \d+", str(leaf(p, "hardware.tnut_sku")))
    toks["roll-in T-nut"] = m.group(0) if m else "PZRT 3030"
    for name in re.findall(r"HG[RH]\d+\w*", str(leaf(p, "guide.type"))):
        toks["rail or block " + name] = name
    m = re.search(r"KRE\d+", leaf_source(p, "stabilizer.stud_d"))
    toks["track roller"] = m.group(0) if m else "KRE32"
    return toks


def on_hand():
    t = read_tables(ROOT / "bom_stock_allocation.md")
    rows = (t or {}).get("on hand", [])
    return {int(num(r["length_mm"])): int(num(r["qty"])) for r in rows}


def allocation():
    t = read_tables(ROOT / "bom_stock_allocation.md")
    return (t or {}).get("allocation", [])


# ------------------------------------------------------------------ the checks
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
        step_files = {q.stem for q in (ROOT / "output" / "step8").glob("*.step") if q.stem != "jig_assembly"}      # the assembly STEP is not a part design
        for stem in sorted(step_files - set(parts)):
            f.append(f"FAIL {fam} bom.md: output/step8/{stem}.step has no parts_cache record")
        for stem in sorted(set(parts) - step_files):
            f.append(f"FAIL {fam} bom.md: parts_cache/step8/{stem}.json has no STEP")
        classes = {"printed", "whole-8020", "sawn-drilled", "machined", "plate-jigsaw", "turned-bar", "bought", "sheet"}
        for r in built:
            if r.get("class") not in classes:
                f.append(f"FAIL {fam} bom.md: row '{r.get('part')}' class '{r.get('class')}' is not one of {sorted(classes)}")
    bought = need(t, "bom.md", "bought", f, fam)
    if bought is not None:
        text = " ".join(" ".join(r.values()) for r in bought)
        for what, tok in bought_tokens(p).items():
            if tok.lower() not in text.lower():
                f.append(f"FAIL {fam} bom.md: bought part named in params ({what}: {tok}) is not in the Bought table")
        for r in bought:
            if num(r.get("qty")) is None or num(r.get("spares")) is None:
                f.append(f"FAIL {fam} bom.md: Bought row '{r.get('item')}' needs numeric qty and spares")

        def row_of(tok):
            return [r for r in bought if tok.lower() in (r.get("sku or standard", "") + r.get("item", "")).lower()]
        rails, blocks = row_of("HGR15"), row_of("HGH15CA")
        if not rails or num(rails[0].get("qty")) != 6 or num(rails[0].get("spares")) != 0:
            f.append(f"FAIL {fam} bom.md: HGR15 rails must be qty 6, spares 0")
        if not blocks or num(blocks[0].get("qty")) != 6 or num(blocks[0].get("spares")) != 2:
            f.append(f"FAIL {fam} bom.md: HGH15CA blocks must be qty 6, spares 2")
    share = printed_share(rel, parts)
    if share:
        txt = (rel / "bom.md").read_text(encoding="utf-8")
        m = re.search(r"pieces printed (\d+) of (\d+) shop-made.*?= ([\d.]+) %; \d+ of (\d+) all pieces.*?= ([\d.]+) %", share)
        if m:
            pr, made, p1, allp, p2 = m.groups()
            for tail in (f"{pr} of {made} shop-made pieces = {p1} %", f"{pr} of {allp} all pieces = {p2} %"):
                if tail not in txt:
                    f.append(f"FAIL {fam} bom.md: printed share text does not contain the computed '{tail}'")
    need(t, "bom.md", "stock to buy", f, fam)
    need(t, "bom.md", "fasteners and inserts", f, fam)
    return f


def check_cut_list(rel, parts, p, probe):
    f, fam = [], FAMILIES[1]
    t = read_tables(rel / "cut_list.md")
    rows = need(t, "cut_list.md", "cuts", f, fam)
    if rows is None:
        return f
    hand = on_hand()
    used = {}
    for r in rows:
        label = f"row '{r.get('part')}'"
        txt = words(r.get("stock", "") + " " + r.get("part", "") + " " + r.get("note", ""))
        if "rail" in txt or "hgr15" in txt:
            f.append(f"FAIL {fam} cut_list.md: {label} is a rail row; rails are uncut")
        q, cut = num(r.get("qty")), num(r.get("cut mm"))
        if q is None or q <= 0 or cut is None or cut <= 0:
            f.append(f"FAIL {fam} cut_list.md: {label} needs a cut length and a count")
            continue
        if "30-6060" in r.get("stock", ""):
            src = num(r.get("source mm"))
            if src is None or int(src) not in hand:
                f.append(f"FAIL {fam} cut_list.md: {label} source {r.get('source mm')} is not an 8020 length on hand {sorted(hand)}")
                continue
            if cut != src:
                f.append(f"FAIL {fam} cut_list.md: {label} cuts 8020 ({cut:g} from {src:g}); ruling 17 allows whole members only")
            used[int(src)] = used.get(int(src), 0) + int(q)
    for ln, n in sorted(used.items()):
        if n > hand.get(ln, 0):
            f.append(f"FAIL {fam} cut_list.md: 8020 length {ln} used {n}, on hand {hand.get(ln, 0)} (bom_stock_allocation.md)")
    for a in allocation():
        ln = num(a.get("source_mm"))
        if ln and not any(num(r.get("source mm")) == ln and "30-6060" in r.get("stock", "") for r in rows):
            f.append(f"FAIL {fam} cut_list.md: allocation member {a.get('member')} ({a.get('source_mm')}) is not on the cut list")
    return f


def check_print_list(rel, parts, p, probe):
    f, fam = [], FAMILIES[2]
    t = read_tables(rel / "print_list.md")
    rows = need(t, "print_list.md", "printed parts", f, fam)
    printed = {k: m for k, m in parts.items() if m.get("material") == "printed"}
    if rows is None:
        return f
    got = {}
    total_h = 0.0
    RHO = leaf(p, "printed_pla.density")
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
            total_h += ht
            if abs(ht - h * q) > HOURS_TOL:
                f.append(f"FAIL {fam} print_list.md: {nm} hours total {ht:g} differs from hours each {h:g} x qty {q:g} = {h * q:.2f}")
    for stem, m in printed.items():
        n = len(m.get("instances", []))
        if stem not in got:
            f.append(f"FAIL {fam} print_list.md: printed part {stem} is not on the print list")
        elif num(got[stem].get("qty")) != n:
            f.append(f"FAIL {fam} print_list.md: {stem} qty {got[stem].get('qty')}, the build has {n}")
        else:
            mx = [0.0, 0.0, 0.0]
            for i in m["instances"]:
                pb = (probe.get(i["id"] if isinstance(i, dict) else i) or {}).get("print_bbox")
                if pb:
                    mx = [max(a, b) for a, b in zip(mx, pb)]
            box = [num(got[stem].get(k)) for k in ("bbox x", "bbox y", "bbox z")]
            ms, vols = num(got[stem].get("mass kg each")), []
            for i in m["instances"]:
                v = (probe.get(i["id"] if isinstance(i, dict) else i) or {}).get("volume_mm3")
                if v:
                    vols.append(v)
            if ms and vols and RHO:
                vm = sum(vols) / len(vols) * 1e-9 * RHO
                if abs(ms - vm) > MASS_TOL * vm:
                    f.append(f"FAIL {fam} print_list.md: {stem} mass {ms:g} kg differs from the STEP volume mass {vm:.3f} kg (probe volume x printed_pla.density {RHO:g}) by more than {MASS_TOL * 100:g} %")
            if probe and all(b is not None for b in box) and any(abs(a - b) > 0.1 for a, b in zip(mx, box)):
                f.append(f"FAIL {fam} print_list.md: {stem} bbox {box} differs from the probe print_bbox maximum {[round(v, 1) for v in mx]}")
    if total_h > HOURS_CAP:
        f.append(f"FAIL {fam} print_list.md: hours total {total_h:.1f} exceeds the {HOURS_CAP:g} h cap")
    pt = load_json("results/step8_print_time.json")
    if pt and abs(total_h - pt["total_machine_h"]) > 0.25:
        f.append(f"FAIL {fam} print_list.md: hours total {total_h:.1f} differs from results/step8_print_time.json {pt['total_machine_h']}")
    return f


def printed_share(rel, parts):
    """Printed share by part count from the BOM Built parts table; returns the text line, or None."""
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
    return ("printed share by part count: pieces printed %d of %d shop-made (printed + sawn/drilled/machined) = %.1f %%; %d of %d all pieces incl. whole 8020 and bought = %.1f %%; "
            "part types printed %d of %d shop-made = %.1f %%" % (pieces["printed"], made_all, 100.0 * pieces["printed"] / max(made_all, 1), pieces["printed"], allp,
                                                                100.0 * pieces["printed"] / max(allp, 1), types["printed"], ta, 100.0 * types["printed"] / max(ta, 1)))


def drilled_members(parts, probe):
    """Metal or sheet members that carry drilled, machined or turned work: shop-made parts with a non-native hole, or a make text naming turning or machining."""
    out = {}
    for stem, m in parts.items():
        mat = m.get("material")
        make = str(m.get("make", "")).lower()
        if mat in ("printed", "none", "bought"):
            continue
        ids = [i["id"] if isinstance(i, dict) else i for i in m.get("instances", [])]
        dias = set()
        for i in ids:
            for h in (probe.get(i) or {}).get("holes", []):
                if not any(abs(h["d"] - n) < 0.01 for n in NATIVE_BORES):
                    dias.add(round(h["d"], 2))
        shop = "turned" in make or "machined" in make or "milled" in make or "sawn" in make
        if make.startswith("bought") and "turned" not in make:
            continue
        if dias or shop:
            out[stem] = dias
    return out


def check_drilling(rel, parts, p, probe):
    f, fam = [], FAMILIES[3]
    t = read_tables(rel / "drilling_templates.md")
    members = need(t, "drilling_templates.md", "members", f, fam)
    holes = need(t, "drilling_templates.md", "holes", f, fam)
    if members is None or holes is None:
        return f
    mem = {r.get("member"): r for r in members}
    for stem, dias in drilled_members(parts, probe).items():
        if stem not in mem:
            f.append(f"FAIL {fam} drilling_templates.md: drilled member {stem} has no template row")
            continue
        r = mem[stem]
        for k in ("datum", "method"):
            if not r.get(k, "").strip():
                f.append(f"FAIL {fam} drilling_templates.md: {stem} has no {k}")
        hd = {round(num(h.get("diameter mm")) or 0.0, 2) for h in holes if h.get("member") == stem}
        if not hd and dias:
            f.append(f"FAIL {fam} drilling_templates.md: {stem} has no hole rows")
        for d in sorted(dias - hd):
            f.append(f"FAIL {fam} drilling_templates.md: {stem} STEP hole D{d:g} is not in its hole table")
    if "plywood" not in mem:
        f.append(f"FAIL {fam} drilling_templates.md: plywood has no template row")
    else:
        want = len(leaf(p, "base.plywood_bolts"))
        have = sum(1 for h in holes if h.get("member") == "plywood")
        if have != want:
            f.append(f"FAIL {fam} drilling_templates.md: plywood hole rows {have}, base.plywood_bolts has {want}")
    for r in members:
        tpl = r.get("template", "")
        for m_ in re.findall(r"release/templates/[\w.\-]+\.png", tpl):
            if not (ROOT / m_).is_file():
                f.append(f"FAIL {fam} drilling_templates.md: {r.get('member')} names {m_}, file absent")
    for need_png in ("drill_ring", "stabilizer_ring", "descent_arm"):
        if need_png in mem and ".png" not in mem[need_png].get("template", ""):
            f.append(f"FAIL {fam} drilling_templates.md: {need_png} needs a 1:1 paper template PNG")
    return f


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


def aliases(stem):
    return {stem, stem.replace("_", " ")}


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
    low = path.read_text(encoding="utf-8").lower()
    for phrase in ("locked out", "enable lamp", "coplanar", "box beside foot c", "before the stem", "bottom end"):
        if phrase not in low:
            f.append(f"FAIL {fam} assembly_order.md: required text '{phrase}' is absent")
    return f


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
    # every assembly step has an assembly operation row
    steps = (read_tables(rel / "assembly_order.md") or {}).get("steps") or []
    have = {r.get("step") for r in ops if r.get("process") == "assembly"}
    for s in steps:
        if s.get("no") not in have:
            f.append(f"FAIL {fam} basement_hours.md: assembly step {s.get('no')} has no hours row")
    if not (read_tables(rel / "basement_hours.md") or {}).get("day plan"):
        f.append(f"FAIL {fam} basement_hours.md: day plan table absent")
    return f


CHECKS = [check_bom, check_cut_list, check_print_list, check_drilling, check_welds, check_assembly, check_hours]


def run_all(rel=None):
    """{family: [failure lines]} for the release directory rel (default release/)."""
    rel = pathlib.Path(rel) if rel else ROOT / "release"
    parts, p, probe = built_parts(), params(), probe_instances()
    return {fam: fn(rel, parts, p, probe) for fam, fn in zip(FAMILIES, CHECKS)}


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
