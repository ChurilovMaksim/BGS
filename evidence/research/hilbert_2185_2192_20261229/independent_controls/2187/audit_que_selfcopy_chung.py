#!/usr/bin/env python3
"""Independent exact N=3 test in Q(sqrt(-3)); not a quantization proof."""
if not __debug__: raise RuntimeError('optimized Python unsupported')
from fractions import Fraction as F
from itertools import product
from collections import Counter
from pathlib import Path
from hashlib import sha256
f=Path(__file__).parent.parent/'geometry/que/native_two_observer_density_selfcopy_quantum_unique_equation.md'
if sha256(f.read_bytes()).hexdigest()!='996effe54e38aad0772e22c8a8716eeb295c5bf7f1f6e58f6d89d89ef61c7001':raise RuntimeError('source changed')
Z=(F(0),F(0));one=(F(1),F(0));w=(F(-1,2),F(1,2));wc=(w[0],-w[1]);cube=(one,w,wc)
def A(x,y):return(x[0]+y[0],x[1]+y[1])
def M(x,y):return(x[0]*y[0]-3*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def B(x):return x[0],-x[1]
def scaled(t,x):return t*x[0],t*x[1]
def sumz(xs):
 s=Z
 for x in xs:s=A(s,x)
 return s
def chain(*xs):
 s=one
 for x in xs:s=M(s,x)
 return s
I=range(3)
def mm(A,B):return [[sumz(M(A[i][k],B[k][j]) for k in I) for j in I] for i in I]
def star(A):return [[B(A[j][i]) for j in I] for i in I]
def tr(A):return sumz(A[i][i] for i in I)
def proj(v):return [[M(v[i],B(v[j])) for j in I] for i in I]
cs=Counter()
def ck(b,key):
 if not b:raise ArithmeticError(key)
 cs[key]+=1
for n in range(1,12):
 v=tuple(scaled(1+((2*j+n)%3),cube[((n+1)*j+j*j)%3]) for j in I);u=tuple(scaled((j+n)%3,cube[((n+2)*j)%3]) for j in I);P=proj(v);Q=proj(u);rho=[[A(P[i][j],scaled(n%4,Q[i][j])) for j in I] for i in I];tot=tr(rho)[0];rho=[[scaled(1/tot,z) for z in row] for row in rho];purity=tr(mm(rho,rho))[0];qs=[]
 for b,a in product(I,repeat=2):
  W=[[cube[(b*j)%3] if i==(j+a)%3 else Z for j in I] for i in I]
  # Independent direct contraction of the N^2-vector against rho ⊗ conjugate(rho).
  q=scaled(F(1,3),sumz(chain(B(W[i][j]),rho[i][l],B(rho[j][h]),W[l][h]) for i,j,l,h in product(I,repeat=4)))
  alt=scaled(F(1,3),tr(mm(mm(mm(star(W),rho),W),rho)))
  ck(q==alt and q[1]==0 and 0<=q[0]<=F(1,3),'mixed-Weyl-contraction');qs.append(q[0]);
  if a==b==0:ck(q[0]==purity/3,'normalized-identity-weight')
 ck(sum(qs)==1,'complete-pair-chord-probabilities')
 for z in (v,u,(one,w,wc)):
  E=proj(z);out=tr(mm(rho,E));bar=lambda A:[[B(x) for x in row] for row in A];incoming=tr(mm(bar(rho),bar(E)));wrong=tr(mm(bar(rho),E));ck(out==incoming,'physical-incoming-conjugate')
  if wrong!=out:cs['nontransposed-probe-counterexample']+=1
ck(cs['nontransposed-probe-counterexample']>0,'nonvacuity')
print(dict(cs))
