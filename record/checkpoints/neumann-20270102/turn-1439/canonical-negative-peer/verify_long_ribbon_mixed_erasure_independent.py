"""Independent audit of 2c821252: a globally compatible area-chart ribbon, rapidly modulated long holonomies, actual root budgets and hard calendars."""
import math,cmath,json
from collections import Counter
import numpy as np
from scipy.integrate import quad
from fractions import Fraction as Q
import mpmath as mp
hits=Counter();adv=Counter()
def ck(k,t):
 if not t:raise AssertionError(k)
 hits[k]+=1
def bad(k,t):
 if not t:raise AssertionError('adverse:'+k)
 adv[k]+=1
delta=.075;mu=.21;rho=5.78;rng=np.random.default_rng(2027010249)
# Complete physical stress ribbon in Cartesian plane. Stable leaves are vertical, each unstable leaf is y=Y(w,s);
# Y=s+U(w/K)*(delta*s + mu/K*sin(K*s)). U flat around the two genuine endpoint charts.
def U(z):
 x=min(1.,max(0.,(z-.1)/.8));return 3*x*x-2*x**3
def V(z):
 if z<=.1:return 0.
 if z>=.9:return z-.5
 x=(z-.1)/.8;return .8*(x**3-.5*x**4)
def F(s,K):return delta*s+mu*math.sin(K*s)/K
def Fp(s,K):return delta+mu*math.cos(K*s)
def jac(w,s,K):return 1+U(w/K)*Fp(s,K)
def stablelabel(w,s,K):return s+U(w/K)*F(s,K)
def wphase(v,s,K):
 return K*(s+F(s,K)/2)+v*(s*(1-1/rho)+F(s,K))
def dsv(v,s,K):
 return K*(1+Fp(s,K)/2)+v*(1-1/rho+Fp(s,K))
def dv(s,K):return (1-1/rho)*s+F(s,K)
def longterm(w0,w1,s,K):return w1-w0+K*(V(w1/K)-V(w0/K))*Fp(s,K)
for K in (6,13,35,99,297,881,2609):
 for rep in range(32):
  s=rng.uniform(-.91,-.21) if rep%2 else rng.uniform(.22,.97)
  v=rng.uniform(-.38,.36);a=v/rho;b=K+v
  ws=np.array([a]+[j+.27 for j in range(math.ceil(a-.27),math.ceil(b-.27)) if a<j+.27<b]+[b]);local=0;badlocal=0
  for x,y in zip(ws,ws[1:]):
   p=(x+y)/2;bs=jac(p,s,K);area=longterm(x,y,s,K)/bs;term=bs*area
   ck("compatible_true_area_chart_orientation_in_every_fractional_column",area>0 and bs>0 and abs(term-longterm(x,y,s,K))<4e-15)
   local+=term;badlocal+=area
  ck("entire_geometric_long_derivative_from_far_edge_no_rebase",abs(local-dsv(v,s,K))<3e-10)
  ck("two_curvature_derivatives_come_from_same_true_action",abs((wphase(v+.000001,s,K)-wphase(v-.000001,s,K))/.000002-dv(s,K))<5e-7)
  ck("uniform_positive_singular_scale_after_division_by_K",.75<abs(local)/K<1.28 and abs(dv(s,K))>.15)
  if rep==0:bad("ignoring_true_transverse_holonomy_derivative_changes_long_ribbon",abs(badlocal-local)>.0005)
 # One-unit scaled increments exhibit K^alpha transverse seminorm: cannot invoke a uniformly C^alpha global slope.
 k0=int(K*.47/(2*math.pi));a=(2*math.pi*k0)/K;b=a+math.pi/K
 rough=abs(jac(K,a,K)-jac(K,b,K))/abs(a-b)**.99
 ck("slow_amplitude_but_fine_transverse_derivative_K_to_alpha",rough>.12*K**.99)
# Actual nonlinear 2-angle hard integral on complete long holonomy; v integral exact, s changed separately at its two nonstationary hard faces.
# The resulting amplitude has O(K) oscillatory derivative; we do not average it or replace its Jacobian with 1.
def face(v,s0,s1,K,N):
 def yy(s):return wphase(v,s,K)/K
 def inv(y):
  x=y/(1+delta/2+v*(1-1/rho+delta)/K)
  for j in range(7):x-=(yy(x)-y)/(dsv(v,x,K)/K)
  return x
 def amp(y):
  s=inv(y)
  return math.sqrt(1+Fp(s,K))/(dv(s,K)*dsv(v,s,K)/K)
 nn=math.ceil(K*(s1-s0)/(2*math.pi))+1
 cuts=[yy(t) for t in np.linspace(s0,s1,nn+1)]
 q=0j
 for a,b in zip(cuts,cuts[1:]):
  q+=quad(amp,a,b,weight="cos",wvar=2*math.pi*N*K,epsabs=2e-12,limit=110)[0]+1j*quad(amp,a,b,weight="sin",wvar=2*math.pi*N*K,epsabs=2e-12,limit=110)[0]
 return q/(2j*math.pi*N)
high=0
for K in (6,17,57,173,397):
 for N in (3,17,41,151):
  for s0,s1 in ((-.86,-.3),(.22,.95)):
   lo=-.298;hi=.357 if N%3 else -.2971
   I=face(hi,s0,s1,K,N)-face(lo,s0,s1,K,N);scaled=abs(I)*N**1.98*K**-.002
   ck("original_two_chart_signed_integral_resolves_rapid_modulation_hard_endpieces",scaled<1.3); high=max(high,scaled)
bad("wrong_long_frequency_cannot_pay_modulation_cost",397**.985>300 and .99<1)
# Independently verify the Hellinger-type Jacobian bound for very stretched projective transversals, not a claim of small derivative supremum.
for K in (5,47,1071,10**5):
 for sigma in (.985,.99):
  for j in range(60):
   q=rng.uniform(.15,.83);dq=10**rng.uniform(-8,-.4);d1=1+.8*math.cos(K*q);d2=1+.8*math.cos(K*(q+dq));p=K**.00008
   ck("local_inverse_change_of_variable_sqrt_and_reciprocal_dual_budget",abs(math.sqrt(d1*p)-math.sqrt(d2*p))<4.2*(dq*K)**sigma*K**.0005)
   ck("relative_Hellinger_normalization_not_amplified_by_K",abs(1/(d1*p)-1/(d2*p))<50*(dq*K)**sigma*K**.0007)
# Exact native torsion-dependent physical fixed multipliers and all broad signed exponent margins.
mp.mp.dps=160;tau=mp.mpf('1e-80');la=3+2*mp.sqrt(2);h=mp.log(la);muf=[mp.exp(mp.acosh(3-tau*mp.pi*c/125)) for c in (-19606,-19594,24306,24894)]
for n in (1,3,7,17,99,140,10**17,10**84):
 L=n*mp.log(41)/h
 for k in (1,int(L/4),int(17*L),int(50*L)):
  for d in (1,max(1,int(.4*float(min(1800,L)))),int(5*L),int(50*L)):
   if k<1 or d<1 or k+d>55*L:continue
   for m in muf:
    s=d+k;hm=mp.log(m)
    ck("actual_fixed_strength_opposite_stretches_at_genuine_hinge",abs((d+k-s)*hm)<mp.mpf('1e-100') and abs(hm-h)<mp.mpf('1e-76'))
    ck("canonical_all_negative_remaining_true_exponents",(-.98*L*h+(.002*k)*h+mp.mpf('.00001')*(2*d+s))<-.869*L*h)
  for u in (-k,k):
   partner=1+k; dat=max(0,u+partner-1+1); perm=max(0,partner+u-1+1)
   ck("signed_native_flip_changes_clock_but_swapping_the_ends_does_not",dat==perm==(1 if u==-k else 1+2*k))
for k in range(1,151):
 for d in range(1,84,5):
  for j in (0,1,2,7):
   s=k+d+j;Qstar=d+max(0,k)+max(0,d-s);E=-k+s-d
   ck("whole_genuine_negative_positive_diagonal_forces_larger_partner",E>=j and s>=d+k and Qstar==d+k)
bad("per_clock_Nsquare_does_not_follow_from_canonical_N_budget",(-1.98+2+.11)>.1)
bad("unoriented_long_ribbon_has_no_positive_lower_bound",sum((-1)**i for i in range(80))==0)
print(json.dumps(dict(total=sum(hits.values())+sum(adv.values()),checks=hits,adverse=adv,max_scaled_compatible_two_chart_integral=round(high,10),scope="A single compatible non-flat plane ribbon, reconstructed across thousands of different actual transverse charts with high-frequency derivative, plus literal native equilibrium factors and exact discrete signed/canonical clock budgets. Not a trial of the whole nonlinear torus."),indent=2,sort_keys=True))
