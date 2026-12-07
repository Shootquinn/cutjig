"""Step 12.4 revision pass 6b: overlay and design-row edits. Reads the pre-6b state (ovl_R2_pre6b.yaml, rows_R2_pre6b.yaml),
writes overlay_keys_R2.yaml and design_rows_R2.yaml. Run from this folder: python patch_6b.py
  L5  guide.block_bolt_cbore 4.5 (M4 block-bolt heads counterbored in the printed flanges)
  T1  stand_node / node_bracket_* declared C (pad bears on the wedge tops)
  T5  2 mm steel floor pad under each member at its foot
  L4  node wedge box text
  User addition (2026-12-07): 3/4 in plywood sheet 914.4 x 914.4 x 19.05 under the base, loose on the floor; base bolted to it
      with M6 through-bolts into drop-in T-nuts in the member bottom slots; everything above the plywood raised 19.05 (with the
      pads, the datum A rises 21.05: jig.datum_a_above_floor 60 -> 81.05)."""
import math, pathlib
import numpy as np
import yaml

HERE = pathlib.Path(__file__).resolve().parent
SRC6 = "research/quinn/cr_scratch/step12.4_engineer_build.md Revision pass (6b)"
USER = "user addition to 6b (2026-12-07): base bolted to a 3/4 in plywood sheet 3 ft x 3 ft, loose on the floor, no floor anchors"

# ---------------------------------------------------------------- overlay
src = (HERE / "ovl_R2_pre6b.yaml").read_text(encoding="utf-8")
head = "".join(l for l in src.splitlines(True) if l.startswith("#"))
O = yaml.safe_load(src)
PLY = [914.4, 914.4, 19.05]
PAD = [210.0, 60.0, 2.0]
O["guide"]["block_bolt_cbore"] = {"value": 4.5, "unit": "mm",
    "source": "M4 SHCS head D 7, k 4 (ISO 4762) + 0.5: counterbore D 8 x 4.5 deep in the 10 printed flange on the HGH15CA face (4 per block, B 26 x C 26); "
              "uncounterbored the head reaches s 218, 9.10 from the screw surface (g_min 10); counterbored, the flange face s 222 governs at 10.00; "
              "Loftsman L5 (research/quinn/cr_scratch/step12.4_cross_review.md); " + SRC6, "status": "DERIVED"}
for b in ("top_bracket", "bottom_bracket"):
    O[b]["form"]["value"] = O[b]["form"]["value"].replace("heads counterbored)", "heads counterbored guide.block_bolt_cbore 4.5 deep in the flange)")
    O[b]["form"]["source"] = str(O[b]["form"]["source"]) + "; L5 counterbore depth, " + SRC6
O["base"]["floor_pad"] = {"value": PAD, "unit": "mm",
    "source": "steel shim plate 210 (along the member) x 60 x 2 under each base member, centred on its column (R - 105 to R + 105), clamped between the member "
              "and the plywood by the plywood bolts through it (base.plywood_bolts); a 2 mm steel shim washer at every other plywood bolt keeps the member "
              "straight over the 2 mm gap; Topologist T5 (research/quinn/cr_scratch/step12.4_cross_review.md); " + SRC6, "status": "DECLARED"}
# plywood sheet: square, rotation and centre chosen so the least edge margin of the base footprint is largest (DERIVED, below)
O["base"]["plywood"] = {"value": PLY, "unit": "mm", "source": "3/4 in plywood, 3 ft x 3 ft (914.4 x 914.4 x 19.05), loose on the floor; " + USER, "status": "DECLARED"}
fp = np.array(yaml.safe_load((HERE / "footprint_6b.yaml").read_text(encoding="utf-8"))["xy"])
best = None
for rot in np.arange(0.0, 90.0, 0.25):
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    u, w = fp @ [c, s], fp @ [-s, c]
    cu, cw = (u.max() + u.min()) / 2, (w.max() + w.min()) / 2
    mg = min(PLY[0] / 2 - (u.max() - cu), PLY[1] / 2 - (w.max() - cw))
    if best is None or mg > best[0] + 1e-9:
        best = (mg, rot, cu * c - cw * s, cu * s + cw * c)
MG, ROT, CX, CY = best
O["base"]["plywood_rot"] = {"value": round(float(ROT), 2), "unit": "deg",
    "source": f"sheet edge 1 at this angle from world +x; best of 0 to 90 deg in 0.25 steps for the least edge margin of the base footprint (members, wedges, foot plates, "
              f"gussets, column tubes, stand node, receiver placeholder; footprint_6b.yaml): {MG:.2f} (DERIVED, patch_6b.py); " + SRC6, "status": "DERIVED"}
O["base"]["plywood_centre"] = {"value": [round(float(CX), 2), round(float(CY), 2)], "unit": "mm",
    "source": "sheet centre (world x, y): the footprint extents centred in the sheet frame (patch_6b.py); " + SRC6, "status": "DERIVED"}
# plywood bolts: M6 through the sheet into drop-in T-nuts in the member bottom slot lines (t +-15)
ANG = {"A": 150.0, "B": 30.0, "C": 270.0}
st = []
for m in ("A", "B", "C"):
    for s_, ts in ((65.0, (15.0,)), (215.0, (-15.0,)), (290.0, (-15.0, 15.0)), (365.0, (15.0,))):
        st += [(m, s_, t_) for t_ in ts]
st += [("C", -85.0, 15.0), ("C", -145.0, -15.0), ("C", 0.0, -15.0), ("C", 0.0, 15.0)]   # C behind the hub; two under the stand node pad
bolts = []
for m, s_, t_ in st:
    th = math.radians(ANG[m])
    bolts.append([round(s_ * math.cos(th) - t_ * math.sin(th), 2), round(s_ * math.sin(th) + t_ * math.cos(th), 2)])
O["base"]["plywood_bolts"] = {"value": bolts, "unit": "mm",
    "source": f"{len(bolts)} x M6 (world x, y): per arm A, B, C at 65, 215, 290 (two, both slot lines) and 365 from the axis, slot lines alternating t +15 / -15; "
              "C behind the hub at 85 and 145; two at the hub under the stand node pad; " + SRC6, "status": "DECLARED"}
O["base"]["plywood_bolt"] = {"value": "M6 x 25 SHCS ISO 4762 8.8 from below, M6 fender washer 18 OD x 1.6 under the head, through hole 6.6, counterbore D 20 x 8 deep in the "
                                       "plywood underside (head and washer below flush, the sheet sits flat), drop-in T-nut M6 for 30-series slots in the member bottom slot; "
                                       "2 mm steel shim washer between member and plywood where no floor pad is under the bolt",
    "unit": "", "source": "length: 11.05 plywood above the counterbore + 1.6 washer + 2 pad or shim + 2.2 slot lip (ASSUMED, 30-series) + 4 T-nut (ASSUMED) = 20.85 to the "
                          "T-nut top; M6 x 25 leaves 4.15 past the nut in the slot; " + USER + "; " + SRC6, "status": "DECLARED"}
O.setdefault("jig", {})["datum_a_above_floor"] = {"value": 81.05, "unit": "mm",
    "source": "60 (30-6060 height) + base.floor_pad[2] 2 + base.plywood[2] 19.05: the base stands on the floor pads on the plywood; every part above the plywood rises 21.05 "
              "in z_S (z_A unchanged); " + USER + "; " + SRC6, "status": "DERIVED"}
fc = O["base"]["floor_contact"]
fc["value"] = ("the jig stands on a loose 3/4 in plywood sheet (base.plywood) on the floor, bolted to it (base.plywood_bolts); the base members bear on the plywood "
               "through three steel floor pads base.floor_pad (210 x 60 x 2), one under each member at its column's foot plate; the plywood bears on the floor; "
               "friction mu 0.3 (ASSUMED); no floor anchors, no levelling feet")
fc["source"] = str(fc["source"]) + "; T5 floor pads and the plywood sheet, " + SRC6
(HERE / "overlay_keys_R2.yaml").write_text(head + "# 6b: patch_6b.py (L5, T5, plywood)\n" + yaml.safe_dump(O, sort_keys=False, width=200, allow_unicode=True), encoding="utf-8")

# ---------------------------------------------------------------- design rows
src = (HERE / "rows_R2_pre6b.yaml").read_text(encoding="utf-8")
head = "".join(l for l in src.splitlines(True) if l.startswith("#"))
D = yaml.safe_load(src)
UNDER = "shop_floor + base.plywood[2] + base.floor_pad[2]"

def nb(r, i, why, cl="C"):
    r.setdefault("neighbours", []).append({"id": i, "class": cl, "g_min": 0, "source": f"design 12.4 6b: {why}"})

WEDGES = ("node_bracket_obtuse_a", "node_bracket_acute_a", "node_bracket_acute_b", "node_bracket_obtuse_b")
BOX = {"obtuse": "box 173.2 x 50 x 60 (2 x 100 sin 60 x 100 cos 60)", "acute": "box 100 x 86.6 x 60 (2 x 100 sin 30 x 100 cos 30)"}
for r in D["rows"]:
    i, role = r["id"], r.get("role")
    if r.get("z_rule", {}).get("z_min") == "shop_floor":   # members and wedges: bottom on the pads, on the plywood
        r["z_rule"]["z_min"] = UNDER
        r["keys"] = sorted(set(r["keys"]) | {"base.plywood", "base.floor_pad"})
        r["source"] = str(r["source"]) + f"; on the floor pads on the plywood (T5, user addition), {SRC6}"
    if i.startswith("node_bracket_"):
        kind = "obtuse" if "obtuse" in i else "acute"
        r["shape"] = r["shape"].split("; bbox [")[0] + f"; {BOX[kind]}"
        nb(r, "stand_node", "stand node pad bears on the wedge top (Topologist T1)")
    if role == "stand_node":
        for w in WEDGES:
            nb(r, w, "pad underside bears on the wedge top, coplanar with the member tops (Topologist T1)")
    if role == "base_member":
        nb(r, f"floor_pad_{i[-1]}", "member bottom on the floor pad (T5)")

def rect(s0, s1, t0, t1, k):
    rot = lambda s, t: [f"({s}) * cosd(jackscrew.angle[{k}]) - ({t}) * sind(jackscrew.angle[{k}])",
                        f"({s}) * sind(jackscrew.angle[{k}]) + ({t}) * cosd(jackscrew.angle[{k}])"]
    return [[rot(s0, t0), rot(s1, t0), rot(s1, t1), rot(s0, t1)]]

for x, k in (("a", 1), ("b", 0), ("c", 2)):
    D["rows"].append({
        "id": f"floor_pad_{x}", "sketch": "s2", "role": "other", "name": f"floor pad under base member {x.upper()} (steel shim)",
        "shape": "steel shim 210 x 60 x 2 under the member at the column foot (base.floor_pad), clamped by the plywood bolts through it",
        "kind": "plate", "axis": None, "projection": "rectangle",
        "keys": ["base.floor_pad", "base.plywood", "frame_upper.radius", "jackscrew.angle"],
        "moves": False, "chain": ["lateral"], "label": None, "sense": [], "revision": "12.4",
        "source": f"Topologist T5 (research/quinn/cr_scratch/step12.4_cross_review.md); {SRC6}", "status": "DECLARED",
        "neighbours": [{"id": f"base_member_{x}", "class": "C", "g_min": 0, "source": "design 12.4 6b: member bottom on the pad (T5)"},
                       {"id": "plywood_base", "class": "C", "g_min": 0, "source": "design 12.4 6b: pad on the plywood"}],
        "z_rule": {"z_min": "shop_floor + base.plywood[2]", "z_max": UNDER},
        "plan_poly": rect("frame_upper.radius - base.floor_pad[0] / 2", "frame_upper.radius + base.floor_pad[0] / 2",
                          "0 - base.floor_pad[1] / 2", "base.floor_pad[1] / 2", k)})

def sq(su, sw):
    return [f"base.plywood_centre[0] + ({su}) * cosd(base.plywood_rot) - ({sw}) * sind(base.plywood_rot)",
            f"base.plywood_centre[1] + ({su}) * sind(base.plywood_rot) + ({sw}) * cosd(base.plywood_rot)"]

h0, h1 = "base.plywood[0] / 2", "base.plywood[1] / 2"
D["rows"].append({
    "id": "plywood_base", "sketch": "s2", "role": "other", "name": "plywood base sheet (3/4 in, 3 ft square)",
    "shape": "3/4 in plywood 914.4 x 914.4 x 19.05 loose on the floor (base.plywood), turned base.plywood_rot about base.plywood_centre; base members bolted to it "
             "(base.plywood_bolts, base.plywood_bolt); role base_plate per the user addition, carried as `other` (base_plate is not a T12.3-4 (e) role)",
    "kind": "plate", "axis": None, "projection": "rectangle",
    "keys": ["base.plywood", "base.plywood_rot", "base.plywood_centre", "base.plywood_bolts", "base.plywood_bolt", "jig.datum_a_above_floor"],
    "moves": False, "chain": ["lateral"], "label": None, "sense": [], "revision": "12.4",
    "source": f"{USER}; {SRC6}", "status": "DECLARED",
    "neighbours": [{"id": f"floor_pad_{x}", "class": "C", "g_min": 0, "source": "design 12.4 6b: pad on the plywood"} for x in "abc"],
    "z_rule": {"z_min": "shop_floor", "z_max": "shop_floor + base.plywood[2]"},
    "plan_poly": [[sq(f"0 - {h0}", f"0 - {h1}"), sq(h0, f"0 - {h1}"), sq(h0, h1), sq(f"0 - {h0}", h1)]]})
(HERE / "design_rows_R2.yaml").write_text(head + "# 6b: patch_6b.py (T1, T5, L4, plywood)\n" + yaml.safe_dump(D, sort_keys=False, width=200, allow_unicode=True), encoding="utf-8")
print(f"plywood rot {ROT:.2f} deg centre ({CX:.2f}, {CY:.2f}) least margin {MG:.2f}; bolts {len(bolts)}; rows {len(D['rows'])}")
