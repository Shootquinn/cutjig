"""Step 12.3 2b: overlay key block for the PVC hanger, evaluated through sketch_loader / check_stack, and checked with the
signed suite's T12.3-3 failure function (acceptance line expected absent). Writes overlay_keys_candidate.yaml (input for
the sub-step 4 overlay; not the overlay). Last line: SENTINEL overlay_keys.py done.
"""
import json, os, sys
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "docs", "sketches"))
sys.path.insert(0, os.path.join(ROOT, "research", "quinn", "sketch3d"))
import check_stack as C      # noqa: E402
import sketch_loader as SL   # noqa: E402

J = json.load(open(os.path.join(HERE, "hanger_pvc.json")))
G, S, Mm = J["geometry"], J["stiffness"], J["mass"]
DES = "research/quinn/cr_scratch/step12.3_hanger_design.md"
SMIN_PLACEHOLDER = 0.10
A_TERM = "hanger.youngs_modulus * pi * (hanger.strut_od - hanger.strut_wall) * hanger.strut_wall"
K_EXPR = (f"3 / (hanger.pipe_length / ({A_TERM}) + 2 / (hanger.stiffness_joints * 1000)) * hanger.strut_horizontal * "
          f"hanger.strut_horizontal / (hanger.strut_length * hanger.strut_length) / 1000 * hanger.roller_plane_factor")


def leaf(value, unit, source, status, expr=None):
    d = {"value": value, "unit": unit, "source": source, "status": status}
    if expr:
        d["expr"] = expr
    return d


def r(x, n=4):
    return float(round(x, n))


keys = {
    "hanger.form": leaf("hexapod: six 1 in Sch 80 PVC pipe struts, three top nodes on the ring underside under the lobes (pinion.angle, r hanger.top_node_r), three bottom nodes on the node blocks on the stabilizer top (stabilizer.roller_angle, r hanger.bottom_node_r); one printed PLA Y per node takes the two pipe ends in bonded sockets and bolts to the node with 2 x M8; no mid-span ring", "", f"Design Notes 26 (human, 2026-12-06); {DES} 2", "DECLARED"),
    "hanger.strut_od": leaf(33.40, "mm", "ASTM D1785 1 in Sch 80 OD 1.315 in (Detail 12.3 item 3; engineeringtoolbox D1785 table)", "DECLARED"),
    "hanger.strut_wall": leaf(4.55, "mm", "ASTM D1785 1 in Sch 80 min wall 0.179 in (as strut_od)", "DECLARED"),
    "hanger.youngs_modulus": leaf(2758, "N/mm2", "PVC 1120, ASTM D1784 cell class 12454 min tensile modulus 400,000 psi; NOT CONFIRMED against a datasheet", "DECLARED"),
    "hanger.pipe_density": leaf(1.40e-6, "kg/mm3", "PVC 1120 1.40 g/cm3 (D1784 class)", "DECLARED"),
    "hanger.y_socket_bottom_top": leaf(G["d_sb_top"], "mm", f"node point to socket bottom along the strut, top Y: bores 33.8 + web 3 apart at the {G['included_top_deg']:.2f} deg included angle ({DES} 2)", "DERIVED"),
    "hanger.y_socket_bottom_bottom": leaf(G["d_sb_bottom"], "mm", f"as top, bottom Y, included angle {G['included_bottom_deg']:.2f} deg ({DES} 2)", "DERIVED"),
    "hanger.y_socket_depth": leaf(45, "mm", f"bonded socket depth, 1.35 OD ({DES} 2)", "DECLARED"),
    "hanger.y_socket_bore": leaf(33.8, "mm", f"pipe OD + 0.40 bond gap ({DES} 2)", "DECLARED"),
    "hanger.y_socket_od": leaf(45.8, "mm", f"bore + 2 x 6 wall; the Y arm radius 22.9 about each strut axis ({DES} 2)", "DECLARED"),
    "hanger.length_adjust": leaf(3, "mm", f"pipe seat gap per socket at nominal; +-3 per end, +-6 per strut ({DES} 4 (vi))", "DECLARED"),
    "hanger.pipe_length": leaf(r(G["pipe_nominal"], 3), "mm", "socket bottom to socket bottom along the strut (nominal pipe seat)", "DERIVED",
                               "hanger.strut_length - hanger.y_socket_bottom_top - hanger.y_socket_bottom_bottom"),
    "hanger.mass": leaf(r(Mm["pvc"], 4), "kg", "six PVC pipes cut to hanger.pipe_length - 2 hanger.length_adjust, PVC 1.40 g/cm3; in W", "DERIVED",
                        "hanger.strut_count * pi * (hanger.strut_od - hanger.strut_wall) * hanger.strut_wall * (hanger.pipe_length - 2 * hanger.length_adjust) * hanger.pipe_density"),
    "hanger.end_fitting": leaf("printed PLA Y per node, 100 % infill, printed with the strut plane on the bed; two sockets bore 33.8 x 45 deep, wall 6; pipe bonded with 2-part structural epoxy (abraded) plus one M5 8.8 cross bolt per socket, match-drilled after squaring; 5 x 24 x 46 steel nut plate captured 8 above the node face, 2 x M8 8.8 to the node, snug (no preload credit)", "", f"{DES} 2", "DECLARED"),
    "hanger.end_fitting_mass": leaf(r(Mm["y_pla"] + 12 * 0.008, 3), "kg", f"six PLA Ys (Monte Carlo volume, top {Mm['y_top_cm3']:.0f} cm3, bottom {Mm['y_bottom_cm3']:.0f} cm3, 1.24 g/cm3) + 12 M5 cross bolts; in W ({DES} 5)", "DERIVED"),
    "hanger.top_node_mass": leaf(0.30, "kg", f"3 nut plates + 6 M8 sets at the top nodes; steel top-node blocks and clevis cheeks deleted; in W ({DES} 5)", "DERIVED"),
    "hanger.node_bolt": leaf("2 x M8 8.8 per node; top: M8 x 30 down through the ring at (r 235, t +-12) with nyloc nut... into the captured nut plate, head on the ring top; bottom: M8 x 60 up through the stabilizer ring and node block at (r 128, r 152, t 0) into the captured nut plate", "", f"{DES} 2; ruling R-b (modelled)", "DECLARED"),
    "hanger.stiffness_joints": leaf(r(S["stiffness_joints_N_per_um"], 3), "N/um", f"per joint end, mean of top and bottom Y: socket, bond, PLA arm and hub, clamp layer, bolts in series (textbook estimates on DECLARED dimensions; {DES} 4 (i))", "DERIVED"),
    "hanger.roller_plane_factor": leaf(r(S["roller_plane_factor"], 4), "", "six-DOF hexapod (stabilizer tilt) over 3 k (h/L)^2, load at the roller plane 30 below the bottom-node plane; frame check equal within 0.01 %", "DERIVED"),
    "hanger.ring_stiffness_gain": leaf(r(S["ring_gain"], 5), "", "3D frame, pinned nodes, 3/4 in Sch 80 PVC hexagon at mid height, rigid ring joints: 1.0000 (fixed nodes 1.042)", "DERIVED"),
    "hanger.ring_fitted": leaf(False, "", f"ring adds no lateral stiffness (gain 1.0000) and buckling margin without it is 16.8 ({DES} 3)", "DERIVED"),
    "hanger.stiffness_struts": leaf(None, "N/um", "3 E A / L sin^2, struts only over the full node-to-node length, pinned ideal joints (PVC)", "DERIVED",
                                    "3 * hanger.youngs_modulus * pi * (hanger.strut_od - hanger.strut_wall) * hanger.strut_wall / hanger.strut_length * hanger.strut_horizontal * hanger.strut_horizontal / (hanger.strut_length * hanger.strut_length) / 1000"),
    "hanger.stiffness_lateral": leaf(None, "N/um", f"hexapod lateral stiffness at the roller plane, no ring: 3 k_strut (h / L)^2 x roller_plane_factor, 1 / k_strut = pipe_length / (E A) + 2 / stiffness_joints ({DES} 4 (i))", "DERIVED", K_EXPR),
    "hanger.stiffness_lateral_ring": leaf(None, "N/um", f"as stiffness_lateral x ring_stiffness_gain ({DES} 4 (i))", "DERIVED", K_EXPR + " * hanger.ring_stiffness_gain"),
    "stabilizer.stiffness_min": leaf(SMIN_PLACEHOLDER, "N/um", "PLACEHOLDER: the orchestrator replaces it with the Systems Engineer's k_min (step12.3_systems_engineer.md); keep it unequal to hanger.stiffness_lateral and re-set hanger.residual_stiffness_min", "ASSUMED"),
    "hanger.residual_stiffness_min": leaf(None, "N/um", "series requirement on the rest of the chain; recompute when stabilizer.stiffness_min is replaced", "DERIVED",
                                          "1 / (1 / stabilizer.stiffness_min - 1 / hanger.stiffness_lateral)"),
}
keys["hanger.node_bolt"]["value"] = keys["hanger.node_bolt"]["value"].replace(" with nyloc nut...", "")

# evaluate exprs in dependency order through the 12.3 layer
P = SL.Params()
P.leaves = {**P.leaves, **keys}
for _ in range(4):
    for k, lf in keys.items():
        if lf.get("expr"):
            lf["value"] = r(C.eval_expr(lf["expr"], P, {}), 6)
    P.leaves = {**P.leaves, **keys}

yaml.safe_dump({"_note": "candidate key block, Step 12.3 2b; the build sub-step assembles the overlay",
                "leaves": keys}, open(os.path.join(HERE, "overlay_keys_candidate.yaml"), "w"), sort_keys=False, width=200)

for k in ("hanger.pipe_length", "hanger.mass", "hanger.stiffness_struts", "hanger.stiffness_lateral",
          "hanger.stiffness_lateral_ring", "hanger.residual_stiffness_min"):
    print(k, keys[k]["value"])

# T12.3-3 through the signed suite, with this block as the overlay and the design file as written
import test_sketch3d as T  # noqa: E402
hd_path = os.path.join(ROOT, DES)
hd = open(hd_path, encoding="utf-8").read() if os.path.isfile(hd_path) else ""
bad = T.t1233_failures(keys, hd)
print("T12.3-3 failures:", len(bad))
for b in bad:
    print("  ", b)
print("SENTINEL overlay_keys.py done")
