"""Locked-span compare (Step 16.0). Usage: python -X utf8 compare_locked.py OUTLINE DRAFT [> report]
Prints each LOCKED span id with identical/DIFFERS and the sha256 prefix of the outline span text.
Exit 0 when every span in OUTLINE has byte-identical text in DRAFT and DRAFT has no extra span; 1 otherwise."""
import re,sys,hashlib
def spans(p):
    t=open(p,encoding="utf-8").read()
    return dict(re.findall(r"<!-- LOCKED (L\d+) -->\n(.*?)\n<!-- /LOCKED \1 -->",t,re.S))
a,b=spans(sys.argv[1]),spans(sys.argv[2])
bad=[k for k in a if a[k]!=b.get(k)]+[k for k in b if k not in a]
for k in a: print(k,"identical" if a[k]==b.get(k) else "DIFFERS",hashlib.sha256(a[k].encode()).hexdigest()[:16])
print(f"spans {len(a)} / {len(b)}; differ {len(bad)}"); sys.exit(1 if bad else 0)
