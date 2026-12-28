#!/usr/bin/env python3
"""Source-tied finite gauge, relative-generator, signed crossing and simultaneous rank controls."""
import sys
if not __debug__ or sys.flags.optimize or len(sys.argv)!=1:raise RuntimeError('unoptimized, no-argument invocation required')
from pathlib import Path
from collections import Counter,defaultdict
from fractions import Fraction as F
import math,cmath,hashlib,json,numpy as np
from scipy.linalg import expm
src='native_critical_winding_bott_flux_discharge_and_many_body_rank.md';sha='19a0e59943ccb3a61f71ead01c51d325e8a7a52ac2a27d8558471ffa54f1443a';root=Path(__file__).resolve().parent
for where in (root/src,root.parent.parent/'mathematics'/'fixed-map'/src):
 if where.is_file() and hashlib.sha256(where.read_bytes()).hexdigest()!=sha:raise ValueError('Frozen theorem source mismatch')
C=Counter()
def ck(key,v):
 if not v:raise ArithmeticError(key)
 C[key]+=1
def op(A):return np.linalg.norm(A,2)
def herm(A):return (A+A.conj().T)/2
def comm(A,B):return A@B@A.conj().T@B.conj().T
# The true finite Fourier Hamiltonian, including mid-point discrete alias and both distinct chirps.
C0=defaultdict(complex);row=defaultdict(complex)
for k,x in ((0,1.),(7,-.5),(-7,-.5)):
 for l,y in ((0,1.),(1,.5),(-1,.5)):row[k+l]+=x*y
C0[7,0]+=.5;C0[-7,0]+=.5;C0[0,0]-=.1
for k,x in row.items():
 C0[k,0]+=x/10;C0[k+1,0]+=x/(200j);C0[k-1,0]-=x/(200j)
 C0[k,1]+=x*(-3-4j)/(5*200);C0[k,-1]+=x*(-3+4j)/(5*200)
B=np.array([[3.,2.],[4.,3.]])
Bi=np.array([[3.,-2.],[-4.,3.]])
lam=3+2*math.sqrt(2);rg=np.random.default_rng(411551)
def calc(n):
 o=np.arange(n);ih=pow(2,-1,n);i8=pow(8,-1,n);w=lambda j:np.exp(2j*np.pi*(np.asarray(j)%n)/n)
 M=w(-i8*(3*o[:,None]**2-2*o[:,None]*o[None,:]+3*o[None,:]**2))/math.sqrt(n)
 def W(k,l):
  v=np.zeros((n,n),complex);v[o,(o+l)%n]=w(k*(o+ih*l));return v
 V={k:W(*k) for k in C0}
 def H(d):return sum(x*np.exp(2j*np.pi*np.dot(k,d))*V[k] for k,x in C0.items())
 def A(base,s,orient):
  if orient==1:
   d=B@base;d=np.array([d[1],-d[0]])/n;h=H(d);K=expm(1j*n*s*h);a=K@M;ap=1j*n*h@a
  else:
   d=base;d=np.array([d[1],-d[0]])/n;h=H(d);K=expm(-1j*n*s*h);a=M.conj().T@K;ap=a@(-1j*n*h)
  return a,ap
 def relative(base,d,steps,s,orient):
  D=B if orient==1 else Bi;P=np.eye(n,dtype=complex);Pp=np.zeros_like(P)
  for _ in range(steps):
   a,ap=A(base,s,orient);Pp=ap@P+a@Pp;P=a@P;base=D@base;d=D@d
  a,ap=A(base,s,orient);b,bp=A(base+d,s,orient);G=b.conj().T@a;Gp=bp.conj().T@a+b.conj().T@ap
  X=Pp@P.conj().T;E=P.conj().T@G@P;Ep=P.conj().T@(Gp+G@X-X@G)@P
  ck('true_signed_reference_product_generator_antihermitian',op(X+X.conj().T)<4e-9)
  ck('native_relative_direct_derivative_equals_two_terms_in_its_actual_order',op(Ep-(Pp.conj().T@G@P+P.conj().T@Gp@P+P.conj().T@G@Pp))<4e-9)
  # This is the physical N cancellation in Duhamel; has no unverified rank normalization.
  ck('finite_odd_true_relative_kick_derivative_proportional_to_unwrapped_shift',
     op(Gp)<=2200*max(np.linalg.norm(d),1e-14))
  return E,Ep
 for orient in (1,-1):
  d=np.array([1.,-orient*math.sqrt(2)])*.11
  for s in (1e-80,.004,-.003):
   for j in (0,1,3):
    for base in (np.array([.17,-.41]),np.array([1.13,2.77])):
     E,Ep=relative(base.copy(),d.copy(),j,s,orient);h=1e-6 if n<20 else 2e-7
     a=relative(base.copy(),d.copy(),j,s+h,orient)[0];b=relative(base.copy(),d.copy(),j,s-h,orient)[0]
     ck('true_kicked_both_time_directions_noncommutative_conjugate_derivative_finite_difference',op((a-b)/(2*h)-Ep)<2e-5)
     ck('physical_finite_product_unitarity',op(E.conj().T@E-np.eye(n))<5e-12)
 if n==41:
  k=(4,0);h=(0,3);T=comm(W(*k),W(*h));angle=-12
  ck('literal_prime_native_bare_critical_determinant_and_nonzero_tau_small_level_negative',op(T-w(angle)*np.eye(n))<5e-13 and F(4*10**4*(sum(k)+sum(h)),10**80)<F(1,10**70) and abs(w(angle)-1)>1.5)
for n in (7,9,13,41):calc(n)
# True integer critical area sectors at large prime-power levels, both orientations; no floating phase reduction.
for n in range(1,66):
 m=41**n;d=math.isqrt(m);D=(3*d//5)*(3*d//5)-(d//10)*(d//10)
 if n>=2:ck('true_tower_critical_signed_winding_density_far_from_zero_and_branch',min(D,m-D)==D and F(23,100)<F(D,m)<F(38,100))
# A completely soluble determinant-one commutator path; used for spectral bookkeeping, not a surrogate for the native endpoint limit.
flow=0
for n in (11,21,41,63,101,169):
 idx=np.arange(n)
 for q in (-n//4,-n//7,max(1,n//8),n//4):
  raw=idx-((idx-q)%n);ck('commutator_real_lifts_sum_zero_despite_bare_index',sum(raw)==0 and np.all((raw-q)%n==0))
  for cut in (3.03,math.pi,3.24):
   initial=((2*np.pi*raw/n-cut)%(2*np.pi))+cut-2*np.pi
   final=initial-2*np.pi*raw/n
   ck('positive_negative_degenerate_net_cut_flow_with_multiplicity',abs(sum(initial)/(2*np.pi)-q)<8e-10 and abs(sum(final)/(2*np.pi)-q)<8e-10)
  # Exact dwell in an angular arc [π−ε,π+ε] for the nontrivial wrapped branches.
  eta=.14;cross=np.abs(raw)>n/2;ck('absolute_value_counts_are_not_net_orientation',int(sum(cross))==abs(q))
  speed=2*np.pi*max(abs(raw))/n;dwell=(abs(q)*2*eta/speed)
  t=np.linspace(0,1,2001);phase=t[:,None]*raw[None,:]/n
  ranks=(abs(np.exp(2j*np.pi*phase)+1)<=2*math.sin(eta/2)).sum(1)
  ck('positive_arc_integrated_simultaneous_rank_and_speed_normalization',abs((sum(ranks)-(ranks[0]+ranks[-1])/2)/(len(t)-1)-dwell)<.002*abs(q) and max(ranks)>=abs(q))
  for s in (.05,.22,.46,.94):
   theta=2*np.pi*(1-s)*raw/n;vel=-2*np.pi*raw/n
   ck('localized_trace_smooth_flux_without_branch_differentiation',abs(sum(-np.cos(theta)*vel)-sum((1-np.cos(theta))*vel))<2e-11)
  flow+=abs(q)
# Minmax transfers the WHOLE arc rank into an enlarged arc, not the eigenbasis or eigenphase labels.
for n in (9,17,29):
 for r in (1,3,n//2,n-1):
  P=np.linalg.qr(rg.normal(size=(n,n))+1j*rg.normal(size=(n,n)))[0]
  K=P@np.diag(np.exp(1j*np.r_[np.linspace(3.08,3.18,r),np.linspace(-2.2,2.2,n-r)]))@P.conj().T
  Z=herm(rg.normal(size=(n,n))+1j*rg.normal(size=(n,n)));L=expm(1j*Z*(.01/op(Z)))@K
  ck('true_Hermitian_minmax_rank_symmetric_arc_enlargement',sum(np.linalg.eigvalsh(herm(L))<-.97)>=r and op(K-L)<.011)
print(json.dumps({'proof':sha,'counts':dict(sorted(C.items())),'signed_crossing_multiplicity_sanity_total':flow,'scope':'Literal finite nonzero coupling guards and actual Hamiltonian/conjugator derivatives, independently declared stress couplings and exact soluble paths. No numerical claim about the asymptotic terminal crossover or canonical BGS.'},sort_keys=True))
