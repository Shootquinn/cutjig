"""te_backcap: one-piece PLA back cap (12.6.6a B2 option A, C1, C2 ports; replaces te_backcap_cup and te_backcap_plate).
Cup wall r 110 to 118 from the aft face z_F 0 down to a floor (z_F -132.0 to -116.5, bore r 81) and a skirt over the outer barrel (bore D152.6 to the
tube-end lip at z_F -138.0, foot z_F -217.0). The aft wall is gone: the drill flange carries it as its lid plug (pd_te_drill_flange.py 12.6.6a pass).
Quinn's saddle style: 12 skirt lobes round the C1 screws with r 5 sketch fillets, r 1 sketch edge breaks on the revolve corners; under the floor one
revolved 45 deg web (Designer Wave 2 BC-1, replaces the 12 gussets): (86, -132), (118, -132), (86, -164) in the half section, r 5 convex arc at the wall
OD, r 5 concave arc into the skirt OD; the lobe tops end inside it. 3D fillet: skirt foot r 1.
Holes, all C0 printed M6 threads (Quinn's form) or clearance:
  C1    12 radial threads in the skirt lobes at z_F -207.93 (tube end - 69.93, DRILL GUIDE.step), theta 0 + 30n, r 76.3 to the D11.5 spot face at r 88.875;
  housing anti-rotation  6 x D6.6 + D11.5 counterbore at z_F -64.9, theta 0 + 60n (screws thread into te_psru_housing);
  flange joint  12 radial threads through the wall at z_F -14.0, theta 15 + 30n (screws from the flange skirt);
  C2 ports  6 x D11 radial through the floor ring at z_F -124.0, theta 30 + 60n (hex-key path to the inner-barrel screws).
One Body, z_F, identity placement. Prints skirt foot (z_F -217) on the bed, build Z = z_F + 217 (the web carries the floor's outer underside).
Run: freecadcmd build_parts/pd_te_backcap.py from the repo root (STEP8_PD_REBUILD=1 to replace). Sentinels TE6A_STAGE, STEP8_PD_OK, TE_B2_RECORD_OK."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_6a_common as C  # noqa: E402

B, pd, common = C.B, C.pd, C.common
PART = "te_backcap"

# ---- keys (PARAMS-PENDING: params Engineer merges; layout record step12.6.6a_engineer_layout.md)
CUP_R = (110.0, 118.0)              # PARAMS-PENDING te_backcap.wall_r (full height)
FLOOR_Z = (-132.0, -116.5)          # PARAMS-PENDING te_backcap.floor_z
FLOOR_IR = 81.0                     # PARAMS-PENDING te_backcap.floor_ir (C2 head clearance 7.05)
SKIRT_R = 86.0                      # PARAMS-PENDING te_backcap.skirt_r
SKIRT_BOT_Z = -217.0                # PARAMS-PENDING te_backcap.skirt_bot_z
SKIRT_BORE_R = 76.3                 # PARAMS-PENDING te_backcap.skirt_bore_d 152.6 (tube OD 152.4 + 0.1 a side)
TUBE_END_Z = -138.0                 # PARAMS-PENDING te_backcap.tube_end_z
LIP = (73.2, 1.7)                   # PARAMS-PENDING te_backcap.lip [inner r, height]
LOBE = (7.5, 5.0)                   # PARAMS-PENDING te_backcap.lobe [r, sketch fillet]
JUNCTION_F, EDGE_F = 5.0, 1.0       # PARAMS-PENDING te_backcap.style [junction fillet, edge break]
WEB = (32.0, 5.0, 5.0)              # PARAMS-PENDING te_backcap.web [45 deg drop below the floor (skirt OD to wall OD = 118 - 86), convex r at the wall OD, concave r at the skirt OD] (BC-1; retires te_backcap.gusset and lobe_junction_fillet)
SEAM = 7.5                          # PARAMS-PENDING te_backcap.seam_deg (clear of 0/15/30 n hole rows)
C1 = dict(n=12, theta0=0.0, below_end=69.93, bear_r=88.875, cb_d=11.5)      # PARAMS-PENDING te_backcap.c1
HS = dict(n=6, theta0=0.0, z=-64.9, bear_r=114.2, clr_d=6.6, cb_d=11.5)     # PARAMS-PENDING te_psru.housing_screw
FJ = dict(n=12, theta0=15.0, z=-14.0)                                      # PARAMS-PENDING te_flange.joint
PORT = dict(n=6, theta0=30.0, z=-124.0, d=11.0)                            # PARAMS-PENDING te_backcap.c2_port
C1_Z = TUBE_END_Z - C1["below_end"]


def profile():
    fz0, fz1 = FLOOR_Z
    pts = [(CUP_R[1], 0.0), (CUP_R[1], fz0), (SKIRT_R, fz0 - WEB[0]), (SKIRT_R, SKIRT_BOT_Z), (SKIRT_BORE_R, SKIRT_BOT_Z), (SKIRT_BORE_R, TUBE_END_Z),
           (LIP[0], TUBE_END_Z), (LIP[0], TUBE_END_Z + LIP[1]), (FLOOR_IR, TUBE_END_Z + LIP[1]), (FLOOR_IR, fz1), (CUP_R[0], fz1), (CUP_R[0], 0.0)]
    rad = [EDGE_F, WEB[1], WEB[2], 0, EDGE_F, 0, 0, 0, 0, EDGE_F, 0, 0]
    return pts, rad


def main():
    import FreeCAD as App
    import Part
    fz0 = FLOOR_Z[0]
    feats0 = ["backcap body"]
    pb = pd.PartBuild(PART, {PART: feats0})
    if pb.path.is_file():      # LLM-PLM 5.2.1 / F-14: preflight the saved FCStd before any document is made
        try:
            rep = common.preflight_check(pb.path, **C.saved_expect(PART))
        except common.PreflightDivergence:
            if not pd.REBUILD:
                raise
        else:
            if not pd.REBUILD:
                print(f"PREFLIGHT {PART}: {C.preflight_line(rep)}; nothing to build (STEP8_PD_REBUILD=1 to replace)", flush=True)
                return
    pb.doc = App.newDocument(PART)
    b = pb.body(PART)
    bd = C.Build(pb, b)
    pts, rad = profile()
    face = Part.Face(C.fillet_wire_xy(pts, rad))
    bd.revolve("backcap body", "BackcapProfile", face, SEAM,
               "Back cap half section (r, z_F): wall, floor, 45 deg web (118, -132) to (86, -164) with r 5 arcs, skirt, tube-end lip; r 1 edge-break arcs.")

    # skirt lobes: lobed outline (r 5 sketch fillets) with the skirt core as its hole, padded from the foot to 0.5 into the floor
    lw = C.lobed_wire_xy(SKIRT_R, C1["n"], C1["theta0"], LOBE[0], LOBE[1])
    inner = Part.Wire(Part.makeCircle(SKIRT_R - 0.5))
    lface = Part.Face(lw).cut(Part.Face(inner))
    bd.pad("skirt lobes", "SkirtLobeSketch", "XY", pd.off(n=SKIRT_BOT_Z), lface.Faces[0], fz0 - SKIRT_BOT_Z + 0.5,
           "12 lobes r 7.5 on the skirt r 86 round the C1 screws, r 5 concave fillets in the sketch.")

    hyp = lambda e: math.hypot(e.BoundBox.Center.x, e.BoundBox.Center.y)
    bd.fillet("skirt foot break", EDGE_F, lambda e: abs(e.BoundBox.ZMax - SKIRT_BOT_Z) < 1e-3 and abs(e.BoundBox.ZMin - SKIRT_BOT_Z) < 1e-3
              and min(math.hypot(v.X, v.Y) for v in e.Vertexes) > SKIRT_BORE_R + 2, sectors=1)

    # holes
    th1 = [C1["theta0"] + 360.0 / C1["n"] * k for k in range(C1["n"])]
    tools = C.radial_threads(SKIRT_BORE_R - 0.5, C1["bear_r"], C1_Z, th1)
    tools += [C.radial_cyl(C1["cb_d"], C1["bear_r"], C1["bear_r"] + 10.0, C1_Z, t) for t in th1]
    grp = [[2 * k, 2 * k + 1, 2 * C1["n"] + k] for k in range(C1["n"])]
    bd.boolean("C1 screw holes", tools, groups=grp)
    ths = [HS["theta0"] + 360.0 / HS["n"] * k for k in range(HS["n"])]
    tools = [C.radial_cyl(HS["clr_d"], CUP_R[0] - 1.0, CUP_R[1] + 1.0, HS["z"], t) for t in ths]
    tools += [C.radial_cyl(HS["cb_d"], HS["bear_r"], CUP_R[1] + 2.0, HS["z"], t) for t in ths]
    bd.boolean("housing screw holes", tools, groups=[[k, HS["n"] + k] for k in range(HS["n"])])
    thf = [FJ["theta0"] + 360.0 / FJ["n"] * k for k in range(FJ["n"])]
    bd.boolean("flange joint threads", C.radial_threads(CUP_R[0] - 0.5, CUP_R[1] + 0.5, FJ["z"], thf), groups=[[2 * k, 2 * k + 1] for k in range(FJ["n"])])
    thp = [PORT["theta0"] + 360.0 / PORT["n"] * k for k in range(PORT["n"])]
    bd.boolean("C2 access ports", [C.radial_cyl(PORT["d"], FLOOR_IR - 1.0, CUP_R[1] + 2.0, PORT["z"], t) for t in thp])

    C.finish(pb, PART, bd)
    C.write_log(PART)
    B.write_record(PART, {
        "ids": [PART], "module": "build_parts/pd_te_backcap.py", "make": "print", "material": C.material(PART), "rotates": True, "print_round": True,
        "features": bd.feats,
        "record": {"pass": "production 12.6.6a", "replaces": ["te_backcap_cup", "te_backcap_plate"], "profile_rz": [list(p) for p in pts],
                   "profile_fillets": rad, "seam_deg": SEAM, "floor_z": list(FLOOR_Z), "floor_ir": FLOOR_IR, "wall_r": list(CUP_R),
                   "skirt": {"r": SKIRT_R, "bore_r": SKIRT_BORE_R, "foot_z": SKIRT_BOT_Z, "tube_end_z": TUBE_END_Z, "lip": list(LIP),
                             "depth_over_tube": round(TUBE_END_Z - SKIRT_BOT_Z, 3), "lobes": [C1["n"], LOBE[0], LOBE[1]]},
                   "web": {"triangle_rz": [[SKIRT_R, fz0], [CUP_R[1], fz0], [SKIRT_R, fz0 - WEB[0]]], "convex_r": WEB[1], "concave_r": WEB[2],
                           "note": "revolved 45 deg web under the floor (Designer Wave 2 BC-1), replaces the 12 gussets; solid in the model, slicer infill sets the printed mass"},
                   "threads_c0": {"rmin": C.THR["rmin"], "rmaj": C.THR["rmaj"], "pitch": C.THR["pitch"],
                                  "rows": {"C1": [C1["n"], C1_Z, th1[0], [SKIRT_BORE_R, C1["bear_r"]]],
                                           "flange_joint": [FJ["n"], FJ["z"], thf[0], list(CUP_R)]}},
                   "c1": {"z": C1_Z, "bear_r": C1["bear_r"], "spot_face_d": C1["cb_d"], "screw": "ISO 7380 M6 x 16", "tip_r": round(C1["bear_r"] - 16.0, 3),
                          "tube_id_r": 73.025},
                   "housing_screws": {"n": HS["n"], "z": HS["z"], "clr_d": HS["clr_d"], "cbore": [HS["cb_d"], HS["bear_r"]], "screw": "ISO 7380 M6 x 16 (tip r 98.2; housing thread through to the r 97 bore)"},
                   "c2_ports": {"n": PORT["n"], "z": PORT["z"], "d": PORT["d"], "theta0": PORT["theta0"]},
                   "fillet_log": [x for x in C.LOG if x["stage"].startswith("fillet_")],
                   "print_orientation": "skirt foot (z_F -217) on the bed, build Z = z_F + 217"}})


V = C.V
pd.run(main)
