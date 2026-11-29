"""Flange.3mf (BCTJ, 2026-11-25) against N42 / Flange.stl (R3). Mesh volume, area, bbox, radial extents.
Control: the same probe on Flange.stl must reproduce the intake STL numbers (volume 199624.6, z extent 48.453, r max 81.44).
Usage: python -I flange_3mf.py <copy.3mf> <copy.stl> <out.json>"""
import json
import struct
import sys
import zipfile
import xml.etree.ElementTree as ET

import numpy as np

NS = "{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}"


def mesh_stats(V, T):
    a, b, c = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]
    vol = np.einsum("ij,ij->i", a, np.cross(b, c)).sum() / 6.0
    area = 0.5 * np.linalg.norm(np.cross(b - a, c - a), axis=1).sum()
    lo, hi = V.min(0), V.max(0)
    cx, cy = (lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2
    r = np.hypot(V[:, 0] - cx, V[:, 1] - cy)
    zr = hi[2] - lo[2]
    # radius of the upper and lower 20 percent of the height (brim and crown bands)
    top = V[:, 2] > hi[2] - 0.2 * zr
    bot = V[:, 2] < lo[2] + 0.2 * zr
    return {"volume": float(abs(vol)), "area": float(area), "bbox_lo": lo.tolist(), "bbox_hi": hi.tolist(),
            "extent": (hi - lo).tolist(), "r_max": float(r.max()),
            "r_max_top20": float(r[top].max()), "r_max_bot20": float(r[bot].max()),
            "n_tri": int(len(T)), "n_vert": int(len(V))}


def parse_transform(s):
    m = [float(x) for x in s.split()]
    M = np.eye(4)
    M[:3, :3] = np.array(m[:9]).reshape(3, 3)  # 3MF row-vector convention: p' = p M
    M[3, :3] = m[9:12]
    return M


def read_3mf(path):
    z = zipfile.ZipFile(path)
    root = ET.fromstring(z.read("3D/3dmodel.model"))
    unit = root.get("unit", "millimeter")
    objs = {}
    for ob in root.iter(NS + "object"):
        mesh = ob.find(NS + "mesh")
        if mesh is None:
            continue
        V = np.array([[float(v.get("x")), float(v.get("y")), float(v.get("z"))]
                      for v in mesh.find(NS + "vertices")])
        T = np.array([[int(t.get("v1")), int(t.get("v2")), int(t.get("v3"))]
                      for t in mesh.find(NS + "triangles")])
        objs[ob.get("id")] = (V, T)
    items = []
    build = root.find(NS + "build")
    for it in build.findall(NS + "item"):
        V, T = objs[it.get("objectid")]
        M = parse_transform(it.get("transform")) if it.get("transform") else np.eye(4)
        Vh = np.c_[V, np.ones(len(V))] @ M
        items.append((it.get("objectid"), it.get("transform"), Vh[:, :3], T))
    return unit, items


def read_stl(path):
    data = open(path, "rb").read()
    n = struct.unpack("<I", data[80:84])[0]
    if 84 + 50 * n == len(data):
        rec = np.frombuffer(data[84:], dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]))
        P = rec["v"].reshape(-1, 3).astype(float)
    else:
        P = np.array([[float(x) for x in ln.split()[1:4]] for ln in data.decode().splitlines()
                      if ln.strip().startswith("vertex")])
    V, inv = np.unique(P, axis=0, return_inverse=True)
    return V, inv.reshape(-1, 3)


def main(p3mf, pstl, out):
    unit, items = read_3mf(p3mf)
    res = {"unit": unit, "items": []}
    for oid, tr, V, T in items:
        st = mesh_stats(V, T)
        st.update({"objectid": oid, "transform": tr})
        res["items"].append(st)
    V, T = read_stl(pstl)
    res["stl_control"] = mesh_stats(V, T)
    res["n42_step_ref"] = {"volume": 199461.5, "area": 71910.3, "z_extent": 27.686 + 20.767, "r_max": 81.44,
                           "source": "step12.1_engineer_cad_intake.md section 4, MEASURED"}
    json.dump(res, open(out, "w"), indent=1)
    print(json.dumps(res, indent=1))
    print("SENTINEL flange_3mf done")


if __name__ == "__main__":
    main(*sys.argv[1:4])
