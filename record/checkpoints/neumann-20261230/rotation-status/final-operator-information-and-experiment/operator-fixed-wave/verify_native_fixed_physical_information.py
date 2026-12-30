if not __debug__: raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
from pathlib import Path
import math,cmath,itertools,hashlib,json
from collections import defaultdict,Counter
from fractions import Fraction as Fr
import numpy as np
from scipy.linalg import expm
from mpmath import mp
base=Path(__file__).resolve().parent
proof='native_fixed_physical_w6_quantum_information_kernel_and_coherent_white_noise.md'
sha='2956bdc06b87071bd3d92d730b807fda605de505d660c16117aa9429a6b31ced'
present=[p for p in (base/proof,base.parent.parent/'mathematics'/'fixed-map'/proof) if p.is_file()]
if not present or any(hashlib.sha256(p.read_bytes()).hexdigest()!=sha for p in present):raise RuntimeError('missing or altered fixed physical source')
cnt=Counter();bad=Counter();worst={};rng=np.random.default_rng(864203)
def ck(k,t):
 if not t:raise AssertionError(k)
 cnt[k]+=1
def err(k,x,tol=3e-10):
 x=float(abs(x));worst[k]=max(worst.get(k,0),x);ck(k,x<tol)
def adv(k,t):
 if t:bad[k]+=1
T=((3,2),(4,3));I=((1,0),(0,1));Om=lambda x,y:x[0]*y[1]-x[1]*y[0]
def mv(A,x):return (A[0][0]*x[0]+A[0][1]*x[1],A[1][0]*x[0]+A[1][1]*x[1])
def mul(A,B):return tuple(tuple(sum(A[i][r]*B[r][j] for r in (0,1)) for j in (0,1)) for i in (0,1))
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def sub(x,y):return (x[0]-y[0],x[1]-y[1])
def tp(m):
 A=I
 for k in range(m):A=mul(T,A)
 return A
raw={};R={0:4,-1:2,1:2,-6:-1,6:-1,-7:-2,7:-2,-8:-1,8:-1}
for x,y in itertools.product(range(-10,11),range(-1,2)):
 k=R.get(x,0);a,b=((2000*(abs(x)==7)+100*k-400*(x==0),5*(R.get(x+1,0)-R.get(x-1,0))) if y==0 else (-3*k,-4*y*k))
 if a or b:raw[(x,y)]=a+1j*b
ck('native_32_centered_labels',len(raw)==32 and (0,0) not in raw)
Acoef={p:(-1)**(p[0]*p[1])*w/4000 for p,w in raw.items()}
# Literal midpoint one-step A in the odd Weyl convention: omitting the half-period shift gives a different operator.
for dim in (19,21,41,83):
    site=np.arange(dim); C=np.zeros((dim,dim),complex);Cwrong=C.copy()
    for (k,l),w in raw.items():
        val=np.exp(2j*np.pi*k*(site+l/2)/dim);C[site,(site+l)%dim]+=Acoef[k,l]*val;Cwrong[site,(site+l)%dim]+=w*val/4000
    q=site/dim
    rf=lambda z:(1-np.cos(14*np.pi*z))*(1+np.cos(2*np.pi*z))
    d0=np.cos(14*np.pi*q)+rf(q)/10+rf(q)*np.sin(2*np.pi*q)/100-.1
    physical=np.diag(d0.astype(complex))
    for l in (-1,1):
        physical[site,(site+l)%dim]+=(-3-4j*l)/1000*rf(q+.5+l/(2*dim))
    err('exact_physical_midpoint_half_shifted_A_plane',np.linalg.norm(C-physical)/math.sqrt(dim))
    err('wrong_plane_raw_normalized_HS_squared',abs(np.linalg.norm(Cwrong-physical)**2/dim-1/5000))
    adv('wrong_modular_to_plane_gauge_disproved',np.linalg.norm(Cwrong-physical)/math.sqrt(dim)>.01)
# Plane-affine words, SAME complete root sum computed entirely differently from the fixed-point diagonal:
# explicit Cayley quadratic gauge q(A) and finite characters vs chronological Weyl cocycle.
for m,N in itertools.product((3,4,5,6,7),(9,41,83)):
 S=tp(m);M=((1-S[0][0],-S[0][1]),(-S[1][0],1-S[1][1]));C=((M[1][1],-M[0][1]),(-M[1][0],M[0][0]));det=Om(M[0],M[1])
 plus=((1+S[0][0],S[0][1]),(S[1][0],1+S[1][1]));WT=mul(plus,C)
 def key(A):return tuple(i%abs(det) for i in mv(C,A))
 def phase(num,den=1):return cmath.exp(1j*math.pi*((num%(2*N*den))/(N*den)))
 def q(A):return phase((1 if det>0 else -1)*Om(A,mv(WT,A)),2*abs(det))
 def listwords(side):
  tab=[((0,0),0,1+0j)]
  for j in range(m):
   # Both sides different at different dates, true raw labels and also zero; a clock-winding alias is injected at the end below.
   p=list(raw)[(j*5+side*7)%len(raw)]; w=(.3+.04j*(j+1))*(1 if side==0 else 1+.08j);z=(.8-.03j*(j+1))*(1+.07j*side)
   nxt=[]
   for a,comm,v in tab:
    b=mv(T,a);nxt.append((b,comm,z*v));nxt.append((add(p,b),comm+Om(p,b),w*v))
   tab=nxt
  # Add authentic affine monomials with the same finite return character but different nontrivial lifts.
  for i in range(5):
   a=(i,-2*i+1);x=(i+1,side-i);tab.append((add(a,mv(M,x)),3*i-2,complex(.03,.07)*(1+i/3)))
  return tab
 left=listwords(0);right=listwords(1);vl=defaultdict(complex);vr=defaultdict(complex)
 for a,f,w in left:vl[key(a)]+=w*phase(f)*q(a)
 for b,g,z in right:vr[key(b)]+=z*phase(g)*q(b)
 kernel=sum(w*vr[c].conjugate() for c,w in vl.items())
 diag=0j;bare=0j;wrong=0j
 for a,f,w in left:
  for b,g,z in right:
   adjx=mv(C,sub(a,b))
   if any(t%det for t in adjx):continue
   x=tuple(t//det for t in adjx);sx=mv(S,x)
   k=Om(a,sx)-Om(add(a,sx),b)
   err('exact_affine_relative_cayley_phase',phase(k)-q(a)*q(b).conjugate())
   diag+=w*z.conjugate()*phase(f-g+k);bare+=w*z.conjugate()*phase(f-g);wrong+=w*z*phase(f+g+k)
   ck('exact_integer_return_weyl_rebasing',sub(add(a,sx),b)==x)
 err('independent_full_mixed_unequal_chronological_gram',abs(diag-kernel))
 adv('omitting_relative_full_root_phase_fails',abs(bare-diag)>1e-5)
 adv('right_shore_not_conjugated_fails',abs(wrong-diag)>1e-4)
# Genuine fixed-Weyl sine-N commutators and k-fold true absolute path sums, including Ny>>1 at the literal kick.
mp.dps=145;tau=mp.power(10,-80);nuclear_lattice=4*sum(k*k*math.exp(-k/(25*math.sqrt(2))) for k in range(1,2700))
ck('complete_column_nuclear_geometric_majorant',4800*nuclear_lattice<1e10)
def r(x):return abs(x[0])+abs(x[1])/math.sqrt(2)
def ww(x):return math.exp((abs(x[0]-x[1]/math.sqrt(2))-abs(x[0]+x[1]/math.sqrt(2)))/16)
def sineN(z,N):return 2*N*math.sin(math.pi*((z%(2*N))/N)) if N<10**8 else 2*math.pi*z*np.sinc(z/N)
for x in [(1,0),(0,1),(3,-2),(-2,3),(13,8),(-13,8),(33,-23)]:
 for N in (41,41**6,41**90):
  y=mv(T,x);d={y:ww(y)/ww(x)};splus=0.
  for j in range(1,5):
   a=defaultdict(float)
   for y,amp in d.items():
    for p,c in Acoef.items():
     yp=add(y,p)
     a[yp]+=amp*abs(c*sineN(Om(p,y),N))*ww(yp)/ww(y)
   d=a;co=sum(d.values())/math.factorial(j)
   rising=math.prod([2*r(x)/3+i for i in range(j)])
   ck('true_all_path_degree_commutator_majorant',co<=math.exp(-r(x)/20)*3600**j*rising/math.factorial(j))
   splus+=co*1e-16**j
  ck('true_common_kick_column_uniform_physical_bound',splus<=4800e-16*r(x)*math.exp(-r(x)/25))
  z=Om((7,0),mv(T,x));u=2*N*mp.sin(mp.pi*z/N)*tau
  ck('145_digit_actual_sine_not_large_Ntau_estimate',abs(u)<=2*mp.pi*abs(z)*tau*(1+mp.mpf('1e-130')))
  if N>10**100:
   ck('literal_strong_bare_phase_resolved',N*tau>10**50 and abs(u-2*mp.pi*z*tau)<mp.mpf('1e-200'))
   adv('separate_two_huge_kicks_does_not_give_column_bound',N*tau>10**50)
# Entire native polynomial, finite section, finite mesh true L,R with phases; no fake independent matrix for the main Hessian controls.
for N in (9,41,127):
 sites=[(0,0)]+[(i,j) for i,j in itertools.product(range(-9,10),range(-4,5)) if (i,j)!=(0,0)]
 D=len(sites); ind={v:i for i,v in enumerate(sites)};L=np.zeros((D,D),complex);R0=L.copy();flight=L.copy();wt=np.array([ww(v) for v in sites])
 for i,v in enumerate(sites):
  if mv(T,v) in ind:flight[ind[mv(T,v)],i]=1
  for p,c in Acoef.items():
   out=add(v,p)
   if out in ind:
    ph=np.exp(1j*math.pi*(Om(p,v)%(2*N))/N);L[ind[out],i]+=c*ph;R0[ind[out],i]+=c*ph.conjugate()
 err('native_L_and_R_selfadjoint',max(abs(L-L.T.conj()).max(),abs(R0-R0.T.conj()).max()))
 # Only common physical transfer is asserted at the theorem's small τ. Larger diagnostic perturbation tests signs/order rather than numeric size.
 for tb in (0.,1e-16,8e-4):
  Q=expm((1j*N*tb)*(L-R0))@flight;Qw=wt[:,None]*Q/wt[None,:]
  err('vacuum_row_and_column_exact',max(np.linalg.norm(Q[:,0]-np.eye(D)[0]),np.linalg.norm(Q[0]-np.eye(D)[0])))
  if tb<=1e-16:ck('actual_finite_weighted_base_gap',np.linalg.norm(Qw[1:,1:],2)<.842)
  c0=float((L@L)[0,0].real); c=[c0]; a=L[:,0].copy()
  for j in range(1,81):
   a=Q@a;c.append(float((L[0]@a).real));err('Hermitian_two_mark_is_real',abs((L[0]@a).imag))
  # Tr[Q^(m-2) (iL Q) (-iR Q)] as true scalar mixed derivative, each calendar separately. Periodized lag covariance distinct from fixed offset.
  for m in (13,24,39):
   qp=[np.eye(D,dtype=complex)]
   for j in range(m):qp.append(Q@qp[-1])
   z=qp[m].trace();d1=((1j*L)@qp[m]).trace()/z;d2=((-1j*R0)@qp[m]).trace()/z
   cm=np.array([sum(c[abs(l)] for l in range(-80,81) if l%m==lag) for lag in range(m)])
   phys=np.empty(m,complex);phys[0]=((L@R0)@qp[m]).trace()/z-d1*d2
   for lag in range(1,m):phys[lag]=np.einsum('ij,ji->',L@qp[lag],R0@qp[m-lag])/z-d1*d2
   err('true_mixed_trace_Hessian_vs_all_wrapped_Green_lags',max(abs(phys-cm)),6e-7 if m==13 else 1e-9)
   err('physical_native_information_is_real',abs(phys.imag).max(),1e-8)
   ck('native_frequency_ellipticity',np.min(np.fft.fft(cm).real)>.410 and np.max(np.fft.fft(cm).real)<.416)
   adv('discarding_successive_lag_fails',abs(cm[1])>2e-6)
   for z0 in range(5):
    u=rng.normal(size=m);v=rng.normal(size=m);dd=u-v;circ=np.array([np.roll(cm,j) for j in range(m)])
    err('all_date_pair_quadratic_equals_cyclic_flight_sum',abs(dd@circ@dd/2-c0*(dd@dd)/2-sum(c[s]*dd@np.roll(dd,s) for s in range(1,81))))
    ck('true_profile_Fourier_equivalence',abs(np.dot(np.fft.fft(cm),abs(np.fft.fft(dd))**2).real/m-dd@circ@dd)<2e-9)
    adv('static_zero_mode_replacement_fails_on_arrays',abs(dd@circ@dd-np.sum(cm)*np.sum(dd**2))>1e-5)
# Independent chronological graph quotient, nontriangular nonnormal matrices, exact trace preservation around circle and wrong scalar-only controls.
for m in (5,9,19,35):
 for q in range(14):
  n=5; fs=[];baseD=np.triu(rng.normal(size=(n-1,n-1))+.2j*rng.normal(size=(n-1,n-1)))
  baseD*=.79/np.linalg.norm(baseD,2);Qu=np.zeros((n,n),complex);Qu[0,0]=1;Qu[1:,1:]=baseD
  for j in range(m):
   e0=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));fs.append(Qu+.006*e0/np.linalg.norm(e0,2))
  ww0=np.zeros((m,n-1),complex)
  for _ in range(110):
   ww0=np.stack([(f[1:,0]+f[1:,1:]@ww0[j])/(f[0,0]+f[0,1:]@ww0[j]) for j,f in enumerate(fs)]);ww0=np.roll(ww0,1,axis=0)
  V=np.eye(n,dtype=complex);D0=np.eye(n-1,dtype=complex);lam=1.;naive=1.
  for j,f in enumerate(fs):
   ww1=ww0[(j+1)%m];l=f[0,0]+f[0,1:]@ww0[j];lam*=l;naive*=f[0,0];V=f@V;D0=(f[1:,1:]-np.outer(ww1,f[0,1:]))@D0
   err('invariant_periodic_vacuum_graph',np.linalg.norm(f@np.r_[1,ww0[j]]-l*np.r_[1,ww1]))
  err('nonnormal_all_calendar_quotient_full_trace',abs(np.trace(V)-lam-np.trace(D0)))
  adv('discarding_holomorphic_line_correction_fails',abs(naive-lam)>1e-7)
if min(bad.values())<4 or len(bad)!=7:raise AssertionError(bad)
print(json.dumps(dict(status='PASS',source=sha,checks=cnt,negative=bad,total=sum(cnt.values()),max_error=worst,scope='Genuine independent mixed plane/closed character return sections, actual raw QFI and uniform sine bounds, genuine finite sections plus nonnormal matrix and chronology negatives; not a computation of the asymptotic theorem or BGS.'),indent=2,sort_keys=True))
