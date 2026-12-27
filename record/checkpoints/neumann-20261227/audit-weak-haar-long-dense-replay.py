#!/usr/bin/env python3
"""Independent adversarial finite replay of the Haar-2 n34–36 arithmetic interface.
No giant physical spectra, transfer operator norms, or asymptotic law are evaluated numerically.
"""
from fractions import Fraction as F
from collections import Counter
from math import factorial,isqrt
from random import Random
from itertools import product
p=41
def arctan_bounds(x):
 s=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(24))
 return s,s+x**49/49
def sqrt_up(x,D=10**30):
 z=x*D**2
 return F(isqrt(z.numerator//z.denominator)+1,D)
def upper_cos_test():
 a,b=arctan_bounds(F(1,5));c,d=arctan_bounds(F(1,239))
 plo,phi=F(314159,100000),F(314160,100000)
 assert 16*a-4*d>plo and 16*b-4*c<phi
 U=[]
 for r in range(p):
  x=F(2*min(r,p-r),p);z=F(0)
  for i in range(5): z+=(-1)**i*(x*(phi if i%2==0 else plo))**(2*i)/factorial(2*i)
  U.append(z)
 H=[pow(37,j,41) for j in range(5)]
 z=max(sum(U[(a*u+b*pow(u,-1,p))%p] for u in H)/5 for a in range(p) for b in range(p) if a or b)
 assert z<F(837803,1000000)
 return len(H),p*p-1,float(z)
def lift_sqrt(s):
 root=17;q=41
 for _ in range(1,s):
  root=next(root+k*q for k in range(41) if ((root+k*q)**2-2)%(41*q)==0);q*=41
 return root
def val(x,p,s):
 x%=p**s
 if not x:return s
 k=0
 while x%p==0:x//=p;k+=1
 return k
def stationary_audit():
 rng=Random(344136);cases=cosets=nonunit=lowcnt=highcnt=0
 for s in range(4,10):
  r=(s+2)//3;ell=s-2*r;q=p**s;pr=p**r
  mu=(3+2*lift_sqrt(r))%pr;H=[pow(mu,j,pr) for j in range(5*p**(r-1))]
  inv2=pow(2,-1,q)
  # Adversarial coefficients with forced stationary, repeated, and arbitrarily high degeneracy;
  # include a nonunit-A/B-unit branch and random general pairs.
  triples=[]
  for t in range(r+2):
   for j in range(3):
    u0=rng.choice(H); A=1+41*j; c=(-2*A*u0+(41**t if j<2 else 0))%q
    B=(A*u0*u0+c*u0)%q; triples.append((A,B,c))
  for j in range(4):
   u0=rng.choice(H);A=p*j;c=1+p*j;B=(A*u0*u0+c*u0)%q;triples.append((A,B,c))
  for j in range(8):
   A=rng.randrange(1,q);B=rng.randrange(1,q);c=rng.randrange(q)
   if A%p or B%p:triples.append((A,B,c))
  for A,B,c in triples:
   lows=Counter();high=0
   discr=(c*c+4*A*B)%q
   for u in H:
    iv=pow(u,-1,q);C=(A*u-B*iv+c)%q;G=(B*iv-c*inv2)%q
    v=val(G,p,s);cosets+=1
    pp=(A*u*u+c*u-B)%q;dp=(2*A*u+c)%q
    assert pp==u*C%q and dp==(2*(C+G))%q
    if v<ell and C%p**(r+v)==0:
     assert val(dp,p,s)==v
     if A%p:assert val(discr,p,s)==2*v
     else:assert v==0
     lows[v]+=1;lowcnt+=1
    elif v>=ell and C%p**(s-r)==0:
     if ell:assert dp%p**ell==0
     high+=1;highcnt+=1
   assert not(A%p) or len(lows)<=1
   assert sum(lows.values())<=2
   assert high<=p**(r-ell)
   if not A%p:nonunit+=1;assert sum(lows.values())<=1
   cases+=1
 return cases,cosets,nonunit,lowcnt,highcnt
def energy_replay():
 runs=0;tight=0;pairs=0
 for n in [1,2,3]:
  q=p**n;mu=(3+2*lift_sqrt(n))%q;Hn=5*p**(n-1)
  for L in sorted({min(Hn,3),min(Hn,5),min(Hn,17),min(Hn,75),min(Hn,250)}):
   U=[pow(mu,j,q) for j in range(L)]
   C=Counter();vsum=0; matching={}
   for s in U:
    for t in U:
     d=(s-t)%q;e=(pow(s,-1,q)-pow(t,-1,q))%q
     C[d,e]+=1; pairs+=1
     if d:
      v=val(d,p,n);vsum+=p**v
      if (d,e) in matching:
       # verify all allowed x modulo p^{n-v} from the exact previous witness
       ss,tt=matching[d,e]
       assert (s+tt)%p!=0 and (s-ss)%p**(n-v)==0
      else:matching[d,e]=(s,t)
   E=sum(x*x for x in C.values())
   assert vsum<=(1+16*n)*L**2
   cap=2*L**2+F(p,5*q)*(1+16*n)*L**3
   assert E<=cap
   runs+=1
 return runs,pairs
def final_constants():
 assert sum(F(1,factorial(k)) for k in range(6))>F(8,3)
 assert F(8,3)**135>5*41**35
 ln10up=F(230259,100000)
 assert sum(ln10up**i/factorial(i) for i in range(18))>10
 ans=[]
 for n,L,c,neg in [(34,3*10**44,F(46,1000),515),(35,10**43,F(1,1000),10**6),(36,10**43,F(1,1000),8*10**10)]:
  N=41**n;beta=F(N,10**80)
  assert beta<F(1,10**12)
  b=F(2,205)+F(3*41**(2*((n+2)//3))*137,L)
  assert b<(F(1046,10**5) if n==34 else F(3069,10**5))
  assert F(2*41**6,N)*(1+F(838,1000)-2*b)<F(1,10**6)
  Eover=F(2*N,L*L)+F(41*(1+16*n),5*L)
  bm=F(2,10**7);assert bm**4>Eover
  lower=4-2*(1+F(838,1000)+2*b+F(1,10**6))-4*bm
  I=F(200002,100000)*c
  delta=F(42,10)*sqrt_up(c)
  up=(sqrt_up(I/F(405,1000))+4*L*beta**2*delta)**2
  assert lower>(F(28,100) if n==34 else F(20,100))
  assert up<{34:F(228,1000),35:F(6,1000),36:F(20,1000)}[n]<lower
  logcap=2*len(str(N))+160+(11 if n==34 else 13)
  assert F(34*10**8,c)<10**(11 if n==34 else 13)
  assert c*beta**2*(F(5*N,4)-1)>(logcap+neg)*ln10up
  ans.append((n,float(b),float(lower),float(up),logcap,neg))
 return ans
def mubs():
 import numpy as np
 rng=np.random.default_rng(20261227)
 checks=slots=0;worst=coh=split=0.
 for N in [3,5,9]:
  eye=np.eye(N);x=np.arange(N);labels=list(product(range(N),repeat=2))
  def W(a):
   q,p=a;return np.exp(2j*np.pi*p*(x+q/2)/N)[:,None]*eye[(x+q)%N]
  def tran(A):return A.conj().T
  swap=np.eye(N*N).reshape(N,N,N,N).transpose(1,0,2,3).reshape(N*N,N*N)
  G=rng.normal(size=(N*N,N*N))+1j*rng.normal(size=(N*N,N*N))
  h1=np.eye(N*N);h2=swap; u=h1/np.linalg.norm(h1);v=h2-(np.vdot(u,h2))*u;v/=np.linalg.norm(v)
  G-=u*np.vdot(u,G)+v*np.vdot(v,G);G*=N/np.linalg.norm(G)
  basisD=rng.integers(N,size=2)
  for j in range(60):
   a=tuple(rng.integers(N,size=2)); ap=tuple(rng.integers(N,size=2))
   da=tuple(basisD);db=da if j%2==0 else tuple((basisD+[1,0])%N)
   B1=np.kron(W(a),W(tuple((np.array(da)-a)%N)))
   B2=np.kron(W(ap),W(tuple((np.array(db)-ap)%N)))@swap
   e=abs(np.vdot(B1,B2))/N**2;want=1/N if da==db else 0
   worst=max(worst,abs(e-want));checks+=1
  for v in [(1,0),(0,1),(1,2),(2,1)]:
   Wv=W(v);A=np.kron(Wv,eye);B=np.kron(eye,Wv)
   M=[A@G,B@G,G@A,G@B]
   inn=lambda a,b:np.vdot(a,b)/N**2
   direct=np.linalg.norm(sum(M[:2])-sum(M[2:]))**2/N**2
   same=2*np.real(inn(M[0],M[1])+inn(M[2],M[3]))
   cross=2*np.real(sum(inn(M[i],M[j]) for i in [0,1] for j in [2,3]))
   assert abs(direct-(4+same-cross))<1e-12
   # Direct opposite basis expansion: crossed potential from G*Swap.
   h=lambda a:float(np.real(np.trace(Wv.conj().T@W(a)@Wv@W(a).conj().T)/N))
   vals=[]
   for X in [G,G@swap]:
    z=0.
    for a in labels:
     for b in labels:
      z+=(h(a)+h(b))*abs(inn(np.kron(W(a),W(b)),X))**2
    vals.append(z)
   coh=max(coh,abs(cross-2*sum(vals)));slots+=1
   # Same-side product W_v^* ⊗ W_v preserves exact sum-coordinate subspace.
   R=np.kron(Wv.conj().T,Wv)
   for i in range(N*N):
    for j in range(N*N):
     if ((i//N+i%N)-(j//N+j%N))%N:
      split=max(split,abs(R[i,j]))
  assert worst<1e-12 and coh<1e-12 and split<1e-12
 return checks,slots,worst,coh,split
if __name__=="__main__":
 print("low-p exact real cosine:",upper_cos_test(),flush=True)
 print("twisted stationary cases/cosets/nonunit-A/low survivors/high survivors:",stationary_audit(),flush=True)
 print("restricted split additive energy count:",energy_replay(),flush=True)
 print("finite margins and certified negative decimal exponents:",final_constants(),flush=True)
 print("finite crossed MUB / four-leg / relative-block replay:",mubs(),flush=True)
