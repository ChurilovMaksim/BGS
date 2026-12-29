#!/usr/bin/env python3
"""Independent exact combinatorics/algebra and noncommuting numerical stress tests."""
if not __debug__:raise RuntimeError('optimized Python prohibited')
from fractions import Fraction as Q
import numpy as np
import json
from random import Random
from itertools import product

def need(c,s):
 if not c:raise AssertionError(s)
rng=np.random.default_rng(433585);rr=Random(433585)
def op(A):return np.linalg.norm(A,2)

def ancilla():
 c=0
 for d,p in product((2,3,5),(2,4,8)):
  dr=rng.normal(size=(p,d));dr-=np.mean(dr,axis=0);dr/=8*p*(1+np.max(abs(dr)))
  ar=rng.normal(size=(p,d,d))+1j*rng.normal(size=(p,d,d));ar=ar+ar.conj().transpose(0,2,1);ar-=np.mean(ar,axis=0);ar[:,np.arange(d),np.arange(d)]=0;ar/=8*p*(1+max(map(op,ar)))
  Ms=[np.diag(np.ones(d)/p+dr[b])+ar[b] for b in range(p)];bd=max(np.sum(abs(dr),axis=0))+sum(map(op,ar)); need(all(np.linalg.eigvalsh(A)[0]>0 for A in Ms),'not a POVM')
  for ref in (1,2,3,6,9):
   for rk in (1,4,8):
    z=rng.normal(size=(d*ref,rk))+1j*rng.normal(size=(d*ref,rk));rho=z@z.conj().T;rho/=rho.trace();rho=rho.reshape(d,ref,d,ref);R=np.einsum('irij->rj',rho)
    Qs=[np.einsum('ij,jris->rs',A,rho) for A in Ms];need(np.max(abs(sum(Qs)-R))<1e-12 and min(np.linalg.eigvalsh(x)[0] for x in Qs)>-1e-12,'output positivity/trace');need(sum(sum(abs(np.linalg.eigvalsh(T-R/p))) for T in Qs)<=bd+1e-12,'dimension-free trace norm');c+=1
 # uniform classical marginal yet not uncorrelated with a Bell spectator.
 ms=[np.array([[.5, .5],[.5,.5]]),np.array([[.5,-.5],[-.5,.5]])];bell=np.eye(2).reshape(4)/np.sqrt(2);z=np.outer(bell,bell).reshape(2,2,2,2);ys=[np.einsum('ij,jris->rs',A,z) for A in ms];need(max(abs(y.trace()-.5) for y in ys)<1e-12 and sum(np.sum(abs(np.linalg.eigvalsh(y-np.eye(2)/4))) for y in ys)>.99,'false scalar-only privacy control');return c

def arc():
 n=0
 for P in [2,3,5,8,11,16,19]:
  for s in [1,2,3,5]:
   if s>2*P:continue
   for rep in range(12):
    edge=sorted(rr.sample(range(3*P),s));es=[Q(v,3*P) for v in edge];flag={j for j in range(P) for e in es if Q(j,P)<=e<=Q(j+1,P) or (e==0 and j==P-1)}
    need(len(flag)<=2*s,'two flagged cells per boundary')
    def cat(x):return sum(x>=e for e in es)%s
    for a in range(6*P):
     x=Q(a,6*P);j=int(P*x)
     if j not in flag:need(cat(x)==cat(Q(2*j+1,2*P)),'unflagged redirected outcome inconsistent')
    n+=1
 return n

def fp():
 cases=direct=wrong=0;worst=0
 for H,l in product((1,2,3,4),(2,3,4)):
  m=6*H+5;n=m*l; V=np.roll(np.eye(n,dtype='complex128'),l,axis=0); J0=np.eye(n,l,dtype='complex128');J=J0.copy()
  for j in [1,2,m-2]:J[j*l:(j+1)*l]+=(rng.normal(size=(l,l))+1j*rng.normal(size=(l,l)))/(1200*l)
  def Vr(X,t):return np.roll(X,l*t,axis=0)
  ds=range(-H,H+1);cs=range(-3*H,3*H+1);C={h:J.conj().T@Vr(J,h) for h in cs}; kt=lambda h:np.eye(l) if h==0 else np.zeros((l,l));g=sum(op(C[h]-kt(h)) for h in cs);need(g<.05,'sample perturbation outside contraction range')
  Y={u:np.zeros((l,l),complex) for u in ds}
  for it in range(15):
   X=sum(Vr(J,-u)@Y[u]/2 for u in ds);W=J+X
   F={h: W.conj().T@Vr(W,h)-kt(h) for h in ds}
   for h in ds:
    lin=sum((C[h-u]@Y[u]+Y[u]@C[h-u])/2 for u in ds);qd=sum(Y[u].conj().T@C[h+u-v]@Y[v]/4 for u,v in product(ds,repeat=2));need(op(F[h]-(C[h]-kt(h)+lin+qd))<4e-15,'noncommutative moment expansion');direct+=1
    if it==1 and h==H:
     bad=sum((C[h-u]@Y[u]+Y[u]@C[h+u])/2 for u in ds)
     if op(bad-lin)>1e-9:wrong+=1
   Y={u:Y[u]-F[u] for u in ds}
  E=sum(op(F[h]) for h in ds);need(E<5e-14,'exact code iteration did not converge');TJ=np.concatenate([Vr(J,t) for t in range(H+1)],axis=1);TW=np.concatenate([Vr(W,t) for t in range(H+1)],axis=1);need(op(TW.conj().T@TW-np.eye((H+1)*l))<5e-14,'whole register not isometric');r=op(TW-TJ)/g;worst=max(worst,r);need(r<1.1,'whole register perturbation large');cases+=1
 return cases,direct,wrong,round(worst,6)
def dims():
 N=0;reg=0
 for r,j in product(range(1,63),range(1,75)):
  groups=[rr.randint(1,23*r) for _ in range(j)];kept=sum((g//r)*r for g in groups);need(sum(groups)-kept<=j*(r-1),'floor waste');N+=1
 for q in range(12,75):
  # exponent P^3 eps^-2/L^3= L^-13/q; H^2/P= L^-5/q.
  need(3*(q-5)+2-3*q==-13 and (q-10)-(q-5)==-5,'paving exponent');reg+=1
 return N,reg
c=ancilla();a=arc();f=fp();g=dims();need(f[2]>0,'wrong-adjoint harmonic survived all adversaries');print(json.dumps(dict(status='PASS',entangled_states=c,flagged_arc_partitions=a,noncommuting_time_packets=f[0],moment_expansions=f[1],wrong_index_detected=f[2],max_whole_register_error_over_gamma=f[3],discard_floor_counts=g[0],schedules=g[1],scope='exact arithmetic and numerical spectral tests, not a proof of multi-paving or native BGS'),sort_keys=True))
