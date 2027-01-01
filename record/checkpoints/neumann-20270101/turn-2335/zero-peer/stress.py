import sys,json,hashlib,math,itertools
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
import mpmath as mp
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import comb as fcomb
from math import comb
BASE=Path(__file__).resolve().parents[2]
src=BASE/'cold_reflection_jan1/zero_clock_true_density_and_all_coherent_return_orders.md'
C={};diag={}; rng=np.random.default_rng(413642)
def ck(n,b):C[n]=C.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
ck('exact_frozen_source',hashlib.sha256(src.read_bytes()).hexdigest()=='642bd09cce62c7543327d2056f67e30bc36dde297347ef278b39e34a8c3046e1')
def choose(n,k):return comb(n,k) if 0<=k<=n else 0
def B(N,l,k):return Q(comb(l,k),comb(l+N-1,k)) if l>=k else Q(0)
# Independent Jacobi-Trudi hook expression in complete and elementary polynomials.
def H(N,a):return [choose(N-2+a-j,a-j) for j in range(a+1)]
def E(N,b):return [choose(N-1,b),choose(N-1,b-1)] if b else [1]
def hook(N,a,b):
 out=[0]*(a+b+1)
 for e in range(b+1):
  for i,u in enumerate(H(N,a+e)):
   for j,v in enumerate(E(N,b-e)):
    out[i+j]+=(-1)**e*u*v
 return out
for N in range(2,10):
 for m in range(1,20):
  rr=[hook(N,m-b,b) for b in range(min(m,N))]
  cc=[sum(row) for row in rr]
  for a,row,dim in zip(range(m,m-len(rr),-1),rr,cc):
   ck('positive_Jacobi_Trudi_coefficients',min(row)>=0 and dim>0)
   for k in range(1,m+1):
    ck('independent_Jacobi_Trudi_reduced_hook',Q(row[k],dim)==Q(m,k)*(B(N,a,k)-B(N,a-1,k)))
  for k in range(1,m+1):
   exact=sum(Q(row[k],dim) for row,dim in zip(rr,cc))*Q(k,m)**2
   ck('same_phase_exact_all_order_mass',exact==Q(k,m)*(B(N,m,k)-B(N,max(0,m-N),k)))
# Arbitrarily unbalanced huge clock schedules; log gamma, no iterating k, use 160 digits.
mp.mp.dps=160
def LB(N,l,k):
 return mp.loggamma(l+1)-mp.loggamma(l-k+1)+mp.loggamma(l+N-k)-mp.loggamma(l+N)
for N,k in ((10**5,10**40),(10**40,10**5),(10**30,10**30),(2*10**7,10**12),(10**12,2*10**7),(10**9,10**9)):
 for ur in (Q(1,10),Q(1,5),Q(1,2),Q(1),Q(3),Q(10),Q(100)):
  m=N*k*ur.numerator//ur.denominator;u=mp.mpf(m)/(N*k)
  L,R=LB(N,m,k),LB(N,m-N,k)
  mass=(mp.mpf(k)/m)*mp.exp(L)*(-mp.expm1(R-L))
  ref=mp.exp(-1/u)/u**3
  err=abs(N*k*mass/ref-1)
  ck('all_joint_clock_rates_loggamma',err<600*(mp.mpf(1)/N+mp.mpf(1)/k))
  md('joint_rate_relative_normalized_error',err/(mp.mpf(1)/N+mp.mpf(1)/k))
# Independent beta inverse clipped and full mass/mean identities.
for N in (2,3,7,17,41,83,101):
 for s in (0,.01,.3,1,2,7,N/2,N,N+9):
  a=min(s/N,1); ex=1-(1-a)**N
  val=0.
  if a>0:val+=quad(lambda x:N*(N-1)*x*(1-x)**(N-2),0,a,epsabs=1e-12)[0]
  if a<1:val+=quad(lambda x:N*(N-1)*(s/N)*(1-x)**(N-2),a,1,epsabs=1e-12)[0]
  ck('direct_size_biased_beta_clipping',abs(val-ex)<2e-12)
# Whole phase pullback: directly solve scalar cotangent for each q on every active gap,
# and compare its Jacobian to transformed spectral residues; check nonuniform marks.
def cotdata(theta,x,w,N):
 t=(theta-x)/2
 C=1/np.tan(t)
 L=C@w
 D=((1+C*C)@w)/(1+L*L)
 S=(1j*L-1)/(1j*L+1)
 return S,D/N
for N in (2,5,11,23):
 for m in (1,max(1,N//2),N):
  x=np.sort(rng.uniform(0,2*np.pi,m));w=rng.exponential(size=m);w/=sum(w)
  for alpha in (.13,.7,1.3,2.4,4.2,5.9):
   q=np.exp(1j*alpha); target=-1/np.tan(alpha/2)
   suminv=0.
   for j in range(m):
    lo=x[j]+1e-10;hi=(x[j+1] if j+1<m else x[0]+2*np.pi)-1e-10
    f=lambda t:(1/np.tan((t-x)/2))@w-target
    t=brentq(f,lo,hi,xtol=5e-15)
    A,D=cotdata(t,x,w,N)
    ck('exact_phase_pullback_root',abs(q*A-1)<2e-9)
    ww=1/(N*D);suminv+=ww
    # Residue from radial analytic approach, no eigenvalue differentiation.
    r=1-1e-8; HH=np.sum(w*(1+r*np.exp(1j*(t-x)))/(1-r*np.exp(1j*(t-x))))
    SG=(HH-1)/(HH+1);gg=1/(1-q*SG)
    ck('physical_pullback_residue',abs((1-r)*gg-ww)<3e-7)
   ck('phase_pullback_residues_total',abs(suminv-1)<2e-9)
# Real marked PV Abel + imaginary density; same infinite lattice approximants with independent Exp marks.
# Choose broad cutoffs, test the exact deterministic cotangent component separately from centered fluctuations.
R=300000
j=np.arange(-R,R+1,dtype=float);expmarks=rng.exponential(size=len(j));off=.371
for lam,gauge in ((.31,-.5),(1,0),(1,.71),(1.69,.13),(2.3,-1.7)):
 x=(j+off)/lam
 for y in (70,330,1600,2000):
  G=np.sum(expmarks/(1j*y-x))
  # Error from radial finite cutoff and variance of weighted independent terms, no artificial deterministic means.
  tail=2*y*lam**2/R; var=np.sum(1/(x*x+y*y))
  ck('positive_height_marked_density',abs(G.imag+np.pi*lam)<7*np.sqrt(var)+2*tail)
  ck('Abel_real_marked_PV_tends_zero',abs(G.real)<7*np.sqrt(var)+2/R)
  Hh=1j/np.pi*(G+gauge); A=(Hh-1)/(Hh+1)
  exact=(lam+1j*gauge/np.pi-1)/(lam+1j*gauge/np.pi+1)
  ck('tag_cayley_real_imag_factor',abs(A-exact)<2*(7*np.sqrt(var)+2*tail)/np.pi)
# Explicit invariant mixture with mean1, no zero collapse, and vacuum with arbitrary finite gauge.
for a in (Q(1,10),Q(1,4),Q(3,5),Q(9,10)):
 b=2-a
 for k in range(1,15):
  z=(Q(a-1,a+1)**(2*k)+Q(b-1,b+1)**(2*k))/2
  ck('unit_mean_fails_component_pin',a+b==2 and z>0)
for g in (-100,-1,0,.7,14):
 z=(1j*g-1)/(1j*g+1)
 ck('vacuum_all_zero_atom',abs(abs(z)-1)<1e-14)
# High powers secant limit at genuine collapsed clusters; N changes and k varies independently.
for N,k in ((41,101),(205,2001),(410,317),(820,10007)):
 T=N//41*5
 original=np.repeat(2*np.pi*np.arange(T)/T, int(np.ceil(N/T)))[:N]
 # Multiple exact/dark and small splitting, nonuniform true marks.
 theta=2*np.pi*(np.arange(100)+.337)/100
 for split in (0,1e-8,1e-5):
  x=original+split*rng.standard_normal(N)/N;w=rng.exponential(size=N);w[::7]=0;w/=sum(w)
  # exclude fixed unfolded distance .08 to every physical pole.
  dd=np.min(abs(np.angle(np.exp(1j*(theta[:,None]-x[None,:])))),axis=1)*N
  good=theta[dd>.08]
  for th in good:
   a,d=cotdata(th,x,w,N)
   aa,_=cotdata(th+1/(N*k),x,w,N)
   phase=np.angle(np.conj(a)*aa)*k
   ck('true_high_power_secant_off_poles',abs(phase-d)<.6/k*(1+d*d+abs(d)*25)+.002)
   md('secant_error',abs(phase-d))
# Geometric arc union independent seam-aware endpoint splitting; exact winding upper on exposed arcs.
for N,T in ((41,5),(100,7),(82,10)):
 for mode in ('coincident','mixed','wide'):
  teeth=rng.uniform(0,2*np.pi,T)
  lab=rng.integers(T,size=N)
  if mode=='coincident':off=np.zeros(N)
  elif mode=='mixed':off=.3*rng.normal(size=N)/N
  else:off=rng.uniform(-np.pi,np.pi,N)
  x=(teeth[lab]+off)%(2*np.pi)
  w=rng.exponential(size=N);w[::4]=0;w/=sum(w)
  ends=np.unique(np.r_[0,2*np.pi,x,teeth])
  intervals=list(zip(ends[:-1],ends[1:]))
  for lo,hi in intervals:
   mid=(lo+hi)/2
   d=np.angle(np.exp(1j*(mid-teeth[lab])))
   # Midpoint outside all shortest arcs: no physical active pole in interior.
   covered=np.any((d*off>=0)&(abs(d)<=abs(off)+1e-13))
   if not covered:
    inside=(x>lo+1e-12)&(x<hi-1e-12)&(w>0)
    ck('exposed_arc_has_no_active_pole',not np.any(inside))
  # directly count exposed components with endpoint tooth points kept in coincident case.
  flags=[]
  for lo,hi in intervals:
   d=np.angle(np.exp(1j*((lo+hi)/2-teeth[lab])))
   flags.append(bool(np.any((d*off>=0)&(abs(d)<=abs(off)+1e-13))))
  W=np.sum(abs(off))/(2*np.pi)
  actual=sum(hi-lo for (lo,hi),b in zip(intervals,flags) if b)/(2*np.pi)
  ck('seam_aware_arc_union_mass',actual<=W+1e-12)
  starts=sum(not a and b for a,b in zip(flags,flags[1:]+flags[:1]))
  point_teeth=0
  for t in teeth:
   # count any isolated zero-length tooth not in positive arc union
   d=np.angle(np.exp(1j*(t-teeth[lab])))
   if not np.any((d*off>=0)&(abs(d)<=abs(off)+1e-13)&(abs(off)>1e-15)) and np.any(lab==np.argmin(abs(teeth-t))):point_teeth+=1
  ck('covered_components_count_with_points',starts+point_teeth<=T)
# Rational physical BGS cuts and strict Haar margin.
mp.mp.dps=80
ck('n32_every_direction_exact_cut',Q(82,100000)+Q(10,41)<Q(245,1000))
ck('n33_every_direction_exact_cut',Q(355,1000)+Q(10,41)<Q(599,1000))
ck('Haar_bound_and_both_gaps',1-mp.exp(-2)>mp.mpf('.864') and 1-mp.exp(-2)-mp.mpf('.245')>mp.mpf('.619') and 1-mp.exp(-2)-mp.mpf('.599')>mp.mpf('.265'))
print(json.dumps({'status':'PASS','scope':'Independent exact Jacobi-Trudi, actual phase, Abel, growing coherent clocks and finite geometry controls, not cold BGS proof.','counts':C,'total':sum(C.values()),'diagnostics':diag},sort_keys=True,indent=2))
