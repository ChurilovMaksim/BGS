#!/usr/bin/env python3
"""Exact finite triangular sign-row projection and hook coefficient checks;
numeric positive reference limits. No native unmatched evaluation."""
if not __debug__: raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from collections import defaultdict
import itertools,math
checks=rows=limits=0
for N in range(1,10):
 for p in (0,1,N//2,N,2*N):
  for r in range(p+1):
   for s in range(p+1):
    if (r+s>2*N+1):continue
    D=N-r-s
    # compare x-coefficients evaluated at rational T,T', exactly.
    T=Q(5,4);U=Q(8,7)
    out=defaultdict(Q);M=min(3*N+3,p+2*N+3)
    def H(m,R,S,v):
        if R+S<=N and m<=M:out[m]+=v*T**R*U**S
        if R+S<N and m+N-R-S<=M:out[m+N-R-S]+=v*T**(N-S)*U**(N-R)
    H(p,r,s,Q(1))
    for j in range(1,M-p+1):
      for n in range(min(j,N+1)):
        for a,b in itertools.product((0,1),repeat=2):
          H(p+j,r+n+a,s+n+b,Q((-1)**(a+b)))
    for m in range(M+1):
        if D<0 or m<p:expected=0
        elif D==0:expected=T**r*U**s
        elif m==p:expected=T**r*U**s
        else:expected=T**r*U**s*(1-T)*(1-U)*sum((T*U)**n for n in range(min(m-p,D)))
        assert out[m]==expected,(N,p,r,s,m,out[m],expected)
        rows+=1
    checks+=1
# Exact finite ratios from direct power specialization Jacobi-Trudi determinant.
def parts(n,lim=None):
 if n==0:yield ()
 else:
  if lim is None:lim=n
  for a in range(min(n,lim),1-1,-1):
   for rest in parts(n-a,a):yield (a,)+rest
def det(M):
 a=[list(r) for r in M];d=Q(1)
 for i in range(len(a)):
  j=next((j for j in range(i,len(a)) if a[j][i]),None)
  if j is None:return Q(0)
  if j!=i:a[i],a[j]=a[j],a[i];d=-d
  q=a[i][i];d*=q
  for j in range(i+1,len(a)):
   u=a[j][i]/q
   for k in range(i+1,len(a)):a[j][k]-=u*a[i][k]
 return d
hooks=0
A=Q(2,5);C=Q(3,5)
def h(n):return Q(0) if n<0 else Q(1) if n==0 else (A-C)*A**(n-1)
for m in range(1,14):
 for lam in parts(m):
  v=det([[h(lam[i]-i+j) for j in range(len(lam))] for i in range(len(lam))])
  expected=Q(0) if len(lam)>1 and lam[1]>1 else (A-C)*A**(lam[0]-1)*(-C)**(len(lam)-1)
  assert v==expected
  hooks+=1
# Numerically compare stable finite CUE ratio formula to its limit.
for a,b in ((.1,.4),(.7,1.3),(1.2,2.1),(2.,4.)):
 ref=math.exp(-2*a)+a*a/(b*b-a*a)*(math.exp(-2*a)-math.exp(-2*b))
 errs=[]
 for N in (101,1001,10001):
  x=math.exp(-2*(a+b)/N);T=math.exp(2*a/N);z=math.exp(-2*(b-a)/N)
  v=math.exp(-2*a)*(1+x*(1-T)**2/(1-x)/(1-z)*(1-z**N))
  errs.append(abs(v-ref));limits+=1
 assert errs[-1]<1e-6
print(f"PASS: {checks} exact shifted references, {rows} clock coefficient comparisons, {hooks} exact Jacobi-Trudi hook/nonhook checks, {limits} numeric CUE limit controls.")
