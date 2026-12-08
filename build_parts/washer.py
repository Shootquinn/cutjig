"""PTFE washer: ring 136.8 / 143.2 / 1.3 with one off-axis radial tab notch (Rule P). All values from params.yaml."""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cadlib as C  # noqa: E402
import math  # noqa: E402


def build():
    t0 = time.time()
    p = C.params()
    g = lambda k: C.G(p, k)
    r_i, r_o, t = g("washer.id") / 2, g("washer.od") / 2, g("washer.thickness")
    nw, nd = g("washer.notch_width"), g("washer.notch_depth")
    th = g("receiver.key_offset_deg")      # notch indexed to the key azimuth (assumption)
    doc, body = C.new_body("washer")
    C.body_revolve(doc, body, [(r_i, 0), (r_o, 0), (r_o, t), (r_i, t)], "Ring")
    cut = C.box_at(th, r_o - nd, r_o + 1.0, nw / 2, -1.0, t + 1.0)
    C.body_boolean(doc, body, cut, "Cut", "TabNotch")
    sh = C.final_shape(body)
    # Rule M predicates, all from sh
    ri = C.radial_ivals(sh, th + 180.0, t / 2, 0, r_o + 5)           # clear azimuth
    rn = C.radial_ivals(sh, th, t / 2, 0, r_o + 5)                   # through the notch
    tn = C.tangential_ivals(sh, th, r_o - nd / 2, t / 2, 20.0)       # notch width at mid depth
    ax = C.axial_ivals(sh, th + 180.0, (r_i + r_o) / 2, -2, t + 2)
    feats = [
        C.chk("washer.id (D)", 2 * ri[0][0], g("washer.id")),
        C.chk("washer.od (D)", 2 * ri[0][1], g("washer.od")),
        C.chk("washer.thickness", ax[0][1] - ax[0][0], t),
        C.chk("washer.notch_depth (R)", ri[0][1] - rn[0][1], nd),
        C.chk("notch floor radius", rn[0][1], r_o - nd),
        C.chk("washer.notch_width (T)", tn[1][0] - tn[0][1], nw),
        C.flag("Rule P notch off-axis (azimuth not 0/90/180/270)", (th % 90.0) > 1.0),
    ]
    res = C.base_result("washer", sh, feats, t0=t0)
    C.save("washer", doc, body, res)
    return res


# ======================================================================== Step 8.5: washer re-derive (Design Note 60 (b) D5 B), exploratory pass
STEP8_PRINT_PLACEMENT = {}      # cut PTFE sheet, not printed


def step8_washer(p):
    """PTFE ring washer.id / washer.od + growth, washer.thickness, on the holder flange top at the start pose; tab notch washer.notch_* at the
    key azimuth (the nut tab sits in it). Returns (solid, record)."""
    import step8lib as L
    g = lambda k: C.G(p, k)
    q = L.derived(p)
    z0 = q["hold_bot"] + q["holder_L"] + g("holder.flange_thickness")
    t = g("washer.thickness")
    ri, ro = q["washer_ri"], q["washer_ro"]
    body = L.revolve([(ri, z0), (ro, z0), (ro, z0 + t), (ri, z0 + t)])
    notch = L.radial_box(q["key_az"], ro - g("washer.notch_depth"), ro + 1.0, g("washer.notch_width") / 2.0, z0 - 1.0, z0 + t + 1.0)
    sol = L.one_solid(L.cut(body, [notch]))
    return sol, {"z0": z0, "z_top": z0 + t, "r_in": ri, "r_out": ro, "seat_edge_r": q["r_fl"]}

if __name__ == "__main__" or __name__ == "washer":
    C.run_main("washer", build)
