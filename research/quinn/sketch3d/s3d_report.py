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


# Manager close (step12.2_manager_close.md) edits 1 to 7: notes keyed by pair
NOTES = {
    ("receiver", "receiver_spigot"): "One body twice: the Step 7 receiver includes the spigot that S4 draws as receiver_spigot. Model-source; no design action.",
    ("drill_flange", "v_insert"): "S3 drill_flange section is solid where the S6 v_insert sits (no insert pocket drawn in S3). Sketch-source; Sean: S3 section only.",
    ("collar", "holder"): "One body twice: the Step 7 holder carries the collar that S4 draws as collar (holder z_max +6.00 below). Model-source; no design action.",
    ("collet", "core_seat"): "One body twice: S4 core_seat is the ledge of the Step 7 Kd1 collet. Model-source; no design action.",
    ("washer", "wingnut"): "S4 washer face 0.172 into the Step 7 wing-nut seat; unchanged after the receiver re-placement. Sean: which stack governs.",
    ("holder", "receiver"): "Step 7 Kd1 holder to Step 7 receiver 0.125 at r 70, z_S 109; S1 declares G 0.2. Sean: confirm g_min or the register fit.",
    ("receiver", "wingnut"): "common raised: Null shape at every pose; this C pair is unchecked.",
}
CROSS_NOTE = ("All 16 rows (80 pose rows) are Step 7 models against S1 r16 rows. receiver radial -20.0: S1 row includes the D200 "
              "shoulder (receiver_shoulder), Step 7 receiver has none; receiver z_min -12.0: Step 7 receiver includes the spigot (G1). "
              "holder radial +4.16, z_max +6.0: Step 7 holder envelope with its collar (G3). collet radial -0.30: Step 7 clamped Kd1 "
              "file against the S1 row diameter. wingnut y -19.86: S1 row span 230.00, Step 7 nut 190.28; Sean: which governs. "
              "Model-source; no design interference.")
GEOM_NOTE = ("Cross-review note for Sean: the S2 back_cap / hanger_90_30, _90_150 N source figure 0.32 mm2 is stale; the 3D strut "
             "clears the cap by 81.14 (N table).")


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


def geometry_rows():
    """Distinct geometry finding rows in report order (largest volume first), numbered G1, G2, ..."""
    fnd = [(p, r) for p in POSES for r in j(f"clash_{p}.json")["rows"] if r["verdict"] == "finding" and r.get("tag") == "geometry"]
    g = collapse(fnd)
    return sorted(g.items(), key=lambda kv: (-kv[1]["worst"]["volume"], -(kv[1]["worst"]["dist"] or 0), kv[0][0]))


def geometry_markers():
    """[(n, (pose, location))] for every pose row of each numbered geometry finding."""
    out = []
    rows = {p: {tuple(r["pair"]): r for r in j(f"clash_{p}.json")["rows"]} for p in POSES}
    for n, ((pair, cl, tag), e) in enumerate(geometry_rows(), 1):
        for p in e["poses"]:
            out.append((n, (p, rows[p][pair].get("location"))))
    return out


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
         "Top stop (A3-3): neighbour entries flagged stop_overtravel are the only views of nut_housing / stop_sleeve a, b, c there; "
         "park entries are not carried to top_stop. "
         "Tag (A3-4) build_artefact: the boolean failed; a solid declares a stand-in (rule 2 (d) depth cylinder, rule 4 gear blank, "
         "screw cylinder, lift-motor box or revolved pinion, the stabilizer_ring section that omits its roller pockets, rule 5 "
         "ASSUMED envelope; a rotated copy takes its c row's); or one solid's box lies inside the other's on xy, xz or yz and the "
         "outer solid is a full-fill form (place_round, place_radial, plan_poly, depth). A base_part or section outer is geometry. "
         "back_cap / drill_tube (A3-5): C in S2, G 0 in S1, S3 and S6; open by the designed socket clearance "
         "(drill.barrel_socket_d - drill.tube_od) / 2 = 0.100, verdict ok, tag view_disagreement. "
         "Base parts (B2): Step 7 models translated in z only; receiver and collet (collet_100p0_clamped_Kd1, as the Kd1 holder) "
         "on the receiver floor datum (model z 0 = floor, z_S 100), holder and wing nut with model z_min on their S1 r16 row bottoms. "
         "Hangers (B1): cylinders D hanger.strut_od between the spec `ends` points.", "",
         "## Finding counts (distinct rows)", "", "| Tag | " + " | ".join("CMNGF") + " |", "|---|---|---|---|---|---|"]
    for tag, d in sorted(by_tag.items(), key=lambda x: str(x[0])):
        L.append(f"| {tag} | " + " | ".join(str(d.get(c, 0)) for c in "CMNGF") + " |")
    hdr = ["| # | Pair | Poses | Class | g_min | Volume | t | dist | Location | Note |", "|---|---|---|---|---|---|---|---|---|---|"]

    def line(n, pair, cl, e):
        r = e["worst"]
        note = (r["boolean_error"] or r.get("tag_reason") or "")[:100]
        if r.get("pitch_r_3d") is not None:
            note = f"pitch_r_3d {r['pitch_r_3d']:.3f}"
        if any(p in ENV for p in pair):
            note = "ASSUMED envelope; " + note
        if tuple(pair) in NOTES:
            note = NOTES[tuple(pair)]
        ps = "all" if len(e["poses"]) == 5 else ", ".join(e["poses"])
        return (f"| {n} | {pair[0]} / {pair[1]} | {ps} | {cl} | {fmt(r.get('g_min'), 1)} | {fmt(r['volume'], 1)} | "
                f"{fmt(r['penetration_t'], 3)} | {fmt(r['dist'], 3)} | {loc(r)} | {note} |")
    L += ["", "## Geometry findings", "",
          "Volume (mm3), penetration t (mm), dist (mm) and location (x, y, z in z_S) at the pose of largest volume. "
          "G numbers are the markers in the isometric PNGs.", ""] + hdr
    for n, ((pair, cl, tag), e) in enumerate(geometry_rows(), 1):
        L.append(line(f"G{n}", pair, cl, e))
    L += ["", GEOM_NOTE]
    L += ["", "## Build-artefact findings", ""] + hdr
    for k, ((pair, cl, tag), e) in enumerate(sorted(((k, e) for k, e in gf.items() if k[2] == "build_artefact"),
                                                   key=lambda kv: -kv[1]["worst"]["volume"]), 1):
        L.append(line(f"B{k}", pair, cl, e))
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
          f"Rows of one id in two specs differing by more than 0.01 mm: {sum(1 for r in cross if not r['field'].startswith('step7'))}. "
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
    L += ["", CROSS_NOTE]
    dis = {}
    for p in POSES:
        for r in clash[p]["rows"]:
            if len({c for _, c in r["views"]}) > 1 or r.get("tag") == "view_disagreement":
                dis.setdefault(tuple(r["pair"]), (r["class"], r["views"], [], r))[2].append(p)
    L += ["", "## Pairs whose views disagree on the class", "",
          "| Pair | 3D class | Views | Poses | Verdict | Tag | dist |", "|---|---|---|---|---|---|---|"]
    for pair, (cl, vw, ps, r) in sorted(dis.items()):
        L.append(f"| {pair[0]} / {pair[1]} | {cl} | " + ", ".join(f"{v}:{c}" for v, c in vw) +
                 f" | {'all' if len(ps) == 5 else ', '.join(ps)} | {r['verdict']} | {r.get('tag') or ''} | {fmt(r['dist'], 3)} |")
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
          "standoffs_a and standoffs_b (rotated copies of standoffs_c, not spec ids) are not built. Amendment A3-2: core_100 and carrier "
          "(S4 figure parts), flange_bolts and nut_screws_a/b/c (fasteners) and race (balls) are not modelled; nut_screws_c's "
          "rotated copies are not built. carrier_screw_c stays a solid by the test plan source rule. core_750 (A3-1) is a solid "
          "at load and start from S1 r16 and at capture_end from S3 r14.", "",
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
