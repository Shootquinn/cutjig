"""Citation explosion watch (Step 14.9, Quinn 2026-12-20, R5b).

Counts APA in-text citations per sentence and per paragraph in reader text and flags
  (a) a sentence that cites the same source more than once;
  (b) a paragraph whose citations repeat one source on consecutive sentences.
It records; it does not gate. Exit 0 unless --controls fails.

Usage:
    python -X utf8 citation_watch.py FILE [FILE ...]
    python -X utf8 citation_watch.py --controls

Input: markdown or plain text. HTML comments, headings (#), caption lines (*Figure,
*Table) and everything from a "References" heading on are skipped. Each remaining
non-empty line is one paragraph.
"""
import re
import sys

AUTH = r"[A-Z][A-Za-z-]+(?: [A-Z][A-Za-z-]+)*(?: et al\.| & [A-Z][A-Za-z-]+)?"
YEAR = r"(?:\d{4}[a-z]?|n\.d\.)"
PAREN = re.compile(r"\(([^()]*?" + YEAR + r"[^()]*)\)")
ONE = re.compile(r"(" + AUTH + r"), " + YEAR)
NARR = re.compile(r"(" + AUTH + r") \(" + YEAR + r"\)")
ABBR = ["et al.", "n.d.", "p.", "pp.", "Eq.", "Eqs.", "e.g.", "i.e.", "Fig.", "No.", "Vol."]


def key(a):
    return a.split(" et al.")[0].split(" & ")[0].strip()


def cites(sentence):
    out = []
    for m in PAREN.finditer(sentence):
        for part in m.group(1).split(";"):
            o = ONE.search(part.strip())
            if o:
                out.append(key(o.group(1)))
    for m in NARR.finditer(sentence):
        out.append(key(m.group(1)))
    return out


def sentences(par):
    t = par
    for i, a in enumerate(ABBR):
        t = t.replace(a, a.replace(".", f"\x00{i}\x00"))
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z(])", t)
    res = []
    for s in parts:
        s = re.sub(r"\x00\d+\x00", ".", s)
        res.append(s)
    return res


def paragraphs(text):
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    pars = []
    for line in text.split("\n"):
        l = line.strip()
        if re.match(r"^#+\s*References\b", l) or l == "References":
            break
        if not l or l.startswith("#") or re.match(r"^\*?(Figure|Table) [A-Z]?\d", l):
            continue
        pars.append(l)
    return pars


def watch(text):
    rows, flags, total = [], [], 0
    for pi, par in enumerate(paragraphs(text), 1):
        sents = sentences(par)
        per = [cites(s) for s in sents]
        n = sum(len(c) for c in per)
        total += n
        if n:
            rows.append((pi, len(sents), n, [len(c) for c in per]))
        for si, c in enumerate(per, 1):
            for k in set(c):
                if c.count(k) > 1:
                    flags.append(f"(a) paragraph {pi} sentence {si}: {k} cited {c.count(k)} times")
        for si in range(1, len(per)):
            for k in set(per[si - 1]) & set(per[si]):
                flags.append(f"(b) paragraph {pi} sentences {si}-{si + 1}: {k} on consecutive sentences")
    return total, rows, flags


def report(name, text):
    total, rows, flags = watch(text)
    print(f"{name}: citations {total}; paragraphs with citations {len(rows)}; flags {len(flags)}")
    for pi, ns, n, per in rows:
        print(f"  paragraph {pi}: sentences {ns}, citations {n}, per sentence {per}")
    for f in flags:
        print(f"  FLAG {f}")
    return flags


def controls():
    zero = ("The INA228 accumulates trunk energy (Texas Instruments, 2022). The shunt is 10 mOhm. "
            "The HX711 reads at 80 samples/s (Avia Semiconductor, n.d.).\n"
            "Zhang et al. (2022) set the depth limit; the definition follows Zhou et al. (2017).")
    bad = ("The DM556 takes a series resistor (Leadshine, 2009) and its lowest step is 2.1 A (Leadshine, 2009).\n"
           "The INA228 accumulates energy (Texas Instruments, 2022). It converts in 540 us (Texas Instruments, 2022).")
    _, _, fz = watch(zero)
    tb, _, fb = watch(bad)
    ok = True
    for name, r in [("zero: clean text reads 0 flags", not fz),
                    ("zero: citations counted (4 in clean text)", watch(zero)[0] == 4),
                    ("known-bad: (a) same source twice in one sentence fires", any(f.startswith("(a)") for f in fb)),
                    ("known-bad: (b) same source on consecutive sentences fires", any(f.startswith("(b)") for f in fb))]:
        print(f"control {'PASS' if r else 'FAIL'}: {name}")
        ok &= r
    return 0 if ok else 1


def main():
    args = sys.argv[1:]
    if not args or args == ["--controls"]:
        sys.exit(controls())
    rc = controls()
    for a in args:
        report(a, open(a, encoding="utf-8").read())
    sys.exit(rc)


if __name__ == "__main__":
    main()
