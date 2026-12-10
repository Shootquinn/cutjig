"""te_ring_out: PETG 100T helical ring (hand R), output ring, z_F -88.30 to -72.30, ring pins at z_F -80.30 (Step 12.6.4 lane C3). Solid disc D220 over the band, minus the
full-outline cutter (one PartDesign::Boolean cut), 3 radial blind D4 ring-pin holes with flat floors at r 106 (theta 90 / 210 / 330).
Builder: build_parts/pd_te_planet_out.py (lane C3 library, loaded as "c3lib"; ring_build, ring_make) on te_geo_psru.py.
Run: freecadcmd build_parts/pd_te_ring_out.py from the repo root. Sentinels STEP8_PD_OK, TE_C3_RECORD_OK."""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
_spec = importlib.util.spec_from_file_location("c3lib", os.path.join(HERE, "pd_te_planet_out.py"))
L = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(L)
pd, common = L.pd, L.common


def new_doc(ctx):
    import FreeCAD as App
    ctx["pb"].doc = App.newDocument(ctx["pb"].part)
    return ctx["pb"].doc


def main():
    ctx = L.ring_build("out")
    if ctx["pb"].path.is_file() and not pd.REBUILD:
        for iid, ref in ctx["refs"].items():
            common.preflight_check(ctx["pb"].path, expected_features=ctx["feats"][iid], body=iid, expected_shape=ref, params_lookup=pd.params_now)
    new_doc(ctx)
    L.ring_make(ctx)


if __name__ in ("pd_te_ring_out", "__main__"):
    pd.run(main)
