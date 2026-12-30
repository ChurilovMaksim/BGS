"""Cross-check global gauge, winding exponents, regular-polygon TRUE finite circular Dyson kernel."""
import math,json
from collections import Counter
import numpy as np
from scipy.optimize import brentq
from scipy.special import eval_genlaguerre
T=2*np.pi;C=Counter();E={};zdiag={};neg=Counter();rng=np.random.default_rng(41375)
def ck(k,t):
 if not t: raise AssertionError(k)
 C[k]+=1
def err(k,x,t=1e-10):
 r=float(np.max(abs(x)));E[k]=max(E.get(k,0),r);ck(k,r<t)
def profile(s,t,at,p):
 v=s-at
 den=lambda b:2*(np.sinh(b/2)**2+np.sin(v/2)**2)
 if np.min(den(0))>0 and p@(1/den(0))<=2/t:b=0.
 else:b=brentq(lambda y:1-t*np.sum(p*np.sinh(y)/(y*den(y)))/2,1.3e-14,12.,xtol=4e-15)
 D=den(b);q=s+t*(p@(np.sin(v)/D))/2;A=((s-q)**2-b*b)/(2*t)+(p@np.log(2*D))/2
 return q,A,b
for at,p in [([0],[1]),([-.1,.02,1.4],[.012,.61,.378]),([-2.81,-1.7,-1.62,.78,2.4],[.05,.17,.48,.21,.09])]:
 at,p=np.array(at),np.array(p)
 for t in [.033,.24,.62,1.]:
  src=np.linspace(-np.pi+.004,np.pi-.002,45);vals=[profile(s,t,at,p) for s in src]
  for i,s in enumerate(src):
   u,A,b=vals[i]
   q1,A1,_=profile(s-.000015,t,at,p);q2,A2,_=profile(s+.000015,t,at,p)
   # Near a zero inverse slope avoid dividing two cancellations. On this source
   # slice, |q'-1|≤1 bounds variation of t A'(q)=q-s by the source width.
   residual=(A2-A1)-(q2-q1)*(u-s)/t
   err('free_action_derivative_also_through_vacuum',residual,3.2e-5*abs(q2-q1)/t+2e-12)
   for j in [0,7,23,36,44]:
    v,Av,bv=vals[j]
    for m in [-2,-1,0,1,2]:
     h=v+m*T-u
     if abs(h)<1e-9:continue
     w=Av-A+h*(s-(u+v+m*T)/2)/t
     ck('every_winding_true_common_gauge_strong_Bregman_upper',w<=-h*h/(4*t)+3e-11)
     # compact sine factor uses the hybrid ordinate, which is not generally the row's saddle.
     if abs(h)>.2:
      bstar=max(.04*t,bv)
      n=43;sn=abs(np.sin(n*h*bstar/t))
      if sn>1e-13:ck('actual_finite_global_residue_log_control',n*w+np.log(2*sn/abs(h))<=-n*h*h/(4*t)+np.log(2/abs(h))+2e-8)
     bad=-(Av-A)+h*(s-(u+v+m*T)/2)/t
     if bad> -h*h/(4*t)+.002:neg['opposite_global_gauge_is_invalid']+=1
  # preimages of excluded connectors in independent source control test, exact lift difference.
  for x in rng.uniform(-np.pi,np.pi,13):
   d=.08;u1=profile(x-d,t,at,p)[0];u2=profile(x+d,t,at,p)[0]
   ck('probability_of_connector_strip_via_actual_lift',0<u2-u1<=4*d+1e-12)
# Genuine finite circular Dyson from regular deterministic polygon. Biorthogonal closed alias formula
# K(u,v)=Σ_j e^{-iju}Σ_a exp[-t((j+aN)^2-j²)/(2N)]e^{i(j+aN)v} relative to Haar.
def kernel(n,t,u,v):
 J=np.arange(-(n//2),n//2+1);A=np.arange(-7,8)
 L=J[:,None]+A*n;w=np.exp(-t*(L*L-J[:,None]**2)/(2*n));R=np.einsum('ja,jav->jv',w,np.exp(1j*L[:,:,None]*np.asarray(v)[None,None,:]))
 return np.exp(-1j*np.asarray(u)[:,None]*J[None,:])@R
for n,t in [(3,.73),(7,.34),(15,.59),(31,.22),(61,.41),(91,.54)]:
 roots=np.array([.35,1.85,3.8,5.23]);u=np.r_[roots,roots[1]+.3/n];K=kernel(n,t,u,u);x=np.arange(4096)*T/4096;R=kernel(n,t,u,x);L=kernel(n,t,x,u)
 err('exact_true_finite_nonselfadjoint_biorthogonal_semigroup',R@L/len(x)-K,8e-12)
 err('true_angular_expected_total_mass',np.trace(R@L/len(x))-np.trace(K),4e-12)
 for sz in [1,2,3,4,5]:
  M=K[:sz,:sz]/n;det=np.linalg.det(M);checkR=float(abs(det.imag));ck('positive_true_joint_CUE_heat_factorial_density',checkR<1e-11 and det.real>=-3e-12)
  g=rng.normal(size=sz);D=np.exp(g[None,:]-g[:,None]);err('single_graph_gauge_preserves_every_mixed_physical_minor',np.linalg.det(M*D)-det)
 if n>=31:
  d2=(K[1,1]*K[4,4]-K[1,4]*K[4,1]).real/n**2;ind=(K[1,1]*K[4,4]).real/n**2
  ck('two_nearby_microscopic_roots_are_not_independent',d2<.15*ind)
  mesh=K[:4,:4]/n
  mx=float(max(abs(mesh-np.diag(np.diag(mesh))).ravel()));zdiag['max_offdiagonal_N'+str(n)]=mx
  ck('genuinely_separated_deterministic_polygon_physical_blocks',mx<.21)
  ck('true_factorization_4_distinct_origins_not_4_draws',abs(np.linalg.det(mesh)-np.prod(mesh.diagonal()))<.13)
# Exact N=1 finite comparison by Fourier series of squared geodesic distance versus two first Fourier moments.
for t in [.007,.026,.13,.33,.72]:
 k=np.arange(1,270);free=np.array([np.exp(-int(j)*t/2)*eval_genlaguerre(int(j)-1,1,int(j)*t)/j for j in k]);dist2=np.pi**2/3+4*np.sum((-1.)**k*np.exp(-k*k*t/2)*free/k**2)
 ck('sharp_N1_transport_lower_not_a_large_N_extrapolation',2*(1-np.exp(-t))-1e-11<=dist2<=2*t+1e-11)
 zdiag['N1_W2square_to_t_'+str(t)]=dist2/t
ck('wrong_gaussian_gauge_adverse_exists',neg['opposite_global_gauge_is_invalid']>40)
print(json.dumps(dict(total=sum(C.values()),counts=C,max_errors=E,negative_witnesses=neg,diagnostics=zdiag),sort_keys=True,indent=2))
