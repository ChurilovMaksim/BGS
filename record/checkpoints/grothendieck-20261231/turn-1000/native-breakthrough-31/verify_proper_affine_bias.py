import math
import numpy as np
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form
assert __debug__
rng=np.random.default_rng(20261231)
T=sp.Matrix([[3,2],[4,3]]); J=sp.Matrix([[0,-1],[1,0]])

for m in range(2,6):
 M=T**m-sp.eye(2); D=abs(int(M.det())); H=hermite_normal_form(M)
 a,b,c=int(H[0,0]),int(H[0,1]),int(H[1,1]); assert a*c==D
 def reduce(v):
  x,y=map(int,v); q=y//c; return ((x-b*q)%a,y%c)
 X=[(x,y) for y in range(c) for x in range(a)]
 idx={v:i for i,v in enumerate(X)}
 Mi=M.inv(); B=J*Mi
 assert B.T-B==J
 for i,j in [(0,0),(1,1)]:
  v=M[:,i]; q=(v.T*B*v)[0]/2+v[0]*v[1]/2
  assert q.q==1
 assert T.T*J*T==J and (T-sp.eye(2)).applyfunc(lambda n:n%2)==sp.zeros(2)
 q=np.array([float(((sp.Matrix(x).T*B*sp.Matrix(x))[0]+x[0]*x[1])/2%1) for x in X]); z=np.exp(2j*np.pi*q)
 assert np.max([abs(z[i]-z[idx[reduce(T*sp.Matrix(v))]]) for i,v in enumerate(X)])<1e-10
 # Every autocorrelation exact chirp, evaluated directly on sampled shifts.
 for j in np.unique(np.r_[0,rng.integers(D,size=12)]):
  v=X[j]; shift=np.array([idx[reduce((x[0]+v[0],x[1]+v[1]))] for x in X]); C=np.vdot(z,z[shift])/D
  assert abs(C-(1 if j==0 else 0))<1e-10
 # Identify true primitive orbits; test all coset matrix partition/half same-rotation bound.
 owner=np.full(D,-1,int); orb=[]
 for i,v in enumerate(X):
  if owner[i]!=-1: continue
  o=[]; j=i
  while j not in o:
   o.append(j);j=idx[reduce(T*sp.Matrix(X[j]))]
  assert j==i
  if len(o)==m: own=len(orb);orb.append(o)
  else: own=-2
  owner[o]=own
 P=np.where(owner>=0)[0]; n=len(orb)
 if not n:continue
 amplitudes=np.sqrt(rng.uniform(.8,1.2,n));amplitudes/=np.linalg.norm(amplitudes)*math.sqrt(m)
 aweights=m*amplitudes;L=aweights.sum()
 zorb=np.exp(2j*np.pi*rng.random(n));S0=aweights@zorb;S2=aweights@(zorb**2)
 alpha=.002+.001j
 def Z(alpha):return zorb*np.exp(1j*(alpha*zorb.conj()+alpha.conjugate()*zorb).real)
 assert abs(aweights@Z(alpha)-S0-1j*alpha*L-1j*alpha.conjugate()*S2)<=2*abs(alpha)**2*L*(1+1e-9)
 for h in range(1,m):
  if m%h:continue
  A=T**h-sp.eye(2); G=[i for i,v in enumerate(X) if all(t.q==1 for t in A*Mi*sp.Matrix(v))]
  assert len(G)==abs(int(A.det()))
  if 2*h==m:
   BB=(T**h+sp.eye(2)).T*B*(T**h+sp.eye(2)); Bh=J*A.inv()
   assert all(v.q==1 for v in BB-2*Bh)
  # compare direct signed root sum and compressed orbit matrix on random translates.
  for ui in np.unique(np.r_[0,rng.integers(D,size=3)]):
   u=X[ui]; E={idx[reduce((u[0]+X[v][0],u[1]+X[v][1]))] for v in G};
   assert len(E)==len(G)
   counts={}; num_same=0
   for vi in E:
    v=X[vi]
    for xi in P:
     x=X[xi]; yi=idx[reduce((x[0]+v[0],x[1]+v[1]))];i,j=owner[yi],owner[xi]
     if i<0:continue
     if i==j:
      if vi!=0:num_same+=1
      continue
     counts[i,j]=counts.get((i,j),0)+1
   Avals={k:ct*amplitudes[k[0]]*amplitudes[k[1]] for k,ct in counts.items()}
   frob=sum(v*v for v in Avals.values())
   assert frob<=m*m*D*len(E)*amplitudes.max()**4*(1+1e-12)
   zz=Z(alpha); s1=sum(Avals[i,j]*zz[i]*zz[j].conjugate() for i,j in Avals)
   s2=sum(counts[i,j]*(amplitudes[i]*zz[i])*np.conj(amplitudes[j]*zz[j]) for i,j in counts)
   assert abs(s1-s2)<1e-10
 print('m',m,'D',D,'primitive',len(P),'orbits',n,'PASS')
