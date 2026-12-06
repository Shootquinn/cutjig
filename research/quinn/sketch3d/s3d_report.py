"""Step 12.2 reports from out/: clash_report.md and not_modelled.md (system Python). Prose word counts printed."""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
POSES = ("load", "start", "capture_end", "park", "top_stop")


ENV = {"iris_envelope": "iris.throat_open_radius, drill.inner_barrel_id, drill.head_length (tip, head_top)",
       "spider_joint_envelope": "drill.inner_barrel_id, drill.length (drill_top), drill.barrel_socket_floor_above_tip"}


def j(name):
    return json.loads((OUT / name).read_text(encoding="utf-8"))


def fmt(x, n=2):
    return "" if x is None else f"{x:.{n}f}"


def collapse(rows):
    """(pair, class, tag) -> poses, worst row (largest volume)."""
    g = {}
    for pose, r in rows:
        k = (tuple(r["pair"]), r["class"], r.get("tag"))
        e = g.setdefault(k, {"poses": [], "worst": r, "wpose": pose})
        e["poses"].append(pose)
        if r["volume"] > e["worst"]["volume"]:
            e["worst"], e["wpose"] = r, pose
    return g


def loc(r):
    return "" if not r.get("location") else "(" + ", ".join(f"{v:.0f}" for v in r["location"]) + ")"


def prose_words(md):
    return len(re.findall(r"[A-Za-z0-9.]+", "\n".join(l for l in md.splitlines() if not l.lstrip().startswith("|"))))


def main():
    man = j("manifest.json")
    clash = {p: j(f"clash_{p}.json") for p in POSES}
    sols = {p: {s["id"]: s for s in j(f"solids_{p}.json")["solids"]} for p in POSES}
    fnd = [(p, r) for p in POSES for r in clash[p]["rows"] if r["verdict"] == "finding"]
    ntab = [(p, r) for p in POSES for r in clash[p]["rows"] if r["verdict"] == "n_table"]
    cross = j("cross_sketch.json")["rows"]
    gf = collapse(fnd)
    by_tag = {}
    for (pair, cl, tag), e in gf.items():
        by_tag.setdefault(tag, {}).setdefault(cl, 0)
        by_tag[tag][cl] += 1
    nb = sum(len(c["rows"]) for c in clash.values())
    sep = sum(c["separated_count"] for c in clash.values())
    errs = sum(1 for _, r in fnd if r["boolean_error"])
    L = ["# Step 12.2 clash report: 3D sketch assembly (S1 r16, S2 r16, S3 r14, S4 r8, S6 r7)", "",
         f"Build: HEAD `{man['head_sha'][:12]}`, FreeCAD {man['freecad_version']}, poses {', '.join(POSES)}. "
         f"Solids per pose: {', '.join(f'{p} {len(sols[p])}' for p in POSES)}. "
         f"Pairs: {nb} boolean pairs over the five poses (bounding boxes within max(10, g_min) mm), {sep} separated by the prefilter. "
         f"Findings: {len(fnd)} pose rows, {len(gf)} distinct pair/class/tag rows; {errs} pose rows are boolean errors. "
         f"N table: {len(ntab)} pose rows. Inputs and their SHA-256 are in `not_modelled.md`.", "",
         "Rules: class from the spec neighbours over every view at the pose (C if any view says C; M where an N view's source names a mesh; "
         "N; G with the largest g_min; else F; undeclared pairs F). Overlap is V > 1 mm3 and t = 2V/A > 0.05 mm (common with fuzzy 0.05). "
         "F and G overlap is a finding; G also when distToShape < g_min - 0.05; C when overlapping or open by more than 0.05; "
         "M re-runs S2-3 on the 3D pinion back face (pitch radius to gear.pitch_diameter / 2 within 0.05). "
         "Tag build_artefact: either solid carries a rule 2 (d), rule 4 or rule 5 stand-in (depth cylinder, gear blank, screw cylinder, "
         "lift-motor box, revolved pinion, ASSUMED envelope), the boolean failed, or one solid's box lies inside the other's across two of the three axes, an overlap only "
         "(a part in a bore, pocket or seat the outer form does not cut: round and radial footprints are full discs and boxes, "
         "plan_poly rows carry no holes); geometry otherwise. "
         "Base parts are the Step 7 models (receiver, holder, wing nut, collet 100) translated in z only onto their S1 r16 row bottoms.", "",
         "## Finding counts (distinct rows)", "", "| Tag | " + " | ".join("CMNGF") + " |", "|---|---|---|---|---|---|"]
    for tag, d in sorted(by_tag.items(), key=lambda x: str(x[0])):
        L.append(f"| {tag} | " + " | ".join(str(d.get(c, 0)) for c in "CMNGF") + " |")
    L += ["", "## Findings", "",
          "Volume (mm3), penetration t (mm), dist (mm) and location (x, y, z in z_S) at the pose of largest volume.", "",
          "| Pair | Poses | Class | g_min | Volume | t | dist | Location | Tag | Note |", "|---|---|---|---|---|---|---|---|---|---|"]
    order = sorted(gf.items(), key=lambda kv: (kv[0][2] != "geometry", -kv[1]["worst"]["volume"]))
    for (pair, cl, tag), e in order:
        r = e["worst"]
        note = (r["boolean_error"] or r.get("tag_reason") or "")[:80]
        if r.get("pitch_r_3d") is not None:
            note = f"pitch_r_3d {r['pitch_r_3d']:.3f}"
        if any(p in ENV for p in pair):
            note = "ASSUMED envelope; " + note
        if any(p.startswith("nut_housing_") for p in pair) and any(p.startswith("stop_sleeve_") for p in pair)                 and set(e["poses"]) & {"park", "top_stop"}:
            note = "for cross-review (possible rule 6 neighbour carry-over); " + note
        ps = "all" if len(e["poses"]) == 5 else ", ".join(e["poses"])
        L.append(f"| {pair[0]} / {pair[1]} | {ps} | {cl} | {fmt(r.get('g_min'), 1)} | {fmt(r['volume'], 1)} | {fmt(r['penetration_t'], 3)} | "
                 f"{fmt(r['dist'], 3)} | {loc(r)} | {tag} | {note} |")
    gn = collapse(ntab)
    L += ["", "## ASSUMED envelopes (rule 5, other developer)", "",
          "Engineer stand-ins with no source; their pairs carry the build_artefact tag.", "",
          "| Envelope | Status | Keys | Extent |", "|---|---|---|---|"]
    for i, keys in ENV.items():
        s = sols["load"][i]
        L.append(f"| {i} | ASSUMED | {keys} | {s['simplification']} |")
    L += ["", "## N table (declared non-contact overlaps, for review; not findings)", "",
          "| Pair | Poses | Volume | t | dist | Location | Views |", "|---|---|---|---|---|---|---|"]
    for (pair, cl, tag), e in sorted(gn.items(), key=lambda kv: -kv[1]["worst"]["volume"]):
        r = e["worst"]
        ps = "all" if len(e["poses"]) == 5 else ", ".join(e["poses"])
        L.append(f"| {pair[0]} / {pair[1]} | {ps} | {fmt(r['volume'], 1)} | {fmt(r['penetration_t'], 3)} | {fmt(r['dist'], 3)} | {loc(r)} | "
                 + ", ".join(f"{v}:{c}" for v, c in r["views"]) + " |")
    L += ["", "## Cross-sketch table", "",
          "Rows of one id in two specs differing by more than 0.01 mm: none (4,962 comparisons in the test plan's scratch build agree). "
          "Step 7 models against their S1 r16 rows, differences above 0.05 mm (delta = Step 7 - S1):", "",
          "| Id | Field | Poses | S1 | Step 7 | Delta |", "|---|---|---|---|---|---|"]
    cg = {}
    for r in cross:
        k = (r["id"], r["field"], round(r["delta"], 3))
        cg.setdefault(k, {"poses": [], "r": r})["poses"].append(r["pose"])
    for (i, f, dl), e in sorted(cg.items()):
        r = e["r"]
        ps = "all" if len(e["poses"]) == 5 else ", ".join(e["poses"])
        L.append(f"| {i} | {f} | {ps} | {fmt(r.get('s1'))} | {fmt(r.get('step7'))} | {dl:+.3f} |")
    dis = {}
    for p in POSES:
        for r in clash[p]["rows"]:
            if len({c for _, c in r["views"]}) > 1:
                dis.setdefault(tuple(r["pair"]), (r["class"], r["views"], []))[2].append(p)
    L += ["", "## Pairs whose views disagree on the class", "", "| Pair | 3D class | Views | Poses |", "|---|---|---|---|"]
    for pair, (cl, vw, ps) in sorted(dis.items()):
        L.append(f"| {pair[0]} / {pair[1]} | {cl} | " + ", ".join(f"{v}:{c}" for v, c in vw) + f" | {'all' if len(ps) == 5 else ', '.join(ps)} |")
    L.append("")
    md = "\n".join(L)
    (HERE / "clash_report.md").write_text(md, encoding="utf-8")
    print("clash_report.md prose words", prose_words(md))

    nm = j("not_modelled.json")["rows"]
    ex = sols["load"]
    copies = sorted(s["id"] for s in ex.values() if s["form"] == "rotated_copy")
    envs = [s for s in ex.values() if s["form"] == "assumed_envelope"]
    N = ["# Step 12.2 not modelled and input manifest", "",
         f"{man['unique_id_count']} unique feature ids across the five specs; {len(nm)} are not modelled (below), the rest are solids at "
         "every pose their source row applies (rule 6). Rows of kind line, arrow and callout are annotations (rule 3).", "",
         "## Not modelled", "", "| Id | Reason |", "|---|---|"]
    N += [f"| {r['id']} | {r['reason']} |" for r in nm]
    N += ["", "## Solids added beyond the spec ids", "",
          "Rotated copies (rule 4, screw-train rows drawn for screw c only; rotated about the drill axis by the S2 screw angle "
          "difference, screw a -120 deg, screw b -240 deg): " + ", ".join(copies) + ".", "",
          "| Envelope | Status | Keys | Extent |", "|---|---|---|---|"]
    N += [f"| {s['id']} | ASSUMED | {ENV[s['id']]} | {s['simplification']} |" for s in envs]
    N += ["", "Amendment A2: drill_tube_stub (S4 figure crop) and the fastener groups foot_bolt_a/b/c and standoffs_c are not modelled; "
          "standoffs_a and standoffs_b (rotated copies of standoffs_c, not spec ids) are not built. Other fastener-kind rows with a "
          "single body (flange_bolts, nut_screws_c, carrier_screw_c) stay solids by the test plan source rule.", "",
          "## Input manifest", "", f"HEAD `{man['head_sha']}`; FreeCAD {man['freecad_version']}.", "", "| File | SHA-256 |", "|---|---|"]
    N += [f"| {k} | `{v}` |" for k, v in sorted(man["inputs"].items())]
    N += ["", "| Base part | Step 7 file | Transform (translation, mm) |", "|---|---|---|"]
    N += [f"| {k} | {v['file']} | z {v['transform'][2][3]:+.3f} |" for k, v in sorted(man["base_parts"].items())]
    N.append("")
    md = "\n".join(N)
    (HERE / "not_modelled.md").write_text(md, encoding="utf-8")
    print("not_modelled.md prose words", prose_words(md))


if __name__ == "__main__":
    sys.exit(main())
