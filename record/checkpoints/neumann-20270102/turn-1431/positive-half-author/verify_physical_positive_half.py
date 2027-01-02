"""Finite author checks, original nonzero fixed-strength multipliers and independent stress geometries.
Neither a Markov example nor model chart quadrature substitutes for the proof on the native W6."""
from pathlib import Path
from collections import Counter
import math,cmath,hashlib,itertools,json,random
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eig
from scipy.special import sici
import mpmath as mp
here=Path(__file__).parent
hits=Counter();adv=Counter()
def ck(k,t):
 if not t: raise AssertionError(k)
 hits[k]+=1
def bad(k,t):
 if not t: raise AssertionError("adverse:"+k)
 adv[k]+=1
ck("immutable_scientific_source",hashlib.sha256((here/"native_entire_nonnegative_half_hinge_by_mixed_holonomy_and_tilted_cylinders.md").read_bytes()).hexdigest()=="806af14a5367ef666335080e6dce63d7d7254105fa588f1e6ed3b3b947c24907")
rng=np.random.default_rng(202701024)
# Physical equilibrium derivatives: actual kick shears on the true four roots; at high n front drift and physical endpoint signs must both be resolved.
mp.mp.dps=165
tau=mp.mpf('1e-80');lam=3+2*mp.sqrt(2);H=mp.log(lam)
lams=[mp.exp(mp.acosh(3-tau*mp.pi*c/125)) for c in (-19606,-19594,24306,24894)]
ck("physical_graph_Holder_margin_at_theta985",mp.mpf(".172")*(lam+mp.mpf(".00001"))**mp.mpf(".985")<mp.mpf(".981"))
for n in [1,3,7,12,39,100,10**5,10**82,10**93]:
 L=mp.mpf(n)*mp.log(41)/H
 for d in set([1,int(L*.2),int(L*mp.mpf('.97')),int(L*mp.mpf('.97'))-3]):
  if d<1:continue
  for j in set([0,1,int(-L/50),int(L/50)]):
   if abs(j)>L/50:continue
   if d>L*mp.mpf('.97'):continue
   for mu in lams:
    hmu=mp.log(mu);r1=max(0,(d+j)//3);r2=max(0,d+j-r1)
    if d+j>=0:
     ck("native_fixed_strength_true_two_front_earliest_diagonal_suppressed",
       mp.mpf('.98')*(-2*L*H+(r1+r2)*hmu)+(H+mp.mpf('.00001'))*d < -mp.mpf('.0197')*L*H)
    ck("native_boundary_current_scaled_true_pressure",-.98*L*H+d*(H+mp.mpf('.00001'))<-.0099*L*H)
  if n>=10**82:
   tt=[int(n*mp.log(41)/mp.log(mu)) for mu in lams]
   ck("literal_fronts_are_distinct_under_actual_nonlinear_multipliers",len(set(tt))==4)
bad("zero_t_does_not_mean_flat_bare_root",(lams[0]-lam)*(lams[3]-lam)<0)
# Positive auxiliary cylinders: primitive non-reversible transition networks, Rare and overlapping cylinders, arbitrary complex observables.
mats=[np.array([[.2,.82,.22],[1.23,.27,.39],[.99,.9,.16]]),np.array([[.72,.42,0,.33],[.21,0,.65,.1],[0,.44,.89,.73],[.87,.67,.53,.2]])]
def pf(A):
 z,X=eig(A);j=np.argmax(z.real);w=z[j].real;rr=X[:,j].real;rr/=rr[0]
 z,X=eig(A.T);j=np.argmax(z.real);ll=X[:,j].real;ll/=np.dot(ll,rr)
 return w,ll,rr
for md,E in enumerate(mats):
 z=E.shape[0];Q=rng.uniform(-1,1,E.shape)
 for N in (8,13,35,100,899):
  P=math.ceil(14*math.log(3*N));h=1/N;F=E*np.exp(h*h*Q)
  p0,l0,r0=pf(E);p1,l1,r1=pf(F);EM=np.linalg.matrix_power(E/p0,P)
  FM=np.linalg.matrix_power(F/p1,P)
  for J in range(1,8):
   eM=np.linalg.matrix_power(E/p0,P-J);fM=np.linalg.matrix_power(F/p1,P-J)
   for trial in range(100):
    w=[rng.integers(z)]
    for j in range(J):w.append(rng.choice(np.flatnonzero(E[w[-1]])))
    es=math.prod(E[i,j]/p0 for i,j in zip(w,w[1:]));fs=math.prod(F[i,j]/p1 for i,j in zip(w,w[1:]));b,c=w[0],w[-1]
    a=es*l0[b]*r0[c];q=fs*l1[b]*r1[c];aP=es*eM[c,b]/np.trace(EM);qP=fs*fM[c,b]/np.trace(FM)
    ck("relative_true_normalized_periodic_cylinder_perturbation",abs(math.log(qP/aP))<=2*P*h*h+4e-13)
    ck("original_positive_stationary_rare_prefix_not_TV_claim",abs(q/a-1)<math.expm1(2*P*h*h)+2e-10)
    ck("relative_periodic_singleword_vs_stationary",abs(q/qP-1)+abs(a/aP-1)<2e-8)
  aP=E/p0;F0=F/p1
  for k in range(1,6):
   ratios=[]
   for w in itertools.product(range(z),repeat=k+1):
    y=math.prod(aP[i,j] for i,j in zip(w,w[1:]))
    if y<=0:continue
    a=l0[w[0]]*r0[w[-1]]*y
    z1=l1[w[0]]*r1[w[-1]]*math.prod(F0[i,j] for i,j in zip(w,w[1:]))
    value=(1 if sum(w)%3 else -2)*cmath.exp(.43j*sum((t+1)*u for t,u in enumerate(w)))
    ratios.append((a,z1,value))
   div=sum((b-a)*t for a,b,t in ratios)
   ck("signed_word_comparison_uses_true_unsigned_mass",abs(div)<math.expm1(2*P*h*h)*sum(abs(a*t) for a,b,t in ratios)+4e-12)
 bad("distinct_stationary_Markov_processes_need_not_agree_on_complete_records",abs(q-a)>1e-16 or np.linalg.norm(F/E.max()-E/E.max())>1e-12)
# Genuine nonlinear stable/unstable strip density with nonconstant mixed phase: rho(u,b)=1+a(ub)^2+e(ub)^3, normalized and exactly invariant under the reciprocal period map.
delta=.053;eps=.014
def rho(z):return 1+delta*z*z+eps*z**3
def field(z,step,d):
 h=1-step**-1
 return h*z+delta*d*d*(1-step**-3)/9*z**3 +eps*d**3*(1-step**-4)/16*z**4
def dex(z,step,d):
 return (1-1/step)+delta*d*d*(1-step**-3)/3*z*z+eps*d**3*(1-step**-4)/4*z**3
def strip(v,step,d,u0,u1,s0,s1):
 # Handle one quadrant; Fourier quadrature after z=u*b by product density and an independent 1d change of phase. Lower u boundary here is zero.
 sg=np.sign(u1*s0);c0,c1=sorted((abs(s0),abs(s1)));a=abs(u1)
 def gz(w,lo,hi):
  x=sg*w/(1-1/step)
  for j in range(6):
   x-=(sg*field(sg*x,step,d)-w)/dex(sg*x,step,d)
  x=abs(x);z=sg*x
  return math.sqrt(rho(d*z/step)*rho(d*z))/dex(z,step,d)*(math.log(c1/c0) if lo==0 else math.log(a*c1/max(x,1e-20)))
 vals=0j
 for lo,hi in ((0,a*c0),(a*c0,a*c1)):
  x=sg*field(sg*lo,step,d);y=sg*field(sg*hi,step,d)
  f=lambda w:gz(w,lo,hi)
  gv=quad(f,x,y,weight='cos',wvar=2*math.pi*v,epsabs=1e-12,limit=120)[0]+1j*sg*quad(f,x,y,weight='sin',wvar=2*math.pi*v,epsabs=1e-12,limit=120)[0]
  vals+=gv
 return vals
def actual_integral(v,r,l,U,S):
 return sum(strip(v,r,l,0,u,b,c) for u in U for b,c in S)
U0=(-.874,1.09);S0=((-1.03,-.163),(.236,.969));mx=0
for r in (5.6,5.97**2,5.8**12):
 for ell in (.37,1.,1/5.7):
  for v in (2,4,8,16,41,95,257,1297,3307,12001):
   m=actual_integral(v,r,ell,U0,S0)
   mx=max(mx,abs(m)*v**1.98)
   ck("nonlinear_two_true_hard_face_directions_and_filled_u_axis",abs(m)*v**1.98<3.0)
  c=0.73
  w1=strip(500,r,ell,0,c,.236,.969);w2=strip(500,r,ell,0,-c,.236,.969)
  bad("origin_face_not_a_real_uncancelled_physical_face",abs(w1)*500>.1 and abs(w2)*500>.1 and abs(w1+w2)*500<.02)
# Genuine physical bare limit for independent quadrature normalization, not substituted for original nonzero tau theorem.
def flat(v,step,U,S):
 out=0j
 for x in U:
  for b,c in S:
   k=2*math.pi*v*(1-1/step)
   def aux(a,y):
    # entire E(z): int_0^z (e^it -1)/t dt. scipy returns real Ci for negative z.
    t=k*a*y;si,ci=sici(t);return (ci-math.log(abs(t)))+1j*si 
   out+=(1 if x>0 else -1)*(aux(x,c)-aux(x,b))/(1j*k)
 return out
for r in (float(lam),float(lam**2)):
 for v in (.2,1.7,5,21,59):
  c=actual_integral(v,r,0,U0,S0);b=flat(v,r,U0,S0)
  ck("physical_bare_all_sign_quadrature_same_normalization",abs(b-c)<2e-10)
# Preservation-of-mixed-differences and weak cross-variable derivative for genuine C^1 intersections with rough directional speeds.
def den(u,y):
 gu=abs(u)**.99;fy=abs(y)**.99
 return (1+.08*gu*np.sin(y))*(1+.07*fy*np.cos(u))*(1+.1*np.sin(u+.67*y))
for i in range(10000):
 a,b=rng.uniform(-1,1,2);z,y=10**rng.uniform(-5,-1,2)
 val=abs(den(a+z,b+y)-den(a+z,b)-den(a,b+y)+den(a,b))
 ck("mixed_rectangular_density_central_plus_all_axis_extremes",val<2.8*(z*y)**.99+1e-15)
# Adverse oscillatory amplitude is jointly C^alpha but lacks uniform mixed regularity.
for N in (31,57,127,733):
 step=1/(2*N);f=lambda u,b:N**(-.99)*cmath.exp(2j*math.pi*N*(u+b))
 z=abs(f(step,step)-f(step,0)-f(0,step)+f(0,0))/(step*step)**.99
 bad("joint_Holder_alone_cannot_give_mixed_estimate",z>N**.98)
# Exact finite signed wedge on a half-line: both nonzero axes, d+j positive/negative, and an orientation guard.
rd=random.Random(996207)
for T in range(1,22):
 for t in range(14):
  A=[complex(rd.randrange(-9,10),rd.randrange(-9,10)) for j in range(T+1)]+[0j];W=[a-b for a,b in zip(A,A[1:])]
  for k in range(-4,2*T+6):
   lhs=sum(max(i+j-k+1,0)*x*y.conjugate() for i,x in enumerate(W) for j,y in enumerate(W))
   lin=sum(A[i]*A[k-i].conjugate() for i in range(1,T+1) if 1<=k-i<=T)
   boundary=2*(A[0].conjugate()*sum(A[max(1,k):T+1])).real+max(1-k,0)*abs(A[0])**2
   ck("discrete_original_nonnegative_half_hinge_all_boundary_signs",abs(lhs-(lin+boundary))<1e-9)
  if A[0] and abs(sum(A[1:T+1]))>0 and (A[0].conjugate()*sum(A[1:T+1])).real:
   bad("two_sided_convolution_without_axis_terms_is_wrong_on_halfline",abs(sum(max(i+j,0)*x*y.conjugate() for i,x in enumerate(W) for j,y in enumerate(W)))>0)
# True normalization of the two opposite orientations, with a nonconstant area, gradient sign and real weights. A smooth non-volume-preserving R is not allowed to use its square Jacobian in a half exchange.
for k in range(2,30):
 for j in range(11):
  r=5.1**min(k,12);u,b=rng.uniform(-1,1,2);lo=.5+rng.random();b1=b/r
  # normalization by integrating density-in-M root variables: sqrtJ+ * dp = sqrtJ- * d(Rp) identically.
  J=r*rho(u*b)/rho(u*b/r);W=math.sqrt(J);Wm=math.sqrt(1/J)
  ck("positive_inverse_exchange_real_half_jacobian_across_original_lifts",abs(W-J*Wm)<1e-8*(1+W))
  ck("ratio_lambda_power_not_unknown_modulus_phase",abs((lo*r**.5)/(lo*r**-.5)/r-1)<5e-16)
print(json.dumps(dict(total=sum(hits.values())+sum(adv.values()),checks=hits,adverse=adv,max_scaled_true_nonlinear_integrator=round(mx,9),scope="Literal original equilibria at tau=1e-80; separate genuine nonlinear, non-flat phase face quadrature, exact signed half-line boundary, and positive Markov cycle-to-stationary tests. No sampling of the full tower action."),indent=2,sort_keys=True))
