#!/usr/bin/env python3
"""Finite exact rational torsion checks and numerical approximate-character matrix stability.
Not native evolution or certification of the analytic Schmidt theorem."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from itertools import product, permutations
import numpy as np
from math import factorial

def ck(x,msg):
 if not x: raise AssertionError(msg)
L=((3,-4),(-2,3));I=((1,0),(0,1))
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mv(A,x):return tuple(sum(A[i][j]*x[j] for j in range(2)) for i in range(2))
def powm(A,p):
 r=I
 for _ in range(p):r=mul(r,A)
 return r
def inv(A):
 a,b=A[0];c,d=A[1];det=a*d-b*c
 return ((Q(d,det),Q(-b,det)),(Q(-c,det),Q(a,det)))
def torsion(p,k):
 A=powm(L,p);B=tuple(tuple(A[i][j]-I[i][j] for j in range(2))for i in range(2)); return tuple(x%1 for x in mv(inv(B),k))
count=0
for p in range(1,9):
 for k in product(range(-10,11),repeat=2):
  y=torsion(p,k);z=y
  for _ in range(p):z=tuple(x%1 for x in mv(L,z))
  ck(z==y,'exact torsion cycle');count+=1
print('PASS',count,'exact rational torsion cycle points')
# Numerical diagnostic for finite matrix stabilization: take exact cycles,
# perturb all three unitaries, then run elementary spectral cluster and torsion recovery.
rng=np.random.default_rng(4109)
def polar(A):
 u,s,v=np.linalg.svd(A,full_matrices=False);return u@v

def norm(A):return np.linalg.norm(A,2)
for p in (1,2,3,4,5):
 for rep in range(4):
  y=torsion(p,(rep+1, 2*rep-1));ys=[y]
  for _ in range(1,p):ys.append(tuple(x%1 for x in mv(L,ys[-1])))
  x=np.array(ys,dtype=float);C1=np.diag(np.exp(2j*np.pi*x[:,0]));C2=np.diag(np.exp(2j*np.pi*x[:,1]));U=np.zeros((p,p),complex)
  for j in range(p):U[(j+1)%p,j]=1
  # U C_i U* = C_i^{B columns}; check the native covariance orientation.
  ck(norm(U@C1@U.conj().T-C1@C1@C1@C2@C2@C2@C2)<1e-10,'covariance e1')
  ck(norm(U@C2@U.conj().T-C1@C1@C2@C2@C2)<1e-10,'covariance e2')
  delta=1e-11
  V1=polar(C1+delta*(rng.normal(size=(p,p))+1j*rng.normal(size=(p,p))))
  V2=polar(C2+delta*(rng.normal(size=(p,p))+1j*rng.normal(size=(p,p))))
  VU=polar(U+delta*(rng.normal(size=(p,p))+1j*rng.normal(size=(p,p))))
  eps=max(1e-11,norm(V1@V2-V2@V1),norm(VU@V1@VU.conj().T-np.linalg.matrix_power(V1,3)@np.linalg.matrix_power(V2,4)),norm(VU@V2@VU.conj().T-np.linalg.matrix_power(V1,2)@np.linalg.matrix_power(V2,3)))
  d,Z=np.linalg.eig(V1);Z=np.linalg.qr(Z)[0] # distinct clusters stable; within near-degenerate split its residual is O(eps)
  d=np.diag(Z.conj().T@V1@Z);W=Z.conj().T@V2@Z;U0=Z.conj().T@VU@Z
  groups=[];remaining=set(range(p));th=np.sqrt(eps)
  while remaining:
   g={min(remaining)};stop=False
   while not stop:
    q={i for i in remaining if any(abs(d[i]-d[j])<=th for j in g)};stop=q==g;g=q
   remaining-=g;groups.append(sorted(g))
  Wd=np.zeros_like(W);a=np.zeros(p,complex);b=np.zeros(p,complex);V=np.zeros_like(W)
  for g in groups:
   P=polar(W[np.ix_(g,g)]);u,Zg=np.linalg.eig(P);Zg=np.linalg.qr(Zg)[0];b[g]=np.diag(Zg.conj().T@P@Zg);a[g]=d[g[0]]/abs(d[g[0]]);V[np.ix_(g,g)]=Zg
  Up=V.conj().T@U0@V
  sig=max(permutations(range(p)),key=lambda s:np.prod([abs(Up[s[j],j]) for j in range(p)]))
  ck(min(abs(Up[sig[j],j]) for j in range(p))>=1/factorial(p)-1e-9,'det matching')
  xx=np.stack((np.angle(a),np.angle(b)),axis=1)/(2*np.pi); yy=[None]*p;rest=set(range(p))
  while rest:
   i=min(rest);cy=[i];j=sig[i]
   while j!=i:cy.append(j);j=sig[j]
   A=np.array(powm(L,len(cy)),dtype=int)-np.eye(2,dtype=int);k=np.rint(A@xx[i]).astype(int);v=torsion(len(cy),tuple(map(int,k)))
   for j in cy:yy[j]=v;rest.remove(j);v=tuple(z%1 for z in mv(L,v))
  for j in range(p):
   ck(tuple(z%1 for z in mv(L,yy[j]))==yy[sig[j]],'exact recovered torsion cycle')
   dx=xx[j]-np.array(yy[j],float);dx-=np.rint(dx);ck(np.max(abs(dx))<200*th,'near character')
  M=np.zeros_like(Up)
  for i,j in product(range(p),repeat=2):
   if yy[i]==tuple(z%1 for z in mv(L,yy[j])): M[i,j]=Up[i,j]
  ck(norm(Up-M)<200*th,'offblock truncation error')
print('PASS 20 perturbed finite character-cycle and off-block stability diagnostics')
