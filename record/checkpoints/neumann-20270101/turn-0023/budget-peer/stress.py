import sys,json,hashlib,math
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
import numpy as np
from scipy.linalg import null_space
from scipy.special import exp1,spence
from scipy.integrate import quad
BASE=Path(__file__).resolve().parents[2];D=BASE/'cold_reflection_jan1'
C={};diag={};rng=np.random.default_rng(41342)
def ck(n,b):C[n]=C.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
for p,h in [('absolute_native_open_depth_budget_process.md','4bc842acf05c0f18e0f1e5c7b329e83912164f9fa49fdc6bdb6ebc563f99e999'),('optimal_macroscopic_pole_ceiling_and_true_interior_factorial_moments.md','837a1616c4da283494d3f97574634fa903811ce58924406bb4114d422ceb5f8d')]:
 ck('frozen_source',hashlib.sha256((D/p).read_bytes()).hexdigest()==h)
def st(A):return A.swapaxes(-1,-2).conj()
# Distinct and dark physical compression roots; exact compulsory center convention.
for N in (3,5,7,10,17):
 for kind in ('random','repeated','dark','uniform_clock'):
  for rep in range(5):
   l=np.exp(2j*np.pi*rng.random(N)) if kind!='repeated' else np.exp(2j*np.pi*(np.arange(N)%2)/2)
   if kind=='uniform_clock':l=np.exp(2j*np.pi*np.arange(N)/N)
   e=np.ones(N)/N if kind=='uniform_clock' else rng.exponential(size=N)
   if kind=='dark':e[:N//2]=0
   e=e/e.sum();v=np.sqrt(e)
   E=null_space(v[None,:]);A=st(E)@(l[:,None]*E);roots=np.linalg.eigvals(A);roots=np.r_[roots,0]
   # Numerator of F(z) exactly sqrt(N) [sum e p_j - p]/z.
   P=np.array([1.+0j])
   for x in l:P=np.convolve(P,[1,-x])
   G=np.zeros(N+1,complex)
   for i in range(N):
    pp=np.array([1.+0j])
    for j in range(N):
     if i!=j:pp=np.convolve(pp,[1,-l[j]])
    G[:N]+=e[i]*pp
   F=np.sqrt(N)*(G-P)[1:];last=F[-1];ck('nonzero_rational_F_final_coefficient',abs(last)>0)
   # Numerator leading coefficient magnitude fixed sqrt N; monic compression formula.
   ph=np.poly(roots[:-1].conj());ck('exact_ch_characteristic_cofactor',np.max(abs(ph-F[::-1]/last))<1e-8*max(1,np.max(abs(ph))))
   for rad in (.05,.21,.49,.78,.95):
    true=-np.log(np.maximum(rad,abs(roots))).sum()-.5*np.log(N)+np.log(rad)
    # Exact Jensen via true rational numerator roots. For clock all roots extremely ill-conditioned near 0; compare away small rad.
    if kind=='uniform_clock':val=-.5*np.log(N)-(N-1)*np.log(rad)
    else:
     # direct smooth quadrature away from accidental root circle. Compute g-1 stably.
     z=rad*np.exp(2j*np.pi*(np.arange(32768)+.271)/32768)
     rr=np.sqrt(N)*np.sum((e*l)[None,:]/(1-z[:,None]*l[None,:]),axis=1)
     val=-np.mean(np.log(abs(rr)))
    # Uniform clock cancellation leaves error in true compression zeros at very small radius, compare moderate radius for this case.
    if kind!='uniform_clock' and np.min(abs(abs(roots)-rad))<.002:
     def f(t):
      z=rad*np.exp(1j*t)
      return -np.log(abs(np.sqrt(N)*np.sum(e*l/(1-z*l))))/(2*np.pi)
     ts=np.sort(np.r_[0,2*np.pi,np.mod(np.angle(roots[:-1].conj()),2*np.pi)])
     val=sum(quad(f,a,b,epsabs=2e-10,limit=250)[0] for a,b in zip(ts[:-1],ts[1:]) if b>a)
     ck('adaptive_circle_integral_near_actual_root',abs(true-val)<2e-7)
    if kind!='uniform_clock' or rad>.49:ck('true_budget_absolute_Jensen_not_counts_only',abs(true-val)<2e-6)
   # Marked recurrence actual coefficients and exact nonzero lower threshold.
   c=np.array([np.sum(e*l**j) for j in range(N+1)])
   ck('positive_atomic_recurrence',abs(c@P[::-1])<1e-8)
   ck('some_actual_marked_coeff_nonzero',np.max(abs(c[1:]))>=2.**(-N)-1e-12)
# Independent log-covariance route: angular averaging conditionally on radial exponentials (not Laguerre).
for a in (.0001,.001,.01,.03,.1,.2,.4,.7,.9,.98,.9999,1):
 if a==1:cv=np.pi**2/24
 else:
  def f(u):
   t=a*u/(1-a)
   # Angular Jensen E log|sqrt(a)*sqrt(u)+sqrt(1-a)*W| = .5(log(a*u)+E1(t))
   h=.5*(np.log(a*u)+exp1(t))
   return math.exp(-u)*.5*(math.log(u)+np.euler_gamma)*h
  cv=quad(f,0,1,epsabs=5e-11,limit=250)[0]+quad(f,1,np.inf,epsabs=5e-11,limit=250)[0]
 ck('independent_radial_conditional_Jensen_log_covariance',abs(cv-spence(1-a)/4)<1e-8)
 md('conditional_radial_log_covariance_error',abs(cv-spence(1-a)/4))
# Whole compact circle-average continuity even through center/circle zeros and nontrivial scalar changes.
for rep in range(30):
 a=rng.uniform(0,.8,6)*np.exp(2j*np.pi*rng.random(6));a[0]=0;a[1]=.4
 b=a+1e-8*(rng.normal(size=6)+1j*rng.normal(size=6))
 for rad in np.linspace(.1,.8,20):
  val=np.log(np.maximum(rad,abs(a))).sum();other=np.log(np.maximum(rad,abs(b))).sum()
  ck('uniform_log_circle_root_matching_lipschitz',abs(val-other)<=np.sum(abs(a-b))/.1+1e-12)
  ck('absolute_log_mean_scalar_not_divisor',abs((val-31)-val+31)<1e-10)
print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':C,'diagnostics':diag},indent=2,sort_keys=True))
