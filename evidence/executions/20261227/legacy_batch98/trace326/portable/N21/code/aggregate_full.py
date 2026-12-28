if not __debug__:
    raise SystemExit("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import json,pathlib,math
from flint import acb,arb,ctx
ctx.prec=128
P=pathlib.Path('/tmp/legacy-recheck326'); BASE=pathlib.Path('/tmp/bgs-audit-main/evidence/executions/20261101/lineNgas/N21/logs')
def key(r): return (r['kind'],r['name'],r['h'],r['s'],r['G'],tuple(r['e']))
archive=[json.loads(l) for f in sorted(BASE.glob('convC_replay_p*.jsonl'))+sorted(BASE.glob('convC_ext_16_60_p*.jsonl')) for l in open(f)]
archive=[r for r in archive if r['G']<=36]
assert len(archive)==3660 and len(set(map(key,archive)))==3660
A={key(r):r for r in archive}
fresh={}
for l in open(P/'full_replay.jsonl'):
    r=json.loads(l); k=key(r); assert k in A and k not in fresh
    fresh[k]=r
assert len(fresh)<=3660
def w(r):
    z=[]
    for W in 'AB':
        d=r[W]; E=math.nextafter(d['rad'],math.inf)
        z.append(acb(arb(d['mid'][0],E),arb(d['mid'][1],E)))
    return (z[0]*z[1])**3
def evaluate(rows):
    S={(r['name'],int(r['kind']=='single_eps')):w(r) for r in rows if r['kind'] in ('single','single_eps')}
    assert len(S)==10
    G={};count={};short=arb(0);ns=0
    for r in rows:
        if r['kind']=='pair':
            i,j=r['name'].split('+');g=r['G']; d=abs(w(r)-S[i,0]*S[j,r['h']])
            G[g]=G.get(g,arb(0))+d;count[g]=count.get(g,0)+1
        elif r['kind']=='short': short+=abs(w(r));ns+=1
    assert sum(count.values())==3450 and ns==200
    assert set(count)==set(range(2,37))
    assert count[2]==50 and all(count[g]==100 for g in range(3,37))
    return sum((G[g] for g in range(2,16)),arb(0)),sum((G[g] for g in range(16,37)),arb(0)),short,G,count
low,box,short,byG,count=evaluate([fresh.get(key(r),r) for r in archive])
print('mixed/archive+fresh' if len(fresh)<3660 else 'complete fresh',len(fresh),'of 3660')
print('low',low.upper(),'box',box.upper(),'short',short.upper())
t=json.load(open(P/'N21/logs/tail_DT_36_60_KK16.json'))
tail=sum((arb(math.nextafter(t['T_by_G'][str(g)],math.inf)) for g in range(37,61)),arb(0))
rem=arb(math.nextafter(t['remainder'],math.inf)); total=low+box+tail+rem
print('total',total.upper())
assert low<arb('2.2102e-6') and box<arb('2.712658e-6') and total<arb('5.0313e-6')
dm=max(x[W]['dmid'] for x in fresh.values() for W in 'AB'); dr=max(abs(x[W]['relE']) for x in fresh.values() for W in 'AB')
print('max midpoint discrepancy',dm,'max relative radius discrepancy',dr)
print('fresh row counts by G:',{g:sum(r['G']==g for r in fresh.values()) for g in range(37)})
res=dict(complete=len(fresh)==3660,rows=len(fresh),low=str(low.upper()),box=str(box.upper()),total=str(total.upper()),short=str(short.upper()),max_midpoint_discrepancy=dm,max_radius_relative_discrepancy=dr,byG={g:str(v.upper()) for g,v in byG.items()})
json.dump(res,open(P/'full_replay_summary.json','w'),indent=2)
