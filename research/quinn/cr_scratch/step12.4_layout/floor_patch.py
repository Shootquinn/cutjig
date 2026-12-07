"""Step 12.4 Rerun: floor contact. Patches the candidate files back to the 8020 base after free_base.py:
overlay_keys_R2.yaml and design_rows_R2.yaml (free_base.py state) + the R2-7 base text and node-bracket rows (pre-free copies in
this folder: ovl_R2_pre_free.yaml, rows_R2_pre_free.yaml) + floor_base.json (paths, uplift, ballast).
Run after floor_base.py: python floor_patch.py
"""
import copy, json, math, pathlib, sys
import yaml

HERE = pathlib.Path(__file__).resolve().parent
OVL_F, ROWS_F = HERE / "overlay_keys_R2.yaml", HERE / "design_rows_R2.yaml"
PRE_O = yaml.safe_load((HERE / "ovl_R2_pre_free.yaml").read_text(encoding="utf-8"))
PRE_R = yaml.safe_load((HERE / "rows_R2_pre_free.yaml").read_text(encoding="utf-8"))
FB = json.loads((HERE / "floor_base.json").read_text(encoding="utf-8"))
SRC = ("research/quinn/cr_scratch/step12.4_engineer_build.md Rerun: floor contact (2026-12-07) "
       "(research/quinn/cr_scratch/step12.4_layout/floor_base.py)")
ovl_txt = OVL_F.read_text(encoding="utf-8")
if "Rerun: floor contact" in ovl_txt:
    sys.exit("floor_patch.py: candidate files already patched")
head_ovl = "".join(l for l in ovl_txt.splitlines(True) if l.startswith("#"))
O = yaml.safe_load(ovl_txt)

def leaf(value, unit, source, status, expr=None):
    d = {"value": value, "unit": unit, "source": source, "status": status}
    if expr:
        d["expr"] = expr
    return d

P_ = FB["paths"]
ring_n, ring_lo, stab_n, stab_lo = P_["ring_nom"][0], P_["ring_lo"][0], P_["stab_nom"][0], P_["stab_lo"][0]
wr, ws = P_["ring_nom"][1], P_["stab_nom"][1]

def chain_of(expr_val, k_frame):
    return 1 / (1 / (1000 * float(expr_val)) - 1 / float(k_frame))
X_r, X_s = chain_of(0.263241, 284.7), chain_of(0.386308, 556.5)     # bracket chain terms (3a2), as free_base.py
kfr = 1 / (1 / (1000 * ring_n) - 1 / X_r)
kfs = 1 / (1 / (1000 * stab_n) - 1 / X_s)
g_ = O["guide"]
g_["k_frame_ring"] = leaf(round(kfr, 2), "N/mm",
    f"series-equivalent of the frame on the floor at the lift carriage: the 3D jig FE (feet on the floor, compression-only, friction; load pair body / stand node) "
    f"gives ring-to-frame {ring_n} N/um at {wr} with the bracket chain {X_r:.1f} N/mm in it; k = 1 / (1 / {1000 * ring_n:.1f} - 1 / {X_r:.1f}); " + SRC, "DERIVED")
g_["k_frame_stab"] = leaf(round(kfs, 2), "N/mm",
    f"as k_frame_ring at the stabilizer carriage: 3D FE {stab_n} N/um at {ws}, chain {X_s:.1f} N/mm; " + SRC, "DERIVED")
for k, n, lo, w in (("stiffness_ring_frame", ring_n, ring_lo, wr), ("stiffness_stabilizer_frame", stab_n, stab_lo, ws)):
    g_[k]["value"] = n
    g_[k]["source"] = (f"{'ring' if 'ring' in k else 'stabilizer'}-to-frame, jig on the floor (no anchors), 30-6060 star with printed node wedges, worst pose {w}; "
                       f"low band {lo} (bracket chain low, node joints x0.3, member J x0.5, floor contact x0.3); requirement stabilizer.stiffness_min 0.143; " + SRC)

LF = FB["least_foot"]
BAL = FB["ballast_kg"]
D0 = FB["detail"]["ring_nom_load"]
fu = O["frame_upper"]
fu["foot"] = leaf("all three columns on identical feet on their base member's centreline: steel plate frame_upper.foot_plate_y (along) x frame_upper.foot_plate_x "
                  "(across) x 10, 8 x M8 at +-60, +-90 along in the member's top slot lines (+-profile.slot_offset); two printed CF-PC gussets (base.foot_gusset) "
                  "on the column side faces, legs on the plate; the arm bottom under the plate bears on the floor; no floor anchors", "", SRC, "DECLARED")
fu["foot_plate_x"] = copy.deepcopy(PRE_O["frame_upper"]["foot_plate_x"])
fu["foot_plate_x"]["source"] = "across the member: carries the two printed foot gussets at |t| base.foot_gusset_t (was 90; 210 at R2-7); " + SRC
fu["foot_bolt_slot_x"] = copy.deepcopy(PRE_O["frame_upper"]["foot_bolt_slot_x"])
fu["foot_krot"] = copy.deepcopy(PRE_O["frame_upper"]["foot_krot"])
fu["foot_krot"]["source"] = ("NO ROLE since Rerun: floor contact (the foot on the arm and the floor are in the 3D FE, floor_base.py); "
                             "values are the R2-7 anchored-grillage numbers, not read by the build; " + SRC)
fu["foot_krot"]["status"] = "DERIVED"
ANG = {"a": 150.0, "b": 30.0, "c": 270.0}
R = float(fu["radius"]["value"])
for c, th in ANG.items():
    t_ = math.radians(th)
    er, et = (math.cos(t_), math.sin(t_)), (-math.sin(t_), math.cos(t_))
    pts = [[round((R + a) * er[i] + t * et[i], 3) for i in (0, 1)] for a in (-90, -60, 60, 90) for t in (-15.0, 15.0)]
    fu[f"foot_bolts_{c}"] = leaf(pts, "mm", f"column {c} foot bolts, world (x, y): +-60, +-90 along the radial about the column centre (R {R:g}), "
                                 "in the member top slot lines +-profile.slot_offset (M8 roll-in T-nuts); " + SRC, "DERIVED")

b_old = O["base"]
B = {}
B["layout"] = copy.deepcopy(PRE_O["base"]["layout"])
B["layout"]["value"] = ("star: member C (30-6060) along column c's radial from base.node_member_back beyond the drill axis out to base.member_end_r, continuous "
                        "through the node under the axis; members A, B on the radials of columns a, b, 30 deg mitre against C's side faces at the node, two "
                        "printed CF-PC wedge brackets per joint; each column on its member's centreline on an identical foot with two printed CF-PC gussets; "
                        "the jig stands on the floor under its own weight, no floor anchors (bottom open, Design Notes 28)")
B["layout"]["source"] = SRC + "; R2-7 plan and members unchanged"
for k in ("member_end_r", "node_bracket_leg", "node_member_back", "node_brackets", "node_bracket_material"):
    B[k] = copy.deepcopy(PRE_O["base"][k])
B["stand_node"] = copy.deepcopy(PRE_O["base"]["stand_node"])
B["stand_node"]["value"] = ("member C top face under the drill axis: steel pad base.stand_node_size bolted with M6 roll-in T-nuts into C's two top slots (x +-15) "
                            "and the A, B top slots inside r 100; the collet stand (Sean, placeholder) bolts to the pad")
for k in ("stand_node_size", "stand_node_tol", "foot_gusset", "foot_gusset_material", "foot_gusset_print_orientation", "foot_gusset_s", "foot_gusset_t",
          "foot_gusset_height"):
    B[k] = copy.deepcopy(b_old[k])
    B[k]["source"] = str(B[k]["source"]).replace("Amendment: free-standing (2026-12-07) (research/quinn/cr_scratch/step12.4_layout/free_base.py)", "") + "; " + SRC
B["stand_node_size"]["source"] = "pad 120 x 120 x 8 steel, bolted (was welded in the free_base.py SHS star); " + SRC
B["foot_gusset"]["value"] = ("two printed CF-PC gussets per column, one on each side face of the column tube: vertical leg 2 x M8 through the tube, horizontal leg "
                             "2 x M8 through the foot plate overhang (outside the 60 member), nuts under the plate; web between; not counted in the stiffness")
B["node_bracket_print_orientation"] = leaf("side face on the bed: the 60 member height along printer Z; both legs and the wedge web lie in the layer plane, "
                                           "so the node moment loads the layers in plane", "", "R2-7 node-bracket text (base.node_brackets); " + SRC, "DECLARED")
B["floor_contact"] = leaf("the jig stands on the floor: the bottom face of each base member under its column's foot plate (210 along) bears on the floor, "
                          "compression-only, preloaded by the jig weight; friction mu 0.3 (ASSUMED) laterally; no anchors, no levelling feet", "", SRC, "DECLARED")
hull = (R + 90.0) * 0.5
B["footprint_tip_edge"] = leaf(round(hull, 2), "mm", "least distance from the drill axis to the hull of the outer foot contact points (R + 90 on each radial): "
                               "(frame_upper.radius + 90) x cos 60", "DERIVED", "(frame_upper.radius + 90) * 0.5")
pre = D0["preload_foot_N"]
B["uplift_check"] = leaf(f"least foot load {LF['least_foot_N']:.1f} N (foot {LF['least_foot']}, {LF['case'][0]} path, {LF['case'][2]}, side load at "
                         f"{LF['least_foot_theta']} deg) under the jig weight and the 100 N design side load; no foot lifts"
                         + (f" with {BAL:g} kg ballast on the stand node" if BAL else "") + "; the outer contact points of a foot may unload (active set; "
                         "the secant stiffness at 100 N carries it)", "",
                         f"preload per foot (N) {pre}; mass {FB['mass_kg']['total']:.1f} kg DERIVED lower bound (no core, printed parts or fasteners); friction "
                         f"mu 0.3: feet that slip under the side load (friction mu N carried, in the model) {FB['slipping_feet'] or 'none'}; " + SRC, "DERIVED")
if BAL:
    B["ballast"] = leaf(BAL, "kg", "steel ballast on the stand node pad to keep every foot contact in compression; " + SRC, "DERIVED")
B["spare_extrusion"] = leaf("not used: the 30-6060 star on the floor meets 0.143 at the low band without triangulation; spares 1 x 600, 5 x 455 (DECLARED) "
                            "stay in stock", "", SRC, "DECLARED")
O["base"] = B
O["bolt_down"]["method"]["value"] = "free-standing: the jig rests on the floor under its own weight (base.floor_contact); no floor anchors"
O["bolt_down"]["method"]["source"] = SRC

def clean(o):
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if hasattr(o, "item"):
        return o.item()
    return o
OVL_F.write_text(head_ovl + "# Rerun: floor contact (2026-12-07): floor_patch.py\n" + yaml.safe_dump(clean(O), sort_keys=False, width=200, allow_unicode=True),
                 encoding="utf-8")

# ---------------------------------------------------------------- design rows
rows_txt = ROWS_F.read_text(encoding="utf-8")
head_rows = "".join(l for l in rows_txt.splitlines(True) if l.startswith("#"))
D = yaml.safe_load(rows_txt)
pre = {d["id"]: d for d in PRE_R["rows"]}
out = []
for d in D["rows"]:
    i = d["id"]
    if i.startswith("foot_flange_"):
        continue
    if d.get("neighbours"):
        d["neighbours"] = [n for n in d["neighbours"] if not str(n["id"]).startswith("foot_flange")]
    if d.get("role") == "base_member":
        p = pre[i]
        for k in ("name", "shape"):
            d[k] = p[k]
        d["keys"] = sorted(set(p["keys"]) | {"profile.slot_offset"})
        d.pop("bolt_line", None)
        d["source"] = SRC + "; R2-7 member"
        d["neighbours"] = [n for n in d["neighbours"] if n["id"] != "stand_node"] + [
            {"id": "stand_node", "class": "C", "g_min": 0, "source": "design 12.4 floor contact: pad bolted on the node tops"}]
        d["neighbours"] += [n for n in pre.get(i, {}).get("neighbours", []) if str(n["id"]).startswith("node_bracket")]
    if i.startswith("foot_plate_"):
        x = i[-1]
        d["shape"] = (f"steel 210 x 210 x 10 on base member {x.upper()}'s top, 8 x M8 roll-in T-nuts in the member top slots at +-60, +-90 along "
                      "(frame_upper.foot_bolts_" + x + "); column tube welded on; two printed gussets on it; no floor anchors")
        d["keys"] = sorted((set(d["keys"]) - {"base.foot_bolt_line"}) | {"profile.slot_offset"})
        d["source"] = SRC
    if i == "stand_node":
        d["name"] = "stand node pad (bolted)"
        d["shape"] = ("steel pad 120 x 120 x 8 bolted with M6 roll-in T-nuts across the node tops under the drill axis (base.stand_node); "
                      "the collet stand bolts to it")
        d["neighbours"] = [{**n, "source": n["source"].replace("welded", "bolted").replace("free-standing", "floor contact")} for n in d["neighbours"]]
        d["source"] = SRC
    if i.startswith("foot_gusset_"):
        d["source"] = SRC
    out.append(d)
for i in ("node_bracket_obtuse_a", "node_bracket_acute_a", "node_bracket_acute_b", "node_bracket_obtuse_b"):
    nb_ = copy.deepcopy(pre[i])
    nb_["print_orientation"] = "base.node_bracket_print_orientation"
    nb_["source"] = SRC + "; R2-7 node wedge"
    out.append(nb_)
D["rows"] = out
ROWS_F.write_text(head_rows + "# Rerun: floor contact (2026-12-07): floor_patch.py\n" + yaml.safe_dump(clean(D), sort_keys=False, width=200, allow_unicode=True),
                  encoding="utf-8")
print("rows", len(out), "delete", len(D["delete"]), "; k_frame_ring", round(kfr, 2), "k_frame_stab", round(kfs, 2))
