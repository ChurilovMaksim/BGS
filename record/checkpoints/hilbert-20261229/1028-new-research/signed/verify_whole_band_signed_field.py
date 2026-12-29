#!/usr/bin/env python3
"""Exact direct profile and coefficient-norm checks; no asymptotic constants are inferred."""
if not __debug__: raise RuntimeError('optimized Python unsupported; run without -O')
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import factorial as fa, comb,prod
import json
C=Counter()
def ck(b,key):
 if not b: raise ArithmeticError(key)
 C[key]+=1
def poly(p,q,S,A):
 z=Counter()
 for d in range(min(p,q)+1):
  a=comb(p,d)*comb(q,d)*fa(d)*A**d*S**(p+q-2*d)
  for j in range(d+1):z[j]+=a*comb(d,j)*(-1)**(d-j)
 return z
def norm(P,w):return sum(abs(x)*w**j for j,x in P.items())
def L(q,x):return sum((comb(q,i)*(-x)**i/F(fa(i)) for i in range(q+1)),F())
for r in range(1,8):
 for A in (F(1,10),F(1),F(8)):
  for S in (F(0),F(1,9),F(1),F(-2),F(5)):
   x=S*S/A;B=poly(r,r,S,A)
   for w in (F(1,15),F(1),F(13)):
    ck(sum(B[j]*(-w)**j for j in B)==(-(1+w)*A)**r*fa(r)*L(r,x/(1+w)),'weighted-negative-radius-evaluation')
    for j in range(r+1):ck(B[j]==fa(r)*A**r*comb(r,j)*(-1)**(r-j)*L(r-j,x),'individual-Laguerre-coefficient-including-zeros')
    den=norm(B,w)/fa(r)**2;H2=(32*(1+1/w))**2*(1+r)**3/A
    for p,q in product(range(r+1),repeat=2):
     P=poly(p,q,S,A);d=2*r-p-q;num=norm(P,w)/(fa(p)*fa(q));ck(num*num<=den*den*H2**d,'weighted-slot-deletion-incl-tiny-and-large-S')
     if p:
      Q=poly(p-1,q,S,A)
      for j in range(max(p,q)+1):ck(p*S*Q[j]==(p-j)*P[j]+(j+1)*P[j+1],'coefficientwise-Euler-lowering')
# Full direct tuple enumeration compared with exact truncated orbit-by-orbit EGF.
def exact(V,r):
 k=len(r);D=len(V[0]);xslots=tuple(i for i,rr in enumerate(r) for _ in range(rr));xs=[]
 choices=[[g for g in range(D) if V[i][g]] for i in xslots]
 for seq in product(*choices):
  mult=tuple(tuple(sum(g==y and i==j for y,j in zip(seq,xslots))for g in range(D))for i in range(k));z=prod(V[i][g] for i,g in zip(xslots,seq));xs.append((mult,z))
 T=Counter();Habs=0
 for a,u in xs:
  for b,v in xs:
   j=tuple(sum(min(aa,bb) for aa,bb in zip(an,bn)) for an,bn in zip(a,b));h=sum(min(sum(a[i][g] for i in range(k)),sum(b[i][g] for i in range(k)))for g in range(D))-sum(j);T[(j,h)]+=u*v
   if h+sum(j)==sum(r) and h>0:Habs+=abs(u*v)
 return T,Habs

def egf(V,r):
 k=len(r);Z=(0,)*k;res={(Z,Z,Z,0):F(1)}
 for g in range(len(V[0])):
  local=[]
  for a in product(*(range(1+x)for x in r)):
   for b in product(*(range(1+x)for x in r)):
    t=prod(F(V[i][g]**(a[i]+b[i]),fa(a[i])*fa(b[i])) for i in range(k));
    if not t:continue
    j=tuple(min(x,y) for x,y in zip(a,b));h=min(sum(a),sum(b))-sum(j);local.append((a,b,j,h,t))
  new=defaultdict(F)
  for (aa,bb,jj,hh),u in res.items():
   for a,b,j,h,t in local:
    an=tuple(x+y for x,y in zip(a,aa));bn=tuple(x+y for x,y in zip(b,bb));
    if any(max(x,y)>ra for x,y,ra in zip(an,bn,r)):continue
    new[(an,bn,tuple(x+y for x,y in zip(j,jj)),h+hh)]+=u*t
  res=new
 return {(j,h):v*prod(fa(x)**2 for x in r) for (a,b,j,h),v in res.items() if a==r and b==r}
cases=[([[1,-1,0,1],[1,1,-1,0]],(1,1)),([[1,0,-1,2],[-1,1,1,0]],(2,1)),([[1,-1,0],[1,0,1],[1,1,-1]],(1,1,1)),([[1,-1],[1,-1]],(1,1))]
for V,r in cases:
 T,H=exact(V,r);E=egf(V,r)
 for ix in set(T)|set(E):ck(T[ix]==E.get(ix,0),'multiclock-direct-vs-min-count-EGF')
 A=[sum(x*x for x in row) for row in V];base=prod(fa(n)*a**n for n,a in zip(r,A));
 # Rational Cauchy upper on normalized off-clock overlap using min(A_i,A_l), >= true bound.
 eps=max((F(sum(abs(x*y) for x,y in zip(V[i],V[l])),min(A[i],A[l])) for i in range(len(r)) for l in range(i)),default=F())
 ck(H<=base*((1+sum(r)*eps)**sum(r)-1),'all-cross-clock-permutation-bound')
 if V==[[1,-1],[1,-1]]:ck(any(h and v for (j,h),v in T.items()),'shared-orbit-independence-counterexample')
for M in (2,4,8,16,32,64):
 # Two disjoint S=0 clocks of order 2, M identical amplitudes ±1 (M large even).
 # Enumerate one clock by per-atom EGF. Disjoint supports imply tensor products exactly.
 V=[[(-1)**i for i in range(M)]];r=(2,);T=egf(V,r);B=poly(2,2,0,M)
 for w in (F(1,5),F(1),F(3)):
  err=sum(abs(T.get(((j,),0),0)-B[j])*w**j for j in range(3));base=norm(B,w)
  ck(0<err<=6*base/M,'finite-atom-variation-error-decay-under-tilts')
print(json.dumps(dict(C),sort_keys=True,indent=2))
