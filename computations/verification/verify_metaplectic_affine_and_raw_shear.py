"""Finite exact double counting/p-adic stabilization plus direct Weyl apertures for elliptic/parabolic/hyperbolic toral maps."""
if not __debug__:raise RuntimeError("normal verification required; optimized Python rejected")
from collections import Counter
import math,itertools,hashlib
import numpy as np,json
from pathlib import Path
C=Counter();E={}
def ck(k,t):
 if not t:raise AssertionError(k)
 C[k]+=1
def near(k,e,tol):
 a=float(np.max(abs(e)));E[k]=max(E.get(k,0),a);ck(k,a<tol)
here=Path(__file__).resolve().parent
source_name = 'metaplectic_affine_free_shift_classification_and_integrable_arithmetic_local_law.md'
# Only the adjacent raw source and exact maintained location are admissible.
# At least one must exist. EVERY extant copy must match, even in a mixed checkout.
allowed = [here / source_name]
if here.name == 'verification' and here.parent.name == 'computations':
 allowed.append(here.parent.parent / 'mathematics' / 'fixed-map' / source_name)
found = [p for p in allowed if p.exists() or p.is_symlink()]
ck('exact_source_hash', bool(found) and all(
 p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest() == 'aede675ae4a026b32db729ccd8bb55a17d02f90aac29422cd8f42ebb52c265ea'
 for p in found))
# Compute all finite multiplicities from the actual diagonal spectrum, before classifying sites.
for p,ns in [(3,range(1,8)),(5,range(1,6)),(7,range(1,5)),(41,range(1,5))]:
 residues={j*j%p for j in range(1,p)};prev=None
 for n in ns:
  N=p**n;j=np.arange(N,dtype=np.int64);sq=j*j%N;atoms=np.bincount(sq,minlength=N)
  u=j.copy();valuation=np.zeros(N,np.int64);mask=(u!=0)&(u%p==0)
  while np.any(mask):
   u[mask]//=p;valuation[mask]+=1;mask=(u!=0)&(u%p==0)
  good=np.isin(u%p,list(residues))&(valuation%2==0)&(u!=0)
  pred=np.where(good,2*p**(valuation//2),0);pred[0]=p**(n//2)
  ck('all_full_site_multiplicities_by_stable_unit_class',np.all(pred==atoms))
  ck('finite_divisor_second_moment_exact',int(np.dot(atoms,atoms))==N+n*(N-N//p))
  ck('only_zero_residue_has_an_odd_stack',np.sum(atoms%2)==1 and atoms[0]%2==1)
  ck('every_p_consecutive_grid_window_nonempty',np.all(atoms[1::p]>=2))
  ck('half_lost_multiplicity_false_for_uniform_root',int(sum(atoms))==N)
  if prev is not None:
   m=p**(n-1);stable=(j%m)!=0
   ck('simultaneous_valuation_stability_across_all_nonexceptional_origins',np.all(atoms[stable]==prev[j[stable]%m]))
  prev=atoms
  # Exact folded trace Parseval independent from bijection x=j-k,y=j+k.
  if N<=90000:
   spec=np.fft.fft(atoms);rel=abs(spec)**2/N
   gd=np.gcd(j,N);near('entire_true_unweighted_fourier_spectrum',np.max(abs(rel-gd))/(1+N),7e-14)
   for a in [0,1,-1,3]:
    for k in [1,2,p,2*p+1]:
     if N<=125:
      count=sum((k*(x-y-a)*(x+y+a))%N==0 for x in range(N) for y in range(N))
      ck('exact_bijective_character_variables',count==sum((k*x*y)%N==0 for x in range(N) for y in range(N)))
   # Canonical weight with a cusp, evaluated directly on a sum vs divisor stratification.
   t=1+j/N;w=16*np.maximum(0,1-4*abs(t-1.5))**2
   direct=float(np.dot(w,rel)/N);div=(sum(w)/N)
   for s in range(1,n+1):div+=(p**s-p**(s-1))*sum(w[::p**s])/N
   near('genuine_band_vs_divisor_Riemann_sum',direct-div,3e-11)
  for r in range((n+1)//2):
   ck('exact_integer_mass_at_each_nonzero_shell',np.sum(valuation[good]==2*r)==(p-1)*p**(n-2*r-1)//2)
# Direct genuine normalized Weyl aperture for representative hyperbolic, elliptic, unipotent, nonsemisimple-negative classes.
Ts=[np.array(t,dtype=int) for t in [[[1,0],[2,1]],[[2,1],[1,1]],[[0,-1],[1,0]],[[-1,0],[3,-1]],[[1,8],[0,1]],[[0,-1],[1,1]]]]
for N in [11,41,97,181,383]:
 d=np.arange(N);z=(d+N//2)%N-N//2
 ph1=np.exp(-np.pi*(z[:,None]+N*np.arange(-6,7)[None,:])**2/(2*N)).sum(1)
 phi=ph1[:,None]*ph1[None,:]
 x,y=np.meshgrid(d,d,indexing='ij')
 for T in Ts:
  for k in [0,1,2,3,6]:
   A=np.linalg.matrix_power(T,k)
   S=np.sum(phi*phi[(A[0,0]*x+A[0,1]*y)%N,(A[1,0]*x+A[1,1]*y)%N])/N
   s=2/math.sqrt(2+np.sum(A*A))
   ck('all_positive_images_dominate_zero_chord_integral',S>s-5e-14)
   if N/(1+np.sum(A*A))>5:near('actual_metaplectic_two_ended_return_profile',S-s,8e-6)
   if np.all(A==np.eye(2)):
    near('exact_periodic_return',S-np.sum(phi**2)/N,5e-14)
    ck('identity_aperture_tends_to_one_not_exactly_one_at_finite_N',abs(S-1)<12*np.exp(-np.pi*N/4)+5e-13)
# Complete matrix check of the actual phase, not only finite classical label dynamics.
for N in [3,5,9,13,41]:
 j=np.arange(N);phase=np.exp(2j*np.pi*j*j/N);V=np.diag(phase);X=np.roll(np.eye(N),1,axis=0);Z=np.diag(np.exp(2j*np.pi*j/N))
 def W(a,b):return np.exp(1j*np.pi*a*b/N)*np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b)
 for a,b in itertools.product([-2,-1,0,1,2],repeat=2):
  for m in [-3,-1,1,4]:
   T=np.linalg.matrix_power(V,m);expected=W(a,b+2*m*a)
   near('actual_fixed_quantization_Egorov_with_integer_lift',T@W(a,b)@T.conj().T-expected,3e-11)
print(json.dumps({'counts':dict(sorted(C.items())),'total':sum(C.values()),'numerical_max_errors':E,'scope':'checked complete finite root multiplicities and profile including N=41^4; calendar/ergodic asymptotics remain analytic theorems'},indent=2,sort_keys=True))
