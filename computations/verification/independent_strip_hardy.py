#!/usr/bin/env python3
"""Independent half-strip PDE, conditional 2-D exit tests, clamped Hilbert data and exact extremizing ratios."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
import math,json, numpy as np
import scipy.integrate as si
C=Counter();pi=math.pi
# Alternative solution of the semi-infinite rectangle Dirichlet problem, via its sine eigenfunctions.
for u in (.03,.19,.37,.5,.81,.97):
 for L in (.74,2.,4.):
  for z in (.08,.19,.63,1.4,2.1):
   s=z*L;k=np.arange(1,601,2);series=4/pi*sum(np.sin(pi*k*u)*np.exp(-k*pi*s/L)/k)
   barrier=2/pi*np.arctan(np.sin(pi*u)/np.sinh(pi*s/L));assert abs(series-barrier)<7e-15
   # Direct integration with v=exp(-πx/L), no exponential overflow.
   f=lambda t:np.sin(pi*u)/pi*(1/(1+t*t-2*t*np.cos(pi*u))+1/(1+t*t+2*t*np.cos(pi*u)))
   half=si.quad(f,0,np.exp(-pi*s/L),epsabs=2e-14)[0];assert abs(2*half-barrier)<3e-13
   C['independent_sine_series_for_half_strip_hitting_and_full_exit']+=2
# Joint convex order/means are tested on actual nontrivial correlated analytic disk boundary data.
N=8192;s=(np.arange(N)+.31)*2*pi/N;z=np.exp(1j*s)
for L in (1.3,3.8):
 for u in (.22,.61,.8):
  for rot in (.3,1.37):
   a=min(u,1-u)*L;W=1j*u*L+a*(.23*np.exp(1j*rot)*z+.31*z**2+.09j*z**5);x=W.real;v=W.imag
   assert min(v)>0 and max(v)<L
   for t in (.11,.73,1.69,3.2):
    g=np.exp(1j*t*x);top=np.mean(g*np.sinh(t*v)/np.sinh(t*L));bottom=np.mean(g*np.sinh(t*(L-v))/np.sinh(t*L));assert abs(top-np.sinh(t*u*L)/np.sinh(t*L))<3e-14 and abs(bottom-np.sinh(t*(1-u)*L)/np.sinh(t*L))<3e-14
    C['full_2D_exit_edge_characteristics_for_correlated_fields']+=2
   for j in (1,2,3,4,5):assert abs(np.mean((W-1j*u*L)**j))<2e-14;C['analytic_joint_centered_powers']+=1
   # This strictly convex test depends jointly on both coordinates, not two marginal comparisons.
   for t,bb in ((.1,.2),(-.32,.19),(.17,-.38)):
    top=np.exp(bb*L)*np.sin(t*v)/np.sin(t*L);bot=np.sin(t*(L-v))/np.sin(t*L)
    cond=np.exp(t*x)*(bot+top);f=np.exp(t*x+bb*v)
    assert np.min(cond-f)>-3e-14 and abs(np.mean(cond)-(np.sin(t*(1-u)*L)+np.exp(bb*L)*np.sin(t*u*L))/np.sin(t*L))<4e-14
    C['genuinely_joint_exponential_convex_order_probe']+=1
# Lossless clamp: exact real/imag boundary pair before, DFT conjugate after; test rare high spikes.
N=65536;s=(np.arange(N)+.23)*2*pi/N;zz=np.exp(1j*s);fft=np.fft.fftfreq(N)*N
hilb=lambda x:np.fft.ifft(-1j*np.sign(fft)*np.fft.fft(x)).real
for rho in (.9,.97,.99,.997):
 for m in (.018,.08,.2):
  Z=1j*(.95+.075*zz**2)+1j*m*(1+rho*zz)/(1-rho*zz);U=Z.real;Y=Z.imag;assert np.max(abs(U+hilb(Y)))<2e-10
  for M in (1.03,1.3,1.8):
   Yc=np.minimum(M,Y);m0=float(np.mean(Y-Yc));Uc=-hilb(Yc);res=np.abs((U-Uc)+1j*(Y-Yc))
   for level in (.04,.23,.7,1.6):
    assert np.mean(res>level)<=2*m0/(level+m0)+.00013;C['clamp_real_and_imaginary_weak_tail_controls']+=1
   for p in (1.4,2.,3.,5.):
    cp=1/np.tan(pi/(2*max(p,p/(p-1))));norm=lambda v:np.mean(abs(v)**p)**(1/p)
    v1=norm(Uc);v2=norm(Yc-np.mean(Yc));assert v1<=cp*v2+5e-8 and v2<=cp*v1+5e-8;C['both_clamped_circular_Pichorides_inequalities']+=1
# Direct noninteger p-norm of centered Re F_alpha, not just upper/lower triangle bounds.
rat=[]
for p in (1.25,1.5,2.,2.8,4.):
 a=(1-1.e-7)/p;c=np.cos(pi*a/2);d=np.sin(pi*a/2);E=1/np.cos(pi*a*p/2)
 def diff(x):
  t=c*x**a
  if t>2:return t**p*np.expm1(p*np.log1p(-1/t))
  return abs(t-1)**p-t**p
 b=si.quad(lambda x:2/pi*diff(x)/(1+x*x),0,1,epsabs=2e-8)[0]+si.quad(lambda y:2/pi*diff(1/y)/(1+y*y),0,1,epsabs=2e-8)[0]
 real=(c**p*E+b)**(1/p);imag=d*E**(1/p);q=imag/real;target=np.tan(pi/(2*p));assert abs(q/target-1)<2e-5;rat.append(q/target);C['exact_centered_nearcritical_extremizer_norm_ratio']+=1
print(json.dumps(dict(counts=C,largest_relative_extremizer_gap=format(max(abs(x-1) for x in rat),'.7g'),scope='Boundary Hardy/Jensen and strip geometry tests; no actual native drift or fixed-map claim.'),sort_keys=True,indent=2))
