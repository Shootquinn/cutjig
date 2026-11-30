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
import check_stack  # noqa: E402
import sketch_common as sc  # noqa: E402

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
    a row of this spec must have a record certifier or be declared."""
    rows = {r["id"] for r in spec.get("features", [])}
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
    return out


# ---------------------------------------------------------------- checks (readers land at 1.5 (c))

def _not_yet(cid, need):
    def fn(ctx):
        _cfg(ctx, cid)
        issues = chain_spec_issues(ctx.spec) if cid in ("S6-3", "S6-4", "S6-5", "S6-6", "S6-7", "S6-9") else []
        if issues:
            raise Content(sc._summ(issues))
        for fid, aid in need:
            _pieces(ctx, fid, aid)
        raise Content(f"{cid}: reader not written (1.5 (c), with its Z and B)")
    return fn


CHECKS = [
    ("S6-1", _not_yet("S6-1", [("drill_flange", SECTION_AXES), ("back_cap", SECTION_AXES), ("flange_bolts", SECTION_AXES)])),
    ("S6-2", _not_yet("S6-2", [("drill_bevel", SECTION_AXES), ("iris_bevel", SECTION_AXES), ("pinion_c", SECTION_AXES), ("iris_pinion_c", SECTION_AXES)])),
    ("S6-3", _not_yet("S6-3", [("pinion_c", SECTION_AXES), ("carriage_c", PLAN_AXES)])),
    ("S6-4", _not_yet("S6-4", [("support_box_c", SECTION_AXES), ("pinion_c", SECTION_AXES)])),
    ("S6-5", _not_yet("S6-5", [("race", SECTION_AXES), ("iris_pinion_c", SECTION_AXES)])),
    ("S6-6", _not_yet("S6-6", [("nut_housing_c", FULL_AXES), ("guide_c", FULL_AXES)])),
    ("S6-7", _not_yet("S6-7", [("roller_c", FULL_AXES), ("stabilizer_ring", FULL_AXES)])),
    ("S6-8", _not_yet("S6-8", [("rail_c", PLAN_AXES)])),
    ("S6-9", _not_yet("S6-9", [("rod", SECTION_AXES), ("callout_iris", FULL_AXES)])),
    ("S6-10", _not_yet("S6-10", [("ring", SECTION_AXES)])),
    ("S6-11", _not_yet("S6-11", [("motor23_c", SECTION_AXES), ("motor17_c", SECTION_AXES)])),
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


def reported(ctx):
    """Key-only items get values at (c) with the S3 loads() rewrite (cut case removed, static_lateral added); every
    needs_drawing item reads 'not drawn' until the figure exists. On the stub every item is None: RPT reads cause absent
    only when all missing items need drawing, so the key-only items are listed here as None with the basis 'reader at
    1.5 (c)' and RPT is red (content) on the stub, as STUB_CAUSE states."""
    items = {}
    for it in ctx.spec.get("reported_items") or []:
        items[it["id"]] = {"value": None, "basis": "reader at 1.5 (c)" if not it.get("needs_drawing") else "not drawn", "tag": None}
    rows = [(k, v["value"], v["basis"]) for k, v in items.items()]
    return {"id": "reported", "result": "pass", "rows": rows, "items": items}


# Per-sketch tables (check_sketch.sketch_table). Every S6 check reads drawn patches and fails closed on the drill-axis
# stub; the content evidence is the S6-x B fixtures in run 1 (1.5 (c)).
_ABS = ("absent", "red (absent, fail-closed; content evidence run 1, S6-x B fixtures 1.5 (c))")
_ABS_K = ("absent", "red (absent, fail-closed; content evidence run 1)")
_CON = ("content", "red (content: key-only reported items have no reader before 1.5 (c))")
STUB_EXPECT = {"guard": ["K1", "K2", "K3", "K5", "X1", "SYM"],
               "red": ["K4", "K6", "K7", "K8", "K9", "S6-1", "S6-2", "S6-3", "S6-4", "S6-5", "S6-6", "S6-7", "S6-8", "S6-9", "S6-10", "S6-11", "RPT"]}
_K8C = ("content", "red (content: section convention 4 converse reads the Axes 1 crop as the whole band, so rows drawn in section_full only read as missing; harness item 1.5 (c))")
STUB_CAUSE = {"K6": _ABS_K, "K7": _ABS_K, "K8": _K8C, "RPT": _CON,
              **{k: _ABS for k in ("S6-1", "S6-2", "S6-3", "S6-4", "S6-5", "S6-6", "S6-7", "S6-8", "S6-9", "S6-10", "S6-11")}}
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
}
K_CHECKS = ["K1", "K2", "K3", "K4", "K5", "K6", "K7", "K8", "K9"]

# 1.5 step 0 R4: the record set of an S6 revision. No side file of S6 is read downstream (S6 is drawn last, Design
# Notes 5); the figure and the checks record are the revision outputs.
RECORD_SET = ()
