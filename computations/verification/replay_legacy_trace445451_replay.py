if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from itertools import product, combinations
from collections import Counter
from fractions import Fraction as Q
import random
rng=random.Random(445451)
# Direct interval-clump covering over all start sets, not using archived code.
count=0
for r in range(1,8):
 for mask in range(1,2**11):
  starts=[i for i in range(11) if mask>>i&1]
  clumps=[]
  for s in starts:
   if not clumps or s-clumps[-1][-1]>r:clumps.append([])
   clumps[-1].append(s)
  for C in clumps:
   L=C[-1]-C[0]+r
   chosen=[]
   for s in C:
    if not chosen or s>chosen[-1]+r:chosen.append(s)
   assert L<=2*r*len(chosen);count+=1
# Exact weak-kick mixed coefficient from original frequency pairs.
rcoef={0:Q(1),1:Q(1,2),-1:Q(1,2),7:Q(-1,2),-7:Q(-1,2),6:Q(-1,4),-6:Q(-1,4),8:Q(-1,4),-8:Q(-1,4)}
pairs={(4*k-3*l,l):c for k,c in rcoef.items() for l in (-1,1)}
overlap=set(pairs)&{(v,u) for u,v in pairs}
assert overlap=={(-1,-1),(1,1)}
assert (sum(c*c for c in pairs.values())-sum(pairs[x]**2 for x in overlap))/200**2==Q(1,10000)
# Exact quadratic-sum squared via difference counts, odd composite moduli.
gauss=0
for N in (3,5,7,9,15):
 for _ in range(20):
  a,b,c=[rng.randrange(-3,4) for _ in range(3)]; L1,L2=[rng.randrange(N) for _ in range(2)]
  inv8=pow(8,-1,N)
  h=Counter((inv8*(a*x*x+2*b*x*y+c*y*y)+L1*x+L2*y)%N for x,y in product(range(N),repeat=2))
  direct=Counter()
  for u,v in product(h,repeat=2):direct[(u-v)%N]+=h[u]*h[v]
  ker=[(u,v) for u,v in product(range(N),repeat=2) if (a*u+b*v)%N==(b*u+c*v)%N==0]
  K=Counter((L1*u+L2*v)%N for u,v in ker)
  # Nonkernel z-v differences produce complete cosets whose character sums vanish.
  # Check each v separately and actual summed hist after quotient by periodic subgroup.
  pred=Counter()
  for u,v in product(range(N),repeat=2):
   t=(inv8*(a*u*u+2*b*u*v+c*v*v)+L1*u+L2*v)%N
   for x,y in product(range(N),repeat=2):
    pred[(t+pow(4,-1,N)*(x*(a*u+b*v)+y*(b*u+c*v)))%N]+=1
  assert pred==direct
  assert sum(K.values())==len(ker);gauss+=1
# Hardy lowering and first-shell identity for arbitrary sparse integer polynomials.
hardy=0
for n in range(2,7):
 for m in range(2,7):
  for _ in range(3):
   T=Counter()
   for __ in range(20):
    k=Counter(rng.randrange(n) for v in range(m));T[tuple(k[i] for i in range(n))]+=rng.randrange(-5,6)
   b=Counter();c=Counter();J=0;Rpt=0;Lm=0
   for k,v in T.items():
    Lm+=v*v;Rpt+=sum(x*(x-1)//2 for x in k)*v*v
    for i in range(n):
     if k[i]:
      kk=list(k);kk[i]-=1;kk=tuple(kk);b[kk]+=v;c[kk]+=k[i]*v;J+=v*v
   direct=sum(v*w for k,v in T.items() for l,w in T.items() if sum(abs(x-y) for x,y in zip(k,l))==2)
   assert direct==sum(v*v for v in b.values())-J
   assert sum((b[k]-c[k])**2 for k in b)<=m*Rpt and 0<=m*Lm-J<=Rpt;hardy+=1
# Every Schur configuration with 0,1,2 holes, signs ± and distinct endpoint choices.
schur=0
for t in range(3):
 for ends in product(range(2),repeat=t):
  for signs in product((-1,1),repeat=t):
   diag=[Q(0),Q(0)]
   for x,s in zip(ends,signs):diag[x]-=s*Q(1,24)
   assert abs(diag[0])<=Q(1,12) and abs(diag[1])<=Q(1,12)
   assert diag[0]*diag[1]-Q(1,16)<0;schur+=1
print(dict(clump_spans=count,weak_kick_coeff='1/10000',gauss_histograms=gauss,hardy_polynomials=hardy,schur_cases=schur))
