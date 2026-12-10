"""Reconcile the id map against the inventory and the plan.
Fails (exit 1) when an inventory id is missing from the map, an id is duplicated, an extra id appears,
a retired id has no reason, a disposition is not in the allowed set, or a plan_row is not a row of the plan.
Controls: --controls runs the zero control (clean copy passes) and the known-bad controls (one id deleted, one reason
blanked, one plan_row invented, one id duplicated) and reports each."""
import json,re,sys,copy,pathlib
ROOT=pathlib.Path(__file__).resolve().parent.parent
INV=str(ROOT/'research'/'sean'/'cr_scratch'/'step8.75_se_inventory.json')
MAP=str(ROOT/'research'/'sean'/'cr_scratch'/'step8.75_se_idmap.json')
PLAN=str(ROOT/'research'/'sean'/'jig_test_plan.md')
DISP={'keep','retire','rewrite','review'}

def plan_rows(path=PLAN):
    ids=set()
    for ln in open(path,encoding='utf-8'):
        m=re.match(r'^\|\s*([YGCSRPKTOF]-\d\d)\s*\|',ln)
        if m and len(re.split('(?<!'+chr(92)+chr(92)+')'+chr(92)+'|',ln.strip()))-2>=6: ids.add(m.group(1))
    return ids

def check(inv,mp,rows):
    errs=[]
    want=[i['id'] for i in inv]
    got=[m['id'] for m in mp]
    seen=set()
    for g in got:
        if g in seen: errs.append('duplicate id '+g)
        seen.add(g)
    for w in want:
        if w not in seen: errs.append('missing id '+w)
    ws=set(want)
    for g in got:
        if g not in ws: errs.append('extra id '+g)
    if got!=[g for g in want if g in set(got)] and not errs:
        errs.append('order differs from the inventory')
    for m in mp:
        for k in ('id','file','plan_row','disposition','reason'):
            if k not in m: errs.append('%s lacks key %s'%(m.get('id'),k))
        if m.get('disposition') not in DISP: errs.append('%s bad disposition %s'%(m['id'],m.get('disposition')))
        if m.get('disposition') in ('retire','rewrite','review') and not (m.get('reason') or '').strip(): errs.append('%s %s without a reason'%(m['id'],m['disposition']))
        if m.get('plan_row') and m['plan_row'] not in rows: errs.append('%s plan_row %s is not in the plan'%(m['id'],m['plan_row']))
    return errs

if __name__=='__main__':
    args=[a for a in sys.argv[1:] if not a.startswith('--')]
    plan=args[0] if args else PLAN
    inv=json.load(open(INV,encoding='utf-8')); mp=json.load(open(MAP,encoding='utf-8')); rows=plan_rows(plan)
    errs=check(inv,mp,rows)
    print('inventory %d, map %d, plan rows %d, errors %d'%(len(inv),len(mp),len(rows),len(errs)))
    for e in errs[:30]: print(e)
    if '--controls' in sys.argv:
        z=check(inv,copy.deepcopy(mp),rows); print('ZERO control (clean map): errors',len(z),'->','PASS' if not z else 'FAIL')
        a=copy.deepcopy(mp); del a[500]; r=check(inv,a,rows); print('KNOWN-BAD 1 (one id deleted): errors',len(r),'->','fires' if r else 'DID NOT FIRE'); print('   ',r[:1])
        b=copy.deepcopy(mp); k=[i for i,m in enumerate(b) if m['disposition']=='retire'][0]; b[k]['reason']=''; r=check(inv,b,rows); print('KNOWN-BAD 2 (retired id, no reason): errors',len(r),'->','fires' if r else 'DID NOT FIRE'); print('   ',r[:1])
        c=copy.deepcopy(mp); c[10]['plan_row']='G-99'; r=check(inv,c,rows); print('KNOWN-BAD 3 (plan_row G-99): errors',len(r),'->','fires' if r else 'DID NOT FIRE'); print('   ',r[:1])
        d=copy.deepcopy(mp); d.append(copy.deepcopy(d[3])); r=check(inv,d,rows); print('KNOWN-BAD 4 (duplicate id): errors',len(r),'->','fires' if r else 'DID NOT FIRE'); print('   ',r[:1])
    sys.exit(1 if errs else 0)
