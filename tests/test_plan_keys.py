"""Step 8.75.18t plan keys: the cold-read answer keys of research/sean/jig_test_plan.md Appendix B (O-24, O-25) and the plan rows that quote release figures,
held against the live release/ so a stale key fails (Q1 read 110.4 h and day 25 after the release moved).

Rows
O-24  Appendix B Q1 key equals the live release: the Totals grand-total row (hands), the printer machine hours row, the last day of the Day plan with hand work;
      Q7 key names the wood blocks with the BOM block length (DN 63 (v) 1)
O-25  the stripped copy for reader B removes the Q5 to Q7 facts from EVERY file of release/ (the first stripped copy kept them in bom.md and basement_hours.md);
      the changed-value copy for reader C changes 1540 to 1450 in every file that names 1540
T-09, T-11 plan rows quote no release figure that differs from the live release
Controls: the live key is the zero; a key with 110.4 / day 25 fires; a copy stripped in assembly_order.md alone keeps hits in other files and fires; the full strip reads 0."""
import pathlib
import re
import shutil

import pytest

import cad_helpers as H
import release_rows_lib as L

ROOT = L.ROOT
PLAN = ROOT / "research" / "sean" / "jig_test_plan.md"
REL = L.live_ctx().rel

# Q5 to Q7 facts (Appendix B): T-nut order and why, lockout before a hand goes under the ring, the wood blocks that hold the ring group
FACTS = {
    "Q5": r"T-nuts?[^|\n]*\b(before|into|ahead of|first)\b|\bbefore the stem\b|\bcrossbar nuts\b",
    "Q6": r"locked out|lock(?:s|ed)? out|lockout|enable lamp",
    "Q7": r"wood(?:en)? blocks?",
}


def q1_key(rel):
    """(hands hours, printer hours, last hand day) read from basement_hours.md."""
    t = (rel / "basement_hours.md").read_text(encoding="utf-8")
    hands = float(re.search(r"\|\s*grand total\s*\|\s*([\d.]+)\s*\|", t).group(1))
    printer = float(re.search(r"\|\s*printer machine hours[^|]*\|\s*([\d.]+)\s*\|", t).group(1))
    rows = L.tab(rel / "basement_hours.md", "day plan") or []
    last = max(int(L.num(r["day"])) for r in rows if any(h > 0 and "print set-up" not in a for a, h in L._work_items(r)))
    return hands, printer, last


def plan_rows():
    """Row id -> its line, for the table rows with six cells (the rows proper; the merge and control tables repeat ids with fewer cells)."""
    out = {}
    for ln in PLAN.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\|\s*([A-Z]-\d\d)\s*\|", ln)
        if m and len(ln.split("|")) >= 8:
            out.setdefault(m.group(1), ln)
    return out


def plan_q(n, text=None):
    text = text or PLAN.read_text(encoding="utf-8")
    sec = text.split("## Appendix B.")[1].split("## Pinned values")[0]
    return next(ln for ln in sec.split("\n") if re.match(r"^\|\s*%d\s*\|" % n, ln))


def q1_errors(row, key):
    hands, printer, day = key
    e = []
    if f"{hands:.2f}" not in row and f"{hands:.1f}" not in row:
        e.append(f"Q1 key does not state the live hands total {hands:.1f} h")
    if f"{printer:.1f}" not in row:
        e.append(f"Q1 key does not state the live printer hours {printer:.1f}")
    if not re.search(r"\bday %d\b" % day, row):
        e.append(f"Q1 key does not state the live last hand day {day}")
    return e


def block_length(rel):
    for rows in L.tables(rel / "bom.md").values():
        for r in rows:
            t = " ".join(r.values())
            if re.search(r"wood block", t, re.I):
                # the generated row reads "Wood 60 x 60 | 3 x 470 mm" (section, then count x length); the older "60 x 60 x 470" form is still read
                m = re.search(r"\d+(?:\.\d+)? x \d+(?:\.\d+)? x (\d+(?:\.\d+)?)", t) or re.search(r"\b\d+ x (\d+(?:\.\d+)?) mm\b", t)
                if m:
                    return m.group(1)
    return None


def q7_errors(row, length):
    e = []
    if not re.search(r"wood block", row, re.I):
        e.append("Q7 key does not name the wood blocks")
    if length is None:
        e.append("bom.md states no wood block length")
    elif not re.search(r"(?<![\d.])%s(?![\d.])" % re.escape(length), row):
        e.append(f"Q7 key does not state the block length {length}")
    return e


@H.label("discriminator", 8)
def test_O24_q1_key_equals_the_live_release():
    errs = q1_errors(plan_q(1), q1_key(REL))
    assert not errs, "; ".join(errs)


@H.label("discriminator", 8)
def test_O24_q7_key_names_the_wood_blocks_and_their_length():
    errs = q7_errors(plan_q(7), block_length(REL))
    assert not errs, "; ".join(errs)


@H.label("discriminator", 8)
@pytest.mark.parametrize("rid", ["T-09", "T-11"])
def test_plan_rows_quote_no_stale_release_figure(rid):
    row = plan_rows()[rid]
    hands, printer, day = q1_key(REL)
    stale = [m for m in re.findall(r"\b(\d{2,3}\.\d{1,2}) h\b|\((\d{2,3}\.\d)\)", row) for m in m if m and abs(float(m) - hands) > 0.05 and float(m) > 50]
    stale += [f"day {d}" for d in re.findall(r"\bday (\d+)\b", row) if int(d) != day]
    stale += re.findall(r"\bover \d+ days\b", row)
    assert not stale, f"{rid} quotes {stale}, the live release reads {hands:.2f} h, last hand day {day}"


# ---------------------------------------------------------------- O-25 copies
def release_files(rel):
    return sorted(p for p in rel.rglob("*.md"))


def fact_hits(rel, qs=("Q5", "Q6", "Q7")):
    n = 0
    for p in release_files(rel):
        t = p.read_text(encoding="utf-8")
        for q in qs:
            n += len(re.findall(FACTS[q], t, re.I))
    return n


def strip_copy(rel, dst, files=None, qs=("Q5", "Q6", "Q7")):
    """Copy release/ to dst and delete the Q5 to Q7 facts from the files named (default: every file): a table row holding a fact is dropped, in prose the
    sentence holding it is dropped."""
    shutil.copytree(rel, dst)
    for p in release_files(dst):
        if files is not None and p.name not in files:
            continue
        out = []
        for ln in p.read_text(encoding="utf-8").split("\n"):
            if ln.startswith("|"):
                if any(re.search(FACTS[q], ln, re.I) for q in qs):
                    continue
                out.append(ln)
            else:
                out.append(" ".join(s for s in re.split(r"(?<=[.;:])\s+", ln) if not any(re.search(FACTS[q], s, re.I) for q in qs)))
        p.write_text("\n".join(out), encoding="utf-8")
    return dst


def value_copy(rel, dst, old="1540", new="1450"):
    shutil.copytree(rel, dst)
    for p in release_files(dst):
        t = p.read_text(encoding="utf-8")
        p.write_text(re.sub(r"(?<![\d.])%s(?![\d.])" % old, new, t), encoding="utf-8")
    return dst


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_O25_zero_live_release_carries_the_q5_to_q7_facts():
    assert fact_hits(REL) > 0
    for q in ("Q5", "Q6", "Q7"):
        assert fact_hits(REL, (q,)) > 0, q


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_O25_full_strip_leaves_no_fact_in_any_release_file(tmp_path):
    d = strip_copy(REL, tmp_path / "b")
    assert fact_hits(d) == 0, [(p.name, q) for p in release_files(d) for q in FACTS if re.search(FACTS[q], p.read_text(encoding="utf-8"), re.I)]


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_O25_strip_of_assembly_order_alone_leaves_facts_elsewhere_and_fires(tmp_path):
    d = strip_copy(REL, tmp_path / "b", files={"assembly_order.md"})
    left = {p.name for p in release_files(d) if any(re.search(FACTS[q], p.read_text(encoding="utf-8"), re.I) for q in FACTS)}
    assert fact_hits(d) > 0 and left - {"assembly_order.md"}, "a strip limited to assembly_order.md must leave a fact in another file (the first stripped copy did)"


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_O25_value_copy_changes_1540_in_every_file(tmp_path):
    d = value_copy(REL, tmp_path / "c")
    assert not [p.name for p in release_files(d) if re.search(r"(?<![\d.])1540(?![\d.])", p.read_text(encoding="utf-8"))]
    assert any(re.search(r"(?<![\d.])1450(?![\d.])", p.read_text(encoding="utf-8")) for p in release_files(d))


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_control_O24_keys_fire_on_a_stale_figure():
    key = q1_key(REL)
    stale = "| 1 | How many hours | key | 110.4 h hands, 297.0 h printer, day 25 |"
    assert q1_errors(stale, key)
    good = f"| 1 | q | key | {key[0]:.1f} h hands, {key[1]:.1f} h printer, day {key[2]} |"
    assert not q1_errors(good, key)
    assert q7_errors("| 7 | q | the ring group rests on three wood blocks, 470 mm | x |", "470") == []
    assert q7_errors("| 7 | q | the ring group rests on three blocks | x |", "470")
    assert q7_errors("| 7 | q | three wood blocks, 450 mm | x |", "470")
