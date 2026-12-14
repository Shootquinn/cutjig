"""Step 8.5 build driver (exploratory pass). Run under freecadcmd from the repo root:
    freecadcmd build_parts/step8_build.py            (all 8.5 and 8.6 parts)
Optional env STEP8_PARTS="frame_t,stand,receiver,collet,holder,nut,washer" limits the set.
Writes output/step8/<part id>.step (one compound per part design, instances named) and parts_cache/step8/<part id>.json.
Success is the sentinel STEP8_BUILD_OK plus fresh STEP files (A.15). The existing Step 5 to 7 builders in receiver.py, collet_family.py,
holder.py, nut.py and washer.py are untouched; their step8_* functions are loaded here under private module names, so the Step 7 build
guards (__name__ == "<module>") do not run."""
import importlib.util
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8lib as L  # noqa: E402


def load(name):
    spec = importlib.util.spec_from_file_location("s8_" + name, os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    t0 = time.time()
    print("START step8_build pid=%d" % os.getpid(), flush=True)
    p = L.params()
    want = set((os.environ.get("STEP8_PARTS") or "frame_t,stand,receiver,collet,holder,nut,washer,"
                                                  "frame_upper,tower,tie_ring,link,ring,ring_brackets,stabilizer,lift_stack,stand_saddle").split(","))
    if "frame_t" in want:
        load("frame_t").export(p)
    if "stand" in want:
        load("stand").export(p)
    if "receiver" in want:
        m = load("receiver")
        sol, holes, rec = m.step8_stand_receiver(p)
        L.export_part("stand_receiver", [("stand_receiver", sol)], {
            "module": "build_parts/receiver.py", "make": "printed PLA", "material": "printed", "print_placement": {"stand_receiver": []},
            "holes_design": {"stand_receiver": holes}, "record": rec,
            "features": ["plinth flange 6 / bolt cavity 8 / floor 6", "one blind D6.6 x 6 key hole in the flange underside at stand.key_hole (DN 63 (aa))", "4 drain pockets 14 x 8",
                         "receiver.floor_hole_dia 80 floor hole (driver reach)", "register bore, key slot 37 deg, collet torque-key slot -53 deg",
                         "external thread: 6-turn helical groove (cadlib.thread_ridge_stud, BSpline faces)"]})
    if "collet" in want:
        m = load("collet_family")
        fam = m.step8_family(p)
        L.export_part("collet", [(i, s) for i, s, _ in fam], {
            "module": "build_parts/collet_family.py", "make": "printed PLA", "material": "printed", "print_placement": {i: [] for i, _, _ in fam},
            "records": {i: r for i, _, r in fam},
            "features": ["full-length 10 deg cone (collet.cone_length = collet.length)", "bore d + 2 with core seat ledge 2.5 x 3",
                         "12 alternating slits ending at D8 relief holes", "rim notches by family index", "torque key at -53 deg (R2-18a)"]})
    if "holder" in want:
        m = load("holder")
        sol, rec = m.step8_holder(p)
        L.export_part("holder", [("holder", sol)], {
            "module": "build_parts/holder.py", "make": "printed PLA", "material": "printed", "print_placement": {"holder": m.step8_holder_rot()},
            "record": rec, "features": ["tube with full-length inner cone", "flange", "collar", "key 11.56 at 37 deg", "notch for the collet key", "4 x M6 tapped D5.0 x 12 (no insert), D6.6 clearance through the collar ring"]})
    if "nut" in want:
        m = load("nut")
        sol, rec = m.step8_wingnut(p)
        L.export_part("wingnut", [("wingnut", sol)], {
            "module": "build_parts/nut.py", "make": "printed PLA", "material": "printed", "print_placement": {"wingnut": []}, "record": rec,
            "features": ["internal thread: helical groove cut as a male stud (stud-subtract, BSpline faces)", "washer pocket, 3 press pads, tab", "dust skirt", "2 wings span 230",
                         "4 tommy bosses"]})
    if "washer" in want:
        m = load("washer")
        sol, rec = m.step8_washer(p)
        L.export_part("washer", [("washer", sol)], {
            "module": "build_parts/washer.py", "make": "cut PTFE sheet", "material": "ptfe", "record": rec, "features": ["ring", "tab notch"]})
    for m86 in ("frame_upper", "tower", "tie_ring", "link", "ring", "ring_brackets", "stabilizer", "lift_stack", "stand_saddle"):   # Step 8.6 package (jig heads retired 2026-12-14: no modelled fasteners in the jig, Quinn)
        if m86 in want:
            load(m86).export(p)
    print("STEP8_BUILD_OK %.1f s" % (time.time() - t0), flush=True)


try:
    main()
except BaseException:
    import traceback
    traceback.print_exc()
    print("STEP8_BUILD_FAIL", flush=True)
