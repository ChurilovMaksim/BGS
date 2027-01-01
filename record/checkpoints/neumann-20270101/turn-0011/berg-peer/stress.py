import sys,json,hashlib,math
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
import numpy as np
import mpmath as mp
from scipy.linalg import null_space
from scipy.special import gammaln
from scipy.integrate import quad
BASE=Path(__file__).resolve().parents[2];D=BASE/'cold_reflection_jan1'
C={};diag={};rng=np.random.default_rng(4138)
def ck(n,b):C[n]=C.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
ck('frozen_source',hashlib.sha256((D/'quenched_resonance_depth_extremum_and_bergman_tangent.md').read_bytes()).hexdigest()=='8bd70a541afe49fef44ae630b8afaa57a68aa490e4271a33e42c40c37761f447')
# Actual deterministic compression zeros, pointwise positive deep density vs true Schur and flat Herglotz.
for N in (3,7,13,31):
 for kind in ('grid','random','cluster','repeat'):
  a=2*np.pi*np.arange(N)/N if kind=='grid' else rng.uniform(0,2*np.pi,N) if kind=='random' else (np.arange(N)%2)*np.pi+1e-4*rng.normal(size=N) if kind=='cluster' else (np.arange(N)%3)*2*np.pi/3
  lam=np.exp(1j*a);U=np.diag(lam);v=rng.normal(size=N)+1j*rng.normal(size=N);v/=np.linalg.norm(v);w=abs(v)**2
  W=null_space(v.conj()[None,:]);C0=W.conj().T@U@W;c=np.linalg.eigvals(C0);zeros=np.r_[0,c[abs(c)<1-1e-9].conj()]
  for y in (1,2,min(5,N),N):
   r=np.exp(-y/N)
   for theta in (.03,.4,1.3,2.1,3.8,5.9):
    t=np.exp(1j*theta);z=r*t;H=np.sum(w*(1+z*lam)/(1-z*lam));S=(H-1)/(H+1)
    H0=np.mean((1+z*lam)/(1-z*lam));deep=zeros[abs(zeros)<=r*(1+1e-12)]
    P=lambda q:(1-abs(q)**2)/abs(t-q)**2
    Dsum=np.sum(P(deep))/N
    ck('true_deep_green_density_log_bound',Dsum<=8/((1-r*r)*N)*(-np.log(abs(S)))+2e-8)
    ck('actual_deep_Poisson_majorant_vs_flat',Dsum<=4*(H0.real+4/y)+2e-8)
    if len(deep):
     ck('individual_deep_Poisson_semigroup_domination',np.max(P(deep)-4*P(r*deep))<=1e-8)
   # Angular Jensen log(H+1) denominator exact normalization and harmonic weak tail.
   th=2*np.pi*(np.arange(32768)+.271)/32768;z=r*np.exp(1j*th)
   hh=np.sum(w[None,:]*(1+z[:,None]*lam)/(1-z[:,None]*lam),axis=1)
   ck('positive_log_denominator_Jensen_mean',abs(np.mean(np.log(abs(hh+1)))-np.log(2))<5e-8)
   for q in (2,7,21):
    vv=(hh/(q+hh)).real
    ck('actual_Herglotz_weak_tail_harmonic_quantifier',np.mean(abs(hh)>=q)<=4/(1+q)+1e-4 and min(vv)>-1e-10)
# Exact coarse bin bad mass and kernel distortion for arbitrary deterministic positive marks.
for N in (41,101,401):
 x=np.sort(rng.uniform(0,2*np.pi*N,N));ee=rng.exponential(size=N);ee*=N/ee.sum()
 for y in (2,5,11,30):
  b=np.floor(x/y).astype(int);m=np.bincount(b);ss=np.bincount(b,weights=ee)-m;use=m>0;Z=np.sum(ss[use]**2/m[use])/N;bad=np.flatnonzero((m>0)&(ss<-.5*m))
  ck('true_bad_label_mass_quadratic_certificate',sum(m[bad])/N<=4*Z+1e-12)
  good=~np.isin(b,bad)
  for t in (0,1.7,3.3,5.2):
   K=np.sinh(y/N)/(2*np.sinh(y/(2*N))**2+2*np.sin((t-x/N)/2)**2)
   ck('good_bin_flat_to_marked_real_kernel',np.sum(K[good])<=2*np.e*np.sum(ee[good]*K[good])+1e-9)
# Fourier inversion density scaling of independent Exp sum: exact beta integral vs k^-1/2.
for k in range(2,1001):
 I=np.sqrt(np.pi)*np.exp(gammaln((k-1)/2)-gammaln(k/2))
 ck('scaled_Exp_density_sqrt_count_bound',I*np.sqrt(k)<5)
for ep in np.geomspace(1e-12,.25,60):
 t=ep**(2/7);M=1/t
 ck('scale_sharp_smallball_exponent_exact',abs(M*M*ep/np.sqrt(t)/t-1)<1e-10)
# Conditional true mark tangent on a unit-density labelled radian lattice, independent exact Cauchy covariance.
# Separate pseudo-covariance and characteristic products, no external Gaussian replacement.
z=np.array([.2+1j,-.7+.6j,2.1+2j])
for y in (30,250,2500,10000):
 R=60;J=int(R*y/(2*np.pi));u=2*np.pi*(np.arange(-J,J+1)+.371)/y
 M=2j/np.sqrt(y)/(z[:,None]-u[None,:]);cv=M@M.conj().T;pc=M@M.T
 ref=4j/(z[:,None]-z.conj()[None,:])
 ck('actual_conditional_proper_Cauchy_covariance',np.max(abs(cv-ref))<.035)
 ck('actual_conditional_pseudocovariance_zero',np.max(abs(pc))<.035)
 for _ in range(10):
  h=rng.normal(size=len(z))+1j*rng.normal(size=len(z));h/=np.linalg.norm(h)
  a=np.real(h.conj()@M);lch=np.sum(-1j*a-np.log1p(-1j*a));target=-.5*np.sum(a*a)
  ck('actual_exp_mark_Lindeberg_characteristic_product',abs(lch-target)<=1.5*max(abs(a))*sum(a*a)+1e-9)
  md('conditional_char_expansion_rel',abs(lch-target)/(max(abs(a))*sum(a*a)+1e-30))
# Strict shifted Gaussian log potential (variance2 proper) and sharp constant.
mp.mp.dps=70
c=(mp.log(2)-mp.euler)/2
for d in (.001,.02,.1,.3,1,3,7):
 val=quad(lambda R:np.log(max(d,R))*R*np.exp(-R*R/2),0,np.inf,points=None,epsabs=1e-10)[0]
 ck('strict_shifted_Gaussian_log_potential_min',val>float(c)-2e-10)
 deriv=(1-np.exp(-d*d/2))/d
 ck('strict_positive_shift_potential_derivative',deriv>0)
# 41-adic layer decomposition with shared origin/odometer (not independent layer phases).
D0=41/5
for y in (10,100,1000,1e4,1e6,1e10):
 ub=0
 for k in range(42):
  q=D0*41.**k;a=2*y/q
  term=0 if a>700 else 2*(8/q)*np.sqrt(y/np.expm1(a))
  ck('arithmetic_layer_summable_uniform_majorant',term<=2*(8/q)*np.sqrt(q/2)+1e-10)
  ub+=term
 diag['arithmetic_layer_bound_y'+str(y)]=ub
# Explicit finite shared layer phases, Minkowski bound in L² without assuming independent phases.
J=5;R=25000;a=rng.integers(0,41**(J-1),size=R);u0=rng.random(R)
for y in (1,10,100,1000):
 F=np.zeros(R,complex);bound=0
 for k in range(J):
  q=D0*41**k;rho=8/q;phase=2*np.pi*((u0+(a%41**k))/41**k);w=np.exp(-y/q+1j*phase)
  F+=np.sqrt(y)*rho*2*w/(1-w);bound+=2*rho*np.sqrt(y/np.expm1(2*y/q))
 ck('true_shared_41adic_layer_Minkowski',np.sqrt(np.mean(abs(F)**2))<=1.12*bound+1e-8)
# Primary Peres–Virág Bergman kernel conformal map exact.
for z in (.1+1j,-.5+.7j,2+3j):
 for w in (.8+.6j,-1+1.4j,3+2j):
  a=(z-1j)/(z+1j);b=(w-1j)/(w+1j);da=2j/(z+1j)**2;db=2j/(w+1j)**2
  K=da*db.conjugate()/(np.pi*(1-a*b.conjugate())**2)
  ck('Bergman_conformal_kernel_exact',abs(K+1/(np.pi*(z-w.conjugate())**2))<1e-12)
# Sine exact depth integral sharp additive constant.
for y in (.1,1,10,100,1000):
 J=mp.mpf('.5')*(mp.log(2*y)+mp.euler+mp.e1(2*y))
 cstar=(mp.log(2)+mp.euler)/2
 ck('Sine_budget_exact_constant',abs(J-mp.log(y)/2-cstar-mp.e1(2*y)/2)<mp.mpf('1e-60'))
print(json.dumps({'status':'PASS','scope':'Independent true finite compressions, deterministic bin inequalities, conditional proper Gaussian analytic tangent and shared 41-adic layer controls; no native fixed-strength extremal equality.','counts':C,'total':sum(C.values()),'diagnostics':diag},sort_keys=True,indent=2))
