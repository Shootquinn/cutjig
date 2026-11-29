# Step 12.1a intake, stage 2: per-gear measurement from the stage-1 BREPs (global frame, gear axes || Z).
# Method (independent of step12.1_orch_count_teeth.py): intersect the solid with a circle at
# r_mid = (tip + root)/2 in a transverse plane; count material arcs = teeth. Tip and root from
# the extreme radii of the transverse section edges. Helix from the angular shift of the arc
# centres between two transverse planes 8 mm apart. Face width from the solid extent along Z.
import os, json, math
import FreeCAD as App
import Part

OUT = r"C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig\research\quinn\cr_scratch\step12.1a_intake"
rows = json.load(open(os.path.join(OUT, "psru_dump.json")))
GEARS = {0: "out planet 40 (a)", 1: "out planet 40 (b)", 2: "out planet 40 (c)", 3: "out sun 20",
         4: "out ring 100", 6: "in planet 20 (a)", 7: "in planet 20 (b)", 8: "in planet 20 (c)",
         9: "in planet 20 (d)", 10: "in planet 20 (e)", 11: "in sun 60", 12: "in ring 100"}
INTERNAL = {4, 12}

def section_radii(s, z, cx, cy):
    pl = Part.makePlane(800, 800, App.Vector(-400, -400, z), App.Vector(0, 0, 1))
    sec = s.section(pl)
    rr = []
    for e in sec.Edges:
        for p in e.discretize(Number=max(20, int(e.Length / 0.02))):
            rr.append(math.hypot(p.x - cx, p.y - cy))
    return rr

def arcs_at(s, z, r, cx, cy):
    c = Part.makeCircle(r, App.Vector(cx, cy, z), App.Vector(0, 0, 1))
    com = c.common(s)
    mids = []
    for e in com.Edges:
        if e.Length < 1e-3:
            continue
        p = e.valueAt(0.5 * (e.FirstParameter + e.LastParameter))
        a0 = math.atan2(e.Vertexes[0].Y - cy, e.Vertexes[0].X - cx)
        a1 = math.atan2(e.Vertexes[-1].Y - cy, e.Vertexes[-1].X - cx)
        mids.append((math.atan2(p.y - cy, p.x - cx), e.Length, a0, a1))
    # merge arcs split at the circle seam (endpoints coincide)
    n = len(mids)
    merged = n
    ends = [(m[2], m[3]) for m in mids]
    for i in range(n):
        for j in range(i + 1, n):
            for a in ends[i]:
                for b in ends[j]:
                    if abs(math.remainder(a - b, 2 * math.pi)) < 1e-6:
                        merged -= 1
    return merged, sorted(m[0] for m in mids), [m[1] for m in mids]

res = {}
for k, name in GEARS.items():
    r = rows[k]
    s = Part.read(os.path.join(OUT, "psru_brep", r["file"]))
    s = s.Solids[0]
    cx, cy = r["gplace"][0][0], r["gplace"][0][1]
    bb = s.BoundBox
    z0, z1 = bb.ZMin, bb.ZMax
    def nsec(z):
        pl = Part.makePlane(800, 800, App.Vector(-400, -400, z), App.Vector(0, 0, 1))
        return len(s.section(pl).Edges)
    zs = [z0 + 0.05 + i * 0.5 for i in range(int((z1 - z0 - 0.1) / 0.5) + 1)]
    toothed = [z for z in zs if nsec(z) > 10]
    def edge(zin, zout):
        for _ in range(14):
            zmid = 0.5 * (zin + zout)
            if nsec(zmid) > 10: zin = zmid
            else: zout = zmid
        return 0.5 * (zin + zout)
    ta = edge(toothed[0], max(z0, toothed[0] - 0.5)) if toothed[0] - 0.5 > z0 else z0
    tb = edge(toothed[-1], min(z1, toothed[-1] + 0.5)) if toothed[-1] + 0.5 < z1 else z1
    zm = 0.5 * (ta + tb)
    rr = section_radii(s, zm, cx, cy)
    rr.sort()
    if k in INTERNAL:
        tip = min(rr)
        band = [x for x in rr if x < tip + 8]
        root = max(band)
        outer = max(rr)
    else:
        tip = max(rr)
        band = [x for x in rr if x > tip - 8]
        root = min(band)
        outer = tip
    rmid = 0.5 * (tip + root)
    n_mid, ang_a, lens = arcs_at(s, zm, rmid, cx, cy)
    # helix: accumulate the arc-centre shift over 1 mm steps across the toothed face
    zz = [ta + 1.0 + i * 1.0 for i in range(int(tb - ta - 2.0) + 1)]
    tot = 0.0
    counts = []
    prev = None
    for z in zz:
        n_, A_, _ = arcs_at(s, z, rmid, cx, cy)
        counts.append(n_)
        if prev is not None and prev and A_:
            sh = [min((math.remainder(b - a, 2 * math.pi) for b in A_), key=abs) for a in prev]
            tot += sum(sh) / len(sh)
        prev = A_
    dz = zz[-1] - zz[0]
    dth = tot
    lead = 2 * math.pi * dz / dth if abs(dth) > 1e-9 else float("inf")
    beta_mid = math.degrees(math.atan(2 * math.pi * rmid / abs(lead))) if math.isfinite(lead) else 0.0
    hand = "R" if dth > 0 else ("L" if dth < 0 else "spur")
    na, nb = min(counts), max(counts)
    # cylinder faces: bore = smallest coaxial cylinder
    coax = sorted(set(round(c[0], 3) for c in r["cyl"] if abs(c[1][2]) > 0.999 and math.hypot(c[2][0] - cx, c[2][1] - cy) < 0.05))
    offax = [c for c in r["cyl"] if abs(c[1][2]) > 0.999 and math.hypot(c[2][0] - cx, c[2][1] - cy) > 0.05]
    holes = sorted(set((round(c[0], 3), round(math.hypot(c[2][0] - cx, c[2][1] - cy), 2)) for c in offax))
    res[name] = dict(k=k, label=r["label"], center=[cx, cy], z=[round(z0, 3), round(z1, 3)], body_len=round(z1 - z0, 3), teeth_z=[round(ta, 3), round(tb, 3)], face=round(tb - ta, 3),
                     tip_r=round(tip, 3), root_r=round(root, 3), outer_r=round(outer, 3), r_mid=round(rmid, 3),
                     teeth=n_mid, teeth_lo=na, teeth_hi=nb,
                     dtheta_deg=round(math.degrees(dth), 4), dz=round(dz,3), lead=round(lead, 2), beta_at_rmid=round(beta_mid, 3),
                     hand=hand, coax_cyl_r=coax, offaxis_holes=holes[:12], vol=round(s.Volume, 1))
    print(name, n_mid, na, nb, round(tip, 3), round(root, 3), hand, round(lead, 1), round(beta_mid,3), round(ta,3), round(tb,3), flush=True)

json.dump(res, open(os.path.join(OUT, "psru_gears.json"), "w"), indent=1)
print("SENTINEL psru_gears done")
