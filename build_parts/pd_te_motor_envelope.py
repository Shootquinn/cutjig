"""te_motor_envelope (proxy, material none): NEMA 23 and NEMA 17 envelopes per box as Part::Feature solids, no Body (Sean's pd_fastener_heads.py pattern,
step8pd.proxy_part; parity skip rule FP-4, FP-10, FP-11, FP-12; TE-B1 accepts Part::Feature for te_ proxies, 12.6.1 A4). Step 12.6.4 lane B1.
Each instance is one fused solid in z_F (lobe frame rotated to the lobe azimuth): pilot boss (in the box pilot bore, line to line), front shaft (in the
coupling motor bore, line to line), body (frame square x body length behind the motor face r 257.83), rear keep-out (te_box.n23_rear_keepout 14 /
n17_rear_keepout 35, frame square), for the NEMA 23 four head reliefs D10 x 10 behind the 5 flange at the corner holes (ASSUMED; M5 heads
of the motor screws, Designer completeness fix 3), for the NEMA 17 four D3 x 4.5 tapped holes at the corners (ASSUMED), and for the NEMA 23 the side lead box over the rear 20 of the body, 35 above its +z_F face (te_box.n23_lead_box).
Run: freecadcmd build_parts/pd_te_motor_envelope.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_b1_common as C  # noqa: E402  (sets STEP8_PD_DIR before step8pd)
import step8pd as pd  # noqa: E402

PART = "te_motor_envelope"


def ids(d):
    return [(f"{PART}_{d['motor_of'][s]}_{int(a)}", s, a) for a in d["lobes"] for s in ("drill", "iris")]


def envelope(d, s):
    mk = d["motor_of"][s]
    m = d[mk]
    z, f, h = d["z_stub"][s], d["mf_r"], m["sq"] / 2.0
    parts = [C.cyl_x(m["pilot"][0], f - m["pilot"][1], f, 0.0, z),
             C.cyl_x(d["motor_shaft_d"][mk], f - d["motor_shaft_l"][mk], f, 0.0, z),
             C.box(f, f + m["body"] + m["rear"], -h, h, z - h, z + h)]
    env = C.fuse_all(parts)
    if mk == "n23":                    # relief behind the flange at each corner hole for the M5 heads (screws in from the motor side; Designer fix 3)
        rd, rl = d["n23_head_relief"]
        r0 = f + d["n23_flange_t"]
        hb = m["bolt_sq"] / 2.0
        for t, zz in ((-hb, z - hb), (hb, z - hb), (hb, z + hb), (-hb, z + hb)):
            env = env.cut(C.cyl_x(rd, r0, r0 + rl, t, zz))
            # open each relief to its body corner: the D10 relief alone stops 0.03 short of the square faces and leaves an enclosed void
            # (5 shells on 1 solid, Sean's FP-7 shells == solids, 11e5b2c); behind the flange corners of a NEMA 23 is open space
            st, sz = (1.0 if t > 0 else -1.0), (1.0 if zz > z else -1.0)
            t0, t1 = sorted((t, st * (h + 1.0)))
            z0, z1 = sorted((zz, z + sz * (h + 1.0)))
            env = env.cut(C.box(r0, r0 + rl, t0, t1, z0, z1))
        env = env.removeSplitter()
        env = env.Solids[0] if len(env.Solids) == 1 else env
    if mk == "n17":                    # tapped corner holes for the M3 screws driven from inside the box (ASSUMED depth: screw past the wall + 0.5)
        hb = m["bolt_sq"] / 2.0
        dep = d["n17_tap_relief_depth"]
        for t, zz in ((-hb, z - hb), (hb, z - hb), (hb, z + hb), (-hb, z + hb)):
            env = env.cut(C.cyl_x(d["n17_screw"][0], f, f + dep, t, zz))
        env = env.removeSplitter()
        env = env.Solids[0] if len(env.Solids) == 1 else env
    parts = [env]
    if m["lead"]:
        L, w, ht = m["lead"]
        parts.append(C.box(f + m["body"] - L, f + m["body"], -w / 2, w / 2, z + h, z + h + ht))
    return C.fuse_all(parts)



def preflight_check(d):
    """Proxy part: no Body to compare (FP-4/10/11/12 skipped by rule). The stored Part::Feature shapes are compared with the envelopes rebuilt from the
    current params; a difference is reported (the proxy is regenerated from params, never edited by hand)."""
    import FreeCAD as App
    path = pd.PART_DIR / f"{PART}.FCStd"
    if not path.is_file():
        print(f"PREFLIGHT {PART}: no FCStd at {path}, build from params", flush=True)
        return
    doc = App.openDocument(str(path))
    try:
        for iid, s, a in ids(d):
            o = doc.getObject(iid)
            new = C.rotated(envelope(d, s), a)
            if o is None:
                print(f"PREFLIGHT {PART}/{iid}: absent, built from params", flush=True)
                continue
            x = o.Shape.cut(new).Volume + new.cut(o.Shape).Volume
            print(f"PREFLIGHT {PART}/{iid}: xor {x:.4g} mm3 against params ({'match' if x <= 1e-5 * new.Volume else 'params changed; regenerated'})", flush=True)
    finally:
        App.closeDocument(doc.Name)


def save_proxy(shapes, source):
    """step8pd.proxy_part in this script (the document is created here, after preflight_check in main(); F-14 / TE-B11 read that order):
    one Part::Feature per instance, Name and Label = the id, in one group named after the part, ParamsSha256 and Source on each; save, reload, check."""
    import hashlib
    import json
    import FreeCAD as App
    doc = App.newDocument(PART)
    grp = doc.addObject("App::DocumentObjectGroup", "Group")
    grp.Label = PART
    sha = hashlib.sha256(json.dumps(pd.params_slice(), sort_keys=True).encode()).hexdigest()
    want = {}
    for iid, sh in shapes:
        o = doc.addObject("Part::Feature", iid)
        o.Label = iid
        o.Shape = sh
        for name, val in (("ParamsSha256", sha), ("Source", source)):
            o.addProperty("App::PropertyString", name, "Build")
            setattr(o, name, val)
        grp.addObject(o)
        want[iid] = o.Shape.Volume
    doc.recompute()
    path = pd.PART_DIR / f"{PART}.FCStd"
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.saveAs(str(path))
    App.closeDocument(doc.Name)
    d2 = App.openDocument(str(path))
    try:
        got = {o.Label: o.Shape.Volume for o in d2.Objects if o.TypeId == "Part::Feature"}
        bodies = [o for o in d2.Objects if o.TypeId == "PartDesign::Body"]
    finally:
        App.closeDocument(d2.Name)
    if bodies or set(got) != set(want) or any(abs(got[i] - want[i]) > 1e-6 * max(1.0, want[i]) for i in want):
        raise RuntimeError(f"{PART}: reload check failed ({len(got)} of {len(want)} instances, {len(bodies)} Bodies)")
    print(f"{pd.SENTINEL} {PART} {len(want)} Part::Feature, no Body, params {sha[:12]}", flush=True)


def main():
    p = C.params()
    d = C.dims(p)
    preflight_check(d)
    shapes = [(iid, C.rotated(envelope(d, s), a)) for iid, s, a in ids(d)]
    save_proxy(shapes, "build_parts/pd_te_motor_envelope.py envelope()")
    C.write_record(PART, {
        "module": "build_parts/pd_te_motor_envelope.py", "make": "bought", "material": "none", "rotates": False,
        "features": ["pilot boss", "front shaft", "body", "rear keep-out", "lead box (NEMA 23)"], "ids": [i for i, _, _ in ids(d)],
        "mass_kg_each": {iid: d[d["motor_of"][s] + "_mass_kg"] for iid, s, a in ids(d)},
        "mass_basis": "catalogue motor mass (ASSUMED): 23HS30-3004S 1.15 kg, 17HS19-2004S1 0.39 kg; keep-outs carry no mass",
        "instance_extra": {iid: {"motor": d["motor_of"][s], "model": "23HS30-3004S" if s == "drill" else "17HS19-2004S1", "lobe_deg": a,
                                 "axis_z_F": d["z_stub"][s]} for iid, s, a in ids(d)},
        "note": "proxy (keep-out envelope, F27 clash input); Part::Feature per instance, no Body",
        "purchase": "3 x NEMA 23 + 3 x NEMA 17, on hand / found (R5); acceptance at the 12.6.8 buy-list walk"})


pd.run(main)
