if not __debug__:
    raise SystemExit("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import json,pathlib,math
from flint import arb,acb,ctx
ctx.prec=128
P=pathlib.Path('/tmp/legacy-recheck326'); base=pathlib.Path('/tmp/bgs-audit-main/evidence/executions/20261101/lineNgas/N21/logs')
key=lambda r:(r['kind'],r['name'],r['h'],r['s'],r['G'],tuple(r['e']))
rows=[json.loads(l) for f in sorted(base.glob('convC_replay_p*.jsonl'))+sorted(base.glob('convC_ext_16_60_p*.jsonl')) for l in open(f)]
rows=[r for r in rows if r['G']<=36]; assert len(rows)==3660 and len(set(map(key,rows)))==3660
fresh={key(json.loads(l)) for l in open(P/'full_replay.jsonl')};assert fresh<=set(map(key,rows))
def W(r):
    A,B=[acb(arb(r[w]['mid'][0],math.nextafter(r[w]['rad'],math.inf)),arb(r[w]['mid'][1],math.nextafter(r[w]['rad'],math.inf))) for w in 'AB']
    return (A*B)**3
S={(r['name'],int(r['kind']=='single_eps')):W(r) for r in rows if r['kind'] in ('single','single_eps')}
wt={}; count={}
for r in rows:
    if r['kind']=='pair':
        i,j=r['name'].split('+')
        d=arb(abs(W(r)-S[i,0]*S[j,r['h']]).upper());group='low' if r['G']<=15 else 'mid'
    elif r['kind']=='short':
        d=arb(abs(W(r)).upper());group='short'
    else:continue
    if group not in wt:wt[group]=[arb(0),arb(0)];count[group]=[0,0]
    wt[group][0]+=d;count[group][0]+=1
    if key(r) in fresh:wt[group][1]+=d;count[group][1]+=1
print('archived upper-bound contribution coverage (not proportion of true quantities):')
for k,v in wt.items():print(k,count[k][1],count[k][0],float((v[1]/v[0]).lower()))
