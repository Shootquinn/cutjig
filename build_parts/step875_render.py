"""Step 8.75 pose renders (docs/renders/step8.75/). Run under freecadcmd:
    STEP875_FCSTD=<copy of jig_assembly.FCStd> STEP875_OUT=<png folder> freecadcmd build_parts/step875_render.py
Opens a COPY of output/step8/jig_assembly.FCStd (the part FCStd files sit at ../../parts_cache/step8 relative to the copy), selects each of the five poses through the
Poses sheet (B1), tessellates every App::Link, colours by part group, and rasterises a three-quarter orthographic view of the whole machine with matplotlib Agg
(FreeCAD headless has no GUI view). One PNG per pose, same framing for all five. Prints the drill-ring underside z per pose and the ledger value (start z + pose dz).
Sentinel STEP875_RENDER_OK."""
import json
import math
import os
import pathlib
import sys
import time

ROOT = pathlib.Path(os.environ.get("STEP875_ROOT") or os.getcwd())
FCSTD = pathlib.Path(os.environ["STEP875_FCSTD"])
OUT = pathlib.Path(os.environ["STEP875_OUT"])
LEDGER = ROOT / "results" / "step8_assembly_ledger.json"
POSES = ("load", "start", "capture_end", "park", "top_stop")
GROUPS = {   # group name: (colour, parts)
    "frame (T-frame, columns, ties, towers, stand)": ("#8D99A6", ("t_crossbar", "t_stem", "t_joint", "foot_saddle", "stand_receiver", "column", "tie_segment", "tower")),
    "rails, jack screws, lift motors": ("#2E4A6B", ("rail", "jackscrew", "liftmotor", "roller_carrier")),
    "drill ring, stabilizer, brackets, links (ride the lift)": ("#2E9BD6", ("drill_ring", "stabilizer_ring", "top_bracket", "bottom_bracket", "link_pipe", "link_socket")),
    "descent arms, posts, pads, cleats, top guides": ("#D9453A", ("descent_arm", "descent_post", "descent_pad", "cleat_block", "top_guide")),
    "anchor blocks and load cell": ("#8E44AD", ("anchor_block", "loadcell_box", "loadcell_carrier", "loadcell_seat")),
    "collets, holder, washer, wing nut (loose)": ("#E5A524", ("collet", "holder", "washer", "wingnut")),
    "fastener heads": ("#1C1C1C", ("fastener_heads", "fastener_heads_mov")),
    "motor keep-out volumes": ("#F5B7B1", ("motor_keepout",)),
}
PART_GROUP = {p: (g, c) for g, (c, ps) in GROUPS.items() for p in ps}
AZ, EL = math.radians(35.0), math.radians(27.0)       # three-quarter: viewer at +x, -y, above
TOW = (math.cos(EL) * math.sin(AZ), -math.cos(EL) * math.cos(AZ), math.sin(EL))
RIGHT = (math.cos(AZ), math.sin(AZ), 0.0)
UP = (TOW[1] * RIGHT[2] - TOW[2] * RIGHT[1], TOW[2] * RIGHT[0] - TOW[0] * RIGHT[2], TOW[0] * RIGHT[1] - TOW[1] * RIGHT[0])


def main():
    import numpy as np
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.collections import PolyCollection
    from matplotlib.patches import Patch
    import FreeCAD as App
    import Part
    t0 = time.time()
    OUT.mkdir(parents=True, exist_ok=True)
    led = json.loads(LEDGER.read_text(encoding="utf-8"))
    part_of = {r["id"]: r["part"] for r in led["instances"]}
    moving = {r["id"] for r in led["instances"] if r["group"] == "moving"}
    doc = App.openDocument(str(FCSTD))
    sheet = doc.getObject("Poses")
    links = [o for o in doc.Objects if o.TypeId == "App::Link"]
    defl = float(os.environ.get("STEP875_DEFL", "2.0"))

    def mesh(o):
        v, f = Part.getShape(o).tessellate(defl)
        return (np.array([[p.x, p.y, p.z] for p in v]), np.array(f, dtype=int)) if f else (np.zeros((0, 3)), np.zeros((0, 3), dtype=int))
    fixed = {o.Name: mesh(o) for o in links if o.Name not in moving}
    per, ring_z = {}, {}
    for i, pose in enumerate(POSES):
        sheet.set("B1", str(i))
        doc.recompute()
        per[pose] = {o.Name: (mesh(o) if o.Name in moving else fixed[o.Name]) for o in links}
        ring_z[pose] = Part.getShape(doc.getObject("drill_ring")).BoundBox.ZMin
    z_start = ring_z["start"]
    print("RING_UNDERSIDE_Z (mm)  pose, assembly z, ledger start z + dz, diff")
    for pose in POSES:
        exp = z_start + led["poses"][pose]
        print(f"  {pose:12s} {ring_z[pose]:10.3f} {exp:10.3f} {ring_z[pose] - exp:+.3f}")
    M = np.array([RIGHT, UP, TOW])
    allv = np.vstack([v for pm in per.values() for v, _ in pm.values() if len(v)])
    w = allv @ M.T
    lo, hi = w.min(axis=0), w.max(axis=0)
    pad = 0.03 * (hi - lo).max()
    span = (hi - lo) + 2 * pad
    light = np.array([0.35, -0.45, 0.82])
    light = light / np.linalg.norm(light)
    for pose in POSES:
        polys, cols, depth = [], [], []
        for name, (v, f) in per[pose].items():
            if not len(f):
                continue
            grp, col = PART_GROUP[part_of[name]]
            base = np.array(matplotlib.colors.to_rgb(col))
            tri = v[f]
            nrm = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
            ln = np.linalg.norm(nrm, axis=1)
            ln[ln == 0] = 1.0
            nrm = nrm / ln[:, None]
            # two-sided Lambert with the light fixed relative to the view
            lam = np.abs(nrm @ (M.T @ light))
            shade = 0.40 + 0.60 * lam
            wt = tri @ M.T
            polys.extend(wt[:, :, :2])
            cols.extend(np.clip(base[None, :] * shade[:, None], 0, 1))
            depth.extend(wt[:, :, 2].mean(axis=1))
        order = np.argsort(depth)
        scale = 11.0 / span[1]
        fig = plt.figure(figsize=(max(span[0] * scale, 7.5), 11.0), dpi=100)
        ax = fig.add_axes([0.01, 0.01, 0.98, 0.93])
        ax.add_collection(PolyCollection([polys[k] for k in order], facecolors=[cols[k] for k in order], edgecolors="none", linewidths=0, antialiaseds=False))
        ax.set_xlim(lo[0] - pad, hi[0] + pad)
        ax.set_ylim(lo[1] - pad, hi[1] + pad)
        ax.set_aspect("equal")
        ax.axis("off")
        used = [g for g in GROUPS if any(PART_GROUP[part_of[n]][0] == g for n in per[pose])]
        ax.legend(handles=[Patch(color=GROUPS[g][0], label=g) for g in used], loc="lower left", fontsize=8, frameon=True, framealpha=0.9)
        fig.suptitle(f"Step 8.75 jig assembly, pose {pose} (ring dz {led['poses'][pose]:+.2f} mm, drill-ring underside z {ring_z[pose]:.2f} mm)\n{len(links)} links; "
                     f"three-quarter view from +x, -y, above; orthographic, z up", fontsize=9, y=0.985)
        fig.savefig(str(OUT / f"pose_{pose}.png"))
        plt.close(fig)
    print(f"STEP875_RENDER_OK 5 PNG in {OUT}, {len(links)} links, deflection {defl} mm, {time.time() - t0:.1f} s", flush=True)


try:
    main()
except BaseException:
    import traceback
    traceback.print_exc()
    print("STEP875_RENDER_FAIL", flush=True)
