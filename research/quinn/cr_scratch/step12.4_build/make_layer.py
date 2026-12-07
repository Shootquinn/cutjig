"""Step 12.4 sub-step 4: write the build layer from the Engineer's candidate files.

  research/quinn/cr_scratch/step12.4_layout/overlay_keys_R2.yaml -> research/quinn/sketch3d/proposed_overlay_12.4.yaml
  research/quinn/cr_scratch/step12.4_layout/design_rows_R2.yaml  -> research/quinn/sketch3d/design_12.4.yaml

Fixes applied on the way (build record, Corrections):
  - replace_z_only rows become full copies of the 12.3 row with the new z_rule;
  - `bodies` rows get a top-level plan_poly (all body polys) and an envelope z_rule (lowest z_min, highest z_max);
  - bottom bracket: the 3a crank body becomes the R2-8 torsion box (s body_s[0] to the block face, t +-half_width,
    z carriage centre - flange_half - box_down to carriage centre + stab_carriage_span / 2 + box_up);
  - top bracket: the feet run bottom_bracket-style 10 down into the flange band so feet and flange share a face;
  - delete reasons normalised to the two allowed strings;
  - 6b Y1: bottom-bracket torsion box built hollow (three `void` bodies cut from the fused solid).
"""
import copy, pathlib, sys
import yaml

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SK = ROOT / "docs" / "sketches"
sys.path.insert(0, str(SK))
import check_stack as C  # noqa: E402
import sketch_loader as L  # noqa: E402

LAY = ROOT / "research/quinn/cr_scratch/step12.4_layout"
S3D = ROOT / "research/quinn/sketch3d"
OVL_IN, ROWS_IN = LAY / "overlay_keys_R2.yaml", LAY / "design_rows_R2.yaml"
OVL_OUT, ROWS_OUT = S3D / "proposed_overlay_12.4.yaml", S3D / "design_12.4.yaml"
R2_REASON, SEAT_REASON = "superseded, Detail 12.4 R2", "deleted, Design Notes 28"
TOP_FOOT_DROP = 10.0

ovl_txt = OVL_IN.read_text(encoding="utf-8")
LUG_SRC = ("research/quinn/cr_scratch/step12.4_engineer_build.md Corrections (park-pin lug clears top_bracket_a: the 3a2 bracket at R 290 "
           "overlapped the R1 lug by 19560 mm3 at every pose; lug foot moved to a web outboard of the bracket, leg kept on the pin path)")
LUG = {"park_pin": {
    "lug_leg_s_in": {"value": 242.0, "unit": "mm", "source": "hanging leg s 242 to park_pin.lug_s_out: top_bracket_a block face s 232 + g 10; " + LUG_SRC, "status": "DECLARED"},
    "lug_web_t": {"value": [-70.0, -90.0], "unit": "mm", "source": "web and foot strip t -70 to -90 over s park_pin.lug_s_in to park_pin.lug_s_out: top_bracket_a t -59.7 - g 10; "
                  "2 x M8 into the ring at (s 205, t -75) and (205, -85), r 218.2 and 222.0 inside the ring r 262; " + LUG_SRC, "status": "DECLARED"},
    "lug_mass": {"value": 0.8, "unit": "kg", "source": "moving, in W: steel 7850 kg/m3 x (web 79 x 20 x 40 + leg 32 x 30 x 40) mm3 = 0.80 (was 0.42); " + LUG_SRC, "status": "DERIVED"}}}
OV = yaml.safe_load(ovl_txt)
OV.setdefault("park_pin", {}).update(LUG["park_pin"])
kb = OV["bottom_bracket"]["k_blades"]
kb["expr"] = f"{kb['value']} * printed.E_xy / 2600"
kb["source"] = (str(kb["source"]) + "; scales with printed.E_xy (value at E_xy 2600, r2_layout.py), so the stabilizer path expr reads the printed "
                "modulus (T12.4-7)")
OVL_OUT.write_text("# Step 12.4 overlay (layer after proposed_overlay_12.3.yaml; last wins). Written by make_layer.py from "
                   "research/quinn/cr_scratch/step12.4_layout/overlay_keys_R2.yaml plus the park-pin lug keys and the k_blades expr." + chr(10)
                   + yaml.safe_dump(OV, sort_keys=False, width=200, allow_unicode=True), encoding="utf-8")

P = L.Params()
P.leaves = {**P.leaves, **L.flatten(L.load_yaml(S3D / "proposed_overlay_12.3.yaml")), **L.flatten(L.load_yaml(OVL_OUT))}
NAMES = {"tip": 0.0, "shop_floor": C.from_shop_floor(0, P)}

def ev(e):
    return float(C.eval_expr(e, P, NAMES))

d13 = {r["id"]: r for r in (L.load_yaml(S3D / "design_12.3.yaml").get("rows") or [])}
D = yaml.safe_load(ROWS_IN.read_text(encoding="utf-8"))
head = "".join(l for l in ROWS_IN.read_text(encoding="utf-8").splitlines(True) if l.startswith("#"))

def rot(s, t, i):
    return [f"({s}) * cosd(jackscrew.angle[{i}]) - ({t}) * sind(jackscrew.angle[{i}])", f"({s}) * sind(jackscrew.angle[{i}]) + ({t}) * cosd(jackscrew.angle[{i}])"]

def rect(s0, s1, t0, t1, i):
    return [[rot(s0, t0, i), rot(s1, t0, i), rot(s1, t1, i), rot(s0, t1, i)]]

COLS = {"a": 1, "b": 0, "c": 2}
out = []
for r in D["rows"]:
    r = copy.deepcopy(r)
    if r.pop("replace_z_only", False):
        base = copy.deepcopy(d13[r["id"]])
        base.update({k: v for k, v in r.items() if k not in ("note",)})
        base["source"] = r["source"] + "; 12.3 row geometry kept, z_rule replaced (" + r.get("note", "") + ")"
        r = base
    x = r["id"][-1] if r["id"][-2:-1] == "_" else None
    if r.get("role") == "bottom_bracket":
        i = COLS[x]
        cc = "tip + stabilizer.position_above_tip - guide.stab_hang_offset"
        box_top = f"{cc} + guide.stab_carriage_span / 2 + bottom_bracket.box_up"
        feet_bot = "tip + stabilizer.position_above_tip - stabilizer.ring_thickness / 2 - camera.body[2] - guide.stack_clear"
        face = "frame_upper.radius - profile.width / 2 - guide.carriage_height"
        bodies = {b["part"]: b for b in r["bodies"]}
        r["bodies"] = [
            {"part": "torsion box and flange", "plan_poly": rect("bottom_bracket.body_s[0]", face, "0 - bottom_bracket.half_width", "bottom_bracket.half_width", i),
             "z_rule": {"z_min": f"{cc} - bottom_bracket.flange_half - bottom_bracket.box_down", "z_max": box_top}},
            {"part": "body", "plan_poly": bodies["body"]["plan_poly"], "z_rule": {"z_min": box_top, "z_max": feet_bot}},
            bodies["feet (camera notch)"]]
        # 6b Y1: the torsion box hollow: 12 walls (bottom_bracket.box_wall) and the three 6 t-z diaphragms (bottom_bracket.diaphragms,
        # the gussets); the diaphragm at 222 merges with the 10 flange (s 222 to the block face). Three closed cells, cut from the box.
        zb0 = f"{cc} - bottom_bracket.flange_half - bottom_bracket.box_down + bottom_bracket.box_wall"
        zb1 = f"{box_top} - bottom_bracket.box_wall"
        tw = "bottom_bracket.half_width - bottom_bracket.box_wall"
        cells = [("bottom_bracket.body_s[0] + bottom_bracket.box_wall", "bottom_bracket.diaphragms[0] - 3"),
                 ("bottom_bracket.diaphragms[0] + 3", "bottom_bracket.diaphragms[1] - 3"),
                 ("bottom_bracket.diaphragms[1] + 3", "bottom_bracket.diaphragms[2] - 3")]
        for k, (s0, s1) in enumerate(cells, 1):
            r["bodies"].append({"part": f"torsion box cell {k} (void)", "void": True, "plan_poly": rect(s0, s1, f"0 - ({tw})", tw, i),
                                "z_rule": {"z_min": zb0, "z_max": zb1}})
        r["keys"] = sorted(set(r["keys"]) | {"bottom_bracket.box_wall", "bottom_bracket.diaphragms"})
        r["keys"] = sorted(set(r["keys"]) | {"bottom_bracket.box_up", "bottom_bracket.box_down", "guide.stab_carriage_span"})
        r["shape"] = ("printed CF-PC (bottom_bracket.form): hollow torsion box s bottom_bracket.body_s[0] to the block face, t +-half_width, from box_down "
                      "below the flange to box_up above the carriage pair, walls bottom_bracket.box_wall 12, three 6 t-z diaphragms at "
                      "bottom_bracket.diaphragms (the gussets, three closed cells); body box up to two feet beside the camera with radial blades")
    if r.get("role") == "top_bracket":
        for b in r["bodies"]:
            if b["part"].startswith("feet"):
                b["z_rule"]["z_min"] = f"{b['z_rule']['z_min']} - {TOP_FOOT_DROP:g}"
                b["part"] += f" (run {TOP_FOOT_DROP:g} down into the flange band: face contact with the flange and bar)"
    if r.get("bodies"):
        solid_b = [b for b in r["bodies"] if not b.get("void")]
        r["plan_poly"] = [poly for b in solid_b for poly in b["plan_poly"]]
        zmin = min((b["z_rule"]["z_min"] for b in solid_b), key=ev)
        zmax = max((b["z_rule"]["z_max"] for b in solid_b), key=ev)
        r["z_rule"] = {"z_min": zmin, "z_max": zmax}
    if r.get("role") == "bottom_bracket":
        for b in r["bodies"]:
            for poly in b["plan_poly"]:
                for v in poly:
                    v[0], v[1] = (q.replace("camera.body[1] / 2", "camera.body[0] / 2") for q in v)
    if "shape" in r and "PETG" in str(r["shape"]):
        r["shape"] = r["shape"].replace("printed PETG", "printed CF-PC")
    out.append(r)
# foot flange bars: one row per bar (the two bars sit either side of the arm, so one row would export as two solids, T3D-5)
split = []
for r in out:
    if r["id"].startswith("foot_flange_") and len(r.get("bodies") or []) == 2:
        x = r["id"][-1]
        for side, body in zip("lr", r["bodies"]):
            q = copy.deepcopy(r)
            q["id"] = f"foot_flange_{side}_{x}"
            q.pop("bodies")
            q["plan_poly"], q["z_rule"] = body["plan_poly"], body["z_rule"]
            q["shape"] = f"steel flat bar 210 x 75 x 10 ({body['part']}) welded to the arm side face, top flush with the arm top (base.foot_flange)"
            split.append(q)
    else:
        split.append(r)
out = split
for r in out:
    nbs = []
    for n in r.get("neighbours") or []:
        if str(n.get("id", "")).startswith("foot_flange_") and len(n["id"]) == len("foot_flange_a"):
            nbs += [{**n, "id": f"foot_flange_{side}_{n['id'][-1]}"} for side in "lr"]
        else:
            nbs.append(n)
    if r.get("neighbours") is not None:
        r["neighbours"] = nbs
# park-pin lug (s6 row replaced): web outboard of top_bracket_a, leg on the pin path
s6 = {f["id"]: f for f in L.load_spec(SK / "s6_spec.yaml")["features"]}
lug = copy.deepcopy(s6["park_pin_lug"])
lug.update(sketch="s6", role="other", revision="12.4", source=LUG_SRC, status="DECLARED",
           shape="steel lug under the ring at member a: web and foot strip t park_pin.lug_web_t over s park_pin.lug_s_in to park_pin.lug_s_out, "
                 "40 deep, 2 x M8 into the ring; hanging leg t park_pin.lug_t_in to the web over s park_pin.lug_leg_s_in to park_pin.lug_s_out with "
                 "the D16.5 pin hole across s at t -50",
           keys=sorted(set(lug["keys"]) | {"park_pin.lug_leg_s_in", "park_pin.lug_web_t"}),
           plan_poly=rect("park_pin.lug_s_in", "park_pin.lug_s_out", "park_pin.lug_web_t[1]", "park_pin.lug_web_t[0]", 1)
                     + rect("park_pin.lug_leg_s_in", "park_pin.lug_s_out", "park_pin.lug_web_t[0]", "park_pin.lug_t_in", 1))
lug.pop("axes", None)
lug["neighbours"] = [n for n in lug.get("neighbours") or []] + [
    {"id": "top_bracket_a", "class": "G", "g_min": 10, "source": "design 12.4: web t -70 vs bracket t -59.7; leg s 242 vs block face s 232"}]
out.append(lug)
D["rows"] = out
for e in D["delete"]:
    if e["reason"] not in (R2_REASON, SEAT_REASON):
        e["reason"] = SEAT_REASON if e["id"].startswith("receiver_") else R2_REASON
ROWS_OUT.write_text(head + "# Build layer: written by research/quinn/cr_scratch/step12.4_build/make_layer.py\n"
                    + yaml.safe_dump(D, sort_keys=False, width=200, allow_unicode=True), encoding="utf-8")
bb = {}
for r in out:
    if r.get("printed"):
        xs = [ev(v[0]) for poly in r["plan_poly"] for v in poly]; ys = [ev(v[1]) for poly in r["plan_poly"] for v in poly]
        bb[r["id"]] = (round(max(xs) - min(xs), 1), round(max(ys) - min(ys), 1), round(ev(r["z_rule"]["z_max"]) - ev(r["z_rule"]["z_min"]), 1))
print("rows", len(out), "delete", len(D["delete"]))
print("printed world bbox (x, y, z):", bb)
