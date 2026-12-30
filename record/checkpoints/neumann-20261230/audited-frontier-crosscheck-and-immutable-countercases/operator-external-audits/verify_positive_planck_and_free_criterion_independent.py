"""Independent finite matrix/point-circle checks. No asymptotic conclusion fitted from numerics."""
if not __debug__: raise RuntimeError("normal verification required")
import numpy as np, itertools, math,json,pathlib,hashlib
from scipy.linalg import eigvalsh
root=pathlib.Path(__file__).resolve().parents[1]
src={'positive':('frontier/positive/native_optimal_positive_planck_arc_certificates_and_periodic_root_profile.md','9d6232d5c4b308bf23469255982e3344445a45c62431c5db456eea7d2b4b6aee'),
'criterion':('root-criterion/planck_two_ended_return_equivalent_to_full_affine_free_shift.md','28a12f7aa4aff0b9ae47a1b6041efd217a0fb3ea023933f4f8cf9170a0cd5b55'),
'classification':('frontier/metaplectic/metaplectic_affine_free_shift_classification_and_integrable_arithmetic_local_law.md','aede675a')}
for k,(f,h) in list(src.items()):
 hh=hashlib.sha256((root/f).read_bytes()).hexdigest();assert hh.startswith(h);src[k]=hh
rng=np.random.default_rng(349650);counts={};neg={};eps={}
def check(k,ok):
 if not ok: raise AssertionError(k)
 counts[k]=counts.get(k,0)+1
def err(k,x):
 eps[k]=max(eps.get(k,0),float(x));check(k,x<1e-8)
def bad(k,y):
 if y:neg[k]=neg.get(k,0)+1
adj=lambda x:x.conj().T
unit=lambda n:np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
for L in (2,3,5,9,15):
 for it in range(19):
  pts=rng.uniform(-np.pi,np.pi,5*L); weights=.1+rng.random(len(pts))
  Z=np.exp(1j*pts[:,None]*np.arange(L));T=adj(Z)@(weights[:,None]*Z)
  for th in (-2.835,-.215,0.,1.363):
   v=np.exp(-1j*th*np.arange(L));a=np.linalg.solve(T,v);cost=1/np.vdot(v,a).real;avec=a*cost
   err('complex_Gram_point_optimizer_cost',abs(avec@T.T@avec.conj()-cost)+abs(np.vdot(v,avec)-1))
   A=T-cost*np.outer(v,v.conj()); lam,vec=np.linalg.eigh(A)
   check('maximal_atom_boundary_PSD',lam[0]>-1e-9 and lam[1]>1e-4 and abs(lam[0])<1e-9)
   check('point_overweight_is_impossible',np.linalg.eigvalsh(A-.01*cost*np.outer(v,v.conj()))[0]<-1e-5)
   # Construct the residual Toeplitz measure from its finite shift, independently of any factorization routine.
   X=np.sqrt(lam[1:])[:,None]*adj(vec[:,1:]);M=X[:,1:]@np.linalg.pinv(X[:,:-1])
   if np.linalg.cond(X[:,:-1])<1e6:
    err('singular_toeplitz_unitary_extension',np.linalg.norm(adj(M)@M-np.eye(L-1)))
    for k in range(L):
     err('residual_measure_reproduces_ALL_complex_moments',abs(np.vdot(X[:,0],np.linalg.matrix_power(M,k)@X[:,0])-A[0,k]))
   bad('opposite_phase_point_fails',abs(np.vdot(v.conj(),avec)-1)>.05)
   for N in (127,5041):
    m0=N-.5; E=T/np.linalg.norm(T,2)*.6; one=np.ones(L,complex);D=m0*np.eye(L)+E
    point=lambda M:1/np.vdot(v,np.linalg.solve(M,v)).real
    base=point(D); full=point(D+.5*np.outer(one,one.conj()));profile=.5*abs(np.mean(v))**2
    check('actual_bell_rank_one_vs_scalar',abs(full-base-profile)<=4*L/N and full>=base-1e-10)
    bad('uniform_atom_shift_false',abs((full-base)-.5)>.15)
    for t in (0.,.29/N,-1./N,1.75/N):
     mod=abs(np.mean(np.exp(1j*np.arange(L)*t)))**2
     check('trial_arc_floor',1-mod<=(L*L-1)*t*t/12+1e-10)
for n in (3,5,7,9,11):
 j=np.arange(n); labs=[(a,b) for a,b in itertools.product(range(n),repeat=2)]
 W=np.array([np.roll(np.diag(np.exp(2j*np.pi*b*j/n)),a,axis=0) for a,b in labs])
 G=sum(np.exp(-np.pi*(j+z*n)**2/n) for z in range(-7,8));g=G/np.linalg.norm(G);amb=abs(np.einsum('i,kij,j->k',g.conj(),W,g))**2
 # True centered Gaussian-comb field q_d=ambiguity^4 excluding d=0; this is a finite q with genuine signed b.
 q=amb**2;q[0]=0
 symp=np.array([[np.exp(2j*np.pi*((a*f-b*e)%n)/n) for a,b in labs] for e,f in labs])
 b=(symp@q/n).real
 phi1=sum(np.exp(-np.pi*(j+z*n)**2/(2*n)) for z in range(-5,6));phi=np.kron(phi1,phi1)
 def L(V,B):return np.einsum('rij,sij->rs',W.conj(),V@W@adj(B))/n
 def env(V,B):return np.sum(phi[:,None]*phi[None,:]*abs(L(V,B))**2)/n
 def wt(V):return abs(np.einsum('rij,ij->r',W.conj(),V)/n)**2
 I=np.eye(n);s0=env(I,I)
 conv=np.array([sum(phi[k]*phi[((u+a)%n)*n+(v+b0)%n] for k,(u,v) in enumerate(labs))/n for a,b0 in labs])
 for it in range(12):
  V=unit(n);A=unit(n);B=unit(n)
  err('two_ended_to_one_ended_exact',abs(env(V,I)-wt(V)@conv))
  check('PD_gaussian_cauchy',env(V,I)**2<=env(V,V)*s0+1e-10)
  check('arbitrary_two_end_positive_cauchy',env(A,B)**2<=env(A,A)*env(B,B)+1e-10)
  Q=L(V,V)
  ch=sum(q[h]*W[h]@V@adj(W[h])/n for h in range(n*n))
  F=np.vdot(ch,ch).real/n; D=np.sum(q[None,:]*b[:,None]*abs(Q)**2)/n
  err('exact_signed_weyl_contraction',abs(F-(b*b)@wt(V)))
  marks=np.sqrt(q/n)[:,None,None]*W; Vm=V@marks@adj(V); direct=0j
  for k in np.flatnonzero(q):
   direct+=np.einsum('sij,sij->',marks[k]@Vm@adj(marks[k]),Vm.conj())/n
  err('independent_replica_crossed_Wick',abs(direct-D))
  # Unsigned b after erasing negative entries is a different observable on dense random unitaries.
  bad('discarding_signed_modes_changes_replica',abs(np.sum(q[None,:]*np.maximum(b,0)[:,None]*abs(Q)**2)/n-D)>1e-4)
  U=W[((n//2)*n+2)%(n*n)];err('translated_axis_never_scrambles_two_ended',abs(env(U,U)-s0))
  for x in (0,1.0,2.3):
   mask=np.array([np.hypot(min(a,n-a),min(bb,n-bb))<=x*np.sqrt(n) for a,bb in labs])
   check('genuine_Planck_mass_bound_weighted',wt(V)[mask].sum()*conv[mask].min()<=math.sqrt(env(V,V)*s0)+1e-10)
for p,nmax in ((3,5),(5,4),(7,3),(41,2)):
 for ell in range(1,nmax+1):
  n=p**ell;hist=np.bincount(np.arange(n)**2%n,minlength=n)
  for x in range(1,n):
   y=x;r=0
   while y%p==0:y//=p;r+=1
   target=0 if r%2 or pow(y,(p-1)//2,p)!=1 else 2*p**(r//2)
   check('actual_unheated_shear_multiplicities',hist[x]==target)
  for m in (-n,-n//2,-p,-1,0,1,2,p,n-1,n):
   tr=hist@np.exp(2j*np.pi*(m*np.arange(n)%n)/n)
   err('raw_shear_absolute_trace_gcd',abs(abs(tr)**2/n-math.gcd(m,n)))
  err('complete_gcd_period',abs(sum(math.gcd(m,n) for m in range(1,n+1))/n-1-(1-1/p)*ell))
  check('multiplicity_and_gap_counter',all(hist[(j+np.arange(p))%n].max()>=2 for j in range(n)) and sum(hist)==n)
  for h in (1,2,3,7):
   T=np.array([[1,0],[2*h,1]]);err('shear_fixed_time_limit',abs(2/np.sqrt(2+np.sum(T*T))-1/np.sqrt(1+h*h)))
check('adverse_sets_nonempty',all(v>=8 for v in neg.values()))
print(json.dumps({'status':'PASS','signed':src,'counts':counts,'total':sum(counts.values()),'negative':neg,'max_errors':eps},sort_keys=True,indent=2))
