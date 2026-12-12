"""stand_receiver as a PartDesign Body (Step 8.75 B5a). Printed CF-PC cup on the stand node pad, jig frame, Body.Placement identity, heights in the sketch offsets.
Feature tree: Revolution Cup (plinth flange, floor, floor hole D80, register bore with chamfer, thread major cylinder); Pocket BoltCavity (D88 x 8);
Hole KeyHole (blind D6.6 x 6 in the flange underside at stand.key_hole, DN 63 (aa)); Pocket DrainPockets (4 x 14 x 8); Pocket KeySlot (37 deg); Pocket ColletKeySlot (-53 deg);
Boolean Thread (OCCT tool: the 6-turn helical groove, cadlib.thread_ridge_stud; a sketch cannot express a helicoid and SubtractiveHelix is not used,
the primitive is the stud-subtract of receiver.step8_stand_receiver). All values from step8lib derived() and params.
Run: freecadcmd build_parts/pd_stand_receiver.py from the repo root."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8pd_ext_b5a as ext  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {"stand_receiver": ["Cup", "BoltCavity", "KeyHole", "DrainPockets", "KeySlot", "ColletKeySlot", "Thread"]}


def main():
    p = L.params()
    g = lambda k: L.G(p, k)
    q = L.derived(p)
    m = pd.load_module("receiver")
    ref, _holes, _rec = m.step8_stand_receiver(p)
    pb = pd.PartBuild("stand_receiver", FEATS)
    pb.preflight({"stand_receiver": ref})
    z0, zf = q["pad_top"], q["floor_top"]
    fl, cav = q["flange"], q["cavity"]
    zc0 = z0 + fl
    zc1 = zc0 + cav
    rim = zf + q["rim"]
    z_run = rim - g("thread.run_turns") * g("thread.pitch")
    lead, cham = g("thread.lead_in_length"), g("receiver.register_chamfer")
    r_hole = g("receiver.floor_hole_dia") / 2.0
    ch = 0.5                                                   # bed-face outer edge chamfer; 1.0 on the plinth top edge (as the primitive)
    r_pl = q["plinth_r"]
    pts = [(0.0, z0), (r_pl - ch, z0), (r_pl, z0 + ch), (r_pl, zf - 1.0), (r_pl - 1.0, zf), (q["r_min"], zf), (q["r_min"], z_run), (q["r_maj"], z_run),
           (q["r_maj"], rim - lead), (q["r_maj"] - lead, rim), (q["r_reg"] + cham, rim), (q["r_reg"], rim - cham), (q["r_reg"], zf), (r_hole, zf),
           (r_hole, zc0), (0.0, zc0)]
    b = pb.body("stand_receiver")
    sk = pb.sketch(b, "CupProfile", "XZ")
    pb.poly(sk, pts, "p", ("r", "z"))
    pb.revolve(b, sk, "Cup")
    # bolt cavity: D88 from the flange top up cavity (8)
    sk = pb.sketch(b, "BoltCavityProfile", "XY", pd.off(0, 0, zc1))
    pb.circle(sk, 0, 0, 2.0 * q["cavity_r"], "cav")
    pb.pocket(b, sk, cav, "BoltCavity")
    # DN 63 (aa): one blind key hole in the flange underside (stand.key_hole: x, y, d, depth) for the key peg of the +x saddle half; the 4 floor-bolt holes are gone
    kx, ky, kd, kdep = g("stand.key_hole")
    sk = pb.sketch(b, "KeyHoleCentre", "XY", pd.off(0, 0, z0 + kdep))
    pb.circle(sk, kx, ky, kd, "key")
    pb.hole(b, sk, kd, "KeyHole", depth=kdep)
    # drain pockets: n boxes w wide, hgt high, from the floor hole radius out past the plinth, at 0/90/180/270
    n, w, hgt = g("stand.drain_pocket")
    sk = pb.sketch(b, "DrainPocketProfiles", "XY", pd.off(0, 0, zc0 + hgt))
    ro = r_pl + 1.0
    for k in range(int(n)):
        c, s = round(math.cos(math.radians(90.0 * k))), round(math.sin(math.radians(90.0 * k)))
        corners = [(r_hole * c - w / 2 * s * sg, r_hole * s + w / 2 * c * sg) for sg in (-1, 1)] + [(ro * c - w / 2 * s * sg, ro * s + w / 2 * c * sg) for sg in (1, -1)]
        pb.poly(sk, corners, f"d{k}_", ("x", "y"))
    pb.pocket(b, sk, hgt, "DrainPockets")
    # key slot and collet torque-key slot: spun rectangles through the register wall, floor top to 1 mm over the rim
    kd, kw = g("receiver.key_slot_depth"), g("receiver.key_slot_width")
    for lab, az, wid in (("KeySlot", q["key_az"], kw), ("ColletKeySlot", q["collet_key_az"], q["collet_slot_w"])):
        sk = pb.sketch(b, lab + "Profile", "XY", pd.off(0, 0, rim + 1.0, spin=az))
        pb.poly(sk, [(q["r_reg"] - 1.0, -wid / 2), (q["r_reg"] + kd, -wid / 2), (q["r_reg"] + kd, wid / 2), (q["r_reg"] - 1.0, wid / 2)], lab[0] + "_", ("r", "w"))
        pb.pocket(b, sk, rim + 1.0 - zf, lab)
    # external thread: the helical groove as one OCCT tool (same construction and radii as the primitive)
    P = g("thread.pitch")
    tq = {"land": g("thread.land_width"), "r_min": q["r_min"], "tanf": math.tan(math.radians(g("thread.flank_deg")))}
    hw_cap = g("thread.tool_groove_fraction") * P / 2.0
    r_out = q["r_maj"] + (hw_cap - m.groove_halfwidth(tq, q["r_maj"])) / tq["tanf"]
    hw_root = m.groove_halfwidth(tq, q["r_min"])
    groove = m.C.thread_ridge_stud([(q["r_min"], -hw_root), (r_out, -hw_cap), (r_out, hw_cap), (q["r_min"], hw_root)], P, z_run, rim + P)
    pb.tool(b, groove, "Thread")
    pb.save()


pd.run(main)
