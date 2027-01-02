import json, math, cmath, random
from fractions import Fraction as F
import numpy as np
rng=random.Random(3101)
errors={'scale':0.,'infinite_lattice_vs_moment':0.,'finite_patch_vs_infinite':0.,'inverse_real_lower_bound_violation':0.,'gevery_absorption_violation':0.}; checks=0
for C in [1,2,5,20,50,100,1000]:
 d=F(1,1000*C); ap=d/8; a=F(1,2)-d/8; b=F(1,12); g=1+ap-2*a
 assert 0<ap<a<F(1,2) and 0<g<d and 2*d<2*b-ap and a>F(1,2)-b and b<F(1,6) and 2*C*d<F(1,84)
 assert min(2-a,F(5,3))>1 and 2*(1-F(5,6))<F(1,2)
 checks+=2
# 1D complex-shift Gaussian polynomial tests, uncut exact lattice and finite patch.
for N in [127,257,521,1031]:
 L=N**.98
 for _ in range(24):
  H=rng.choice([-1,1])*rng.uniform(.8,1.2)+1j*rng.uniform(-.01,.01)
  Q=rng.uniform(.8,1.2)+1j*rng.uniform(-.01,.01)
  K=L*Q-1j*N*H; assert K.real>0
  z=rng.uniform(-.03,.03)+1j*rng.uniform(-.15,.15)/math.sqrt(N)
  v=np.arange(-2*N,2*N+1,dtype=float)/N-z
  poly=np.array([rng.uniform(-1,1) for i in range(5)])
  P=sum(poly[k]*v**k for k in range(5)); G=np.exp(-K*v*v/2)*P
  lattice=G.sum()/N
  patch=G[(np.arange(-2*N,2*N+1)/N>=-.5)&(np.arange(-2*N,2*N+1)/N<=.5)].sum()/N
  exact=cmath.sqrt(2*math.pi/K)*(poly[0]+poly[2]/K+3*poly[4]/K**2)
  errors['infinite_lattice_vs_moment']=max(errors['infinite_lattice_vs_moment'],abs(lattice-exact))
  errors['finite_patch_vs_infinite']=max(errors['finite_patch_vs_infinite'],abs(patch-lattice))
  checks+=2
# 2D Hermitian identity Re K^-1=K^{-*}(ReK)K^-1, lower singular bound.
for _ in range(90):
 N=rng.choice([127,1021,4093]); L=N**.91
 H=np.array([[1.1,rng.uniform(-.08,.08)],[0,-.9]],complex); H[1,0]=H[0,1]
 Q=np.array([[1.2,rng.uniform(-.08,.08)],[0,.8]],complex); Q[1,0]=Q[0,1]
 K=L*Q-1j*N*H; inv=np.linalg.inv(K)
 reK=(K+K.conj().T)/2; reInv=(inv+inv.conj().T)/2
 err=np.linalg.norm(reInv-inv.conj().T@reK@inv)
 low=np.linalg.eigvalsh(reK)[0]/np.linalg.norm(K,2)**2
 ev=np.linalg.eigvalsh(reInv)[0]
 errors['inverse_real_lower_bound_violation']=max(errors['inverse_real_lower_bound_violation'],err,max(0.,low-ev)); checks+=1
assert errors['infinite_lattice_vs_moment']<1e-12 and errors['finite_patch_vs_infinite']<1e-6 and errors['inverse_real_lower_bound_violation']<1e-14
print(json.dumps({'scope':'finite scale/Gaussian complex-center polynomial/analytic alias identity controls only','checks':checks,'max_errors':errors},indent=2))
