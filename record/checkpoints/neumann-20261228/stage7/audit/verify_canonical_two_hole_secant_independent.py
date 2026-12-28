#!/usr/bin/env python3
"""Independent exact Laurent alternants, weighted two-hole clock shift and generic toric leading exponents."""
from itertools import product,combinations,permutations
from fractions import Fraction as F
import random
def need(k,m):
 if not k:raise RuntimeError(m)
P=1000000007
def det(rows):
 A=[list(row) for row in rows];n=len(A);out=1
 for j in range(n):
  p=next((k for k in range(j,n) if A[k][j]%P),None)
  if p is None:return 0
  if p!=j:A[p],A[j]=A[j],A[p];out=-out
  d=A[j][j]%P;out=out*d%P;d=pow(d,-1,P)
  for k in range(j+1,n):
   c=A[k][j]*d%P
   for l in range(j,n):A[k][l]=(A[k][l]-c*A[j][l])%P
 return out%P
def test():
 rr=random.Random(618);cc=0;ss=0
 for n in range(2,9):
  rho=list(reversed(range(n)));W=range(n+1,3*n+1)
  for _ in range(9):
   x=rr.sample(range(2,10000),n);base=pow(det([[pow(t,e,P) for t in x] for e in rho]),-1,P);a={m:rr.randrange(-5,6) for m in W}
   lhs=sum(a[m]*(sum(pow(t,m,P) for t in x)*sum(pow(t,-m,P) for t in x)-n) for m in W)%P;rhs=0
   for s in range(n-1):
    h=n-1-s
    for p in range(s+1):
     q=s-p
     for d in range(s+2,3*n+1):
      weight=a.get(d,0)-a.get(d+h,0)
      lam=[d-p]+[1]*p+[0]*(n-2-s)+[-1]*q+[-d+q]
      A=det([[pow(t,e+h0,P) for t in x] for e,h0 in zip(lam,rho)])*base%P
      rhs+=(-1)**s*weight*A;cc+=1
   need(lhs==rhs%P,'two-hole exact weighted secant mismatch');ss+=1
 return ss,cc
def ray():
 c=0
 for n in range(3,60):
  u=list(reversed([F(3**i)-sum(F(3**j,n) for j in range(n)) for i in range(n)]));D=u[0]-u[-1];a=[u[0]-u[i] for i in range(1,n-1)];b=[u[i]-u[-1] for i in range(n-2,0,-1)]
  needs=[]
  for s in range(n-1):
   costs=[sum(a[:p])+sum(b[:s-p]) for p in range(s+1)];best=min(costs);need(costs.count(best)==1,'nonunique leading S block')
   if s:need(needs[-1]<best<s*D/2,'toric strict threshold')
   needs.append(best);c+=1
 return c
if __name__=='__main__':print('PASS full exact finite-field weighted secant identity',test(),'; independent exact Sidon-weight toric maxima',ray())
