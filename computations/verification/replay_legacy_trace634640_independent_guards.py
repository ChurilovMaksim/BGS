if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product, permutations
from math import isqrt
# exact folded g_i sequence and difference identity
n=0
for R in range(1,71):
 for d in range(1,R+1):
  if R%d:continue
  g=[F(R-2*i,2*R) for i in range(R)]
  x=[sum(g[a::d]) for a in range(d)]
  assert x==[F(d-2*a,2*d) for a in range(d)]
  for l in range(d):
   assert sum((x[a]-x[(a+l)%d])**2 for a in range(d))==F(l*(d-l),d)
   n+=1
print('folded difference cases',n)
for R,e,H,h,p,ub,lb in [(208,F('.01'),F('.136'),F('.17'),F('.6904'),F('.58'),F('.55')),(207,F('.045'),F('.794'),F('.4'),F('.754'),F('.72'),F('.022'))]:
 A=e**2/(F('.999')*h)**2
 T=F('3.071')/(F('3.14')/H-h-F('.001'))**4
 U=(1+F(1,10**17))*(p*p+(1-p)**2+2*(p+3*T)*(T+A))+R*A*A+F(20*R*1000,10**60)
 V=F('.1139')*F('3.14')/(4*(1+F(11,7)*e)*H)-F('.083')
 assert U<ub and V>lb
 print('floquet bounds',R,float(U),float(V))
# Defect zero subsets versus SCC count, all binary diagonally matched supports d<=4
N=0
for d in range(1,5):
 off=[(i,j) for i in range(d) for j in range(d) if i!=j]
 for pat in product((0,1),repeat=len(off)):
  reach=[1<<i for i in range(d)]
  for (i,j),v in zip(off,pat):
   if v:reach[i]|=1<<j
  supp=reach[:]
  for k in range(d):
   for i in range(d):
    if reach[i]>>k&1:reach[i]|=reach[k]
  scc=sum(not any((reach[i]>>j&1) and (reach[j]>>i&1) for j in range(i)) for i in range(d))
  D={S:S.bit_count()-sum((row&~S)==0 for row in supp) for S in range(1<<d)}
  assert min(D.values())==0
  # DP max number of zeros along deletion paths (incl empty)
  f={0:1}
  for S in range(1,1<<d):
   f[S]=(D[S]==0)+max(f[S^(1<<i)] for i in range(d) if S>>i&1)
  assert f[(1<<d)-1]==scc+1
  N+=1
print('matched support SCC cases',N)
# Hall low-degree reconstruction including complementary subsets, exhaustive n<=4
N=0
for d in range(1,5):
 full=(1<<d)-1
 for rows in product(range(1<<d),repeat=d):
  cols=tuple(sum(((row>>j)&1)<<i for i,row in enumerate(rows)) for j in range(d))
  for k in range(1,d+1):
   def violations(R,ks):
    a=[]
    for s in range(1,1<<d):
     if s.bit_count() not in ks:continue
     v=0
     for i in range(d):
      if s>>i&1:v|=R[i]
     if v.bit_count()<s.bit_count():a.append(s)
    return a
   V=violations(rows,range(1,k+1))
   assert all(all(rows[i].bit_count()<k for i in range(d) if s>>i&1) for s in V)
   assert bool(violations(rows,range(d-k+1,d+1)))==bool(violations(cols,range(1,k+1)))
   N+=1
print('Hall cases',N)
