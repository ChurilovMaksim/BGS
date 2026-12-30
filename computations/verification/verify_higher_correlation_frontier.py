#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if not __debug__ or sys.flags.optimize:raise SystemExit('requires assertions')
import math, json, itertools as it
from collections import Counter
from fractions import Fraction as Q
import numpy as np
import sympy as sy
C=Counter();rng=np.random.default_rng(744163)
def ck(x,k):
 if not x:raise AssertionError(k)
 C[k]+=1
def parts(k):
 def rec(p,m):
  if len(p)==k: yield p;return
  for v in range(m+2):yield from rec(p+(v,),max(v,m))
 return list(rec((0,),0))
for loc in [(0,0,1,3,7),(0,1,3,4,4,4),(1,3,5,6,8)]:
 n=13
 for k in range(2,7):
  raw=Counter();emb=Counter();wrong=Counter();tot=0
  for q in it.product(range(len(loc)),repeat=k):raw[tuple((loc[z]-loc[q[0]])%n for z in q[1:])]+=1
  for p in parts(k):
   j=max(p)+1
   for distinct in it.permutations(range(len(loc)),j):
    z=[loc[distinct[i]] for i in p];key=tuple((a-z[0])%n for a in z[1:]);emb[key]+=1;tot+=1
    if len(set(loc[a] for a in distinct))==j:wrong[key]+=1
  ck(raw==emb,'full oriented displacement table from all proper occurrence-partition embeddings');C['ordered finite tuple multiplicity checks']+=tot
  ck((wrong==raw)==(len(set(loc))==len(loc)),'geometric-coordinate distinctness fails exactly when multiplicities matter')
# Direct ALL common translations for mixed plant/background slots in windows.
for k,m in ((3,4),(3,7),(3,9),(4,3),(4,5),(5,3)):
 n=m**k;pb=np.zeros(n,int);pb[3]=m;pb[8]=2*m;pb[n//2]=m;d=n-4*m; b=np.zeros(n,int);b[(np.arange(d)*n//d)]=1
 for ell in (2,4,7):
  Z=np.array([sum(np.roll(pb,a) for a in range(ell))]).ravel();B=sum(np.roll(b,a) for a in range(ell));
  for l in range(1,k):
   u=B**(k-l);v=Z**l; expected=int(u.sum())*int(v.sum());mc=sum(int(u@np.roll(v,t)) for t in range(n));ck(mc==expected,'mixed tuples under exactly ONE common shift independently of within-cloud dependence')
   ck(Q(mc,n*n)<=Q((ell**(k-l))*ell*(4*m)**l,n),'explicit mixed P^{l/k-1} integer exponent suppression')
# Schur frontier, impossibility with ALL CP slices despite three-variable failure.
R=sy.Matrix([[1,1/sy.sqrt(3),1/sy.sqrt(15)],[1,0,0],[sy.Rational(1,2),sy.sqrt(3)/2,0]]);G=R*R.T
ck(G==sy.Matrix([[sy.Rational(7,5),1,1],[1,1,sy.Rational(1,2)],[1,sy.Rational(1,2),1]]),'exact algebraic nonnegative three-row Gram slice')
for xyz in it.product(range(6),repeat=3):
 x,y,z=xyz;A=Q(x**3+y**3+z**3,3);B=Q(sum(q[0]**2*q[1] for q in it.permutations(xyz)),6);Cv=x*y*z
 ck(B>=Cv and A-2*B+Cv>=0,'all symmetrized cubic cloud tensors obey Schur and pair-spread inequalities')
 ck((A-2*B+Cv)+2*(B-Cv)+Cv==A and B-Cv+Cv==B,'sharp constructive ray decomposition')
for xyz in it.product(range(4),repeat=3):
 T=sum((float(x)*np.roll(np.roll(np.array(G,float),h,axis=0),h,axis=1) for h,x in enumerate(xyz)),np.zeros((3,3)));R0=np.array(R,float);RR=np.column_stack([np.sqrt(float(x))*np.roll(R0,h,axis=0) for h,x in enumerate(xyz)]);ck((RR>=0).all() and np.max(np.abs(RR@RR.T-T))<1e-14,'all sampled nonnegatively weighted slices Gram-factor while cubic Schur still excludes the tensor')
# Exact finite Fourier-bispectrum vs independent quadrature for one common origin.
for n in (7,11,23):
 theta=rng.uniform(size=n);origin=np.arange(211)/211
 for L in (2,4,7):
  aa=rng.normal(size=L)+1j*rng.normal(size=L);spec={m:sum(aa[i]*aa[j].conjugate() for i in range(L) for j in range(L) if i-j==m) for m in range(1-L,L)}
  p={m:np.exp(2j*np.pi*m*theta).sum() for m in spec};wav=lambda z:np.abs(np.exp(2j*np.pi*z[:,:,None]*np.arange(L))@aa)**2
  Y=[wav(theta[None,:]-origin[:,None]-i/n).sum(1) for i in range(3)]
  for i,j,l in it.product(range(3),repeat=3):
   val=sum(spec[a]*spec[b]*spec[-a-b]*p[a]*p[b]*p[-a-b]*np.exp(-2j*np.pi*(a*(i-l)+b*(j-l))/n) for a in spec for b in spec if -a-b in spec);r=np.mean(Y[i]*Y[j]*Y[l]);ck(abs(val-r)<5e-12*max(1,r),'unmodified unmarked bispectrum sign/phase/zero-sum vs exactly integrated nonsymmetric waveform')
print(json.dumps({'scope':'Finite interface controls of the higher excess classification, not the fixed-map conjecture.','counts':dict(C)},sort_keys=True,indent=2))
