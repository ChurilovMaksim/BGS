if not __debug__:
    raise SystemExit('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import hashlib,json,pathlib,os
from flint import arb,ctx
ctx.prec=128
base=pathlib.Path(os.environ['BGS_REPO'])/'computations/verification/lineH'
for name,hist in [('E','v4_E0_rest.json'),('V','v4_V0_dom.json')]:
 p=json.load(open(base/'logs'/hist))['provenance']
 for s in ['mid','rad']:
  with open(f'prod{name}_b0_{s}.npy','rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
  assert h==p[s+'_sha256']
  print(name,s,h,'identical to historical')
 x=json.load(open(f'prod{name}.json'))
 y=json.load(open(base/'data'/f'prod{name}.json'))
 for k in ['D','K','K2','gamma','lami','delta1','delta2','Delta','Xnorm','trace_norm','far2','tailT']:
  assert x[k]==y[k],(k,x[k],y[k])
r=json.load(open('E0_rest.json'))
assert r['certified'] and r['R']=='1.0' and arb(r['F_R2_str'])<1
print('Fresh E0 full rest certificate strict', r['F_R2_str'])
