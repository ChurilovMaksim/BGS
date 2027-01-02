from fractions import Fraction as Q
from math import factorial, exp, comb
import json

# Exact finite degree convolution for several differently shifted history
# difference majorants; verify that all subsets recombine into product.
def mul(p,q,d):
 r=[Q(0)]*(d+1)
 for i,a in enumerate(p):
  for j,b in enumerate(q[:d-i+1]):r[i+j]+=a*b
 return r
cases=0
for n in range(1,10):
 D=10
 vals=[Q(1,2**(j+1)) for j in range(n)]
 for h in (Q(0),Q(1,64),Q(1,256)):
  # polynomial majorants of exp(k ell(u+h))-1,
  # truncate in total degree u with constant shift expanded exactly as polynomial.
  qs=[]
  for j,v in enumerate(vals):
   k=Q((j%3)+1)
   q=[Q(0)]*(D+1)
   for m in range(1,D+1):
    for ell in range(m+1):
     q[ell]+=(k*v)**m*Q(comb(m,ell),factorial(m))*h**(m-ell)
   qs.append(q)
  p=[Q(1)]+[Q(0)]*D
  for q in qs:
   f=q.copy();f[0]+=1;p=mul(p,f,D)
  sub=[Q(0)]*(D+1)
  for mask in range(1<<n):
   v=[Q(1)]+[Q(0)]*D
   for i,q in enumerate(qs):
    if mask>>i&1:v=mul(v,q,D)
   sub=[a+b for a,b in zip(sub,v)]
  assert p==sub
  for ell in range(D+1):
   if h==0:
    # Each nonzero touched factor starts at degree one.
    low=[Q(0)]*(D+1)
    for mask in range(1<<n):
     if mask.bit_count()>ell:continue
     v=[Q(1)]+[Q(0)]*D
     for i,q in enumerate(qs):
      if mask>>i&1:v=mul(v,q,D)
     low=[a+b for a,b in zip(low,v)]
    assert low[ell]==p[ell]
  cases+=1

ineq=0
for B in (1,1.1,2,7):
 for x in (0,.001,.1,.4,1,2):
  assert 1+B*(exp(x)-1) <= exp(B*x)+1e-10
  ineq+=1
print(json.dumps(dict(subset_degree_exact=cases,positive_majorant_inequality=ineq),sort_keys=True))
