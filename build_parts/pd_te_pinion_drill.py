"""te_pinion_drill: 3 x CF-PC 16T drill pinions at te_pinion.azimuths_drill, Ø12 bore, Ø3 cross-pin hole along w2 (psi 90). Step 12.6.4 lane C2.
Builder and geometry: build_parts/pd_te_drill_flange.py (C2 bevel library, loaded as "c2lib"; prepare_pinion, make_pinion) on te_geo_bevel.py.
Run: freecadcmd build_parts/pd_te_pinion_drill.py from the repo root. Sentinels STEP8_PD_OK, TE_C2_RECORD_OK."""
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
    ctx = L.prepare_pinion("drill")
    pb = ctx["pb"]
    done = False
    if pb.path.is_file() and not pd.REBUILD:
        try:                       # production tree already saved? feature names only (no booleans), then the full check below
            for iid in ctx["feats_prod"]:
                common.preflight_check(pb.path, expected_features=ctx["feats_prod"][iid], body=iid)
            done = True
        except common.PreflightDivergence:
            done = False
        feats, refs = (ctx["feats_prod"], ctx["refs_prod"]) if done else (ctx["feats"], ctx["refs"])
        for iid, ref in refs.items():
            common.preflight_check(pb.path, expected_features=feats[iid], body=iid, expected_shape=ref, params_lookup=pd.params_now)
        if done:
            print(f"PREFLIGHT {pb.part}: production FCStd matches params, nothing to build", flush=True)
            return
        ctx["additive"] = True     # 12.6.4 FCStd matches its params: additive edit (LLM-PLM 5.2.1), no rebuild of the teeth
        L.open_doc(ctx)
    else:
        new_doc(ctx)
    L.make_pinion(ctx)


pd.run(main)
