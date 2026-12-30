if not __debug__: raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
from pathlib import Path
import math,cmath,itertools,hashlib,json
from collections import Counter
import numpy as np
from scipy.special import gammaln
from mpmath import mp
base=Path(__file__).resolve().parent
proof='native_full_unmarked_coupling_experiment_is_one_gaussian_quantum_mode.md'; sha='6c0d8dad1915d82e96badc5ee4c07ec8cc0a9da80242101bb43eba604e383ca6'
ps=[p for p in (base/proof,base.parent.parent/'mathematics'/'fixed-map'/proof) if p.is_file()]
if not ps or any(hashlib.sha256(p.read_bytes()).hexdigest()!=sha for p in ps):raise RuntimeError('missing or altered definite source')
cnt=Counter();bad=Counter();errors={};rng=np.random.default_rng(34972)
def ck(k,t):
 if not t: raise AssertionError(k)
 cnt[k]+=1
def err(k,x,tol=4e-11):
 x=float(abs(x));errors[k]=max(x,errors.get(k,0));ck(k,x<tol)
def adv(k,t):
 if t:bad[k]+=1
def tv(p,q):return abs(p-q).sum()/2
def traceD(A,B):return abs(np.linalg.eigvalsh(A-B)).sum()/2
# Real circle chronological catalog with native-derived non-product phases: exact affine phase q on each integer word.
T=np.array([[3,2],[4,3]],dtype=object)
def om(a,b):return int(a[0]*b[1]-a[1]*b[0])
raw=[np.array(p,dtype=object) for p in ((7,0),(1,0),(-7,0))];typ=np.array([.45,.05+.003j,.45]);nu=float(np.sum(abs(typ)**2))
for m,gap in ((7,2),(8,2),(9,2),(10,3),(12,4)):
 S=np.linalg.matrix_power(T,m);K=m//(gap+1);C=np.eye(2,dtype=object)-S;det=int(C[0,0]*C[1,1]-C[1,0]*C[0,1]);adj=np.array([[C[1,1],-C[0,1]],[-C[1,0],C[0,0]]],dtype=object)
 W=(S+np.eye(2,dtype=object))@adj;N=41; omits=[]; G=[]; pks=[];items=[];phs=[]
 for k in range(K+1):
  lists=[]
  for dates in itertools.combinations(range(m),k):
   if k and min((dates[(i+1)%k]-dates[i])%m or m for i in range(k))<=gap:continue
   for ty in itertools.product(range(len(typ)),repeat=k):
    s=np.array([0,0],dtype=object);f=0;z=1.
    for j in range(m):
     s=T@s
     if j in dates:
      t=ty[dates.index(j)];v=raw[t];f+=om(v,s);s=s+v;z*=typ[t]
    arg=((2*abs(det)*f+int(np.sign(det))*om(s,W@s))%(4*N*abs(det)))/(2*N*abs(det));q=cmath.exp(1j*math.pi*arg)
    lists.append((q*z,tuple(v%abs(det) for v in adj@s),z))
  G.append(lists); pk=math.factorial(k)*sum(abs(v)**2 for v,c,z in lists)/(m*nu)**k;pks.append(pk)
  # Existence and exact conditional spacing count independent of all true type phases.
  ordgood=1 if k==0 else m*math.comb(m-k*gap-1,k-1)//k
  err('circle_spacing_probability_all_multisets',pk-math.factorial(k)*ordgood/m**k)
  err('single_spatial_vector_each_chaos_norm',sum(abs(v)**2*math.factorial(k)/((m*nu)**k*pk) for v,c,z in lists)-1)
  if k>=2:adv('dropping_reference_affine_phase_changes_number_code',any(abs(v-z)>.002 for v,c,z in lists))
 # Synthetic small-gap finite catalogs can have actual congruence aliases in a few small m; explicit code distinguishes true labels when unique, never infer 200-gap theorem from them.
 aliases=len({c for l in G for v,c,z in l})!=sum(map(len,G))
 packed=sum(map(len,G));scal=np.array([k for k,l in enumerate(G) for row in l],int);U=np.zeros((packed,K+1),complex)
 for k,l in enumerate(G):U[scal==k,k]=[v*math.sqrt(math.factorial(k)/((m*nu)**k*pks[k])) for v,c,z in l]
 err('empirical_simultaneous_number_sector_orthonormality',np.linalg.norm(U.T.conj()@U-np.eye(K+1)))
 def exact(u):
  coeff=np.array([np.exp(-u*u/2)*(1j*u)**k/math.sqrt(math.factorial(k)) for k in range(K+1)])
  return U@(coeff*np.sqrt(pks))
 for u,w in itertools.product((-.9,-.65,0,.21,.65,.9,1.1),repeat=2):
  x=exact(u);y=exact(w);a=np.linalg.norm(x);b=np.linalg.norm(y);e=math.exp(-(u-w)**2/2);over=np.vdot(x,y)/a/b
  err('relative_complex_chronological_full_good_overlap',sum(math.exp(-(u*u+w*w)/2)*(u*w)**k*pks[k]/math.factorial(k) for k in range(K+1))/a/b-over)
  ck('true_off_diagonal_overlap_loss_bound',abs(over-e)<=((max(0,1-a*a)*max(0,1-b*b))**.5+(1-a*b)*e)/(a*b)+1e-12)
  t=np.arange(100);vu=np.exp(-u*u/2-gammaln(t+1)/2)*(1j*u)**t;vw=np.exp(-w*w/2-gammaln(t+1)/2)*(1j*w)**t
  err('exact_single_mode_gram_genuine_signed_couplings',np.vdot(vu,vw)-e)
  co=np.r_[U.T.conj()@(x/a),np.zeros(100-K-1)];ck('uniform_isometric_encoding_bound',np.linalg.norm(co-vu)<=math.sqrt(max(0,2*(1-a)))+2e-8)
  if u==-w and u:
   err('even_count_output_is_sign_blind',tv(abs(x/a)**2,abs(y/b)**2))
   adv('quantum_sign_information_not_number_information',abs(over)<.99)
# Actual circular 200-spacing finite occupancy vs claimed upper incl conditioning at K.
for m in (201,402,404,607,1023,1457,2050):
 for k in range(1,m//201+1):
  p=math.factorial(k)*(m*math.comb(m-200*k-1,k-1)//k)/m**k
  ck('true_gap_200_conditional_circle_bound',0<p<=1 and 1-p<=401*k*(k-1)/2/m+2e-15)
# CPTP numerator, arbitrary impurity, no dependence on true s: a common random isometry and two projection-plus-erasure channels.
for dim in (5,8,11):
 for j in range(20):
  r=dim//2;U,_=np.linalg.qr(rng.normal(size=(dim,r))+1j*rng.normal(size=(dim,r)));P=U@U.T.conj()
  X=rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim));rho=X@X.T.conj();rho/=rho.trace()
  enc=U.T.conj()@rho@U;enc[0,0]+=(1-enc.trace()).real;err('trace_preserving_common_projection_erasure',enc.trace()-1);ck('positive_common_erasure',np.linalg.eigvalsh(enc).min()>-1e-12)
  a=rng.normal(size=r)+1j*rng.normal(size=r);a/=np.linalg.norm(a);th=np.outer(a,a.conj());datum=U@th@U.T.conj()
  ck('data_processing_trace_contracts_for_all_inputs',traceD(enc,th)<=traceD(rho,datum)+1e-12)
  v=rng.normal(size=r)+1j*rng.normal(size=r);v/=np.linalg.norm(v);delt=th-np.outer(v,v.conj());eig=np.linalg.eigvalsh(delt)
  err('true_helstrom_two_state_eigenspectrum',max(abs(eig[0]+math.sqrt(max(0,1-abs(np.vdot(a,v))**2))),abs(eig[-1]-math.sqrt(max(0,1-abs(np.vdot(a,v))**2)))))
# Real Gaussian homodyne: independent physical Fourier quadrature.
from scipy.integrate import quad
for u in (-2,-.7,0,.93):
 for x in (-1.9,-.6,.15,1.4):
  f=lambda t:(2*math.pi)**(-.75)*math.exp(-t*t/4)*math.cos((u-x)*t)
  pot=quad(f,-18,18,epsabs=1e-13)[0]**2
  err('Gaussian_readout_variance_quarter_and_sign',pot-math.sqrt(2/math.pi)*math.exp(-2*(x-u)**2))
  adv('wrong_variance_one_readout_fails',abs(pot-(2*math.pi)**(-.5)*math.exp(-(x-u)**2/2))>1e-3)
mp.dps=100;literal={}
for n,H,p,d0,mu in [(38,'.00016','1.61e-12','2.4811e-8','3.7e23'),(39,'.022','.000186','.000269','2.56e28')]:
 P=mp.mpf(p);a=2*mp.mpf(H)+(P+mp.exp(-2*mp.mpf(mu)))/(1-P);risk=a*a/(2*(1+mp.sqrt(1-a*a)));classical=mp.mpf('.5')+mp.mpf(d0)
 ck('literal_two_true_hypothesis_advantage',risk<(mp.mpf('3e-8') if n==38 else mp.mpf('.0005')) and classical<(mp.mpf('.500000025') if n==38 else mp.mpf('.50027')))
 literal[str(n)]={'classical_upper':str(classical),'coherent_error_upper':str(risk)}
if len(bad)!=3 or min(bad.values())<3:raise AssertionError(bad)
print(json.dumps(dict(status='PASS',source=sha,total=sum(cnt.values()),counts=cnt,negative=bad,max_errors=errors,literal=literal,scope='Finite code, true native bare affine phases in several short catalogs, true 200 spacing combinatorics, CP compression, Helstrom and homodyne; not asymptotic proof or BGS.'),sort_keys=True,indent=2))
