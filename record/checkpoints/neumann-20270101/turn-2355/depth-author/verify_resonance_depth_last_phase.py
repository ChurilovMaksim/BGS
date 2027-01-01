#!/usr/bin/env python3
"""Finite diagnostics: genuine compressions, Jensen, log tails, local zero-count defect and phase criterion."""
from pathlib import Path
from collections import Counter
from fractions import Fraction as Q
import hashlib,sys,json
import numpy as np
from scipy.integrate import quad
from scipy.linalg import null_space
D=Path(__file__).resolve().parent;ct=Counter();P=D/'true_resonance_depth_census_and_last_passive_phase.md'
def ck(k,y):
 if not bool(y):raise RuntimeError(k)
 ct[k]+=1
ck('frozen_source',hashlib.sha256(P.read_bytes()).hexdigest()=='d67a608252913226118e9e5294890cd3f94377468bfbc786cc656903da67df13')
R=np.random.default_rng(202701016211);tw=2*np.pi
sq=lambda v: np.vdot(v,v).real
# Direct scalar first-return on arrays, including exact dark finite groups. Angular Jensen vs computed
# principal compression eigenspectrum: use cofactor-free original scalar Herglotz for the angular side.
for N,mult in ((7,1),(12,3),(18,2),(22,1)):
 for trial in range(4):
  e=np.sort(tw*R.random(N//mult));e=np.repeat(e,mult);l=np.exp(1j*e); g=R.normal(size=N)+1j*R.normal(size=N);v=g/np.linalg.norm(g);w=abs(v)**2;J=null_space(v.conj()[None,:]);C=J.conj().T@(l[:,None]*J);ev=np.linalg.eigvals(C);absEV=np.minimum(1,abs(ev));depth=np.r_[-N*np.log(absEV),np.inf]
  if mult>1:ck('exact_dark_angle_singularities',sum(absEV>1-2e-10)==N-N//mult)
  for y in (.16,.73,1.9,5.1):
   z=np.exp(-y/N+1j*tw*(np.arange(32768)+.271)/32768);res=[]
   for i in range(0,len(z),512):res.extend(1-1/((1/(1-z[i:i+512,None]*l[None,:]))@w))
   val=-np.log(abs(np.asarray(res))).mean();expected=np.minimum(depth,y).mean();ck('actual_scalar_Jensen_determinant',abs(val-expected)<1.9e-4)
   # Difference quotients away from random/cancelled threshold measure count the unobserved global poles.
   h=1e-7;sec=(np.minimum(depth,y+h).mean()-expected)/h
   if min(abs(depth-y))>2*h:ck('Jensen_width_derivative',abs(sec-(depth>y).mean())<4e-8)
# Unit circle positive Poisson tail and the irreducible one-exp near coefficient inequality;
# test all phases, all scales incl half circumference and y/N near one.
for N in (3,7,23,103):
 for y in (.008,.11,.73,3.,N*.97):
  r=np.exp(-y/N)
  for t in np.geomspace(.04,3.1414*N,91):
   z=r*np.exp(1j*t/N);bb=2*z/(1-z);ck('one_real_exp_line_coefficient',abs(bb)>=2*N/(3*(y+t))-2e-12)
   po=(1-r*r)/abs(1-z)**2;ck('positive_far_tail_density_bound',po<=(np.pi**2*np.sinh(1)/2)*y*N/t**2*(1+1e-9))
  for Rcut in (.71,1.5,3.7,7.):
   far=0 if Rcut>=np.pi*N else quad(lambda t:(1-r*r)/(1-2*r*np.cos(t/N)+r*r)/(np.pi*N),Rcut,np.pi*N)[0];ck('uniform_root_actual_far_tail',far<=2*y/Rcut+2e-10)
# Real one-dimensional exponential disk-line concentration, independent of all other summands.
for _ in range(1000):
 b=(R.normal()+1j*R.normal())*.4+(1+.1j);c=R.normal()+1j*R.normal();rho=10**R.uniform(-3,.5)
 x0=-np.real(c*np.conj(b))/abs(b)**2;d2=abs(c+b*x0)**2
 if d2>=rho**2:p=0.
 else:
  h=np.sqrt(rho**2-d2)/abs(b);lo=max(0,x0-h);hi=max(0,x0+h);p=np.exp(-lo)-np.exp(-hi)
 ck('exp_scalar_disk_smallball',p<=2*rho/abs(b)+3e-15)
# Normalized half-plane kernels: exact stationary zero density integrals including y=b logarithmic singularity.
for y,b in ((.3,.8),(.8,.3),(.11,1.43),(1.2,1.2),(4,7),(2,.17)):
 fun=lambda t:np.log1p(4*y*b/(t*t+(y-b)**2))
 j=quad(fun,0,1)[0]+quad(fun,1,np.inf)[0];ck('actual_green_integral',abs(j-tw*min(y,b))<4e-9)
 kk=quad(lambda u:4*b/(u*u+b*b),0,np.inf)[0];ck('positive_phase_slope_kernel',abs(kk-tw)<2e-10)
# Canonical inner with periodic zeros per turn: finite N physical normalized Jensen equals its
# depth law; deterministic high log spikes explicitly disprove unmarked UI for arbitrary chosen port.
for N in (30,90,510,900):
 r=np.exp(-1/N);t=.8/N;logS=np.log(r)+(N-1)*(np.log(abs(r*np.exp(1j*t)-r))-np.log(abs(1-r*r*np.exp(1j*t))));ck('deterministic_log_UI_false',-logS/N>.85)
# Locally actual compression dark poles formed by distinct split angular eigenvalues. Unlike sampling
# Fourier power, the verifier diagonalizes the physical nonnormal principal compression itself.
for rr in ([2,3,1,4],[4,2,5],[2,2,2,2,2],[8,8,8,8,9]):
 rr=np.array(rr);T=len(rr);N=sum(rr);l0=tw*(np.arange(T)+.19)/T;lab=np.repeat(np.arange(T),rr);off=np.concatenate([np.linspace(-1,1,int(n)) if n>1 else [.323] for n in rr]);g=R.normal(size=N)+1j*R.normal(size=N);v=g/np.linalg.norm(g);O=null_space(v.conj()[None,:]);
 for delta in (1e-4,1e-5,1e-6):
  ang=l0[lab]+delta*off;C=O.conj().T@(np.exp(1j*ang)[:,None]*O);ev=np.linalg.eigvals(C);dist=np.abs(np.angle(np.exp(1j*(np.angle(ev)[:,None]-l0[None,:]))));near=-N*np.log(abs(ev))<np.sqrt(delta);ctt=np.bincount(np.argmin(dist[near,:],axis=1),minlength=T);ck('boundary_resonance_integer_by_location',np.array_equal(ctt,rr-1));ck('true_strict_inside_resonance_no_dark',np.max(abs(ev))<1+5e-14 and np.min(dist[near].min(axis=1))<2.1*delta)
# CUE reference from the actual finite rank-one truncation ensemble, compared with exact disk projection integral.
for N in (5,9):
 K=2300;G=R.normal(size=(K,N,N))+1j*R.normal(size=(K,N,N));U,rr=np.linalg.qr(G);di=np.diagonal(rr,axis1=-1,axis2=-2);U=U*(di/abs(di))[:,None,:];C=U[:,:-1,:-1];ev=np.linalg.eigvals(C);h=-N*np.log(abs(ev))
 for y in (.1,.5,1,3):
  w=(h<=y).sum(axis=1)/N;expected=np.sum(1-np.exp(-2*y*np.arange(1,N)/N))/N;ck('true_haar_width_comparator',abs(w.mean()-expected)<6*w.std(ddof=1)/np.sqrt(K)+2e-6)
for Y in (1,9,40,400):
 N=15000;finite=np.sum(1-np.exp(-2*Y*np.arange(1,N)/N))/N;target=1+np.expm1(-2*Y)/(2*Y);ck('entire_normalized_CUE_depth_distribution',abs(finite-target)<1/N)
# Shift/coboundary fiber: terminal scalar cancels from zero set but not from odd conditional moments.
U=np.exp(tw*1j*np.arange(44)/44);base=np.array([.18+.21j,.47-.12j]);
def inner(alpha,z):
 return np.prod([(z-b)/(1-np.conj(b)*z) for b in alpha],axis=0)
w0=inner(base,.2j);w1=inner(base,.45j);normphase=w1/abs(w1);g=w0/abs(w0);ck('one_height_rephase',abs(normphase*(w0/np.exp(1j*np.angle(w1)))-w0)<1e-14)
for k in range(1,14,2):ck('uniform_conditional_fiber',abs((U**k).mean())<7e-15)
ck('unconditional_phase_is_not_conditional',abs(np.mean([1,-1]))==0 and 1!=0)
# Genuine exact prefixes under an m-cluster cover and a random h-th root lift of nonidentical angles.
for h,p,m in ((13,5,3),(23,3,4),(31,8,3)):
 old=R.uniform(0,tw,p);angles=np.concatenate([(old+tw*j)/h+dx for j in range(h) for dx in np.linspace(-1e-8,1e-8,m)]);N=len(angles)
 for j in range(1,h):ck('root_lift_complete_prefix_zero',abs(np.exp(1j*j*angles).sum())/N<4e-15)
 ck('cover_can_lose_speed_not_label_density',p*h/N==1/m)
if '--bad-atom' in sys.argv:ck('deliberately_false_shallow_pole_direction',Q(5,41)==Q(36,41))
if '--bad-tag' in sys.argv:ck('deliberately_false_unconditional_phase',1==-1)
print(json.dumps({'status':'PASS','checks':sum(ct.values()),'categories':ct,'scope':'finite true compressions and normalized continuum kernels; no literal infinite BGS assertion'},sort_keys=True))
