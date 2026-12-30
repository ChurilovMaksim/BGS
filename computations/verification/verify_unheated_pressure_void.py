if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
#!/usr/bin/env python3
"""Finite author checks, equal-mass spectra plus arbitrary finite Schur products; no full native matrix after n=1 is approximated."""
import numpy as np
from collections import Counter
import math,json
C=Counter();E={};ext={}
def ck(x,k):
 if not x:raise ArithmeticError(k)
 C[k]+=1
def near(x,y,k,tol=4e-9):
 er=float(np.max(abs(np.asarray(x)-np.asarray(y))));E[k]=max(E.get(k,0.),er);ck(er<tol*(1+np.max(abs(np.asarray(y)))),k)
def T(z):return (1+z)/(1-z)
tau=2*np.pi
def rsum(x):return np.roll(x,-1)-x+np.r_[np.zeros(len(x)-1),tau]
def actual_hit(th,h):
 u=np.unique(np.sort(th%tau));return sum(np.minimum(rsum(u),2*h))/tau
def interval_union(arcs,a,b):
 pos=a; z=0.
 for l,r in sorted(arcs):
  ll=max(l,a,pos);rr=min(r,b)
  if rr>ll:z+=rr-ll
  pos=max(pos,min(r,b))
 return z
def h0(z,offs):
 F=np.mean(T(z[...,None]*np.exp(-1j*offs)),axis=-1);return (F-1)/(F+1)
def Fseries(w,off):return np.mean(T(w[...,None]*np.exp(-1j*off)),axis=-1)
grid=tau*(np.arange(32768)+.377)/32768
for k in (3,7,13,22):
 for width in (.0004,.007,.13,.7,1.8):
  offs=width*np.array([0.,.07,.15,.41,.83,1.])
  for mult in [2,19]:
   angles=(np.arange(k)[:,None]*tau+offs[None,:])/k;alpha=np.repeat(angles.ravel(),mult);N=len(alpha)
   ck(max(abs(np.mean(np.exp(1j*alpha[:,None]*np.arange(1,k)[None,:]),axis=0)))<2e-13,'true_equal_atom_exact_prefix_to_roundoff')
   L=max(rsum(np.unique(alpha)));near(k*L,tau-width,'actual_largest_gap_from_distinct_poles')
   a=width/k
   for y in (.075,.3,.85):
    for x in (-5.1,-.1,.4,4.,7.):
     z=np.exp(1j*a+(1j*x-y)/k);F=np.mean(T(z*np.exp(-1j*alpha)))
     near(F,Fseries(np.array(z**k),offs),'full_real_array_Herglotz_scaled')
     Fcomb=T(np.exp(1j*x-y)); ck(abs(F-Fcomb)<=20*width/y**3+1e-10,'anchored_true_pressure_count_Herglotz_transport')
   for H in (.25,1.25,4.):
    ph=H/N
    got=actual_hit(alpha,ph)
    arcs=[(u+v-ph,u+v+ph) for u in np.unique(alpha) for v in [-tau,0,tau]]
    near(got,interval_union(arcs,0,tau)/tau,'global_hit_exact_circle_covers_all_labels')
    u=interval_union(arcs,a-1/k,a+1/k)*k/2
    ck(u<=min(1.,.51*width+ph*k)+1e-9,'point_hit_inside_specific_near_extremal_boundary_window')
    tooth=alpha[(alpha>=0)&(alpha<=width/k+1e-13)]
    ct=int(np.count_nonzero(abs(tooth[:,None]-tooth[None,:])<=ph+1e-15))-len(tooth)
    bins=max(1,int(np.ceil((width/k)/ph)))
    ck(ct+len(tooth)+1e-10>=len(tooth)**2/bins,'genuine_local_ordered_pairs_all_distinct_labels_in_tooth')
   if mult==2:
    for s in (.33,.97,2.4):
     w=np.exp(-s+1j*grid)
     F=Fseries(w,offs);f=(F-1)/(F+1);b=math.exp(-s);D=float(np.mean(np.minimum(F.real,1))-2/np.pi*np.arccos(b))
     loss=float(np.mean(1-abs(f)/b));m=1-2/np.pi*np.arccos(b)
     ck(D>=-1.6e-7 and loss<=2*D/m+1.6e-6,'single_clamp_harmonic_excess_bounds_interior_inner_loss')
     for zeta in (-1.9,-.35,.8):
      u=np.exp(-s+1j*zeta);v=np.array(h0(np.array(u),offs));ck(abs(v)<=abs(u)+1e-12,'unheated_exact_disk_bound')
# Arbitrary complex finite Schur products with nonradial, nonzero tiny prefix; verify at boundary too.
rng=np.random.default_rng(970024)
for k in (3,6,12):
 for h in range(10):
  roots=.82*np.exp(1j*rng.uniform(-np.pi,np.pi,rng.integers(1,6)))
  phase=np.exp(1j*rng.uniform(-np.pi,np.pi));gs=rng.uniform(0,2e-4,k)*np.exp(1j*rng.uniform(-np.pi,np.pi,k));gs[0]=0
  A=sum(np.arctanh(abs(gs)));al=np.linspace(-np.pi,np.pi,33)
  def H(z):
   zz=np.asarray(z);return phase*np.prod((zz[...,None]-roots)/(1-zz[...,None]*roots.conj()),axis=-1)
  for rad in (1.,.81,.94):
   zz=rad*np.exp(1j*al);u=H(zz)
   for g in gs[::-1]:u=(g+zz*u)/(1+g.conj()*zz*u)
   for p in range(len(zz)):
    ck(abs(u[p]-zz[p]**k*H(zz[p]))<=2.01*A+1e-13,'boundary_and_bulk_uniform_f_minus_zk_h')
    if rad<1:
     bb=np.tanh(np.arctanh(rad**k)+A)
     ck(abs(u[p])<=bb+1e-13,'hyperbolic_envelope_with_nonzero_complex_schur_prefix')
   if rad==1:
    near(abs(u),np.ones(len(zz)),'actual_finite_inner_unweighted_boundary')
# Real-clamp sharp floor and subharmonic inequality at individual interior values: use fine Poisson quadrature.
for b in (.11,.43,.77,.94):
 boundary=T(b*np.exp(1j*grid)).real;c=np.minimum(boundary,1)
 near(np.mean(c),2/np.pi*np.arccos(b),'direct_clamped_clock_integral',2e-8)
 for t in (0.,.25,.78,.96):
  for x in np.linspace(-np.pi,np.pi,16,endpoint=False):
   z=t*np.exp(1j*x);P=T(z*np.exp(-1j*grid)).real; v=float(np.mean(P*c));a=float(min(T(b*z).real,1))-v
   pp=float(np.mean(P*np.maximum(0,boundary-1)));nn=float(np.mean(P*np.maximum(0,1-boundary)))
   near(a,min(pp,nn),'pointwise_min_of_two_harmonic_signs')
   ck(a>=(1-2/np.pi*np.arccos(b))*(1-t)/(1+t)-1e-7,'strict_Jensen_gap_all_drift_angles')
# Vacuum need not force sharp pressure floor; choose many more fine teeth than k and repeated fine labels.
k,Q,M=5,149,100
alpha=np.repeat(np.arange(Q)*tau/Q,M);ss=.87;b=math.exp(-ss)
F=T(np.exp(-Q*ss/k+1j*grid))
ck(actual_hit(alpha,1/len(alpha))<.004 and np.mean(np.minimum(F.real,1))-2/np.pi*np.arccos(b)>.26,'incorrect_vacuum_implies_sharp_floor_falsified')
# At a fitted atom the exact clock is occupied even when random-origin mass tends to zero.
ck(actual_hit(alpha,1/len(alpha))<.004 and np.min(abs(alpha))==0,'cannot_assume_fitted_phase_independent_of_origin')
print(json.dumps({'source':'02e07866a04828fede86d748903d5be9cfe1503fac0a6ad4efa936d03afbd623','counts':dict(sorted(C.items())),'total':sum(C.values()),'numerical_max_errors':E,'scope':'unheated equal-weight arrays with repeated and distinct phases, general finite-inner disk factors, exact circle union and distinct-pair adversaries; no claim that an actual asymptotic gap or saturation exists'},sort_keys=True,indent=2))
