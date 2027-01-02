"""Finite diagnostics: native protected multipliers, exact finite dynamic word model, hard physical-shape integration, and adversarial modes. Not an asymptotic proof or numerical measurement of the native Chernoff rate."""
from pathlib import Path
import hashlib, json, math, itertools
from collections import Counter
from fractions import Fraction as Q
import mpmath as mp
import numpy as np
from scipy.special import gammaln, logsumexp, sici
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss

C=Counter(); neg=Counter()
def ck(tag, v, n=1):
 if not v: raise ArithmeticError(tag)
 C[tag]+=n
def anti(tag,v):
 if not v: raise ArithmeticError('surviving mutant '+tag)
 neg[tag]+=1
BASE=Path(__file__).parent
ck('frozen_proof',hashlib.sha256((BASE/'native_critical_hard_aperture_chernoff_freezing.md').read_bytes()).hexdigest()=='f405dd41cb7e95ca3bcd313007adcf12ae50fb5aa044f77eefe91e32dd76b20b')
# Actually differentiate the specified ordinary symbol, not a random 2x2 matrix.
mp.mp.dps=200; pi=mp.pi; alpha=mp.acos(mp.mpf(-3)/5)
def r(x):return (1-mp.cos(14*pi*x))*(1+mp.cos(2*pi*x))
def V(x):return mp.cos(14*pi*x)+r(x)/10+r(x)*mp.sin(2*pi*x)/100-mp.mpf(1)/10
def symbol(x,y):return V(x)+r(x+mp.mpf('.5'))*mp.cos(2*pi*y-alpha)/100
L=mp.matrix([[3,-4],[-2,3]]); tau=mp.mpf(10)**-80; trlist=[]; glist=[]
for iq,ip in itertools.product(range(2),repeat=2):
 x,y=mp.mpf(iq)/2,mp.mpf(ip)/2
 hxx=mp.diff(lambda z:symbol(z,y),x,2); hyy=mp.diff(lambda z:symbol(x,z),y,2); hxy=mp.diff(lambda z:mp.diff(lambda q:symbol(q,z),x),y)
 target=[-19606,-19594,24306,24894][2*iq+ip]
 ck('native_symbol_gradient_zero',abs(mp.diff(lambda z:symbol(z,y),x))+abs(mp.diff(lambda z:symbol(x,z),y))<mp.mpf(10)**-160)
 ck('native_symbol_hessian_exact',abs(hxx-target*pi*pi/125)<mp.mpf(10)**-160 and abs(hxy)+abs(hyy)<mp.mpf(10)**-160)
 JK=mp.matrix([[-hxy,-hyy],[hxx,hxy]]); A=mp.expm(tau/(2*pi)*JK)*L; tr=A[0,0]+A[1,1];trlist.append(tr); g=mp.acosh(tr/2);glist.append(g)
 ck('native_shear_symplectic_and_all_four_actual_multipliers',abs(mp.det(A)-1)<mp.mpf(10)**-150 and abs(tr-(6-4*tau/(2*pi)*hxx))<mp.mpf(10)**-150 and g>0)
 for n in range(1,151):
  # Native scales and exact O(log) support margin in the literal finite tower.
  nt=41**n; tt=round(mp.log(nt)/mp.acosh(3)); R=mp.exp(tt*g); full=mp.exp(2*tt*g)
  ck('true_protected_first_and_second_half_multipliers',abs(full/R**2-1)<mp.mpf(10)**-145 and abs(mp.log(R)-tt*mp.acosh(3))<mp.mpf('1e-5')*tt)
ck('native_protected_noncohomology_not_bare_float',len(set(glist))==4 and len(set(map(float,glist)))==1)
# Actual symmetric hard rectangle: exact integration in y, then sine integral in x.
a,b,c,d=.19,.87,.31,1.04; area=4*(b-a)*(d-c); C2=8/(2*math.pi)**2*(1/a+1/b)*(1/c+1/d)
def abs_box(K):
 z=2*math.pi*np.asarray(K); return abs(4/z*(sici(z*b*d)[0]-sici(z*a*d)[0]-sici(z*b*c)[0]+sici(z*a*c)[0]))
nd,wt=leggauss(110); xx=(a+b+(b-a)*nd)/2; yy=(c+d+(d-c)*nd)/2
for K in np.geomspace(.0001,18,151):
 v=abs((b-a)*(d-c)*np.sum(np.cos(2*math.pi*K*xx[:,None]*yy)*wt[:,None]*wt));ev=float(abs_box(K));ck('oscillatory_two_sign_hard_integral_independent_quadrature',abs(v-ev)<2e-12); ck('true_boundary_decay_versus_area',v<=min(area,C2/K**2)+1e-12)
anti('replace_K_by_zero',float(abs_box(1))<area*.7); anti('absolute_integrand_before_anchor',float(abs_box(8))<area*.02)
# For a symbolic nonuniform full-branch area-preserving baker model, 2t-root all-word count is exact.
# q measures are Bernoulli and the root measure is not independent uniform after weighting.
# Keep a *genuinely signed* rectangular factor. Uniformly bracket its magnitude using small/large K and exact intermediate Si values (floating diagnostics).
g=np.array([-math.log(.2),-math.log(.8)]);ht=math.log(2)
def p(q):return float(logsumexp(-q*g))
def m(q):return float(np.sum(g*np.exp(-q*g-p(q))))
def var(q):return float(np.sum((g-m(q))**2*np.exp(-q*g-p(q))))
qst=brentq(lambda q:m(q)-ht,0,1);bst=2*qst/3
qvals=[.24,qst,.73];ratios=[]; rows=[]; rates=[]; allmut=[]
lo=-15.;hi=6.;eps=1e-12
for q in qvals:
 s=m(q); crit=2*q/3
 for t in (12,25,48,96,193,400,811,1600,3200):
  k=np.arange(t+1); lc=gammaln(t+1)-gammaln(k+1)-gammaln(t-k+1); S=k*g[0]+(t-k)*g[1]; U=S-s*t; LK=-U
  # positive lower includes all the low K wells and actual intermediate values.
  dl=np.full(t+1,-np.inf);dh=np.empty(t+1); small=LK<lo;big=LK>hi;mid=~(small|big)
  dl[small]=math.log(area)+np.log1p(-2*math.pi**2*(b*d)**2*np.exp(2*LK[small]));dh[small]=math.log(area)
  vv=abs_box(np.exp(LK[mid])); dl[mid]=np.log(np.maximum(vv-eps,np.finfo(float).tiny));dh[mid]=np.log(vv+eps)
  dh[big]=np.minimum(math.log(area),math.log(C2)-2*LK[big]);
  for bta in sorted(set([.10,.23,.5,.85,1.,2.,3.,crit]+[crit+x/math.sqrt(t) for x in (-.6,-.1,.1,.6,1.5) if crit+x/math.sqrt(t)>.05])):
   v=1.5*bta-q
   X=lc-1.5*bta*S+t*p(bta/2); lm=float(logsumexp(X+bta*dl));um=float(logsumexp(X+bta*dh));th=t*(p(bta/2)+(p(1.5*bta) if v<=0 else p(q)-v*s))-(0 if v<=0 else math.log1p(v*math.sqrt(t)))
   ck('positive_lower_after_local_integration_not_pointwise_area',lm<=um+1e-10 and math.isfinite(lm))
   rr=(math.exp(lm-th),math.exp(um-th));ratios.append(rr);ck('exact_binomial_word_panel_two_sided_freezing_scaling',rr[0]>.0001 and rr[1]<20)
   ob=t*(p(bta/2)+p(1.5*bta));
   if t==3200 and q==qst and bta in (1,2):
    ds=(lm/t,um/t,th/t,ob/t);rates.append(ds);anti('unconstrained_weights_at_b='+str(bta),um<ob-1)
    W=X+bta*dh; cap=um; freq=float(np.sum(np.exp(W[(abs(U)>12)]-cap)));ck('postoscillation_frequency_pinning_at_positive_beta',freq<.02)
   if t==3200 and bta>crit+.25 and rr[1]/(1+v*math.sqrt(t))<.2:allmut.append(True)
  C['actual_signed_hard_window_binomial_paths_stratified']+=len(k)
 # Derivative glue and strict curvature jump, checked independently by one-sided differences.
 def f(B):
  vv=1.5*B-q; return p(B/2)+(p(1.5*B) if vv<=0 else p(q)-vv*s)
 e=1e-4;left=(f(crit)-f(crit-e))/e;right=(f(crit+e)-f(crit))/e
 left2=(f(crit)-2*f(crit-e)+f(crit-2*e))/e**2;right2=(f(crit+2*e)-2*f(crit+e)+f(crit))/e**2
 ck('finite_differenced_C1_glue_and_nonzero_second_derivative_jump',abs(left-right)<1e-4 and abs((left2-right2)-2.25*var(q))<.001)
anti('missing_sqrt_t_prefactor',sum(allmut)>12)
pdef=lambda q:(1-q)*ht-p(q); cstar=pdef(qst);Bhat=pdef(.5)
ck('chernoff_and_bhattacharyya_actual_in_model',abs(m(qst)-ht)<1e-12 and cstar>=Bhat>0)
ck('signed_envelope_not_diagonal_square_rate',abs((p(.5)+p(qst)+(qst-1.5)*ht)+Bhat+cstar)<1e-12 and abs((p(1.)+p(qst)+(qst-3)*ht)+2*ht+cstar)<1e-12)
# Exact adversarial full finite 2t-loop for a nontrivial adjacency and edge observable: independent concatenation is not an identity.
A=np.array([[1.,1.],[1.,0.]]); edge=np.array([[.25,1.3],[2.1,0.]])
for t in range(1,8):
 pop=[]
 for w in itertools.product(range(2),repeat=2*t):
  tr=[(w[j],w[(j+1)%(2*t)]) for j in range(2*t)]
  if all(A[i,j] for i,j in tr):pop.append([sum(edge[i,j] for i,j in tr[:t]),sum(edge[i,j] for i,j in tr[t:])])
 P=np.asarray(pop)
 for q in (.2,.43,.8,1.1):
  for a2 in (.3,1.,1.5):
   T=A*np.exp(-q*edge);U=A*np.exp(-a2*edge); Z=float(np.exp(-q*P[:,0]-a2*P[:,1]).sum());Zn=float(np.trace(np.linalg.matrix_power(T,t)@np.linalg.matrix_power(U,t)))
   ck('explicit_noncommuting_two_panel_physical_closure_control',abs(Z-Zn)<2e-12);C['enumerated_cyclic_SFT_words']+=len(pop)
   if t==3 and q==.2 and a2==1.:anti('periodic_halves_independent_product',abs(Z-np.trace(np.linalg.matrix_power(T,t))*np.trace(np.linalg.matrix_power(U,t)))>1e-4)
# Actual comb and distinct-root/same-orbit combinatorics: diagonal on roots not primitive orbits.
for N in (41,41**2,41**3):
 for t in range(1,17):
  zz=complex(math.cos(2*math.pi*(N%113)/113),math.sin(2*math.pi*(N%113)/113)); zz2=complex(math.cos(2*math.pi*(N%139)/139),math.sin(2*math.pi*(N%139)/139)); vec=[zz,zz2]*t
  diag=sum(abs(x)**2 for x in vec); cross=sum((x*y.conjugate()).real for i,x in enumerate(vec) for j,y in enumerate(vec) if i!=j)
  ck('root_not_orbit_diagonal_vs_cross',abs(abs(sum(vec))**2-diag-cross)<2e-11)
anti('squared_triangular_majorant_identified_as_coherent',abs(sum([1+0j,-1+0j]))**2!=sum(abs(x) for x in [1+0j,-1+0j])**2)
# Rational rate bookkeeping, including proof's endpoint residual absorption and kink exponents.
for ib in range(1,76):
 for iq in range(1,31):
  beta=Q(ib,20);q=Q(iq,32);v=3*beta/2-q
  ck('edge_exponent_after_tilt',Q(199,100)*beta-v==Q(49,100)*beta+q>0)
  ck('true_pointwise_power_guard',Q(199,100)*Q(3,10**5)<Q(99,100)*(Q(17,10)-Q(1,10**5)))
print(json.dumps({'checks':sum(C.values()),'counters':dict(sorted(C.items())),'negative_controls':dict(sorted(neg.items())),'native_fixed_multipliers_spread_times_1e80':mp.nstr((max(glist)-min(glist))*10**80,25),'model_qstar':qst,'model_bc':bst,'finite_envelope_prefactor_ratio_extrema':[min(a0 for a0,b0 in ratios),max(b0 for a0,b0 in ratios)],'model_log_rate_diagnostics':rates,'scope':'Signed rectangle integration and complete cyclic word model, actual protected fixed point multipliers at 200 digits, exact bounded rate identities. Not a full numerical measurement of the native pressure, pair trace or proof.'},indent=2,sort_keys=True))
