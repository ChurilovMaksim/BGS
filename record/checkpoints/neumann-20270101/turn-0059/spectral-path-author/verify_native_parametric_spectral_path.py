#!/usr/bin/env python3
"""Finite original native Fourier matrices and genuine whole spectral trajectory bounds; not a certification of the asymptotic pressure itself."""
from pathlib import Path
from collections import Counter
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linear_sum_assignment
from scipy.integrate import quad
import hashlib,json,sys
P=Path(__file__).resolve().parent;c=Counter();mut=sys.argv[1] if len(sys.argv)>1 else ''
def ck(k,t):
 if not bool(t):raise RuntimeError(k)
 c[k]+=1
ck('frozen_source',hashlib.sha256((P/'native_true_parametric_spectral_path_and_component_tag_lock.md').read_bytes()).hexdigest()=='10ee6976145d6d83a7146f711c090115dd63a762762816c86e7acd7ae9f15ee9')
R=np.random.default_rng(202701024965);tw=2*np.pi
# Exact original raw modular dictionary, sampled Fourier coefficients (the full finite polynomial, no omitted signs).
def native(N):
 q=tw*np.arange(64)[:,None]/64;p=tw*np.arange(8)[None,:]/8
 r=(1-np.cos(7*q))*(1+np.cos(q));symbol=np.cos(7*q)+r/10+r*np.sin(q)/100+r*(-.6*np.cos(p)+.8*np.sin(p))/100-.1
 coef=np.fft.fft2(symbol)/(64*8);x=np.arange(N);I=np.eye(N);A=np.zeros((N,N),complex)
 for k in range(-9,10):
  for l in range(-1,2):
   z=coef[k%64,l%8]
   A+=z*np.exp(1j*tw*k*((x+pow(2,-1,N)*l)%N)/N)[:,None]*I[(x+l)%N,:]
 xx=x[:,None];yy=x[None,:]
 M=np.exp(1j*tw*((-pow(8,-1,N)*(3*xx*xx-2*xx*yy+3*yy*yy))%N)/N)/np.sqrt(N)
 ck('unchanged_native_raw_generator_is_Hermitian',np.linalg.norm(A-A.conj().T)<5e-14)
 ck('unchanged_native_metaplectic_is_unitary',np.linalg.norm(M.conj().T@M-I)<1e-12)
 return A,M
# The true formula (6) tested by independent real integration on geometrically split arcs.
for N in [3,11,41,1681,68921]:
 for y in [.17,.8,2.1,10.5,50.,min(300.,N),3.*N]:
  L=np.pi*N
  if y>700*N:continue
  t=np.r_[0,np.geomspace(min(y*.02,L*.01),L,40)];fun=lambda u:1/(2*N**2*(np.sin(u/(2*N))**2+np.sinh(y/(2*N))**2))
  it=2*sum(quad(fun,a,b,epsabs=2e-13,epsrel=2e-12)[0] for a,b in zip(t[:-1],t[1:]))
  ref=tw/(N*np.sinh((1.5 if mut=='height' else 1)*y/N))
  ck('true_periodic_derivative_integrates_to_exact_sinh_formula',abs(it-ref)<=1e-10*max(1.,ref))
  ck('true_derivative_L1_leading_1_over_height',ref<=tw/y+1e-14)
  for u in [0.,y*.7,.1*L,.7*L,L]:
   ck('simultaneous_all_larger_height_derivative_envelope',fun(u)>=1/(2*N*N*(np.sin(u/(2*N))**2+np.sinh((1.5*y)/(2*N))**2)))
# Direct whole actual finite native family at literal reference as well as a nondegenerate finite parameter.
for N in [11,17,29,41]:
 A,M=native(N);ev,V=eigh(A);L=1;B=.037
 for tau in [1e-80,1.3e-4]:
  ss=np.linspace(-B,B,101);phis=[];measured=[];vels=[];eigvals=[]
  for s in ss:
   t=tau+s*np.sqrt(L)/N**2;U=(V*np.exp(1j*N*t*ev))@V.conj().T@M
   w,e=np.linalg.eig(U);ph=np.angle(w);e=e/np.linalg.norm(e,axis=0)
   if phis:
    d=np.angle(np.exp(1j*(ph[None,:]-phis[-1][:,None])));lab,idx=linear_sum_assignment(abs(d));ph=phis[-1]+d[lab,idx];e=e[:,idx]
   phis.append(ph);eigvals.append(np.exp(1j*ph));vels.append(np.sqrt(L)*np.einsum('ij,ij->j',e.conj(),A@e).real)
  phis=np.array(phis);vels=np.array(vels);qs=N*(phis-phis[len(ss)//2]);V0=np.abs(np.diff(qs,axis=0)).sum(0);M0=np.max(abs(qs),axis=0)
  ck('label_paths_use_one_common_continuous_matching',np.max(abs(np.diff(phis,axis=0)))<.03 and np.max(abs(qs[len(ss)//2]))==0)
  ck('sup_label_distance_le_true_path_total_variation',np.all(M0<=V0+2e-14))
  dq=N*(phis[2:]-phis[:-2])/(ss[2]-ss[0]);per=(np.min(abs(eigvals[len(ss)//2][:,None]-eigvals[len(ss)//2][None,:])+np.eye(N)*10)>1e-6)
  if per:ck('true_native_Hellmann_Feynman_branch_derivative',np.max(abs(dq-vels[1:-1]))<.01)
  ck('conserved_lifted_phase_sum_for_traceless_native_generator',np.max(abs(qs.sum(1)))<1e-10)
  # Genuine periodic cotangent and transformed actual raw trace, no surrogate pressure.
  th=tw*(np.arange(1800)+.134)/1800
  for y in [.16,1.,2.,8.,N,3*N]:
   YY=y;z=1j*y
   ff=[];pair=[]
   for i in np.r_[np.arange(0,len(ss),10),50]:
    x=N*(phis[i][None,:]-th[:,None]);cot=np.mean(1/np.tan((x-z)/(2*N)),axis=1)
    q=np.exp(1j*th[:,None]-y/N)*np.exp(-1j*phis[i][None,:]);raw=1j*np.mean((1+q)/(1-q),axis=1)
    ck('true_cotangent_field_sign_and_raw_normalized_spectral_trace',np.max(abs(cot-raw))<1e-9)
    ff.append(cot)
   ff=np.array(ff);ref=ff[-1];delta=np.max(abs(ff-ref),axis=0)
   ck('finite_all_coupling_origin_average_transport_bound',np.mean(delta)<V0.mean()/YY+4e-9)
   higher=[]
   for i in np.r_[np.arange(0,len(ss),10),50]:
    x=N*(phis[i][None,:]-th[:,None]);higher.append(np.mean(1/np.tan((x-2j*y)/(2*N)),axis=1))
   higher=np.array(higher);ck('same_actual_origin_all_height_window_bound',np.mean(np.maximum(delta,np.max(abs(higher-higher[-1]),axis=0)))<V0.mean()/YY+5e-9)
   if y==1:
    # Far differences at matching initial representatives; independently retain tails.
    x0=np.angle(np.exp(1j*(phis[50][None,:]-th[:,None])))*N
    qq=qs[0];L0=12.;far=(abs(x0)>L0);near=~far
    delta0=(1/np.tan((x0+qq-z)/(2*N))-1/np.tan((x0-z)/(2*N)))/N
    ck('paired_tail_reconstruction_uses_initial_not_final_labels',np.max(abs(delta0.sum(1)-(ff[0]-ref)))<1e-10)
    ck('far_tail_control_by_true_path_range',np.mean(abs((delta0*far).sum(1)))<=8*(M0.mean()/L0+(M0*(M0>L0/2)).mean())+1e-12)
    if mut=='tag':ck('escaped_signed_scalar_cannot_be_subtracted_as_arbitrary_gauge',np.max(abs(delta0.sum(1)-(ff[0]-ref)+1j))<1e-10)
# Generic unweighted path flux, including repeated trajectories, exact labels, and adaptive times.
for _ in range(220):
 n=int(R.integers(3,170));x=np.round(R.uniform(-25,25,n),1);q=R.normal(size=(n,4))*R.uniform(.1,2.7);s=np.linspace(-1,1,65)
 paths=q@np.vstack([s,s*s,np.sin(tw*s),s*s*s]);M=np.max(abs(paths),axis=1)
 lo=R.uniform(-10,1);hi=lo+R.uniform(.2,20)
 K=lambda t:np.sum(abs(x-t)<=M)
 C0=np.sum((x>=lo)&(x<hi));pc=x[:,None]+paths;c1=np.sum((pc>=lo)&(pc<hi),axis=0)
 ck('one_stationary_flux_majorant_controls_every_time_including_adaptive',np.max(abs(c1-C0))<=K(lo)+K(hi) if mut!='flux' else np.max(abs(c1-C0))<=0)
 for a in [-3.,.1,5.6]:
  hit=np.any((pc>=a-1)&(pc<=a+1),axis=1)
  ck('compact_hitting_trajectory_cannot_escape_in_mark_coordinate',np.all(abs(x[hit]-a)<=M[hit]+1+1e-14))
# A rigorously periodic path comparator: cold local law changes clock -> exact doublets, but no tag or density changes.
# Also verify absolute paired Cauchy sum against true cotangent for a path going through collisions.
for lam in [.5,1.,1.5]:
 L=tw*2/lam
 for s in [-.8,-.4,0.,.3,1.]:
  x=np.array([-L/4,L/4]);shift=np.array([L*s/4,-L*s/4]);k=np.arange(-2100,2101)
  pos=(x[:,None]+k*L).flatten();dist=np.repeat(shift,len(k))
  for theta in [0.,.41*L,-.2*L]:
   for y in [.4,2.,10.,20.,40.]:
    z=theta+1j*y
    sum_pair=2*np.sum(1/(pos+dist-z)-1/(pos-z));f=lambda a: (tw/L)*np.sum(1/np.tan((a-z)*np.pi/L)); exact=f(x+shift)-f(x)
    ck('canonical_paired_real_meromorphic_difference_survives_collision',abs(sum_pair-exact)<2e-4)
    if y>=20:
     exact_tail=2*lam*np.exp(-tw*y/L)/(1-np.exp(-tw*y/L))
     ck('high_height_common_component_and_signed_tag',abs(f(x+shift)-1j*lam)<=exact_tail+1e-14)
   ck('same_density_even_when_exact_distinct_support_changes',len(np.unique(x+shift))== (1 if s==1 else 2))
# Guard: diverging displacement budgets can produce nonconstant densities even with a very long exactly zero prefix.
for m in [11,21,41,91,201]:
 x=(np.arange(m)-(m-1)/2)*2/m
 f=lambda x:np.sign(x)*np.where(abs(x)<=.5,.5*abs(x),.25+1.5*(abs(x)-.5))
 y=f(x);q=y-x
 ck('unbounded_budget_counterexample_not_a_true_native_claim',np.max(abs(q))*m>.2*m-2 and np.max(abs(q))*m<.26*m)
 ck('same_exact_lifted_determinant_in_simple_split_comparator',abs(q.sum())<1e-13 and np.min(np.diff(y))>0)
 nrep=31;N=m*nrep;root=tw*(np.arange(nrep)[:,None]+(y[None,:]+1)/2)/nrep
 for j in [1,2,5,11,29]:
  ck('long_exact_zero_prefix_alone_not_density',abs(np.exp(1j*j*root).mean())<1e-13)
print(json.dumps({'checks':sum(c.values()),'sections':dict(sorted(c.items())),'scope':'finite actual native dictionary, family identities and universal transport/counterexample checks; no claim evaluating literal all-scale raw trace mass'},sort_keys=True))
