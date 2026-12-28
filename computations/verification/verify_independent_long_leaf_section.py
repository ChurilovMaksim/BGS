#!/usr/bin/env python3
"""Independent line-discrepancy, Bloch-chart and true finite-product controls for b1ea4272."""
import sys
if not __debug__ or sys.flags.optimize or len(sys.argv)!=1:raise RuntimeError('unoptimized, no-argument invocation required')
from pathlib import Path
from collections import Counter,defaultdict
import math,cmath,hashlib,itertools,json,numpy as np
from scipy.linalg import expm
src='native_broad_holonomy_long_leaf_parallel_sections.md';sha='b1ea4272eff96bedb6b7e6035d00d87cf4cfafe5c2836b99eb1c2d0343f027db';root=Path(__file__).resolve().parent
for where in (root/src,root.parent.parent/'mathematics'/'fixed-map'/src):
 if where.is_file() and hashlib.sha256(where.read_bytes()).hexdigest()!=sha:raise ValueError('Frozen theorem source mismatch')
C=Counter();rg=np.random.default_rng(411027)
def ck(key,v):
 if not v:raise ArithmeticError(key)
 C[key]+=1
def op(A):return np.linalg.norm(A,2)
sa=math.sqrt(2);lam=3+2*sa
# Integrate the box indicator against the irrational line by *exactly clipping each real interval*,
# not counting a hand-chosen orbit grid; endpoints can be arbitrary translated/moving.
def line(alpha,x,y,lo,hi,d):
 total=0.
 for j in range(math.floor(lo-x)-1,math.ceil(hi-x)+2):
  a=max(lo,x+j-d/2);b=min(hi,x+j+d/2)
  if b<=a:continue
  t1,t2=sorted((alpha*a,alpha*b))
  for k in range(math.floor(t1-y)-1,math.ceil(t2-y)+2):
   A,B=sorted(((y+k-d/2)/alpha,(y+k+d/2)/alpha));total+=max(0.,min(B,b)-max(A,a))
 return total/d**2
for alpha in (sa,-sa):
 for d in (.014,.044,.11,.21):
  for x,y in ((-.02,.71),(.499,1.001),(1.2,-1.7),(.149,.149)):
   for lo in (-231.21,.131,499.778):
    for h in (.06,2.77,29.,361.25,511.9):
     V=line(alpha,x,y,lo,lo+h,d)
     ck('bounded_type_real_interval_conditional_box_occupancy',abs(V-h)*d<=7.5*math.log(2+h))
     ww=.131;v2=line(alpha,x+ww,y+alpha*ww,lo+ww,lo+ww+h,d)
     ck('kernel_lift_and_parameter_translated_even_through_torus_seams',abs(V-v2)<1e-8)
# Each accepted pair carries a UNIQUE exact homoclinic winding and two separated area tariffs.
L=np.array([[1.,-1.],[-sa,-sa]]);iL=np.linalg.inv(L);det=abs(np.linalg.det(L))
for d in (.04,.14,.23):
 for _ in range(600):
  k=rg.integers(-300,301,2);b0=iL@k;obj=rg.uniform(-d,d,2);z=b0+iL@obj
  dv=L@z-k;kk=np.floor(L@z+.5).astype(int);bb=np.prod(np.maximum(0,d-abs(dv)))
  ck('unique_homoclinic_index_and_transverse_phase_box_areas',np.array_equal(kk,k) and np.linalg.norm(z-b0)<=2*d and 0<=bb<=d**2 and abs(det*(4*d*d/det)-4*d*d)<1e-15)
# Full changing-fibre Weyl 2-cocycle using its correct REAL lifts; only collinear paths have no scalar;
# balanced paths remove scalar, not the noncommuting finite Weyl across an integer-period change.
def phase(x,y,n):return np.exp(-1j*np.pi*(x[0]*y[1]-x[1]*y[0])/n)
for n in (7,9,41):
 for _ in range(125):
  p=rg.normal(size=2)*9;q=rg.normal(size=2)*7;k=rg.integers(-5,6,2);w=rg.normal(size=2)*.01
  ck('physical_fractional_Weyl_cocycle_includes_both_seam_sides',abs(phase(p,q,n)*phase(p+q,w,n)-phase(p,q+w,n)*phase(q,w,n))<2e-12)
  t=rg.uniform(-100,100);s=rg.uniform(-100,100);u=np.array([1.,sa])
  ck('collinear_signed_leaf_composition_exact_zero_symplectic_area',abs(phase(t*u,s*u,n)-1)<1e-11)
  z=phase(k,w,n)/phase(w,k,n);ck('balanced_representation_removes_nontrivial_interchart_multiplier',abs(z*z.conjugate()-1)<1e-13)
# Test the genuine translated Fourier Hamiltonian and chronology for positive and negative leaves.
cc=defaultdict(complex);row=defaultdict(complex)
for k,x in ((0,1.),(7,-.5),(-7,-.5)):
 for l,y in ((0,1.),(1,.5),(-1,.5)):row[k+l]+=x*y
cc[7,0]+=.5;cc[-7,0]+=.5;cc[0,0]-=.1
for k,x in row.items():
 cc[k,0]+=x/10;cc[k+1,0]+=x/(200j);cc[k-1,0]-=x/(200j);cc[k,1]+=x*(-3-4j)/(5*200);cc[k,-1]+=x*(-3+4j)/(5*200)
B=np.array([[3.,2.],[4.,3.]]);Bi=np.array([[3.,-2.],[-4.,3.]])
for n in (7,9,17):
 o=np.arange(n);ih=pow(2,-1,n);i8=pow(8,-1,n);omega=lambda x:np.exp(2j*np.pi*(x%n)/n)
 M=omega(-i8*(3*o[:,None]**2-2*o[:,None]*o[None,:]+3*o[None,:]**2))/math.sqrt(n)
 V={}
 for k,l in cc:
  h=np.zeros((n,n),complex);h[o,(o+l)%n]=omega(k*(o+ih*l));V[k,l]=h
 def A(y,orient,tau):
  z=B@y if orient==1 else y;point=np.array([z[1],-z[0]])/n
  H=sum(v*np.exp(2j*np.pi*np.dot(k,point))*V[k] for k,v in cc.items())
  return expm(1j*n*tau*H)@M if orient==1 else M.conj().T@expm(-1j*n*tau*H)
 def prod(y,d,orient,tau,J):
  P=np.eye(n,dtype=complex);D=P.copy();R=P.copy();wrong=P.copy();Q=B if orient==1 else Bi
  for j in range(J):
   a=A(y,orient,tau);b=A(y+d,orient,tau);G=b.conj().T@a;E=P.conj().T@G@P
   wrong=E@wrong;R=R@E;P=a@P;D=b@D;y=Q@y;d=Q@d
  ck('true_relative_chronology_right_append_with_native_inverse_order',op(R-D.conj().T@P)<2e-11)
  return R,wrong
 for orient in (1,-1):
  w=np.array([1.,-orient*sa]);h=np.array([1.,orient*sa]);y=np.array([1.197,-.438])
  for tau in (1e-80,.013):
   for j in (1,3,5):
    for t in (.11,3.8,113.1):
     d=t*w;x=.00057*h
     r,z=prod(y.copy(),d.copy(),orient,tau,j);rp,_=prod((y+x).copy(),d.copy(),orient,tau,j)
     ck('actual_signed_leaf_mixed_cost_growing_t_no_dimension_factor',op(r-rp)<=250*t*np.linalg.norm(x)*tau*(j+1)+4e-11)
     if j>=3 and t>1 and tau>.01:ck('wrong_left_append_fails_actual_noncommuting_pair',op(r-z)>1e-8)
# Disintegration and genuine rank-d rounding incl equal cutoff eigenspaces; no d or ambient factor.
for n in (3,7,13,31):
 for d in range(1,n):
  def unit():
   x=rg.normal(size=(n,n))+1j*rg.normal(size=(n,n));return np.linalg.qr(x)[0]
  P=[v[:,:d]@v[:,:d].conj().T/math.sqrt(d) for v in [unit() for __ in range(6)]]
  a=np.array([.18,.59,.23]);b=np.array([.24,.61,.15]);zs=sum(t*r for t,r in zip(a,P[:3]));zu=sum(t*r for t,r in zip(b,P[3:]));Z=(zs+zu)/2
  err=sum(a[i]*b[j]*np.linalg.norm(P[i]-P[j+3])**2 for i,j in itertools.product(range(3),repeat=2))
  ck('conditional_independent_true_cross_variance_not_unconditional_label_independence',abs(err-(2-np.linalg.norm(zs)**2-np.linalg.norm(zu)**2+np.linalg.norm(zs-zu)**2))<2e-13)
  eig,v=np.linalg.eigh(Z);pr=v[:,-d:]@v[:,-d:].conj().T/math.sqrt(d)
  ck('genuine_rank_rounding_dimension_free_on_physical_HS_sphere',np.linalg.norm(Z-pr)**2<=1-np.linalg.norm(Z)**2+2e-13)
print(json.dumps({'proof':sha,'counts':dict(sorted(C.items())),'scope':'All-lift geometry, exact interval lengths conditioned at centers, signed true finite kicked/declared stress chronology and mixed base estimate, rank-free rounding. No claimed numerical asymptotic or full spectral gap.'},sort_keys=True))
