if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from math import comb,isqrt,prod
from random import Random
rng=Random(453)
def comps(n,m):
 if n==1:yield (m,);return
 for i in range(m+1):
  for x in comps(n-1,m-i):yield(i,)+x
checks=0
for n,m in product([2,3,4],range(1,7)):
 cs=list(comps(n,m));p={v:rng.randint(-3,3) for v in cs}; F=Counter(); Fu=Counter(); Fw=Counter()
 for v,w in product(cs,repeat=2):
  e=tuple(a-b for a,b in zip(v,w));F[sum(map(abs,e))//2]+=p[v]*p[w];Fu[e]+=p[v]*p[w];Fw[e]+=p[v]**2*p[w]**2
 Z=Counter();H={};C={}
 for ell in range(m+1):
  for k in comps(n,m-ell):
   H[ell,k]=sum(p[tuple(x+y for x,y in zip(k,a))] for a in comps(n,ell))
   C[ell,k]=sum(p[tuple(x+y for x,y in zip(k,a))]*prod(comb(x+y,y) for x,y in zip(k,a)) for a in comps(n,ell))
   s=sum(x>0 for x in k)
   for q in range(s+1):Z[ell+q]+=(-1)**q*comb(s,q)*H[ell,k]**2
   rhs=C[ell,k]
   for b in range(1,ell+1):
    for a in comps(n,b):
     if any(y>0 and x==0 for x,y in zip(k,a)):continue
     rhs+=(-1)**b*prod(comb(x+y-1,y) for x,y in zip(k,a) if y)*C[ell-b,tuple(x+y for x,y in zip(k,a))]
   assert rhs==H[ell,k];checks+=1
 assert all(F[h]==Z[h] for h in range(m+1))
 for e,a in Fu.items():
  if sum(x!=0 for x in e)==2*m:assert a*a==Fw[e]
 onebit=sum(sum(p[v]*(-1)**sum(x for x,y in zip(v,z) if y<0) for v in cs)**2 for z in product([-1,1],repeat=n))
 assert Q(onebit,2**n)==sum(a for e,a in Fu.items() if all(x%2==0 for x in e))
print('exact Hardy/marked coefficient checks',checks)
num=0
for p in range(7,300):
 if any(p%d==0 for d in range(2,isqrt(p)+1)):continue
 a=-pow(2,-1,p)%p;S={a*x*x%p for x in range(p)}
 chi=lambda x:0 if x%p==0 else (1 if pow(x%p,(p-1)//2,p)==1 else -1)
 for b in range(1,p):
  B={(x+b)%p for x in S};assert 4*len(S&B)==p+1+chi(b*pow(a,-1,p))+chi(-b*pow(a,-1,p));assert len(S|B)<p and S!=B;num+=1
print('prime shifted residue checks',num)
K=[0,1,-1,6,-6,7,-7,8,-8]
for N in range(101,503,2):
 u=pow(4,-1,N);S={(u*(4*k-3))%N for k in K};assert len(S)==9 and not S&{(-x)%N for x in S};assert all((4*k-3)%N for k in K);assert sum((k-j)%N==16 for k,j in product(K,repeat=2))==1
print('directional support checks 201 dimensions')
for h,t in product(range(51),repeat=2):
 for wp in range(min(2*h,2*t)+1):
  assert -h-t+Q(wp,2)<=-max(h,t) and 20*h+6*t<=26*max(h,t)
print('even-charge exponent guards passed')
