#!/usr/bin/env python3
"""Independent finite checks; no native BGS computation or asymptotic proof."""
from collections import Counter
from fractions import Fraction
from math import ceil, sqrt
import itertools, json
import numpy as np
R=np.random.default_rng(20261230); C=Counter()
def ck(b,key):
 if not b: raise ArithmeticError(key)
 C[key]+=1
def close(a,b,t=2e-8): return np.allclose(a,b,rtol=t,atol=t)
for N,q in [(3,3),(5,5),(9,3),(15,5),(21,3)]:
 g=np.exp(-np.pi*(np.minimum(np.arange(N),N-np.arange(N))**2)/N); g/=np.linalg.norm(g); ii=np.arange(N)
 G=np.array([np.roll(g,a)*np.exp(2j*np.pi*b*ii/N) for a,b in itertools.product(range(N),repeat=2)])
 E=np.einsum('ai,aj->aij',G,G.conj())/N
 ck(close(E.sum(axis=0),np.eye(N)), 'same_frame_resolution'); ck(close((E@E).sum(axis=0),np.eye(N)/N), 'same_frame_squares')
 ck(close(np.sum(np.trace(E,axis1=1,axis2=2)**2),1), 'static_real_scalar_variance')
 H=np.linalg.qr(R.normal(size=(N,N))+1j*R.normal(size=(N,N)))[0]; d=np.exp(2j*np.pi*(ii%q)/q); V=(H*d)@H.conj().T
 P=[H[:,ii%q==k]@H[:,ii%q==k].conj().T for k in range(q)]
 PE=sum(U@E@U for U in P); pin_m2=np.einsum('aij,aji->',PE,PE).real
 ck(pin_m2>=1/q-1e-12,'pinch_variance_floor'); ck(close(pin_m2,np.sum([np.sum(np.einsum('ai,ij,aj->a',G.conj(),U,G).real**2) for U in P])/N**2),'pinch_all_effects')
 cov2=abs(np.einsum('aij,bji->ab',E,E))**2; ck(np.sum(cov2)<=1/N+1e-12,'crossed_wick') # rank-one positive E,
 for j in range(1,q):
  W=np.linalg.matrix_power(V,j); ck(close(np.trace(W),0),'nonconstant_cluster_trace')
  for x,y in R.integers(0,N**2,size=(8,2)):
   v,w=G[x],G[y]; z=0j
   for k in range(4):
    zz=v+(1j**k)*w; z+=(1j**(-k))*np.vdot(zz,W@zz)/4
   ck(close(z,np.vdot(v,W@w)), 'complex_polarization')
 for draw in range(4):
  X=np.einsum('a,aij->ij',R.normal(size=N*N),E); eig=np.abs(np.linalg.eigvalsh(X)); Z=sum(U@X@U for U in P); XX=X@X
  AJ=[V,1j*X@V,-XX@V,-1j*(XX@X)@V]; W=[np.eye(N,dtype=complex),*[np.zeros((N,N),complex) for _ in range(3)]]
  for m in range(1,2*q+4):
   W=[W[0]@AJ[0],W[1]@AJ[0]+W[0]@AJ[1],W[2]@AJ[0]+2*W[1]@AJ[1]+W[0]@AJ[2],W[3]@AJ[0]+3*W[2]@AJ[1]+3*W[1]@AJ[2]+W[0]@AJ[3]]
   F,D,B,A=map(np.trace,W); g2=2*(B*np.conj(F)).real+2*abs(D)**2; g3=2*(A*np.conj(F)+3*B*np.conj(D)).real
   ck(abs(g3)<=8*N*m**3*np.sum(eig**3)+1e-7,'real_path_cubic_bound')
   if m%q==0:
    ck(close(W[1],1j*m*Z),'derivative_pinched_on_resonance'); ck(close(g2,2*m*m*((np.trace(X).real)**2-N*np.trace(Z@Z).real)),'resonant_g_second'); ck(g2<1e-7,'resonant_pointwise_sign')
   else:
    k=abs(np.trace(X@W[0]))**2; ck(close(g2,2*m*m*k),'nonresonant_g_second'); ck(g2>-1e-7,'nonresonant_pointwise_sign')
for n in range(3,350):
 N=41**n; q=1
 while 41*q<=n:q*=41
 ck(N%q==0 and q<=n<41*q,'tower_exact'); a=(11*N+8*q-1)//(8*q); b=(13*N)//(8*q)
 ck((b-a+1)*8*q>=N,'resonant_canonical_count'); ck((N-q)*2>=N,'resonant_gap');
 for c in [a*q,b*q]:
  w=16*max(0,1-4*abs(Fraction(c,N)-Fraction(3,2)))**2; ck(w>=4,'literal_tent_lower_bound')
print(json.dumps({'scope':'finite algebra and arithmetic only, distinct code','counts':dict(sorted(C.items()))},sort_keys=True,indent=2))
