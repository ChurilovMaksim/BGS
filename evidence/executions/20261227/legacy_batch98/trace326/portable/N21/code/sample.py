if not __debug__:
    raise SystemExit("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import conv_c as C, json,glob,random,os,time
from flint import arb,acb,ctx
ctx.prec=100
base="/tmp/bgs-audit-main/evidence/executions/20261101/lineNgas/N21/logs"
rows=[json.loads(l) for f in sorted(glob.glob(base+'/convC_replay_p*.jsonl')+glob.glob(base+'/convC_ext_16_60_p*.jsonl')) for l in open(f)]
random.seed(21)
pick=[]
for G in (0,3,15,16,36,44):
    cand=[r for r in rows if r['G']==G and r['kind'] in ('single','pair')]
    pick+=random.sample(cand,min(2,len(cand)))
res=[]
for r in pick:
    w=C.window(*r['e'])
    for W,(rr,E,inf) in zip('AB',w):
        st=r[W]; dm=max(abs(rr.real-st['mid'][0]),abs(rr.imag-st['mid'][1])); re=(E-st['rad'])/st['rad']
        assert dm < 1e-12 and abs(re)<1e-6, (dm,re)
        d=dict(k=r['k'],G=r['G'],kind=r['kind'],name=r['name'],h=r['h'],s=r['s'],W=W,dmid=dm,E=E,E_stored=st['rad'],relE=re,mid=[rr.real,rr.imag],conv=inf)
        print(json.dumps(d),flush=True); res.append(d)
json.dump(res,open('/tmp/legacy-recheck326/fresh_samples.json','w'),indent=2)
print('fresh sample PASS',len(res),'max midpoint discrepancy',max(d['dmid'] for d in res),'max radius relative discrepancy',max(abs(d['relE']) for d in res),flush=True)
