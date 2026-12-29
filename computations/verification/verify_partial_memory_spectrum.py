"""Finite discrete models for fixed-mask repeated-coordinate symmetric Wiener-chaos compression. No continuum limit, no fixed-map trace."""
if not __debug__:raise RuntimeError('optimized Python prohibited')
from itertools import product,combinations
from fractions import Fraction as Q
from collections import Counter
import json,sys
C=Counter()
def ck(k,t):
 if not t: raise ArithmeticError(k)
 C[k]+=1
for m in range(2,10):
 for n in range(1,m):
  for E0 in [tuple(range(n)),tuple(sorted(range(m),key=lambda j:(j%2,j))[:n])]:
   E=set(E0); full=E==set(range(n));s=Q(n,m)
   for j in range(1,5):
    grid=sorted(product(E,repeat=j)); orbitval={}
    def shape(x):return tuple((a-x[0])%m for a in x)
    def f(x):return Q(sum((1+a)**2 for a in x)+__import__('math').prod(a-1 for a in x),3)
    fs={}
    for y in product(range(m),repeat=j-1):
     all_y=(0,)+y;w=[t for t in range(m) if all((t+a)%m in E for a in all_y)]
     fs[all_y]=w
     fsval=[f(tuple((t+a)%m for a in all_y)) for t in w];tw=Q(sum(fsval),m)
     ck('per-fiber contraction by observed fraction',0<=sum(fsval)*tw<=s*sum(a*a for a in fsval))
     if w: orbitval[all_y]=(tw,Q(len(w),m))
    if full:
     ws=[len(w) for w in fs.values()]
     ck('exact discrete order-j spectral endpoints',min(ws)==max(0,m-j*(m-n)) and max(ws)==n if j>1 else ws==[n])
    if len(grid)>1300:continue
    for x in grid:
     row=tuple(tuple((a+t)%m for a in x) for t in range(m));valid=[z for z in row if all(a in E for a in z)];v,p=orbitval[shape(x)]
     ck('direct mask-rotate-restrict equals rank-one fiber integral',sum(f(z) for z in valid)/m==v)
     ck('fiber rank-one squared eigenvalue',sum(orbitval[shape(z)][0] for z in valid)/m==p*v)
     ck('permutation-symmetric fiber profile',orbitval[shape(x[::-1])]==(v,p))
# Discrete finite-order subgroup/mass points may give higher-chaos equality: continuum diagonal has zero mass!
M=6;E={0,2,4};ck('discrete equality counterexample not transported',len(E&{(x+2)%M for x in E})==len(E))
if '--negative-control' in sys.argv:ck('reject false full-memory idempotence locally',False)
print(json.dumps(dict(C),sort_keys=True))
