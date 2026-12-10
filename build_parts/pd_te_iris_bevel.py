"""te_iris_bevel: CF-PC iris bevel, 96T teeth up, upper race V groove in the underside, 6 x Ø4 dowel holes on r 120 (LR2 F5). Step 12.6.4 lane C2.
Builder and geometry: build_parts/pd_te_drill_flange.py (C2 bevel library, loaded as "c2lib"; prepare_gear, make_gear) on te_geo_bevel.py.
Run: freecadcmd build_parts/pd_te_iris_bevel.py from the repo root. Sentinels STEP8_PD_OK, TE_C2_RECORD_OK."""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
_spec = importlib.util.spec_from_file_location("c2lib", os.path.join(HERE, "pd_te_drill_flange.py"))
L = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(L)
pd, common = L.pd, L.common


def new_doc(ctx):
    import FreeCAD as App
    ctx["pb"].doc = App.newDocument(ctx["pb"].part)
    return ctx["pb"].doc


def main():
    ctx = L.prepare_gear("iris")
    if ctx["pb"].path.is_file() and not pd.REBUILD:
        for iid, ref in ctx["refs"].items():
            common.preflight_check(ctx["pb"].path, expected_features=ctx["feats"][iid], body=iid, expected_shape=ref, params_lookup=pd.params_now)
    new_doc(ctx)
    L.make_gear(ctx)


pd.run(main)
