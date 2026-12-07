"""Step 12.4: numbers for the handoff DOCX and the build record, read off the rebuilt out/ JSON and the layer files.
Writes docx_data.json next to this script."""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
S3D = ROOT / "research/quinn/sketch3d"
OUT = S3D / "out"
sys.path.insert(0, str(S3D))
import s3d_plan as SP  # noqa: E402
import s3d_report as R  # noqa: E402

POSES = SP.POSES
man = json.loads((OUT / "manifest.json").read_text(encoding="utf-8"))
sols = {p: {s["id"]: s for s in json.loads((OUT / f"solids_{p}.json").read_text(encoding="utf-8"))["solids"]} for p in POSES}
clash = {p: json.loads((OUT / f"clash_{p}.json").read_text(encoding="utf-8"))["rows"] for p in POSES}
GROUPS = ["base_member", "foot_plate", "foot_flange", "foot_gusset", "node_bracket", "stand_node", "top_bracket", "bottom_bracket", "rail_low", "rail",
          "stab_carriage", "carriage", "park_pin_lug", "descent_arm", "descent_stop_post"]

def group(i):
    return next((g for g in GROUPS if i.startswith(g)), None)

least = {}
for p in POSES:
    for r in clash[p]:
        if r["class"] in ("C", "N") or r.get("dist") is None or r["dist"] < 0:
            continue
        for a, b in (r["pair"], r["pair"][::-1]):
            g = group(a) if sols[p].get(a, {}).get("revision") == "12.4" else None
            if g is None:
                continue
            cur = least.get(g)
            if cur is None or r["dist"] < cur["dist"]:
                least[g] = {"dist": round(r["dist"], 2), "part": a, "to": b, "pose": p, "class": r["class"], "g_min": r.get("g_min"),
                            "verdict": r["verdict"]}
fnd = [(p, r) for p in POSES for r in clash[p] if r["verdict"] == "finding"]
gf = R.collapse(fnd)
geom = []
for n, ((pair, cl, tag), e) in enumerate(R.geometry_rows(), 1):
    w = e["worst"]
    geom.append({"n": f"G{n}", "pair": " / ".join(pair), "class": cl, "poses": "all" if len(e["poses"]) == 5 else ", ".join(e["poses"]),
                 "vol": round(w["volume"], 1), "t": round(w["penetration_t"], 3), "dist": round(w["dist"], 3),
                 "loc": [round(v) for v in (w.get("location") or [0, 0, 0])], "owner": R.owner_note(pair, w).replace("Owner: ", "")})
by_tag = {}
for (pair, cl, tag), e in gf.items():
    by_tag[str(tag)] = by_tag.get(str(tag), 0) + 1
cr = (S3D / "clash_report.md").read_text(encoding="utf-8")
m = re.search(r"collapsed over poses: (\d+) removed, (\d+) changed in class, verdict or tag, (\d+) added", cr)
fb0 = json.loads((ROOT / "research/quinn/cr_scratch/step12.4_layout/free_base.json").read_text(encoding="utf-8"))
fb = json.loads((ROOT / "research/quinn/cr_scratch/step12.4_layout/floor_base.json").read_text(encoding="utf-8"))
P = SP.params13()
obb = {i: [round(v, 1) for v in sols["load"][i]["obb"]] for i in sols["load"] if i.startswith(("top_bracket_", "bottom_bracket_", "foot_gusset_", "node_bracket_"))}
lay = (ROOT / "research/quinn/cr_scratch/step12.4_engineer_layout.md").read_text(encoding="utf-8")
sean = []
sec = lay[lay.index("## Sean-owned changes"):]
sec = sec[:sec.index("\n## ", 5)]
for ln in sec.splitlines():
    c = [x.strip() for x in ln.strip().strip("|").split("|")]
    if ln.startswith("| `"):
        sean.append(c[:5])
place = []
pm = (S3D / "placeholders.md").read_text(encoding="utf-8")
ps = pm[pm.index("## Placeholders"):pm.index("## Not drawn")]
for ln in ps.splitlines():
    if ln.startswith("| `"):
        place.append([x.strip() for x in ln.strip().strip("|").split("|")][:4])
data = {
    "head": man["head_sha"][:7], "freecad": man["freecad_version"], "solids": {p: len(sols[p]) for p in POSES},
    "keys_changed": len(man["overlay_12_4"]["keys_changed"]), "findings_rows": len(fnd), "findings_distinct": len(gf), "by_tag": by_tag,
    "changes": {"removed": int(m.group(1)), "changed": int(m.group(2)), "added": int(m.group(3))} if m else None,
    "geometry": geom, "least": least, "stiff": fb["paths"], "evidence": fb0["evidence_R2_7"], "least_foot": fb["least_foot"], "ballast": fb["ballast_kg"], "slipping": fb["slipping_feet"], "mass": fb["mass_kg"]["total"],
    "linear": {k: fb["detail"][f"{k}_nom_top_stop"]["k_linear_full_contact"] for k in ("ring", "stab")},
    "obb": obb, "sean": sean, "place": place,
    "orient": {k: str(P.get(k)) for k in ("top_bracket.print_orientation", "bottom_bracket.print_orientation", "base.foot_gusset_print_orientation")},
    "tip": {p: round(json.loads((OUT / f"solids_{p}.json").read_text(encoding="utf-8"))["tip_z_S"], 2) for p in POSES},
}
# 6b: plywood sheet, drilling template in the sheet frame (origin at corner 1, x along edge 1 at base.plywood_rot from world +x)
import math  # noqa: E402
rot, (cx, cy), ply = P.get("base.plywood_rot"), P.get("base.plywood_centre"), P.get("base.plywood")
c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
holes = []
for n, (x, y) in enumerate(P.get("base.plywood_bolts"), 1):
    u, w = (x - cx) * c + (y - cy) * s + ply[0] / 2, -(x - cx) * s + (y - cy) * c + ply[1] / 2
    holes.append({"n": n, "x": round(u, 1), "y": round(w, 1), "world": [x, y]})
corner1 = [round(cx - ply[0] / 2 * c + ply[1] / 2 * s, 2), round(cy - ply[0] / 2 * s - ply[1] / 2 * c, 2)]
mg = json.loads((OUT / "plywood_margin.json").read_text(encoding="utf-8")) if (OUT / "plywood_margin.json").exists() else None
data["plywood"] = {"size": ply, "rot": rot, "centre": [cx, cy], "corner1_world": corner1, "holes": holes, "bolt": str(P.get("base.plywood_bolt")),
                   "margin": mg, "datum": P.get("jig.datum_a_above_floor"), "pad": P.get("base.floor_pad")}
data["cbore_m4"] = P.get("guide.block_bolt_cbore")
data["bb_box"] = {k: sols["load"][f"bottom_bracket_{k}"]["col_box"] for k in "abc"} if "col_box" in sols["load"]["bottom_bracket_a"] else None
(HERE / "docx_data.json").write_text(json.dumps(data, indent=1), encoding="utf-8")
print("docx_data.json:", len(geom), "geometry findings,", len(least), "least-clearance groups,", len(sean), "Sean rows,", len(place), "placeholder rows")
