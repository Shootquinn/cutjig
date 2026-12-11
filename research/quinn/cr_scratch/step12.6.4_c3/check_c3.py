"""Lane C3 checks and renders. freecadcmd from the repo root. Read-only on every FCStd.
Writes results/topend/c3_tooth_check.json (tooth surface samples, counts, hands), results/topend/c3_fits.json (solids, meshes, fits, seat, rod),
output/topend/renders/c3_<part>.png. Sentinel C3_CHECK_OK."""
import json
import math
import os
import pathlib
import sys
import time

ROOT = pathlib.Path(os.getcwd())
sys.path.insert(0, str(ROOT / "build_parts"))
import FreeCAD as App  # noqa: E402
import Part  # noqa: E402

V = App.Vector
CACHE = ROOT / "parts_cache" / "topend"
OUT_T = ROOT / "results" / "topend" / "c3_tooth_check.json"
OUT_F = ROOT / "results" / "topend" / "c3_fits.json"
RDIR = ROOT / "output" / "topend" / "renders"
SAMPLES = ROOT / "results" / "topend" / "geometry_samples.json"
MINE = ("te_planet_out", "te_planet_in", "te_ring_out", "te_ring_in", "te_spider_out", "te_spider_in", "te_sun_shaft")
t0 = time.time()
import faulthandler
_FH = open(ROOT / 'research/quinn/cr_scratch/step12.6.4_c3/logs/check_c3_fault.txt', 'w')
faulthandler.enable(_FH)


def stage(*a):
    print('C3_STAGE', round(time.time() - t0, 1), *a, flush=True)


def com(sh):
    ss = sh.Solids
    vol = sum(x.Volume for x in ss)
    c = V(0, 0, 0)
    for x in ss:
        c = c + x.CenterOfMass * (x.Volume / vol)
    return c


def grown(bb, g):
    b = App.BoundBox(bb)
    b.enlarge(g)
    return b


def clip_pair(A, B, box):
    """Both shapes cut to one box (lane C2 P4b clip): A and B common with the box solid."""
    bx = Part.makeBox(box.XLength, box.YLength, box.ZLength, V(box.XMin, box.YMin, box.ZMin))
    return A.common(bx), B.common(bx)


def solid1(sh):
    return sh.Solids[0] if sh.ShapeType == "Compound" and len(sh.Solids) == 1 else sh


def load(pid):
    """{label: shape} of the Bodies (or root Part::Features) of parts_cache/topend/<pid>.FCStd, global."""
    doc = App.openDocument(str(CACHE / f"{pid}.FCStd"))
    try:
        out = {}
        for o in doc.Objects:
            if o.TypeId == "PartDesign::Body" or (o.TypeId == "Part::Feature" and not o.getParentGeoFeatureGroup()):
                out[o.Label] = solid1(Part.getShape(o).copy())
        return out
    finally:
        App.closeDocument(doc.Name)


recs = {pid: json.loads((CACHE / f"{pid}.json").read_text(encoding="utf-8")) for pid in MINE if (CACHE / f"{pid}.json").is_file()}
shapes, owner = {}, {}
for pid in recs:
    for lab_, sh in load(pid).items():
        if lab_ in [i["id"] for i in recs[pid]["instances"]]:
            shapes[lab_] = sh
            owner[lab_] = pid
others = {}
for jp in sorted(CACHE.glob("*.json")):
    if jp.stem in MINE or not (CACHE / f"{jp.stem}.FCStd").is_file():
        continue
    r = json.loads(jp.read_text(encoding="utf-8"))
    ids = [i["id"] for i in r.get("instances", [])]
    for lab_, sh in load(jp.stem).items():
        if lab_ in ids:
            others[lab_] = (jp.stem, sh)

stage('loaded', len(shapes), len(others))
STAGE_F = ROOT / "research/quinn/cr_scratch/step12.6.4_c3/logs/c3_stage_results.json"
KEY = {pid: os.path.getmtime(CACHE / f"{pid}.FCStd") for pid in recs}
saved = json.loads(STAGE_F.read_text(encoding="utf-8")) if STAGE_F.is_file() else {}
if saved.get("key") != KEY:
    saved = {"key": KEY}


def save_stage(name, val):
    saved[name] = val
    STAGE_F.write_text(json.dumps(saved, indent=1, default=str), encoding="utf-8")
    stage("saved", name)


res = {"solids": {}, "teeth": {}, "hands": {}, "meshes": [], "fits": [], "sweep_mine": {}, "seat": None, "rod": None}
# ---- solids
for iid, sh in shapes.items():
    res["solids"][iid] = {"valid": sh.isValid(), "solids": len(sh.Solids), "shells": len(sh.Shells), "volume": round(sh.Volume, 3),
                          "faces": len(sh.Faces)}


# ---- tooth counts (probe_topend.count_teeth method, instance-level entries)
def count_teeth(sh, e):
    (px, py, pz), (dx, dy, dz) = e["axis"]
    lo, hi = e["band"]
    d = V(dx, dy, dz).normalize()
    base = V(px, py, pz) + d * lo
    shell = Part.makeCylinder(e["r"] + 0.1, hi - lo, base, d).cut(Part.makeCylinder(e["r"] - 0.1, hi - lo, base, d))
    return sh.common(shell).Solids


for pid, r in (recs.items() if "teeth" not in saved else []):
    for ins in r["instances"]:
        for e in ins.get("teeth", []):
            stage('teeth', ins['id'], e['name'])
            sols = count_teeth(shapes[ins["id"]], e)
            res["teeth"][f"{ins['id']}/{e['name']}"] = len(sols)
            # hand: the tooth nearest the member's tooth-0 (or space-0 neighbour) azimuth, its angle at the band ends of the shell common
            cx, cy = e["axis"][0][0], e["axis"][0][1]
            lo, hi = e["band"]
            s0 = sols[0]
            angs = []
            for zz in (lo + 0.5, hi - 0.5):
                cut = s0.common(Part.makeBox(400, 400, 0.4, V(cx - 200, cy - 200, zz - 0.2)))
                ss = cut.Solids
                vol = sum(x.Volume for x in ss)
                c = V(0, 0, 0)
                for x in ss:
                    c = c + x.CenterOfMass * (x.Volume / vol)
                angs.append(math.degrees(math.atan2(c.y - cy, c.x - cx)))
            da = (angs[1] - angs[0] + 180) % 360 - 180
            res["hands"][f"{ins['id']}/{e['name']}"] = {"dtheta_deg_over_band": round(da, 4), "hand_built": "R" if da > 0 else "L"}

if "teeth" in saved:
    res["teeth"], res["hands"] = saved["teeth"], saved["hands"]
else:
    save_stage("teeth", res["teeth"])
    save_stage("hands", res["hands"])
# ---- tooth surface samples (TE-B15 method)
smp = json.loads(SAMPLES.read_text(encoding="utf-8"))
ts = dict(saved.get("tooth_surface", {}))
for member, m in (smp["members"].items() if "tooth_surface" not in saved else []):
    if not member.startswith("psru_"):
        continue
    sh = shapes.get(m["instance"])
    if sh is None:
        ts[member] = {"n": 0, "max_dist": None, "error": f"instance {m['instance']} not built"}
        continue
    stage('samples', member)
    d = [sh.distToShape(Part.Vertex(V(*pt)))[0] for pt in m["points"]]
    ts[member] = {"instance": m["instance"], "n": len(d), "max_dist": max(d), "pass": max(d) <= 0.01}
res["tooth_surface"] = ts
if "tooth_surface" not in saved:
    save_stage("tooth_surface", ts)
OUT_T.parent.mkdir(parents=True, exist_ok=True)
OUT_T.write_text(json.dumps({"sentinel": "C3_TOOTH_CHECK_OK", "tooth_surface": ts, "teeth": res["teeth"], "hands": res["hands"]}, indent=1), encoding="utf-8")

# ---- meshes at the drawn phase
res["meshes"] = list(saved.get("meshes", []))
done_m = {(m["a"], m["b"]) for m in res["meshes"]}
for pid, r in recs.items():
    for ins in r["instances"]:
        for other in ins.get("meshes_with", []):
            if ins["id"] < other and other in shapes and (ins["id"], other) not in done_m:
                stage('mesh', ins['id'], other)
                a, b = shapes[ins["id"]], shapes[other]
                # clip box: the planet bounding box grown 3 mm; sun or ring cut to the same box
                pl = a if a.BoundBox.DiagonalLength < b.BoundBox.DiagonalLength else b
                box = grown(pl.BoundBox, 3.0)
                ac, bc = clip_pair(a, b, box)
                res["meshes"].append({"a": ins["id"], "b": other, "common_mm3": round(ac.common(bc).Volume, 6), "least": round(ac.distToShape(bc)[0], 4),
                                      "clip_box": [round(x, 3) for x in (box.XMin, box.YMin, box.ZMin, box.XMax, box.YMax, box.ZMax)]})
                save_stage("meshes", res["meshes"])


# ---- fits against B2 and C1 parts and among mine
def pair(a, b, want, note):
    A = shapes.get(a) if a in shapes else (others.get(a) or (None, None))[1]
    Bs = shapes.get(b) if b in shapes else (others.get(b) or (None, None))[1]
    if A is None or Bs is None:
        res["fits"].append({"a": a, "b": b, "missing": True, "note": note})
        return
    stage('fit', a, b)
    g = max(3.0, want + 2.0)
    ba, bb = grown(A.BoundBox, g), grown(Bs.BoundBox, g)
    if ba.intersect(bb):
        box = ba.intersected(bb)
        A, Bs = clip_pair(A, Bs, box)
    c = A.common(Bs).Volume if A.Solids and Bs.Solids else 0.0
    dd = A.distToShape(Bs)[0] if A.Faces and Bs.Faces else float("inf")
    res["fits"].append({"a": a, "b": b, "common_mm3": round(c, 6), "least": round(dd, 4), "want_least": want, "pass": c <= 0.01 and abs(dd - want) <= 0.005,
                        "note": note})


po = sorted(i for i in shapes if i.startswith("te_planet_out_"))
pi = sorted(i for i in shapes if i.startswith("te_planet_in_"))
pin_o = {k: v for k, v in others.items() if v[0] == "te_planet_pin_out"}
pin_i = {k: v for k, v in others.items() if v[0] == "te_planet_pin_in"}


def nearest(iid, pool):
    c = com(shapes[iid])
    return min(pool, key=lambda k: math.hypot(com(pool[k][1]).x - c.x, com(pool[k][1]).y - c.y))


for p_ in po:
    pin = nearest(p_, pin_o)
    pair(p_, pin, 0.15, "output planet bore D20.3 on the D20 pin (12.6.5 running fit, te_psru.planet_bore_clear 0.3)")
    pair("te_spider_out", pin, 0.0, "pin in the spider blind hole, floor -111.10")
    for w in ("lo", "hi"):
        ws = {k: v for k, v in others.items() if k.startswith(f"te_thrust_washer_out_{w}")}
        pair(p_, nearest(p_, ws), 0.0, f"planet face on the {w} thrust washer")
for p_ in pi:
    pin = nearest(p_, pin_i)
    pair(p_, pin, 0.15, "input planet bore D16.3 on the D16 pin (12.6.5 running fit)")
    pair("te_spider_in", pin, 0.0, "pin in the spider blind hole, top -17.40")
    for w in ("lo", "hi"):
        ws = {k: v for k, v in others.items() if k.startswith(f"te_thrust_washer_in_{w}")}
        pair(p_, nearest(p_, ws), 0.0, f"planet face on the {w} thrust washer")
for k in pin_o:
    pair("te_carrier_out_top", k, 0.0, "pin top in the carrier ring")
pair("te_spider_out", "te_carrier_out_top", 0.0, "posts under the carrier ring, z_F -71.10")
for w in [k for k in others if k.startswith("te_thrust_washer_out_lo")]:
    pair("te_spider_out", w, 0.0, "lower output washer on the spider top -102.30")
for w in [k for k in others if k.startswith("te_thrust_washer_in_hi")]:
    pair("te_spider_in", w, 0.0, "upper input washer under the spider -26.20")
pair("te_spider_in", "te_sun_bushing_upper", 0.0, "bushing in the D30 counterbore")
pair("te_sun_shaft", "te_sun_bushing_upper", 0.1, "journal D24.8 in the D25 bushing (12.6.5 running fit, te_sun.journal_clear 0.2)")
pair("te_sun_shaft", "te_ptfe_washer_sun_upper", 0.0, "hub top -27.20 on the upper PTFE")
pair("te_spider_in", "te_ptfe_washer_sun_upper", 0.0, "upper PTFE under the input spider -26.20")
pair("te_spider_in", "te_ptfe_washer_aft", 0.0, "aft PTFE on the input spider top -14.20")
pair("te_spider_out", "te_ptfe_washer_bottom", 0.2, "bottom PTFE under the output spider: 0.20 running gap (Topologist ruling)")
pair("te_ring_out", "te_ring_spacer_lower", 0.0, "output ring on the lower spacer -88.30")
pair("te_ring_out", "te_ring_spacer_mid", 0.0, "mid spacer on the output ring -72.30")
pair("te_ring_in", "te_ring_spacer_mid", 0.0, "input ring on the mid spacer -56.20")
pair("te_ring_out", "te_backcap_cup", 0.0, "output ring OD in the cup D220 bore")
pair("te_ring_in", "te_backcap_cup", 0.0, "input ring OD in the cup bore and under the shoulder -40.20")
for k in [k for k in others if others[k][0] == "te_dowel_ring_pin"]:
    ring = "te_ring_out" if com(others[k][1]).z < -60 else "te_ring_in"
    pair(ring, k, 0.0, "ring pin D4 in the flat-floored ring hole, r 106")
pair("te_sun_shaft", "te_rod", 0.0, "rod hex in the sun socket, line-to-line")
pair("te_sun_shaft", "te_spider_out", 0.0, "seat: male cone on the female cone")
pair("te_sun_shaft", "te_carrier_out_top", 4.0, "waist D52 to the carrier ring bore r 30")
for k in [k for k in others if k.startswith("te_nut_carrier")]:
    pair("te_spider_out", k, 0.0, "carrier nut in the spider-rim pocket (proxy at te_psru.carrier_nut_z as built by B2)")

stage('sweep')
# ---- internal sweep: my instances against every instance in the cache
over = []
allsh = dict(shapes)
allsh.update({k: v[1] for k, v in others.items()})
n = 0
for a in sorted(shapes):
    for b in sorted(allsh):
        if b in shapes and b <= a:
            continue
        n += 1
        A, Bs = allsh[a], allsh[b]
        ba, bb = A.BoundBox, Bs.BoundBox
        if not ba.intersect(bb):
            continue
        A, Bs = clip_pair(A, Bs, grown(ba, 1.0).intersected(grown(bb, 1.0)))
        v = A.common(Bs).Volume if A.Solids and Bs.Solids else 0.0
        if v > 1e-9:
            over.append([a, b, round(v, 4)])
res["sweep_mine"] = {"pairs": n, "common_over_1e-9": over, "over_0.01": [x for x in over if x[2] > 0.01]}
save_stage("fits", res["fits"])
save_stage("sweep_mine", res["sweep_mine"])

# ---- seat and rod (TE-M7 method)
sun = shapes.get("te_sun_shaft")
if sun is not None:
    res["seat"] = {"least": sun.distToShape(shapes["te_spider_out"])[0], "common": sun.common(shapes["te_spider_out"]).Volume}
    af = 16.0
    ds, zs = [], []
    for f in sun.Faces:
        if type(f.Surface).__name__ != "Plane":
            continue
        nn = f.normalAt(0, 0)
        if abs(nn.z) > 1e-6:
            continue
        c = f.CenterOfMass
        dist = abs(c.x * nn.x + c.y * nn.y)
        if abs(dist - af / 2.0) <= 0.5 and math.hypot(c.x, c.y) < af:
            ds.append(dist)
            zs += [f.BoundBox.ZMin, f.BoundBox.ZMax]
    rod = others.get("te_rod", (None, None))[1]
    res["rod"] = {"sun_hex": {"af": 2 * sum(ds) / len(ds), "z": [min(zs), max(zs)], "n_faces": len(ds)} if ds else None,
                  "rod_z": [rod.BoundBox.ZMin, rod.BoundBox.ZMax] if rod else None}
    if rod and ds:
        res["rod"]["engagement"] = min(rod.BoundBox.ZMax, max(zs)) - max(rod.BoundBox.ZMin, min(zs))
        res["rod"]["floor_gap"] = rod.BoundBox.ZMin - min(zs)
    res["sun_com"] = list(com(sun))
for iid in ("te_ring_out", "te_ring_in", "te_spider_out", "te_spider_in"):
    if iid in shapes:
        res.setdefault("com", {})[iid] = [round(c, 5) for c in com(shapes[iid])]
for iid in po + pi:
    res.setdefault("com", {})[iid] = [round(c, 5) for c in com(shapes[iid])]

res["seconds"] = round(time.time() - t0, 1)
OUT_T.parent.mkdir(parents=True, exist_ok=True)
OUT_T.write_text(json.dumps({"sentinel": "C3_TOOTH_CHECK_OK", "tooth_surface": ts, "teeth": res["teeth"], "hands": res["hands"]}, indent=1), encoding="utf-8")
OUT_F.write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
print("C3_CHECK_OK", round(time.time() - t0, 1), "s", flush=True)

# ---- renders
if os.environ.get("C3_NO_RENDER") != "1":
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    RDIR.mkdir(parents=True, exist_ok=True)
    Lt = (0.4, -0.5, 0.75)
    for pid in recs:
        ids = [i["id"] for i in recs[pid]["instances"]]
        sh = Part.makeCompound([shapes[i] for i in ids]) if len(ids) > 1 else shapes[ids[0]]
        fig = plt.figure(figsize=(7, 6))
        ax = fig.add_subplot(111, projection="3d")
        pts, tri = sh.tessellate(0.15)
        polys, cols = [], []
        rgb = [0x55 / 255, 0x88 / 255, 0xC8 / 255]
        for t in tri:
            P = [pts[i] for i in t]
            nrm = (P[1] - P[0]).cross(P[2] - P[0])
            s = abs((nrm.x * Lt[0] + nrm.y * Lt[1] + nrm.z * Lt[2]) / (nrm.Length or 1.0))
            polys.append([(q.x, q.y, q.z) for q in P])
            cols.append([c * (0.35 + 0.65 * s) for c in rgb])
        ax.add_collection3d(Poly3DCollection(polys, facecolors=cols, edgecolors="none"))
        b = sh.BoundBox
        c = [(b.XMin + b.XMax) / 2, (b.YMin + b.YMax) / 2, (b.ZMin + b.ZMax) / 2]
        h = max(b.XLength, b.YLength, b.ZLength) / 2 * 1.05
        ax.set_xlim(c[0] - h, c[0] + h)
        ax.set_ylim(c[1] - h, c[1] + h)
        ax.set_zlim(c[2] - h, c[2] + h)
        ax.set_box_aspect((1, 1, 1))
        ax.view_init(elev=-30 if pid in ("te_spider_out", "te_sun_shaft") else 30, azim=-60)
        ax.set_xlabel("x_F")
        ax.set_ylabel("y_F")
        ax.set_zlabel("z_F")
        ax.set_title(f"{pid} ({len(ids)} inst, PETG) z_F {b.ZMin:.2f} to {b.ZMax:.2f}", fontsize=9)
        fig.savefig(RDIR / f"c3_{pid}.png", dpi=120)
        plt.close(fig)
    print(f"C3_RENDER_OK {len(recs)} PNG {time.time() - t0:.1f} s", flush=True)
