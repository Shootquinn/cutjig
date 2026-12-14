"""Step 8.75 P-1c: the Step 8 assembly as one FreeCAD document of App::Link objects, a placement ledger, five poses, and the STEP exported from it.
Run under freecadcmd from the repo root:
    freecadcmd build_parts/step8_assemble.py                      (full run, at the conversion close 8.75.16)
    STEP8_ASM_ALLOW_MISSING=1 freecadcmd build_parts/step8_assemble.py   (partial run: designs without an FCStd are listed and counted)
Outputs (OUT = STEP8_ASM_OUT, default output/step8): jig_assembly.FCStd, jig_assembly.step; ledger STEP8_ASM_LEDGER (default results/step8_assembly_ledger.json).
Inputs: STEP8_ASM_PARTS (default parts_cache/step8): <part>.json instance records and <part>.FCStd (one Body per instance; Part::Feature for the proxies).
Renders (C-12 input, manual visual gate): STEP8_ASM_MODE=render freecadcmd build_parts/step8_assemble.py writes <STEP8_ASM_RENDER_DIR, default OUT/renders>/<pose>_<view>.png
for the five poses and iso, front, side, plan (FreeCAD headless has no GUI view, so tessellation + matplotlib Agg inside freecadcmd). Sentinel STEP8_ASM_RENDER_OK.
Sentinels: STEP8_ASM_OK, STEP8_ASM_MISSING (full run, a design lacks its FCStd), STEP8_ASM_DIVERGED (preflight), STEP8_ASM_FAIL.

Composition rule (LLM-PLM 2.7, App::Link with LinkTransform False, tested in FreeCAD 1.1.4): Link.Placement REPLACES the linked object's own Placement.
For an instance at the pose with dz:  Link.Placement = T(0, 0, dz) * Source.Placement,  Source.Placement = the Body (or Part::Feature) Placement in the part FCStd.
A column Body (descent_pad_a: Placement = rotation about z by the column azimuth, sketches in the column frame) therefore gets Rz(az) with base z = dz; a jig-frame Body
(holder: identity Placement) gets base (0, 0, dz). Fixed instances: dz = 0 at every pose.

Roles (ledger `role`): the collet family has seven sizes for one seat; the size for core.diameter_nominal (collet_100p0) sits on the seat, the other six are `alternate` links
shifted to a park row (`park_offset`, y PARK_ROW_Y) so no two collets and no alternate and the holder share space; `keepout` marks the motor_keepout prisms (JSON `not_a_part`), which are
probe solids, not parts. Every instance stays a link (265 of 265). Volume sums and overlap sweeps skip `keepout` rows.

Pose mechanism: ONE document, pose selected by the spreadsheet `Poses` (cell B1, alias pose_index, 0..4 = load, start, capture_end, park, top_stop; cells B4..B8 hold the dz per
pose). Each MOVING link carries the expression  Placement.Base.z = Poses.dz_moving + <Source base z>;  dz_moving (B2) selects the dz of the current pose. Saved state: start.
Reasons: one file holds all five poses (F-11), the poses read headless (open, set B1, recompute, read Placement: no GUI), the same cell moves the jig in the GUI, and the STEP is
exported from the saved start pose. Moving instances are those whose parts_cache/step8/<part>.json record says `moves: true`; everything else is fixed.
Pose dz: step8col.POSE_DZ (Quinn's ring offsets: load 125, start 0, capture_end -500, park 125, top_stop 130) plus step8lib.park_dz(p) on park and top_stop (DN 63 (h): 5.16).

Pre-flight (LLM-PLM 5.2.1, F-14): preflight_check() runs before App.newDocument. An existing assembly is compared with its recorded ledger (link count, ledger sha256, link
placements) and the part FCStds with the values the ledger recorded (volume, bbox extents, placement). A divergence is reported by instance id; the assembly is not
overwritten unless STEP8_ASM_REBUILD=1 (the overwrite is logged)."""
import hashlib
import json
import os
import pathlib
import sys
import time
import traceback

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import common  # noqa: E402
import step8col as C  # noqa: E402
import step8lib as L  # noqa: E402

ROOT = common.ROOT
PARTS_DIR = pathlib.Path(os.environ["STEP8_ASM_PARTS"]) if os.environ.get("STEP8_ASM_PARTS") else ROOT / "parts_cache" / "step8"
OUT_DIR = pathlib.Path(os.environ["STEP8_ASM_OUT"]) if os.environ.get("STEP8_ASM_OUT") else ROOT / "output" / "step8"
LEDGER = pathlib.Path(os.environ["STEP8_ASM_LEDGER"]) if os.environ.get("STEP8_ASM_LEDGER") else ROOT / "results" / "step8_assembly_ledger.json"
FCSTD = OUT_DIR / "jig_assembly.FCStd"
STEP = OUT_DIR / "jig_assembly.step"
POSES = ("load", "start", "capture_end", "park", "top_stop")
START = POSES.index("start")
SENTINEL = "STEP8_ASM_OK"
ALLOW_MISSING = os.environ.get("STEP8_ASM_ALLOW_MISSING") == "1" or "--allow-missing" in sys.argv
REBUILD = os.environ.get("STEP8_ASM_REBUILD") == "1"
TOL_MM, TOL_DEG, TOL_VOL, TOL_BBOX = 0.01, 0.01, 1e-5, 0.01     # ASSUMED (no params key); C-11 pins 0.01 mm and 0.01 deg
PROXIES = ()      # jig fastener heads retired 2026-12-14 (Quinn: no modelled fasteners in the jig); motor_keepout is a Body since B3b
SHEET = "Poses"


class AssemblyStop(RuntimeError):
    def __init__(self, report):
        super().__init__(report)
        self.report = report


# ------------------------------------------------------------------ numbers (pure python)
def pose_table(p):
    """{pose: dz} from params: Quinn's ring offsets, park and top_stop plus park_dz (DN 63 (h))."""
    pdz = L.park_dz(p)
    d = dict(C.POSE_DZ)
    d["park"] += pdz
    d["top_stop"] += pdz
    return {k: d[k] for k in POSES}, pdz


def read_records(parts_dir=None):
    """[(part, record dict)] from <parts_dir>/<part>.json, sorted by part."""
    parts_dir = pathlib.Path(parts_dir or PARTS_DIR)
    return [(jp.stem, json.loads(jp.read_text(encoding="utf-8"))) for jp in sorted(parts_dir.glob("*.json"))]


def ledger_sha(led):
    """sha256 of the canonical JSON of the poses and instance rows (the ledger content the links are built from)."""
    body = json.dumps({"poses": led["poses"], "instances": led["instances"]}, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(body.encode("utf-8")).hexdigest()


def matrix_rows(pl):
    a = pl.Matrix.A
    return [[round(a[4 * i + j], 9) for j in range(4)] for i in range(4)]


# ------------------------------------------------------------------ sources (read-only)
def open_sources(records, only_existing=True):
    """Open every part FCStd (LLM-PLM 2.7: sources are open before any link is created). Returns ({part: doc}, [designs without an FCStd])."""
    import FreeCAD as App
    docs, missing = {}, []
    for part, _ in records:
        fp = PARTS_DIR / f"{part}.FCStd"
        if fp.is_file():
            docs[part] = App.openDocument(str(fp))
        else:
            missing.append(part)
    return docs, missing


def source_object(doc, iid):
    """The Body (or proxy Part::Feature) whose Label equals the instance id."""
    for o in doc.Objects:
        if o.Label == iid and o.TypeId in ("PartDesign::Body", "Part::Feature"):
            return o
    return None


def source_state(o):
    """Volume, optimal bbox extents and Placement matrix of a source object: the values the ledger records and the preflight compares."""
    sh = o.Shape
    bb = sh.optimalBoundingBox(False, False)
    return {"type": o.TypeId, "volume": round(sh.Volume, 6), "extent": [round(bb.XLength, 6), round(bb.YLength, 6), round(bb.ZLength, 6)], "placement": matrix_rows(o.Placement)}


PARK_ROW_Y = -800.0       # world y of the alternate-collet park row: 273 beyond the plywood sheet edge (-527.2), 280 beyond the stem end (-518.5), clear of the foot saddles
PARK_ROW_PITCH = 250.0    # x pitch of the park row (the largest collet is under 200 across)


def collet_active_id(p):
    """Instance id of the collet in use: the size for core.diameter_nominal (collet_100p0 at 100.0). The other six sizes of the family share its seat."""
    d = float(L.G(p, "core.diameter_nominal"))
    whole = int(d)
    return "collet_%03dp%d" % (whole, int(round((d - whole) * 10)))


def park_offsets(p, records):
    """{instance id: [dx, dy, 0]} for the collet sizes that are not in use: a row at y PARK_ROW_Y, x centred on the jig axis, ascending by size (Topologist FIX-4:
    seven sizes stacked on one seat overlap each other and the holder; the set is shown as one in use and six on the shelf)."""
    act = collet_active_id(p)
    ids = sorted(r["id"] for part, rec in records if part == "collet" for r in rec["instances"])
    if act not in ids:
        raise RuntimeError(f"active collet {act} is not an instance of the collet design {ids}")
    alt = [i for i in ids if i != act]
    x0 = -PARK_ROW_PITCH * (len(alt) - 1) / 2.0
    return {i: [x0 + k * PARK_ROW_PITCH, PARK_ROW_Y, 0.0] for k, i in enumerate(alt)}


def build_ledger(records, docs, missing, p):
    """Ledger from the JSON records and the part FCStd Bodies. Row: instance id, part, group, JSON bbox (world position at start), Source.Placement, link placement at start,
    recorded source volume and extents (the preflight reference). Missing designs: listed with their instance ids."""
    poses, pdz = pose_table(p)
    park = park_offsets(p, records) if "collet" not in missing and any(pt == "collet" for pt, _ in records) else {}
    rows, miss_ids, errs = [], [], []
    for part, rec in records:
        moving = bool(rec.get("moves", False))
        for r in rec["instances"]:
            if part in missing:
                miss_ids.append(r["id"])
                continue
            o = source_object(docs[part], r["id"])
            if o is None:
                errs.append(f"part {part}: no Body or Part::Feature with Label {r['id']!r} in {part}.FCStd")
                continue
            st = source_state(o)
            start = [list(rw) for rw in st["placement"]]
            off = park.get(r["id"])
            if off is not None:
                for k in range(3):
                    start[k][3] = round(start[k][3] + off[k], 9)
            rows.append({"id": r["id"], "part": part, "group": "moving" if moving else "fixed", "source_type": st["type"], "json_bbox": r["bbox"],
                         "json_bbox_min": r["bbox"][:3], "source_placement": st["placement"], "link_placement_start": start,
                         "source_volume": st["volume"], "source_extent": st["extent"]})
            if off is not None:
                rows[-1]["role"] = "alternate"
                rows[-1]["park_offset"] = off
            elif rec.get("not_a_part"):
                rows[-1]["role"] = "keepout"                  # a probe prism (motor_keepout), not a part: out of the volume sums and the overlap sweep (Topologist FIX-5)
    led = {"sentinel": "STEP8_ASM_LEDGER_OK", "generated_by": "build_parts/step8_assemble.py", "parts_dir": str(PARTS_DIR).replace("\\", "/"),
           "pose_order": list(POSES), "park_dz": pdz,
           "rule": "Link.Placement = T(0,0,dz) * Source.Placement; moving links carry expression Placement.Base.z = Poses.dz_moving + source base z; fixed links dz = 0",
           "poses": poses, "partial": bool(missing), "missing_designs": sorted(missing), "missing_instances": miss_ids, "instances": rows}
    led["sha256"] = ledger_sha(led)
    return led, errs


# ------------------------------------------------------------------ pre-flight (F-14)
def _rot_deg(a, b):
    """Angle between the rotations of two 4x4 row matrices, degrees."""
    import math
    r = [[sum(a[i][k] * b[j][k] for k in range(3)) for j in range(3)] for i in range(3)]       # a * b^T
    c = max(-1.0, min(1.0, (r[0][0] + r[1][1] + r[2][2] - 1.0) / 2.0))
    return math.degrees(math.acos(c))


def _pos_mm(a, b):
    return max(abs(a[i][3] - b[i][3]) for i in range(3))


def preflight_check(new_led, fcstd=None, ledger_path=None):
    """LLM-PLM 5.2.1 for the assembly. Runs before App.newDocument. No assembly: nothing to compare. Existing assembly: (1) its ledger file exists and its sha256 equals the
    hash stored in the document Comment, (2) link count equals the ledger rows, (3) every link placement at the start pose equals its ledger row (0.01 mm, 0.01 deg),
    (4) every instance in both ledgers has the recorded volume (relative 1e-5), extents (0.01 mm) and placement in the part FCStd it has now, and no recorded
    instance has vanished. Added instances are listed, not divergences. Returns {status, divergences, added}; raises AssemblyStop with the report on divergence."""
    import FreeCAD as App
    fcstd = pathlib.Path(fcstd or FCSTD)
    ledger_path = pathlib.Path(ledger_path or LEDGER)
    rep = {"status": "no assembly", "divergences": [], "added": [], "mtime": None}
    if not fcstd.is_file():
        return rep
    rep["mtime"] = fcstd.stat().st_mtime
    div = rep["divergences"]
    doc = App.openDocument(str(fcstd))
    try:
        comment = doc.Comment or ""
        links = {o.Name: o for o in doc.Objects if o.TypeId == "App::Link"}
        if not ledger_path.is_file():
            div.append(f"ledger file {ledger_path} missing")
            old = None
        else:
            old = json.loads(ledger_path.read_text(encoding="utf-8"))
            fsha = ledger_sha(old)
            if old.get("sha256") != fsha:
                div.append(f"ledger file edited: stored sha256 {str(old.get('sha256'))[:12]} vs content {fsha[:12]}")
            if f"ledger_sha256={old.get('sha256')}" not in comment:
                div.append(f"assembly built from another ledger: document Comment {comment!r} vs ledger sha256 {str(old.get('sha256'))[:12]}")
        if old is not None:
            rows = {r["id"]: r for r in old["instances"]}
            if len(links) != len(rows):
                div.append(f"link count {len(links)} vs ledger {len(rows)}")
            sheet = doc.getObject(SHEET)
            if sheet is not None:
                sheet.set("B1", str(START))
                doc.recompute()
            for iid, row in rows.items():
                l = links.get(iid)
                if l is None:
                    div.append(f"instance {iid}: link missing in the assembly")
                    continue
                got = matrix_rows(l.Placement)
                dp, da = _pos_mm(got, row["link_placement_start"]), _rot_deg(got, row["link_placement_start"])
                if dp > TOL_MM or da > TOL_DEG:
                    div.append(f"instance {iid}: link placement off the ledger by {dp:.3f} mm, {da:.3f} deg")
            for iid in links:
                if iid not in rows:
                    div.append(f"instance {iid}: link not in the ledger")
            new_rows = {r["id"]: r for r in new_led["instances"]}
            for iid, row in rows.items():
                nr = new_rows.get(iid)
                if nr is None:
                    if iid in new_led.get("missing_instances", []):
                        div.append(f"instance {iid} ({row['part']}): recorded in the assembly, its part FCStd is now missing")
                    else:
                        div.append(f"instance {iid} ({row['part']}): recorded in the assembly, absent from the part records")
                    continue
                dv = abs(nr["source_volume"] - row["source_volume"])
                if dv > TOL_VOL * abs(row["source_volume"]):
                    div.append(f"instance {iid} ({row['part']}): part FCStd volume {nr['source_volume']:.3f} vs ledger {row['source_volume']:.3f} ({nr['source_volume'] - row['source_volume']:+.3f} mm3)")
                for ax, a, b in zip("XYZ", nr["source_extent"], row["source_extent"]):
                    if abs(a - b) > TOL_BBOX:
                        div.append(f"instance {iid} ({row['part']}): part FCStd bbox {ax} extent {a:.3f} vs ledger {b:.3f}")
                dp, da = _pos_mm(nr["source_placement"], row["source_placement"]), _rot_deg(nr["source_placement"], row["source_placement"])
                if dp > TOL_MM or da > TOL_DEG:
                    div.append(f"instance {iid} ({row['part']}): part Body placement moved {dp:.3f} mm, {da:.3f} deg")
            rep["added"] = [iid for iid in new_rows if iid not in rows]
    finally:
        App.closeDocument(doc.Name)
    rep["status"] = "diverged" if div else "match"
    if div:
        raise AssemblyStop(rep)
    return rep


# ------------------------------------------------------------------ document
def build_document(led, docs):
    """Assembly document: saved first (external links need an owner file; written under a temporary name), the Poses sheet, one App::Link per ledger row."""
    import FreeCAD as App
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tmp = OUT_DIR / "jig_assembly.building.FCStd"
    if tmp.exists():
        tmp.unlink()
    doc = App.newDocument("jig_assembly")
    doc.saveAs(str(tmp))
    sh = doc.addObject("Spreadsheet::Sheet", SHEET)
    sh.Label = SHEET
    sh.set("A1", "pose_index (0 load, 1 start, 2 capture_end, 3 park, 4 top_stop)")
    sh.set("B1", str(START))
    sh.setAlias("B1", "pose_index")
    sh.set("A2", "dz of the moving group at the selected pose, mm")
    sh.set("B2", "=" + "+".join(f"B{4 + i}*(B1=={i})" for i in range(len(POSES))))
    sh.setAlias("B2", "dz_moving")
    for i, n in enumerate(POSES):
        sh.set(f"A{4 + i}", n)
        sh.set(f"B{4 + i}", "=" + repr(float(led["poses"][n])))
        sh.setAlias(f"B{4 + i}", "dz_" + n)
    doc.recompute()
    for row in led["instances"]:
        src = source_object(docs[row["part"]], row["id"])
        l = doc.addObject("App::Link", row["id"])
        l.Label = row["id"]
        l.LinkTransform = False                    # Link.Placement is the only transform (LLM-PLM 2.7)
        l.LinkedObject = src
        l.Placement = App.Placement(App.Matrix(*[v for r in row["link_placement_start"] for v in r]))
        if row["group"] == "moving":
            l.setExpression("Placement.Base.z", f"{SHEET}.dz_moving + {row['link_placement_start'][2][3]!r}")
        l.Visibility = True
    doc.Comment = f"step8_assembly ledger_sha256={led['sha256']}"
    doc.recompute()
    bad = [o.Name for o in doc.Objects if "Invalid" in o.State or "Error" in o.State]
    if bad:
        raise RuntimeError(f"links invalid after recompute: {bad[:10]}")
    return doc, tmp


def save_final(doc, tmp):
    """The final file replaces an existing one only here, after the document built clean; saveAs without a .FCBak."""
    if FCSTD.exists():
        FCSTD.unlink()
    doc.saveAs(str(FCSTD))
    if tmp.exists():
        tmp.unlink()


def export_step(doc):
    """STEP from the assembly document (never from another path): every link at the saved (start) pose."""
    import Import
    links = [o for o in doc.Objects if o.TypeId == "App::Link"]
    if STEP.exists():
        STEP.unlink()
    Import.export(links, str(STEP))
    return len(links)


def main():
    t0 = time.time()
    p = L.params()
    records = read_records()
    docs, missing = open_sources(records)
    n_inst = sum(len(r["instances"]) for _, r in records)
    if missing and not ALLOW_MISSING:
        n_miss = sum(len(r["instances"]) for pt, r in records if pt in missing)
        print(f"STEP8_ASM_MISSING {len(missing)} of {len(records)} designs have no FCStd in {PARTS_DIR} ({n_miss} of {n_inst} instances): {', '.join(missing)}", flush=True)
        print("  The full run needs all designs (8.75.16). Partial run: STEP8_ASM_ALLOW_MISSING=1 or --allow-missing.", flush=True)
        print("STEP8_ASM_FAIL", flush=True)
        return
    led, errs = build_ledger(records, docs, missing, p)
    if errs:
        raise RuntimeError("; ".join(errs))
    try:
        rep = preflight_check(led)
    except AssemblyStop as e:
        rep = e.report
        print("PREFLIGHT DIVERGENCE (LLM-PLM 5.2.1: the existing assembly and the part FCStds disagree with its ledger):", flush=True)
        for d in rep["divergences"]:
            print("  - " + d, flush=True)
        if not REBUILD:
            print("STEP8_ASM_DIVERGED", flush=True)
            print(f"  {FCSTD} not written (mtime {rep['mtime']}). Sync the part from the FCStd, or set STEP8_ASM_REBUILD=1 to authorize the overwrite (logged).", flush=True)
            print("STEP8_ASM_FAIL", flush=True)
            return
        print(f"PREFLIGHT: STEP8_ASM_REBUILD=1 authorizes the overwrite of {FCSTD} ({len(rep['divergences'])} divergences logged above)", flush=True)
    print(f"PREFLIGHT {FCSTD.name}: {rep['status']}" + (f", added {rep['added']}" if rep.get("added") else ""), flush=True)
    doc, tmp = build_document(led, docs)
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    LEDGER.write_text(json.dumps(led, indent=1), encoding="utf-8")
    save_final(doc, tmp)
    n_step = export_step(doc)
    n_links = sum(1 for o in doc.Objects if o.TypeId == "App::Link")
    if not STEP.is_file() or STEP.stat().st_mtime < FCSTD.stat().st_mtime:
        # same-second timestamps are equal, never older; an export older than the FCStd means a failed export
        raise RuntimeError(f"STEP {STEP} missing or older than {FCSTD}")
    print(f"{SENTINEL} {n_links} links of {n_inst} instances, {len(led['missing_instances'])} missing ({len(missing)} designs: {', '.join(sorted(missing)) or 'none'}), "
          f"poses {','.join(f'{k}={v:.2f}' for k, v in led['poses'].items())}, ledger {LEDGER}, step {n_step} links {STEP.stat().st_size / 1024:.0f} KB, {time.time() - t0:.1f} s", flush=True)


# ------------------------------------------------------------------ renders (multi-view PNG per pose)
VIEWS = {   # name: (right axis, up axis, toward-viewer axis) in world coordinates
    "iso": ((0.7071, 0.7071, 0.0), (-0.4082, 0.4082, 0.8165), (0.5774, -0.5774, 0.5774)),
    "front": ((1.0, 0.0, 0.0), (0.0, 0.0, 1.0), (0.0, -1.0, 0.0)),        # looking along +y
    "side": ((0.0, 1.0, 0.0), (0.0, 0.0, 1.0), (1.0, 0.0, 0.0)),          # looking along -x
    "plan": ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)),          # looking down
}


def render_main():
    import numpy as np
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.collections import PolyCollection
    import FreeCAD as App
    import Part
    t0 = time.time()
    outd = pathlib.Path(os.environ.get("STEP8_ASM_RENDER_DIR") or OUT_DIR / "renders")
    outd.mkdir(parents=True, exist_ok=True)
    doc = App.openDocument(str(FCSTD))
    sheet = doc.getObject(SHEET)
    links = [o for o in doc.Objects if o.TypeId == "App::Link"]
    moving = {r["id"] for r in json.loads(LEDGER.read_text(encoding="utf-8"))["instances"] if r["group"] == "moving"}
    defl = float(os.environ.get("STEP8_ASM_RENDER_DEFL", "1.5"))

    def mesh(o):
        v, f = Part.getShape(o).tessellate(defl)
        return (np.array([[p.x, p.y, p.z] for p in v]), np.array(f, dtype=int)) if f else (np.zeros((0, 3)), np.zeros((0, 3), dtype=int))
    fixed_mesh = {o.Name: mesh(o) for o in links if o.Name not in moving}
    per_pose = {}
    for i, pose in enumerate(POSES):
        sheet.set("B1", str(i))
        doc.recompute()
        per_pose[pose] = {o.Name: (mesh(o) if o.Name in moving else fixed_mesh[o.Name]) for o in links}
    sheet.set("B1", str(START))
    allv = np.vstack([v for pm in per_pose.values() for v, _ in pm.values() if len(v)])
    lo, hi = allv.min(axis=0), allv.max(axis=0)
    rng = np.random.RandomState(8)
    pal = {o.Name: plt.cm.tab20(rng.randint(0, 20)) for o in links}
    n_png = 0
    for vname, (rt, up, tw) in VIEWS.items():
        M = np.array([rt, up, tw])
        corners = np.array([[x, y, z] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]) @ M.T
        cl, ch = corners.min(axis=0), corners.max(axis=0)
        pad = 0.04 * max(ch[0] - cl[0], ch[1] - cl[1])
        for pose in POSES:
            polys, cols, depth = [], [], []
            for name, (v, f) in per_pose[pose].items():
                if not len(f):
                    continue
                w = v @ M.T
                tri = w[f]
                nrm = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
                ln = np.linalg.norm(nrm, axis=1)
                ln[ln == 0] = 1.0
                lam = np.abs((nrm / ln[:, None]) @ np.array([0.3, 0.4, 0.87]))
                base = np.array(pal[name][:3]) * (1.0 if name in moving else 0.7)
                for k in range(len(f)):
                    polys.append(tri[k, :, :2])
                    cols.append(tuple(np.clip(base * (0.35 + 0.65 * lam[k]), 0, 1)))
                depth.extend(tri[:, :, 2].mean(axis=1))
            order = np.argsort(depth)
            fig = plt.figure(figsize=(9, 9), dpi=110)
            ax = fig.add_axes([0.01, 0.01, 0.98, 0.94])
            ax.add_collection(PolyCollection([polys[i] for i in order], facecolors=[cols[i] for i in order], edgecolors="none", linewidths=0))
            ax.set_xlim(cl[0] - pad, ch[0] + pad)
            ax.set_ylim(cl[1] - pad, ch[1] + pad)
            ax.set_aspect("equal")
            ax.axis("off")
            fig.suptitle(f"jig_assembly  pose {pose}  dz {json.loads(LEDGER.read_text(encoding='utf-8'))['poses'][pose]:+.2f} mm  view {vname}  ({len(links)} links)", fontsize=10, y=0.99)
            fig.savefig(str(outd / f"{pose}_{vname}.png"))
            plt.close(fig)
            n_png += 1
    print(f"STEP8_ASM_RENDER_OK {n_png} PNG in {outd}, {len(links)} links, deflection {defl} mm, {time.time() - t0:.1f} s", flush=True)


def run():
    try:
        if os.environ.get("STEP8_ASM_MODE") == "render":
            render_main()
            return
        main()
    except BaseException:
        traceback.print_exc()
        print("STEP8_ASM_FAIL", flush=True)


run()
