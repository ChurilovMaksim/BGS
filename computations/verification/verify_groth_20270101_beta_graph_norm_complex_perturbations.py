#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json, math
import numpy as np
from scipy.integrate import quad
from numpy.polynomial import Polynomial as Poly
rng=np.random.default_rng(20270101+902)
max_base=0.; min_real=1.;tail_scaled=0.;factorerr=0.;annulus_cases=base_cases=second_cases=0;moment_cases=0;moment_err=0.;e0=1e-4
for N in (9,21,81):
 for mode in ('clock','cluster','center','random'):
  if mode=='clock': old=np.exp(2j*np.pi*np.arange(N)/N)
  elif mode=='center':old=np.ones(N,complex)
  elif mode=='cluster':old=np.exp(2j*np.pi*np.floor(np.arange(N)/3)*3/N)
  else:old=np.exp(1j*rng.uniform(-np.pi,np.pi,N))
  for r in (1,2,3,4):
   k=r//2 if r>1 else 1
   b=rng.uniform(.9,2.1,r);a=b*rng.uniform(.35,.8,r);cent=rng.uniform(-1.5,1.5,r);theta=rng.uniform(-np.pi,np.pi)
   zs=np.exp(-b/N+1j*(theta+cent/N));us=np.exp(-a/N+1j*(theta+cent/N));
   # Use upper and conjugate branches in spectral variable eigenvalue p.
   def qds(points):
    p=points[None,:];zz=zs[:,None];uu=us[:,None]
    q=zz*p/(1-zz*p);d=uu*p/(1-uu*p)-q
    if k<r:
     q[k:]=np.conjugate(zs[k:,None]) / (p-np.conjugate(zs[k:,None]))
     d[k:]=np.conjugate(us[k:,None])/(p-np.conjugate(us[k:,None]))-q[k:]
    return q,d
   def base(points):
    # bounded OLD prefactor includes all original aligned pairs (here duplicate for each branch gives extra damping).
    Q0=np.prod(np.exp(-(b-a))*np.prod(np.abs((1-us[:,None]*points)/(1-zs[:,None]*points))**2,axis=1))
    q,d=qds(points);D=1+l@q+eta@d
    return Q0*weight/np.prod(D)
   for T in (0.,.5,2.):
    S=T/N;omega=rng.dirichlet(np.ones(r));l=2*S*omega;rho=e0*(S+1/N)/r;eta=rho*np.exp(1j*rng.uniform(-np.pi,np.pi,r));
    weight=(1-l[:k].sum())**((N-1)/2)*(1-l[k:].sum())**((N-1)/2)
    Q=base(old);max_base=max(max_base,abs(Q));assert abs(Q)<=2+1e-9;base_cases+=1
    for Y in (-min(a)/3,0.,min(a)/3):
     pts=np.exp(Y/N)*old;q,d=qds(pts);D=1+l@q+eta@d;min_real=min(min_real,float(np.min(D.real)));assert np.min(D.real)>.2;annulus_cases+=N
    if N<=21 and T==2.:
     vv=rng.standard_normal(N)+1j*rng.standard_normal(N);vv/=np.linalg.norm(vv);U=np.diag(old)
     for h in (8.,32.,128.):
      ph=2*math.atan(1/h)
      Vp=(np.eye(N)+(np.exp(1j*ph)-1)*np.outer(vv,np.conj(vv)))@U
      Vm=(np.eye(N)+(np.exp(-1j*ph)-1)*np.outer(vv,np.conj(vv)))@U
      plus=base(np.linalg.eigvals(Vp));minus=base(np.linalg.eigvals(Vm));assert abs(plus)<=2+1e-8 and abs(minus)<=2+1e-8
      tail_scaled=max(tail_scaled,abs(plus+minus-2*Q)*h*h);second_cases+=1
# Tilted phase mixed moments, all integer k,l and nonzero gamma; direct integral at small N.
def poch(x,n):
 y=1+0j
 for j in range(n):y*=x+j
 return y
for N in (3,5,8,11):
 for gamma in (.3,1.7,-.8):
  M=(N+1)/2
  def wt(t):return math.sin(t/2)**(N-1)*math.exp(gamma*(t-math.pi))
  norm=quad(wt,0,2*math.pi,epsabs=1e-12)[0]
  for k in range(5):
   for l in range(5):
    def inte(t):
     z=np.exp(1j*t);return (1-z)**k*(1-np.conj(z))**l*wt(t)
    obs=complex(quad(lambda t:inte(t).real,0,2*math.pi,epsabs=1e-10)[0],quad(lambda t:inte(t).imag,0,2*math.pi,epsabs=1e-10)[0])/norm
    expected=poch(N,k+l)/(poch(M-1j*gamma,k)*poch(M+1j*gamma,l));err=abs(obs-expected)/(1+abs(expected));moment_err=max(moment_err,err);assert err<2e-8;moment_cases+=1
# Radial Cauchy graph norm cost for r dimensions.
radial=[]
for m in (1,2,3,6,9):
 for T in (1.,10.,100.,1000.):
  v=quad(lambda u:u**(m-1)/(1+u)**m,0,T,epsabs=1e-10)[0]
  assert v<=math.log1p(T)+1e-10;radial.append(v)
print(json.dumps({'complex_beta_perturbation_base_cases':base_cases,'annulus_point_controls':annulus_cases,'max_weighted_base_modulus':max_base,'minimum_perturbed_denominator_real_part':min_real,'actual_second_reflection_symmetric_cases':second_cases,'max_sample_h2_symmetric_abs_not_uniform_proof':tail_scaled,'tilted_moment_controls':moment_cases,'max_tilted_scaled_error':moment_err,'radial_graph_norm_integrals':len(radial),'result':'PASS'},sort_keys=True,indent=2))
