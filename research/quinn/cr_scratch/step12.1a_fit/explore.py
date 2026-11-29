import sys
sys.dont_write_bytecode = True
SK = r"C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig\docs\sketches"
sys.path.insert(0, SK)
import sketch_loader, check_stack
P = sketch_loader.Params(None, None)
spec = sketch_loader.load_spec(SK + r"\s2_spec.yaml")
st = check_stack.evaluate_spec(P, spec)
for row in spec["features"]:
    fid = row["id"]
    bands = []
    for pid, pr in st["poses"].items():
        r = pr["features"].get(fid)
        if r and "z_min" in r:
            bands.append(f"{pid}:{r['z_min']:.1f}-{r['z_max']:.1f}")
    r = st["poses"]["load"]["features"].get(fid, {})
    geo = ""
    if r.get("place"): pl=r["place"]; geo=f"place {pl['footprint']} r{pl['r_in']:.1f}-{pl['r_out']:.1f} th{pl['theta']:.0f} w{pl['half_width']:.1f} rot{pl['rot']}"
    elif r.get("plan_pieces"): geo=f"poly x{r['plan_x']} y{r['plan_y']}"
    elif row.get("section"): geo=f"section {row['section']}"
    print(fid, "M" if row.get("moves") else "F", "REF" if row.get("reference") else "", row.get("kind"), geo, " ".join(bands))
