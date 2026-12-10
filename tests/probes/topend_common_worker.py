"""P4f guard worker: freecadcmd tests/probes/topend_common_worker.py with env TOPEND_PAIR_A, TOPEND_PAIR_B (BREP paths), TOPEND_PAIR_TOL.
Prints PAIR_OK <common volume> <least distance>: the distance first, the common only when the distance is at most TOPEND_PAIR_TOL
(TOPEND_PAIR_TOL < 0: common only, distance reported as -1)."""
import os
import Part

a = Part.read(os.environ["TOPEND_PAIR_A"])
b = Part.read(os.environ["TOPEND_PAIR_B"])
tol = float(os.environ.get("TOPEND_PAIR_TOL", "-1"))
if tol < 0:
    print("PAIR_OK %.12g -1" % a.common(b).Volume, flush=True)
else:
    d = a.distToShape(b)[0]
    v = a.common(b).Volume if d <= tol else 0.0
    print("PAIR_OK %.12g %.12g" % (v, d), flush=True)
