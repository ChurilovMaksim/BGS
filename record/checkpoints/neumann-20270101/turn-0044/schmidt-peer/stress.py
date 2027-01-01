import sys,json,hashlib,itertools,math
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
import numpy as np
from scipy.linalg import block_diag,expm,logm,polar
BASE=Path(__file__).resolve().parents[2];D=BASE/'paired_rank_jan1';rng=np.random.default_rng(41344);C={};diag={}
def ck(n,b):C[n]=C.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
for p,h in [('native_multiscale_bott_schmidt_dimension.md','3441f6b97bdcc758db950074794a98b81776cc6065f40ebc3e551948762a03c7'),('native_all_cut_ppt_mixture_winding_gap.md','17dc67507d4433202e764fdb8b2e96ec1a76e4e38c930c4def36ff4381d1e717')]:
 ck('frozen_source',hashlib.sha256((D/p).read_bytes()).hexdigest()==h)
def st(A):return A.swapaxes(-1,-2).conj()
def hs(A):return np.vdot(A,A).real
def nuc(A):return np.linalg.svd(A,compute_uv=False).sum()
def herm(n):
 A=(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))/(2*np.sqrt(n));return A+st(A)
def haar(n):
 q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));z=np.diag(r);return q*(z/abs(z))[None,:]
# Actual analytic principal log via series diagonalization (not naive commuting approximation),
# two independent offdiagonal errors at widely different scales, random complex P.
for n,d in ((4,1),(7,3),(10,4),(14,7)):
 for scale in (1e-1,1e-2,1e-4,1e-6):
  for rep in range(10):
   J=haar(n)[:,:d];P=J@st(J);Q=np.eye(n)-P
   # Random block preserving P plus independent off-diagonal rotations; all commutators cut-free.
   U=haar(n);J=U[:,:d];P=J@st(J);Q=np.eye(n)-P
   def unit(a):
    H=block_diag(herm(d),herm(n-d))*.07+scale*herm(n)
    return U@expm(1j*H)@st(U)
   X,Y=unit(0),unit(1);E=max(hs(Q@X@J),hs(Q@Y@J))/d
   x=polar(st(J)@X@J)[0];y=polar(st(J)@Y@J)[0]
   ck('trace_polar_cost_squared_true_leakage',nuc(st(J)@X@J-x)/d<=E+1e-12 and nuc(st(J)@Y@J-y)/d<=E+1e-12)
   C0=X@Y@st(X)@st(Y);c=x@y@st(x)@st(y);T=C0-np.eye(n);t=st(J)@T@J
   ck('compressed_commutator_actual_trace_norm_orderE',nuc(st(J)@C0@J-c)/d<=40*E+1e-12)
   ck('both_exterior_direction_squared_energy',hs(Q@C0@J)/d+hs(st(J)@C0@Q)/d<=40*E+1e-12)
   if np.linalg.norm(T,2)<.33 and np.linalg.norm(c-np.eye(d),2)<.5:
    L=logm(C0);l=logm(c);err=nuc(st(J)@L@J-l)/d
    ck('true_compressed_principal_log_trace_orderE',err<=100*E+1e-10)
    md('max_log_trace_to_squared_exterior',err/max(E,1e-30))
    ck('actual_compressed_commutator_principal_integer',abs(np.trace(l)/(2j*np.pi)-round((np.trace(l)/(2j*np.pi)).real))<1e-8)
    for r in (2,3,4,5,6):
     diff=nuc(st(J)@np.linalg.matrix_power(T,r)@J-np.linalg.matrix_power(t,r))/d
     ck('actual_log_power_excursion_bound',diff<=100*r*r*np.linalg.norm(T,2)**(r-2)*E+1e-10)
# Positive matrix-valued POVM effects, different complex grids and conjugate second effects.
# Exact finite identity with dependent physical joining; no scalar independence assumption.
for n in (3,4,5):
 for rep in range(15):
  U,V=haar(n),haar(n);A=[np.outer(U[:,j],U[:,j].conj()) for j in range(n)];B=[np.outer(V[:,j],V[:,j].conj()) for j in range(n)]
  J=haar(n*n)[:,:min(3,n)];d=J.shape[1];p=rng.uniform(0,1,size=n);q=rng.uniform(0,1,size=n)
  for k in (-3,-1,0,1,3):
   X=sum(np.exp(2j*np.pi*k*t)*a for t,a in zip(p,A));Y=sum(np.exp(-2j*np.pi*k*t)*b for t,b in zip(q,B))
   M=sum((np.exp(2j*np.pi*k*(i+j))*st(J)@np.kron(a,b.conj())@J for i,a in zip(p,A) for j,b in zip(q,B)))
   ck('true_negative_label_then_conjugate_sums_symbols',np.max(abs(M-st(J)@np.kron(X,Y.conj())@J))<1e-11)
  # Fejer exact normalized noncommuting positive atoms.
  atoms=[(i+j,st(J)@np.kron(a,b.conj())@J) for i,a in zip(p,A) for j,b in zip(q,B)]
  S=3;weights=lambda k:(S+1-abs(k))/(S+1)**2
  lhs=sum(weights(k)*hs(sum(np.exp(2j*np.pi*k*x)*a for x,a in atoms))/d for k in range(-S,S+1))
  fejer=lambda t:abs(sum(np.exp(2j*np.pi*j*t) for j in range(S+1))/(S+1))**2
  rhs=sum(fejer(x-y)*np.trace(a@b).real/d for x,a in atoms for y,b in atoms)
  ck('noncommuting_positive_measure_Fejer_exact',abs(lhs-rhs)<1e-10)
  ck('positive_atom_products_trace_nonnegative',min(np.trace(a@b).real for _,a in atoms for _,b in atoms)>=-1e-12)
# Genuine nonreversible bistochastic conductance layer cake against top Schmidt mass.
for n in (5,8,11):
 for rep in range(30):
  matrices=[haar(n) for _ in range(4)];w=rng.dirichlet(np.ones(4));p=sum(s*abs(u)**2 for s,u in zip(w,matrices))
  a=np.sort(rng.random(n))[::-1];a/=np.linalg.norm(a);energy=np.sum(p*(a[:,None]-a[None,:])**2)
  D0=min(4,n-1);phi=1.
  for d in range(1,D0+1):
   for ix in itertools.combinations(range(n),d):phi=min(phi,1-p[np.ix_(ix,ix)].sum()/d)
  y=np.maximum(a-1/np.sqrt(D0+1),0)
  flow=np.sum(p*abs(y[:,None]**2-y[None,:]**2))
  ck('coarea_nonreversible_two_sided_flow',flow>=2*phi*np.sum(y*y)-1e-12)
  ck('coarea_Cauchy_bound',flow<=2*np.sqrt(energy*np.sum(y*y))+1e-10)
  for t in (1,2,D0):ck('uniform_top_Schmidt_mass_bound',np.sum(a[:t]**2)<=2*energy/phi**2+2*t/(D0+1)+1e-10)
print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':C,'diagnostics':diag},indent=2,sort_keys=True))
