"""Top-end STEP export (Step 12.6.5 stage B4): parts_cache/topend/<part>.FCStd -> output/topend/<part>.step, one solid per instance,
each a Part::Feature labelled with its instance id (FP-9 looks instances up by label). Pattern step8lib.export_part; the part record json is read,
never written. One part per call (gears one at a time).
Run from the repo root:  TE_EXPORT_PART=<part> freecadcmd build_parts/te_export_step.py
Env: TE_EXPORT_PART (required, one part id), TE_EXPORT_CACHE (default parts_cache/topend), TE_EXPORT_OUT (default output/topend).
freecadcmd exits 0 on a traceback: judge by the sentinel TE_EXPORT_OK <part> or TE_EXPORT_FAIL <part>.
Reload check: the written STEP is read back; every instance id must appear once by label, with one solid, volume within VOL_TOL of the FCStd shape."""
import json
import os
import pathlib
import sys
import traceback

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
ROOT = pathlib.Path(HERE).parent
CACHE = pathlib.Path(os.environ.get("TE_EXPORT_CACHE") or ROOT / "parts_cache" / "topend")
OUT = pathlib.Path(os.environ.get("TE_EXPORT_OUT") or ROOT / "output" / "topend")
VOL_TOL = 1e-4          # relative volume, STEP round trip against the FCStd shape
REC_TOL = 1e-3          # mm3, FCStd shape against the record json volume (write_record rounds to 3 places)


def instance_shape(doc, iid):
    """Top-level object labelled iid: a PartDesign::Body (Shape in z_F, Body.Placement folded in) or a proxy Part::Feature."""
    hits = [o for o in doc.getObjectsByLabel(iid) if o.TypeId in ("PartDesign::Body", "Part::Feature")]
    if len(hits) != 1:
        raise RuntimeError(f"{iid}: {len(hits)} Body/Part::Feature objects with this label in {doc.FileName}")
    sh = hits[0].Shape
    if sh.isNull() or not sh.Solids:
        raise RuntimeError(f"{iid}: null shape or no solid")
    return sh.copy()


def bake(sh):
    """Fold a shape Placement into the geometry (STEP export drops it), as step8lib.export_part."""
    import FreeCAD as App
    if not sh.Placement.isIdentity():
        m = sh.Placement.toMatrix()
        sh = sh.copy()
        sh.Placement = App.Placement()
        sh.transformShape(m, True)
    return sh


def export(part):
    import FreeCAD as App
    import Import
    rec_path, fc_path = CACHE / f"{part}.json", CACHE / f"{part}.FCStd"
    rec = json.loads(rec_path.read_text(encoding="utf-8"))
    ids = [r["id"] for r in rec["instances"]]
    rec_vol = {r["id"]: r["volume_mm3"] for r in rec["instances"]}
    if len(set(ids)) != len(ids):
        raise RuntimeError(f"{part}: duplicate instance ids in {rec_path.name}")
    want_step = f"output/topend/{part}.step"
    if rec.get("step") != want_step:
        raise RuntimeError(f"{part}: record step {rec.get('step')!r}, want {want_step!r}")

    src = App.openDocument(str(fc_path))
    shapes = []
    try:
        for iid in ids:
            sh = bake(instance_shape(src, iid))
            if abs(sh.Volume - rec_vol[iid]) > max(REC_TOL, 1e-6 * rec_vol[iid]):
                raise RuntimeError(f"{iid}: FCStd volume {sh.Volume:.3f} vs record {rec_vol[iid]:.3f} (stale record or FCStd)")
            shapes.append((iid, sh))
    finally:
        App.closeDocument(src.Name)

    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / f"{part}.step"
    doc = App.newDocument("te_step_" + part)
    objs = []
    for iid, sh in shapes:
        o = doc.addObject("Part::Feature", "inst")
        o.Label = iid
        o.Shape = sh
        objs.append(o)
    doc.recompute()
    Import.export(objs, str(out))
    App.closeDocument(doc.Name)

    # reload: labels, one solid each, volume
    chk = App.newDocument("te_step_chk_" + part)
    try:
        Import.insert(str(out), chk.Name)
        got = {}
        for o in chk.Objects:
            if hasattr(o, "Shape") and not o.Shape.isNull() and o.Shape.Solids and o.Label in rec_vol:
                if o.Label in got:
                    raise RuntimeError(f"{o.Label}: label appears twice in the STEP")
                got[o.Label] = o.Shape
        missing = [i for i in ids if i not in got]
        if missing:
            raise RuntimeError(f"{part}: {len(missing)} instance labels missing after reload, first {missing[:5]}")
        bad = []
        for iid, sh in shapes:
            g = got[iid]
            if len(g.Solids) != len(sh.Solids):
                bad.append(f"{iid} solids {len(g.Solids)}")
            elif abs(g.Volume - sh.Volume) > VOL_TOL * sh.Volume:
                bad.append(f"{iid} volume {g.Volume:.3f} vs {sh.Volume:.3f}")
        if bad:
            raise RuntimeError(f"{part}: reload mismatch {bad[:5]}")
    finally:
        App.closeDocument(chk.Name)
    print(f"TE_EXPORT_OK {part} {len(ids)} instances -> {want_step} ({out.stat().st_size} bytes)", flush=True)


def main():
    part = (os.environ.get("TE_EXPORT_PART") or "").strip()
    if not part or "," in part or " " in part:
        raise SystemExit("TE_EXPORT_FAIL set TE_EXPORT_PART to one part id (one part per call)")
    try:
        export(part)
    except Exception:
        traceback.print_exc()
        print(f"TE_EXPORT_FAIL {part}", flush=True)
        sys.stdout.flush()


main()
