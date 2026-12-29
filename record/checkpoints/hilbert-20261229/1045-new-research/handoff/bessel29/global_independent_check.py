"""Finite joint hard-sector tests with Gaussian integer phasors and unequal orders."""
if not __debug__:raise RuntimeError('optimized Python prohibited')
from collections import defaultdict, Counter
from itertools import product
from math import prod,log,sqrt
from fractions import Fraction as Q
C=Counter()
def conv(a,b):
 z=defaultdict(complex)
 for k,x in a.items():
  for l,y in b.items():z[tuple(v+w for v,w in zip(k,l))]+=x*y
 return z
def powpoly(z,s):
 n=len(z);p={tuple(0 for _ in z):1}
 base={tuple(int(k==i) for k in range(n)):v for i,v in enumerate(z) if v}
 for _ in range(s):p=conv(p,base)
 return p
def norm(p):
 return sum((z.conjugate()*z).real for z in p.values())
def mass0(z,r):
 A=[powpoly(a,k) for a,k in zip(z,r)]; res=A[0]
 for f in A[1:]:res=conv(res,f)
 return norm(res),prod(map(norm,A))
for a,b,d in product([1,1j,1+1j,2-1j],repeat=3):
 for r,s in product(range(1,4),repeat=2):
  rows=((a,0,1,b),(0,d,1,1j));H,M=mass0(rows,(r,s));h1,h2=mass0(((a,0,0,0),(0,d,0,0)),(r,s))
  assert h1==h2 and h1<=min(H,M)
  upper=(abs(a)+1+abs(b))**(2*r)*(abs(d)+2)**(2*s)
  assert max(H,M)<=upper*(1+1e-14)
  C['complex_joint_private_primitive_lower_and_upper']+=1
  if r==s==1:
   # Cross-shore swaps of two distinct common orbits enter as a real part.
   corr=2*((1*1j)*(b*1).conjugate()).real
   assert H==M+corr
   C['nonreal_mistimed_pair_cancellation']+=1
# Exact example: global hard signed is not generally above separate hard; reverse signs reverse inequality.
for z in [1,-1,1j,-1j]:
 H,M=mass0(((1,0,1,1),(0,1,1,z)),(1,1))
 assert H-M==2*complex(z).real
 C['signed_vs_absolute_hard_negative_control']+=1
# The proof has an open interval 2(log lambda0−log5)<a<b<nu/2;
# do not substitute the weaker crude proper-label count without splitting orders.
upper=Q(35,6);assert upper**9<5**10 and Q(6)**9>5**10
v=3+2*sqrt(2);nu=log(5)-log(v)/2
for i in range(1,101):
 lo=2*log(v/5);hi=nu/2;a=lo+(hi-lo)*i/203;b=lo+(hi-lo)*(102+i)/203
 assert lo<a<b<hi and 2*a<log(5)
 C['private_range_strict_slack']+=1
# Weighted log intensity may tend to -infinity. Domination uses log y<=y−1
# first, never a uniform lower bound or a uniform replacement under log y.
for N in range(5,90):
 t=[m/N for m in range(N+1,2*N)];y=[(1e-200 if j%4 else 3.5) for j in range(len(t))];w=[.8+.2*u for u in t]
 assert sum(v*log(z) for v,z in zip(w,y))<=sum(v*(z-1) for v,z in zip(w,y))
 assert abs(sum(log(u)for u in t)/len(t)-(log(4)-1))<2/N
 C['tiny_trace_no_log_convergence_assumption']+=1
print(dict(C))
