"""Step 12.1a fit (H4): DN24 top end (Loftsman set R1, z_F frame) on the S2 r11 ring, against S2 r11 fixed parts.
Fixed parts and pose bands come from Sean's s2_spec.yaml through check_stack.evaluate_spec (read-only import, no
bytecode written). New ring-carried parts are placed in ring-relative height z_R = z above the ring top
(z_R = z_F + 94, Loftsman section 3 tie: pinion.axis_above_ring_top 52, drill pinion axis z_F -42).
Pair rule (T12a-11): max(z gap, plan gap) >= 9.95 mm. Moving against fixed uses the swept band over all four poses.
Usage: python -I fit.py <out_dir>"""
import json
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
SK = r"C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig\docs\sketches"
sys.path.insert(0, SK)
import check_stack  # noqa: E402
import sketch_loader  # noqa: E402

G = 9.95
OLD = ("ring", "nut_housing_a", "nut_housing_b", "nut_housing_c", "guide_lug_a", "guide_lug_b", "guide_bushing_a",
       "guide_bushing_b", "bearing")
ZR = 94.0                      # z_R = z_F + ZR
D_AZ = [90.0, 210.0, 330.0]    # drill pinions (S2 r11 pinion.angle)
OPTIONS = {"A_0_120_240": [0.0, 120.0, 240.0], "B_60_180_300": [60.0, 180.0, 300.0],
           "C_stacked_90_210_330": [90.0, 210.0, 330.0]}
TOP_SET = ("guide_a", "guide_b", "guide_c", "bracket_guide_a", "bracket_guide_b", "bracket_guide_c",
           "guide_tie_a", "guide_tie_b")
SPAN_SET = ("frame_upper_a", "frame_upper_b", "frame_upper_c", "screw_a", "screw_b", "screw_c",
            "guide_member", "guide_member_b")

# Loftsman R1 numbers (step12.1a_loftsman_gears_race.md sections 2 and 3), z_F
TIP_R = 140.69            # T12a-3 basis tip radius (upper bound)
PIN_R = (110.6, 141.0)    # pinion envelope along its axis
PIN_W = 65.90 / 2         # pinion OD / 2
Z_DPIN = (-74.95, -9.05)
Z_IPIN = (12.96, 78.86)
Z_DAX, Z_IAX = -42.0, 45.91
R_MFACE = 152.0           # motor flange face radius (DECLARED here: heel tip 140.38 + 10 g_min, rounded up)
N23 = dict(half=28.5, length=76.0, shaft=21.0, shaft_r=4.0)   # 23HS30-3004S (R5)
N17 = dict(half=21.0, length=48.0, shaft=24.0, shaft_r=2.5)   # 17HS19-2004S1 (R5)
CAP_R = 118.0             # back cap OD 236 / 2 (H7)
CAP_L = 128.0             # back cap length (H7)


def rect(theta, u0, u1, v0, v1):
    c, s = math.cos(math.radians(theta)), math.sin(math.radians(theta))
    return [(u * c - v * s, u * s + v * c) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]


def ngon(cx, cy, r, n=96):
    rr = r / math.cos(math.pi / n)   # circumscribed: conservative
    return [(cx + rr * math.cos(2 * math.pi * k / n), cy + rr * math.sin(2 * math.pi * k / n)) for k in range(n)]


# ---------- geometry: shapes are ("poly", [pts]) or ("ann", (a, b)) ----------
def _seg_pt(p, a, b):
    ax, ay = b[0] - a[0], b[1] - a[1]
    L2 = ax * ax + ay * ay
    t = 0.0 if L2 == 0 else max(0.0, min(1.0, ((p[0] - a[0]) * ax + (p[1] - a[1]) * ay) / L2))
    return math.hypot(p[0] - a[0] - t * ax, p[1] - a[1] - t * ay)


def _inside(p, P):
    if len(P) < 3:
        return False
    sgn = 0
    for i in range(len(P)):
        a, b = P[i], P[(i + 1) % len(P)]
        cr = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
        if abs(cr) < 1e-12:
            continue
        if sgn == 0:
            sgn = 1 if cr > 0 else -1
        elif (cr > 0) != (sgn > 0):
            return False
    return True


def _axes(P):
    out = []
    n = len(P)
    for i in range(n if n > 2 else 1):
        a, b = P[i], P[(i + 1) % n]
        ex, ey = b[0] - a[0], b[1] - a[1]
        L = math.hypot(ex, ey)
        if L > 1e-12:
            out.append((-ey / L, ex / L))
            if n == 2:
                out.append((ex / L, ey / L))
    return out


def poly_gap(A, B):
    """Signed: + separation distance, - SAT penetration depth (convex pieces)."""
    pen = math.inf
    for ax in _axes(A) + _axes(B):
        pa = [p[0] * ax[0] + p[1] * ax[1] for p in A]
        pb = [p[0] * ax[0] + p[1] * ax[1] for p in B]
        ov = min(max(pa), max(pb)) - max(min(pa), min(pb))
        if ov <= 0:
            pen = None
            break
        pen = min(pen, ov)
    if pen is not None:
        return -pen
    d = math.inf
    for P, Q in ((A, B), (B, A)):
        for p in P:
            for i in range(len(Q)):
                d = min(d, _seg_pt(p, Q[i], Q[(i + 1) % len(Q)]))
    return d


def r_range(P):
    rmax = max(math.hypot(*p) for p in P)
    if _inside((0.0, 0.0), P):
        return 0.0, rmax
    rmin = min(_seg_pt((0.0, 0.0), P[i], P[(i + 1) % len(P)]) for i in range(len(P)))
    return rmin, rmax


def ann_gap(ab, P):
    a, b = ab
    rmin, rmax = r_range(P)
    if rmin >= b:
        return rmin - b
    if rmax <= a:
        return a - rmax
    return -min(b - rmin, rmax - a)


def shape_gap(S, T):
    (ks, ds), (kt, dt) = S, T
    if ks == "ann" and kt == "ann":
        g = max(dt[0] - ds[1], ds[0] - dt[1])
        return g if g > 0 else -min(ds[1] - dt[0], dt[1] - ds[0])
    if ks == "ann":
        return min(ann_gap(ds, p) for p in dt)
    if kt == "ann":
        return min(ann_gap(dt, p) for p in ds)
    return min(poly_gap(p, q) for p in ds for q in dt)


def zgap(a, b):
    return max(a[0] - b[1], b[0] - a[1])


# ---------- S2 r11 ----------
def s2():
    P = sketch_loader.Params(None, None)
    spec = sketch_loader.load_spec(SK + r"\s2_spec.yaml")
    st = check_stack.evaluate_spec(P, spec)
    rows = {r["id"]: r for r in spec["features"]}
    poses = st["poses"]
    ring_top = {pid: pr["features"]["ring"]["z_max"] for pid, pr in poses.items()}
    fixed = {}
    for fid, row in rows.items():
        if row.get("moves") or row.get("reference") or row.get("kind") in ("line", "arrow", "callout"):
            continue
        rec = poses["load"]["features"].get(fid)
        if not rec or "z_min" not in rec:
            continue
        if rec.get("place"):
            pl = rec["place"]
            if pl["footprint"] == "radial":
                shp = ("poly", [check_stack.radial_corners(pl["r_in"], pl["r_out"], pl["theta"], pl["half_width"],
                                                           pl["rot"])])
            elif abs(pl["r_in"]) < 1e-9 and abs(pl["r_out"]) < 1e-9:
                shp = ("ann", (0.0, pl["half_width"]))
            else:
                c, s_ = math.cos(math.radians(pl["theta"])), math.sin(math.radians(pl["theta"]))
                shp = ("poly", [ngon(pl["r_in"] * c, pl["r_in"] * s_, pl["half_width"])])
        elif rec.get("plan_pieces"):
            pcs = [list(p) for p in rec["plan_pieces"] if len(p) >= 3]
            if not pcs:
                continue
            shp = ("poly", pcs)
        else:
            continue
        fixed[fid] = {"shape": shp, "z": (rec["z_min"], rec["z_max"])}
    return fixed, ring_top, P


def moving_parts(iris_az, cap_mode, keep_bearing):
    """Ring-carried and drill-carried parts in z_R. Returns dict id -> {shape, zR, group}."""
    m = {}
    zr = lambda a, b: (a + ZR, b + ZR)  # noqa: E731
    for k, th in enumerate(D_AZ):
        L = N23
        m[f"motor23_{k}"] = {"shape": ("poly", [rect(th, R_MFACE, R_MFACE + L["length"], -L["half"], L["half"])]),
                             "zR": zr(Z_DAX - L["half"], Z_DAX + L["half"]), "grp": f"d{k}"}
        m[f"shaft23_{k}"] = {"shape": ("poly", [rect(th, R_MFACE - L["shaft"], R_MFACE, -L["shaft_r"], L["shaft_r"])]),
                             "zR": zr(Z_DAX - L["shaft_r"], Z_DAX + L["shaft_r"]), "grp": f"d{k}"}
        m[f"pinion_d_{k}"] = {"shape": ("poly", [rect(th, PIN_R[0], PIN_R[1], -PIN_W, PIN_W)]),
                              "zR": zr(*Z_DPIN), "grp": f"d{k}"}
        m[f"mount23_{k}"] = {"shape": ("poly", [rect(th, R_MFACE, 210.0, -L["half"], L["half"])]),
                             "zR": (0.0, Z_DAX + ZR - L["half"]), "grp": f"d{k}"}
    stacked = all(abs(a - b) < 1e-9 for a, b in zip(sorted(iris_az), sorted(D_AZ)))
    for k, th in enumerate(iris_az):
        L = N17
        m[f"motor17_{k}"] = {"shape": ("poly", [rect(th, R_MFACE, R_MFACE + L["length"], -L["half"], L["half"])]),
                             "zR": zr(Z_IAX - L["half"], Z_IAX + L["half"]), "grp": f"i{k}"}
        m[f"shaft17_{k}"] = {"shape": ("poly", [rect(th, R_MFACE - L["shaft"], R_MFACE, -L["shaft_r"], L["shaft_r"])]),
                             "zR": zr(Z_IAX - L["shaft_r"], Z_IAX + L["shaft_r"]), "grp": f"i{k}"}
        m[f"pinion_i_{k}"] = {"shape": ("poly", [rect(th, PIN_R[0], PIN_R[1], -PIN_W, PIN_W)]),
                              "zR": zr(*Z_IPIN), "grp": f"i{k}"}
        top = Z_IAX - L["half"] + ZR
        if not stacked:
            m[f"mount17_{k}"] = {"shape": ("poly", [rect(th, R_MFACE, R_MFACE + L["length"], -L["half"], L["half"])]),
                                 "zR": (0.0, top), "grp": f"i{k}"}
        else:   # side plates outside the NEMA 23 and a bridge plate over it, 6 thick, 3 clear of the 57 square
            m[f"mount17_{k}"] = {"shape": ("poly", [rect(th, R_MFACE + 8, R_MFACE + L["length"], 31.5, 37.5),
                                                    rect(th, R_MFACE + 8, R_MFACE + L["length"], -37.5, -31.5)]),
                                 "zR": (0.0, top), "grp": f"i{k}", "hug": f"motor23_{k}"}
    m["drill_bevel"] = {"shape": ("ann", (81.44, TIP_R)), "zR": zr(-21.40, 0.0), "grp": "bevel"}
    m["race_balls"] = {"shape": ("ann", (125 - 6.35, 125 + 6.35)), "zR": zr(1.48 - 6.35, 1.48 + 6.35), "grp": "bevel"}
    m["iris_bevel"] = {"shape": ("ann", (86.0, TIP_R)), "zR": zr(3.91, 25.31), "grp": "bevel"}
    m["iris_flange"] = {"shape": ("ann", (0.0, 98.0)), "zR": zr(19.30, 27.30), "grp": "bevel"}
    m["hat_body"] = {"shape": ("ann", (0.0, 53.65)), "zR": zr(-48.45, -6.35), "grp": "bevel"}
    cap_top = -6.35 if cap_mode == "under_hat" else -35.0 - ZR   # z_F; lower mode: top at z_R -35
    m["back_cap"] = {"shape": ("ann", (0.0, CAP_R)), "zR": zr(cap_top - CAP_L, cap_top), "grp": "cap"}
    # S2 r11 ring-carried parts kept (z_R from the S2 load pose; ring top 1161.84 z_S)
    m["ring"] = {"shape": ("ann", (100.0, 210.0)), "zR": (-12.0, 0.0), "grp": "ring"}
    for k, th in zip("abc", (150.0, 30.0, 270.0)):
        c, s_ = math.cos(math.radians(th)), math.sin(math.radians(th))
        m[f"nut_housing_{k}"] = {"shape": ("poly", [ngon(160 * c, 160 * s_, 25.0)]), "zR": (-21.0, 9.0), "grp": "ring"}
    for k, th in zip("ab", (0.0, 180.0)):
        c, s_ = math.cos(math.radians(th)), math.sin(math.radians(th))
        m[f"guide_lug_{k}"] = {"shape": ("poly", [rect(th, 210.0, 250.0, -20.0, 20.0)]), "zR": (-12.0, 0.0), "grp": "ring"}
        m[f"guide_bushing_{k}"] = {"shape": ("poly", [ngon(230 * c, 230 * s_, 20.0)]), "zR": (-42.0, -12.0),
                                   "grp": "ring"}
    if keep_bearing:
        m["bearing"] = {"shape": ("ann", (76.2, 100.0)), "zR": (-25.0, 0.0), "grp": "ring"}
    return m


def attached(a, b, A, B):
    """Designed contacts and rigid joints, excluded from the clearance rule (class C, named)."""
    s = {a, b}
    if A["grp"] == B["grp"] and A["grp"] not in ("ring", "bevel"):
        return "same motor set (mount, motor, shaft, pinion)"
    if A["grp"] == "ring" and B["grp"] == "ring":
        return "on the ring"
    if "ring" in s and any(n.startswith(("mount23", "mount17")) for n in s):
        return "mount seated on the ring top"
    if A.get("hug") == b or B.get("hug") == a:
        return "NEMA 17 bracket clamps the NEMA 23 body"
    names = sorted(s)
    pref = lambda n: n.rsplit("_", 1)[0] if n[-1].isdigit() else n  # noqa: E731
    pp = {pref(n) for n in names}
    if pp == {"pinion_d", "drill_bevel"} or pp == {"pinion_i", "iris_bevel"}:
        return "mesh"
    if pp in ({"pinion_d", "race_balls"}, {"pinion_i", "race_balls"}):
        return "bevel web between pinion heel and ball groove (Loftsman: V apex to root 4.46)"
    if pp == {"mount23", "mount17"} and a[-1] == b[-1]:
        return "stacked option: one motor tower per azimuth (NEMA 17 bracket on the NEMA 23 mount)"
    if A["grp"] == "bevel" and B["grp"] == "bevel":
        return "bevel stack (race, flange, hat): designed contact"
    return None


def run(iris_az, cap_mode, keep_bearing, top_raise, fixed, ring_top):
    m = moving_parts(iris_az, cap_mode, keep_bearing)
    for k in list(m):
        if m[k]["grp"] == "ring" and k == "ring":
            pass
    lo_top, hi_top = min(ring_top.values()), max(ring_top.values())
    fx = {}
    for fid, f in fixed.items():
        z0, z1 = f["z"]
        if fid in TOP_SET:
            z0, z1 = z0 + top_raise, z1 + top_raise
        elif fid in SPAN_SET:
            z1 = z1 + top_raise
        fx[fid] = {"shape": f["shape"], "z": (z0, z1)}
    pairs = []
    need_raise = 0.0
    # moving against fixed, swept over the stroke
    for mid, M in m.items():
        if mid in ("ring",) or mid.startswith(("nut_housing", "guide_lug", "guide_bushing", "bearing")):
            if top_raise == 0.0:
                pass   # S2 r11 parts already signed in K7; still measured below
        zs = (lo_top + M["zR"][0], hi_top + M["zR"][1])
        for fid, F in fx.items():
            pg = shape_gap(M["shape"], F["shape"])
            zg = zgap(zs, F["z"])
            clr = max(pg, zg)
            why = None
            if mid in ("ring",) or mid.startswith("nut_housing"):
                if fid.startswith("screw"):
                    why = "screw runs through the ring hole and its nut (S2 r11 design)"
            if mid.startswith(("guide_lug", "guide_bushing")) and fid.startswith("guide_member"):
                why = "rod runs in its bushing (S2 r11 design)"
            if mid == "ring" and fid in ("descent_stop", "descent_stop_post"):
                why = "ring rim lands on the descent-stop pad at capture_end (S2 r11 design)"
            pairs.append({"a": mid, "b": fid, "kind": "moving-fixed (swept)", "plan": round(pg, 2),
                          "z": round(zg, 2), "clear": round(clr, 2), "ok": clr >= G or bool(why), "excluded": why})
            if fid in TOP_SET and pg < G:
                need_raise = max(need_raise, hi_top + M["zR"][1] + 10.0 - fixed[fid]["z"][0])
    # moving against moving (one rigid lift body; ring-relative bands)
    ids = list(m)
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            a, b = ids[i], ids[j]
            A, B = m[a], m[b]
            why = attached(a, b, A, B)
            pg = shape_gap(A["shape"], B["shape"])
            zg = zgap(A["zR"], B["zR"])
            clr = max(pg, zg)
            pairs.append({"a": a, "b": b, "kind": "moving-moving", "plan": round(pg, 2), "z": round(zg, 2),
                          "clear": round(clr, 2), "ok": (clr >= G) or bool(why), "excluded": why})
    rule = [p for p in pairs if not p.get("excluded")]
    fails = [p for p in rule if not p["ok"]]
    least = min(rule, key=lambda p: p["clear"])
    zsep = [p for p in rule if p["plan"] < G and p["ok"]]
    zsep.sort(key=lambda p: p["z"])
    newp = [p for p in rule if p["z"] < G and not (p["a"] in OLD or p["b"] in OLD and p["a"] in OLD)]
    return {"least_new_overlapping": sorted(newp, key=lambda p: p["plan"])[:25], "iris_az": iris_az, "cap_mode": cap_mode, "keep_bearing": keep_bearing, "top_raise": top_raise,
            "n_pairs_rule": len(rule), "n_fail": len(fails), "fails": sorted(fails, key=lambda p: p["clear"]),
            "least": least, "least_plan_overlapping_z": min((p for p in rule if p["z"] < G), key=lambda p: p["plan"]),
            "z_separated": zsep, "need_top_raise": round(need_raise, 2), "parts": m}


def plot(res, fixed, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Polygon, Wedge
    fig, ax = plt.subplots(figsize=(10, 10), dpi=150)
    for fid, F in fixed.items():
        if fid.startswith(("base", "slot", "receiver")):
            continue
        kind, d = F["shape"]
        if kind == "poly":
            for p in d:
                ax.add_patch(Polygon(p, closed=True, fc="0.85", ec="0.3", lw=0.6))
    col = {"d": "tab:blue", "i": "tab:red"}
    for mid, M in res["parts"].items():
        kind, d = M["shape"]
        if kind == "ann":
            a, b = d
            c = {"drill_bevel": "tab:blue", "iris_bevel": "tab:red", "ring": "0.6", "back_cap": "tab:green"}.get(mid, "0.4")
            ax.add_patch(Wedge((0, 0), b, 0, 360, width=b - a if a > 0 else None, fc="none", ec=c, lw=1.0,
                               ls="--" if mid in ("back_cap", "race_balls", "hat_body", "iris_flange") else "-"))
        else:
            g = M["grp"][0]
            for p in d:
                ax.add_patch(Polygon(p, closed=True, fc=col.get(g, "0.7"), alpha=0.35 if g in col else 0.2,
                                     ec=col.get(g, "0.3"), lw=0.8))
    for k, th in enumerate(D_AZ):
        ax.annotate(f"NEMA 23 d{k} {th:.0f}", (240 * math.cos(math.radians(th)), 240 * math.sin(math.radians(th))),
                    color="tab:blue", fontsize=8, ha="center")
    for k, th in enumerate(res["iris_az"]):
        ax.annotate(f"NEMA 17 i{k} {th:.0f}", (205 * math.cos(math.radians(th)) + 0, 205 * math.sin(math.radians(th)) - 12),
                    color="tab:red", fontsize=8, ha="center")
    ax.set_xlim(-330, 330)
    ax.set_ylim(-330, 330)
    ax.set_aspect("equal")
    ax.grid(True, lw=0.3)
    ax.set_xlabel("x (mm)")
    ax.set_ylabel("y (mm)")
    ax.set_title(f"Step 12.1a fit, plan from +Z: S2 r11 fixed parts (grey), drill set (blue), iris set (red)\n"
                 f"iris azimuths {res['iris_az']}, back cap {res['cap_mode']} (green dashed), top-guide raise {res['top_raise']:.1f}",
                 fontsize=9)
    fig.savefig(path)
    plt.close(fig)


def main(out):
    out = Path(out)
    fixed, ring_top, _ = s2()
    allres = {"ring_top_z_S": ring_top, "runs": {}}
    for name, az in OPTIONS.items():
        for cap in ("under_hat", "below_ring"):
            r0 = run(az, cap, False, 0.0, fixed, ring_top)
            key = f"{name}|{cap}|raise0"
            allres["runs"][key] = {k: v for k, v in r0.items() if k != "parts"}
            if cap == "below_ring":
                rr = run(az, cap, False, r0["need_top_raise"], fixed, ring_top)
                allres["runs"][f"{name}|{cap}|raise{r0['need_top_raise']}"] = {k: v for k, v in rr.items() if k != "parts"}
                rb = run(az, cap, True, r0["need_top_raise"], fixed, ring_top)
                allres["runs"][f"{name}|{cap}|raise{r0['need_top_raise']}|bearing"] = {k: v for k, v in rb.items() if k != "parts"}
    # controls (T12a-11): NEMA 17 on a screw at r 160 must fail; iris pinion at a screw azimuth must fail
    ctl = run([30.0, 150.0, 270.0], "below_ring", False, 1000.0, fixed, ring_top)
    allres["control_iris_on_screw_azimuths"] = {"n_fail": ctl["n_fail"], "first": ctl["fails"][:3]}
    json.dump(allres, open(out / "fit.json", "w"), indent=1, default=str)
    for k, v in allres["runs"].items():
        lp = v["least_plan_overlapping_z"]
        print(f"{k}: fails {v['n_fail']}/{v['n_pairs_rule']}, least {v['least']['a']}|{v['least']['b']} "
              f"{v['least']['clear']}, least plan (z overlap) {lp['a']}|{lp['b']} {lp['plan']}, need_top_raise "
              f"{v['need_top_raise']}")
        for f in v["fails"][:8]:
            print("    FAIL", f["a"], f["b"], f["kind"], "plan", f["plan"], "z", f["z"])
    print("control fails:", allres["control_iris_on_screw_azimuths"]["n_fail"])
    return allres, fixed, ring_top


if __name__ == "__main__":
    res, fixed, ring_top = main(sys.argv[1])
    best = sys.argv[2] if len(sys.argv) > 2 else "A_0_120_240"
    rr = run(OPTIONS[best], "below_ring", False, res["runs"][f"{best}|below_ring|raise0"]["need_top_raise"], fixed, ring_top)
    plot(rr, fixed, Path(sys.argv[1]) / "fit_plan.png")
    print("SENTINEL fit done")
