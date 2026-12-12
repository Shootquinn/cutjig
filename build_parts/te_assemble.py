"""Step 12.6.6: the top-end assembly joined to Sean's jig. Run under freecadcmd from the repo root:
    freecadcmd build_parts/te_assemble.py
Outputs (OUT = TE_ASM_OUT, default output/topend): topend_assembly.FCStd (App::Link per top-end instance, LinkTransform False, Poses sheet), topend_assembly.step
(exported from that document at the saved start pose), jig_with_topend.FCStd (links to every link of Sean's output/step8/jig_assembly.FCStd and of topend_assembly.FCStd,
one Poses sheet driving both moving groups); ledger TE_ASM_LEDGER (default results/topend/assembly_ledger.json).
Inputs: TE_ASM_PARTS (default parts_cache/topend): <part>.json records and <part>.FCStd (one Body per instance, Label = instance id; Part::Feature for the proxies),
geometry in the top-end frame z_F. Sean: parts_cache/step8/drill_ring.json (ring z min), results/probes/step8_assembly.json (pose dz, his probe of his assembly),
results/step8_assembly_ledger.json (his groups), output/step8/jig_assembly.FCStd (271 links at 8.75.18, cb97201; R-S6-3).

Join (Detail 12.6.6): pure translation. x_jig = x_F, y_jig = y_F, z_jig = z_F + join_dz, join_dz = drill_ring bbox z min - te_join.ring_underside_zF
(1744.39 + 88.0 = 1832.39 against Sean N5 1832.41). The top end rides the drill ring: every top-end link is in the moving group.
Composition rule (LLM-PLM 2.7, as build_parts/step8_assemble.py): Link.Placement = T(0, 0, join_dz + dz) * Source.Placement; each link carries the expression
Placement.Base.z = Poses.dz_moving + (join_dz + source base z). Pose dz from Sean's probe of his assembly (load 125, start 0, capture_end -500, park 130.16, top_stop 135.16),
cross-checked against his ledger and step8col.POSE_DZ + step8lib.park_dz (DN 63 (h) 5.16); any disagreement over 1e-6 stops the run.
jig_with_topend.FCStd: a link to a link with LinkTransform False takes the linked link's target with this link's Placement, so each link here copies the start placement of the
link it points at and, for the moving group, the same Poses expression; one sheet selects the pose for Sean's jig and the top end together. Source files are not edited.
Pre-flight (LLM-PLM 5.2.1): preflight_check() runs before the first new document; an existing topend_assembly.FCStd is compared with its ledger and the part FCStds;
a divergence stops the run unless TE_ASM_REBUILD=1 (logged).
Sentinels: TE_ASM_OK, TE_ASM_MISSING (no top-end records), TE_ASM_DIVERGED, TE_ASM_FAIL."""
import hashlib
import json
import math
import os
import pathlib
import sys
import time
import traceback

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import common  # noqa: E402

ROOT = common.ROOT
PARTS_DIR = pathlib.Path(os.environ.get("TE_ASM_PARTS") or ROOT / "parts_cache" / "topend")
OUT_DIR = pathlib.Path(os.environ.get("TE_ASM_OUT") or ROOT / "output" / "topend")
LEDGER = pathlib.Path(os.environ.get("TE_ASM_LEDGER") or ROOT / "results" / "topend" / "assembly_ledger.json")
FCSTD = OUT_DIR / "topend_assembly.FCStd"
STEP = OUT_DIR / "topend_assembly.step"
JIG = OUT_DIR / "jig_with_topend.FCStd"
SEAN_ASM = ROOT / "output" / "step8" / "jig_assembly.FCStd"
SEAN_PROBE = ROOT / "results" / "probes" / "step8_assembly.json"
SEAN_LEDGER = ROOT / "results" / "step8_assembly_ledger.json"
SEAN_RING = ROOT / "parts_cache" / "step8" / "drill_ring.json"
POSES = ("load", "start", "capture_end", "park", "top_stop")
START = POSES.index("start")
SHEET = "Poses"
PROXIES = ("te_motor_envelope", "te_fastener_heads")
SEAN_N5 = 1832.41                 # Sean's N5 join height (DECLARED, Detail 12.6.6)
TOL_MM, TOL_DEG, TOL_VOL, TOL_BBOX = 0.01, 0.01, 1e-5, 0.01
REBUILD = os.environ.get("TE_ASM_REBUILD") == "1"
SENTINEL = "TE_ASM_OK"


class AssemblyStop(RuntimeError):
    def __init__(self, report):
        super().__init__(report)
        self.report = report


# ------------------------------------------------------------------ numbers (pure python)
def join_numbers(p, ring=None):
    """join_dz = drill_ring bbox z min - te_join.ring_underside_zF, with its inputs."""
    ring = ring or json.loads(SEAN_RING.read_text(encoding="utf-8"))
    zmin = ring["instances"][0]["bbox"][2]
    under = common.get(p, "te_join.ring_underside_zF")
    dz = zmin - under
    return {"ring_zmin": zmin, "ring_underside_zF": under, "join_dz": dz, "formula": "z_jig = z_F + drill_ring z min - te_join.ring_underside_zF",
            "sean_N5": SEAN_N5, "vs_sean_N5": round(dz - SEAN_N5, 6)}


def pose_table(p):
    """{pose: dz} from Sean's probe of his assembly, cross-checked against his ledger and step8col + park_dz. Raises on a disagreement over 1e-6."""
    import step8col as C
    import step8lib as L
    probe = json.loads(SEAN_PROBE.read_text(encoding="utf-8"))
    got = {n: float(probe["poses"][n]["dz_cell"]) for n in POSES}
    pdz = L.park_dz(p)
    calc = {n: C.POSE_DZ[n] + (pdz if n in ("park", "top_stop") else 0.0) for n in POSES}
    led = json.loads(SEAN_LEDGER.read_text(encoding="utf-8"))["poses"] if SEAN_LEDGER.is_file() else calc
    bad = [f"{n}: probe {got[n]} ledger {led[n]} params {calc[n]}" for n in POSES if abs(got[n] - led[n]) > 1e-6 or abs(got[n] - calc[n]) > 1e-6]
    if bad:
        raise RuntimeError("pose dz disagree: " + "; ".join(bad))
    return got, pdz


def read_records(parts_dir=None):
    d = pathlib.Path(parts_dir or PARTS_DIR)
    # part records only: *.build_log.json (PartBuild stage lists) share the folder; same filter as tests/test_topend.py records()
    return [(jp.stem, json.loads(jp.read_text(encoding="utf-8"))) for jp in sorted(d.glob("*.json")) if "." not in jp.stem] if d.is_dir() else []


def ledger_sha(led):
    body = json.dumps({"poses": led["poses"], "join": led["join"]["join_dz"], "instances": led["instances"]}, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(body.encode("utf-8")).hexdigest()


def shift_z(rows, dz):
    out = [list(r) for r in rows]
    out[2][3] = round(out[2][3] + dz, 9)
    return out


def pos_mm(a, b):
    return max(abs(a[i][3] - b[i][3]) for i in range(3))


def rot_deg(a, b):
    r = [[sum(a[i][k] * b[j][k] for k in range(3)) for j in range(3)] for i in range(3)]
    return math.degrees(math.acos(max(-1.0, min(1.0, (r[0][0] + r[1][1] + r[2][2] - 1.0) / 2.0))))


# ------------------------------------------------------------------ FreeCAD side
def matrix_rows(pl):
    a = pl.Matrix.A
    return [[round(a[4 * i + j], 9) for j in range(4)] for i in range(4)]


def source_object(doc, iid):
    for o in doc.Objects:
        if o.Label == iid and o.TypeId in ("PartDesign::Body", "Part::Feature") and (o.TypeId == "PartDesign::Body" or not o.getParentGeoFeatureGroup()):
            return o
    return None


def source_state(o):
    sh = o.Shape
    bb = sh.optimalBoundingBox(False, False)
    return {"type": o.TypeId, "volume": round(sh.Volume, 6), "extent": [round(bb.XLength, 6), round(bb.YLength, 6), round(bb.ZLength, 6)], "placement": matrix_rows(o.Placement)}


def open_sources(records):
    import FreeCAD as App
    docs, missing = {}, []
    for part, _ in records:
        fp = PARTS_DIR / f"{part}.FCStd"
        if fp.is_file():
            docs[part] = App.openDocument(str(fp))
        else:
            missing.append(part)
    return docs, missing


def build_ledger(records, docs, missing, p):
    poses, pdz = pose_table(p)
    jn = join_numbers(p)
    rows, miss_ids, errs, zsrc = [], [], [], []
    for part, rec in records:
        for r in rec.get("instances", []):
            if part in missing:
                miss_ids.append(r["id"])
                continue
            o = source_object(docs[part], r["id"])
            if o is None:
                errs.append(f"part {part}: no Body or Part::Feature with Label {r['id']!r} in {part}.FCStd")
                continue
            st = source_state(o)
            if abs(st["placement"][2][3]) > 1e-9:
                zsrc.append(r["id"])
            bb = r.get("bbox")
            rows.append({"id": r["id"], "part": part, "group": "moving", "proxy": part in PROXIES, "rotates": bool(rec.get("rotates")), "source_type": st["type"],
                         "json_bbox": bb, "json_bbox_min": bb[:3] if bb else None,
                         "world_bbox_min_start": [bb[0], bb[1], bb[2] + jn["join_dz"]] if bb else None,
                         "source_placement": st["placement"], "link_placement_start": shift_z(st["placement"], jn["join_dz"]),
                         "source_volume": st["volume"], "source_extent": st["extent"]})
    led = {"sentinel": "TE_ASM_LEDGER_OK", "generated_by": "build_parts/te_assemble.py", "parts_dir": str(PARTS_DIR).replace("\\", "/"),
           "pose_order": list(POSES), "poses": poses, "park_dz": pdz, "pose_source": str(SEAN_PROBE.relative_to(ROOT)).replace("\\", "/"), "join": jn,
           "rule": "Link.Placement = T(0,0,join_dz + dz) * Source.Placement; every top-end link is moving: Placement.Base.z = Poses.dz_moving + join_dz + source base z",
           "source_base_z_nonzero": zsrc, "partial": bool(missing), "missing_designs": sorted(missing), "missing_instances": miss_ids, "instances": rows}
    led["sha256"] = ledger_sha(led)
    return led, errs


def preflight_check(new_led, fcstd=None, ledger_path=None):
    """LLM-PLM 5.2.1. Existing assembly: ledger sha in the document Comment, link count, link placements at start, part FCStd volume / extents / placement as recorded.
    Returns {status, divergences, added}; raises AssemblyStop on a divergence."""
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
        links = {o.Label: o for o in doc.Objects if o.TypeId == "App::Link"}
        old = json.loads(ledger_path.read_text(encoding="utf-8")) if ledger_path.is_file() else None
        if old is None:
            div.append(f"ledger file {ledger_path} missing")
        else:
            if old.get("sha256") != ledger_sha(old):
                div.append("ledger file edited after it was written")
            if f"ledger_sha256={old.get('sha256')}" not in (doc.Comment or ""):
                div.append("assembly built from another ledger")
            rows = {r["id"]: r for r in old["instances"]}
            if len(links) != len(rows):
                div.append(f"link count {len(links)} vs ledger {len(rows)}")
            sh = doc.getObject(SHEET)
            if sh is not None:
                sh.set("B1", str(START))
                doc.recompute()
            for iid, row in rows.items():
                lk = links.get(iid)
                if lk is None:
                    div.append(f"instance {iid}: link missing")
                    continue
                got = matrix_rows(lk.Placement)
                if pos_mm(got, row["link_placement_start"]) > TOL_MM or rot_deg(got, row["link_placement_start"]) > TOL_DEG:
                    div.append(f"instance {iid}: link placement off the ledger")
            new_rows = {r["id"]: r for r in new_led["instances"]}
            for iid, row in rows.items():
                nr = new_rows.get(iid)
                if nr is None:
                    div.append(f"instance {iid} ({row['part']}): in the assembly, absent from the part records now")
                    continue
                if abs(nr["source_volume"] - row["source_volume"]) > TOL_VOL * max(1.0, abs(row["source_volume"])):
                    div.append(f"instance {iid}: part volume {nr['source_volume']:.3f} vs ledger {row['source_volume']:.3f}")
                if any(abs(a - b) > TOL_BBOX for a, b in zip(nr["source_extent"], row["source_extent"])):
                    div.append(f"instance {iid}: part bbox extents {nr['source_extent']} vs ledger {row['source_extent']}")
                if pos_mm(nr["source_placement"], row["source_placement"]) > TOL_MM or rot_deg(nr["source_placement"], row["source_placement"]) > TOL_DEG:
                    div.append(f"instance {iid}: part Body placement moved")
            if abs(old["join"]["join_dz"] - new_led["join"]["join_dz"]) > TOL_MM:
                div.append(f"join_dz {old['join']['join_dz']} vs now {new_led['join']['join_dz']} (Sean's drill ring moved)")
            rep["added"] = [iid for iid in new_rows if iid not in rows]
    finally:
        App.closeDocument(doc.Name)
    rep["status"] = "diverged" if div else "match"
    if div:
        raise AssemblyStop(rep)
    return rep


def add_sheet(doc, poses):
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
        sh.set(f"B{4 + i}", "=" + repr(float(poses[n])))
        sh.setAlias(f"B{4 + i}", "dz_" + n)
    return sh


def new_doc(name, path):
    import FreeCAD as App
    tmp = path.with_name(path.stem + ".building.FCStd")
    if tmp.exists():
        tmp.unlink()
    doc = App.newDocument(name)
    doc.saveAs(str(tmp))
    return doc, tmp


def save_final(doc, tmp, path):
    if path.exists():
        path.unlink()
    doc.saveAs(str(path))
    if tmp.exists():
        tmp.unlink()


def build_topend(led, docs):
    import FreeCAD as App
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    doc, tmp = new_doc("topend_assembly", FCSTD)
    add_sheet(doc, led["poses"])
    doc.recompute()
    for row in led["instances"]:
        src = source_object(docs[row["part"]], row["id"])
        lk = doc.addObject("App::Link", row["id"])
        lk.Label = row["id"]
        lk.LinkTransform = False
        lk.LinkedObject = src
        lk.Placement = App.Placement(App.Matrix(*[v for r in row["link_placement_start"] for v in r]))
        lk.setExpression("Placement.Base.z", f"{SHEET}.dz_moving + {row['link_placement_start'][2][3]!r}")
    doc.Comment = f"topend_assembly ledger_sha256={led['sha256']}"
    doc.recompute()
    bad = [o.Name for o in doc.Objects if "Invalid" in o.State or "Error" in o.State]
    if bad:
        raise RuntimeError(f"links invalid after recompute: {bad[:10]}")
    save_final(doc, tmp, FCSTD)
    return doc


def export_step(doc):
    import Import
    links = [o for o in doc.Objects if o.TypeId == "App::Link"]
    if STEP.exists():
        STEP.unlink()
    Import.export(links, str(STEP))
    if not STEP.is_file() or STEP.stat().st_mtime < FCSTD.stat().st_mtime:
        raise RuntimeError(f"STEP {STEP} missing or older than {FCSTD}")
    return len(links)


def build_jig(led, te_doc):
    """jig_with_topend.FCStd: links to Sean's links (his groups from his ledger) and to the top-end links, one Poses sheet."""
    import FreeCAD as App
    sdoc = App.openDocument(str(SEAN_ASM))
    sgroup = {r["id"]: r["group"] for r in json.loads(SEAN_LEDGER.read_text(encoding="utf-8"))["instances"]}
    ssh = sdoc.getObject(SHEET)
    if ssh is not None:
        ssh.set("B1", str(START))
        sdoc.recompute()
    doc, tmp = new_doc("jig_with_topend", JIG)
    add_sheet(doc, led["poses"])
    doc.recompute()
    n = {"sean": 0, "topend": 0}
    for src_doc, tag, moving_of in ((sdoc, "sean", lambda o: sgroup.get(o.Label) == "moving"), (te_doc, "topend", lambda o: True)):
        for o in [x for x in src_doc.Objects if x.TypeId == "App::Link"]:
            lk = doc.addObject("App::Link", o.Name)
            lk.Label = o.Label
            lk.LinkTransform = False
            lk.LinkedObject = o
            pl = App.Placement(o.Placement)
            lk.Placement = pl
            if moving_of(o):
                lk.setExpression("Placement.Base.z", f"{SHEET}.dz_moving + {round(pl.Base.z, 9)!r}")
            n[tag] += 1
    doc.Comment = f"jig_with_topend: Sean {SEAN_ASM.name} ({n['sean']} links) + topend_assembly ({n['topend']} links), ledger_sha256={led['sha256']}"
    doc.recompute()
    bad = [o.Name for o in doc.Objects if "Invalid" in o.State or "Error" in o.State]
    if bad:
        raise RuntimeError(f"jig_with_topend links invalid after recompute: {bad[:10]}")
    save_final(doc, tmp, JIG)
    return doc, n


def check_jig(doc, led):
    """Per pose: every top-end link base z = join_dz + source z + dz; the drill ring z min = record z min + dz; ring underside to the z_F -88 plane 0."""
    import Part
    sh = doc.getObject(SHEET)
    rows = {r["id"]: r for r in led["instances"]}
    jn = led["join"]
    out = {}
    for i, n in enumerate(POSES):
        sh.set("B1", str(i))
        doc.recompute()
        dz = led["poses"][n]
        ring = next((o for o in doc.Objects if o.TypeId == "App::Link" and o.Label == "drill_ring"), None)
        rz = Part.getShape(ring).BoundBox.ZMin if ring else None
        worst = 0.0
        for o in doc.Objects:
            r = rows.get(o.Label)
            if o.TypeId == "App::Link" and r:
                worst = max(worst, abs(o.Placement.Base.z - (r["link_placement_start"][2][3] + dz)))
        out[n] = {"dz": dz, "ring_zmin": rz, "ring_zmin_expected": jn["ring_zmin"] + dz, "zF_underside_plane_jig": jn["join_dz"] + jn["ring_underside_zF"] + dz,
                  "underside_mismatch": None if rz is None else round(rz - (jn["join_dz"] + jn["ring_underside_zF"] + dz), 6), "te_link_z_worst": round(worst, 9)}
    sh.set("B1", str(START))
    doc.recompute()
    return out


def main():
    t0 = time.time()
    p = common.load_params()
    records = read_records()
    if not records:
        print(f"TE_ASM_MISSING no top-end records in {PARTS_DIR}", flush=True)
        print("TE_ASM_FAIL", flush=True)
        return
    import FreeCAD as App  # noqa: F401
    docs, missing = open_sources(records)
    led, errs = build_ledger(records, docs, missing, p)
    if errs:
        raise RuntimeError("; ".join(errs))
    try:
        rep = preflight_check(led)
    except AssemblyStop as e:
        rep = e.report
        print("PREFLIGHT DIVERGENCE:", *("  - " + d for d in rep["divergences"]), sep="\n", flush=True)
        if not REBUILD:
            print(f"TE_ASM_DIVERGED {FCSTD} not written; TE_ASM_REBUILD=1 authorizes the overwrite (logged)", flush=True)
            print("TE_ASM_FAIL", flush=True)
            return
        print(f"PREFLIGHT: TE_ASM_REBUILD=1 overwrites {FCSTD} ({len(rep['divergences'])} divergences above)", flush=True)
    print(f"PREFLIGHT {FCSTD.name}: {rep['status']}", flush=True)
    te_doc = build_topend(led, docs)
    n_step = export_step(te_doc)
    jdoc, n = build_jig(led, te_doc)
    led["jig_check"] = check_jig(jdoc, led)
    led["jig_with_topend"] = {"path": str(JIG), "sean_links": n["sean"], "topend_links": n["topend"], "sean_assembly": str(SEAN_ASM)}
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    LEDGER.write_text(json.dumps(led, indent=1), encoding="utf-8")
    jn = led["join"]
    worst = max(abs(v["underside_mismatch"] or 0.0) for v in led["jig_check"].values())
    print(f"{SENTINEL} {len(led['instances'])} links ({len(missing)} designs missing), join_dz {jn['join_dz']:.3f} (Sean N5 {SEAN_N5}, {jn['vs_sean_N5']:+.3f}), "
          f"step {n_step} links, jig_with_topend {n['sean']} + {n['topend']} links, ring underside vs z_F {jn['ring_underside_zF']} plane worst {worst:.6f} over 5 poses, "
          f"{time.time() - t0:.1f} s", flush=True)


def run():
    try:
        main()
    except BaseException:
        traceback.print_exc()
        print("TE_ASM_FAIL", flush=True)


if "FreeCAD" in sys.modules and os.environ.get("TE_ASM_NO_MAIN") != "1":
    run()
