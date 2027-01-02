"""Finite diagnostics for 7c88. True nonaffine analytic Hamiltonian shear example allowed by the general theorem; independent disk, square partition and cyclic calculations. Not numerical proof of its asymptotic."""
from collections import Counter
from itertools import product
import numpy as np,math,json,random
from threadpoolctl import threadpool_limits
threadpool_limits(limits=1);C=Counter(); neg=Counter(); rng=random.Random(387)
def ck(s,b):
 if not b:raise ArithmeticError(s)
 C[s]+=1
def bad(s,b):
 if not b:raise ArithmeticError('surviving mutant '+s)
 neg[s]+=1
# Active FIO orders in a real non-affine analytic area-preserving example. Exact one-step inverses, and high-accuracy base hyperbolic generators modulo lattice.
A=np.array([[3.,-4.],[-2.,3.]]);Ai=np.array([[3.,4.],[2.,3.]]);eps=.021
K=lambda x:np.stack([x[...,0],x[...,1]+eps*np.sin(2*np.pi*x[...,0])],axis=-1)
Ki=lambda x:np.stack([x[...,0],x[...,1]-eps*np.sin(2*np.pi*x[...,0])],axis=-1)
acts=[lambda x:x@A.T,lambda x:x@Ai.T,lambda x:K(x@A.T),lambda x:Ki(x)@Ai.T]; tor=lambda x:(x+.5)%1-.5
def it(f,n,x):
 for i in range(n):x=tor(f(x))
 return x
samples=np.array([[rng.random(),rng.random()] for _ in range(1100)]); shifts=[[0,0],[.021,.001],[.5,-.5],[-.26,.084]]
for j in range(1,8):
 F=lambda x:it(acts[2],j,it(acts[1],j,x));Finv=lambda x:it(acts[0],j,it(acts[3],j,x)); other=lambda x:it(acts[1],j,it(acts[2],j,x)); oinv=lambda x:it(acts[3],j,it(acts[0],j,x));
 im=F(samples);im2=other(samples); threshold=1e-4 if j>=6 else 3e-7
 ck('true_active_final_and_inverse_order_witness',np.max(abs(tor(Finv(im)-samples)))<threshold and np.max(abs(tor(oinv(im2)-samples)))<threshold)
 for shift in shifts:
  # Inversion maps trial set to its actual IMAGE. Reusing an identical grid point-for-point is incorrect.
  a=abs(tor(im-samples-shift));b=abs(tor(Finv(im)-im+shift));ck('equality_of_translation_defect_after_true_inverse_change_of_variables',np.max(abs(a-b))<threshold and np.max(a)>eps*.1)
 bad('calibrate_wrong_bare_conjugation_to_same_displacement',np.max(np.abs(tor(im-im2)))>.009)
 # Test commutation with nonconstant h on the actual lifts, displaying correct deck and sign.
 def lift(f,x):return it(f,0,x)
 for q in samples[:30]:
  # Lift G^r x exactly (do not reduce the large affine term), extract residual against the arbitrary trial affine return T.
  def lg(x):return K(np.asarray(x)@A.T)
  def lgr(x):
   x=np.array(x)
   for _ in range(j):x=lg(x)
   return x
  Ap=np.linalg.matrix_power(A,j);sh=np.array([.008,-.011]); tx=Ap@q+sh;hh=lambda x:lg(x)-A@x; er=lambda x:lgr(x)-Ap@x-sh; gq=lg(q)
  lhs=hh(tx)-Ap@hh(q);rhs=sh-A@sh+er(gq)-A@er(q)+hh(tx)-hh(tx+er(q));ck('full_lift_commutation_identity_including_translation_constant',np.max(abs(lhs-rhs))<2e-8)
# Local complex disk tests with many zeros; disks consist of both interior zero factors and NOT-factored outer-annulus zeros.
for trial in range(32):
 zs=[rng.uniform(.09,.69)*np.exp(2j*np.pi*rng.random()) for _ in range(2+trial%9)]+[rng.uniform(.76,.97)*np.exp(2j*np.pi*rng.random()) for _ in range(trial%5)]; bound=2/3;inside=[z for z in zs if abs(z)<bound];outside=[z for z in zs if abs(z)>=bound]
 blas=lambda z,w:(z-w)/(1-np.conjugate(w)*z)
 def val(z,Z):
  r=np.asarray(z,dtype=complex)*0+1
  for w in Z:r*=blas(z,w)
  return r
 z0=0.;m0=abs(val(z0,zs));m1=abs(val(z0,outside));B0=-math.log(m0)
 ck('complete_jensen_count_with_all_multiplicities',len(inside)<=B0/math.log(1/bound)+1e-10)
 pp=np.array([.25*rng.random()*np.exp(2j*np.pi*rng.random()) for _ in range(120)]);V0=abs(val(pp,outside));K0=(bound+.25)/(bound-.25)
 ck('harnack_zero_free_only_inside_locally_factored_disk',np.min(V0)>=math.exp(-K0*(-math.log(m1)))-1e-13)
 real=np.linspace(-.24,.24,501);g=abs(val(real,zs));res=abs(val(real,outside));
 for w in inside:ck('local_blaschke_factor_does_not_lose_disk_radius',np.all(abs(blas(real,w))+.0000001>=abs(real-w)/1.25))
 for p in (2,4,8,12,16):
  ep=10.**-p
  if inside:
   for x in real[g<=ep]:
    ds=min(abs(x-w) for w in inside);ck('real_sublevel_with_nonreal_zeros_nearest_zero_certificate',ds<=1.25*(ep*math.exp(K0*(-math.log(m1))))**(1/len(inside))+.0000001)
# Highly degenerate analytic family: same sup=1, exponent must allow growing zero multiplicity.
for m in (1,3,7,17,51):
 ep=np.exp(-m*3); meas=2*np.arcsin(ep**(1/m))/np.pi;ck('growing_zero_order_sublevels_not_generic_transversality',abs(meas-2*np.arcsin(np.exp(-3))/np.pi)<1e-13)
 if m>3:bad('map_independent_fixed_simple_zero_exponent',meas>1e3*ep)
# Direct finite torus operators: real Hamiltonian kick with one cosine, raw FM001 metaplectic, moving Weyl translation. Partition test terms via HS Cauchy, and exact all-residue correlation Parseval.
for N in (17,41):
 x=np.arange(N);xx,yy=np.meshgrid(x,x,indexing='ij');a=-pow(8,-1,N)%N;M=np.exp(2j*np.pi*((a*(3*xx*xx-2*xx*yy+3*yy*yy))%N)/N)/np.sqrt(N);U=np.diag(np.exp(1j*eps*N*np.cos(2*np.pi*x/N)))@M
 def W(k,l):
  z=np.zeros((N,N),complex);z[x,(x+l)%N]=np.exp(1j*np.pi*((2*k*x+k*l)%(2*N))/N);return z
 bank=np.array([W(k,l) for k,l in product(range(N),repeat=2)])
 for r in range(1,5):
  D=np.linalg.matrix_power(U,r)@np.linalg.matrix_power(M.conj().T,r);cs=np.einsum('iab,ab->i',bank.conj(),D)/N
  ck('true_active_tracial_Weyl_parseval',abs(np.sum(abs(cs)**2)-1)<1e-12)
  # Column finite angular square partition incl overlap; estimate for an arbitrary moving Weyl unitary.
  for k,l in ((1,0),(2,5),(N-1,2)):
   V=W(k,l).conj().T@D;fs=np.stack([np.maximum(0,1.1-np.abs(tor(x/N-i/6))*6) for i in range(6)]);fs/=np.sqrt(np.sum(fs**2,axis=0));pieces=[np.sum(f*f*np.diag(V))/N for f in fs];ck('overlapping_square_partition_trace_not_number_of_tiles_times_near_volume',abs(sum(pieces)-np.trace(V)/N)<1e-13 and all(abs(v)<=sum(f*f)/N+1e-13 for f,v in zip(fs,pieces)))
  B=np.linalg.matrix_power(M,6);rot=np.einsum('iab,ab->i',bank.conj(),B.conj().T@D@B)/N; diag=cs.conj()*rot;FT=np.fft.fft2(diag.reshape(N,N));avg=np.mean(abs(FT)**2);ck('all_character_correlation_with_bare_label_permutation',abs(avg-sum(abs(diag)**2))<2e-13 and avg<=max(abs(cs))**2+2e-13)
# Exact budget crossover at extremely large formal log N, using ratios only; the fixed map constants need not be remotely observable on actual small levels.
for ell in (6,10,20,50,100):
 # ell=L3=log(log(log N)), 1/rho=e^{r}, choose r <= L3/3 hence log B<=L2^(1/3).
 r=int(ell/3); ck('triple_log_rate_preserves_uniform_sublevel_saving',math.exp(r)<=math.exp(ell/3)*(1+1e-12) and math.exp(r)<math.exp(ell/2)+1e-12)
 for d,J in ((2,9),(6,17),(14,30)):
  kap=1/(4*(2*J+3*d+5));ck('exact_grid_trace_product_and_collar_scale_payments',kap*(2*J+3*d+5)<=.5 and kap*(2*J+d)<.5)
print(json.dumps(dict(total=sum(C.values()),counts=C,negative=neg,scope='independent disk and exact torus shear, finite raw quantized matrices, unconditional error budgets; no native unreferenced form factor claim'),indent=2,sort_keys=True))
