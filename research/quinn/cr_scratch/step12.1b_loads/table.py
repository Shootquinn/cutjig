"""Summary table rows from loads.json (governing normal case, WTIL as drawn, F). Prints markdown."""
import json, os
d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "loads.json")))
NORMAL = ["W", "W_cf", "WT", "WTI"]
def best(mid, cases):
    rows = [(r["ratio"], cn, r) for cn in cases for r in d["cases"][cn]["members"][mid] if r["ratio"] is not None]
    return max(rows, key=lambda t: t[0])
print("| Case | Member | Quantity | Value | Allowable | Ratio | Tag | Allowable source |")
print("|---|---|---|---|---|---|---|---|")
for mid in d["member_ids"]:
    for cases in (NORMAL, ["WTIL"], ["F"]):
        r, cn, row = best(mid, cases)
        if cases == ["WTIL"] and r < 0.1:
            continue
        print(f"| {cn} | {mid} | {row['quantity']} | {row['value']} {row['unit']} | {row['allowable']} | {row['ratio']} | DERIVED; allow {row['allow_tag']} | {row['allow_src']} |")
print("SENTINEL table.py done")
