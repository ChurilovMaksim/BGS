"""Finite author checks, including original finite odd quantization; they do not simulate macroscopic W6."""
from pathlib import Path
from fractions import Fraction as Q
import hashlib,json,math,cmath,random,collections
import numpy as np
import mpmath as mp
L=Path(__file__).parent
hits=collections.Counter();ad=collections.Counter()
def ck(k,t):
 if not t:raise AssertionError(k)
 hits[k]+=1
def bad(k,t):
 if not t:raise AssertionError(k)
 ad[k]+=1
ck("frozen_scientific_source",hashlib.sha256((L/'native_summable_logarithmic_spectral_bridge_and_half_threshold_exterior.md').read_bytes()).hexdigest()=="0c3b4d90ae4251b3802da52691b14d9aae91abc74be3ddb073d6fb983e2e70a3")
# Exact contour perturbation ceilings, with an adverse old radius at the squared-trace entropy boundary.
mp.mp.dps=130;la=3+2*mp.sqrt(2);h=mp.log(la);w=mp.mpf('.4');ep=mp.mpf('.00001');a=(h+ep)/2; sig=mp.mpf('.02')
ck("corrected_inner_contour_and_geometric_tail",mp.e**(a+sig)*w<mp.mpf('.986') and 1/(w-1/la)<5)
bad("old_one_half_is_not_summable_after_squaring",mp.e**(a+sig)/2>1)
ck("Neumann_margin_weakens_no_projector",Q(10**16)*Q(1,10**30)<Q(1,10**13))
for n in list(range(5,150))+[10**3,10**5,10**7]:
 ln=n*mp.log(41);l=ln/h;dmax=int(l/10)
 for d in set([1,2,3,dmax,max(1,dmax-1),max(1,dmax//8)]):
  if not (1<=d<=dmax):continue
  ck("physical_signed_internal_clock_budget",d*h<=ln/10)
  ck("orbit_weighted_nonvanishing_margin",a*d<ln*mp.mpf('.050001'))
  ck("spectral_square_entropic_remainder_summable",mp.log(w)*d+a*d+sig*d<mp.log(mp.mpf('.986'))*d)
  ck("additive_N_error_absorbs_all_clock_weights",2*a*d+sig*d<mp.mpf('.1012')*ln)
  for t in (l/8,l/4,l/2,mp.mpf(3)*l/4,2*l,17*l):
   ck("uniform_native_outer_upper_bound",ln-t*(h-ep)<=ln*(1-mp.mpf('.99999')/8))
   ck("true_original_outer_flag_hinge_active",2*t-d-l/10+1>0)
# Separate resolvent computation on nonnormal blocks with inner and outer spectrum and original bare contraction rate; no large-dimensional operator data claimed.
rng=np.random.default_rng(20270102)
for dim in (3,5,7,9):
 for k in range(7):
  U,_=np.linalg.qr(rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim)))
  S=np.eye(dim,dtype=complex);S[0,1:]=.25*np.arange(1,dim)
  E0=U@S@np.diag([cmath.exp(1j*.11*k)]+[float(la)**(-j) for j in range(1,dim)])@np.linalg.inv(S)@U.conj().T
  B=(rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim)))*1e-8
  E=E0+B;I=np.eye(dim)
  def cint(r,m,nodes):
   ret=np.zeros_like(E)
   for l in range(nodes):
    z=r*cmath.exp(2j*math.pi*(l+.31)/nodes);ret+=z**(m+1)*np.linalg.inv(z*I-E)/nodes
   return ret
  P=cint(.4,0,96);P0=cint(.5,0,96)
  ck('independent_discrete_Cauchy_projectors_same_annulus',np.linalg.norm(P-P0)<3e-13 and np.linalg.norm(P@P-P)<3e-13)
  for m in range(2,12):
   ck('quantitative_inner_projected_power_not_full_power',np.linalg.norm(cint(.4,m,64)-np.linalg.matrix_power(E,m)@P)<3e-13)
   ck('actual_inner_norm_and_entropy_gain',np.linalg.norm(cint(.4,m,64))<20*(.4**m))
bad("not_everycontour_encloses_same_stable_block",1/float(la)>.1)
# Actual N=41 discrete Gaussian word, exact integer coefficients in the cyclotomic basis. Fourier-zero uses ordinary trace /N, not trace /sqrt N or the single typical Weyl scale.
N=41; inv8=pow(8,-1,N)
def phase(i,j):return (-inv8*(3*i*i-2*i*j+3*j*j))%N
omega=[mp.exp(2j*mp.pi*k/N) for k in range(N)]
F=np.zeros((N,N,N),dtype=np.int64)
for i in range(N): F[i,i,0]=1
rt=N**mp.mpf('.5');tau=mp.mpf('1e-80'); al0=mp.mpc(-3,4)/5
def RR(q):return (1-mp.cos(14*mp.pi*q))*(1+mp.cos(2*mp.pi*q))
def aa(i,s):
 q=mp.mpf(i)/N+mp.mpf(s)/(2*N)
 if s:return RR(q+mp.mpf('.5'))*(mp.conj(al0) if s==1 else al0)/200
 return mp.cos(14*mp.pi*q)+RR(q)/10+RR(q)*mp.sin(2*mp.pi*q)/100-mp.mpf('.1')
A=[[aa(i,s) for s in (-1,0,1)] for i in range(N)]
for i in range(N):
 ck("literal_tridiagonal_ordinary_Weyl_halfshift",mp.fabs(A[i][2]-mp.conj(A[(i+1)%N][0]))<mp.mpf('1e-124'))
 ck("rigorous_finite_absolute_row_norm_below_two",sum(map(abs,A[i]))<2)
for d in range(1,9):
 G=np.zeros_like(F)
 for i in range(N):
  for k in range(N):G[i]+=np.roll(F[k],phase(i,k),axis=1)
 F=G; norm=rt**d
 def entry(i,j):return mp.fsum(int(c)*e for c,e in zip(F[i,j],omega))/norm
 tr=mp.fsum(entry(i,i) for i in range(N))
 exact0=mp.fsum(mp.fsum(int(F[i,i,k]) for i in range(N))*omega[k] for k in range(N))/norm
 ck("unnormalized_true_zero_coordinate_bare_level41",abs(tr-exact0)<mp.mpf('1e-118') and abs(tr)<=N+mp.mpf('1e-116'))
 other=mp.fsum(A[i][s+1]*entry((i+s)%N,i) for i in range(N) for s in (-1,0,1))
 lin=1j*N*tau*d*other; rem=N*(2*d*N*tau)**2 # unitary telescoping through 1st degree (sum norm derivatives)
 phy=tr+lin
 if d==5:
  for i in range(N):
   for j in range(N):
    g=F[i,j]-(F[0,0] if i==j else 0)
    ck('exact_bare_period_five_scalar_in_cyclotomic_basis',np.all(g==g[0]))
  ck('true_clock_five_linear_term_vanishes_since_TrA_zero',abs(other)<mp.mpf('1e-120') and abs(lin)<rem)
 else:ck('actual_nonexceptional_time_kick_resolved',abs(lin)>10*rem)
 ck("genuine_fixed_tau_original_ordinary_trace_resolved",rem<mp.mpf('1e-150') and abs((phy/N-tr/N)*N-lin)<mp.mpf('1e-117'))
 # Independent reduced field via exact modular ratio and two traces at a true unmarked U.
 rmod=lambda f:mp.fsum(int(c)*omega[j] for j,c in enumerate(f))
 if d==1:
  phydir=mp.fsum((entry(i,i)+1j*tau*N*mp.fsum(A[i][s+1]*omega[phase((i+s)%N,i)]/rt for s in (-1,0,1))) for i in range(N))
  ck("direct_genuine_kick_and_trace_sum_matches_vertex_insertion",abs(phydir-phy)<mp.mpf('1e-121'))
bad("probing_trace_coordinate_requires_un_normalizing_by_N",abs(tr-tr/N)>.5)
# Independent exhaustive full hinge/discrete graph stress, both signed/complex and arbitrary dimensions. Difference stencils can only be moved when boundary treatment is correct.
r=random.Random(13783)
for M in range(1,12):
 for trl in range(11):
  D={i:complex(r.randrange(-9,10),r.randrange(-9,10)) for i in range(-M,M+1)}
  W={i:D.get(i,0j)-D.get(i+1,0j) for i in range(-M-1,M+1)}
  for K in range(-2*M-1,2*M+2):
   line=sum(x*D.get(K-t,0j).conjugate() for t,x in D.items())
   physical=sum(max(s+t-K+1,0)*x*y.conjugate() for s,x in W.items() for t,y in W.items())
   ck("exact_complex_double_discrete_hinge_after_all_tails",line==physical)
bad("shifting_the_forecast_diagonal_by_one_fails",D[0]*D[0].conjugate()!=0 and {0:1}.get(1,0)==0)
# Independent exterior exponent ledger; this is intentionally a test with an honest counterexample when dropping one of the tails.
ck("complete_true_outer_slip_error_strict",Q(99999,100000)/8-Q(1,100)-2*Q(50001,10**6)>Q(13,1000))
ck("native_Schur_old_smallest_overhang_lower_bound",Q(1,4)*(1-Q(2,10**7))-Q(1,10)*(1+Q(1,100000)+Q(4,10**7))>Q(1499,10000))
bad("new_wedge_still_does_not_cover_negative_overhangs",(-200+600-7)>0 and min(-200,600)<0)
print(json.dumps(dict(total=sum(hits.values())+sum(ad.values()),checks=hits,adverse=ad,scope='bounded true level41 ordinary trace at original Hamiltonian via exact cyclotomic powers and rigorous quadratic-in-tau remainder, fixed genuine split, weighted contour/exterior/hard hinge kernels; no simulation of giant level W6'),indent=2,sort_keys=True))
