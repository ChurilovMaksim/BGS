#!/usr/bin/env python3
"""Independent exact finite SL2 tower orbits, actual Weyl mask positivity/calibration and moving-comb coset compression."""
from collections import Counter
from itertools import product
from math import gcd
import numpy as np
import random
def need(k,m):
 if not k:raise RuntimeError(m)
def orbits():
 count=0;averages=0
 for n in (9,27):
  pairs=list(product(range(n),repeat=2));prim=[(a,b) for a,b in pairs if gcd(gcd(a,b),n)==1];G=[(a,b,c,d) for a,c in prim for b,d in pairs if (a*d-b*c)%n==1]
  for q in (3,9,27):
   if n%q:continue
   v=(n//q,2*n//q);C=Counter(((d*v[0]-b*v[1])%n,(-c*v[0]+a*v[1])%n) for a,b,c,d in G)
   target={(n//q*a,n//q*b) for a,b in product(range(q),repeat=2) if a%3 or b%3}
   need(set(C)==target and set(C.values())=={len(G)//len(target)},'nonuniform actual finite SL2 orbit');count+=1
 for n in (9,27,81):
  for Q in (1,3,9,27):
   if Q>=n/2:continue
   for q in (3,9,27,81):
    if n%q:continue
    roots=np.exp(2j*np.pi*np.arange(q)/q);F=abs(sum(roots**j for j in range(Q))/Q)**2
    P=[F[a]*F[b] for a,b in product(range(q),repeat=2) if a%3 or b%3]
    target=0 if q<=Q else Q**-2
    need(abs(sum(P)/len(P)-target)<1e-14,'incorrect critical primitive-order bias');averages+=1
 return count,averages
def weyl(n,a,b):
 W=np.zeros((n,n),complex);j=np.arange(n);W[j,(j+a)%n]=np.exp(2j*np.pi*((b*(j+pow(2,-1,n)*a))%n)/n);return W
def matrices():
 S=0;C=0;G=0; rng=np.random.default_rng(20261228)
 for n,Q,L in [(9,3,3),(27,3,3),(27,9,3)]:
  labels=list(product(range(n),repeat=2));Ws=np.array([weyl(n,*v) for v in labels]);U=np.linalg.qr(rng.standard_normal((n,n))+1j*rng.standard_normal((n,n)))[0]
  powers=[np.linalg.matrix_power(U,j) for j in (3,4,8)];ww=np.array([.3,1.2,0.5])
  Es=sum(w*abs(np.einsum('vij,ij->v',Ws.conj(),A)/n)**2 for w,A in zip(ww,powers));need(abs(Es.sum()-ww.sum())<2e-13,'true Weyl completeness')
  Cs=np.zeros(len(labels),complex)
  for w,A in zip(ww,powers):Cs+=w*np.trace(Ws.conj().transpose(0,2,1)@A@Ws@A.conj().T,axis1=-2,axis2=-1)/n
  F=abs(sum(np.exp(2j*np.pi*j*np.arange(n)/n) for j in range(Q))/Q)**2
  for t in range(10):
   B=np.eye(2,dtype=int)
   for _ in range(5):B=(B@np.array([[1,int(rng.integers(n))],[0,1]])@np.array([[1,0],[int(rng.integers(n)),1]]))%n
   a,b,c,d=B.flatten();Uinv=lambda x,y:((d*x-b*y)%n,(-c*x+a*y)%n)
   labels2=[Uinv(*v) for v in labels];c0=lambda x:max(Q-min(x,n-x),0)/Q**2
   r=sum(c0(i)*c0(j)*Cs[k] for k,(i,j) in enumerate(labels2));z=sum(F[i]*F[j]*Es[k] for k,(i,j) in enumerate(labels2));need(abs(r-z)<5e-12 and r.real>=Es[0]-1e-12,'incorrect actual signed Weyl frame positivity/dual orientation');S+=1
  K=[(n//L*u,n//L*v) for u,v in product(range(L),repeat=2)];A=np.array([weyl(n,*s) for s in K]);Ps=[sum(np.exp(-2j*np.pi*(u*b-v*a)/L)*A[z] for z,(u,v) in enumerate(product(range(L),repeat=2)))/L**2 for a,b in product(range(L),repeat=2)];r=n//L**2
  need(all(np.linalg.norm(P@P-P)<1e-12 and abs(np.trace(P)-r)<1e-13 for P in Ps),'actual maximal comb rank')
  for _ in range(9):
   t=tuple(rng.integers(n,size=2));M=weyl(n,*t)
   x=sum(Es[((t[0]+a)%n)*n+(t[1]+b)%n] for a,b in K);z=sum(w*sum(abs(np.trace(P@M.conj().T@A))**2 for P in Ps)/(n*r) for w,A in zip(ww,powers))
   need(abs(x-z)<3e-13,'unsigned true moving coset compression');C+=1
  for V in Ps:
   uu,vv=np.linalg.eigh(V);basis=vv[:,uu>.5]
   for e in basis.T:
    # actual translated windows and Bessel eigenvalue bound, no hidden eigenstate assumption
    b=np.array([np.linalg.matrix_power(U,m)@e for m in (17,18)]).T;lam=np.linalg.norm(b.conj().T@b,2);need(lam<=2+1e-13,'true small clock Gram')
    for t in (0,1,2):
     x=weyl(n,t,2*t)@e;need(np.linalg.norm(b.conj().T@x)**2<=lam+1e-13,'Bessel moving output');G+=1
 return S,C,G
if __name__=='__main__':print('PASS exact finite SL2 orbit and primitive-order averages',orbits(),'; independent true matrix mask/coset/Bessel identities',matrices())
