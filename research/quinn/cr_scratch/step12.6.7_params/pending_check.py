"""List every '# PARAMS-PENDING <key>' constant in the 12.6.6a builders and pd_top_ring.py with the params value beside it."""
import ast, re, sys, yaml, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
FILES = ["pd_te_backcap.py", "pd_te_drill_flange_6a.py", "pd_te_psru_housing.py", "pd_te_spider_out_6a.py", "pd_top_ring.py"]
P = yaml.safe_load((ROOT / "params.yaml").read_text(encoding="utf-8"))
ALIAS = {"top_ring": "te_top_ring"}   # builder marker section -> params section (te_ prefix: jig_scope split)
def pget(key):
    sec, leaf = key.split(".", 1); sec = ALIAS.get(sec, sec)
    s = P.get(sec)
    if not isinstance(s, dict) or leaf not in s: return None, False
    return s[leaf]["value"], True
def norm(v):
    if isinstance(v, (tuple, list)): return [norm(x) for x in v]
    if isinstance(v, dict): return {k: norm(x) for k, x in v.items()}
    if isinstance(v, (int, float)) and not isinstance(v, bool): return float(v)
    return v
# special forms: builder constant -> how it maps to the params value
def compare(names, vals, key, pv):
    b = vals[0] if len(vals) == 1 else list(vals)
    if key == "te_backcap.skirt_bore_d": return norm(b * 2) == norm(pv), b * 2
    if key == "te_backcap.style": return norm(list(vals)) == norm(pv), list(vals)
    if key == "top_ring.break_skip": return norm(list(vals)) == norm(pv), list(vals)
    if isinstance(b, dict) and isinstance(pv, dict):   # subset match: every builder field equals params
        bad = {k: (b[k], pv.get(k)) for k in b if norm(b[k]) != norm(pv.get(k))}
        return not bad, b if not bad else bad
    if key == "te_psru.housing_screw" and names == ["HS_SCREW"]:
        ok = pv.get("screw") == b[0] and norm(pv.get("length")) == norm(b[1]) and norm(pv.get("bear_r")) == norm(b[2])
        return ok, b
    return norm(b) == norm(pv), b
rows, bad = [], []
for fn in FILES:
    src = (ROOT / "build_parts" / fn).read_text(encoding="utf-8")
    for ln, line in enumerate(src.splitlines(), 1):
        m = re.search(r"#.*PARAMS-PENDING\s+([a-z_0-9]+\.[a-z_0-9]+)", line)
        if not m or line.lstrip().startswith("#"): continue
        key = m.group(1)
        code = line.split("#", 1)[0]
        node = ast.parse(code.strip()).body[0]
        tgts = node.targets[0]
        names = [t.id for t in tgts.elts] if isinstance(tgts, ast.Tuple) else [tgts.id]
        v = ast.literal_eval(node.value) if not isinstance(node.value, ast.Call) else ast.literal_eval(ast.Dict(keys=[ast.Constant(k.arg) for k in node.value.keywords], values=[k.value for k in node.value.keywords]))
        vals = list(v) if len(names) > 1 else [v]
        pv, present = pget(key)
        if not present:
            rows.append((fn, ln, "/".join(names), key, vals, None, "ABSENT")); bad.append(rows[-1]); continue
        ok, shown = compare(names, vals, key, pv)
        rows.append((fn, ln, "/".join(names), key, shown, pv, "OK" if ok else "MISMATCH"))
        if not ok: bad.append(rows[-1])
for r in rows:
    print(f"{r[6]:8s} {r[0]}:{r[1]} {r[2]} -> {r[3]} builder={json.dumps(norm(r[4]))} params={json.dumps(norm(r[5]))}")
print(f"PENDING_CHECK {len(rows)} constants, {len(rows) - len(bad)} OK, {len(bad)} not OK")
