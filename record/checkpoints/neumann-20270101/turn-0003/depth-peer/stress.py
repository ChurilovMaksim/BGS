import sys,json,hashlib,math
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from scipy.linalg import null_space
from scipy.integrate import quad
BASE=Path(__file__).resolve().parents[2];D=BASE/'cold_reflection_jan1'
C={};diag={};rng=np.random.default_rng(41367)
def ck(n,b):C[n]=C.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
ck('frozen_source',hashlib.sha256((D/'true_resonance_depth_census_and_last_passive_phase.md').read_bytes()).hexdigest()=='d67a608252913226118e9e5294890cd3f94377468bfbc786cc656903da67df13')
# Exact geometry of the chosen-label small-ball conditional coefficient and disk-line length.
for N in (2,7,41,131):
 for y in (.03,.4,1,N/2,N):
  for eps in (1e-8,1e-4,.015,.2):
   R=np.sqrt(y/eps)
   for t in (0,min(R,np.pi*N)*.1,min(R,np.pi*N)*.91):
    z=np.exp((-y+1j*t)/N);b=2*z/(1-z)
    ck('true_near_label_coefficient_bound',abs(b)>=2*N/(3*(y+R)))
    others=complex(rng.normal(),rng.normal())*N*eps*4
    rad=6*N*eps;B=others/b
    disc=(rad/abs(b))**2-B.imag**2
    if disc>=0:
     lo=max(0,-B.real-np.sqrt(disc));hi=max(0,-B.real+np.sqrt(disc))
     ck('exact_conditional_Exp_disk_line_interval',hi-lo<=12*N*eps/abs(b)+1e-12 and math.exp(-lo)-math.exp(-hi)<=hi-lo+1e-12)
# Far Poisson tail actual integral after uniform origin; stable denominator.
def pk(t,N,b):return np.sinh(b/N)/(np.cosh(b/N)-np.cos(t/N))
for N in (2,11,41,1001):
 for y in (.001,.1,1,N/3,N):
  for R in (.003,.1,1,3,math.pi*N/2):
   if R>=math.pi*N:continue
   v=quad(lambda t:np.sinh(y/N)/(2*np.sinh(y/(2*N))**2+2*np.sin(t/(2*N))**2),R,np.pi*N,epsabs=1e-10,limit=300)[0]/(np.pi*N)
   ck('actual_uniform_origin_far_Herglotz_tail',v<=2*y/R+1e-9)
for y in (.001,.01,.3,1,7,30,100,10**6):
 U=math.log1p(y)+2*math.log(76)+math.log(5)
 v=U+36*y*math.exp(-U)+80*math.sqrt(y)*math.exp(-U/2)
 ck('explicit_log_uniform_bound',v<math.log1p(y)+13)
# Genuine independently Haar port on deterministic spectra with exact multiplicities;
# direct compression eigenvalues, factorization and numerical Jensen angular integral.
for N in (3,5,9,13):
 for kind in ('grid','random','cluster','repeated','all_equal'):
  if kind=='grid':a=2*np.pi*np.arange(N)/N
  elif kind=='random':a=np.sort(rng.uniform(0,2*np.pi,N))
  elif kind=='cluster':a=2*np.pi*(np.arange(N)%2)/2+rng.uniform(-.002,.002,N)
  elif kind=='repeated':a=2*np.pi*(np.arange(N)%3)/3
  else:a=np.zeros(N)
  lam=np.exp(1j*a);U=np.diag(lam)
  for rep in range(2):
   v=rng.normal(size=N)+1j*rng.normal(size=N);v/=np.linalg.norm(v);w=abs(v)**2
   W=null_space(v.conj()[None,:]);comp=W.conj().T@U@W;c=np.linalg.eigvals(comp)
   # Actual dark compression eigenvalues numerically unit radius, remove factors (modulus1 constant).
   active=c[abs(c)<1-1e-9];dark=len(c)-len(active)
   depths=-N*np.log(np.maximum(abs(c),1e-300));depths[abs(c)>1-1e-8]=0
   depth=np.r_[depths,np.inf]
   def S(z):return 1-1/np.sum(w/(1-z*lam),axis=-1) if np.ndim(z)==0 else 1-1/np.sum(w[None,:]/(1-z[:,None]*lam[None,:]),axis=1)
   phase=None
   for z in (.17+.11j,-.29j,.3+.2j,-.7+.1j):
    fac=z*np.prod((z-active.conj())/(1-active*z));ss=S(z);ratio=ss/fac
    ck('actual_compression_Blaschke_modulus_factor',abs(abs(ratio)-1)<5e-8)
    if phase is None:phase=ratio
    else:ck('actual_Blaschke_missing_phase_is_one_constant',abs(ratio-phase)<2e-7)
   for y in (.2,1.3,4.2,N):
    r=np.exp(-y/N)
    if len(active) and min(abs(-N*np.log(np.maximum(abs(active),1e-300))-y))<.035:continue
    th=2*np.pi*(np.arange(32768)+.271)/32768
    val=-np.mean(np.log(abs(S(r*np.exp(1j*th)))))
    expected=np.mean(np.minimum(y,depth))
    ck('actual_Jensen_compression_depths_dark_and_central',abs(val-expected)<3e-7)
    md('Jensen_max_abs_error',abs(val-expected))
   if kind=='all_equal':ck('all_dark_except_one_obligatory_depth',dark==N-1 and len(active)==0)
# Actual Haar-port small-ball sample on adversarial deterministic configurations, not CUE replacement.
for N in (3,11,41):
 for kind in ('repeat','cluster','grid'):
  a=2*np.pi*(np.arange(N)%2)/2 if kind=='repeat' else (np.arange(N)%3)*2*np.pi/3+1e-4*rng.normal(size=N) if kind=='cluster' else np.arange(N)*2*np.pi/N
  lam=np.exp(1j*a);R=12000;G=rng.exponential(size=(R,N));w=G/G.sum(axis=1,keepdims=True);th=rng.uniform(0,2*np.pi,size=R)
  for y in (.01,.3,1):
   z=np.exp(-y/N+1j*th);H=np.sum(w*(1+z[:,None]*lam)/(1-z[:,None]*lam),axis=1);S=(H-1)/(H+1)
   for eps in (1e-6,1e-4,.001):
    p=np.mean(abs(S)<=eps);ub=min(1,36*eps*y+40*np.sqrt(eps*y))
    ck('actual_Haar_port_small_ball_finite_stress',p<=ub+.002)
# Stationary zero-count kernel integrals and boundary phase speed; independent stable positive quadratures.
for y in (.03,.2,1,4,20):
 for b in (.01,.1,.4,1,3,20,y):
  I=quad(lambda a:.5*np.log1p(4*y*b/(a*a+(y-b)**2)),0,np.inf,epsabs=5e-9,limit=250)[0]*2
  J=quad(lambda a:2*b/(a*a+b*b),0,np.inf,epsabs=1e-10)[0]*2
  ck('Campbell_log_Blaschke_min_kernel',abs(I-2*np.pi*min(y,b))<1e-7)
  ck('Campbell_boundary_speed_kernel',abs(J-2*np.pi)<1e-8)
# True periodic Poisson kernels: shallow collapse as atom tested by smooth window, deep log derivative.
for N in (41,131,1001):
 for b in (.001,.01,.1,1,5,1000):
  if b/N>600:continue
  t=np.linspace(-np.pi*N,np.pi*N,1000,endpoint=False)+.007
  # derivative exact maximum bound; use tanh-scaled form for close radius.
  denom=2*np.sinh(b/(2*N))**2+2*np.sin(t/(2*N))**2
  slope=abs(np.sin(t/N)/(N*denom))
  ck('true_deep_Poisson_log_Lipschitz',max(slope)<=1/(N*np.sinh(b/N))+2e-10 and max(slope)<=1/b+1e-10)
 for b in (.0001,.001,.01,.1):
  # Smooth positional compact test with x=0, compare shallow limit to mass1.
  P=lambda t:np.sinh(b/N)/(2*np.pi*N*(2*np.sinh(b/(2*N))**2+2*np.sin(t/(2*N))**2))
  I=quad(lambda t:(1-t*t/4)**2*P(t),-2,2,points=[0],epsabs=2e-9,limit=300)[0]
  ck('shallow_normalized_depth_concentrates_local_atom',I>1-2*b-1e-5 and I<=1+1e-6)
# Genuine CUE monomial radial depth finite expectation, not singular-value substitution.
for N in (5,11,101,3001):
 for y in (.03,.2,1,3,8):
  j=np.arange(1,N);exact=np.sum(-np.expm1(-2*y*j/N))/N
  limit=1-(-np.expm1(-2*y))/(2*y)
  ck('CUE_depth_CDF_Riemann_error',abs(exact-limit)<2/N)
# Conditional phase vs unconditional: two different zero sets with opposite biased phase,
# marginal first odd coefficient zero yet conditional odd not zero.
# Finite dictionary of phase laws: uniform marginal over all 8 roots, conditioned on even/odd? make each conditioned subset adjacent.
ph=np.exp(2j*np.pi*(np.arange(8)+.3)/8)
ck('unconditional_phase_uniform_but_conditional_odd_nonzero',abs(np.mean(ph))<1e-12 and abs(np.mean(ph[:4]))>.5)
for j in range(8):
 theta=np.exp(1j*.31*j);law=np.array([theta,-theta])
 for k in range(1,12,2):ck('conditional_sign_pair_all_odd_zero',abs(np.mean(law**k))<1e-12)
# Exact root-of-unity periodic lifting prefix survives nonzero common microscopic splitting.
for H,m,p in ((5,3,4),(7,5,2),(11,4,5)):
 base=np.sort(rng.uniform(0,2*np.pi,p));a=np.array([(b+2*np.pi*h)/H+eps for b in base for h in range(H) for eps in np.linspace(-1e-7,1e-7,m)])
 for j in range(1,H):ck('genuine_split_lift_short_trace_prefix_zero',abs(np.sum(np.exp(1j*j*a)))<1e-9)
 ck('simple_split_lift_not_equal_to_repeated_count',len(np.unique(np.round(a,13)))==len(a))
print(json.dumps({'status':'PASS','scope':'Independent actual finite Haar compression Jensen/positive depth kernels and conditional phase controls, no proof of native no-shallow criterion.','counts':C,'total':sum(C.values()),'diagnostics':diag},sort_keys=True,indent=2))
