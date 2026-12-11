"""Step 8.7.2 table generator. Writes release/*.md and release/templates/*.png from the build of record.
    python release/gen_release.py
Inputs: parts_cache/step8, results/probes/step8_parts.json (masses, print bbox, STEP holes), results/step8_print_time.json, params.yaml,
release/templates/outlines.json (release/extract_outlines.py, read from the STEP files). Counts of fasteners are counted from the head proxies in the probe
(build_parts/step8_heads.py) and from params callouts; lengths not given by params are ASSUMED and marked so.
Tags: MEASURED (probe, STEP), DERIVED (arithmetic on those), DECLARED (standard or ruling), ASSUMED (working value)."""
import json
import math
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
REL = ROOT / "release"
sys.path.insert(0, str(REL))
import release_check as RC  # noqa: E402

PARTS = RC.built_parts()
PROBE = RC.probe_instances()
P = RC.params()
PT = json.loads((ROOT / "results" / "step8_print_time.json").read_text(encoding="utf-8"))
OUT = json.loads((REL / "templates" / "outlines.json").read_text(encoding="utf-8"))
COL = {"a": 150.0, "b": 30.0, "c": 270.0}
sys.path.insert(0, str(ROOT))
from build_parts import bom_tools as BT  # noqa: E402

N = BT.jig_counts(P)                                           # counts of the build of record (parts_cache/step8, params.yaml)
L_ = lambda k: RC.leaf(P, k)                                   # params leaf value
BAR = L_("jackscrew.bar_length")                               # lead screw bar cut length, mm
PARK_ABOVE_START = round(L_("upper.park_stroke") - L_("upper.travel_max"), 2)   # parking position above the start position, mm
CAPTURE_ROOM = round(L_("upper.travel_max") + L_("guide.capture_margin"), 2)
PAD_TOL = L_("descent.pad_coplanar_tol")
SHIMS = L_("descent.shim_set")
SHIM_TXT = ", ".join(f"{x:g}" for x in SHIMS[:-1]) + f" and {SHIMS[-1]:g} mm"
STALL_N = L_("liftload.f_stall_up")                            # per-screw stall-up force, N
RATED_N = L_("stop.rated_load")                                # one-pad bound at the pad, N
# Electrics of DN 63 (p) (Sean 2026-12-09): not params leaves; DECLARED here once.
N_DRIVERS = 3
VREF_V = 0.75
SUPPLY_V = 24
SUPPLY_A = round(N_DRIVERS * L_("liftmotor.rated_current"), 1)  # 3 x 2.0 A
DATUM_A = L_("jig.datum_a_above_floor")


def zmin(stem):
    """lowest z (z_S, MEASURED) of the first instance of a part in parts_cache/step8."""
    i = PARTS[stem]["instances"][0]
    return i["bbox"][2]


def ids(stem):
    return [i["id"] if isinstance(i, dict) else i for i in PARTS[stem]["instances"]]


def table(head, rows, align=None):
    s = "| " + " | ".join(head) + " |\n|" + "|".join("---" for _ in head) + "|\n"
    for r in rows:
        s += "| " + " | ".join(str(c).replace("|", "/") for c in r) + " |\n"
    return s


def write(name, text):
    (REL / name).write_text(text, encoding="utf-8")


def f1(x):
    return f"{x:.1f}"


# plain names of the parts; the stem is the file name of the part's model (output/step8/<stem>.step) and stays only in the key columns
NAME = {
    "anchor_block": "anchor block", "anchor_cover": "anchor cover", "bottom_bracket": "bottom bracket", "cleat_block": "cleat block",
    "collet": "collet", "column": "column", "descent_arm": "arm", "descent_pad": "descent pad", "descent_post": "arm post",
    "drill_ring": "drill ring", "foot_saddle": "foot saddle", "holder": "holder", "jackscrew": "lead screw", "liftmotor": "lift motor",
    "link_pipe": "link pipe", "link_socket": "link socket", "loadcell_box": "cell box", "loadcell_carrier": "load-cell carrier",
    "loadcell_seat": "load-cell seat", "rail": "rail", "roller_carrier": "roller carrier", "stabilizer_ring": "stabilizer ring",
    "stand_receiver": "stand receiver", "t_crossbar": "crossbar", "t_joint": "corner bracket", "t_stem": "stem", "tie_segment": "tie arc",
    "top_bracket": "top bracket", "top_guide": "top guide", "tower": "tower", "washer": "PTFE washer", "wingnut": "wingnut",
}


# ============================================================ 1. print list
GROUP = {"tie_segment": "tie_seg"}
ORIENT = {
    "foot_saddle": "lying on the across-bar side (a, b: turned +90 deg about X; c: turned +90 deg about Y), supports under the socket; the socket walls bend in the layer plane",
    "stand_receiver": "flange face on the bed, axis along printer Z",
    "collet": "large end on the bed, axis along printer Z",
    "holder": "flange face on the bed (turned over, Rx 180)",
    "wingnut": "skirt bottom on the bed",
    "tower": "upright on its base flange, axis along printer Z; guide cap flat",
    "tie_segment": "flat on the bed, 12 thick along Z",
    "link_socket": "rotated back by the position azimuth (footprint square to the bed), pipe bores along printer Z",
    "top_bracket": "flange face on the bed, the column radial direction along printer Z (turned about Z by minus the column azimuth, then +90 deg about Y)",
    "bottom_bracket": "flange face on the bed, the column radial direction along printer Z (turned about Z by minus the column azimuth, then +90 deg about Y); arm and web in the layer plane",
}
PRINT_ROWS, PRINT_H, MASS_RANGE = [], {}, []
for stem, m in PARTS.items():
    if m.get("material") != "printed":
        continue
    g = PT["groups"][GROUP.get(stem, stem)]
    inst = ids(stem)
    mx = [0.0, 0.0, 0.0]
    masses = []
    for i in inst:
        pb = PROBE[i]["print_bbox"]
        mx = [max(a, b) for a, b in zip(mx, pb)]
        masses.append(PROBE[i]["mass_kg"])
    n = len(inst)
    PRINT_ROWS.append([stem, n, ORIENT[stem], f1(mx[0]), f1(mx[1]), f1(mx[2]),
                       f"{sum(masses) / n:.3f}",
                       f"{g['machine_h'] / n:.2f}", f"{g['machine_h']:.1f}", ""])
    PRINT_H[stem] = g["machine_h"]
    if max(masses) - min(masses) > 1e-3:
        MASS_RANGE.append(f"{stem} {min(masses):.3f} to {max(masses):.3f}")
PRINT_TOTAL = round(sum(PRINT_H.values()), 1)
collet_each = PT["groups"]["collet"]["machine_h"] / 7
H_ONE = PT["total_machine_h_one_collet_size"]
FIL_KG = sum(g["extruded_cm3"] + g["support_cm3"] + g["brim_cm3"] for g in PT["groups"].values()) * RC.leaf(P, "printed.density") / 1e6

# print queue: slicer pass first; one collet size; other collets on demand
QUEUE = [
    ("foot_saddle x3", "foot_saddle", PT["groups"]["foot_saddle"]["machine_h"], "needed first: base and columns stand in them"),
    ("tower x3", "tower", PT["groups"]["tower"]["machine_h"], "carry rail tops, tie arcs and top guides"),
    ("tie_segment x9", "tie_segment", PT["groups"]["tie_seg"]["machine_h"], "9 arcs, 2 or 3 per print job"),
    ("top_bracket x3, bottom_bracket x3", "brackets", PT["groups"]["top_bracket"]["machine_h"] + PT["groups"]["bottom_bracket"]["machine_h"], "for the ring group"),
    ("link_socket x6", "link_socket", PT["groups"]["link_socket"]["machine_h"], "for the ring group; the sockets join the two rings"),
    ("stand_receiver x1", "stand_receiver", PT["groups"]["stand_receiver"]["machine_h"], "for the core stand"),
    ("holder x1", "holder", PT["groups"]["holder"]["machine_h"], "for the core stand"),
    ("wingnut x1", "wingnut", PT["groups"]["wingnut"]["machine_h"], "for the core stand"),
    ("collet x1 (first size, 100 mm)", "collet1", collet_each, "one size first; fit-check the stand with it"),
    ("collet x6 (90, 92.5, 95, 97.5, 102.5, 105 mm) on demand", "collet6", collet_each * 6, "printed only when a core of that size is on the bench"),
]

PLAIN_JOB = {
    "foot_saddle x3": "3 foot saddles", "tower x3": "3 towers", "tie_segment x9": "9 tie arcs",
    "top_bracket x3, bottom_bracket x3": "3 top brackets and 3 bottom brackets", "link_socket x6": "6 link sockets",
    "stand_receiver x1": "1 stand receiver", "holder x1": "1 holder", "wingnut x1": "1 wingnut",
    "collet x1 (first size, 100 mm)": "1 collet (first size, 100 mm)",
    "collet x6 (90, 92.5, 95, 97.5, 102.5, 105 mm) on demand": "6 collets (90, 92.5, 95, 97.5, 102.5 and 105 mm) on demand",
}


def share_counts():
    """(printed pieces, shop-made pieces, all pieces) from the Built parts rows, as release_check.printed_share reads them."""
    pcs = sum(r[3] for r in BUILT)
    pr = sum(r[3] for r in BUILT if r[2] == "printed")
    made = sum(r[3] for r in BUILT if r[2] not in ("bought", "whole-8020"))
    return pr, made, pcs


def print_list_md():
    n_pr = sum(r[1] for r in PRINT_ROWS)
    s = f"# Print list\n\nThis file lists the {n_pr} printed parts with print orientation, mass, hours and print order. Load the printer queue from the Print order table, and write the real hours beside the plan as each job finishes.\n\n"
    s += (f"The plan is {PRINT_TOTAL} h against the {RC.HOURS_CAP:g} h cap. It comes from the model volume at a working print rate of {PT['rate_cm3_per_h']:g} cm3/h, and the slicer pass replaces it with real hours. "
          f"Mass is the solid CF-PC mass at {RC.leaf(P, 'printed.density'):g} kg/m3, so filament use is lower. Hours each are the planned machine hours of the part group divided by its count. "
          "The Part column holds the file name of the part's model, and the last column gives its plain name.\n\n")
    s += "## Printed parts\n\n" + table(["Part", "Qty", "Orientation", "Bbox x", "Bbox y", "Bbox z", "Mass kg each", "Hours each", "Hours total", "Real hours (record)", "Plain name"],
                                         [r + [NAME[r[0]]] for r in PRINT_ROWS])
    s += (f"\nThe plan total is {PRINT_TOTAL} h of the {RC.HOURS_CAP:g} h cap, a margin of {round(RC.HOURS_CAP - PRINT_TOTAL, 1)} h. Printing one collet size only takes {H_ONE} h. "
          f"Filament use is about {FIL_KG:.1f} kg (extruded, support and brim volume at 1.25 g/cm3).\n")
    s += f"\n## Print order\n\nRun a slicer pass on the foot saddle, tower and collet before the first print, so the supports and hours are real. Record the real hours in the right column and compare the running total with {PRINT_TOTAL}. Print one collet size first and the other six on demand.\n\n"
    cum, rows = 0.0, []
    rows.append(["0", "Slicer pass: foot saddle, tower, collet (no print)", 0, 0, "", "set the real hours per part here"])
    for k, (job, _, h, note) in enumerate(QUEUE, 1):
        cum += h
        rows.append([k, PLAIN_JOB[job], f1(h), f1(cum), "", note])
    s += table(["Order", "Job", "Planned h", "Cumulative h", "Real h (record)", "Note"], rows)
    s += f"\nCumulative with all seven collets {f1(cum)} h; with one collet size {f1(cum - collet_each * 6)} h.\n"
    pr_, made_, pcs_ = share_counts()
    s += (f"\n## Printed share\n\nPrinted share by part count: {pr_} of {made_} shop-made pieces = {100 * pr_ / made_:.1f} % printed; "
          f"{pr_} of {pcs_} all pieces = {100 * pr_ / pcs_:.1f} % (the whole 30-6060 pieces and bought parts count in the second figure only). The same figures appear in bom.md.\n")
    return s


# ============================================================ 2. BOM
def stock_flat(dims, kind):
    """smallest standard flat bar (width >= middle dim, thickness >= smallest dim), cut = largest + 3 (ASSUMED rule)."""
    d = sorted(dims, reverse=True)
    W = [20, 25, 30, 40, 50, 60, 70, 80, 100, 120, 150]
    T = [3, 4, 5, 6, 8, 10, 12, 15, 16, 20, 25, 30, 35, 40, 50, 60]
    w = next(x for x in W if x >= d[1])
    t = next(x for x in T if x >= d[2])
    return f"{kind} flat {w} x {t}", math.ceil(d[0] + 3)


def bb_dims(label):
    b = OUT["bbox"][label]["bbox"]
    return [b[3] - b[0], b[4] - b[1], b[5] - b[2]]


SHOP = {}       # stem -> (class, stock text, cut mm, note)
SHOP["cleat_block"] = ("sawn-drilled", "S235 flat 110 x 35", 42, "cut 42 long from the bar, mill to 110 x 42 x 32.5; keeper hole and pocket 20.2 x 17.5")
_arm_stk, _arm_cut = stock_flat(bb_dims("descent_arm_a"), "S235")
SHOP["descent_arm"] = ("machined", _arm_stk, _arm_cut, "plate 20 only: blank = outline envelope %.0f x %.0f x %.0f plus saw kerf; mill the outline and the tongue; 3 D6.6 holes (keeper, 2 post bolts); the post is a separate part" % tuple(sorted(bb_dims("descent_arm_a"), reverse=True)))
SHOP["descent_post"] = ("sawn-drilled", "S235 flat 40 x 15", 99, "40 x 15 x 96.86: saw 99 from the bar, face both ends square to 96.86 on the mill; 2 x D5.0 tap 14 deep in the bottom, 2 x D5.0 tap 12 deep in the top")
SHOP["descent_pad"] = ("sawn-drilled", "S235 flat 40 x 12", 15, "40 x 15 x 12; 2 x D6.6 with D11 x 6.5 counterbore")
for stem, kind, lab in (("loadcell_seat", "S235", "loadcell_seat_a"), ("loadcell_carrier", "S235", "loadcell_carrier_a"), ("roller_carrier", "S235", "roller_carrier_a"),
                        ("anchor_block", "6061", "anchor_block_a"), ("top_guide", "6061", "top_guide_a")):
    stk, cut = stock_flat(bb_dims(lab), kind)
    SHOP[stem] = ("machined", stk, cut, "blank = envelope %.0f x %.0f x %.0f plus saw kerf (working rule: smallest standard flat bar over the two smaller dims; see Open items, blank sizes)" % tuple(sorted(bb_dims(lab), reverse=True)))
anc_cover = stock_flat(bb_dims("anchor_cover_a"), "6061")


def _span(stem):
    b = PARTS[stem]["instances"][0]["bbox"]
    return max(b[3] - b[0], b[4] - b[1], b[5] - b[2])


PARTS_LEN = {k: _span(k) for k in ("column", "t_crossbar", "t_stem")}     # 30-6060 whole lengths from the model (MEASURED)
BED = RC.PRINT_MAX                                                          # printed.envelope_max, mm per axis
WHY = {
    "anchor_block": f"carries the lift screw stall force of {STALL_N:g} N through its bearing seat; a printed seat fails",
    "anchor_cover": f"holds the bearing seat of the anchor block closed under the same {STALL_N:g} N stall force",
    "cleat_block": f"bolted through the column wall, carries the arm load of {RATED_N:g} N",
    "descent_arm": f"the load at the pad, {RATED_N:g} N, fails a printed arm",
    "descent_post": f"carries the pad load as a tip moment of {L_('descent.post_tip_moment'):g} N m on tapped threads",
    "descent_pad": "the ring lands on it at the rated load at every capture; it is the wear face",
    "drill_ring": f"carries the drill and the stall force of {STALL_N:g} N per screw on tapped threads; the diameter is over the {BED:g} mm bed",
    "stabilizer_ring": f"carries the track roller studs and the link pipes; the diameter is over the {BED:g} mm bed",
    "loadcell_carrier": f"carries one third of the {RATED_N:g} N through the load cell; a printed carrier fails",
    "loadcell_seat": f"carries one third of the {RATED_N:g} N through the load cell; a printed seat fails",
    "roller_carrier": "the track roller stud bearing fails in a printed part",
    "top_guide": f"takes the stall force of {STALL_N:g} N at the nut stop face; a printed guide fails",
    "jackscrew": "thread and bearing journals; the bar is bought plain and only its ends are turned",
    "washer": "PTFE sheet; the printer prints CF-PC only",
}


def WHY_NOT_PRINTED(r):
    if r[2] == "printed":
        return "n.a. (printed)"
    if r[2] == "bought":
        return "n.a. (bought)"
    if r[2] == "whole-8020":
        return "n.a. (30-6060 stock on hand)"
    return WHY[r[0]]


def built_rows():
    rows = []
    cnt = lambda s: len(PARTS[s]["instances"])
    for stem, m in PARTS.items():
        if m.get("material") == "none":
            continue
        n = cnt(stem)
        if m["material"] == "printed":
            rows.append([stem, stem, "printed", n, "CF-PC (Prusament PC Blend Carbon Fiber)", f"{PRINT_H.get(stem, 0):.1f} h planned"])
        elif stem in ("column", "t_crossbar", "t_stem"):
            ln = round(PARTS_LEN[stem])
            rows.append([stem, stem, "whole-8020", n, f"30-6060 on hand, {ln} whole", "no cut"])
        elif stem == "anchor_block":
            rows.append(["anchor_block", stem, "machined", 3, SHOP[stem][1], SHOP[stem][3]])
            rows.append(["anchor_cover", stem, "machined", 3, f"{anc_cover[0]}", "cover 56 x 42 x 7, blank cut %d long" % anc_cover[1]])
        elif stem in SHOP:
            c, stk, cut, note = SHOP[stem]
            rows.append([stem, stem, c, n, stk, note])
        elif stem in ("drill_ring", "stabilizer_ring"):
            t = 12 if stem == "drill_ring" else 20
            sz = "6061-T6 plate 12 x 500 x 500" if stem == "drill_ring" else "6061-T6 plate 20 x 340 x 340"
            rows.append([stem, stem, "plate-jigsaw", 1, sz, "annular plate cut with a jigsaw and the drill press"])
        elif stem == "jackscrew":
            rows.append([stem, stem, "turned-bar", 3, "Tr14x3 RH bar, 1000 mm lengths", f"bar bought plain, cut to {BAR:g}, ends turned in the shop on the lathe (8 mm diameter x 11 long, 10 mm diameter x 30 long)"])
        elif stem == "washer":
            rows.append([stem, stem, "sheet", 1, "PTFE sheet 1.3 mm, 180 x 180", "cut outer diameter 172.1, bore as in drilling_templates.md; knife or circle cutter"])
        elif stem == "rail":
            rows.append([stem, stem, "bought", 6, "HIWIN HGR15, 1200 mm, uncut", "two per column; no cut, no spare"])
        elif stem == "liftmotor":
            rows.append([stem, stem, "bought", 3, "StepperOnline 17HS19-2004S1 (NEMA 17)", "on hand"])
        elif stem == "link_pipe":
            rows.append([stem, stem, "bought", 6, "3/4 in Sch 40 PVC, ASTM D1785, cut 722.0", "on hand; hacksaw cut"])
        elif stem == "loadcell_box":
            rows.append([stem, stem, "bought", 1, "enclosure 80 x 50 x 40 with M20 gland and 16 mm lamp", "4 wood screws to the plywood"])
        elif stem == "t_joint":
            rows.append([stem, stem, "bought", n, "80/20 8020-14089 corner bracket", f"{N['t_joint']} M6 T-nuts"])
        else:
            raise KeyError(stem)
    for r in rows:
        r.append(WHY_NOT_PRINTED(r))
    return rows


BUILT = built_rows()


def count_inst(prefix):
    return sum(1 for k in PROBE if k.startswith(prefix))


FAST_TIE_LAPS = 6
FASTENERS = [
    # item, standard, qty, where, basis
    ("M8 x 110 socket head cap screw 10.9", "ISO 4762", 12, "cleat block to column, 4 per column", f"{count_inst('head_cleat')} screw heads counted in the model; length leaves 6.1 mm past the nut"),
    ("M8 hex nut", "ISO 4032", 12, "cleat nuts on the far flank", f"{count_inst('nut_cleat_a_') + count_inst('nut_cleat_b_') + count_inst('nut_cleat_c_')} nuts counted in the model"),
    ("M8 washer D16 x 1.6", "ISO 7089", 12, "under each cleat nut", "one per bolt"),
    ("M8 x 80 socket head cap screw 8.8", "ISO 4762", 6, "load-cell seat clamp, 2 per column, snug 2 N m", "6 screw heads counted in the model"),
    ("M8 washer 24 x 2 (fender)", "ISO 7093-1", 6, "under the seat clamp heads on the strip", "ASSUMED thickness 2.5 mm in the model, standard 2 mm"),
    ("M6 x 100 socket head cap screw", "ISO 4762", 3, "keeper through the arm tongue into the cleat block", "set by the cleat block design"),
    ("M6 x 16 socket head cap screw", "ISO 4762", 6, "descent pad to arm post, 2 per pad", "6 screw heads counted in the model"),
    ("M6 x 30 socket head cap screw 8.8", "ISO 4762", 6, "arm post to arm plate, 2 per post from under the plate into the post bottom taps (10 engaged in the 14 deep tap)", f"{count_inst('head_post')} screw heads counted in the model"),
    ("M6 x 55 socket head cap screw", "ISO 4762", 12, "top guide cap to tower inserts, 4 per column", "set by the tower design"),
    ("M6 x 25 socket head cap screw", "ISO 4762", N["tower_skirt"], "tower skirt to roll-in T-nuts, 2 per tower", "set by the tower design"),
    ("M6 x 22 socket head cap screw", "ISO 4762", N["saddle"] + N["stand"], f"foot saddles {N['saddle']}, stand flange {N['stand']}", "12 per saddle and 8 for the stand receiver, set by the base design"),
    ("M6 x 25 socket head cap screw", "ISO 4762", N["plywood"], "plywood to bottom-slot T-nuts from below", f"{N['plywood']} holes in the plywood, set by the base design"),
    ("M6 x 16 socket head cap screw", "ISO 4762", N["t_joint"], f"corner brackets, {N['t_joint'] // N['brackets']} holes each", f"{N['t_joint'] // N['brackets']} holes per bracket, {N['brackets']} brackets"),
    ("M6 fender washer 18 OD", "ISO 7093-1 class", N["saddle"] + N["plywood"] + N["stand"], "under saddle (36) and plywood (42) and stand (8) heads", "one per bolt"),
    ("M6 roll-in T-nut, spring ball", "PZRT 3030 M6", N["roll_in_total"], f"{N['saddle']} saddle + {N['plywood']} plywood + {N['stand']} stand + {N['t_joint']} corner bracket + {N['tower_skirt']} tower skirt", "sum of the five counts; T-nuts go in before any part covers a slot"),
    ("M4 drop-in T-nut, 30 series", "M4 drop-in, 30 series slot", 96, "rails: 16 per rail on the column face", "6 rails x 16 holes over the column"),
    ("M4 x 16 socket head cap screw", "ISO 4762 / DIN 7984", 144, "rails 96 + 24 into tower inserts, rail block flanges 24", "rail and rail block hole counts from the design; tower insert depth ASSUMED"),
    ("M4 x 20 socket head cap screw", "ISO 4762", 12, "load-cell carrier to anchor flank, 4 per column", "ASSUMED length: wall 12 + 8 thread"),
    ("M4 x 12 socket head cap screw", "ISO 4762", 12, "anchor cover, 4 per column", "ASSUMED length"),
    ("5 x 12 shoulder screw, M4 thread", "ISO 7379", 9, "lift nut flange to drill ring, 3 per column", "38 mm bolt circle; 9 screw heads counted in the model; shoulder length ASSUMED from the 12 mm nut flange thickness"),
    ("M3 x 36 standoff", "DIN 7984 class, female-female", 12, "motor face to anchor underside, 4 per column", "36 mm, the coupling length"),
    ("M3 x 8 socket head cap screw", "ISO 4762", 24, "standoff ends, motor and anchor side", "ASSUMED length"),
    ("M2.5 x 8 screw", "ISO 4762", 6, "home switch on the top guide, 2 per column", "tapped 2.1 mm in the top guide"),
    ("M5 x 20 socket head cap screw", "ISO 4762", 12, "tie arc laps, 6 laps (nut under lower tongue) and 6 tower wing tongues", "the model has 18 holes of 5.5 mm and 6 of 6.4 mm"),
    ("M5 hex nut", "ISO 4032", 6, "tie arc laps", "one per lap"),
    ("M5 x 20 socket head cap screw", "ISO 4762", 12, "link socket to drill ring, 4 per socket", "12 of the 24 screw heads counted in the model; length ASSUMED: ring 12 + insert 8"),
    ("M5 x 30 socket head cap screw", "ISO 4762", 12, "link socket to stabilizer ring, 4 per socket", "length ASSUMED: ring 20 + insert 8"),
    ("M5 x 25 socket head cap screw", "ISO 4762", 12, "top bracket feet to drill ring, 4 per column, on washer plates", "12 screw heads counted in the model; length ASSUMED"),
    ("M5 x 30 socket head cap screw", "ISO 4762", 18, "bottom bracket arm to stabilizer ring from below, 6 per column", "18 screw heads counted in the model; length ASSUMED"),
    ("M5 x 50 screw with nylock nut", "ISO 4762 + ISO 10511", 12, "link pipe cross pins, 1 per pipe end", "one cross pin per pipe end; length ASSUMED (pipe 26.67 + 2 socket walls)"),
    ("M8 threaded rod x 300", "DIN 975", 6, "tower tie-down rods, 2 per tower, M8 tapped 20 deep in the column cell bores", "set by the tower design"),
    ("M8 nut + washer", "ISO 4032 / ISO 7089", 6, "rod nuts in the D16 pockets", "one per rod"),
    ("M6 bolt, length to suit the cell", "ISO 4762", 12, "load cell to seat 6 and carrier 6", "ASSUMED: the load cell is the user's; length fixed at the bench"),
    ("M6 x 16 screw (holder to stand)", "ISO 4762", 4, "holder 4 x D5.0 tapped", "ASSUMED"),
    ("M4 heat-set insert", "brass, D5.6 bore", 24, "tower rail inserts, 8 per tower", "24 holes of 5.6 mm in the model"),
    ("M5 heat-set insert", "brass, D6.4 bore", 60, "tower 6, link sockets 24, top bracket 12, bottom bracket 18", "60 holes of 6.4 mm in the model"),
    ("M6 heat-set insert", "brass, D8.0 bore", 12, "tower cap, 4 per tower", "12 holes of 8.0 mm in the model"),
    ("wood screw #6 x 3/4", "ASME B18.6.1", 4, "load-cell box to the plywood", "cell box mounting"),
]
SPARE = 0.10


def spares(q):
    return max(1, math.ceil(q * SPARE)) if q > 6 else 0


STOCK_BLANK_RULE = "smallest standard flat bar over the two smaller dimensions, cut = longest dimension + 3 mm"

# Closing action for an ASSUMED fastener length or value: first matching key wins (substring of the item text).
OI_CLOSE = [
    ("M8 washer 24 x 2", "Measure the fender washer in hand (standard 2 mm; the model uses 2.5 mm) and confirm the seat clamp stack"),
    ("shoulder screw", "Measure the lift nut flange thickness in hand and confirm the shoulder length before ordering"),
    ("M4 x 16", "Measure the tower insert depth after heat-setting and confirm the 16 mm screw leaves the thread engaged"),
    ("M6 bolt, length to suit the cell", "Cut the bolt to the load cell in hand at the bench (seat 6 and carrier 6)"),
    ("M5 x 50", "Measure the pipe end plus the two socket walls at the bench and buy the next standard length"),
]
OI_DEFAULT = "Measure the stack named in Where at the bench when the part is fitted and buy the next standard length"


def bom_md():
    n_rows = len(FASTENERS)
    s = "# Bill of materials\n\nThis file lists every part the build uses: the parts made in the shop, the parts bought or already owned, the stock to buy and the fasteners. Order from it, and lay the parts out against it at the start of the build.\n\n"
    s += "## How to read the Basis column\n\n"
    s += "Counts of built parts come from the model. Fastener counts come from the screw heads in the model and from the bolt callouts of the design. Lengths that the design does not give are working values, each with a row in the Open items table. Spares are 10 % on fasteners (a working value), 0 on rails and 2 on rail blocks (HGH15CA).\n\n"
    s += "Status on every Bought row: owned (in the shop now), ordered (paid, not yet arrived), buy (not yet ordered) or user's (supplied by the user of the jig, such as the load cells). The Basis cell says where a value comes from:\n\n"
    s += "- DECLARED: set by the design (a standard, a part number or a decision).\n- DERIVED: worked out from the model.\n- ASSUMED: a working value; confirm at the bench. Each one names its row in the Open items table.\n- MEASURED: read from the model or a file when the table was written.\n- user's: supplied by the user and not bought here.\n\n"
    s += "## Built parts\n\nThe last column is the plain name. Part and Cache part hold the file name of the part's model (output/step8/<name>.step); the anchor cover shares the anchor block's model file.\n\n"
    s += table(["Part", "Cache part", "Class", "Qty", "Stock or SKU", "Note", "Why not printed", "Name"], [r + [NAME[r[0]]] for r in BUILT])
    pr, made, pcs = share_counts()
    s += f"\nPieces {pcs}; printed {pr}; shop-made (printed + sawn, drilled, machined, plate, turned, sheet) {made}. Printed share by part count: {pr} of {made} shop-made pieces = {100 * pr / made:.1f} %; {pr} of {pcs} all pieces = {100 * pr / pcs:.1f} %.\n"

    OPEN = []

    def oi(value, where, closes, closed_at):
        OPEN.append((value, where, closes, closed_at))
        return f"OI-{len(OPEN)}"

    spools = math.ceil(FIL_KG / 0.8)
    o_bear = oi("Anchor and guide bearing bore and seat sizes (ID 10 x OD 26)", "Bought: Anchor and guide bearings", "Confirm the bearing size against the lift-stack note in the top-end release before ordering", "before the bearings are ordered")
    o_coup = oi("Shaft coupling bore sizes (motor shaft 5 mm, screw end D8)", "Bought: Shaft coupling", "Measure the motor shaft in hand and the turned screw end; order the coupling bores to match", "before the couplings are ordered")
    o_drv = oi("Step-stick driver model and Vref setting", "Bought: step-stick drivers", f"Name the driver model at the bench and set Vref {VREF_V:g} V with a meter before the first powered check", "assembly step 23")
    o_stock = oi("Blank sizes in Stock to buy", "Stock to buy", f"Check each blank against the supplier's bar sizes (rule: {STOCK_BLANK_RULE})", "before the stock is ordered")
    o_spare = oi("Fastener spares of 10 %", "Fasteners and inserts", "Confirm the spares count when the packs are chosen", "when the fasteners are ordered")

    bought = [
        # item, SKU or standard, qty, spares, owned, status, buy, basis, note
        ["Linear rail", "HIWIN HGR15, 1200 mm, uncut", 6, 0, "6 owned (4 kit + 2 ordered 2026-12-08)", "owned (2 of the 6 ordered 2026-12-08)", 0, "DECLARED", "two per column on the inboard face; no cut, no spare"],
        ["Rail block", "HIWIN HGH15CA", 6, 2, "8 owned (4 kit blocks x 2 kits)", "owned", 0, "DECLARED", "one per carriage, 6 used, 2 kit blocks spare, none bought"],
        ["Lift motor", "StepperOnline 17HS19-2004S1, NEMA 17", 3, 0, "on hand (at least 6 NEMA 17)", "owned", 0, "DECLARED", "one per column"],
        ["Step-stick driver", f"step-stick motor driver, Vref {VREF_V:g} V (Sean's own; model named at the bench)", N_DRIVERS, 0, "on hand", "owned", 0, f"user's, ASSUMED model ({o_drv})", "one per lift motor; the drivers are not bought"],
        ["Power supply", f"{SUPPLY_V} V DC supply sized for {N_DRIVERS} x {L_('liftmotor.rated_current'):.1f} A = {SUPPLY_A:.1f} A", 1, 0, "buy", "buy", 1, "DECLARED", "feeds the three drivers through the isolator"],
        ["Isolator", f"2-pole DC isolator rated for {SUPPLY_V} V DC and at least {SUPPLY_A:.1f} A, with a lockout hasp", 1, 0, "buy", "buy", 1, f"DECLARED", "cuts both supply poles; the padlock and the lockout tag hang on the hasp"],
        ["Padlock", "padlock that fits the isolator hasp", 1, 0, "on hand", "owned", 0, "DECLARED (owned)", "locks the isolator open while the drivers are locked out"],
        ["Lockout tag", "lockout tag for the isolator hasp", 1, 0, "buy", "buy", 1, "DECLARED", "hung on the isolator hasp while the drivers are locked out"],
        ["Lift nut", "Dold Mechatronik EBFM14x3 item 25465 RH, gunmetal flange nut DIN 103", 3, 0, "buy", "buy", 3, "DECLARED", "lubricate with the KP2K-30 grease below"],
        ["Lead screw bar", "Tr14x3 RH, 1000 mm lengths", 3, 0, "buy", "buy", 3, "DECLARED", f"bar bought plain, cut to {BAR:g} mm, ends turned in the shop"],
        ["Track roller", "Schaeffler KRE32-PP-A, stud M12x1.5, collar de 15", 3, 0, "buy", "buy", 3, "DECLARED", "the M12x1.5 nut comes with the roller; tighten it to 22 N m"],
        ["Corner bracket", "80/20 8020-14089", N["brackets"], 0, "buy", "buy", N["brackets"], "DECLARED", f"{N['t_joint'] // N['brackets']} holes, 57 mm legs"],
        ["Roll-in T-nut", f"PZRT 3030 M6 spring-ball, {N['pack_size']}-pack", N["roll_in_total"], N["spares"], f"buy {N['packs']} packs", "buy", f"{N['packs']} packs of {N['pack_size']}", "DECLARED, fit by use", "see Fasteners for the split"],
        ["PVC pipe", "3/4 in Sch 40, ASTM D1785, OD 26.67 wall 2.87", 6, 0, "on hand", "owned", 0, "DECLARED", "6 cuts of 722.0 = 4332 mm"],
        ["Load cell", "beam cell, user's (cells, electronics and signal processing are the user's)", 3, 0, "3 owned (the user's)", "user's", 0, "user's", "one under each anchor; fillers if running without cells"],
        ["Cell box", f"enclosure 80 x 50 x 40, M20 gland, {L_('loadcell.lamp_hole_d'):g} mm enable lamp", 1, 0, "buy", "buy", 1, "DECLARED", "3 cell leads and 1 supply lead enter through the gland; the lamp is wired at assembly step 23"],
        ["Anchor and guide bearings", "ID 10 x OD 26 deep groove or angular contact (26 mm seats in the anchor block and top guide)", 9, 0, "buy", "buy", 9, f"ASSUMED ({o_bear})", "2 per anchor block and 1 per top guide, from the 20, 26 and 18 mm bores"],
        ["Shaft coupling", "5 mm to 8 mm flexible, 20 long", 3, 0, "buy", "buy", 3, f"ASSUMED ({o_coup})", "joins each lift motor shaft to its lead screw"],
        ["Jackscrew locknut", "M10 x 0.75", 3, 0, "buy", "buy", 3, "DECLARED", "one per lead screw"],
        ["Home switch", "microswitch, 2 x M2.5", 3, 0, "on hand", "owned", 0, "DECLARED (owned)", "mounts on the top guide with 2 M2.5 screws"],
        ["Grease", "KP2K-30 (DIN 51502, NLGI 2 EP)", 1, 0, "buy", "buy", 1, "DECLARED", "for the lift nuts and lead screws"],
        ["Steel shim set", f"steel shim stock {SHIM_TXT}", 1, 0, "buy", "buy", 1, "DECLARED", f"goes under the three descent pads, set coplanar to {PAD_TOL:g} mm"],
        ["Filament", "Prusament PC Blend Carbon Fiber, 800 g spool", spools, 1, "buy", "buy", spools + 1, "DERIVED", f"{FIL_KG:.1f} kg from the print plan; {spools} spools = {spools * 0.8:.1f} kg, one more for reprints"],
    ]
    s += "\n## Bought\n\n" + table(["Item", "SKU or standard", "Qty", "Spares", "Owned", "Status", "Buy", "Basis", "Note"], bought)
    s += "\n## Stock to buy\n\n"
    stock = [
        ["S235 flat 110 x 35", "200 mm", 1, "cleat_block", "3 cuts of 42 + kerf"],
        [SHOP["descent_arm"][1], "500 mm", 1, "descent_arm", f"3 plate blanks of {SHOP['descent_arm'][2]} + kerf"],
        [SHOP["descent_post"][1], "320 mm", 1, "descent_post", f"3 posts, cut {SHOP['descent_post'][2]} + kerf, faced to 96.86"],
        ["S235 flat 40 x 12", "100 mm", 1, "descent_pad", "3 cuts of 15"],
        [SHOP["loadcell_seat"][1], "300 mm", 1, "loadcell_seat", f"3 cuts of {SHOP['loadcell_seat'][2]}"],
        [SHOP["loadcell_carrier"][1], "300 mm", 1, "loadcell_carrier", f"3 cuts of {SHOP['loadcell_carrier'][2]}"],
        [SHOP["roller_carrier"][1], "200 mm", 1, "roller_carrier", f"3 cuts of {SHOP['roller_carrier'][2]}"],
        [SHOP["anchor_block"][1], "200 mm", 1, "anchor_block", f"3 cuts of {SHOP['anchor_block'][2]}"],
        [anc_cover[0], "200 mm", 1, "anchor_cover", f"3 cuts of {anc_cover[1]}"],
        [SHOP["top_guide"][1], "350 mm", 1, "top_guide", f"3 cuts of {SHOP['top_guide'][2]}"],
        ["S235 flat 25 x 3", "1000 mm", 1, "spreader strips", "3 x 110 (cleat), 3 x 90 (seat clamp), 3 x 110 (ring-top washer plates)"],
        ["S235 flat 40 x 3", "300 mm", 1, "washer plates", "6 plates 40 x 40 x 3 under the block bolts"],
        ["S235 flat 60 x 2", "1700 mm", 1, "floor strips", "952 and 644 under the bars"],
        ["6061-T6 plate 12 x 500 x 500", "1 sheet", 1, "drill_ring", "ring outline 493.8 x 492"],
        ["6061-T6 plate 20 x 340 x 340", "1 sheet", 1, "stabilizer_ring", "ring OD 330"],
        ["PTFE sheet 1.3", "180 x 180", 1, "washer", ""],
        ["Tr14x3 RH bar", "3 x 1000 mm", 3, "jackscrew", "bar bought plain"],
        ["M8 threaded rod", "2000 mm", 1, "tower rods", "6 cuts of 300"],
        ["Plywood 3/4 in (19.05)", "914.4 x 914.4", 1, "plywood base", "3 ft x 3 ft panel; trim if bought larger"],
    ]
    s += table(["Stock", "Size", "Qty", "Feeds", "Note"], [[a, b, c, NAME.get(d, d), e] for a, b, c, d, e in stock])
    s += f"\nBlank sizes follow the rule: {STOCK_BLANK_RULE} (a working value, {o_stock}).\n"
    s += "\n## Fasteners and inserts\n\n"
    rows = []
    for a, b, c, d, e in FASTENERS:
        if "ASSUMED" in e:
            close = next((t for k, t in OI_CLOSE if k in a), OI_DEFAULT)
            e = e + f" ({oi(a + ' length or value', 'Fasteners: ' + d, close, 'at fit-up')})"
        rows.append([a, b, c, spares(c), d, e])
    s += table(["Item", "Standard", "Qty", "Spares", "Where", "Basis"], rows)
    s += f"\nSpares are 10 % of any count above 6 (a working value, {o_spare}).\n"
    s += "\n## Open items\n\nEvery working value above, with what closes it and when.\n\n"
    s += table(["Open item", "Value", "Where", "What closes it", "When"], [[f"OI-{k}", v, w, c, t] for k, (v, w, c, t) in enumerate(OPEN, 1)])
    return s


# ============================================================ 3. cut list
def cut_md():
    s = ("# Cut list\n\nThis file lists every saw cut, with the stock each cut comes from. Use it at the saw.\n\n"
         "The 30-6060 members are whole stock pieces from bom_stock_allocation.md, so none is cut, mitred or bought. Rails are not cut and are not on this list. "
         "Kerf 3 mm, a working value to confirm with the blade in hand. The Part column holds the file name of the part's model where the part has one, and the Name column gives its plain name.\n\n## Cuts\n\n")
    rows = [
        ["30-6060", "30 x 60 profile", 1540, 1540, 3, "column a, b, c", "whole, no cut; 4 on hand, 1 spare"],
        ["30-6060", "30 x 60 profile", 952, 952, 1, "t_crossbar", "whole, no cut; the 1 piece on hand"],
        ["30-6060", "30 x 60 profile", 644, 644, 1, "t_stem", "whole, no cut; 1 of the 2 on hand"],
        ["S235 flat 110 x 35", "bar 200", "-", 42, 3, "cleat_block", "hacksaw, then mill to 110 x 42 x 32.5"],
        [SHOP["descent_arm"][1], "bar 500", "-", SHOP["descent_arm"][2], 3, "descent_arm", "hacksaw plate blank"],
        [SHOP["descent_post"][1], "bar 320", "-", SHOP["descent_post"][2], 3, "descent_post", "hacksaw, then face both ends to 96.86"],
        ["S235 flat 40 x 12", "bar 100", "-", 15, 3, "descent_pad", ""],
        [SHOP["loadcell_seat"][1], "bar 300", "-", SHOP["loadcell_seat"][2], 3, "loadcell_seat", ""],
        [SHOP["loadcell_carrier"][1], "bar 300", "-", SHOP["loadcell_carrier"][2], 3, "loadcell_carrier", ""],
        [SHOP["roller_carrier"][1], "bar 200", "-", SHOP["roller_carrier"][2], 3, "roller_carrier", ""],
        [SHOP["anchor_block"][1], "bar 200", "-", SHOP["anchor_block"][2], 3, "anchor_block", ""],
        [anc_cover[0], "bar 200", "-", anc_cover[1], 3, "anchor_cover", ""],
        [SHOP["top_guide"][1], "bar 350", "-", SHOP["top_guide"][2], 3, "top_guide", ""],
        ["S235 flat 25 x 3", "bar 1000", "-", 110, 6, "cleat strip 3, ring-top washer plate 3", "hacksaw"],
        ["S235 flat 25 x 3", "bar 1000", "-", 90, 3, "seat clamp strip", ""],
        ["S235 flat 40 x 3", "bar 300", "-", 40, 6, "washer plate under block bolts", "3 x 40 x 40"],
        ["S235 flat 60 x 2", "bar 1700", "-", 952, 1, "floor strip, crossbar", ""],
        ["S235 flat 60 x 2", "bar 1700", "-", 644, 1, "floor strip, stem", ""],
        ["PVC 3/4 in Sch 40", "pipe on hand", "-", 722, 6, "link_pipe", "hacksaw, deburr the bore"],
        ["M8 threaded rod", "rod 2000", "-", 300, 6, "tower rods", "hacksaw, file the ends"],
        ["Tr14x3 RH bar", "bar 1000", "-", BAR, 3, "jackscrew", "bar bought plain; hacksaw, then turn the ends in the shop"],
        ["plywood 3/4 in", "panel", "-", 914.4, 2, "plywood base", "trim to 914.4 square only if the panel is larger"],
    ]
    rows = [r[:6] + [NAME.get(r[5], "")] + r[6:] for r in rows]
    s += table(["Stock", "Stock size", "Source mm", "Cut mm", "Qty", "Part", "Name", "Note"], rows)
    s += "\n30-6060 used: 1540 x 3 of 4, 952 x 1 of 1, 644 x 1 of 2 (whole members count as one piece each). The drill ring and the stabilizer ring are jigsaw cuts, listed in drilling_templates.md and basement_hours.md.\n"
    return s


# ============================================================ 4. drilling templates
def polar_rows(member, holes_world, kinds):
    rows, hid = [], 0
    hs = sorted(holes_world, key=lambda h: (h["d"], (math.degrees(math.atan2(h["c"][1], h["c"][0])) + 360) % 360))
    pref = "R" if member == "drill_ring" else "S"
    for h in hs:
        hid += 1
        x, y = h["c"][0], h["c"][1]
        r = math.hypot(x, y)
        th = (math.degrees(math.atan2(y, x)) + 360) % 360
        rows.append([member, f"{pref}{hid}", f"x {x:.2f}, y {y:.2f} (r {r:.2f}, {th:.2f} deg)", f"{h['d']:g}", kinds.get(round(h["d"], 2), "clearance"), "through"])
    return rows


def ring_holes(stem):
    pr = PROBE[stem]
    return [{"d": round(h["d"], 2), "c": h["c"][:2]} for h in pr["holes"]]


TPL = {}


def draw_template(name, title, outer, holes, extra_pts, frame_note, labels, lim=None, mark=None, fname=None):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    xs = [p[0] for p in outer]
    ys = [p[1] for p in outer]
    m = 25.0
    x0, x1, y0, y1 = min(xs) - m, max(xs) + m, min(ys) - m - 45, max(ys) + m + 30
    W, H = x1 - x0, y1 - y0
    fig = plt.figure(figsize=(W / 25.4, H / 25.4), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(x0, x1)
    ax.set_ylim(y0, y1)
    ax.axis("off")
    ax.plot([p[0] for p in outer] + [outer[0][0]], [p[1] for p in outer] + [outer[0][1]], "k-", lw=0.8)
    for h in holes:
        if h.get("poly"):
            pp = h["poly"]
            ax.plot([p[0] for p in pp] + [pp[0][0]], [p[1] for p in pp] + [pp[0][1]], "k-", lw=0.8)
            continue
        c = plt.Circle(h["c"], h["d"] / 2.0, fill=False, lw=0.6, color="k")
        ax.add_patch(c)
        r = max(h["d"] / 2.0 + 2.0, 3.0)
        ax.plot([h["c"][0] - r, h["c"][0] + r], [h["c"][1]] * 2, "k-", lw=0.4)
        ax.plot([h["c"][0]] * 2, [h["c"][1] - r, h["c"][1] + r], "k-", lw=0.4)
    for (c, d, lab) in extra_pts:
        circ = plt.Circle(c, d / 2.0, fill=False, lw=0.6, color="k", ls="--")
        ax.add_patch(circ)
        ax.text(c[0] + d / 2.0 + 1.5, c[1] + d / 2.0 + 1.5, lab, fontsize=5)
    for (pos, lab) in labels:
        ax.text(pos[0], pos[1], lab, fontsize=4.5, ha="left", va="bottom")
    bx, by = x0 + m, y0 + 25
    ax.plot([bx, bx + 100], [by, by], "k-", lw=2)
    for k in (0, 100):
        ax.plot([bx + k] * 2, [by - 4, by + 4], "k-", lw=1)
    ax.text(bx + 105, by - 2, "100 mm check bar", fontsize=7, va="center")
    ax.text(x0 + m, y0 + 7, "SCALE 1:1. Print at 100 % (no fit to page). The bar above must measure 100 mm. " + frame_note, fontsize=6, va="bottom")
    ax.text(x0 + m, y1 - 12, title, fontsize=9, va="bottom")
    path = REL / "templates" / (fname or name)
    fig.savefig(path, dpi=100)
    plt.close(fig)
    TPL[name] = path


def drill_members():
    rows, holes = [], []
    # ---- column
    dz = lambda z: round(z - DATUM_A, 2)
    cz = zmin("cleat_block")      # cleat bolt lines at 10, 50, 80 and 100 above the cleat block bottom (cleat_block B1 to B4)
    ch = [(L_("loadcell.clamp_bolt_z")[0] + DATUM_A, "seat 1"), (L_("loadcell.clamp_bolt_z")[1] + DATUM_A, "seat 2")] + [(cz + d, f"cleat {k}") for k, d in enumerate((10.0, 50.0, 80.0, 100.0), 1)]
    n = 0
    for z, lab in ch:
        n += 1
        holes.append(["column", f"K{n}", f"s 311.0 (centre of the 60 face), z {dz(z):.2f} above the bottom end, along t ({lab})", "9", "clearance M8 (ISO 273 medium)", "through both skins"])
    holes.append(["column", "K7", "top end, outboard cell bore at s 326, t +15, depth 20 from the top end face", "7.06", "tap M8 x 1.25 in the extrusion's own cell bore (tower rod)", "blind 20"])
    holes.append(["column", "K8", "top end, outboard cell bore at s 326, t -15, depth 20 from the top end face", "7.06", "tap M8 x 1.25 in the extrusion's own cell bore (tower rod)", "blind 20"])
    rows.append(["column", 3, f"bottom end face, z 0 ({DATUM_A:g} above the floor); inboard face (toward the jig axis) marked s 281; centreline of the 60 face is s 311", "Lay the column flat on the bench. Clamp the finished cleat block (D9 guide holes) and the seat leg (D6.8 pilot) to the column. Drill through the guides: D9 straight through the block and both skins; seat holes pilot D6.8 through the leg, open the skins to D9 with a step drill. All three columns take the same pattern (a, b, c are mirrored in the part, not in the column). Tap the two rod bores from the top end.", "none; the blocks are the guides"])
    # ---- cleat block
    cb = [("B1", 23.0, 10.0), ("B2", 23.0, 50.0), ("B3", 23.0, 80.0), ("B4", 23.0, 100.0)]
    for k, s_, z in cb:
        holes.append(["cleat_block", k, f"s {s_} from the inboard edge, z {z} from the bottom, along t", "9", "clearance M8", "through 32.5"])
    holes.append(["cleat_block", "B5", "keeper, s 9.0 from the inboard edge, 23.75 from the column face, from the top face down to the pocket", "6.6", "clearance M6", "blind 70.4 to the pocket"])
    holes.append(["cleat_block", "B6", "keeper tap, same axis, from the pocket floor down 18", "5", "tap M6 x 1 (tap drill)", "blind 18"])
    holes.append(["cleat_block", "B7", "pocket 20.2 (z) x 17.5 (t) in the outboard face, full s length, z 19.33 to 39.53 above the bottom", "-", "mill pocket", "blind 17.5"])
    rows.append(["cleat_block", 3, "bottom face (z 0), inboard edge (s 288), column face (t 30)", "Mill the 42 cut piece to 110 x 42 x 32.5, mill the pocket, drill B1 to B4 D9 on the drill press, drill and tap the keeper. Deburr every edge.", "dimensions on the hole table; the block is the guide for the column"])
    # ---- descent arm
    arm = OUT["plates"]["descent_arm_a"]
    holes.append(["descent_arm", "A1", "keeper, 33.0 from edge A (s 330), 8.75 from edge B (t 45)", "6.6", "clearance M6", "through 20"])
    holes.append(["descent_arm", "A2", "post joint bolt, 147.88 from edge A, 54.95 from edge B (on the post long centreline, 10 from the post centre)", "6.6", "clearance M6", "through 20"])
    holes.append(["descent_arm", "A3", "post joint bolt, 139.12 from edge A, 36.98 from edge B (same line, 10 the other side of the post centre)", "6.6", "clearance M6", "through 20"])
    rows.append(["descent_arm", 3, "edge A = outboard tongue end (s 330), edge B = tongue inner edge (t 45); a and c as drawn, b is the same pattern turned over", "Scribe from release/templates/descent_arm_template.png (1:1 paper, glued to the blank). Saw outline, mill to line (plate 20, no post), drill A1, A2, A3 D6.6 through.", "release/templates/descent_arm_template.png"])
    # ---- descent post
    holes.append(["descent_post", "P1", "bottom face, on the long centreline, 10 from the centre toward one end (coaxial with A2)", "5", "tap M6 x 1 (tap drill), joint bolt from under the plate", "blind 14"])
    holes.append(["descent_post", "P2", "bottom face, on the long centreline, 10 from the centre toward the other end (coaxial with A3)", "5", "tap M6 x 1 (tap drill), joint bolt from under the plate", "blind 14"])
    holes.append(["descent_post", "P3", "top face, on the long centreline, 10 from the centre toward one end (pad bolt)", "5", "tap M6 x 1 (tap drill)", "blind 12"])
    holes.append(["descent_post", "P4", "top face, on the long centreline, 10 from the centre toward the other end (pad bolt)", "5", "tap M6 x 1 (tap drill)", "blind 12"])
    rows.append(["descent_post", 3, "post centre; 40 x 15 bar, long centreline, bottom face = the face that sits on the plate", "Saw 99 from the 40 x 15 bar, face both ends square to 96.86 on the mill (bottom to top, length from the bottom face). Mark the long centreline and the 20 pitch on both end faces, drill P1 to P4 D5.0 on the drill press with the post stood on a square, tap M6 by hand. Fit to the plate: bottom P1, P2 line up with A2, A3.", "pitch 20 on the centreline, both ends"])
    # ---- pad
    holes.append(["descent_pad", "D1", "on the long centreline, 10 from the centre toward one end", "6.6", "clearance M6, counterbore D11 x 6.5", "through 12"])
    holes.append(["descent_pad", "D2", "on the long centreline, 10 from the centre toward the other end", "6.6", "clearance M6, counterbore D11 x 6.5", "through 12"])
    holes.append(["descent_pad", "D3", "counterbore for D1 and D2, from the contact face's opposite side", "11", "counterbore D11 x 6.5", "blind 6.5"])
    rows.append(["descent_pad", 3, "pad centre; 40 x 15 x 12 piece, long centreline", f"Drill both holes at 20 pitch on the drill press, counterbore, file the contact face flat. The steel shim set ({SHIM_TXT}) goes under the pad at fitting.", "pitch 20 on the centreline"])
    # ---- seat
    holes += [["loadcell_seat", "L1", "leg, s 23.0 from the inboard edge, z 15.0 from the bottom, along t", "6.8", "tap M8 x 1.25 (tap drill)", "through the 20 leg"],
              ["loadcell_seat", "L2", "leg, s 23.0, z 75.0 from the bottom, along t", "6.8", "tap M8 x 1.25 (tap drill)", "through the 20 leg"],
              ["loadcell_seat", "L3", "shelf, s 7.0 from the inboard edge, 58 out from the column face, vertical", "6.6", "clearance M6 (cell bolt)", "through 20"],
              ["loadcell_seat", "L4", "shelf, s 20.0 from the inboard edge, 58 out from the column face, vertical", "6.6", "clearance M6 (cell bolt)", "through 20"]]
    rows.append(["loadcell_seat", 3, f"bottom face (z {zmin('loadcell_seat'):g}), inboard edge (s 288), leg face against the column (t 30)", "Mill the L from the blank, drill the leg holes D6.8, clamp to the column and use L1 and L2 as the pilot guide for the column skins; tap M8 after the column is open to D9.", "hole table"])
    # ---- carrier
    holes += [["loadcell_carrier", "C1", "wall, s 7.5 from the inboard edge, z 30 from the bottom, along t", "4.5", "clearance M4", "through 12"],
              ["loadcell_carrier", "C2", "wall, s 7.5, z 43", "4.5", "clearance M4", "through 12"],
              ["loadcell_carrier", "C3", "wall, s 54.5, z 30", "4.5", "clearance M4", "through 12"],
              ["loadcell_carrier", "C4", "wall, s 54.5, z 43", "4.5", "clearance M4", "through 12"],
              ["loadcell_carrier", "C5", "foot, s 28, 67 out from the wall face, vertical", "6.6", "clearance M6 (cell bolt)", "through 10"],
              ["loadcell_carrier", "C6", "foot, s 41, 67 out from the wall face, vertical", "6.6", "clearance M6 (cell bolt)", "through 10"]]
    rows.append(["loadcell_carrier", 3, f"bottom face (z {zmin('loadcell_carrier'):g}), inboard edge (s 174), wall face against the anchor flank (t 21)", "Drill C1 to C4 and use them as the guide for the anchor flank taps (M4, D3.3, 13 deep).", "hole table"])
    # ---- anchor
    holes += [["anchor_block", "N1", "top face, s 13 and 43 from the inboard edge, t +-14, 10 deep (4 holes)", "3.3", "tap M4 (cover)", "blind 10"],
              ["anchor_block", "N2", "bottom face, s 12.5 and 43.5, t +-15.5, 8 deep (4 holes)", "2.5", "tap M3 (motor standoffs)", "blind 8"],
              ["anchor_block", "N3", "flank face t +21, s 4.5 and 51.5, z 5 and 18 from the bottom, 13 deep (4 holes)", "3.3", "tap M4 (carrier)", "blind 13"],
              ["anchor_block", "N4", "bearing seat, s 28, t 0, from the bottom face 7 deep", "20", "bore (lathe or mill)", "blind 7"],
              ["anchor_block", "N5", "bearing seat, s 28, t 0, from the top face 16 deep", "26", "bore (lathe or mill)", "blind 16"],
              ["anchor_block", "N6", "cover, s 13 and 43 from the inboard edge, t +-14 (4 holes)", "4.5", "clearance M4 (cover screws)", "through 7"],
              ["anchor_block", "N7", "cover, s 28, t 0 (screw end pass)", "16", "clearance", "through 7"]]
    rows.append(["anchor_block", 3, f"bottom face (z {zmin('anchor_block'):g}), inboard edge (s 177), centreline t 0", "Mill outline, bore N4 and N5 in one setup, drill and tap N1 to N3. Cover 56 x 42 x 7 is cut and drilled to the N1 pattern.", "hole table"])
    # ---- top guide
    holes += [["top_guide", "T1", "face t -20.8, s 11 and 22 from the inboard edge, z 10.6 above the bottom (2 holes)", "2.1", "tap M2.5 (switch)", "blind 8"],
              ["top_guide", "T2", "vertical, s 75 and 96 from the inboard edge, t +-15 (4 holes)", "6.6", "clearance M6 (cap bolts to the tower)", "through 47.2"],
              ["top_guide", "T3", "bearing bore, s 25, t 0, from the bottom face 28.2 deep", "18", "bore (journal)", "blind 28.2"],
              ["top_guide", "T4", "bearing seat, s 25, t 0, next 8 deep", "26", "bore (bearing seat)", "blind 8"],
              ["top_guide", "T5", "relief bore, s 25, t 0, top 11 deep", "28", "bore", "blind 11"]]
    rows.append(["top_guide", 3, f"bottom face (z {zmin('top_guide'):g}), inboard edge (s 180), centreline t 0", "Mill the block to 101 x 50.8 x 47.2, bore T3 to T5 from one side in one setup, drill T2 on the drill press, tap T1.", "hole table"])
    # ---- roller carrier
    holes += [["roller_carrier", "Q1", "s 22 from the inboard edge, t +-23, vertical (2 holes)", "3.3", "tap M4", "blind 10"],
              ["roller_carrier", "Q2", "stud bore, s 10.2 from the inboard edge, t 0", "15", "ream H7 (KRE32 collar), chamfer 0.5 x 45 max", "through 11"]]
    rows.append(["roller_carrier", 3, f"bottom face (z {zmin('roller_carrier'):g}), inboard edge (s 82), centreline t 0", "Drill D14.5 and ream D15 H7 on the drill press, drill and tap Q1.", "hole table"])
    # ---- jackscrew
    holes += [["jackscrew", "J1", "each end: D8 x 11 end", "8", "turned", "end"],
              ["jackscrew", "J2", "each end: D10 journal x 30", "10", "turned", "end"]]
    rows.append(["jackscrew", 3, f"bar length {BAR:g} between the end faces", f"Cut the 1000 bar to {BAR:g}, centre drill, and turn both ends between centres, steadying the long bar. The Tr14 thread is bought as supplied; leave it alone.", "turned dimensions"])
    # ---- washer
    for k, h in enumerate(PROBE["washer"]["holes"], 1):
        holes.append(["washer", f"W{k}", f"centre, {h['len']:.2f} thick", f"{h['d']:g}", "cut", "through"])
    rows.append(["washer", 1, "centre of the sheet", "Cut OD and bore with a circle cutter or knife on a paper template ring (OD 172.1, bore as listed).", "dimensions"])
    # ---- rings
    kr = {3.3: "tap M4 (nut shoulder screw)", 5.5: "clearance M5 (top bracket)", 5.8: "clearance M5 (link socket)", 6.6: "clearance M6 (support box, working value)", 29.0: "clearance (jack screw pass)", 260.0: "bore, jigsaw"}
    rh = polar_rows("drill_ring", ring_holes("drill_ring"), kr)
    ks = {5.0: "tap M6 (tap drill, roller carrier)", 5.5: "clearance M5 (bottom bracket)", 5.8: "clearance M5 (link socket)", 200.0: "opening, jigsaw to the outline"}
    sh_ = polar_rows("stabilizer_ring", ring_holes("stabilizer_ring"), ks)
    holes += rh + sh_
    rows.append(["drill_ring", 1, "bore centre; column c azimuth 270 deg is the -y direction of the template; r and angle from the bore centre", "Glue the 1:1 template (tiled) to the 12 plate. Centre-punch every hole, drill on the drill press, then jigsaw the outline and the D260 bore (drill a pilot hole inside the line), file to the line, deburr.", "release/templates/drill_ring_template.png"])
    rows.append(["stabilizer_ring", 1, "bore centre; column c azimuth 270 deg is the -y direction of the template", "Glue the 1:1 template to the 20 plate. Punch and drill every hole, jigsaw the OD 330 and the chevron opening, file to the line, deburr.", "release/templates/stabilizer_ring_template.png"])
    # ---- plywood
    ox, oy = 457.2, 527.2
    for k, (x, y) in enumerate(RC.leaf(P, "base.plywood_bolts"), 1):
        holes.append(["plywood", f"P{k}", f"world x {x:g}, y {y:g}; sheet frame x {x + ox:.1f}, y {y + oy:.1f} from the corner (-457.2, -527.2)", "6.6", "clearance M6, counterbore D20 x 8 from the underside", "through 19.05"])
    rows.append(["plywood", 1, "sheet corner at world (-457.2, -527.2), edges on the world axes (no rotation), sheet centre (0, -70); the stem end at y -518.5 is 8.7 from the edge", "Match-drill: assemble the base without the saddles, turn it bottom up on the bench, lay the sheet on it with the stem end 8.7 from the sheet edge, and transfer the 42 marks. A D3 pilot through each mark must land inside the 8 mm slot opening of the bar below; move the mark when it does not. Open each hole to D6.6, then counterbore D20 x 8 from the underside with a Forstner bit.", "positions in the hole table"])
    return rows, holes


def pngs():
    ring = OUT["plates"]["drill_ring"]
    kr = {}
    hs = sorted(ring_holes("drill_ring"), key=lambda h: (h["d"], (math.degrees(math.atan2(h["c"][1], h["c"][0])) + 360) % 360))
    labels = [((h["c"][0] + h["d"] / 2.0 + 1.0, h["c"][1] + 1.0), f"R{i}") for i, h in enumerate(hs, 1)]
    labels += [((0, -150), "column c, 270 deg (-y)"), ((250 * math.cos(math.radians(150)), 250 * math.sin(math.radians(150))), "a 150"), ((250 * math.cos(math.radians(30)), 250 * math.sin(math.radians(30))), "b 30")]
    draw_template("drill_ring", "DRILL RING, plate 12, 6061-T6; holes R1..R49 per drilling_templates.md; origin = bore centre, x right, y up", ring["outer"], ring["holes"], [], "Tile on sheets, align by the crosses.", labels, fname="drill_ring_template.png")
    st = OUT["plates"]["stabilizer_ring"]
    hs = sorted(ring_holes("stabilizer_ring"), key=lambda h: (h["d"], (math.degrees(math.atan2(h["c"][1], h["c"][0])) + 360) % 360))
    labels = [((h["c"][0] + h["d"] / 2.0 + 1.0, h["c"][1] + 1.0), f"S{i}") for i, h in enumerate(hs, 1)]
    labels += [((0, -150), "column c, 270 deg (-y)")]
    draw_template("stabilizer_ring", "STABILIZER RING, plate 20, 6061-T6; holes S1..S37 per drilling_templates.md; origin = bore centre, x right, y up", st["outer"], st["holes"], [], "Tile on sheets, align by the crosses.", labels, fname="stabilizer_ring_template.png")
    ar = OUT["plates"]["descent_arm_a"]
    labs = [((330, 108), "edge A (s 330)"), ((288, 45), "edge B (t 45)"), ((297 + 4, 53.75 + 4), "A1 keeper"), ((182.12 + 4, 99.95 + 4), "A2 post bolt"), ((190.88 + 4, 81.98 + 4), "A3 post bolt")]
    draw_template("descent_arm", "DESCENT ARM, plate 20 only, column a frame (s right, t up); b: turn over", ar["outer"], ar["holes"], [], "Outline is the plate; A1 to A3 are D6.6 through holes.", labs, fname="descent_arm_template.png")


# ============================================================ 5. welds
def weld_md():
    s = ("# Weld list\n\nThe build has no welds. This file confirms that before any joint is cut or ordered for welding: the columns are whole 30-6060 pieces, and the feet, towers and tie ring are bolted.\n\n## Welds\n\n")
    s += table(["Weld", "Parts", "Reason"], [])
    s += "\nNo welds. The arm post is a separate sawn bar bolted to the arm plate (2 x M6 from under the plate), so no weld joins them.\n"
    return s


def drill_md(rows, holes):
    s = ("# Drilling templates\n\nThis file gives the holes, machining and turning for every shop-made part that is drilled, machined or turned. Members has one row per part and Holes has one row per hole or feature. "
         "Use them at the drill press, the mill and the lathe, with the 1:1 paper templates in release/templates/.\n\n")
    s += "## How to read the positions\n\n"
    s += ("Hole positions are measured on the model, and the column pattern is identical for columns a, b and c in the column frame. D9 means a hole of 9 mm diameter. "
          "In the column frame, s runs outward from the jig axis, t runs across the column face from its centreline, and z runs up. "
          f"A large z in a Datum cell (for example z 969.99) is the height of that face above the floor. The column's own z starts at its bottom end, which sits {DATUM_A:g} above the floor. "
          "World x and y are floor-plan positions with the origin on the jig axis.\n\n"
          "The hole labels (K1, B1, A1, R1 and so on) name the holes in this file, and the ring and arm templates print the same labels. "
          "Member holds the file name of the part's model, and the last column of Members gives its plain name.\n\n"
          "Column holes are drilled through the clamped cleat block and seat leg, which serve as the guides. "
          "The paper templates are 1:1 PNGs: print at 100 %, check the 100 mm bar, and tile them on sheets for the rings.\n\n## Members\n\n")
    s += table(["Member", "Qty", "Datum", "Method", "Template", "Name"], [r + [NAME.get(r[0], r[0])] for r in rows])
    s += "\n## Holes\n\n" + table(["Member", "Hole", "Position", "Diameter mm", "Kind", "Depth"], holes)
    return s


# ============================================================ 6. assembly order and 7. hours
def fq(prefix, sub=""):
    """quantity of the one FASTENERS row whose item starts with prefix and whose Where holds sub."""
    hit = [r for r in FASTENERS if r[0].startswith(prefix) and sub in r[3]]
    assert len(hit) == 1, (prefix, sub, len(hit))
    return hit[0][2]


# the eight stages of the assembly order
ST_LAY, ST_BASE, ST_COL, ST_RING, ST_ARM, ST_LIFT, ST_CORE, ST_CAB = (
    "Lay out", "Base", "Columns", "Ring group", "Arms and load cells", "Lift stack", "Core stand", "Cables and dry run")
STAGES = [ST_LAY, ST_BASE, ST_COL, ST_RING, ST_ARM, ST_LIFT, ST_CORE, ST_CAB]

_t_ft = L_("base.t_foot_bolts")[0]
_tn_cross = (2 * _t_ft, N["plywood_crossbar"], L_("hardware.tnuts_per_bracket"))                       # saddles a, b; plywood; t_joint -y face
_tn_stem = (_t_ft, N["stand"], N["plywood_stem"], L_("hardware.tnuts_per_bracket"))                    # saddle c; stand; plywood; t_joint sides
assert sum(_tn_cross) + sum(_tn_stem) == N["roll_in_base"], (_tn_cross, _tn_stem, N["roll_in_base"])
_col_dropin = fq("M4 drop-in T-nut") // N["columns"]
_rail_per = _col_dropin // 2
_skirt_per = L_("tower.skirt_bolts")[0]
_rails = len(PARTS["rail"]["instances"])
_rail_nuts = fq("M4 drop-in T-nut")
_ins = fq("M4 heat-set")
_flange = fq("M4 x 16 socket head cap screw", "rails 96") - _rail_nuts - _ins           # block flange screws

# (no, phase, operation, parts, qty, minutes each)
STEPS = [
    (1, "A0", "Lay out the parts against bom.md, print_list.md and the shop tables; mark columns a, b, c and the plywood corner (-457.2, -527.2). The slicer pass on the foot saddle, tower and collet comes before this step (print_list.md, order 0). This step places no fastener. The counts to lay out equal the Qty column of the Fasteners table in bom.md, with spares bought on top.", "", 1, 60),
    (2, "A1", f"T-nuts into the crossbar slots from its two ends before anything covers a slot: top lines {_tn_cross[0]} (saddles a, b), bottom lines {_tn_cross[1]} (plywood), -y face {_tn_cross[2]} (corner brackets) = {sum(_tn_cross)} roll-in nuts. Crossbar nuts go in before the stem is set against it.", "t_crossbar", 1, 25),
    (3, "A1", f"T-nuts into the stem from its free end y -518.5: top lines {_tn_stem[0]} (saddle c) + {_tn_stem[1]} (stand receiver), bottom lines {_tn_stem[2]} (plywood), side faces {_tn_stem[3]} (corner brackets) = {sum(_tn_stem)} roll-in nuts. The crossbar end is covered by the joints, so the nuts go in before the stem is set.", "t_stem", 1, 25),
    (4, "A1", f"Set the stem against the crossbar centre and fit the two bought corner brackets (8020-14089), {N['t_joint']} M6 x {L_('hardware.screw_length_bracket')}; square the T with a 3-4-5 on the bar faces.", "t_stem, t_joint", 1, 30),
    (5, "A1", f"Match-drill the plywood (drilling_templates.md, {N['plywood']} holes) with the base turned bottom up on the bench; lay the 60 x 2 floor strips on the sheet.", "", 1, 60),
    (6, "A1", f"Bolt the base to the plywood from below: {N['plywood']} M6 x 25 with fender washers, snug.", "t_crossbar", 1, 45),
    (7, "A1", f"Bolt the three foot saddles on their rows ({_t_ft} M6 x 22 each = {N['saddle']}, fender washers): a and b on the crossbar, c on the stem end. Saddles a and b are mirror images; c is square to the stem.", "foot_saddle", 3, 20),
    (8, "A1", f"Bolt the stand receiver to the stem top ({N['stand']} M6 x 22); screw the cell box to the plywood beside foot c ({fq('wood screw')} wood screws), cable gland on the +x wall.", "stand_receiver, loadcell_box", 1, 30),
    (9, "A2", f"Column prep on the bench: M4 drop-in T-nuts into the inboard rail slots ({_rail_per} per rail, {_col_dropin} per column, {fq('M4 drop-in T-nut')} in all) and {_skirt_per} M6 roll-in T-nuts into the outboard slot for the tower skirt ({N['tower_skirt']} in all), all from the top end.", "column", 3, 35),
    (10, "A2", f"Tower on each column top: skirt bolts ({fq('M6 x 25 socket head cap screw', 'tower skirt')} M6 x 25) into the roll-in T-nuts, two M8 rods per column into the column cell bores (taps cut in the shop; {fq('M8 threaded rod')} rods, {fq('M8 nut + washer')} nuts and washers in the 16 mm pockets under the cap); the heat-set inserts are already in the tower.", "tower", 3, 35),
    (11, "A2", f"Rails: lift rail at t -15 and stabilizer rail at t +15, {_rail_per} M4 x 16 each into the drop-in T-nuts and {_ins // _rails} into the tower inserts ({_rail_nuts} + {_ins} = {_rail_nuts + _ins} M4 x 16 for the six rails); rails uncut, factory bottom end down (hole 20 from the bottom end).", "rail", 6, 25),
    (12, "A3", "Stand the three columns in the saddles (60.6 socket on the 60 column; the socket gives no retention, so hold each column plumb until the tie ring is on).", "column", 3, 15),
    (13, "A3", f"Tie ring: nine printed arcs lapped on the towers, {fq('M5 hex nut')} laps M5 x 20 with nut under the lower tongue, {fq('M5 hex nut')} M5 into the tower wing inserts ({fq('M5 x 20 socket head cap screw', 'tie arc')} M5 x 20 and {fq('M5 hex nut')} M5 nuts in all); bridge arcs 2, 5 and 8 outboard of the drive motors.", "tie_segment", 1, 90),
    (14, "A4", f"Ring group on the bench (before it goes on the columns): lift nuts floated on 3 shoulder screws each under the drill ring ({fq('5 x 12 shoulder screw')} shoulder screws); roller carriers with KRE32 studs on the stabilizer ring (22 N m); top brackets and bottom brackets on their rings with the washer plates; link sockets and link pipes with {fq('M5 x 50 screw')} M5 x 50 cross pins joining the rings; socket screws {fq('M5 x 20 socket head cap screw', 'link socket')} M5 x 20 and {fq('M5 x 30 socket head cap screw', 'link socket')} M5 x 30, bracket screws {fq('M5 x 25 socket head cap screw')} M5 x 25 and {fq('M5 x 30 socket head cap screw', 'bottom bracket')} M5 x 30.", "drill_ring, stabilizer_ring, roller_carrier, top_bracket, bottom_bracket, link_socket, link_pipe", 1, 240),
    (15, "A4", f"Feed the ring group onto the rails from the bottom end: the six rail blocks go on the rails from the bottom end of the mounted rails, all three columns together, and are bolted to the ring group ({_flange} M4 x 16 in the rail block flanges); then set the ring group down on three wood blocks on the base, one per column. The ring group rests on the three wood blocks until the lead screws engage in step 19.", "rail", 1, 60),
    (16, "A5", f"Arm post on the bench, before the arm goes on the column: set the post bottom face on the plate top over the two post-bolt holes, and put two M6 x 30 per post from under the plate into the two taps in the post bottom ({fq('M6 x 30 socket head cap screw')} in all), snug 8 N m (a working value). The pad goes on after the post (step 20). The ring group stays on the three wood blocks.", "descent_post, descent_arm", 3, 15),
    (17, "A5", f"Cleat block on each column (shop-drilled through the block): four M8 x 110 per column ({fq('M8 x 110 socket head cap screw')} in all) with heads on the block face, 25 x 3 x 110 strip, D16 washer and nut on the far flank, nuts snug 2 N m; then the arm slid in along t over the heads; then one M6 x 100 keeper per column from the top ({fq('M6 x 100 socket head cap screw')} in all). The ring group stays on the three wood blocks.", "cleat_block, descent_arm", 3, 40),
    (18, "A5", f"Load-cell seat on the column flank ({fq('M8 x 80 socket head cap screw')} M8 x 80 in all, strip 25 x 3 x 90, snug 2 N m), load-cell carrier on the anchor flank ({fq('M4 x 20 socket head cap screw')} M4 x 20 in all) with the cell unbolted, cells fitted after ({fq('M6 bolt, length to suit the cell')} M6 cell bolts). The ring group stays on the three wood blocks.", "loadcell_seat, loadcell_carrier", 3, 30),
    (19, "A6", f"Lift stack per column: anchor block and cover on the carrier ({fq('M4 x 12 socket head cap screw')} M4 x 12), motor on {fq('M3 x 36 standoff')} M3 x 36 standoffs (4 per column) with {fq('M3 x 8 socket head cap screw')} M3 x 8, coupling, lead screw up through the lift nut in the drill ring with its journals in the anchor and top-guide bearings, locknut M10x0.75, top guide on the tower cap ({fq('M6 x 55 socket head cap screw')} M6 x 55), home switch ({fq('M2.5 x 8 screw')} M2.5 x 8). Turn each lead screw by hand until its lift nut carries the ring group; then take the three wood blocks out.", "anchor_block, liftmotor, jackscrew, top_guide", 3, 75),
    (20, "A5", f"Descent pads on the arm posts, which are already bolted to the plates ({fq('M6 x 16 socket head cap screw', 'pad')} M6 x 16 in all); shim each pad with the steel shim set ({SHIM_TXT}) until the three pad faces lie in one plane within {PAD_TOL:g} mm (coplanar), then snug.", "descent_pad", 3, 30),
    (21, "A7", f"Core stand: the stand receiver is bolted (step 8); fit the holder ({fq('M6 x 16 screw (holder')} M6 x 16), one collet (100 mm first), the PTFE washer and the wingnut. Fit the other collet sizes as they are printed.", "holder, collet, washer, wingnut", 1, 45),
    (22, "A8", "Load-cell cable route: from each cell the lead runs outboard to the drop line at s 340 (strain relief), down the outboard flank of the column to the saddle, then along the base T-slot side faces to the cell box beside foot c; a and b ride the crossbar slot to the stem, then along the stem. Clip the leads in the slots every 150 mm. One M20 gland takes the 3 cell leads and 1 supply lead.", "loadcell_box", 1, 60),
    (23, "A8", f"Mount the enable lamp ({L_('loadcell.lamp_hole_d'):g} mm hole) in the cell box and the isolator beside it. Wire the {N_DRIVERS} step-stick drivers (on hand), the {SUPPLY_V} V supply, the isolator and the enable lamp: the supply feeds the drivers through the isolator, the lamp lights while the drivers are powered, and each driver feeds one lift motor. Set each driver to Vref {VREF_V:g} V.", "loadcell_box, liftmotor", 1, 60),
    (24, "A8", "First powered check of the three lift motors: from here on, before any hand goes under the drill ring or into the mesh, the drivers are locked out (isolator open, lockout tag on its hasp) and the enable lamp reads OFF. Close the isolator only with hands clear, confirm the enable lamp is ON, jog each lift motor a short way, then lock out again.", "liftmotor", 1, 30),
    (25, "A8", f"Dry run of the load and unload sequence below with no core: travel the ring from the parking position ({PARK_ABOVE_START:g} mm above the start position) to the capture end ({L_('upper.park_stroke'):g} mm of travel) by hand command, with the enable lamp checked dark when the drivers are off.", "", 1, 30),
]
STAGE_OF_STEP = {1: ST_LAY, **{k: ST_BASE for k in range(2, 9)}, **{k: ST_COL for k in range(9, 14)}, 14: ST_RING, 15: ST_RING,
                 16: ST_ARM, 17: ST_ARM, 18: ST_ARM, 19: ST_LIFT, 20: ST_ARM, 21: ST_CORE, 22: ST_CAB, 23: ST_CAB, 24: ST_CAB, 25: ST_CAB}
assert sorted(STAGE_OF_STEP) == [s[0] for s in STEPS]
COVERS = {
    1: "none",
    2: f"Fills the crossbar slots (top {_tn_cross[0]}, bottom {_tn_cross[1]}, -y face {_tn_cross[2]}). Covered by steps 4, 6, 7. Needs: none.",
    3: f"Fills the stem slots (top {_tn_stem[0] + _tn_stem[1]}, bottom {_tn_stem[2]}, side faces {_tn_stem[3]}). Covered by steps 4, 6, 7, 8. Needs: none.",
    4: "Covers the crossbar -y face and the stem side faces. Needs: steps 2 and 3.",
    5: "Needs: steps 3 and 4.",
    6: "Covers the bottom slot lines of the crossbar and stem. Needs: steps 2, 3, 5.",
    7: "Covers the top slot lines of the crossbar and stem under the saddles. Needs: steps 2, 3, 4.",
    8: "Covers the stem top slot lines under the stand receiver. Needs: step 3.",
    9: f"Fills the column slots ({_col_dropin} drop-in and {_skirt_per} roll-in per column). Covered by steps 10 and 11. Needs: none.",
    10: "Covers the outboard slot with the tower skirt. Needs: step 9.",
    11: "Covers the inboard slots with the rails. Needs: steps 9 and 10.",
    12: "Needs: steps 7, 10, 11.",
    13: "Needs: step 12.",
    14: "Needs: none (bench).",
    15: "Needs: steps 11, 13, 14. The three wood blocks go in.",
    16: "Needs: step 15.",
    17: "Needs: step 15.",
    18: "Needs: step 15.",
    19: "Needs: steps 11, 14, 15, 18. The three wood blocks come out.",
    20: "Needs: step 16.",
    21: "Needs: step 8.",
    22: "Needs: steps 8, 18.",
    23: "Needs: steps 19, 22.",
    24: "Needs: step 23.",
    25: "Needs: steps 19, 20, 22, 23, 24.",
}
assert sorted(COVERS) == [s[0] for s in STEPS]

# Fasteners by stage: row index of FASTENERS -> stage, or a list of (stage, qty) for a split row. Totals per row are asserted.
_F = {
    "M8 x 110": ST_ARM, "M8 hex nut": ST_ARM, "M8 washer D16": ST_ARM, "M8 x 80": ST_ARM, "M8 washer 24 x 2": ST_ARM, "M6 x 100": ST_ARM,
    "M6 x 16 socket head cap screw|pad": ST_ARM, "M6 x 30": ST_ARM, "M6 x 55": ST_LIFT, "M6 x 25 socket head cap screw|tower skirt": ST_COL,
    "M6 x 22": ST_BASE, "M6 x 25 socket head cap screw|plywood": ST_BASE, "M6 x 16 socket head cap screw|corner bracket": ST_BASE, "M6 fender": ST_BASE,
    "M6 roll-in": [(ST_BASE, N["roll_in_base"]), (ST_COL, N["tower_skirt"])],
    "M4 drop-in": ST_COL,
    "M4 x 16": [(ST_COL, _rail_nuts + _ins), (ST_RING, _flange)],
    "M4 x 20": ST_ARM, "M4 x 12": ST_LIFT, "5 x 12 shoulder": ST_RING, "M3 x 36": ST_LIFT, "M3 x 8": ST_LIFT, "M2.5 x 8": ST_LIFT,
    "M5 x 20 socket head cap screw|tie arc": ST_COL, "M5 hex nut": ST_COL, "M5 x 20 socket head cap screw|link socket": ST_RING,
    "M5 x 30 socket head cap screw|link socket": ST_RING, "M5 x 25": ST_RING, "M5 x 30 socket head cap screw|bottom bracket": ST_RING, "M5 x 50": ST_RING,
    "M8 threaded rod": ST_COL, "M8 nut + washer": ST_COL, "M6 bolt, length": ST_ARM, "M6 x 16 screw (holder": ST_CORE,
    "M4 heat-set": ST_COL, "M5 heat-set": [(ST_COL, 2 * N["towers"]), (ST_RING, fq("M5 heat-set") - 2 * N["towers"])], "M6 heat-set": ST_COL, "wood screw": ST_BASE,
}


def fast_by_stage():
    out = {s: [] for s in STAGES}
    used = set()
    for k, v in _F.items():
        pre, _, sub = k.partition("|")
        hit = [i for i, r in enumerate(FASTENERS) if r[0].startswith(pre) and sub in (r[3] if sub else sub)]
        assert len(hit) == 1, (k, hit)
        i = hit[0]
        assert i not in used, k
        used.add(i)
        item, std, qty, where, basis = FASTENERS[i]
        parts = v if isinstance(v, list) else [(v, qty)]
        assert sum(q for _, q in parts) == qty, (k, parts, qty)
        for st, q in parts:
            out[st].append((item, q))
    assert used == set(range(len(FASTENERS))), sorted(set(range(len(FASTENERS))) - used)
    return out


LOADSEQ = [
    ("L1", "LOAD", "Lock out the drivers at the isolator and tag it (isolator open, lockout tag on the hasp); confirm the enable lamp is OFF before any hand goes under the drill ring or into the mesh. The lead screws hold the ring; no pin, block or flag is fitted."),
    ("L2", "LOAD", f"With the ring at its parking position ({PARK_ABOVE_START:g} mm above the start position) and the wingnut backed off, set the collet for the core diameter on the stand, slide the core in with zero interference and feed its top up into the drill bore."),
    ("L3", "LOAD", "Hand-tighten the wingnut. Clear hands, tools and cables from the mesh and the ring."),
    ("L4", "LOAD", "Only after hands are clear, restore power (close the isolator), confirm the enable lamp is ON, then command the lift."),
    ("U1", "UNLOAD", "Park the ring, command stop, lock out the drivers and confirm the enable lamp is OFF before any reach under the ring or into the mesh."),
    ("U2", "UNLOAD", "With the lockout in place, back the wingnut off, lift the core out, remove or swap the collet. Restore power only with hands clear."),
]


def assembly_md():
    s = "# Assembly order\n\nThis file gives the order in which the jig goes together, the fasteners each step places, and the load and unload sequence. Read the three order constraints first, then work down the Steps table.\n\n"
    s += "## Order constraints\n\n"
    s += ("1. Before any hand goes under the drill ring or into the mesh, the drivers are locked out at the isolator and the enable lamp reads OFF. This holds from the first powered check (step 24) on.\n"
          f"2. The T-nuts go into each slot before the part that covers it. The {N['roll_in_base']} roll-in nuts go into the crossbar and the stem before the stem is set, and before any saddle, plywood, corner bracket or stand receiver. "
          f"The {N['tower_skirt']} roll-in and {_rail_nuts} drop-in nuts go into the column slots before the tower skirts and rails. The Covers and Needs column lists, for each step, the slots it fills and the steps that cover them.\n"
          "3. From the step that puts the rail blocks on the rails (step 15) until the lead screws engage (step 19), the ring group rests on three wood blocks, one per column, and no step lifts it off them. The wood blocks come out when the lead screws carry the ring group.\n\n")
    s += "## Terms\n\n"
    s += ("The ring group is the drill ring, stabilizer ring, top brackets, bottom brackets, roller carriers, link sockets and link pipes joined as one unit. "
          "A wood block is a cut block of wood that carries the ring group while the lead screws are not engaged. A rail block is an HGH15CA carriage on a rail. The two are never interchanged.\n\n"
          "The mesh is the place where the bevel gear of the drill ring meshes with its drive pinions.\n\n"
          f"The drivers are the {N_DRIVERS} step-stick motor drivers that run the lift motors. The supply is the {SUPPLY_V} V DC source for them, the isolator is the 2-pole switch that cuts that supply, and the lockout tag hangs on the hasp of the isolator. "
          f"The enable lamp is the {L_('loadcell.lamp_hole_d'):g} mm lamp in the cell box that lights while the drivers are powered. To lock out is to open the isolator, hang the tag on its hasp and see the enable lamp OFF.\n\n"
          f"The start position is the ring height from which travel is counted. The parking position is {PARK_ABOVE_START:g} mm above it, where cores are loaded. The capture end is {L_('upper.travel_max'):g} mm below the start position.\n\n"
          "Outboard is away from the jig axis. The bottom end of a rail is its factory end at the column foot. In the column frame, s runs outward from the jig axis, t runs across the column face from its centreline and z runs up; drilling_templates.md uses the same letters.\n\n")
    s += "## Order and access\n\n"
    s += ("The ring group goes up the rails before the arms. The drill ring reaches 262 mm from the jig axis along its lobe axis and 265.04 mm at the lobe corners, and the arms start 170.99 mm out at heights of 1115 to 1232 mm above the floor, so the ring cannot pass an installed arm. "
          "The arms, anchors, motors and cells go on after the ring group. The other order rules: the base is bolted to the plywood before the columns stand; the rail blocks go on from the bottom end of the rails; "
          "at each cleat block the bolts go in first with the nuts on the far flank, then the arm slides in along t, then the keeper goes in from the top; the rods and nuts go in under the tower cap before the cap; every bolt through the column skin is snug only.\n\n"
          "Two people handle the heavy pieces by hand. The columns are not fixed to the floor, and the plywood carries the base.\n\n")
    s += "## Steps\n\nThe Parts column holds the file names of the parts' models, and bom.md gives their plain names. The Phase column repeats the stage as a short code, which the day plan in basement_hours.md also uses.\n\n"
    s += table(["No", "Stage", "Operation", "Parts", "Covers and Needs", "Phase"], [[n, STAGE_OF_STEP[n], op, pa, COVERS[n], ph] for n, ph, op, pa, q, mn in STEPS])
    fb = fast_by_stage()
    s += "\n## Fasteners by stage\n\nTotals per stage; the quantities add up to the Qty column of the Fasteners table in bom.md (spares are bought on top).\n\n"
    rows = []
    for st in STAGES:
        items = fb[st]
        total = sum(q for _, q in items)
        rows.append([st, total, "; ".join(f"{q} x {it}" for it, q in items) if items else "none"])
    s += table(["Stage", "Fasteners placed", "Count x size"], rows)
    s += "\n## Load and unload\n\nThe self-locking lead screws hold the ring where it is left, and the enable lamp shows that the drivers are powered. No park pin, park block, flag or gear guard is fitted. So the drivers are locked out and the enable lamp reads OFF before any hand reaches under the ring or into the mesh.\n\n"
    s += table(["Step", "Kind", "Action"], [list(x) for x in LOADSEQ])
    s += "\nThe drivers-locked-out rule replaces the gear guards.\n"
    return s


# ---------- operations
def seg_len(poly):
    return sum(math.hypot(poly[i][0] - poly[i - 1][0], poly[i][1] - poly[i - 1][1]) for i in range(len(poly)))


RING_PER = {}
dr = OUT["plates"]["drill_ring"]
RING_PER["drill_ring"] = seg_len(dr["outer"]) + math.pi * 260
st = OUT["plates"]["stabilizer_ring"]
bore = [h for h in st["holes"] if h.get("poly")][0]
RING_PER["stabilizer_ring"] = seg_len(st["outer"]) + seg_len(bore["poly"])


def nholes(member, lo=0, hi=999):
    return None


RATES = [
    ("hacksaw cut, small section (<= 40 x 12, rod, pipe, strip)", "4 min per cut"),
    ("hacksaw cut, medium (110 x 35, 90 x 35, 70 x 20, 60 x 60, 60 x 50, 40 x 15, 6061 bar)", "10 min per cut; 14 mm Tr bar 10"),
    ("jigsaw in 6061: 12 mm", "5 min per 100 mm of cut"),
    ("jigsaw in 6061: 20 mm", "8 min per 100 mm of cut"),
    ("drill press hole up to D9", "2 min each including mark, clamp and chamfer"),
    ("drill press hole D10 to D29, or reamed", "4 min each"),
    ("hand tap M2.5 to M6 / M8", "3 / 4 min each"),
    ("deburr and file per part", "3 min"),
    ("layout (scribe, punch) per part type", "15 min first, 5 min each further piece"),
    ("column holes through clamped guides", "6 min per hole plus 10 min set-up per column"),
    ("mill, as stated per operation", "set-up 15 min plus cutting"),
    ("lathe, turn ends of a Tr14x3 bar", "40 min per bar"),
    ("heat-set insert", "1.5 min each"),
    ("print set-up and removal", "20 min per print job"),
    ("assembly", "per step, minutes in the Operations table"),
    ("Sean's hours", "4 h per weekday, 8 h per weekend day; printer 20 h per day (both working values)"),
]


def ops():
    O = []

    def add(proc, part, op, q, mn, phase, step=""):
        O.append([step, proc, part, op, q, mn, phase])
    # saw
    add("saw", "cleat_block", "cut 42 from 110 x 35 bar", 3, 10, "S1")
    add("saw", "descent_arm", f"cut {SHOP['descent_arm'][2]} from {SHOP['descent_arm'][1]}", 3, 10, "S1")
    add("saw", "descent_post", "cut 99 from 40 x 15 bar", 3, 10, "S1")
    add("saw", "descent_pad", "cut 15 from 40 x 12 bar", 3, 4, "S1")
    for stem in ("loadcell_seat", "loadcell_carrier", "anchor_block", "top_guide"):
        add("saw", stem, f"cut {SHOP[stem][2]} from {SHOP[stem][1]}", 3, 10, "S1")
    add("saw", "anchor_cover", f"cut {anc_cover[1]} from {anc_cover[0]}", 3, 5, "S1")
    add("saw", "roller_carrier", f"cut {SHOP['roller_carrier'][2]}", 3, 4, "S1")
    add("saw", "strips and washer plates", "25 x 3 strips (9) and 40 x 3 plates (6)", 15, 4, "S1")
    add("saw", "floor strip", "60 x 2 strips 952 and 644", 2, 5, "S1")
    add("saw", "link_pipe", "cut 722, deburr the bore", 6, 4, "S1")
    add("saw", "tower rods", "M8 rod cut 300, file the ends", 6, 4, "S1")
    add("saw", "jackscrew", f"cut Tr14x3 bar to {BAR:g}", 3, 10, "S1")
    add("saw", "plywood", "trim the panel to 914.4 square", 1, 30, "S1")
    # layout
    for stem, q in (("descent_arm", 3), ("descent_post", 3), ("loadcell_seat", 3), ("loadcell_carrier", 3), ("anchor_block", 3), ("top_guide", 3), ("cleat_block", 3), ("roller_carrier", 3)):
        add("layout", stem, "scribe and punch from the hole table", 1, 15 + 5 * (q - 1), "S2")
    add("layout", "drill_ring", "glue the tiled 1:1 template, punch 48 holes", 1, 60, "S3")
    add("layout", "stabilizer_ring", "glue the tiled 1:1 template, punch 36 holes", 1, 50, "S3")
    # jigsaw rings
    for stem, mm in (("drill_ring", 5.0), ("stabilizer_ring", 8.0)):
        L = RING_PER[stem]
        add("jigsaw", stem, f"outline and opening, {L:.0f} mm of cut (from the STEP outline) at {mm:g} min per 100 mm", 1, round(L / 100.0 * mm), "S3")
        add("jigsaw", stem, "drill the pilot, change blades, finish to the line", 1, 20, "S3")
        add("deburr", stem, "file to the line, deburr the edges", 1, 60, "S3")
    # drilling rings
    add("drill", "drill_ring", "drill 48 holes D3.3 to D29 on the drill press", 48, 2.5, "S3")
    add("tap", "drill_ring", "tap M4 x 9 through 12", 9, 3, "S3")
    add("drill", "stabilizer_ring", "drill 36 holes D5 to D5.8", 36, 2.0, "S3")
    add("tap", "stabilizer_ring", "tap M6 x 6 through 20", 6, 3, "S3")
    # arms
    add("mill", "descent_arm", "mill the plate blank to the outline and the tongue (plate 20 only, no post), 3 plates", 3, 90, "S4")
    add("drill", "descent_arm", "drill keeper D6.6 and 2 x D6.6 post bolt holes", 9, 2, "S4")
    add("deburr", "descent_arm", "deburr", 3, 10, "S4")
    add("mill", "descent_post", "face both ends of the sawn bar square to 96.86 (set-up 15 plus cutting 5)", 3, 20, "S4")
    add("drill", "descent_post", "drill 4 x D5.0 on the drill press (2 bottom 14 deep, 2 top 12 deep)", 12, 2, "S4")
    add("tap", "descent_post", "tap 4 x M6", 12, 3, "S4")
    add("deburr", "descent_post", "deburr", 3, 5, "S4")
    # cleat blocks, pads
    add("mill", "cleat_block", "face to 32.5, mill the pocket 20.2 x 17.5 x 42, square the ends", 3, 45, "S2")
    add("drill", "cleat_block", "4 x D9 and the keeper D6.6 / D5.0", 6, 2.5, "S2")
    add("tap", "cleat_block", "tap M6 keeper", 3, 3, "S2")
    add("deburr", "cleat_block", "deburr", 3, 5, "S2")
    add("drill", "descent_pad", "2 x D6.6 and D11 counterbore", 6, 3, "S2")
    add("deburr", "descent_pad", "file the contact face flat", 3, 8, "S2")
    add("drill", "strips and washer plates", "9 strips x 4 holes D9, 6 plates x 4 holes D4.5 (+ ring plates)", 60, 1.5, "S2")
    # small machined
    add("mill", "loadcell_seat", "mill the L from the blank", 3, 60, "S2")
    add("drill", "loadcell_seat", "4 holes", 12, 2.5, "S2")
    add("mill", "loadcell_carrier", "mill the L-shaped carrier", 3, 55, "S2")
    add("drill", "loadcell_carrier", "6 holes", 18, 2.0, "S2")
    add("mill", "anchor_block", "mill outline and cover", 3, 50, "S2")
    add("mill", "anchor_block", "bore D20 and D26 in one setup", 3, 25, "S2")
    add("drill", "anchor_block", "12 small holes", 36, 2.0, "S2")
    add("tap", "anchor_block", "tap M3 x 4 and M4 x 8 per block", 36, 2.5, "S2")
    add("mill", "top_guide", "mill the block", 3, 60, "S2")
    add("mill", "top_guide", "bore D18 / D26 / D28 in one setup", 3, 30, "S2")
    add("drill", "top_guide", "4 x D6.6 and 2 x D2.1", 18, 2.0, "S2")
    add("tap", "top_guide", "tap M2.5 x 2", 6, 2, "S2")
    add("drill", "roller_carrier", "D14.5, ream D15, 2 x D3.3", 9, 4, "S2")
    add("tap", "roller_carrier", "tap M4 x 2", 6, 3, "S2")
    add("deburr", "small parts", "deburr seat, carrier, anchor, guide, roller carrier", 15, 3, "S2")
    add("lathe", "jackscrew", "turn both ends D8 x 11 and D10 x 30", 3, 40, "S2")
    # column drilling
    add("drill", "column", "6 holes D9 through the guides (cleat block, seat leg), a, b, c", 18, 6, "S5")
    add("drill", "column", "set-up and clamp per column, pilot pass", 3, 10, "S5")
    add("tap", "column", "tap M8 x 2 in the top cell bores", 6, 4, "S5")
    # plywood
    add("drill", "plywood", "match-drill 42 holes D6.6 with pilot check and D20 x 8 counterbore from the underside", 42, 5.5, "S6")
    # inserts and print set-up
    add("insert", "tower", "heat-set 8 x M4, 4 x M6, 2 x M5", 3, 21, "P1")
    add("insert", "link_socket", "heat-set 4 x M5", 6, 6, "P1")
    add("insert", "top_bracket, bottom_bracket", "heat-set 4 + 6 M5", 3, 15, "P1")
    jobs = 3 + 3 + 5 + 6 + 2 + 1 + 1 + 1 + 1 + 6
    add("print", "all printed parts", "set-up and removal per print job (jobs counted in print_list.md order: 3 saddles, 3 towers, 5 arc plates, 6 brackets, 2 socket plates, stand, holder, wingnut, 7 collets); taken from the day each job starts", jobs, 20, "PJ")
    add("print", "slicer", "slicer pass on foot saddle, tower, collet before the first print", 1, 180, "P0")
    for n, ph, op, pa, q, mn in STEPS:
        add("assembly", pa.split(",")[0] if pa else "all", STEP_TITLE[n], q, mn, ph, str(n))
    return O


STEP_TITLE = {
    1: "Lay out the parts and mark the plywood corner", 2: "T-nuts into the crossbar slots", 3: "T-nuts into the stem slots",
    4: "Set the stem on the crossbar with the corner brackets", 5: "Match-drill the plywood", 6: "Bolt the base to the plywood",
    7: "Bolt on the three foot saddles", 8: "Bolt on the stand receiver and the cell box", 9: "Column prep: drop-in and roll-in T-nuts",
    10: "Fit the towers", 11: "Fit the rails", 12: "Stand the columns in the saddles", 13: "Fit the tie ring",
    14: "Build the ring group on the bench", 15: "Feed the ring group onto the rails and set it on the wood blocks",
    16: "Bolt the arm posts to the arms", 17: "Fit the cleat blocks, arms and keepers", 18: "Fit the load-cell seats and carriers",
    19: "Fit the lift stack and take out the wood blocks", 20: "Fit and shim the descent pads", 21: "Fit the core stand",
    22: "Run the load-cell cable route", 23: "Mount the lamp and wire the drivers", 24: "First powered check under lockout", 25: "Dry run",
}
assert sorted(STEP_TITLE) == [x[0] for x in STEPS]
PH_NAME = {"P0": "Slicer pass", "S1": "Saw cuts", "S2": "Small machined parts", "S3": "Rings", "S4": "Arms", "S5": "Column drilling",
           "S6": "Plywood match-drill", "P1": "Heat-set inserts", "PJ": "Print set-up",
           "A0": ST_LAY, "A1": ST_BASE, "A2": ST_COL, "A3": ST_COL, "A4": ST_RING, "A5": ST_ARM, "A6": ST_LIFT, "A7": ST_CORE, "A8": ST_CAB}


def ph_label(k):
    """Name shown in the day plan; assembly stages carry their short code after the name."""
    return f"{PH_NAME[k]} {k}" if k.startswith("A") else PH_NAME[k]


PHASES = [
    # key, label, depends on print group (or None), order
    ("P0", "Slicer pass and print set-up", None),
    ("S1", "Saw cuts", None),
    ("S2", "Cleat blocks, pads, small machined parts, lathe", None),
    ("S3", "Rings: jigsaw, drill, tap", None),
    ("S4", "Arms (mill)", None),
    ("P1", "Heat-set inserts", "brackets"),
    ("S6", "Plywood match-drill", "foot_saddle"),
    ("A0", "Lay out", None),
    ("A1", "Base build", "foot_saddle"),
    ("A2", "Column prep, towers, rails", "tower"),
    ("S5", "Column drilling through guides", None),
    ("A3", "Stand columns, tie ring", "tie_segment"),
    ("A4", "Ring group, feed up the rails", "link_socket"),
    ("A5", "Arms, cleats, load-cell seats, pads", None),
    ("A6", "Lift stack", None),
    ("A7", "Core stand", "collet1"),
    ("A8", "Cables, lamp and drivers, dry run", None),
]


def schedule(O):
    hours = {}
    for r in O:
        hours[r[6]] = hours.get(r[6], 0.0) + r[4] * r[5] / 60.0
    hours["P0"] = hours.get("P0", 0.0)
    # printer queue completion day
    cum, done = 0.0, {}
    for job, key, h, note in QUEUE:
        cum += h
        done[key] = math.ceil(cum / 20.0)
    NJ = [3, 3, 5, 6, 2, 1, 1, 1, 1, 6]
    over = {}
    cum2 = 0.0
    for (job, key, h, note), nj in zip(QUEUE, NJ):
        d0 = int(cum2 // 20.0) + 1
        over[d0] = over.get(d0, 0.0) + nj * 20.0 / 60.0
        cum2 += h
    start = {}
    plan = []
    remaining = {k: hours.get(k, 0.0) for k, _, _ in PHASES}
    ph_done = {}
    day = 1
    log = []
    waiting_days = 0
    while any(v > 1e-6 for v in remaining.values()) and day < 90:
        wd = (day - 1) % 7
        cap = (4.0 if wd < 5 else 8.0) - min(over.get(day, 0.0), 2.0)
        todo = []
        for k, label, dep in PHASES:
            if remaining[k] <= 1e-6:
                continue
            if dep and done[dep] >= day:
                continue
            # A-phases are sequenced: need previous A-phase dependencies
            if k.startswith("A") and k != "A0":
                prev = [kk for kk, _, _ in PHASES if kk.startswith("A") and kk < k and kk != "A0"]
                if any(remaining[x] > 1e-6 for x in prev):
                    continue
            if k == "A1" and (remaining["S6"] > 1e-6 or remaining["A0"] > 1e-6):
                pass
            if k in ("A5", "A4") and (remaining["S2"] > 1e-6 or remaining["S3"] > 1e-6 or remaining["S4"] > 1e-6 or remaining["S5"] > 1e-6 and k == "A5"):
                continue
            if k == "S5" and (remaining["S2"] > 1e-6):
                continue
            todo.append(k)
        used, did = 0.0, []
        for k in todo:
            if used >= cap - 1e-6:
                break
            take = min(cap - used, remaining[k])
            remaining[k] -= take
            used += take
            did.append(f"{ph_label(k)} {take:.1f} h")
        if not did:
            waiting_days += 1
        pj = [j for j, (job, key, h, n) in enumerate(QUEUE, 1) if False]
        plan.append((day, cap, did + ([f"print set-up {min(over.get(day, 0.0), 2.0):.1f} h"] if over.get(day) else [])))
        for k in remaining:
            if remaining[k] <= 1e-6 and k not in ph_done:
                ph_done[k] = day
        day += 1
    return hours, plan, done, waiting_days, ph_done


def hours_md():
    O = ops()
    hours_by_proc = {}
    for r in O:
        hours_by_proc[r[1]] = hours_by_proc.get(r[1], 0.0) + r[4] * r[5] / 60.0
    hrs, plan, done, wait, ph_done = schedule(O)
    grand = sum(hours_by_proc.values())
    last = plan[-1][0]
    print_end = math.ceil(sum(h for _, _, h, _ in QUEUE) / 20.0)
    waiting = "no day waits on a print" if wait == 0 else f"{wait} days wait on a print"
    s = (f"# Basement hours\n\nThis file totals the hands-on hours for every operation and lays them out day by day. Use it to plan the month: hands finish on day {last}, the printer finishes on day {print_end}, and {waiting}.\n\n"
         "Every operation has minutes. All minutes are working rates, stated once below, and the counts come from the hole tables, the cut list and the assembly order. "
         "Printer machine hours are separate: they run unattended and are not Sean's hours. The Part column holds the file name of the part's model, and bom.md gives its plain name.\n\n## Rates\n\n")
    s += table(["Operation", "Rate (working value)"], [list(r) for r in RATES])
    s += "\n## Operations\n\n"
    rows = []
    for r in O:
        step, proc, part, op, q, mn, ph = r
        rows.append([step, proc, part, op, f"{q:g}", f"{mn:g}", f"{q * mn:.0f}", PH_NAME[ph]])
    s += table(["Step", "Process", "Part", "Operation", "Qty", "Min each", "Total min", "Stage or shop work"], rows)
    s += "\n## Totals\n\n"
    trs = [[k, f"{v:.2f}"] for k, v in sorted(hours_by_proc.items())]
    trs.append(["grand total", f"{grand:.2f}"])
    trs.append(["printer machine hours (separate, not in the grand total)", f"{PRINT_TOTAL:.1f}"])
    s += table(["Process", "Hours"], trs)
    s += f"\nHands-on time is {grand:.1f} h. The printer plan is {PRINT_TOTAL} h ({H_ONE} h with one collet size).\n"
    # longest hand jobs
    jobs = {}
    for r in O:
        if r[1] in ("assembly", "print"):
            continue
        key = (r[2], r[1])
        jobs[key] = jobs.get(key, 0.0) + r[4] * r[5] / 60.0
    per_part = {}
    for (part, proc), h in jobs.items():
        per_part[part] = per_part.get(part, 0.0) + h
    top = sorted(per_part.items(), key=lambda x: -x[1])[:3]
    s += "\nThe three longest hand jobs, by part and across all processes: " + "; ".join(f"{NAME.get(p, p)} {h:.1f} h" for p, h in top) + ".\n"
    s += ("\n## Day plan\n\nStart on a Monday: days 1 to 5 are weekdays at 4 h, and days 6 and 7 are weekend days at 8 h (working values). "
          "Print jobs run in the order of print_list.md at 20 h per day on the printer, and each stage waits for the printed parts it needs. "
          "Stage names in the work column carry the stage's short code, which also appears in the Phase column of assembly_order.md.\n\n")
    cum = 0.0
    jobs_by_day = {}
    for job, key, h, n in QUEUE:
        a, b = cum, cum + h
        cum = b
        for d in range(int(a // 20) + 1, int((b - 1e-9) // 20) + 2):
            jobs_by_day.setdefault(d, []).append(job.split(" (")[0])
    drows = []
    for day, cap, did in plan:
        drows.append([day, f"{cap:.1f}", "; ".join(did) if did else "waiting for prints", "; ".join(jobs_by_day.get(day, [])) or "-"])
    s += table(["Day", "Hours available", "Sean's work (phase, hours)", "Printer"], drows)
    s += f"\nHands finish on day {last}; the printer (all seven collets) finishes on day {print_end}; one collet size on day {math.ceil((sum(h for _, _, h, _ in QUEUE) - collet_each * 6) / 20.0)}. Days waiting on prints: {wait}.\n"
    return s, O, hrs, plan, hours_by_proc, grand, top, wait, last, print_end, ph_done


def main():
    pngs()
    rows, holes = drill_members()
    write("print_list.md", print_list_md())
    write("bom.md", bom_md())
    write("cut_list.md", cut_md())
    write("drilling_templates.md", drill_md(rows, holes))
    write("weld_list.md", weld_md())
    write("assembly_order.md", assembly_md())
    txt, O, hrs, plan, hp, grand, top, wait, last, print_end, ph_done = hours_md()
    write("basement_hours.md", txt)
    json.dump({"hours_by_process": hp, "grand": grand, "top3": top, "hands_last_day": last, "print_end_day": print_end, "wait_days": wait, "phase_done": ph_done,
               "phase_hours": hrs}, open(ROOT / "_gen_summary.json", "w"), indent=1) if False else None
    print("GEN_OK", f"hands {grand:.1f} h; top3 {top}; hands last day {last}; print end day {print_end}; waiting days {wait}; phase done {ph_done}")


if __name__ == "__main__":
    main()
