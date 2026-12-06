"""Expected z under the 12.3 layer (test-suite functions) against run-7 solids: every id should move -12 (option B), and
moving ids +175 more at capture_end (stroke 600). Prints the ids that do not."""
import sys, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
S3D = ROOT / "research" / "quinn" / "sketch3d"
sys.path.insert(0, str(S3D))
import test_sketch3d as T
R7 = {p: {s["id"]: s for s in json.loads((S3D / "out_run7" / f"solids_{p}.json").read_text())["solids"]} for p in T.POSES}
odd = {}
for p in T.POSES:
    for i in T.all_ids():
        src = T.source_at(i, p)
        if src is None or i not in R7[p] or i in T.BASE_PARTS:
            continue
        rec = T.exp_rec(i, p)
        s7 = R7[p][i]["bbox"]
        want = -12.0 + (175.0 if (src[2].get("moves") and p == "capture_end") else 0.0)
        d0, d1 = rec["z_min"] - s7[2], rec["z_max"] - s7[5]
        if abs(d0 - want) > 0.01 or abs(d1 - want) > 0.01:
            odd.setdefault(i, []).append((p, round(d0, 2), round(d1, 2), want, src[0], bool(src[2].get("_design"))))
for i, v in sorted(odd.items()):
    print(i, v if len({x[1:3] for x in v}) > 1 else (v[0], "all listed poses" if len(v) > 1 else ""))
print("ids off the uniform drop:", len(odd))
