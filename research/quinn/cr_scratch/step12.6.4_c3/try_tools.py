"""Lane C3 scratch: build each member's tooth tool alone, report validity, volume, faces, time. freecadcmd from the repo root."""
import importlib.util, os, sys, time, json
ROOT = os.getcwd()
sys.path.insert(0, os.path.join(ROOT, "build_parts"))
spec = importlib.util.spec_from_file_location("c3lib", os.path.join(ROOT, "build_parts", "pd_te_planet_out.py"))
L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)
import Part
p = L.params(); ps = L.geo(p); f = L.g(p, "te_psru.root_fillet")
which = os.environ.get("C3_WHICH", "out planet 40 (a)").split(";")
for lbl in which:
    m = ps["members"][lbl]
    t0 = time.time()
    try:
        if m["role"] == "ring":
            s, info = L.helix_loft(m, f)
        else:
            s, info = L.tooth_set(L.local_member(m), f)
        print("C3TRY", lbl, "valid", s.isValid(), "vol", round(s.Volume, 3), "solids", len(s.Solids), "faces", len(s.Faces), info, round(time.time() - t0, 1), "s", flush=True)
    except Exception as e:
        import traceback; traceback.print_exc()
        print("C3TRY_FAIL", lbl, e, flush=True)
print("C3TRY_DONE", flush=True)
