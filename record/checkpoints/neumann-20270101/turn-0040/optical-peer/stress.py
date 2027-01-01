import sys,json,hashlib,math
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
import numpy as np
from scipy.linalg import null_space
from scipy.integrate import quad
BASE=Path(__file__).resolve().parents[2];D=BASE/'cold_reflection_jan1';rng=np.random.default_rng(41301);C={};diag={}
def ck(n,b):C[n]=C.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
for p,h in [('mesoscopic_single_transmission_density_census_and_joint_native_hard_aperture.md','0c71d37bb578f962ba07a55b7158d59b2264ef33a2c10a50c3ed8ed409672e3f'),('exact_native_trace_prefix_optical_transition_scope.md','de68e07391b7faf55fa1e8af477459e0a9ce2c750022a9c9a473fb1ebe83a522')]:
 ck('frozen_source',hashlib.sha256((D/p).read_bytes()).hexdigest()==h)
def st(A):return A.swapaxes(-1,-2).conj()
def P(s):return (s-1)**2/((1+s)*(1+2*s))
def L(w):return abs(1-w)**2*(1-abs(w)**2)
def f(q,t):return 1/(1-q*np.exp(-1j*t))
# Arbitrary deterministic arrays incl strong nonflat scalar field, repeated, and vacuum.
for N in (11,23,41,97):
 for kind in ('random','clock','cluster','onepoint'):
  if kind=='clock':t=2*np.pi*np.arange(N)/N
  elif kind=='cluster':t=.1*rng.normal(size=N)
  elif kind=='onepoint':t=np.zeros(N)
  else:t=rng.uniform(0,2*np.pi,N)
  for h in (.2,.06,.02):
   theta=2*np.pi*(np.arange(16384)+.171)/16384
   g=np.mean(f(np.exp(-h+1j*theta[:,None]),t),axis=1);w=1-1/g;LL=L(w)
   ck('positive_real_part_actual_resolvent',np.min(g.real)>=.5-1e-12)
   ck('exact_angular_analytic_Schur_mean',abs(w.mean())<1e-8)
   ck('optical_variance_positive_algebraic_identity',np.max(abs((2*g.real-1)/abs(g)**4-LL))<1e-10)
   ck('positive_rigidity_exact_holomorphic_closure',np.max(abs(1-LL-2*(1-abs(w)**2)*w.real-abs(w)**4))<1e-11)
   B=P(LL).mean();ck('actual_finite_optical_density_bound',np.mean(abs(w)**4)<=8*np.sqrt(45*B)+540*B+1e-8)
   # Independent exact Laplace transform conditional Exp for each sample of genuine w.
   for v in LL[::2048]:
    e=.5-4/(1+v)+4.5/(1+2*v);ck('optical_two_Laplace_P_exact',abs(e-P(v))<1e-12)
   for center in (.01,.37,1.35):
    q=np.exp(1j*center-h);p=np.exp(1j*center-.8*h+1j*.3*h);a=f(q,t);b=f(p,t);ga,gb=a.mean(),b.mean()
    ck('true_cross_scale_balanced_product',abs(np.mean(a*b.conj())-(ga+gb.conjugate()-1)/(1-q*p.conjugate()))<1e-8)
    ck('true_cross_scale_unbalanced_product',abs(np.mean(a*b)-(q*ga-p*gb)/(q-p))<1e-8)
    # True rank-d hard compression determinant identity for a nontrivial random frame.
    for d in (2,3):
     E=np.linalg.qr(rng.normal(size=(N,d))+1j*rng.normal(size=(N,d)))[0];Q=null_space(st(E));U=np.exp(1j*t)
     B=st(Q)@(U[:,None]*Q);G=st(E)@(a[:,None]*E);S=np.eye(d)-np.linalg.inv(G)
     ref=q**d*np.prod(U.conj())*np.linalg.det(B-q*np.eye(N-d))/np.linalg.det(np.eye(N-d)-q*st(B))
     ck('true_hard_compression_determinant_orientation',abs(np.linalg.det(S)-ref)<1e-8)
# Genuine cross-scale and far-angle normalized variance independent innovations (finite kernel diagnostic).
N=8191;t=2*np.pi*np.arange(N)/N;h1=.03
for ratio in (1,.3,.1,.03,.01):
 h2=ratio*h1
 for angle in (.0,.2,.9):
  q=np.exp(-h1+.1j*h1);p=np.exp(-h2+1j*(angle+.4*h2));a=f(q,t);b=f(p,t)
  bal=np.sqrt(h1*h2)*np.mean((a-a.mean())*(b-b.mean()).conj())
  gq=1/(1-q**N);gp=1/(1-p**N)
  v=np.sqrt(h1*h2)*((gq+gp.conjugate()-1)/(1-q*p.conjugate())-gq*gp.conjugate())
  ck('mixed_window_actual_geometric_mean_scaling',abs(bal-v)<1e-10)
  if N*min(h1,h2)>12:
   ref=np.sqrt(h1*h2)*(1/(1-q*p.conjugate())-1)
   ck('mixed_window_continuum_when_grid_mesh_resolved',abs(bal-ref)<1e-5)
  if ratio<1 and angle==0:ck('widely_separated_scale_cross_covariance',abs(bal)<=2*np.sqrt(ratio))
  if angle>0:ck('separated_angle_cross_covariance',abs(bal)<=4*np.sqrt(h1*h2)/angle)
# Direct periodic angular logarithmic L1 transport cost. Nonlinear geometry includes displacement≫h.
for h in (.4,.1,.01,.001):
 for u in (1e-5,1e-3,.02,.2,1.6):
  def z(t):return abs(1/(1-np.exp(-h+1j*t))-1/(1-np.exp(-h+1j*(t-u))))
  anchors=sorted({-np.pi,-.01,0.,min(u,np.pi),np.pi})
  integ=sum(quad(z,a,b,epsabs=2e-8,limit=250)[0] for a,b in zip(anchors[:-1],anchors[1:]) if b>a)/(2*np.pi)
  ck('true_angular_log_transport_bound',integ<=5*np.log1p(u/h)+1e-9)
  md('worst_log_transport_ratio',integ/np.log1p(u/h))
# Separate finite exact bare layer mean-square bound by Minkowski, no false layer independence.
for n in (1,2,3):
 N=41**n;d0=41/5;T=N//41*5
 for Y in (1.3,4.,17.,53.,200.):
  if Y>=N:continue
  layers=[(T//41**j,8*(T//41**j)/N,.13*j) for j in range(n)]+[(1,1/N,.2)]
  expected=sum(rho/np.sqrt(np.expm1(2*Y*m/N)) for m,rho,ph in layers);vv=0j
  # Exact common-angle Fourier Parseval; no finite angle quadrature alias, no independent layers.
  for m,rho,ph in layers:
   for k,sig,psi in layers:
    g=math.gcd(m,k);a=k//g;b=m//g
    logv=-Y*(a*m+b*k)/N+1j*(a*ph-b*psi)
    vv+=rho*sig*np.exp(logv)/(-np.expm1(logv))
  ck('correlated_layer_covariance_real_positive',abs(vv.imag)<1e-10 and vv.real>=0)
  val=np.sqrt(Y*vv.real);ck('actual_correlated_arithmetic_layers_minkowski',val<=np.sqrt(Y)*expected+1e-9)
# Direct transition formula F(a) and jitter stability away old teeth at hk→0,
# no exact fitting reconstructed in these finite controls.
for a in (0.,.01,.1,.5,1.,2.,5.,12.):
 r=np.exp(-a);A=1-r**4;B=2*r*(1-r*r)
 cf=.5-4/np.sqrt((1+A)**2-B*B)+4.5/np.sqrt((1+2*A)**2-4*B*B)
 real=quad(lambda x:P(A-B*np.cos(x)),0,2*np.pi,epsabs=1e-12)[0]/(2*np.pi)
 ck('direct_optical_transition_integral',abs(cf-real)<1e-12)
 ck('strict_finite_scale_transition_positive',real>0)
for k in (7,15,29):
 N=100*k+1;counts=np.full(k,100);counts[0]+=1
 t=2*np.pi*np.arange(k)/k;old=np.repeat(t,counts);delta=1e-5/k
 moved=old+rng.uniform(-delta,delta,size=N);h=delta/100 # jitters≫h
 for th in np.linspace(.27,5.9,30):
  dist=np.min(abs(np.angle(np.exp(1j*(th-t)))))
  if dist<.1/k:continue
  q=np.exp(-h+1j*th);gm=f(q,moved).mean();gi=f(q,t).mean()
  ck('subcritical_jitter_stability_good_origins',abs((1-1/gm)-(1-1/gi))<=1000*(k*delta+k*np.log(2*k)/N))
print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':C,'diagnostics':diag},indent=2,sort_keys=True))
