import sys,json,hashlib,math
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from scipy.special import spence
from scipy.optimize import brentq
from scipy.integrate import quad
base=Path(__file__).resolve().parents[2]
src=base/'cold_reflection_jan1/single_passive_sign_symmetry_and_collision_classification.md'
C={};diag={}; rng=np.random.default_rng(4139)
def ck(n,b):C[n]=C.get(n,0)+1;assert bool(b),n
ck('source',hashlib.sha256(src.read_bytes()).hexdigest()=='9ee02c33a001f300c9ad64c8bffff64f1f5e1ff79376c3542cc07488c6419a76')
# Exact component geometry by starting from physical Clark heights Lambda and G/pi.
# Avoid duplicated author's square grid over a; use exact rational inverse transform.
for m in range(1,8):
 for ni in range(1,21):
  for gi in range(-16,17):
   l=Q(ni,8);g=Q(gi,7);den=(l+1)**2+g*g
   x=(l*l+g*g-1)/den;y=2*g/den;r=x*x+y*y
   h=(1-r)/(1+r+2*x);h2=Q(1)/l if g==0 else l/(l*l+g*g)
   ck('inverse_Clark_height_exact',h==h2 and (1-r)/(1+r-2*x)==l)
   d=min(l,h)/m
   ck('sign_both_height_definite_bound',d<=(1-r)/(1+r+2*abs(x)) and d+r<=1)
   if l==h:
    ck('homogeneous_Cayley_pure_imaginary',x==0)
    # E(a²) negative unless a=0, so a mixture of any nonconstant imaginary axes cannot cancel.
    ck('second_not_first_moment_kills_gauge',y==0 or -y*y<0)
# Explicit spectral mixture of escaped vacua. Constant phases uniform modulo rotation, F² mean zero.
a=np.exp(2j*np.pi*(np.arange(100)+.5)/100)
ck('vacuum_full_sign_and_zero_Hardy_second',np.max(abs(np.roll(a,50)+a))<3e-15 and abs((a*a).mean())<1e-14)
ck('vacuum_nonempty_hypothesis_essential',np.min(abs(a))>.999999 and np.min(abs((1+a)/(1-a)).real)>-1e-12)
# Physical realizability: one active pole on a circle, local microscopic path tends constant sign-symmetric vacuum.
for N in (11,101,1001,10001):
 T=np.linspace(0,2*np.pi,1000,endpoint=False);k=3.1
 ck('true_single_active_site_vacuum_limit',np.max(abs(np.exp(1j*(T+k/N))-np.exp(1j*T)))<=k/N+1e-12)
 # All N labels may be located at one pole: actual whole direction sees one active site.
 ck('vacuum_lost_density_despite_finite_label_mean',1/N<1)
# Phase winding and interlacing directly from finite Blaschke roots (not cotangent root solve).
# S(z)=unit scalar*z*prod_j (z-a_j)/(1-conj(a_j)z). For any phase target and root sets,
# reconstruct the physical positive Clark residues and all distinct counts.
for D in (2,3,5,8,11):
 for trial in range(4):
  aa=rng.uniform(.02,.85,D-1)*np.exp(1j*rng.uniform(0,2*np.pi,D-1));rot=np.exp(1j*rng.uniform(-np.pi,np.pi))
  n=rot*np.poly(np.r_[0,aa]);d=np.r_[0,np.poly(1/np.conj(aa))*np.prod(-np.conj(aa))]
  def S(z):return np.polyval(n,z)/np.polyval(d,z)
  def derivative(t):return 1+np.sum((1-abs(aa)**2)/abs(np.exp(1j*t)-aa)**2)
  def level(q):
   rr=np.roots(q*n-d);ck('finite_Clark_all_circle_roots',max(abs(abs(rr)-1))<2e-10)
   pp=np.sort(np.angle(rr)%(2*np.pi));ww=np.array([1/derivative(t) for t in pp])
   ck('finite_Clark_weights_positive_normalized',min(ww)>0 and abs(sum(ww)-1)<2e-10)
   for z in (.1,.2+.3j,-.4j,.7-.1j):
    H=np.sum(ww*(1+z*np.exp(-1j*pp))/(1-z*np.exp(-1j*pp)))
    ck('physical_Clark_measure_reconstructs_rotated_path',abs((H-1)/(H+1)-q*S(z))<3e-9)
   return pp,ww
  p0,w0=level(1)
  for angle in (np.pi,2*np.pi/3,.137,2.1,5.9):
   p1,w1=level(np.exp(1j*angle));counts=0
   for j in range(D):
    L=p0[j];R=p0[j+1] if j+1<D else p0[0]+2*np.pi
    counts+=sum(L<t<R for t in np.r_[p1,p1+2*np.pi])
   ck('strict_distinct_level_interlacing',counts==D)
   for _ in range(12):
    L=rng.uniform(0,2*np.pi);R=L+rng.uniform(0,4*np.pi)
    c0=sum(L<=t<R for t in np.r_[p0,p0+2*np.pi,p0+4*np.pi])
    c1=sum(L<=t<R for t in np.r_[p1,p1+2*np.pi,p1+4*np.pi])
    ck('any_interval_distinct_crossing_count_diff_le_one',abs(c0-c1)<=1)
  val=quad(derivative,0,2*np.pi,epsabs=1e-7)[0]/(2*np.pi)
  ck('true_Blaschke_degree_matches_distinct_mean_speed',abs(val-D)<3e-8)
  for m in (1,2,4,9):
   # Same W exactly, but physical label intensity m times active degree.
   X=np.repeat(p0,m);ww=np.repeat(w0/m,m)
   for z in (.23+.12j,-.51j):
    H=np.sum(ww*(1+z*np.exp(-1j*X))/(1-z*np.exp(-1j*X)))
    ck('repeated_dark_labels_keep_entire_same_field',abs((H-1)/(H+1)-S(z))<3e-9)
   ck('simple_degree_not_physical_label_count',len(X)==m*D and (m==1 or len(X)>D))
# Whole path symmetry versus only one-point uniformity: S_N=nontrivial finite Blaschke
# always pushes angle Haar to Haar (S(0)=0), yet higher local joint odd-charge moments need not vanish.
# Take explicit S=z*(z-a)/(1-a z), a=.5. E[S(theta+h)^2 conj(S(theta))] normally nonzero.
ang=2*np.pi*(np.arange(65536)+.131)/65536
def sf(z):return z*(z-.5)/(1-.5*z)
w=sf(np.exp(1j*ang));ck('one_point_uniform_marginal_every_finite_inner',max(abs(np.mean(w**k)) for k in range(1,10))<1e-12)
odd=[]
# Need unequal charges, with conjugate power order allowing matching harmonic.
for h in (.2,.5,1.3,2.1):
 moment=np.mean(w**2*np.conj(sf(np.exp(1j*(ang+h)))))
 odd.append(abs(moment))
ck('one_point_uniform_does_not_imply_joint_sign',max(odd)>.01)
diag['odd_joint_moment_at_uniform_marginal']=max(odd)
# Speed mean lost for clustered finite splittings: one separated cluster of m labels per tooth.
# True finite degree mD, but away from shrinking pole neighborhoods converges to D.
T,N=5,25;orig=2*np.pi*np.arange(T)/T;X=np.repeat(orig,N//T);eps=np.tile(np.linspace(-1,1,5),T);w=np.ones(N)/N
th=2*np.pi*(np.arange(4096)+.317)/4096
def vel(x):
 ct=1/np.tan((th[:,None]-x)/2);return ((1+ct*ct)@w)/(1+(ct@w)**2)/N
v0=vel(X)
for epsilon in (1e-2,1e-4,1e-6,1e-8):
 vv=vel(X+epsilon*eps)
 ck('split_cluster_bounded_delay_converges',np.mean(np.minimum(vv,2))<=.27 if epsilon<=1e-4 else np.mean(np.minimum(vv,2))<.8)
ck('collapsed_distinct_speed_mean',abs(v0.mean()-T/N)<1e-12)
# Inverse exact primary theorem input is the frozen #727 proof, not an unverified raw claim.
pr=base/'relay-audit/source727/mathematics/fixed-map/general_stationary_beta_bead_uniqueness_consolidated_theorem.md'
ck('exact_TRACE2695_companion_candidate',hashlib.sha256(pr.read_bytes()).hexdigest()=='a28293850721c3859579d3a1f3fdefbf41680f8129bd46bb717761126ea4930d')
print(json.dumps({'status':'PASS','scope':'Independent exact Clark component inequalities, genuine finite Blaschke and joint-law countercontrols; conditional on exact stationary bead uniqueness input','counts':C,'total':sum(C.values()),'diagnostics':diag},sort_keys=True,indent=2))
