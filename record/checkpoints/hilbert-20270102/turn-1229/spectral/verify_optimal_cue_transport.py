"""Finite controls for CUE enlarged-bin occupancy and the common lower witness."""
import math,itertools, json
from fractions import Fraction as F
import numpy as np
from scipy.special import comb
r=np.random.default_rng(20270102)
def w(t):return np.maximum(0,4-16*abs(t-1.5))**2
def mixture(K):
 p=np.array([1.])
 for x in np.clip(np.linalg.eigvalsh(K),0,1):p=np.convolve(p,[1-x,x])
 return p
def normchange(n,pts,tar):
 m=np.arange(math.ceil(1.25*n),math.floor(1.75*n)+1)
 return np.sqrt(w(m/n))*(np.exp(2j*np.pi*np.outer(m,tar)/n)-np.exp(2j*np.pi*np.outer(m,pts)/n)).sum(axis=1)/n
dpp=0;poisson=0;pair=0;MG=0;floaterr=0.
for n in (13,24,51,100):
 vals=np.arange(n);delta=vals[:,None]-vals[None,:]
 for ell in (.2,.7,1.,2.,3.2,5.):
  # Exact feature kernel integral with removable zero and no quadrature.
  K=ell/n*np.sinc(ell*delta/n)*np.exp(1j*np.pi*ell*delta/n)
  e=np.linalg.eigvalsh(K); assert abs(sum(e)-ell)<1e-11
  p=mixture(K); assert abs(sum(p)-1)<1e-11
  for d in (1,2,4,8,12):
   # True eigen-tail ≤ L² Taylor error; factor from centered real frequencies.
   mu=max(0,sum(e[:-d]));q=ell*(math.pi*ell)**(2*d)/math.factorial(d)**2
   assert mu<=q+1e-11; dpp+=1
  for k in range(2,min(n,14)+1):
   d=k//2;mu=sum(np.maximum(e[:-d],0));hh=k-d
   z=(math.e*mu/hh)**hh
   assert sum(p[k:])<=z+2e-13;poisson+=1
# Exact overlap-negative-association on small circular Fourier projection grids.
for L in (9,12,16,19):
 for n in (2,3,4):
  z=np.exp(2j*np.pi*np.arange(L)/L); A=list(itertools.combinations(range(L),n))
  probs=np.array([math.prod(abs(z[i]-z[j])**2 for i,j in itertools.combinations(a,2))/L**n for a in A])
  for k in (1,2):
   x=np.array([sum(j in (0,1,2) for j in a)>=k for a in A]);y=np.array([sum(j in (5,6,7) for j in a)>=k for a in A])
   assert probs@(x*y)<=(probs@x)*(probs@y)+1e-11;pair+=1
# Test existence and adaptive choice of the same low-cost Y with two authentic observables.
for n in (120,240,480):
 for k in (3,5,8,12):
  for M in (2,4,6,8):
   vectors=[];P=[];Q=[]
   for j in range(M):
    pts=4*j+r.uniform(0,.01,k);tar=4*j+1/3+r.uniform(-.001,.001,k)
    vectors.append(normchange(n,pts,tar));P.append(pts);Q.append(tar)
   fixed=sum(vectors[:M//2]);rest=vectors[M//2:];vs=sum(float(np.linalg.norm(v)**2) for v in rest)
   figs=[];hits=[]
   for z in itertools.product((0,1),repeat=len(rest)):
    v=fixed+sum((x*a for x,a in zip(z,rest)),0)
    figs.append(float(np.linalg.norm(v)**2));sel=list(range(M//2))+[M//2+j for j,c in enumerate(z) if c]
    # At offsets [.05,.25] as right boundaries of a length-one observation window,
    # only labels in this active macrocell contribute to the difference.
    for j in sel:
     t=4*j+.17
     losses=sum(sum((p>=t-1)&(p<t)) for ix,p in enumerate(P) if ix in sel)
     gains=sum(sum((p>=t-1)&(p<t)) for ix,p in enumerate(Q) if ix in sel)
     assert losses-gains==k
    cost=sum(sum(abs(a-b)) for j,(a,b) in enumerate(zip(P,Q)) if j in sel)/n
    assert cost<=M*k/n
    hits.append(.2*len(sel)*k*k/n)
   mean=float(np.mean(figs))
   true=float(np.linalg.norm(fixed+sum(rest)/2)**2+.25*vs)
   floaterr=max(floaterr,abs(mean-true));assert abs(mean-true)<1e-10
   ix=np.argmax(figs);assert figs[ix]>=.249*vs and hits[ix]>=.09*M*k*k/n;MG+=1
print(json.dumps(dict(genuine_restricted_projection_eigenvalue_tail_checks=dpp,
 poisson_binomial_tail_Chernoff_checks=poisson,disjoint_count_NA_checks=pair,
 simultaneous_true_Fourier_and_hard_count_selector_witnesses=MG,max_coin_variance_identity_error=floaterr),indent=2))
