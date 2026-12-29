#!/usr/bin/env python3
"""Finite rational shifted-arc and complex operator compression controls.
Not a computation of the true asymptotic or proof of inverse Weyl.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json,sys
from fractions import Fraction as F
from itertools import product
import numpy as np
C={}
def ck(t,k):
 if not t:raise AssertionError(k)
 C[k]=C.get(k,0)+1
def dst(x):u=x%1;return min(u,1-u)
for A in range(-5,6):
 if A==0:continue
 for q,Q,B,c in product(range(1,5),range(1,5),(21,31),(F(0),F(2,7),F(-11,13))):
  e=F(Q,B**2);n=abs(q*A);rad=e/n
  centers=[(F(j,q)-c)/A%1 for j in range(q*abs(A))]
  ck(n*2*rad==2*e,'shifted_major_arc_length')
  for x in range(37):
   t=F(x,37);ck((dst(q*(A*t+c))<=e)==any(dst(t-j)<=rad for j in centers),'shifted_arc_exact_membership')
for b in (F(0),F(1,3),F(9,10),F(99,100)):
 for CD in range(1,33):
  k=(1-b)/(8*(CD+1));ck(-1+b+(2*CD+F(1,4))*k<=-2*k,'rate_leading');ck(-1+2*CD*k<=-2*k,'rate_length')
rng=np.random.default_rng(74471)
for n in (3,5,9,13):
 for r in (1,2,min(3,n)):
  for _ in range(12):
   a=rng.standard_normal((n,r))+1j*rng.standard_normal((n,r));J=np.linalg.qr(a)[0]; d=rng.standard_normal(n)+1j*rng.standard_normal(n);D=np.diag(d);K=J.conj().T@D@J;bound=np.linalg.norm(D@J,'fro')**2
   ck(np.linalg.norm(K,'fro')**2<=bound+1e-10,'complex_HS_compression'); ck(abs(np.trace(K))**2<=r*np.linalg.norm(K,'fro')**2+1e-10,'complex_trace_Cauchy')
for N,nb in product((7,13,24),(2,3,5)):
 for _ in range(10):
  K=[]
  for j in range(nb):
   u=np.linalg.qr(rng.standard_normal((N,N))+1j*rng.standard_normal((N,N)))[0];v=np.linalg.qr(rng.standard_normal((N,N))+1j*rng.standard_normal((N,N)))[0];s=np.geomspace(.9,1e-4,N);K.append(u@np.diag(s)@v.conj().T)
  G=sum(x.conj().T@x+x@x.conj().T for x in K);eig,Q=np.linalg.eigh(G);cut=1.5;E=Q[:,eig<=cut];Pi=E@E.conj().T;codim=N-E.shape[1];ck(codim*cut<=np.trace(G).real+1e-9,'common_cutoff_rank')
  for _ in range(3):
   z=rng.standard_normal(nb)+1j*rng.standard_normal(nb);X=sum(a*b for a,b in zip(z,K));rhs=np.sqrt(cut)*np.linalg.norm(z)
   ck(np.linalg.norm(X@Pi,2)<=rhs+1e-9,'simultaneous_right_bound');ck(np.linalg.norm(Pi@X,2)<=rhs+1e-9,'simultaneous_left_bound')
# A one-sided spectral cutoff cannot certify both sides; rotate a rank-one map.
K=np.array([[0,1],[0,0]],complex);right=np.diag([1,0]);ck(np.linalg.norm(K@right)==0 and np.linalg.norm(right@K)==1,'one_sided_negative')
# Exact constant invariant of a doubly stochastic matrix is not controlled by normalized HS decay.
for N in (3,7,19,51):
 P=np.ones((N,N))/N;ck(abs(np.linalg.norm(P,2)-1)<1e-10 and abs(np.linalg.norm(P,'fro')**2-1)<1e-10,'constant_mode_negative')
# Exact Gram domination for arbitrary complex weights in the unit disk.
# a_t = rational convex mixture of comb indicators, hence positive definite/nonnegative.
for _ in range(120):
 n=8;times=[int(x) for x in rng.integers(-80,81,n)];weights=[(F(int(a),5),F(int(b),5)) for a,b in rng.integers(-3,4,(n,2))]
 assert all(a*a+b*b<=1 for a,b in weights)
 def coef(d):return sum(F(1,3) for p in (3,5,7) if d%p==0)
 signed=sum((a*c+b*d)*coef(times[i]-times[j]) for i,(a,b) in enumerate(weights) for j,(c,d) in enumerate(weights));unweighted=sum(coef(x-y) for x in times for y in times)
 ck(0<=signed<=unweighted,'arbitrary_weight_positive_Gram_dominance')
# Every Fourier ray of a standard cyclic shift can be individually fixed by
# a demodulating weight; one high-dimensional input cut cannot remove all rays.
for N in (5,11,23):
 U=np.roll(np.eye(N),1,axis=0);v=np.fft.fft(np.eye(N),axis=0)/np.sqrt(N);times=[d*d for d in range(1,9)];E=np.linalg.qr(rng.standard_normal((N,N//2))+1j*rng.standard_normal((N,N//2)))[0];Pi=E@E.conj().T
 for j in range(N):
  # Verify defining eigenphase first, then exact demodulation with its inverse.
  lam=np.vdot(v[:,j],U@v[:,j]);K=sum(lam**(-t)*np.linalg.matrix_power(U,t) for t in times)/len(times)
  ck(np.linalg.norm(K@v[:,j]-v[:,j])<1e-8,'cyclic_shift_all_targets');ck(np.linalg.norm(K@Pi,2)+1e-8>=np.linalg.norm(Pi@v[:,j]),'common_subspace_necessity')
 ck(abs(sum(np.linalg.norm(Pi@v[:,j])**2 for j in range(N))-E.shape[1])<1e-8,'Bessel_codimension_exact')
# Noncommuting contraction controls on a spectator; exact unitary cyclic shift.
for N,R in product((3,5,9),(2,3)):
 U=np.roll(np.eye(N),1,axis=0);times=[d*d for d in range(1,10)];B=len(times);bound=sum((x-y)%N==0 for x in times for y in times)/B**2
 for j in range(10):
  W=[]
  for d in times:
   w=rng.standard_normal((R,R))+1j*rng.standard_normal((R,R));w/=max(1,np.linalg.norm(w,2));W.append(w)
  K=sum(np.kron(np.linalg.matrix_power(U,t),w) for t,w in zip(times,W))/B
  for G in (K.conj().T@K,K@K.conj().T):
   tr=np.einsum('iaib->ab',G.reshape(N,R,N,R))/N
   ck(np.linalg.eigvalsh(tr).max()<=bound+1e-9,'noncommutative_partial_trace_bound')
 # Simultaneously lock all system Fourier modes via a single auxiliary diagonal control.
 fs=np.fft.fft(np.eye(N),axis=0)/np.sqrt(N);lams=[np.vdot(fs[:,j],U@fs[:,j]) for j in range(N)]
 K=sum(np.kron(np.linalg.matrix_power(U,t),np.diag([a**(-t) for a in lams])) for t in times)/B
 for j in range(N):
  v=np.kron(fs[:,j],np.eye(N)[:,j]);ck(np.linalg.norm(K@v-v)<1e-8,'spectator_tensor_factor_negative')
if '--negative-control' in sys.argv:ck(False,'deliberate_wrong_cutoff')
print(json.dumps({'status':'PASS','scope':'finite exact shifted arcs, numerical complex operator tests; no asymptotic claim','counts':C},sort_keys=True))
