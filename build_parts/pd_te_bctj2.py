"""te_bctj2: Quinn's BCTJ2 iris assembly at the down end of the drill tubes, root "BCTJ2_assembly for Cutjig.step", imported whole and FROZEN (Quinn 2026-12-13:
in scope, no changes). One Part::Feature compound of the 103 solids as exported; nothing in it is edited, filleted or re-cut.
Placement (z_F, top-end frame): the STEP's axis is its z axis with +z toward the tip, so it is turned 180 deg about x and its tip-side face (STEP z max) is set on
the outer barrel down end te_barrel.tip_z. Every BCTJ2 solid sits inside the outer barrel bore (r <= 73.025 = outer barrel ID). The inner barrel down end abuts
the shoulder of the BCTJ2 spigot (STEP z 93.03, spigot r 66.45 inside the inner barrel bore r 66.675): te_barrel.in.z[0] follows (te_barrel.bctj2).
Run: freecadcmd build_parts/pd_te_bctj2.py from the repo root (STEP8_PD_REBUILD=1). Sentinels STEP8_PD_OK, TE_B2_RECORD_OK, BCTJ2_OK."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_b2_common as B  # noqa: E402

pd = B.pd
PART = "te_bctj2"
SRC = "BCTJ2_assembly for Cutjig.step"


def main():
    import FreeCAD as App
    import Import
    import Part
    p = B.params()
    k = B.g(p, "te_barrel.bctj2")
    root = os.path.dirname(HERE)
    s = Part.read(os.path.join(root, SRC))
    zmax = max(so.optimalBoundingBox(True, False).ZMax for so in s.Solids)
    tip = B.g(p, "te_barrel.tip_z")
    c = Part.makeCompound([so.copy() for so in s.Solids])
    c.rotate(App.Vector(), App.Vector(1, 0, 0), 180.0)          # (x, y, z) -> (x, -y, -z)
    c.translate(App.Vector(0, 0, tip + zmax))                     # STEP z max -> tip_z
    print(f"BCTJ2 solids {len(s.Solids)} step zmax {zmax:.3f} -> z_F {tip:.3f}; spigot shoulder z_F {tip + zmax - k['spigot_shoulder_step_z']:.3f}", flush=True)
    with B.dup_labels():
        pd.proxy_part(PART, [(PART, c)], f"root {SRC} (Quinn), imported whole, frozen")
    B.write_record(PART, {"ids": [PART], "module": "build_parts/pd_te_bctj2.py", "make": "bought", "material": "aluminium", "mass_material": "aluminium",
                          "rotates": True, "features": [f"Quinn's BCTJ2 iris assembly, {len(s.Solids)} solids as exported from root {SRC}; frozen reference geometry",
                                                        "inside the outer barrel bore at the down end; tip-side face on te_barrel.tip_z; inner barrel end on the spigot shoulder"],
                          "note": "frozen: Quinn's own design, not edited by this project; mass_kg uses aluminium density over the compound volume (indicative only)"})
    doc = App.openDocument(str(pd.PART_DIR / f"{PART}.FCStd"))
    try:
        Import.export([o for o in doc.Objects if o.Label == PART], os.path.join(root, "output", "topend", f"{PART}.step"))
    finally:
        App.closeDocument(doc.Name)
    print("BCTJ2_OK", flush=True)


pd.run(main)
