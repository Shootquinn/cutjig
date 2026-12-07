"""Step 12.2 / 12.3 reports from out/: clash_report.md (with the Step 12.3 change table against out_run7/), not_modelled.md
and placeholders.md (system Python). Prose word counts printed. Every finding row's Note names its owner (12.2 lesson)."""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
OUT7 = HERE / "out_run7"
OUT_R1 = HERE / "out_r1"   # 12.4: R1 build (08a1b2c) for the change table
sys.path.insert(0, str(HERE))
import s3d_plan as SP  # noqa: E402
POSES = ("load", "start", "capture_end", "park", "top_stop")


ENV = {"iris_envelope": "iris.throat_open_radius, drill.inner_barrel_id, drill.head_length (tip, head_top)",
       "spider_joint_envelope": "drill.inner_barrel_id, drill.length (drill_top), drill.barrel_socket_floor_above_tip",
       "receiver_seat_angle_px": "receiver_seat.angle_leg, receiver_seat.angle_thickness, receiver_seat.size_y, receiver_seat.thickness, frame.support_x, profile.width",
       "receiver_seat_angle_nx": "receiver_seat.angle_leg, receiver_seat.angle_thickness, receiver_seat.size_y, receiver_seat.thickness, frame.support_x, profile.width"}
ENV_OWNED = ("iris_envelope", "spider_joint_envelope")   # other-developer envelopes; the seat angles are Quinn's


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
OWNER = {   # geometry findings: who acts (Manager close 12.2; Step 12.3)
    ("receiver", "receiver_spigot"): "Quinn (model source, no design action)",
    ("drill_flange", "v_insert"): "Sean (S3 drill_flange section)",
    ("collar", "holder"): "Quinn (model source, no design action)",
    ("collet", "core_seat"): "Quinn (model source, no design action)",
    ("washer", "wingnut"): "Sean (which stack governs)",
    ("holder", "receiver"): "Sean (g_min or register fit)",
    ("receiver", "wingnut"): "Quinn (boolean failed; check by hand)",
}
DELETED_EXTRA = ("node_block_30", "node_block_150", "node_block_270")   # R1 gate item 4, deleted through design rows


SEAN_PLACE = ("receiver", "collet", "holder", "loadcell_box")   # 12.4 rulings (a), (b): placeholders stay; findings are Sean's
BASE_NEW = ("base_member_", "stand_node", "node_bracket_", "foot_gusset_", "foot_plate_")


def owner_note(pair, r):
    """'Owner: ...' clause for a finding row."""
    if any(p in SEAN_PLACE for p in pair) and any(p.startswith(BASE_NEW) for p in pair):
        return ("Owner: Sean (placeholder finding, 12.4 rulings (a) and (b): the receiver / collet / holder / load-cell placeholders "
                "stay where they are; the receiver and collet re-seat on the stand node pad is Sean's redesign)")
    if "park_pin_lug" in pair:
        return "Owner: Quinn (12.4 design; park-pin lug web and leg re-laid around top_bracket_a)"
    if tuple(pair) in OWNER:
        return "Owner: " + OWNER[tuple(pair)]
    if r.get("boolean_error"):
        return "Owner: Quinn (boolean failed; check by hand)"
    if any(p in ENV_OWNED for p in pair):
        return "Owner: other developer (iris and spider joint), via Quinn; ASSUMED envelope placeholder"
    if any(p in ENV for p in pair):
        return "Owner: Quinn (12.3 design; ASSUMED seat-angle envelope)"
    if r.get("tag") == "build_artefact":
        return "Owner: Quinn (3D model stand-in form; no design action)"
    return "Owner: Quinn (12.4 rebuild; to triage)"
CROSS_NOTE = ("All 16 rows (80 pose rows) are Step 7 models against S1 r16 rows. receiver radial -20.0: S1 row includes the D200 "
              "shoulder (receiver_shoulder), Step 7 receiver has none; receiver z_min -12.0: Step 7 receiver includes the spigot (G1). "
              "holder radial +4.16, z_max +6.0: Step 7 holder envelope with its collar (G3). collet radial -0.30: Step 7 clamped Kd1 "
              "file against the S1 row diameter. wingnut y -19.86: S1 row span 230.00, Step 7 nut 190.28; Sean: which governs. "
              "Model-source; no design interference.")
GEOM_NOTE = ("The six hanger struts and their node blocks are deleted (Detail 12.3 R1); the S2 back_cap / hanger N entries no longer "
             "apply. The stabilizer rides the rails (rail_*, stab_carriage_*, stab_* brackets) and hangs on link_90 / _210 / _330.")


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
    o14, d14 = man.get("overlay_12_4") or {}, man.get("design_12_4") or {}
    L = ["# Step 12.4 clash report: 3D sketch assembly, Revision R2 (S1 r16, S2 r16, S3 r14, S4 r8, S6 r7, 12.3 and 12.4 layers)", "",
         f"Step 12.4 layer: `{o14.get('path')}` (sha256 `{str(o14.get('sha256'))[:12]}`, {len(o14.get('keys_changed') or [])} keys changed against "
         f"params + proposed + 12.3) and `{d14.get('path')}` (sha256 `{str(d14.get('sha256'))[:12]}`). R2: rails on the inboard face in two runs per "
         "column at R 290, printed CF-PC top and bottom brackets, the 600 drop brackets deleted (superseded, Detail 12.4 R2), the receiver seat "
         "deleted (Design Notes 28), base: the R2-7 30-6060 star with printed CF-PC node wedges, printed foot gussets and a bolted stand node pad, "
         "standing on the floor under its own weight (Rerun: floor contact, 2026-12-07); no floor anchors.", "",
         f"Step 12.3 layer: `{man['overlay_12_3']['path']}` (sha256 `{man['overlay_12_3']['sha256'][:12]}`, {len(man['overlay_12_3']['keys_changed'])} keys changed "
         f"against params + proposed) and `{man['design_12_3']['path']}` (sha256 `{man['design_12_3']['sha256'][:12]}`). Deleted: base_plate, gear_guard_1 to _3 "
         "(Design Notes 26), the six hanger struts (superseded, Detail 12.3 R1) and node_block_30 / _150 / _270 (R1 gate item 4). "
         "Receiver seat option B: base stack down 12 (tie underside 2035.40 z_S, frame top 2085.40 z_S). Stroke 600: capture_end tip "
         "+175.00 against the base stack and +163.00 z_S against run 7 (stack down 12); other poses -12.00 z_S. New: rails cut to 850, two-block stabilizer carriages, stabilizer brackets "
         "(plate, top member, post, ear), three M8 link rods, receiver_seat with its two hanger angles as ASSUMED envelopes; descent arms, posts and pads re-tied (Sean-owned).", "",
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
         "Step 12.3 classes: a design neighbour entry (design_12.3.yaml) governs its pair; spec entries naming a deleted id are dropped.", "",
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
        note = note.replace("|", "/").rstrip(". ") + ". " + owner_note(pair, r)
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
    L += ["", "## ASSUMED envelopes (rule 5)", "",
          "Engineer stand-ins with no drawn source. iris_envelope and spider_joint_envelope: other developer; their pairs carry the "
          "build_artefact tag. receiver_seat_angle_px / _nx: Quinn (12.3 design, visual gate F3).", "",
          "| Envelope | Status | Keys | Extent |", "|---|---|---|---|"]
    for i, keys in ENV.items():
        s = sols["load"].get(i)
        if s:
            L.append(f"| {i} | ASSUMED | {keys} | {s['simplification']} |")
    L += ["", "## N table (declared non-contact overlaps, for review; not findings)", "",
          "| Pair | Poses | Volume | t | dist | Location | Views |", "|---|---|---|---|---|---|---|"]
    for (pair, cl, tag), e in sorted(gn.items(), key=lambda kv: -kv[1]["worst"]["volume"]):
        r = e["worst"]
        ps = "all" if len(e["poses"]) == 5 else ", ".join(e["poses"])
        L.append(f"| {pair[0]} / {pair[1]} | {ps} | {fmt(r['volume'], 1)} | {fmt(r['penetration_t'], 3)} | {fmt(r['dist'], 3)} | {loc(r)} | "
                 + ", ".join(f"{v}:{c}" for v, c in r["views"]) + " |")
    L += changes_section_r1(sols)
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
    N = ["# Step 12.3 not modelled and input manifest", "",
         f"{man['unique_id_count']} unique feature ids across the five specs; {len(nm)} are not modelled (below), the rest are solids at "
         "every pose their source row applies (rule 6). Rows of kind line, arrow and callout are annotations (rule 3).", "",
         "## Not modelled", "", "| Id | Reason |", "|---|---|"]
    N += [f"| {r['id']} | {r['reason']} |" for r in nm]
    dl = [r for r in nm if r["id"] in SP.DELETE or r["id"] in DELETED_EXTRA]
    N += ["", "## Deleted (Design Notes 26)", "",
          "Deleted ids: no solid at any pose; their spec rows stay, and every neighbour entry naming them is dropped from the clash views.", "",
          "| Id | Reason |", "|---|---|"]
    N += [f"| {r['id']} | {r['reason']} |" for r in dl]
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
    for k in ("overlay_12_3", "design_12_3"):
        if man.get(k):
            N.append(f"| {man[k]['path']} | `{man[k]['sha256']}` |")
    N += ["", "| Base part | Step 7 file | Transform (translation, mm) |", "|---|---|---|"]
    N += [f"| {k} | {v['file']} | z {v['transform'][2][3]:+.3f} |" for k, v in sorted(man["base_parts"].items())]
    N.append("")
    md = "\n".join(N)
    (HERE / "not_modelled.md").write_text(md, encoding="utf-8")
    print("not_modelled.md prose words", prose_words(md))
    write_placeholders(sols)


PLACE = {   # T12.3-5: id -> (what it is, owner, proposed step); rotated copies resolve through copy_of
    "iris_envelope": ("ASSUMED envelope for the iris (annulus iris.throat_open_radius to drill.inner_barrel_id / 2 over the head band)",
                      "other developer (iris), via Quinn", "iris design handoff; replace the envelope with the iris model"),
    "spider_joint_envelope": ("ASSUMED envelope for the spider-to-inner-barrel joint (disc to the barrel socket floor)",
                              "other developer (spider joint), via Quinn", "spider joint design handoff"),
    "receiver": ("Step 7 receiver model (no D200 shoulder; spigot included), left where it was (12.4 ruling (a)); it enters base member C, A, B and the "
                 "stand node pad (z_S 48 to 68): placeholder finding", "Sean (receiver / collet redesign on the stand node, Design Notes 28)",
                 "Sean re-seats the receiver and collet on the stand node pad"),
    "holder": ("Step 7 Kd1 holder model (carries the collar) against its S1 row, left where it was (12.4 ruling (a))", "Sean (holder with the receiver redesign)", "Sean's receiver / collet redesign"),
    "wingnut": ("Step 7 wing nut model (span 190.28 vs S1 230.00)", "Quinn (Step 7 models); Sean says which governs", "Step 8 part models"),
    "collet": ("Step 7 clamped Kd1 collet model (radius -0.30 vs S1), left where it was (12.4 ruling (a))", "Sean (receiver / collet redesign, Design Notes 28)", "Sean's receiver / collet redesign"),
    "core_750": ("0.75 m core as a depth-only containment cylinder (rule 2 (d))", "Quinn (3D model form)", "none needed: process item, not a part"),
    "ring": ("ring as a depth-only containment cylinder (rule 2 (d)): no bore, lobes or ears in the form; three link holes at r 150, link.angle, "
             "M8 tapped blind from the underside with an M8 helical-coil insert, not through (L5; was D9 clearance)",
             "Sean (S1/S6 ring section; the link-hole change D9 clearance to M8 tapped blind is a Sean-owned change)", "detail CAD after the handoff"),
    "stabilizer_ring": ("stabilizer ring section without the roller pockets r 100 to 112, the three link holes D9 and the ear-root bolt patterns", "Sean (S6)", "detail CAD after the handoff; holes per Detail 12.3 R1 section 8"),
    "drill_bevel": ("drill bevel as a gear blank at its tip diameter (rule 4)", "Sean (S1/S3 gear rows)", "detail CAD after the handoff"),
    "iris_bevel": ("iris bevel as its revolved half-section with the tooth rim (rule 4)", "Sean (S3)", "detail CAD after the handoff"),
    "pinion_c": ("drill pinions as the revolved S6 trapezoid (rule 4), a and b the same", "Sean (S6)", "detail CAD after the handoff"),
    "iris_pinion_c": ("iris pinions as the revolved S3 trapezoid (rule 4), a and b the same", "Sean (S3)", "detail CAD after the handoff"),
    "screw_c": ("jackscrews as cylinders at the major diameter (rule 4), a and b the same", "Sean (S3)", "detail CAD after the handoff"),
    "liftmotor_c": ("lift motors as the liftmotor.body frame box (rule 4), a and b the same", "Sean (S2/S3)", "detail CAD after the handoff"),
    "liftmotor_pilot_c": ("lift-motor pilot inside the body box (rule 4); copies a, b", "Sean (S3)", "detail CAD after the handoff"),
    "liftmotor_shaft_c": ("lift-motor shaft inside the body box (rule 4); copies a, b", "Sean (S3)", "detail CAD after the handoff"),
    "receiver_seat_angle_px": ("ASSUMED envelope: receiver-seat hanger angle 30 x 30 x 3 on the +x plate-support inner face, under the seat (visual gate F3); M6 bolts not drawn",
                               "Quinn (12.3 design); Sean draws the seat in S2/S4", "sketch revision by Sean"),
    "receiver_seat_angle_nx": ("ASSUMED envelope: receiver-seat hanger angle 30 x 30 x 3 on the -x plate-support inner face, under the seat (visual gate F3); M6 bolts not drawn",
                               "Quinn (12.3 design); Sean draws the seat in S2/S4", "sketch revision by Sean"),
}
PLACE_EXTRA = [
    ("`stab_carriage_a` `stab_carriage_b` `stab_carriage_c`", "two HGH15CA blocks per carriage drawn as one 122.8 box over the lower rail run (catalogue length)",
     "Quinn (measure on arrival)", "assembly: measure the kit blocks"),
    ("`loadcell_box`", "load-cell box left where it was (12.4 ruling (b)); it lost its seat on the R1 rail and no base member lies under it", "Sean (load-cell seat)",
     "Sean re-seats the load-cell box"),
    ("`descent_arm` `descent_arm_b` `descent_arm_c` `descent_stop_post` `descent_stop_post_b` `descent_stop_post_c`",
     "12.3 rows with z re-tied to descent.arm_z in the 12.4 layer (arm rides with the lift stack)", "Sean (S1/S2/S6 rows)", "sketch revision by Sean"),
    ("`foot_gusset_l_a` `foot_gusset_r_a` `foot_gusset_l_b` `foot_gusset_r_b` `foot_gusset_l_c` `foot_gusset_r_c`",
     "printed CF-PC foot gussets drawn as their 130 x 50 x 100 envelopes (web and legs not drawn; M8 bolts not drawn)", "Quinn (12.4 design)", "detail CAD after the handoff"),
    ("`base_member_a` `base_member_b` `base_member_c`", "30-6060 drawn as solid 60 x 60 bars (no slots); T-nuts not drawn", "Quinn (12.4 design)", "detail CAD after the handoff"),
    ("`node_bracket_acute_a` `node_bracket_obtuse_a` `node_bracket_acute_b` `node_bracket_obtuse_b`",
     "printed CF-PC node wedges drawn as solid wedge envelopes (hollow 5 mm walls and web not drawn; M6 T-nuts not drawn)", "Quinn (12.4 design)", "detail CAD after the handoff"),
]
NOT_DRAWN = [   # T1: hazards, no solid; kept out of the Placeholders table (whose header reads "every solid")
    ("`gear_guard_1` `gear_guard_2` `gear_guard_3`", "mesh pinch points unguarded after the guard deletion; no drive-enable interlock",
     "Quinn (operating rule or guard at the build)", "handoff note to Sean (Systems Engineer 12.3 section 2)"),
]


def write_placeholders(sols):
    want = {}
    for p in POSES:
        for i, s in sols[p].items():
            base = s.get("copy_of") or i
            if base not in PLACE and base[-2:] in ("_a", "_b") and base[:-1] + "c" in PLACE:   # a, b rows of a c entry
                base = base[:-1] + "c"
            src = sols[p].get(base, s)
            if s["form"] in ("assumed_envelope", "base_part") or s.get("simplification") or src.get("simplification"):
                want.setdefault(base, set()).add(i)
    L = ["# Step 12.4 placeholders", "",
         "Every solid that is an ASSUMED envelope, a Step 7 base part or a declared simplification (rotated copies listed with their c row), "
         "plus the 12.3 items not drawn. List only; no design here (Detail 12.3 item 5).", "",
         "## Placeholders", "", "| Id | What it is | Owner | Proposed step |", "|---|---|---|---|"]
    miss = sorted(set(want) - set(PLACE))
    if miss:
        raise SystemExit(f"placeholders: no PLACE entry for {miss}")
    for b in sorted(want):
        what, own, step = PLACE[b]
        L.append(f"| {' '.join(f'`{x}`' for x in sorted(want[b] | {b}))} | {what} | {own} | {step} |")
    L += [f"| {a} | {b} | {c} | {d} |" for a, b, c, d in PLACE_EXTRA]
    L += ["", "## Not drawn (hazards)", "", "| Id | What it is | Owner | Proposed step |", "|---|---|---|---|"]
    L += [f"| {a} | {b} | {c} | {d} |" for a, b, c, d in NOT_DRAWN]
    L.append("")
    md = "\n".join(L)
    (HERE / "placeholders.md").write_text(md, encoding="utf-8")
    print("placeholders.md rows", len(want) + len(PLACE_EXTRA) + len(NOT_DRAWN), "prose words", prose_words(md))


def _summ(r):
    if r is None:
        return ""
    t = f"{r['class']} {r['verdict']}" + (f" {r['tag']}" if r.get("tag") else "")
    return t + (f", d {r['dist']:.2f}" if r.get("dist") is not None and r["dist"] >= 0 else "")


def change_note(pair, change, poses, o, n, new_ids, design_ids):
    dead = [x for x in pair if x in SP.DELETE or x in DELETED_EXTRA]
    if dead:
        why = "; ".join(f"{x} {SP.DELETE.get(x, 'deleted, Detail 12.3 R1 gate item 4')}" for x in dead)
        return f"{why}: pair gone. Owner: Quinn (12.3 deletion; no action)"
    new = [x for x in pair if x in new_ids]
    if new:
        return (f"new 12.3 part {', '.join(new)}; " + ("clash row inside the 10 mm prefilter" if change == "added" else "row changed")
                + (", verdict ok" if n and n["verdict"] == "ok" else f", {n and n['verdict']}") + ". Owner: Quinn (12.3 design)")
    sean = [x for x in pair if x.startswith(("descent_", "rail_"))]
    if change == "changed":
        what = []
        for f in ("class", "verdict", "tag"):
            if o.get(f) != n.get(f):
                what.append(f"{f} {o.get(f)} -> {n.get(f)}")
        why = ("design neighbour entry governs the pair" if set(pair) & design_ids else
               "capture_end raised 175 against the stack, +163 z_S against run 7 (stroke 600)" if poses == ["capture_end"] else "option B drop / stroke 600 geometry")
        return f"{'; '.join(what)}: {why}. Owner: " + ("Sean (descent / rail rows)" if sean else "Quinn (12.3 rebuild)")
    if set(pair) & design_ids:
        why = "re-tied by a 12.3 design row (rail cut to 850, descent arm under it, posts up to the raised pads, spigot in the seat)"
    elif "capture_end" in poses and len(poses) == 1:
        why = "capture_end parts raised 175 against the stack, +163 z_S against run 7 (stroke 600)"
    else:
        why = "option B: the stack dropped 12 against the fixed base_frame"
    side = "moved inside" if change == "added" else "moved outside"
    return (f"{why}; the pair {side} the 10 mm prefilter" + (f", verdict {n['verdict']}" if n else f" (run 7 {o['verdict']})")
            + ". Owner: " + ("Sean (descent / rail rows)" if sean else "Quinn (12.3 rebuild; no action)"))


def change_note_r1(pair, change, o, n, new_ids):
    dead = [x for x in pair if x in SP.DELETE or x in DELETED_EXTRA]
    if dead:
        return "; ".join(f"{x} {SP.DELETE.get(x, 'deleted')}" for x in dead) + ": pair gone. Owner: Quinn (12.4 deletion; no action)"
    new = [x for x in pair if x in new_ids]
    verdict = f", verdict {n['verdict']}" if n else (f" (R1 {o['verdict']})" if o else "")
    if new:
        own = owner_note(pair, n) if n and n.get("verdict") == "finding" else "Owner: Quinn (12.4 design)"
        return f"new or re-laid 12.4 part {', '.join(new)}{verdict}. {own}"
    if change == "changed":
        what = "; ".join(f"{f} {o.get(f)} -> {n.get(f)}" for f in ("class", "verdict", "tag") if o.get(f) != n.get(f))
        return f"{what}: R 290 / rail / travel geometry (Detail 12.4 R2). " + (owner_note(pair, n) if n["verdict"] == "finding" else "Owner: Quinn (12.4 rebuild; no action)")
    side = "moved inside" if change == "added" else "moved outside"
    return (f"R2 geometry (R 290, travel 625, stack +79.44): the pair {side} the 10 mm prefilter{verdict}. "
            + (owner_note(pair, n) if n and n["verdict"] == "finding" else "Owner: Quinn (12.4 rebuild; no action)"))


def changes_section_r1(sols):
    """Pairs added, removed, or changed in class, verdict or tag against out_r1/ (T12.4-9), collapsed over poses."""
    SP._delete14()   # 6b T3: the cause rule tests every DELETE id (design_12.4 delete list: base_frame, ring_ear_*, receiver_spigot)
    if not OUT_R1.is_dir():
        return ["", "## Changes from R1", "", "out_r1/ missing."]
    old = {p: {tuple(sorted(r["pair"])): r for r in json.loads((OUT_R1 / f"clash_{p}.json").read_text(encoding="utf-8"))["rows"]} for p in POSES}
    new = {p: {tuple(sorted(r["pair"])): r for r in j(f"clash_{p}.json")["rows"]} for p in POSES}
    new_ids = {i for p in POSES for i, s in sols[p].items() if s.get("revision") == "12.4"}
    g = {}
    for p in POSES:
        for k in old[p].keys() - new[p].keys():
            g.setdefault((k, "removed"), []).append(p)
        for k in new[p].keys() - old[p].keys():
            g.setdefault((k, "added"), []).append(p)
        for k in old[p].keys() & new[p].keys():
            if any(old[p][k].get(f) != new[p][k].get(f) for f in ("class", "verdict", "tag")):
                g.setdefault((k, "changed"), []).append(p)
    rows = sorted(((ch, k, ps) for (k, ch), ps in g.items()), key=lambda x: ({"removed": 0, "changed": 1, "added": 2}[x[0]], x[1]))
    cnt = {c: sum(1 for x in rows if x[0] == c) for c in ("removed", "changed", "added")}
    out = ["", "## Changes from R1", "",
           f"Pairs against `out_r1/` (R1 build, 08a1b2c), per pose, collapsed over poses: {cnt['removed']} removed, {cnt['changed']} changed in "
           f"class, verdict or tag, {cnt['added']} added. R1 and Rebuild give class, verdict, tag and distance at the first listed pose.", "",
           "| Poses | Pair | Change | R1 | Rebuild | Note |", "|---|---|---|---|---|---|"]
    for ch, k, ps in rows:
        o, n = old[ps[0]].get(k), new[ps[0]].get(k)
        pz = "all" if len(ps) == 5 else ", ".join(ps)
        out.append(f"| {pz} | {k[0]} / {k[1]} | {ch} | {_summ(o)} | {_summ(n)} | {change_note_r1(k, ch, o, n, new_ids)} |")
    return out


def changes_section(sols):
    """Pairs added, removed, or changed in class, verdict or tag against out_run7/ (T12.3-4), collapsed over poses."""
    if not OUT7.is_dir():
        return ["", "## Changes from run 7", "", "out_run7/ missing."]
    old = {p: {tuple(sorted(r["pair"])): r for r in json.loads((OUT7 / f"clash_{p}.json").read_text(encoding="utf-8"))["rows"]} for p in POSES}
    new = {p: {tuple(sorted(r["pair"])): r for r in j(f"clash_{p}.json")["rows"]} for p in POSES}
    design_ids = {d["id"] for d in SP.design_rows()}
    spec_ids = {r["id"] for sp in SP.load_inputs()[1].values() for r in sp["features"]}
    new_ids = (design_ids - spec_ids) | {i for p in POSES for i, s in sols[p].items() if s["form"] == "assumed_envelope" and s.get("revision") == SP.DESIGN_REV}
    g = {}
    for p in POSES:
        for k in old[p].keys() - new[p].keys():
            g.setdefault((k, "removed"), []).append(p)
        for k in new[p].keys() - old[p].keys():
            g.setdefault((k, "added"), []).append(p)
        for k in old[p].keys() & new[p].keys():
            if any(old[p][k].get(f) != new[p][k].get(f) for f in ("class", "verdict", "tag")):
                g.setdefault((k, "changed"), []).append(p)
    rows = []
    for (k, ch), ps in g.items():
        p0 = ps[0]
        o, n = old[p0].get(k), new[p0].get(k)
        rows.append((ch, k, ps, o, n))
    rows.sort(key=lambda x: ({"removed": 0, "changed": 1, "added": 2}[x[0]], x[1]))
    cnt = {c: sum(1 for x in rows if x[0] == c) for c in ("removed", "changed", "added")}
    out = ["", "## Changes from run 7", "",
           f"Pairs against `out_run7/` (run 7, aa7614d), per pose, collapsed over poses: {cnt['removed']} removed, {cnt['changed']} changed in "
           f"class, verdict or tag, {cnt['added']} added. Run 7 and Rebuild give class, verdict, tag and distance at the first listed pose.", "",
           "| Poses | Pair | Change | Run 7 | Rebuild | Note |", "|---|---|---|---|---|---|"]
    for ch, k, ps, o, n in rows:
        pz = "all" if len(ps) == 5 else ", ".join(ps)
        out.append(f"| {pz} | {k[0]} / {k[1]} | {ch} | {_summ(o)} | {_summ(n)} | {change_note(k, ch, ps, o, n, new_ids, design_ids)} |")
    return out


if __name__ == "__main__":
    sys.exit(main())
