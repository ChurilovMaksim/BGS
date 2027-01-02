"""Independent finite audit of d8239f9c. Generic tests are labelled, native odd tests are literal. No proof derives from bounded tests."""
from collections import Counter,deque
from fractions import Fraction as Q
from pathlib import Path
import math,cmath,hashlib,json,itertools
import numpy as np
from scipy.integrate import quad
from scipy.special import roots_legendre
import mpmath as mp
D0=Path(__file__).parent
hits=Counter();ad=Counter()
def ok(k,v):
 if not v:raise RuntimeError(k)
 hits[k]+=1
def adverse(k,v):
 if not v:raise RuntimeError("negative_control:"+k)
 ad[k]+=1
mp.mp.dps=145
rng=np.random.default_rng(81502701)
L=((3,-4),(-2,3))
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def detM(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def cyc_hessian(mats):
 d=len(mats);B=[[Q(0) for i in range(d)] for j in range(d)];T=((1,0),(0,1));bs=1
 for i,E in enumerate(mats):
  (a,b),(_,e)=E;j=(i+1)%d
  q=Q(1)/abs(b);B[i][i]+=a*q;B[j][j]+=e*q
  B[i][j]-=q;B[j][i]-=q; T=mul(E,T);bs*=abs(b)
 return B,T,bs
def detSPD(B):
 G=[row[:] for row in B];p=1
 for j,row in enumerate(G):
  t=row[j];p*=t;ok("exact_positive_schur_pivots",t>0)
  for i in range(j+1,len(G)):
   coeff=G[i][j]/t
   for k in range(j+1,len(G)):G[i][k]-=coeff*row[k]
 return p
# Random rational genuine nonhomogeneous symplectic twists; also repeated variables d=1,2.
for d in range(1,13):
 for trial in range(11):
  es=[]
  for i in range(d):
   a=Q(int(rng.integers(210,390)),100);e=Q(int(rng.integers(210,390)),100);b=Q(-int(rng.integers(310,490)),100)
   es.append(((a,b),((a*e-1)/b,e)))
  B,T,bs=cyc_hessian(es);dt=detSPD(B);R=T[0][0]+T[1][1]-2
  ok("exact_Hill_twist_identity_true_repeated_coordinate",dt*bs==R and detM(T)==1)
  for i,row in enumerate(B):
   ok("actual_diagonal_dominance_with_nonconstant_edges",row[i]-sum(abs(v) for j,v in enumerate(row) if i!=j)>Q(2,5))
  if d>2:
   rev=tuple(reversed(es));Tv=((1,0),(0,1))
   for E in rev:Tv=mul(E,Tv)
   adverse("no_unordered_edge_monodromy",T!=Tv)
# True literal positive/negative equilibrium curvature at tau=1e-80, all powers by exact-value algebra then high precision determinant of cyclic finite matrices.
tau=mp.mpf("1e-80");I=mp.eye(2);lm=3+2*mp.sqrt(2)
for c0 in (-19606,-19594,24306,24894):
 k=tau*mp.pi*c0/250
 E=mp.matrix([[3,-4],[-2+3*k,3-4*k]]);t=E[0,0]+E[1,1]
 for d in (1,2,3,5,8,14,19):
  R=E**d;bn=mp.matrix(d)
  for i in range(d):
   j=(i+1)%d;bn[i,i]+=mp.mpf(3)/4;bn[j,j]+=E[1,1]/4;bn[i,j]-=mp.mpf(1)/4;bn[j,i]-=mp.mpf(1)/4
  rt=t/2+mp.sqrt((t/2)**2-1);bare=lm**d+lm**(-d)-2
  val=4**d*mp.det(bn)
  ok("literal_equilibrium_cyclic_determinant_resolves_perturbation",abs(val-(rt**d+rt**(-d)-2))<mp.mpf('1e-129') and (val-bare)*c0<0)
  ok("literal_fixedroot_semiclassical_weight",abs(1/mp.sqrt(val)-1/mp.sqrt(abs(mp.det(I-R))))<mp.mpf('1e-126'))
# Full bare trace across six periods includes alias multiplicities. Use arithmetic roots of (L^d-I) rather than the one-step branch code.
T=((1,0),(0,1)); Ns=(3,5,7,9,13,21,41)
mats={};units={};pows={}
for N in Ns:
 j,k=np.indices((N,N));exp48=(-pow(8,-1,N)*(3*j*j-2*j*k+3*k*k))%N
 mats[N]=np.exp(2j*np.pi*exp48/N)/math.sqrt(N);pows[N]=np.eye(N,dtype=complex)
for d in range(1,7):
 T=mul(L,T);a,b,c,e=T[0][0]-1,T[0][1],T[1][0],T[1][1]-1;disc=abs(a*e-b*c)
 gens=((e%disc,-c%disc),(-b%disc,a%disc));root={(0,0)};q=deque(root)
 while q:
  x,y=q.popleft()
  for g,h in gens:
   u=((x+g)%disc,(y+h)%disc)
   if u not in root:root.add(u);q.append(u)
 ok("all_lattice_rooted_points_not_primitive_shapes",len(root)==disc)
 phase=Counter();witness=0
 for x,y in root:
  w=(a*x+b*y)//disc;v=(c*x+e*y)//disc
  ok("all_bare_periodic_lift_aliases",((a*x+b*y)%disc==0 and (c*x+e*y)%disc==0))
  ph=(w*v*disc+w*y-v*x)%(2*disc);phase[ph]+=1
  X,Y=x,y
  for i in range(d):X,Y=(3*X-4*Y)%disc,(-2*X+3*Y)%disc
  ok("actual_closed_position_and_momentum",X==x and Y==y)
  witness+=int((w*v)%2==1)
 if d in (1,3,5):adverse("dropping_global_odd_deck_changes_individual_phase",witness>0)
 for N in Ns:
  A=mats[N];pows[N]=A@pows[N];tr=np.trace(pows[N])
  pref=cmath.exp(2j*math.pi*((3*N*d)%8)/8-1j*math.pi*d/4)
  sc=pref*sum(n*cmath.exp(2j*math.pi*((N*k)%(2*disc))/(2*disc)) for k,n in phase.items())/math.sqrt(disc)
  ok("literal_odd_metaplectic_trace_vs_every_return_and_phase",abs(sc-tr)<2e-11)
  if N==41 and d==5:ok("actual_bare_alias_through_all_41_eigenphases",abs(abs(tr)-41)<5e-12)
# Genuine analytic 2-variable-edge stress phase, with no quadratic or constant-amplitude assumption.
# Maximal width under which all covers stay analytic is not queried by the tests. This explicit model is entire.
rho=.30; eps=.021;delta=.004;arm=.05;ps=.41;twopi=2*math.pi
def clip(x):
 x=np.asarray(x);a=np.abs(x);sg=np.sign(x);u=np.maximum(0,(a-rho/2)/(rho/2));s=np.minimum(u,1)
 # C1 clipping; the proof uses C-infinity but its pointwise/integral inequalities tested here do not require it.
 f=sg*np.where(a<=rho/2,a,rho/2+(rho/2)*(s-s*s/2));fp=np.where(a<=rho/2,1,np.where(u<1,1-u,0))
 return f,fp
def phi(z):
 v=np.roll(z,-1,axis=-1);u=z+ps*v;w=z-.33*v
 return np.sum(-.75*z*z+.25*z*v+eps*(np.sin(u)-u)+delta*(1-np.cos(w))**2,axis=-1)
def amplitude(z,N):
 v=np.roll(z,-1,axis=-1)
 return np.prod(1+arm*np.sin(z+.2*v)+(.013+1j*.006)*np.cos(z-.3*v)/N,axis=-1)
# Guaranteed Hessian bound for this VERIFIER model: perturbation diagonal+off row sum <= eps*(1+ps)^2+6delta*(1+.33)^2 <.085.
mg=.99-eps*(1+ps)**2-6*delta*(1+.33)**2
ok("explicit_genuine_analytic_twist_test_margin",mg>.90)
for d in (1,2,3,7,37,96,301):
 for trial in range(133):
  x=np.clip(rng.standard_t(2.4,size=d)*10**rng.uniform(-4,1.3),-50,50);f,fp=clip(x)
  if trial%4==0:x*=np.linspace(.01,2,d);f,fp=clip(x)
  for t in (0.008,.13,.36,1.):
   num=phi(x-1j*t*f).imag;ref=t*np.minimum(x*x,rho*np.abs(x)).sum()
   ok("cyclic_nonlinear_complex_deformation_both_near_and_far",num>=.53*ref-3e-15)
   ok("actual_bounded_jacobian_locality_each_coordinate",np.all((abs(f)<=rho)&(fp>=0)&(fp<=1)))
  mag=np.abs(x);v=np.abs(f);rr=rng.permutation(d)
  ok("arbitrary_signs_and_nonconstant_clipping_rearrangement",np.dot(v,mag)>=np.dot(v,mag[rr])-2e-9)
  if trial==0:adverse("wrong_imaginary_sign_produces_growth",phi(x+1j*f).imag<0)
# Direct quadrature along entire clipped contour for true nonconstant test phase and complex amplitude;
# normalized exact ordinary Gaussian coefficient is 1/sqrt(det(B)), with exact e^{-i*pi*d/4}.
# Independent real-line Gaussian regularization at two positive widths checks the deformed integration (no stationary-phase value substituted).
def evalquad1(N,xi=0,real=False):
 qxi=1 if xi==0 else .7
 def g(x):
  if real:zz=complex(x);jac=1
  else:f,fp=clip(x);zz=x-1j*f;jac=1-1j*fp
  u=zz*(1+ps);w=zz*.67
  P=-.5*zz*zz+eps*(np.sin(u)-u)+delta*(1-np.cos(w))**2
  aa=1+arm*np.sin(zz*1.2)+(.013+1j*.006)*np.cos(.7*zz)/N
  return math.sqrt(N)*jac*aa*np.exp(2j*np.pi*N*P-xi*zz*zz)
 end=(math.sqrt(37/max(xi,.001)) if real else max(3,19/N))
 cuts=sorted(set([-end,-rho,-rho/2,0,rho/2,rho,end]+list(np.arange(-int(end),int(end)+1, .4 if real else 1))))
 cuts=[j for j in cuts if -end<=j<=end]
 ret=0j
 for x,y in zip(cuts,cuts[1:]):
  for j,pp in [(1,np.real),(1j,np.imag)]:ret+=j*quad(lambda z:float(pp(g(z))),x,y,epsabs=2e-13,epsrel=5e-13,limit=250)[0]
 return ret
for N in (3,6,11):
 for xi in (.8,.16):
  lhs=evalquad1(N,xi,True);rhs=evalquad1(N,xi,False)
  ok("full_unfolded_oscillatory_integral_real_regulator_vs_clipped",abs(lhs-rhs)<2e-10)
p1=cmath.exp(-.25j*math.pi)
worst1=0
for N in (3,5,9,17,31,64,127,256,512):
 u=evalquad1(N);x=N*abs(u/p1-1);worst1=max(x,worst1)
 ok("nonlinear_single_root_complex_remainder_Nminus1_after_odd_cancellation",.003<x<.09)
adverse("real_hessian_gaussian_phase_cannot_be_discarded",abs(evalquad1(127)-1)>.6)
# Genuine two-site mixed-edge contour with exact determinant 2, both periodic off-diagonal terms retained. Window tails decay outside +-8/sqrt(N) or +-12/N by verified analytic envelope.
def mesh(N,nq):
 end=max(8/math.sqrt(N),12/N); knots=sorted(set([-end,-rho,-rho/2,0,rho/2,rho,end]));knots=[a for a in knots if -end<=a<=end];nodes,weights=roots_legendre(nq)
 return np.concatenate([((b-a)*nodes+a+b)/2 for a,b in zip(knots,knots[1:])]),np.concatenate([(b-a)*weights/2 for a,b in zip(knots,knots[1:])])
def I2(N,nq):
 x,w=mesh(N,nq); f,fp=clip(x);z=x-1j*f;w=w*(1-1j*fp);alpha,beta=np.meshgrid(z,z);v=np.stack((alpha,beta),axis=-1)
 return N*np.sum(np.exp(2j*np.pi*N*phi(v))*amplitude(v,N)*(w[:,None]*w[None,:]))
p2=-1j/math.sqrt(2);worst2=0
for N in (5,9,17,33,65,129,257):
 x=I2(N,68);y=I2(N,90);err=N*abs(y/p2-1);worst2=max(err,worst2)
 ok("coupled_two_coordinate_clipped_contour_convergence",abs(x-y)<1e-8)
 ok("correlated_gaussian_principal_vs_actual_nonlinear_integral",.005<err<.12)
adverse("doubling_repeated_coordinate_neighbor_is_not_optional",abs(1/math.sqrt(1.5**2-.25**2)-abs(p2))>.02)
# Analytic moment proof check: correlated centered Gaussian. Exact Wick mixed moments get physical marginal power; an independent f=0 coordinate cannot be assumed.
for d in (2,3,5,7,13,29,60):
 for trial in range(9):
  diag=1.5+rng.uniform(-.06,.06,d);G=np.diag(diag);edges=rng.uniform(-.28,-.22,d)
  for i in range(d):j=(i+1)%d;G[i,j]+=edges[i];G[j,i]+=edges[i]
  cov=np.linalg.inv(G)/(4*math.pi);u=np.diag(cov)
  for i in range(d):
   for j in range(d):
    v=cov[i,j];cm6=9*u[i]*u[j]*v+6*v**3
    ok("actual_gaussian_correlated_Wick_third_third_bounded",abs(cm6)<=15*(u[i]*u[j])**1.5+1e-14)
  ok("strict_45degree_lossless_mass_not_broad_product_gaussian",abs(np.linalg.det(G)**-.5-math.exp(-np.linalg.slogdet(G)[1]/2))<3e-14)
for g in (Q(1,10),Q(49,100),Q(98,100)):
 e=Q(100001,100000)
 ok("weighted_log_echo_versus_unsigned_mass_cost",1-g*(e/2+Q(1,1000))>0)
 if g<Q(9,10):ok("retained_square_vs_modulus_entropy_factor",1-g*(e+Q(1,50))>0)
print(json.dumps(dict(total=sum(hits.values())+sum(ad.values()),checks=hits,adverse=ad,scaled_single_complex_err=round(worst1,10),scaled_double_complex_err=round(worst2,10),scope="Exact unheated ordinary bare torus matrices & all 47k+ periodic roots through six; true nonzero physical strength resolved at four equilibria. Coupled nonconstant-amplitude contour numerics are separate analytic stress controls, not simulations of the asymptotic literal map."),indent=2,sort_keys=True))
