"""te_ring_out: PETG 100T helical ring (hand R), output ring, z_F -88.30 to -72.30, ring pins at z_F -80.30 (Step 12.6.4 lane C3). Solid disc D220 over the band, minus the
full-outline cutter (one PartDesign::Boolean cut), 3 radial blind D4 ring-pin holes with flat floors at r 106 (theta 90 / 210 / 330);
12.6.5: flat print roof on each ring-pin hole (+z_F side, lane C1 form), Additive on the existing FCStd (c3lib ring_additive); B6 (R-B6-2): the roof
ends te_psru.ring_roof_od_margin inside the OD (corner radius R - margin), made again on the B3 FCStd by replacing the roof feature.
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
    part = "te_ring_out"
    path = pd.PART_DIR / f"{part}.FCStd"

    def check(want):
        common.preflight_check(path, expected_features=want, body=part, params_lookup=pd.params_now)
    state = L.production_state(part, [part], L.RING_FEATS_OLD, L.RING_FEATS, check)
    print(f"C3 {part}: FCStd state {state}", flush=True)
    if state == "production":
        rev = L.revision_of(part, [part])
        if all(v == L.REVISION for v in rev.values()):
            print(f"{pd.SENTINEL} {part} production features at {L.REVISION}, nothing to do", flush=True)
            return
        print(f"C3 {part}: revision {rev} -> {L.REVISION}: ring-pin roof made again inside the OD (R-B6-2)", flush=True)
        L.ring_additive("out", replace="ring pin hole roof")
        return
    if state == "exploratory":
        L.ring_additive("out")
        return
    ctx = L.ring_build("out")
    new_doc(ctx)
    L.ring_make(ctx)


if __name__ in ("pd_te_ring_out", "__main__"):
    pd.run(main)
