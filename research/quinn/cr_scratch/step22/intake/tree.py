import re,sys
t=open(sys.argv[1],encoding='latin-1').read()
ents={}
for m in re.finditer(r'#(\d+)\s*=\s*([A-Z_]+)\s*\((.*?)\)\s*;',t,re.S):
    ents[m.group(1)]=(m.group(2),m.group(3))
prod={k:(re.match(r"\s*'(?:[^']|'')*'\s*,\s*'((?:[^']|'')*)'",v[1]) or re.match('(.*)',v[1][:60])).group(1) for k,v in ents.items() if v[0]=='PRODUCT'}
pdf={}
for k,v in ents.items():
    if v[0].startswith('PRODUCT_DEFINITION_FORMATION'):
        refs=re.findall(r'#(\d+)',v[1]); pdf[k]=prod.get(refs[-1])
pd={}
for k,v in ents.items():
    if v[0]=='PRODUCT_DEFINITION':
        refs=re.findall(r'#(\d+)',v[1]); pd[k]=pdf.get(refs[0])
ch={}
for k,v in ents.items():
    if v[0]=='NEXT_ASSEMBLY_USAGE_OCCURRENCE':
        refs=re.findall(r'#(\d+)',v[1]); ch.setdefault(pd[refs[0]],[]).append(pd[refs[1]])
def show(n,d=0):
    print('  '*d+str(n))
    for c in ch.get(n,[]): show(c,d+1)
show('CUT JIG - QMOD')
