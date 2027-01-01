#!/usr/bin/env python3
"""Finite independent common-Weyl pinching and varying-gauge product checks, no native asymptotic evaluation."""
if not __debug__: raise RuntimeError('unoptimized verification required')
import json, numpy as np
from fractions import Fraction as Q
from collections import Counter
rng=np.random.default_rng(6252630);c=Counter()
def ck(t,k):
 if not t: raise AssertionError(k)
 c[k]+=1
def unit(n):
 z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return np.linalg.qr(z)[0]
def hs(a):return float(np.linalg.norm(a))
def herm(a):return (a+a.conj().T)/2
# Actual same-sign finite Weyl character on ordinary N^4 operator space.
for n in (3,5):
 eye=np.eye(n);w=[];labels=[]
 for a in range(n):
  for b in range(n):w.append(np.roll(eye,a,axis=0)@np.diag(np.exp(2j*np.pi*b*np.arange(n)/n)));labels.append((a,b))
 sigma=lambda z,r:z[0]*r[1]-z[1]*r[0]
 totals=[((a+c)%n,(b+d)%n) for a,b in labels for c,d in labels]
 mask=np.array([[a==b for b in totals]for a in totals]);D=n**4
 for z,q in zip(labels,w):
  r=np.array([np.trace(v.conj().T@q@v@q.conj().T)/n for v in w]);ph=np.array([np.exp(2j*np.pi*sigma(z,r0)/n) for r0 in totals]);W=np.kron(r,r)
  ck(np.max(np.abs(W-ph))<1e-8 or np.max(np.abs(W-ph.conj()))<1e-8,'same_total_Weyl_character')
 # Full random operator tests with genuine adjoint⊗adjoint unitary representation.
 B=np.stack([q.reshape(-1)/np.sqrt(n) for q in w],axis=1)
 phases=np.array([[np.exp(2j*np.pi*sigma(z,r0)/n) for r0 in totals] for z in labels])
 for _ in range(3):
  Us=[]
  for j in range(3):
   g=unit(n);ad=B.conj().T@np.stack([(g@q@g.conj().T).reshape(-1)/np.sqrt(n) for q in w],axis=1);Us.append(np.kron(ad,ad))
  M=(np.eye(D)+sum(Us)/len(Us))/2;E=sum(np.eye(D)-herm(U) for U in Us)
  Epin=sum(ph[:,None]*E*ph.conj()[None,:] for ph in phases)/len(phases);P=M*mask
  ck(hs(Epin-E*mask)<1e-8,'exact_common_character_pinching')
  eig=np.linalg.eigvalsh(herm(Epin));ck(eig.min()>-1e-8,'positive_total_energy')
  for th in (.01,.2,1.):
   X=(1-th)*M+th*P;K=herm(np.eye(D)-X.conj().T@X-th*Epin/(2*len(Us)));ck(np.linalg.eigvalsh(K).min()>-1e-8,'operator_Jensen_contraction')
# Product-majorization bound with arbitrary fully mixing interposes, varying theta, and uniformly bounded top-s lists.
for D in (6,12,24):
 for _ in range(25):
  s=int(rng.integers(1,D));theta=rng.uniform(0,1,size=8);lam=.4;L=3;X=np.eye(D);bound=1.
  for t in theta:
   a=np.sqrt(1-t*lam/(2*L));bound*=a*a
   vals=np.r_[rng.uniform(a,1,size=s),rng.uniform(0,a,size=D-s)];rng.shuffle(vals)
   Z=(unit(D)*vals)@unit(D);X=Z@unit(D)@X
  ck(hs(X)**2<=s+(D-s)*bound+1e-9,'arbitrary_mixing_varying_theta_Frobenius')
  sv=np.linalg.svd(X,compute_uv=False);rhs=np.r_[np.ones(s),np.full(D-s,np.sqrt(bound))];ck(np.all(np.cumsum(np.log(np.maximum(sv,1e-300)))<=np.cumsum(np.log(rhs))+1e-9),'every_exterior_power')
# Exact rational exponent margins independent of floating asymptotic onset.
a=Q(551,1000);seq=[str(a)]
for j in range(8):
 b=Q(999999,1000000);nu=Q(6,10000);delta=Q(3,10000);s=(1+a)/2+nu
 ck(Q(1,10)+2*delta-a-2*nu<0 and 2*(1-b)*(1-a)-4*nu<0 and -2*a-4*nu<0,'all_bootstrap_tail_exponents')
 a=a/2+Q(51,1000);seq.append(str(a))
ck(a<Q(104,1000) and Q(78,100)+2*Q(104,1000)==Q(988,1000)<1,'strict_final_count')
print(json.dumps({'status':'PASS','checks':dict(c),'bootstrap_exact':seq},sort_keys=True,indent=2))
