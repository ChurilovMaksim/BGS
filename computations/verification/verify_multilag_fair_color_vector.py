#!/usr/bin/env python3
"""Finite endpoint and whole-vector counter-controls for q-position fair color coupling.
The true native/sine pair input, not a random sample, supplies the limiting numerical budgets.
"""
from fractions import Fraction as Q
from itertools import combinations
import numpy as np,random,json,math

def need(ok,msg):
 if not ok:raise ArithmeticError(msg)

def exact():
 p=41;H=Q(p**5,5);R=1024;pi=Q(314159,100000);b=Q(553,10**5);tv=Q(213,10**4);controls=0
 need(tv*tv>32*R/(pi*(H-4*R)),'exact paired-window constant');xs=[]
 for q,d,ss,vv,native,ref,gap in [(8,Q(418,10**6),Q(481,35),Q(791,10000),Q(99665,10**5),Q(1754,10**4),Q(82,100)),(4,Q(8634,10**5),Q(13,3),Q(444,10**4),Q(65464,10**5),Q(2137,10**4),Q(43,100)),(3,Q(181591,10**6),Q(5,2),Q(337,10**4),Q(4552,10**4),Q(317,1000),Q(138,1000))]:
  S=sum(Q(q-j,j) for j in range(1,q));need(S==ss and vv**2>tv**2*S,'complete q-block decoupling');fa=1-q*d;fr=Q(1,2**(q-1))+2*q*b+vv;need(fa>=native and fr<ref and fa-fr>gap,'pair-specific bounds');xs.append((q,str(fa),str(fr)))
  for idx in (tuple(range(q)),tuple(x*x for x in range(q)),tuple(3**x for x in range(q))):
   actual=sum(1/(H*(j-i)-4*R) for i,j in combinations(idx,2));need(actual<=S/(H-4*R),'all irregular distinct integer multiples');controls+=1
 return xs,controls

def finite():
 rng=np.random.default_rng(4133193);natives=sine=0;worst=0
 for q in (2,3,4,6,8):
  for tr in range(10):
   # A genuine circular fair mask with a repeated-period reference bit. Flips are
   # balanced but allowed to be completely dependent across all common-origin positions.
   m=8;N=8*31;B=np.tile(np.r_[np.zeros(m//2,dtype=int),np.ones(m//2,dtype=int)],N//m);A=B.copy();k=rng.integers(1,9);A[rng.choice(np.flatnonzero(B==0),k,replace=False)]=1;A[rng.choice(np.flatnonzero(B==1),k,replace=False)]=0
   offsets=np.r_[0,np.cumsum(rng.integers(1,9,q-1))]*m;V=np.column_stack([np.roll(A,-i) for i in offsets]);ids=V@2**np.arange(q);prob=np.bincount(ids,minlength=2**q)/N;rep=np.zeros(2**q);rep[0]=rep[-1]=.5;tv=.5*abs(prob-rep).sum();d=np.mean(A!=B)
   need(tv<=q*d+1e-14 and prob[0]+prob[-1]>=1-q*d-1e-14,'common origin actual finite fair vector and all joint patterns');natives+=1
   # Exact finite DPP Janossy probabilities for positive sine-kernel point samples
   # and independent one-location marginals; a nontrivial whole-vector assay.
   loc=np.r_[0,np.cumsum(rng.uniform(1.7,4.9,q-1))];K=.5*np.sinc(loc[:,None]-loc[None,:]);ev=np.linalg.eigvalsh(K);need(min(ev)>0 and max(ev)<1,'finite sine restriction is contraction');L=K@np.linalg.inv(np.eye(q)-K);z=np.linalg.det(np.eye(q)-K);D=np.diag(np.diag(K));prs=[]
   for i in range(2**q):
    inds=[j for j in range(q) if i>>j&1];prs.append(z*(np.linalg.det(L[np.ix_(inds,inds)]) if inds else 1))
   a=np.array(prs);need(abs(a.sum()-1)<2e-13,'true joint normalization');dist=.5*abs(a-2.**(-q)).sum();nu=np.linalg.norm(K-D,ord='nuc');allerr=abs(a[0]+a[-1]-2.**(1-q));need(allerr<=dist+2e-13 and dist<=2*math.sqrt(nu)+2e-13,'actual DPP whole-vector vs iid, no product-of-dependent-windows');worst=max(worst,float(dist));sine+=1
 return natives,sine,worst
if __name__=='__main__':
 x,y=exact();a,b,w=finite();print(json.dumps(dict(directed_q_native_lower_sine_upper=x,irregular_offset_sets=y,common_origin_finite_joint_masks=a,regularized_finite_sine_DPP_full_laws=b,max_actual_finite_total_variation=w),sort_keys=True))
