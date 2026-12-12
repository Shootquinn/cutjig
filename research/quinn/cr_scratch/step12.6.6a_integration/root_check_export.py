"""12.6.6a integration steps 4 and 5. Run under freecadcmd from the repo root.
Opens the root jig_with_topend.FCStd, counts links whose target resolves (Sean's jig_assembly links and topend_assembly links), and with
ROOT_EXPORT=1 exports root jig_with_topend.step at the saved start pose (Import.export of every link). Read-only on the FCStd.
Sentinels: ROOT_LINKS_OK <n> / ROOT_LINKS_FAIL; ROOT_STEP_OK <MB> / ROOT_STEP_FAIL."""
import os
import time
import traceback

import FreeCAD as App

ROOT = os.getcwd().replace("\\", "/") + "/"
t0 = time.time()
try:
    doc = App.openDocument(ROOT + "jig_with_topend.FCStd")
    links = [o for o in doc.Objects if o.TypeId == "App::Link"]
    ok, bad, files = 0, [], {}
    for o in links:
        lo = o.getLinkedObject(True)
        good = lo is not None and lo is not o and not o.Shape.isNull()
        if good:
            ok += 1
            fn = o.LinkedObject.Document.FileName.replace("\\", "/")
            files[fn] = files.get(fn, 0) + 1
        else:
            bad.append(o.Name)
    for fn, n in sorted(files.items()):
        print(f"ROOT_LINK_FILE {n} {fn}", flush=True)
    sheet = doc.getObject("Poses")
    print(f"ROOT_POSES dz_moving {sheet.get('dz_moving') if sheet else None}", flush=True)
    print(("ROOT_LINKS_OK" if not bad else "ROOT_LINKS_FAIL") + f" {ok} of {len(links)} resolve; unresolved {bad[:10]} ({time.time() - t0:.1f} s)", flush=True)
    if os.environ.get("ROOT_EXPORT") == "1" and not bad:
        import Import
        out = ROOT + "jig_with_topend.step"
        tmp = out + ".tmp.step"
        Import.export(links, tmp)
        os.replace(tmp, out)
        print(f"ROOT_STEP_OK {os.path.getsize(out) / 1e6:.1f} MB {len(links)} links ({time.time() - t0:.1f} s)", flush=True)
except Exception:
    traceback.print_exc()
    print("ROOT_STEP_FAIL", flush=True)
os._exit(0)
