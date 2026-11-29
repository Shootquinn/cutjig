import re, sys
p = sys.argv[1]; t = open(p, encoding="utf-8").read().splitlines()
n = sum(len(l.split()) for l in t if not l.lstrip().startswith("|") and "WORDCOUNT" not in l and not l.startswith("Word count"))
s = open(p, encoding="utf-8").read().replace("WORDCOUNT", str(n))
open(p, "w", encoding="utf-8").write(s); print(n); print("SENTINEL wordcount.py done")
