"""Step 12.3 sub-step 6b: L5 link end stacks against the built assembly (freecadcmd). Envelopes (ASSUMED catalogue class):
top, lock nut under the ring: cylinder r 7.5 (M8 nyloc across corners), 8 high under the ring underside;
bottom, spherical washer pair + nut + jam nut + 2 pitches under the stabilizer: cylinder r 8.5 (DIN 6319 D17), 21.5 high.
Both at r link.radius, theta link.angle (rod axis = link_* solid axis). Least distance to every other solid of
out/jig3d_<pose>.FCStd (the touched face excluded: ring for the top stack, stabilizer_ring for the bottom stack, and
the link itself); a zero distance with common volume > 0 is listed in overlaps_mm3. Output nut_clear.json; last line of nut_clear.log: SENTINEL nut_clear.py done.
"""
import json
import os
import sys
import traceback

import FreeCAD as App
import Part

V = App.Vector
HERE = "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/step12.3_build"
OUT = "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/sketch3d/out"
try:
    res, log = {}, []
    for pose in ("load", "start", "capture_end", "park", "top_stop"):
        doc = App.openDocument(os.path.join(OUT, f"jig3d_{pose}.FCStd"), True)
        sh = {o.Name: o.Shape for o in doc.Objects if hasattr(o, "Shape") and not o.Shape.isNull()}
        sb = sh["stabilizer_ring"].BoundBox
        STAB_T = sb.ZMax - sb.ZMin   # stabilizer.ring_thickness, from the built solid
        res[pose] = {}
        for lk in [n for n in sh if n.startswith("link_")]:
            b = sh[lk].BoundBox
            cx, cy = b.Center.x, b.Center.y
            stacks = {"top_lock_nut": (Part.makeCylinder(7.5, 8.0, V(cx, cy, b.ZMax - 8.0)), {"ring", lk}),
                      "bottom_stack": (Part.makeCylinder(8.5, 21.5, V(cx, cy, b.ZMin - STAB_T - 21.5)), {"stabilizer_ring", lk})}
            for nm, (env, skip) in stacks.items():
                best, ov = (1e9, None), []
                for i, s in sh.items():
                    if i in skip:
                        continue
                    gb, bb = env.BoundBox, s.BoundBox
                    g = max(gb.XMin - bb.XMax, bb.XMin - gb.XMax, gb.YMin - bb.YMax, bb.YMin - gb.YMax, gb.ZMin - bb.ZMax, bb.ZMin - gb.ZMax)
                    if g > best[0]:
                        continue
                    d = env.distToShape(s)[0]
                    if d < 1e-6:
                        v = env.common(s).Volume
                        if v > 1e-6:
                            ov.append((i, round(v, 1)))
                    if d < best[0]:
                        best = (d, i)
                res[pose][f"{lk}:{nm}"] = {"least": round(best[0], 3), "to": best[1], "overlaps_mm3": ov,
                                           "env_z": [round(env.BoundBox.ZMin, 2), round(env.BoundBox.ZMax, 2)]}
                log.append(f"{pose} {lk} {nm} z {env.BoundBox.ZMin:.2f}..{env.BoundBox.ZMax:.2f} least {best[0]:.3f} to {best[1]} overlaps {ov}")
        App.closeDocument(doc.Name)
    json.dump(res, open(os.path.join(HERE, "nut_clear.json"), "w"), indent=1)
    log.append("SENTINEL nut_clear.py done")
    open(os.path.join(HERE, "nut_clear.log"), "w").write("\n".join(log) + "\n")
except Exception:
    open(os.path.join(HERE, "nut_clear.log"), "w").write(traceback.format_exc() + "SENTINEL nut_clear.py FAIL\n")
    sys.exit(1)
