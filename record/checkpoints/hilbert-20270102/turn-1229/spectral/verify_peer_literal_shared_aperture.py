"""Referee controls for rank-one q-clock rays, determinant-compatible grid and thin two-grid correction."""
import itertools as I, math,json
import numpy as np
from fractions import Fraction as F
rng=np.random.default_rng(6259)
def w(t):return np.maximum(0,4-16*abs(t-1.5))**2
def qclock(q,center):
 a=np.exp(1j*center);return a*np.concatenate([np.eye(q)[1:],np.eye(q)[:1]],axis=0)
pairs=reserve=paths=grid=0
for n in (71,83,151,257):
 m=np.arange(math.ceil(1.25*n),math.floor(1.75*n)+1);weight=w(m/n)
 for q in (2,3,5,7):
  for ell in (1,2,3):
   K=2*q*ell
   loc=2*np.pi*np.arange(K//2)/(K//2)
   points=np.r_[loc+np.pi/(3*n),loc-np.pi/(3*n)]
   v=np.exp(1j*np.outer(m,points)).sum(axis=1)/K
   sparse=np.where(m%(K//2)==0, np.cos(np.pi*m/(3*n)),0.)
   assert max(abs(v-sparse))<2e-12
   assert max(abs(v))<=math.sin(math.pi/12)+2e-12;pairs+=1
   centers=np.r_[np.arange(ell)*2*np.pi/(K//2)+np.pi/(3*n),np.arange(ell)*2*np.pi/(K//2)-np.pi/(3*n)]
   zeta=rng.uniform(-1e-8,1e-8,len(centers));zeta-=zeta.mean();beta=(q*centers.sum()-zeta.sum())/K
   fixed=rng.uniform(0,2*np.pi,n-K);fixedp=np.exp(1j*np.outer(m,fixed)).sum(axis=1)
   scores=[]
   for a in range(K):
    bb=beta+2*np.pi*a/K
    moving=np.array([q*np.exp(1j*j*bb)*np.exp(1j*j/q*zeta).sum() if j%q==0 else 0 for j in m])
    scores.append(sum(weight*(m%K!=0)*np.real(fixedp*moving.conjugate())))
   assert abs(sum(scores))<2e-6 and max(scores)>=-1e-9;grid+=1
   phase=q*(beta-centers)+zeta;phase[-1]-=phase.sum()
   for t in (0.,.21,.67,1.):
    det=1+0j;first=np.zeros(q-1,complex)
    for c,th in zip(centers,phase):
     M=qclock(q,c);A=M.copy();A[0]*=np.exp(1j*t*th);det*=np.linalg.det(A)/np.linalg.det(M)
     z=np.linalg.eigvals(A);first+=np.sum(z[:,None]**np.arange(1,q),axis=0)
     assert np.linalg.norm(np.linalg.matrix_power(A,q)-np.eye(q)*np.exp(1j*(q*c+t*th)))<1e-12
    assert abs(det-1)<1e-12 and max(abs(first))<1e-11;paths+=1
for R in (101,205,507):
 h=np.arange(1,9); base=2*np.pi*np.arange(R)/R
 for k in range(25):
  goal=rng.normal(size=len(h))+1j*rng.normal(size=len(h));goal*=.002
  y=goal.copy()
  for step in range(20):
   d=2*np.real(np.exp(-1j*np.outer(base,h))@(y/(1j*h*R)))
   actual=np.exp(1j*np.outer(h,base+d)).sum(axis=1)
   if max(abs(actual-goal))<1e-11:break
   y+=goal-actual
  assert abs(d.sum())<1e-14 and max(abs(actual-goal))<1e-11
  assert min(np.diff(base+d))>4/R;reserve+=1
print(json.dumps(dict(genuine_paired_frequency_cancel_cases=pairs,
 exact_q_clock_rank_one_shared_ray_path_replays=paths,zero_mean_discrete_endpoint_cross_terms=grid,
 nonlinear_reserve_exact_prefix_solves=reserve),indent=2))
