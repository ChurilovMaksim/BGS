#!/usr/bin/env python3
"""Independent exact raw cylinder factorization, island Möbius partitions, and bare lattice phase/gluing controls."""
from itertools import product,combinations
from fractions import Fraction as F
import random,math,cmath
import numpy as np
def need(k,m):
 if not k:raise RuntimeError(m)
def F0(Q,q):return -(3*Q*Q-2*Q*q+3*q*q)/8
def d1(Q,q):return (-3*Q+q)/4
def d2(Q,q):return (Q-3*q)/4
def mm(A,B):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def mv(A,x):return [sum(a*b for a,b in zip(r,x)) for r in A]
def fract(x):return x%1
def gtest():
 marks=0;rng=random.Random(822)
 for _ in range(500):
  q=F(rng.randrange(-40,80),23);p=F(rng.randrange(-40,80),23)
  need(F0(q+1,p+3)-F0(q,p)==-2*p-3,'actual first affine branch shift')
  need(F0(q,p+4)-F0(q,p)==q-3*p-6,'actual second affine branch shift')
  need(d1(q+1,p+3)==d1(q,p) and d2(q+1,p+3)-d2(q,p)==-2,'first derivative glue')
  need(d1(q,p+4)-d1(q,p)==1 and d2(q,p+4)-d2(q,p)==-3,'second derivative glue')
  marks+=4
 return marks
def island():
 r=random.Random(99);n=4;Q=np.array([[complex(r.uniform(-2,2),r.uniform(-2,2)) for j in range(n)] for i in range(n)]);Q=np.linalg.qr(Q)[0]
 def b(a,c,z):return ((a+3*c+7*z)%9)/10 # arbitrary actual finite soft triple, no phase replacement
 count=0
 for m in (3,4,5,6):
  full=(1<<m)-1;FEs={}
  for E in range(full+1):
   s=0j
   for x in product(range(n),repeat=m):
    s+=math.prod(Q[x[i],x[(i+1)%m]]*(b(x[i-1],x[i],x[(i+1)%m]) if (E>>i)&1 else 1.) for i in range(m))
   FEs[E]=s
   if E==full:continue
   # rotate point zero into unmarked vertex; remaining consecutive bad runs followed by exact U edges
   j=next(i for i in range(m) if not E>>i&1);T=np.eye(n,dtype=complex);i=0
   while i<m:
    if not ((E>>((j+i+1)%m))&1):T=T@Q;i+=1;continue
    v=1
    while ((E>>((j+i+v+1)%m))&1):v+=1
    K=np.zeros((n,n),complex)
    for x in product(range(n),repeat=v+2):
     K[x[0],x[-1]]+=math.prod(Q[x[k],x[k+1]] for k in range(v+1))*math.prod(b(x[k-1],x[k],x[k+1]) for k in range(1,v+1))
    T=T@K;i+=v+1
   need(abs(np.trace(T)-s)<2e-11,'shared endpoint signed island product');count+=1
  for S in range(full+1):
   v=sum((-1)**((E^S).bit_count())*x for E,x in FEs.items() if E&S==S)
   u=0j
   for x in product(range(n),repeat=m):
    u+=math.prod(Q[x[i],x[(i+1)%m]]*(b(x[i-1],x[i],x[(i+1)%m]) if (S>>i)&1 else 1-b(x[i-1],x[i],x[(i+1)%m])) for i in range(m))
   need(abs(v-u)<2e-11,'full Mobius atom mass');count+=1
 return count
def root():
 rng=random.Random(721);L=[[3,-4],[-2,3]];count=0
 for m in range(3,14):
  A=[[1,0],[0,1]]
  for _ in range(m):A=mm(L,A)
  B=[[A[i][j]-int(i==j) for j in range(2)] for i in range(2)];det=B[0][0]*B[1][1]-B[0][1]*B[1][0];inv=[[F(B[1][1],det),F(-B[0][1],det)],[F(-B[1][0],det),F(B[0][0],det)]]
  for _ in range(30):
   z0=[fract(t) for t in mv(inv,[rng.randrange(-999,999),rng.randrange(-999,999)])]
   zs=[z0]
   for _ in range(m-1):zs.append([fract(t) for t in mv(L,zs[-1])])
   need(all(fract(t-s)==0 for t,s in zip(mv(L,zs[-1]),z0)),'exact root generation')
   Z=list(reversed(zs));q=[z[0] for z in Z];ps=[z[1] for z in Z]
   ell=[]
   for i in range(m):
    l=[k for k in range(4) if (d1(q[i],q[(i+1)%m]+k)-ps[i])%1==0]
    need(len(l)==1,'unique genuine image root labels');ell.append(l[0])
   k=[d2(q[i-1],q[i]+ell[i-1])+d1(q[i],q[(i+1)%m]+ell[i]) for i in range(m)]
   need(all(a.denominator==1 for a in k),'root stationarity modulo integer')
   N=131;qnew=[F(round(t*N),N) for t in q];xi=[u-v for u,v in zip(qnew,q)]
   action=sum(F0(q[i],q[(i+1)%m]+ell[i])-k[i]*q[i] for i in range(m))
   H=sum(F0(qnew[i],qnew[(i+1)%m]+ell[i])-F0(q[i],q[(i+1)%m]+ell[i])-d1(q[i],q[(i+1)%m]+ell[i])*xi[i]-d2(q[i],q[(i+1)%m]+ell[i])*xi[(i+1)%m] for i in range(m))
   ephase=N*(sum(F0(qnew[i],qnew[(i+1)%m]+ell[i]) for i in range(m))-action-H)
   need(ephase.denominator==1,'failed genuine exact lattice action factor');count+=1
 return count
if __name__=='__main__':print('PASS',gtest(),'exact affine bare-gluing tests,',island(),'all cyclic signed island and full-Mobius cases through m=6,',root(),'distinct trial classical roots with exact four-image momentum matching and exact stationary lattice phase correction.')
