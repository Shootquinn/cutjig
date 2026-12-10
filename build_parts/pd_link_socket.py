"""Printed CF-PC double sockets (Step 8.75 B3a): six instances, top and bot at each link azimuth. Body.Placement = link azimuth; sketches in the link frame.
Feature tree: Pad Block (110 x 50 rectangle, socket_height); Pocket Bores (2 x D bore, socket_depth, from the open face); Hole InsertHoles (4 x D6.4
heat-set bores, 8 deep, from the ring-face side). bot: open face up (z top), ring face down; top: open face down, ring face up. All sketches sit on
planes with normal +z, so cuts run down from the sketch (bot inserts: sketch at z0+8; top bores: sketch at z0+depth). No Boolean tool shapes.
Run: freecadcmd build_parts/pd_link_socket.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402

AZ = (90, 210, 330)
FEATS = {f"link_socket_{a}_{e}": ["Block", "Bores", "InsertHoles"] for a in AZ for e in ("top", "bot")}
INSERT_DEPTH = 8.0      # link.py: insert tool spans 8.0 from the ring face (plus 1 mm overshoot outside the part)


def main():
    p = L.params()
    LK = pd.load_module("link")
    d = LK.dims(p)
    g = d["bolts"]
    hw, (s0, s1) = LK.SOCK_HW, LK.SOCK_S
    pb = pd.PartBuild("link_socket", FEATS)
    pb.preflight({f"link_socket_{a}_{e}": LK.build_socket(p, float(a), e) for a in AZ for e in ("top", "bot")})
    for a in AZ:
        for e in ("top", "bot"):
            if e == "bot":
                z0, z1 = d["z_stab"], d["z_stab"] + d["h"]
                z_bore, z_ins = z1, z0 + INSERT_DEPTH      # bore sketch on the top face, insert sketch 8 above the bottom face
            else:
                z1, z0 = d["z_ring"], d["z_ring"] - d["h"]
                z_bore, z_ins = z0 + d["depth"], z1        # bore sketch 35 above the bottom face, insert sketch on the top face
            b = pb.body(f"link_socket_{a}_{e}", pd.azimuth(float(a)))
            sk = pb.sketch(b, "BlockOutline", "XY", pd.off(0, 0, z0))
            pb.poly(sk, [(s0, -hw), (s1, -hw), (s1, hw), (s0, hw)], "p", ("s", "t"))
            pb.pad(b, sk, d["h"], "Block")
            sk = pb.sketch(b, "BoreCircles", "XY", pd.off(0, 0, z_bore))
            for i, sg in enumerate((-1, 1)):
                pb.circle(sk, d["r"], sg * d["pitch"] / 2, d["bore"], f"bore{i}")
            pb.pocket(b, sk, d["depth"], "Bores")
            sk = pb.sketch(b, "InsertCentres", "XY", pd.off(0, 0, z_ins))
            for i, (s, t) in enumerate(LK.BOLT_ST):
                pb.circle(sk, s, t, g[2], f"ins{i}")
            pb.hole(b, sk, g[2], "InsertHoles", depth=INSERT_DEPTH)
    pb.save()


pd.run(main)
