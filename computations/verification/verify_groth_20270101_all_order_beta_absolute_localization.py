#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json, math, itertools
import numpy as np
from numpy.polynomial import Polynomial as Poly
from scipy.integrate import quad
rng=np.random.default_rng(20270101+875)
def partitions(seq):
 if not seq:
  yield []
  return
 h,*t=seq
 for p in partitions(t):
  yield [[h]]+[x[:] for x in p]
  for j in range(len(p)):
   yield [([h]+x if k==j else x[:]) for k,x in enumerate(p)]
def prim(S,P):
 A=1-S;t=S*P/A;L=float(np.log1p(t).sum());H=float((t/(1+t)).sum());return L,H,H/(S*A)
mx_Re=mx_d=mx_der=mx_mark=mx_prim=0.; cases=integrals=roots=0; mx_root_radius=mx_root_dist=0.; min_gap=float('inf'); max_integral_scaled=0.; max_tiny_abs_excess=0.; tiny_integrals=0
for N in (3,9,21,81,301):
 for mode in ('clock','cluster','antipode','center','random'):
  if mode=='clock': old=np.exp(2j*np.pi*np.arange(N)/N)
  elif mode=='cluster': old=np.exp(2j*np.pi*np.floor(np.arange(N)/max(1,int(N**.4)))*max(1,int(N**.4))/N)
  elif mode=='antipode': old=np.full(N,-1+0j)
  elif mode=='center':old=np.full(N,1+0j)
  else:old=np.exp(1j*rng.uniform(-np.pi,np.pi,N))
  for r in (1,2,3,4,5):
   k=r//2 if r>1 else (N%2);s=r-k
   b=rng.uniform(.5,2.1,r);a=b*rng.uniform(.25,.8,r);cent=rng.uniform(-2,2,r)
   zs=np.exp((-b+1j*cent)/N);us=np.exp((-a+1j*cent)/N)
   q=zs[:,None]*old/(1-zs[:,None]*old)
   d=us[:,None]*old/(1-us[:,None]*old)-q
   poisson=(1-np.abs(zs[:,None])**2)/(np.abs(1-zs[:,None]*old)**2)
   q[k:]=np.conjugate(q[k:]);d[k:]=np.conjugate(d[k:])
   omega=rng.dirichlet(np.ones(r));P=omega@poisson
   C=float(np.max(np.abs(d)/P[None,:]));mx_d=max(mx_d,C)
   # Direction radial endpoint from two side sums.
   Smax=.5/max(omega[:k].sum(),omega[k:].sum())
   for S in (1e-5,min(.91*Smax,1/N),.31*Smax,.97*Smax):
    A=1-S;ell=2*S*omega;D=1+ell@q;lower=A+S*P
    mx_Re=max(mx_Re,float(np.max(np.abs(D.real-lower)/(1+lower))))
    assert np.min(D.real/lower)>1-5e-12
    assert np.min(np.abs(D)/lower)>1-5e-12
    L,H,Lp=prim(S,P);assert H<=L+1e-12
    delta=min(S,1-S)*1e-5
    deriv=(prim(S+delta,P)[0]-prim(S-delta,P)[0])/(2*delta)
    mx_der=max(mx_der,abs(deriv/Lp-1));assert abs(deriv/Lp-1)<2e-6
    logw=(N-1)/2*(math.log1p(-ell[:k].sum())+math.log1p(-ell[k:].sum()))
    logweightF=logw-float(np.log(np.abs(D)).sum()); assert logweightF<=-math.log(A)-L+2e-9
    bracket=0j; bound=0.
    for pp in partitions(list(range(r))):
     term=1+0j; bd=1.
     for block in pp:
      dsize=len(block);fact=math.factorial(dsize-1);v=fact*np.sum(np.prod(d[block,:],axis=0)/D**dsize)
      vbound=fact*C**dsize*(H/S)**dsize
      assert abs(v)<=vbound*(1+1e-10)+1e-12
      term*=v;bd*=vbound
     bracket+=term;bound+=bd
    mx_mark=max(mx_mark,abs(bracket)/(bound or 1.));assert abs(bracket)<=bound*(1+1e-10)+1e-12
    cases+=1
   # Test full universal radial primitive against incomplete gamma upper using positive quadrature.
   for T in (0.,.6,2.):
    lower=T/N
    if lower>=1:continue
    l0=0 if lower==0 else prim(lower,P)[0]
    tailbound=math.factorial(r-1)*math.exp(-l0)*sum(l0**j/math.factorial(j) for j in range(r))
    def integrand(x):
     if x<=0 or x>=1:return 0.
     L,H,Lp=prim(x,P)
     return math.exp(-L)*H**(r-1)*Lp
    result,err=quad(integrand,lower,1,epsabs=1e-9,epsrel=1e-9,limit=500)
    assert result<=tailbound+3e-8, (N,r,mode,lower,result,tailbound,err)
    if tailbound>=1e-7:
     max_integral_scaled=max(max_integral_scaled,result/tailbound); assert result<=tailbound*(1+3e-6)+1e-12
    else:
     tiny_integrals+=1; max_tiny_abs_excess=max(max_tiny_abs_excess,max(0.,result-tailbound))
    integrals+=1
   # Actual adjusted polynomial on scaled v=N(a/a0−1), a0=1 here.
   if N>=21:
    ell=rng.uniform(0,2/N,r)
    Z=zs[:k];Q=np.conjugate(zs[k:]);f=[Poly([N*(1-z),-z]) for z in Z]+[Poly([N*(1-w),1]) for w in Q]
    def product(fs):
     out=Poly([1.]);
     for x in fs:out*=x
     return out
    R=product(f)
    for j in range(r):
     if j<k: num=Poly([N*Z[j],Z[j]])
     else:num=Poly([N*Q[j-k]])
     R=R+ell[j]*num*product(f[:j]+f[j+1:])
    vv=R.roots(); phys=1+vv/N
    counts=int(np.sum(np.abs(phys)<1));assert counts==s,(N,r,k,s,phys)
    adj=np.where(np.abs(phys)<1,np.abs(phys),1/np.abs(phys));rmax=max(np.abs(zs));mx_root_radius=max(mx_root_radius,float(np.max(adj/rmax)))
    assert np.max(adj/rmax)<1+5e-9
    mx_root_dist=max(mx_root_dist,float(np.max(np.abs(vv))));min_gap=min(min_gap,float(np.min(-N*np.log(adj))))
    assert np.max(np.abs(vv))<30 # fixed selected coordinate and T bound, adverse small heights included
    roots+=len(vv)
assert mx_Re<1e-10
print(json.dumps({'pointwise_cases':cases,'radial_primitive_integrals':integrals,'adjusted_roots':roots,'max_scaled_Re_identity_error':mx_Re,'max_derivative_relative_error':mx_der,'max_observed_d_P_ratio':mx_d,'max_partition_bound_ratio':mx_mark,'max_radial_tailbound_ratio_bounds_at_least_1e_7':max_integral_scaled,'tiny_integrals_below_1e_7':tiny_integrals,'max_absolute_tiny_quadrature_excess':max_tiny_abs_excess,'max_adjusted_radius_ratio':mx_root_radius,'max_scaled_root_distance':mx_root_dist,'minimum_adjusted_height':min_gap,'result':'PASS'},sort_keys=True,indent=2))
