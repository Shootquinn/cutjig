import re,sys
s=open(sys.argv[1],encoding="utf-8").read()
print(sum(len(re.findall(r"\S+",l)) for l in s.splitlines() if not l.strip().startswith("|") and not l.startswith("Word count")))
