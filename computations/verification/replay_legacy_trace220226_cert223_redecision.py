if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from pathlib import Path
from fractions import Fraction as F
import json,hashlib,math
P=(Path(__file__).resolve().parents[2]/'computations/verification/lineJ')
pad=1+F(1,10**12)
def up(x):return F(str(x))*pad
def low(x):return F(str(x))/pad
def ub(s):
 v=s.strip('[]').split('+/-');return (F(v[0].strip())+(F(v[1].strip()) if len(v)==2 else 0))*pad
tops={2:{1:4,2:0,0:6},-2:{1:0,2:4,0:2}}
counts={'rest':0,'dom':0,'disc':0};worst=dict.fromkeys(counts,F(0))
for a in (2,-2):
 for s in (0,2,4,6):
  for b in range(8):
   for k in ('V','E'):
    meta=P/'data/cert'/f'{k}_{a}_s{s}.json';data=json.load(open(meta))
    modes=('dom','disc') if k=='V' and tops[a].get(b)==s else ('rest',)
    for mode in modes:
     pp=P/'logs/cert'/f'{k}_{a}_s{s}_b{b}_{mode}.json';D=json.load(open(pp))
     assert hashlib.sha256(meta.read_bytes()).hexdigest()==D['provenance']['build_json_sha256']
     code=P/'code'/Path(D['provenance']['code']).name
     assert hashlib.sha256(code.read_bytes()).hexdigest()==D['provenance']['code_sha256']
     X=up(data['Xnorm'])
     pert=sum(up(data[x]) for x in ('delta1','delta2','Delta'))+up(D['epsA'])
     if mode=='rest':
      N=list(map(ub,D['N_str']));p=D['p'];R=F(str(D['R']));q=N[p]/R**p;assert q<1
      core=sum(N[j]/R**(j+1) for j in range(p))/(1-q)
      kap=ub(D['kappa_str'])
      assert D['certified'] and R<=(F('1.247') if k=='V' else F('.45'))
     else:
      B=D['best'];g=B['grid'];assert B['certified']
      kap=up(D['kappa']);pert+=kap*(up(D['epsH'])+up(D['b21']))
      R=low(g['zmin']) if mode=='disc' else F(B['R'])
      assert mode!='dom' or B['count']==3
      assert mode!='disc' or B['count_in_disc']==1
      H=up(g['hg']);assert H<1
      core=up(g['gmax'])/(1-H)
      if mode=='disc':
       x,y=map(F,B['center']);r=F(B['r']);a2=x*x+y*y
       sc=10**50;t=math.isqrt(a2.numerator*sc*sc//a2.denominator);alo=F(t,sc);ahi=alo+F(1,sc)
       assert r==F('1e-7')
       if b==1:assert alo-r>F('1.28359503') and ahi+r<F('1.28359524') # both signs
       elif b==2:assert ahi+r<F('1.2624308')
       elif b==0:assert ahi+r<F('1.2837144')
     V=pert*((kap*core+1/R)*(1+X/R)+1/R)
     assert V<1,(pp.name,float(V));counts[mode]+=1;worst[mode]=max(worst[mode],V)
print(counts,{k:float(v) for k,v in worst.items()})
