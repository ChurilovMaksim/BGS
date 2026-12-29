#!/usr/bin/env python3
"""Finite high-degree, noncommutative, twirl, analytic-sublevel and bad-space tests (not an asymptotic proof)."""
if not __debug__: raise RuntimeError('Assertions required; optimized execution is not validation.')
from itertools import product
from fractions import Fraction as F
import numpy as np
import json
from math import factorial,pi
rng=np.random.default_rng(4138271)
# Actual finite Weyl twirl; a near scalar retains squared, not linear, tracial deficit.
twirl=rad=0
for n in (3,5,7,9,11):
 X=np.roll(np.eye(n),1,axis=0);Z=np.diag(np.exp(2j*pi*np.arange(n)/n));I=np.eye(n)
 for i in range(5):
  H=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));H=(H+H.conj().T)/2
  h,B=np.linalg.eigh(H);W=(B*np.exp(1j*h/(40*n)))@B.conj().T;tr=np.trace(W)/n
  avg=np.zeros_like(W)
  for a,b in product(range(n),repeat=2):
   T=np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b);avg+=T@W@T.conj().T/(n*n)
  assert np.linalg.norm(avg-tr*I,2)<3e-15
  e=max(np.linalg.norm(W@T-T@W,2) for T in (X,Z));dist=np.linalg.norm(W-tr*I,2)
  assert dist<=2*n*e+3e-15
  assert abs(1-abs(tr)**2-np.linalg.norm(W-tr*I,'fro')**2/n)<8e-15
  for r in (1,3,n,n*n):
   assert 1-abs(tr)**(2*r)<=r*dist*dist+1e-12;rad+=1
  twirl+=1
# Exact rational finite group model on S_3 with arbitrary nontrivial word relations.
I=(0,1,2);A=(1,0,2);B=(0,2,1)
def comp(a,b):return tuple(a[i] for i in b)
def permword(w):
 g=I
 for a in w:g=comp(g,(A,B)[a])
 return g
rels=0;nrel=0;returns=0
for n in range(1,12):
 for w in product(range(2),repeat=n):
  g=permword(w);ts=sum(comp(g,x)==x for x in __import__('itertools').permutations(I)); assert ts==6*int(g==I)
  # inject a nontrivial phase for every A letter: unbalanced trace around AA may carry a phase.
  raw=1j**sum(i==0 for i in w)*ts/6
  for r in (1,3,7):assert abs(raw)**(2*r)==int(g==I)
  rels+=(g==I);nrel+=(g!=I)
 if n==6:assert permword((0,1,0,1,0,1))==I and permword((0,1,0,1))!=I;returns+=1
# Accurate spectator-valued weighted two-projection moment after physical trace, with phases.
# qutrit Weyls give a simple projective model G=Z_3^2 with true nontrivial scalar loop.
N=3;X=np.roll(np.eye(N),1,axis=0);Z=np.diag(np.exp(2j*pi*np.arange(N)/N));phase=np.exp(2j*pi/3)
comm=X@Z@X.conj().T@Z.conj().T;assert np.linalg.norm(comm-np.trace(comm)/N*np.eye(N),2)<1e-15 and abs(np.trace(comm)/N-1)>1
V=np.array([[.6,.8],[-.8,.6]],complex);aux=(np.diag([1,phase]),V@np.diag([1,phase**2])@V.conj().T); pw=(X,Z);cases=0
for p,q in ((1,0),(0,1),(1,1),(2,0),(2,1)):
 d=3**(p+q);RR=[]
 for a,W in enumerate(pw):
  R=np.array([[1]],complex)
  for k in range(p):R=np.kron(R,W)
  for k in range(q):R=np.kron(R,W.conj())
  T=np.kron(R,aux[a]);Rproj=sum(phase**(-a*b)*np.linalg.matrix_power(T,b) for b in range(3))/3;RR.append(Rproj)
 A0=(RR[0]+RR[1])/2
 for n in (1,2,3):
  avg=0
  for w in product(range(6),repeat=n):
   WW=np.eye(3,dtype=complex)
   for u in w:WW=WW@np.linalg.matrix_power(pw[u//3],u%3)
   avg+=abs(np.trace(WW)/3)**(p+q)/(6**n)
  E=np.trace(np.linalg.matrix_power(A0,n).reshape(d,2,d,2),axis1=0,axis2=2)/d
  assert np.linalg.norm(E,2)<=avg+1e-12
  vals,vec=np.linalg.eigh(A0);th=.88;tail=vec[:,vals>=th]@vec[:,vals>=th].conj().T
  ep=np.trace(tail.reshape(d,2,d,2),axis1=0,axis2=2)/d
  assert np.linalg.eigvalsh(th**(-n)*E-ep).min()>-1e-12;cases+=1
# Finite positive partition trace bound with arbitrary spin phases for permutation quantizations.
loc=0
for n in (17,31,43):
 for width in (2,3,5,9):
  # overlapping positive bumps, normalized by fourth-power partition pointwise
  V=np.array([[max(0.,1.1-min((i-j)%n,(j-i)%n)/width) for i in range(n)] for j in range(0,n,width)])
  V/=np.sum(V**4,axis=0)**.25;A=V**2
  assert np.max(abs(np.sum(A*A,axis=0)-1))<5e-16
  for k in range(9):
   g=rng.permutation(n);phase=np.exp(1j*rng.uniform(-8,8,n));Tw=sum(phase[i] for i in range(n) if g[i]==i)/n
   assert abs(Tw)<=np.sum(A*A[:,g])/n+1e-15;loc+=1
# Uniform rank clipping for products with mutually rotating bad subspaces.
rank=0;align=0
for n in (17,23,31):
 for m in (1,2,3,6):
  for same in (False,True):
   prod0=np.eye(n);prod1=np.eye(n);r=2;s=.7;U=np.eye(n)
   for k in range(m):
    if not same:U=np.linalg.qr(rng.normal(size=(n,n)))[0]
    d=np.array([1]*r+[s]*(n-r));A=U@np.diag(d)@U.T;C=U@np.diag([0]*r+[s]*(n-r))@U.T
    prod0=prod0@A;prod1=prod1@C
   assert sum(np.linalg.svd(prod0-prod1,compute_uv=False)>1e-11)<=m*r
   assert np.linalg.norm(prod0,'fro')/n**.5<=s**m+2*(m*r/n)**.5+1e-12
   if same:assert np.linalg.norm(prod0,2)>.99999;align+=1
   rank+=1
# Rational divided-difference lower bound for analytic sublevel sets, exact signs/degree.
div=0
for k in range(1,10):
 for d in (1,2,4,7):
  xs=[F(i*d,17) for i in range(k+1)]; vals=[(x-F(1,7))**k for x in xs]
  dd=sum(vals[j]/__import__('math').prod(xs[j]-xs[i] for i in range(k+1) if i!=j) for j in range(k+1));assert dd==1;div+=1
print(json.dumps(dict(genuine_weyl_twirls=twirl,squared_phase_strength_controls=rad,classical_relator_words=rels,nonrelator_words=nrel,extra_nonfree_relation=returns,noncommuting_spectator_partial_trace=cases,localized_positive_trace_bounds=loc,inhomogeneous_clipped_products=rank,aligned_outlier_opnorm_stays_one=align,analytic_sublevel_divided_differences=div),sort_keys=True,indent=2))
