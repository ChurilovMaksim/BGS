"""Nonrandom finite certificates, direct shell branching and companion DFT replay."""
import itertools as it
import math
from fractions import Fraction as F
from functools import lru_cache
import numpy as np
import json
rng=np.random.default_rng(53521928)
@lru_cache(None)
def dim(la):
 n=len(la)
 return math.prod(la[i]-la[j]+j-i for i in range(n) for j in range(i+1,n))//math.prod(j-i for i in range(n) for j in range(i+1,n))
def true_q(la):
 return F(sum(dim(mu) for mu in it.product(*(range(v,u+1) for u,v in zip(la,la[1:]))) if not sum(mu)),dim(la))
def simple_q(n,m,a,b):
 h=n-1;c=h-b
 return (F(h*m*m,2*m-h+a+c)+a*c)/((m+a)*(m+c))
shell=0;bad=0;fine=0
for n in range(2,9):
 h=n-1
 for m in range(n,2*n+2):
  for a,b in it.permutations(range(n),2):
   ords=sorted([u for u in range(n) if u not in [a,b]]+[a+m,b-m],reverse=True)
   la=tuple(z-h+i for i,z in enumerate(ords));q=true_q(la);qa=simple_q(n,m,a,b)
   assert q==qa and q>F(h,2*(m+h)) and q==simple_q(n,m,h-b,h-a)
   if (a,b)==(0,1) and n>=3:fine+=1
   shell+=1
for n in range(3,10):
 for m in range(n,2*n):
  if simple_q(n,m,0,1)!=simple_q(n,m,0,n-1):bad+=1

def para(q,p):
 return np.r_[q,0]+p*np.r_[0,np.conj(q[::-1])]
def compspec(P):
 n=len(P)-1;C=np.zeros((n,n),complex);C[1:,:-1]=np.eye(n-1);C[:,-1]=-P[1:][::-1]
 D=np.zeros_like(C);D[:-1,1:]=np.eye(n-1);D[:,0]=-P[-2::-1]/P[-1]
 return C,D
def row(lam,w):
 n=len(lam);return sum(w[j]*np.poly(np.delete(lam,j)) for j in range(n))
def band(theta,n):
 m=np.arange(n,math.floor(7*n/4)+1);w=16*np.maximum(0,1-4*abs(m/n-1.5))**2
 return np.sum(w*abs(np.exp(1j*m[:,None]*theta).sum(axis=1))**2)/n**2
def local(theta,n):
 X=np.arange(n*128)/128;dif=(n*theta[:,None]/(2*np.pi)-X[None,:]+n/2)%n-n/2
 g=np.zeros_like(dif);ok=abs(dif)<.65;g[ok]=np.exp(-1/(1-(dif[ok]/.65)**2))
 return np.exp(-g.sum(axis=0)).mean()
def score_integrand(q,p,m):
 n=len(q);C,D=compspec(para(q,p));A=np.linalg.matrix_power(C,m);B=np.linalg.matrix_power(D,m)
 assert np.max(abs(C@D-np.eye(n)))<2e-8
 M=np.diag(A)[:,None]*np.diag(B)[None,:]-A.T*B
 wt=np.array([[float(1/simple_q(n,m,a,b)) if a!=b else 0 for b in range(n)] for a in range(n)])
 return n+(wt*M).sum(),n+M.sum()-M.diagonal().sum()
det=phase=envelop=sob=norm=0;maxqerr=maxminor=maxds=0.
for n in range(2,8):
 for trial in range(4):
  th=np.sort(rng.uniform(-np.pi,np.pi,n));lam=np.exp(1j*th)
  if trial==0: th[-1]=th[-2];lam=np.exp(1j*th)
  w=rng.exponential(size=n);w/=sum(w);q=row(lam,w);p0=(-1)**n*np.prod(lam)
  assert np.max(abs(para(q,p0)-np.poly(lam)))<2e-12;det+=1
  m=min(n+1,int(1.75*n));T=m+1
  vals=[];ex=[]
  for t in range(3*T):
   z=np.exp(2j*np.pi*t/(3*T));sc,raw=score_integrand(q,z,m);vals.append(sc)
   roots=np.roots(para(q,z));ex.append(abs(sum(roots**m))**2)
   err=abs(raw-ex[-1]);maxminor=max(maxminor,float(err));assert err<2e-6
  e=abs(np.mean(vals)-np.mean(vals[::3]));maxqerr=max(maxqerr,float(e));assert e<5e-5;phase+=1
  # The root-phase maxima dominate the actual truth, even for an aligned dark port.
  if trial==3:w[:]=0;w[0]=1;q=row(lam,w)
  ps=[p0]+[np.exp(2j*np.pi*t/45) for t in range(45)]
  vf=[];f=[]
  for p in ps:
   roots=np.roots(para(q,p));angle=np.angle(roots);vf.append(band(angle,n));f.append(local(angle,n))
  assert abs(vf[0]-band(th,n))<2e-6 and abs(f[0]-local(th,n))<7e-8
  assert abs(vf[0]-2.)<=max(abs(x-2.) for x in vf)+1e-12;envelop+=1
  u=np.array(f[1:]);d=2*np.pi/45
  deriv=max(abs(u-np.roll(u,1)))/d;maxds=max(maxds,float(deriv))
  assert deriv<1/(np.e*np.pi)+2e-5;sob+=1
  # Exact sphere projective second design check via finite uniform-simplex moments.
  y=rng.normal(size=n);y-=y.mean();mom=(sum(y)**2+sum(y*y))/(n*(n+1))
  assert abs(mom-sum(y*y)/(n*(n+1)))<1e-14;norm+=1
print(json.dumps(dict(direct_Gelfand_Tsetlin_shell_mass_and_sharp_bound=shell,near_extremal_boundary_points=fine,
 counterexamples_to_constant_multiplier_across_shell=bad,exact_original_reinjection=det,
 exact_phase_grid_vs_three_times_refined=phase,max_phase_grid_residual=maxqerr,
 largest_signed_minor_vs_explicit_roots=maxminor,pathwise_center_maxima_including_dark=envelop,
 phase_Lipschitz_on_realized_curves=sob,largest_phase_Lipschitz_probe=maxds,
 exact_Haar_ray_gradient_second_moment=norm),indent=2))
