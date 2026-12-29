#!/usr/bin/env python3
"""Independent raw paths vs record-matrix TV; support combinatorics exact; literal kernel checked separately."""
import itertools as I, math, random
import numpy as np
from verify_sparse_position_relation import native
import mpmath as mp
mp.mp.dps=165
def need(p,float_reason):
 if not p:raise RuntimeError(float_reason)
def prep(n,m):
 p=np.indices((n,)*m,dtype=np.int8).reshape((m,-1))
 return p
def run(U,m,S,eta,p):
 n=len(U);cn=n*(n-1);V=[(a,b) for a,b in I.product(range(n),repeat=2) if a!=b];s=len(S)
 X=np.array([U[a,:]*U[b,:].conj() for a,b in V]);Y=np.array([U[:,a]*U[:,b].conj() for a,b in V]).T;P=abs(U)**2;J=np.ones_like(P)/n;th=np.linalg.norm(P-J,ord=2);C=n*np.max(P);hide=set();Es=[];hs=[];Us=[];sr=0
 for j,t in enumerate(S):
  h=(S[(j+1)%s]-t)%m or m;hs.append(h)
  if h==1:E=np.array([[abs(U[a,c]*U[b,d].conj()) for c,d in V] for a,b in V])
  elif h<=3:
   E=abs(X@np.linalg.matrix_power(P,h-2)@Y);hide.update((t+k)%m for k in range(1,h))
  else:
   u=max(1,int(eta*(h-2)/4));Us.append(u);hide.update((t+k)%m for k in range(1,u+1));hide.update((t+h-k)%m for k in range(1,u+1));W=np.linalg.matrix_power(P,u);E=abs(X@W)@np.linalg.matrix_power(P,h-2*u-2)@abs(W@Y)
  Ebound=n if h==1 else np.sqrt(n) if h==2 else C**.5 if h==3 else C*th**(2*(u-1))
  need(np.linalg.norm(E,'fro')<=Ebound*(1+1e-10)+1e-12,'gap Frobenius estimate');Es.append(E)
 D=np.eye(cn)
 for E in Es:D=D@E
 coeff=np.trace(D);dim=0;z=[];key=[];rr=[t for t in range(m) if t not in hide]
 amps=U[p,np.roll(p,-1,axis=0)].prod(axis=0)
 for ds in I.product(range(1,n),repeat=s):
  y=p.copy()
  for t,d in zip(S,ds):y[t]=(y[t]+d)%n
  vals=amps*U[y,np.roll(y,-1,axis=0)].prod(axis=0).conj()
  kk=np.zeros(p.shape[1],dtype=np.int64)
  for t in rr:kk=n*kk+p[t]
  for t in S:kk=n*kk+y[t]
  key.append(kk);z.append(vals)
 k=np.concatenate(key);z=np.concatenate(z);uni,i=np.unique(k,return_inverse=True)
 sums=np.bincount(i,weights=z.real)+1j*np.bincount(i,weights=z.imag);raw=np.sum(abs(sums));need(abs(raw-coeff)<2e-10*max(1,abs(raw)),'raw grouped TV != formula')
 need(len(hide)<=2*s+eta*m/2+1e-11 and sum(2*(u-1) for u in Us)>=eta*m/2-(4+2.5*eta)*s-1e-12,'calendar estimate')
 return len(z),len(uni)
def literal():
 n=3;U=native(n);P=mp.matrix([[abs(U[a,b])**2 for b in range(n)] for a in range(n)]);P2=P**2;J=mp.mpf(1)/n;g=1
 eps=max(abs(n*P[i,j]-1) for i in range(n) for j in range(n));need(0<eps<mp.mpf('1e-79'),'literal imperfect physical mixing lost')
 out=0
 for a,b,p,q in I.product(range(n),repeat=4):
  if a==b:continue
  # Each fixed exterior and center has two hidden common labels at g=1.
  z=mp.mpc(0);w=mp.mpf(0)
  for u,v in I.product(range(n),repeat=2):
   c=P[p,u]*U[u,a]*mp.conj(U[u,b])*U[a,v]*mp.conj(U[b,v])*P[v,q]
   z+=c;w+=abs(c)
  # 165 digits is enough for the positive relative guard via stable centered evaluation (order 1e-164).
  c=sum((P[p,u]-J)*U[u,a]*mp.conj(U[u,b]) for u in range(n))*sum(U[a,v]*mp.conj(U[b,v])*(P[v,q]-J) for v in range(n))
  need(abs(z-c)<mp.mpf('1e-164') and abs(c)<=(eps/(1-eps))**2*w*(1+mp.mpf('1e-50')),'physical centered halo formula or conditional absolute domination')
  out+=1
 return out
def bounds():
 rng=random.Random(44);ncase=0
 for m in range(5,121):
  for z in range(60):
   s=rng.randint(1,min(15,m));S=sorted(rng.sample(range(m),s));hs=[(S[(j+1)%s]-t)%m or m for j,t in enumerate(S)]
   a=rng.randrange(1,100);# eta=a/100
   us=[max(1,a*(h-2)//400) for h in hs if h>=4]
   hidden=sum(h-1 for h in hs if h<=3)+2*sum(us);need(200*hidden<=400*s+a*m,'hidden exceptional length');need(200*sum(2*(u-1) for u in us)>=a*m-(800+5*a)*s,'total decay exposure')
   ncase+=1
 return ncase
def main():
 rng=np.random.default_rng(42);ncase=raw=record=0
 for n,m,sets in ((2,9,[(0,),(3,),(0,1),(0,2),(0,3),(1,5),(0,2,4),(1,2,6)]),(3,6,[(0,),(5,),(1,2),(0,2),(1,4),(0,1,3)]),(3,8,[(7,),(2,6),(1,2),(2,4,7),(0,1,2)])):
  z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));U=np.linalg.qr(z)[0];p=prep(n,m)
  for S in sets:
   v,k=run(U,m,S,.75,p);ncase+=1;raw+=v;record+=k
 print(f'PASS {ncase} genuine nonflat direct full-word support inventories ({raw} raw physical-form pairs, {record} grouped joint records) vs transferred counting variation including cyclic length-1,2,3,>=4 gaps; {bounds()} deterministic integral buffer/time exposure checks; {literal()} literal N=3 fixed-tau conditional halo inequalities at 165 digits. Counterexample coverage is finite and does not infer a spectral asymptotic.')
if __name__=='__main__':main()
