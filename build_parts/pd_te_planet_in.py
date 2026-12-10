"""te_planet_in: 5 x PETG 20T input planets (Step 12.6.4 lane C3): teeth z_F -56.20 to -40.20 (hand R), hub r 15.52 above to -27.20 (PG), bore D16 on
the D16 input pin. One Body per planet (Body.Placement = translation to the planet centre r 80 at 90 / 162 / 234 / 306 / 18 deg).
Builder: build_parts/pd_te_planet_out.py (lane C3 library, loaded as "c3lib"; planet_build, planet_make) on te_geo_psru.py.
Run: freecadcmd build_parts/pd_te_planet_in.py from the repo root. Sentinels STEP8_PD_OK, TE_C3_RECORD_OK."""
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
    ctx = L.planet_build("in", "pd_te_planet_in.py")
    if ctx["pb"].path.is_file() and not pd.REBUILD:
        for iid, ref in ctx["refs"].items():
            common.preflight_check(ctx["pb"].path, expected_features=ctx["feats"][iid], body=iid, expected_shape=ref, params_lookup=pd.params_now)
    new_doc(ctx)
    L.planet_make(ctx)


if __name__ in ("pd_te_planet_in", "__main__"):
    pd.run(main)
