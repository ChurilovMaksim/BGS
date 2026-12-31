if not __debug__:raise RuntimeError('normal verification required')
from pathlib import Path
import numpy as np,itertools,hashlib,math,json
from scipy.linalg import schur
src=Path(__file__).resolve().parents[1]/'signed_giant62/native_true_gabor_occupation_single_impulse_and_negative_distinct_primitive_shear.md'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='c09649ff379b2d74660c2f64e23600f3d839d8d8790085892e40d280e4de330f'
c={};rng=np.random.default_rng(6251865);wrong=0;worst=0.
def ck(t,a):
 if not a:raise AssertionError(t)
 c[t]=1+c.get(t,0)
def psi(n,alpha,delta,u,v):
 j=np.arange(n);k=np.arange(-4,5);x=(j[:,None]+alpha)/n+k[None,:]
 return (np.exp(-np.pi*n*(x-u/n)**2+2j*np.pi*v*(x-u/(2*n))+2j*np.pi*delta*k)).sum(axis=1)
def Wmul(n,alpha,delta,a,b,g):
 j=np.arange(n);return np.exp(2j*np.pi*(b*(j+alpha+a/2)/n-delta*((j+a)//n)))*g[(j+a)%n]
for n in (5,9,17,29,43):
 ce=np.arange(-(n//2),n//2+1);j=np.arange(n)
 zero=psi(n,0,0,0,0);base=np.vdot(zero,zero).real
 for alpha,delta in ((0.,0.),(.419,.773),(.79,-.23)):
  for u,v in ((0,0),(n-1,n-2),(2,n//2)):
   g=psi(n,alpha,delta,u,v);norm=np.vdot(g,g).real
   ck('explicit_character_comb_norm',abs(norm/base-1)<=6*np.exp(-n*.28))
   for a,b in itertools.product(ce,repeat=2):
    val=np.vdot(g,Wmul(n,alpha,delta,a,b,g))/norm
    plane=np.exp(-np.pi*(a*a+b*b)/(2*n)+2j*np.pi*(b*u+a*v)/n)
    e=abs(val-plane);worst=max(worst,float(e*np.exp(n*.24)))
    ck('all_centered_return_Weyl_coefficients_vs_same_plane',e<3.6*np.exp(-n*.24))
    if u==n-1 and alpha!=0 and (a,b) in ((1,0),(1,1),(2,-1)):
     wrong+=int(abs(val-np.vdot(g,Wmul(n,0,0,a,b,g))/norm)>.005)
  if n<=17:
   g=np.array([psi(n,alpha,delta,u,v) for u,v in itertools.product(range(n),repeat=2)]).T;g/=np.linalg.norm(g,axis=0)
   ck('twisted_frame_exact_tight_resolution',np.linalg.norm(g@g.conj().T/n-np.eye(n))<2e-12)
# Independent physical coefficient transform from the positive Gabor effects (including scalar axis).
for n in (3,5,7,9):
 cen=list(range(-(n//2),n//2+1));labs=list(itertools.product(cen,repeat=2));j=np.arange(n)
 g=np.array([psi(n,0,0,u,v) for u,v in itertools.product(range(n),repeat=2)]).T;g/=np.linalg.norm(g,axis=0)
 ws=np.array([np.stack([Wmul(n,0,0,a,b,q) for q in np.eye(n)],axis=1) for a,b in labs])
 C=np.einsum('ix,aij,jx->ax',np.conj(g),ws,g).conj()/n**2
 cov=C@C.conj().T;d0=labs.index((0,0));pred=abs(np.einsum('i,aij,j->a',np.conj(g[:,0]),ws,g[:,0]))**2/n**2
 ck('true_iid_coefficient_covariance_incl_scalar',np.max(abs(cov-np.diag(pred)))<1e-12 and abs(pred[d0]-1/n**2)<1e-13)
 ck('orthogonal_scalar_removal_discrete_Moyal',abs(sum(pred)-1/n)<2e-13)
 # Quotient Fourier table for several genuine bare cyclic permutations; sector assignment occurs before summing.
 for m in (3,5,7):
  orbits=3;N0=orbits*m;vec=rng.normal(size=N0)+1j*rng.normal(size=N0)
  V=vec.reshape(orbits,m);rot=sum(np.roll(V,d,axis=1) for d in range(m))
  ck('once_counted_orbit_reroots_prior_to_squaring',abs(sum(abs(rot.sum(axis=1))**2)-m*m*sum(abs(V.sum(axis=1))**2))<1e-9)
  E=rng.normal(size=(N0,len(labs)))+1j*rng.normal(size=(N0,len(labs)))
  common=E.reshape(orbits,m,-1).sum(axis=1);MO=common.conj().T@common
  ck('same_distinct_exact_with_complex_cross_terms',np.linalg.norm((E.sum(axis=0).conj()[:,None]*E.sum(axis=0)[None,:]-MO)-sum(common[x].conj()[:,None]*common[y][None,:] for x in range(orbits) for y in range(orbits) if x!=y))<1e-8)
  ck('real_diagonal_transpose_does_not_change_gaussian_mean',abs(np.trace(cov@MO)-np.dot(np.diag(cov),np.diag(MO)))<1e-10)
 for repeats in (False,True):
  S=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];alpha=np.arange(n)//(2 if repeats else 1);z=np.exp(.9j*alpha);U=(S*z)@S.conj().T
  w=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));H=(w+w.conj().T)/2
  M=S.conj().T@H@S;Hoff=S@(M*(alpha[:,None]!=alpha))@S.conj().T
  for i in (-5,-1,0,1,3,7):
   ck('same_static_off_commutant_all_trace_tangents_true',abs(np.trace(Hoff@np.linalg.matrix_power(U,i)))<1e-11)
  rank=sum(np.sum(alpha==a)**2 for a in set(alpha));ck('simple_spectrum_rank_bound_scope',rank==n if not repeats else rank>n)
ck('untwisted_periodic_gauge_is_false_adverse',wrong>12)
print(json.dumps(dict(status='PASS',checks=c,total=sum(c.values()),wrong_untwisted_gauge_witnesses=wrong,max_scaled_image_error=worst),indent=2,sort_keys=True))
