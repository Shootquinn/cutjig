# Step 12.1a T12a-13 (SE FIX 2): planetary core axial length, spider plate outer face to spider plate
# outer face, read from the exact BREP faces of the PSRU STEP (psru_dump.py stage 1, global placement).
# Output spider = s005 (SOLID), input spider = s013 (COMPOUND). Lists every planar face with normal +-Z.
import os, json, math, time
import Part

HERE = r"C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig\research\quinn\cr_scratch\step12.1a_intake"
BREP = os.path.join(HERE, "psru_brep")
t0 = time.time()


def planes(fn):
    s = Part.Shape(); s.read(os.path.join(BREP, fn))
    rows = []
    for i, f in enumerate(s.Faces):
        su = f.Surface
        if su.__class__.__name__ != "Plane":
            continue
        pr = f.ParameterRange
        n = f.normalAt(0.5 * (pr[0] + pr[1]), 0.5 * (pr[2] + pr[3]))
        if abs(abs(n.z) - 1) > 1e-6:
            continue
        zs = [v.Point.z for v in f.Vertexes]
        rmax = max(math.hypot(v.Point.x, v.Point.y) for v in f.Vertexes) if f.Vertexes else 0.0
        bb = f.BoundBox
        rows.append(dict(face=i, nz=round(n.z, 6), z=round(bb.ZMin, 5), z_spread=round(bb.ZMax - bb.ZMin, 7),
                         area=round(f.Area, 2), r_bbox=round(max(abs(bb.XMin), abs(bb.XMax), abs(bb.YMin), abs(bb.YMax)), 3),
                         r_vert=round(rmax, 3)))
    bb = s.BoundBox
    return rows, [round(v, 5) for v in (bb.ZMin, bb.ZMax)], round(s.Volume, 2)


out = {}
for key, fn in (("output_spider", "s005.brep"), ("input_spider", "s013.brep")):
    rows, zr, vol = planes(fn)
    rows.sort(key=lambda r: r["z"])
    out[key] = dict(file=fn, bbox_z=zr, vol=vol, planes=rows)
    print(key, fn, "bbox z", zr, "vol", vol)
    for r in rows:
        print("  ", r)

# outer plate faces: the largest-area -Z face of the output spider plate (z near -13.6) and the largest-area
# +Z face of the input spider plate (z near 86.1)
o = [r for r in out["output_spider"]["planes"] if r["nz"] < 0 and -20 < r["z"] < -5]
i = [r for r in out["input_spider"]["planes"] if r["nz"] > 0 and 80 < r["z"] < 92]
fo = max(o, key=lambda r: r["area"]); fi = max(i, key=lambda r: r["area"])
core = fi["z"] - fo["z"]
out["core"] = dict(output_plate_face=fo, input_plate_face=fi, core=round(core, 5),
                   tol=max(fo["z_spread"], fi["z_spread"]))
print("CORE output plate face z %.5f (area %.1f), input plate face z %.5f (area %.1f), core %.5f"
      % (fo["z"], fo["area"], fi["z"], fi["area"], core))
json.dump(out, open(os.path.join(HERE, "core_length_r6.json"), "w"), indent=1)
print("SENTINEL core_length_r6 done %.1f s" % (time.time() - t0))
