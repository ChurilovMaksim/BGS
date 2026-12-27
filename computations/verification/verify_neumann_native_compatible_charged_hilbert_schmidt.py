#!/usr/bin/env python3
"""Finite diagnostics: homogeneous ordinary Weyl-conjugation character
projections, exact generic quadratic twirl scale and abstract coset Cauchy.
Not a native asymptotic channel simulation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import itertools, math, numpy as np
rng=np.random.default_rng(1815)
def W(v,N):
 k,c=v;z=np.arange(N);a=np.zeros((N,N),complex);a[z,(z+c)%N]=np.exp(2j*np.pi*k*(z+c/2)/N);return a
def rho(u,p,q):
 out=np.ones((1,1),complex)
 for x in [u]*p+[u.conj()]*q:out=np.kron(out,x)
 return out
def phases(a,N):return np.exp(2j*np.pi*a/N)
def hs(a):return np.linalg.norm(a)
checks=[0,0,0,0];mx=0.
for N,p,q in ((3,1,0),(3,2,1),(3,3,0),(5,0,1),(5,2,0)):
 k=p-q;D=N**(p+q);pts=list(itertools.product(range(N),repeat=2));units={a:rho(W((-a[1],a[0]),N),p,q) for a in pts}
 A=rng.normal(size=(D,D))+1j*rng.normal(size=(D,D));A/=hs(A)
 def C(a,x):return units[a]@x@units[a].conj().T
 for a in pts:
  for b in pts[:min(5,N*N)]:assert hs(C(a,C(b,A))-C(((a[0]+b[0])%N,(a[1]+b[1])%N),A))<1e-10;checks[0]+=1
 arr=[C(a,A) for a in pts]
 proj={w:sum((phases(-(w[0]*a[0]+w[1]*a[1]),N)*Y for a,Y in zip(pts,arr)))/N**2 for w in pts}
 assert hs(sum(proj.values())-A)<1e-10
 assert abs(sum(hs(x)**2 for x in proj.values())-1)<1e-10
 for w,B in proj.items():
  for a in pts[:min(7,N*N)]:assert hs(C(a,B)-phases(w[0]*a[0]+w[1]*a[1],N)*B)<1e-10;checks[1]+=1
 for bcoef in (1,2):
  actual=sum(phases(k*bcoef*(a[0]**2-2*a[1]**2),N)*Y for a,Y in zip(pts,arr))/N**2
  mult={w:sum(phases(k*bcoef*(a[0]**2-2*a[1]**2)+w[0]*a[0]+w[1]*a[1],N) for a in pts)/N**2 for w in pts}
  diag=sum(mult[w]*proj[w] for w in pts);err=hs(actual-diag);mx=max(mx,err);assert err<1e-10
  if math.gcd(k*bcoef,N)==1:assert abs(hs(actual)-1/N)<1e-10
  if k%N==0:assert hs(actual-proj[(0,0)])<1e-10
  checks[2]+=1
# Exact coset congruence and vector Cauchy on synthetic independent
# character components; use an invertible linear form mod p^s.
for p in (3,5,41):
 for s in range(3 if p<10 else 2):
  M=p**s;pts=list(itertools.product(range(M),repeat=2));C=len(pts)
  for t in range(s+2):
   k=p**t;frac=p**(-2*max(s-t,0));nrm=math.sqrt(frac)
   wlist=pts if C<100 else [pts[int(x)] for x in rng.integers(0,C,40)]
   # L(h)=(h1+h2,h2), determinant1. Coefficients supported exactly on congruence.
   supports=np.array([[((k*(h[0]+h[1])+w[0])%M==0 and (k*h[1]+w[1])%M==0) for w in wlist] for h in pts],bool)
   for col in supports.T:assert col.sum() in (0,p**(2*min(s,t)))
   X=rng.normal(size=supports.shape)+1j*rng.normal(size=supports.shape);X/=np.linalg.norm(X,axis=1)[:,None]
   gamma=supports*np.exp(2j*np.pi*rng.random(size=supports.shape))*.7
   out=(gamma*X).mean(axis=0)
   assert np.linalg.norm(out)<=.7*nrm+1e-12
   checks[3]+=supports.size
print('PASS Weyl character group law, basis character projections, generic quadratic twirl, coset congruence/Cauchy:',checks,'max error',mx)
