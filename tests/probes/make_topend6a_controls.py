"""Shape controls for the -m s6a tests (Step 12.6.6a, Software Engineer). Run under freecadcmd from the repo root (the s6a fixture runs it
silent): planted shapes through the probe_topend_6a.py geometry functions. Writes TOPEND6A_CTRL_OUT (default
results/probes/_topend6a_controls.json), sentinel TOPEND6A_CONTROLS_OK. In-process booleans (the shapes are small and have no coincident
gear faces); the probe itself runs them in the guarded worker."""
import json
import math
import os
import pathlib
import sys
import time
import traceback

import FreeCAD as App
import Part

ROOT = pathlib.Path(os.getcwd())
HERE = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path(os.environ.get("TOPEND6A_CTRL_OUT") or ROOT / "results" / "probes" / "_topend6a_controls.json")
sys.path.insert(0, str(HERE))
os.environ["TOPEND_NO_MAIN"] = "1"
os.environ["TOPEND6A_NO_MAIN"] = "1"
import probe_topend_6a as P6  # noqa: E402

V = App.Vector
RMIN, RMAJ, PITCH = 2.46662, 3.05968, 1.0


def pair(a, b):
    return a.common(b).Volume, a.distToShape(b)[0]


def thread_tool(c, u, length, groove=True):
    """Layout C0 tool: core cylinder at the minor radius plus a helical 60 deg groove out to the major radius (crest flat 0.125), one
    solid, axis from c along u."""
    core = Part.makeCylinder(RMIN, length, V(0, 0, 0), V(0, 0, 1))
    if groove:
        r0, flat = RMIN - 0.1, 0.125
        h = (RMAJ - r0) * math.tan(math.radians(30.0))
        prof = Part.makePolygon([V(r0, 0, -h - flat / 2), V(RMAJ, 0, -flat / 2), V(RMAJ, 0, flat / 2), V(r0, 0, h + flat / 2), V(r0, 0, -h - flat / 2)])
        helix = Part.makeHelix(PITCH, length - 2 * PITCH, r0)
        helix.translate(V(0, 0, PITCH))
        sweep = Part.Wire(helix).makePipeShell([prof], True, True)
        core = core.fuse(sweep)
    rot = App.Rotation(V(0, 0, 1), u)
    core.Placement = App.Placement(c, rot)
    return core


def ctrl_threads():
    blk = Part.makeBox(20, 20, 12, V(80, -10, -6))
    tool = thread_tool(V(78, 0, 0), V(1, 0, 0), 24.0)
    threaded = blk.cut(tool)                                                   # one boolean (layout: sequential cuts drop the groove)
    core_only = blk.cut(thread_tool(V(78, 0, 0), V(1, 0, 0), 24.0, groove=False))
    plain = blk.cut(Part.makeCylinder(3.3, 24, V(78, 0, 0), V(1, 0, 0)))
    # amendment 12.6.6a-I4: two radial holes on one line through the jig axis (theta 0 and 180, as the 6 housing, 12 back cap, 6 spigot rows)
    blk2 = Part.makeBox(20, 20, 12, V(-100, -10, -6))
    opposite = blk.fuse(blk2).cut(tool).cut(thread_tool(V(-78, 0, 0), V(-1, 0, 0), 24.0))
    return {"threaded": P6.thread_holes(threaded, RMIN, RMAJ, 0.02), "core_only": P6.thread_holes(core_only, RMIN, RMAJ, 0.02),
            "plain": P6.thread_holes(plain, RMIN, RMAJ, 0.02), "opposite": P6.thread_holes(opposite, RMIN, RMAJ, 0.02)}


def ctrl_spot_face():
    blk = Part.makeBox(15, 20, 20, V(80, -10, -10))                            # outer face x = 95 (a plane, wider than near)
    blk = blk.cut(Part.makeCylinder(5.75, 10, V(90, 0, 0), V(1, 0, 0)))        # D11.5 counterbore floor at x = 90
    blk = blk.cut(Part.makeCylinder(2.5, 20, V(78, 0, 0), V(1, 0, 0)))
    return {"spot_r": P6.spot_face_r(blk, [85.0, 0.0, 0.0], [1.0, 0.0, 0.0]), "none": P6.spot_face_r(Part.makeBox(15, 20, 20, V(80, -10, -10)),
                                                                                                        [85.0, 0.0, 0.0], [1.0, 0.0, 0.0])}


def ctrl_c2_envelope():
    env, info = P6.head_envelope([-124.0], 69.85, 10.5, 3.3)
    ok_ring = P6.ring_solid([info["r_out"] + 7.05, info["r_out"] + 12.0], [-140.0, -110.0])
    close_ring = P6.ring_solid([info["r_out"] + 5.0, info["r_out"] + 12.0], [-140.0, -110.0])
    return {"info": info, "gap_ok": pair(env, ok_ring)[1], "gap_close": pair(env, close_ring)[1]}


def ctrl_insertion():
    cup = Part.makeCylinder(30, 40, V(0, 0, -40)).cut(Part.makeCylinder(20, 30, V(0, 0, -30)))
    peg = Part.makeCylinder(19, 20, V(0, 0, -30))
    peg_off = Part.makeCylinder(19, 20, V(2.5, 0, -30))
    st = {"name": "peg", "axis": [0, 0, -1]}
    ok = P6.insertion_step(st, {"peg": peg}, {"cup": cup}, set(), 2.0, 5.0, pair)
    bad = P6.insertion_step(st, {"peg": peg_off}, {"cup": cup}, set(), 2.0, 5.0, pair)
    skipped = P6.insertion_step(st, {"peg": peg_off}, {"cup": cup}, {frozenset(("peg", "cup"))}, 2.0, 5.0, pair)
    return {"ok": ok, "bad": bad, "skipped": skipped}


def ctrl_neighbours():
    a = Part.makeBox(10, 10, 10, V(0, 0, 0))
    touch = Part.makeBox(10, 10, 10, V(10, 0, 0))
    push = Part.makeBox(10, 10, 10, V(9.8, 0, 0))
    lobe = Part.makeBox(10, 4, 4, V(20, -2, -2))                               # arm along +x, reach r 30
    post = Part.makeBox(4, 4, 4, V(-2, 33, -2))                                # at +y, 33 out: 3 from the arm when the arm points at +y
    n = {"a": "a", "b": "b", "kind": "clear"}
    return {"touch": P6.neighbour_row(dict(n, kind="contact"), {"a": a}, {"b": touch}, 0.0, pair),
            "push": P6.neighbour_row(dict(n, kind="contact"), {"a": a}, {"b": push}, 0.0, pair),
            "lobe_fixed": P6.neighbour_row(n, {"a": lobe}, {"b": post}, 7.0, pair),
            "lobe_rot": P6.neighbour_row(dict(n, rotate_a=4), {"a": lobe}, {"b": post}, 7.0, pair)}


def main():
    t0 = time.time()
    out = {"threads": ctrl_threads(), "spot_face": ctrl_spot_face(), "c2": ctrl_c2_envelope(), "insertion": ctrl_insertion(),
           "neighbours": ctrl_neighbours(), "sentinel": "TOPEND6A_CONTROLS_OK"}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(f"TOPEND6A_CONTROLS_OK {time.time() - t0:.1f} s", flush=True)


try:
    main()
except BaseException:
    traceback.print_exc()
    print("TOPEND6A_CONTROLS_FAIL", flush=True)
