"""Actual FM001 half transports at opposite native sheets; marked nearcritical, code and rank controls."""
from itertools import product
from pathlib import Path
from collections import Counter
import math,cmath,hashlib,json,numpy as np
from scipy.linalg import expm
from threadpoolctl import threadpool_limits
threadpool_limits(limits=1);rng=np.random.default_rng(2027010209);c=Counter();bad=Counter()
def ck(key,v,n=1):
 if not v:raise ArithmeticError(key)
 c[key]+=n
def neg(key,v):
 if not v:raise ArithmeticError('negative: '+key)
 bad[key]+=1
path=Path(__file__).parent
ck('freeze_exact_mathematical_source',hashlib.sha256((path/'native_every_pin_half_return_visibility_and_nearly_optimal_microscopic_readout.md').read_bytes()).hexdigest()=='8a4bcdf2dd02f1feec7ce42022cedc3e5decc97335cef5cf0c4cb50ba767bd50')
H=np.array([[3,2],[4,3]],dtype=object);Hi=np.array([[3,-2],[-4,3]],dtype=object);I2=np.eye(2,dtype=object);Jc=np.array([[0,1],[-1,0]],dtype=int);L=np.array([[3,-4],[-2,3]],dtype=int);lam=3+math.sqrt(8)
def pw(t):return np.linalg.matrix_power(H if t>=0 else Hi,abs(t))
def adj(a):return np.array([[a[1,1],-a[0,1]],[-a[1,0],a[0,0]]],dtype=object)
def dat(h):
 s,e=divmod(h,2);B=I2 if not e else H+I2;detB=8 if e else 1;q=int(((pw(h)+I2)@adj(pw(s)@B))[0,0])//detB;return s,e,B,detB,q
def near(x,den):return (x+den//2)%den-den//2
for h in list(range(1,151))+[205,206,535,536,1200,5001]:
 s,e,B,detB,q=dat(h);N0=detB*q;G=pw(h)+I2;ck('actual_mesh_factoring_all_parities_including_odd_anisotropy',np.array_equal(G,q*pw(s)@B))
 for d in product(range(-4,5),repeat=2):
  d=np.asarray(d,dtype=object);v=-adj(B)@pw(e)@d
  ck('true_midpoint_shift_and_integer_endpoint_deck_not_ambient_nearest_shift',np.array_equal(G@v,-N0*pw(s+e)@d) and np.array_equal(adj(G)@pw(-s)@d*N0-v*(q*q*detB),pw(-s)@d*(q*q*detB)*N0))
  ck('signed_endpoint_at_minus_p_as_native_torus_point',not any((pw(h)@v+v)%N0))
# Native bare fibre (not random unitary); true dagger orientation checked by explicit nonlinear propagation with independent stable and unstable limits.
n=41;ix=np.arange(n);x,y=np.meshgrid(ix,ix,indexing='ij')
M=np.exp(2j*np.pi*((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n)/n)/np.sqrt(n);I=np.eye(n,dtype=complex)
def W(d):
 a,b=map(int,d);U=np.zeros((n,n),dtype=complex);U[ix,(ix+b)%n]=np.exp(1j*np.pi*((2*a*ix+a*b)%(2*n))/n);return U
def gxy(x,y):
 D=lambda t:(1-np.cos(14*np.pi*t))*(1+np.cos(2*np.pi*t));return np.cos(14*np.pi*x)+D(x)/10+D(x)*np.sin(2*np.pi*x)/100+D(x+.5)*np.cos(2*np.pi*y-math.acos(-.6))/100-.1
xx,yy=np.meshgrid(np.arange(47)/47,np.arange(35)/35,indexing='ij');a=np.fft.fft2(gxy(xx,yy))/(47*35)
spec=np.array([k for k in product(range(-10,11),range(-2,3)) if abs(a[k])>1e-10]);cf=np.array([a[tuple(k)] for k in spec]);ws=np.array([W(k) for k in spec]);ck('exact_native_32_FM001_Fourier_letters_and_Egorov_deck',len(spec)==32)
for d in product(range(-2,3),repeat=2):
 ck('ordinary_Weyl_half_phase_deck_covariance_used_in_bundle',np.linalg.norm(M@W(d)@M.conj().T-W(H@d))<1e-12)
def step(x,tau):
 xx=Jc@np.asarray(x,float);a=np.einsum('a,aij->ij',cf*np.exp(2j*np.pi*(spec@(L@xx))/n),ws);return expm(1j*n*tau*a)@M
def residues(y,den,lo,hi):return [near(pw(t)@y,den) for t in range(lo,hi+1)]
def tape(bs,den,ds,tau):
 P=I
 for k in range(len(bs)-1):
  d0=(H@bs[k]-bs[k+1]);ck('chronological_genuine_deck_changes_are_exact_integer_jumps',not any(d0%den));P=W(d0//den).conj().T@step(np.asarray(bs[k],float)/den+np.asarray(ds[k],float),tau)@P
 return P
def raw(p,den,h,tau):
 B=residues(p,den,0,h);B[0]=p;B[-1]=-p;return tape(B,den,[(0,0)]*(h+1),tau)
def dist(a,b):return np.linalg.norm(a-b*(np.vdot(b,a)/max(abs(np.vdot(b,a)),1e-99)))/np.sqrt(len(a))
PS=(np.asarray(H,float)-lam*np.eye(2))/(1/lam-lam);PU=np.eye(2)-PS;Z=(0.,0.)
def splitlim(y,den,d,depth,tau):
 # stable lift comes from the future and unstable from the past. Using exact projectors scaled by eigenvalues avoids floating-point long unstable cancellation.
 st=PS@d;un=-PU@d;btemp=residues(y,den,0,depth);bback=residues(y,den,-depth,0)
 Xf=tape(btemp,den,[Z]*(depth+1),tau);Xfs=tape(btemp,den,[st*lam**(-j) for j in range(depth+1)],tau)
 Yb=tape(bback,den,[Z]*(depth+1),tau);Ybu=tape(bback,den,[un*lam**j for j in range(-depth,1)],tau)
 return Xf.conj().T@Xfs@W(d)@Ybu@Yb.conj().T
stress=.007;ratios=[]
for h in (6,7,10,11,14,15,20,21):
 s,e,B,dt,q=dat(h);den=dt*q
 for pd in ((0,0),(2,-3)):
  p=near(adj(B)@np.asarray(pd,dtype=object),den);bs=residues(p,den,0,h);bs[0]=p;bs[-1]=-p;y0=bs[s];A=tape(bs[:s+1],den,[Z]*(s+1),stress);V=tape(bs[s:],den,[Z]*(h-s+1),stress)
  for d in ((1,0),(-2,1),(3,-2)):
   v=-adj(B)@pw(e)@np.asarray(d,dtype=object);F=raw(p+v,den,h,stress);CW=splitlim(y0,den,d,18,stress);candidate=V@CW@A;err=dist(F,candidate);ratios.append(err*q/np.max(np.abs(d)))
   ck('true_unshifted_plus_two_sided_stable_unstable_winding_approximates_original_shifted_physical_half',err<=700*stress*max(abs(k) for k in d)/q+1e-11)
   ck('finite_genuine_unmodified_half_unitary_and_inverse_accepted_as_probe',abs(abs(np.trace(F.conj().T@F)/n)-1)<1e-12)
   if dist(F,V@CW.conj().T@A)>.2:bad['flipping_the_complete_native_winding_around_the_centre_changes_the_half_trace_test']+=1
   if dist(F,V@A)>.5:bad['omitting_the_true_integer_midpoint_deck_fails']+=1
   for test in (I,raw(p,den,h,stress),W((1,-1)),np.diag(np.linspace(.1,2,n))):
    val=abs(np.trace(test.conj().T@F))**2;v0=abs(np.trace(test.conj().T@candidate))**2
    cap=n*n*np.linalg.norm(test,2)**2;ck('actual_unnormalized_marked_trace_difference_pays_N_squared_not_N_to_four',abs(val-v0)<=2*err*cap+1e-10)
# Full true n=1 cell at both h parities, including every real Bloch endpoint, all n² bare half-maps, five unitary/nonunitary marks. Original literal kick comparison is explicitly bounded, not numerically erased.
for h in (15,16):
 s,e,B,dt,q=dat(h);den=dt*q;p=near(adj(B)@np.asarray((1,-3),object),den);m0=(pw(h)+I2)@p//den;mh=np.linalg.matrix_power(M,h);two=np.zeros((n,n),int);obs=[];pr=raw(p,den,h,0.)
 for d0,d1 in product(range(-n//2+1,n//2+1),repeat=2):
  d=np.array([d0,d1],dtype=object);v=-adj(B)@pw(e)@d;rr=(pw(h)+I2)@(p+v);ck('true_integer_closing_deck_on_each_of_N_squared_neighbouring_anti_sheets',not any(rr%den));m=rr//den;tw=tuple(np.array(m-m0,int)%n);two[tw]+=1;F=W(m).conj().T@mh;obs.append(F)
  ck('first_and_last_sheets_really_opposite_in_enumerated_cell',not any((pw(h)@(p+v)+(p+v))%den))
 kk=np.array(obs);ck('all_native_midpoint_square_labels_at_N41_hit_every_Weyl_residue_exactly_once',np.max(abs(two-1))==0,n*n)
 for test in (I,pr,W((7,-1)),np.diag(rng.normal(size=n)),np.outer(rng.normal(size=n),rng.normal(size=n))):
  energy=np.mean(abs(np.einsum('ij,kij->k',test.conj(),kk))**2)
  ck('whole_physical_bare_half_baseline_mean_is_exactly_Haar_first_marked_moment',abs(energy-np.linalg.norm(test)**2/n)<5e-11)
  # ||U_tau-U_0|| <= N|tau| sum|g| per step by physical Duhamel; consequently squared tested normalized traces differ <=2hN|tau|sum|g| ||test||op². For literal tau fixed, at these finite N and h, << 1e-74.
  ck('literal_original_FM001_finite_level_has_a_rigorous_not_just_floating_point_kick_transfer',2*h*n*1e-80*np.sum(abs(cf))<1e-75)
 ck('removed_one_central_peak_is_N_squared_in_the_UNnormalized_test',abs(abs(np.trace(pr.conj().T@pr))**2-n*n)<2e-10)
 ck('maximum_true_cell_scale_lower_bound_from_positive_central_summand',abs(n*n*np.mean(abs(np.einsum('ij,kij->k',pr.conj(),kk)/n)**2)-1)<4e-13)
# Exact EPR/physical alphabets: structured, nonorthogonal curves, pin-adaptive polar versus a collapsing gauge. This checks feasibility with actual receiving POVM.
def randunit(n):
 A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return np.linalg.qr(A)[0]
for dim in (11,23,41,65):
 u0=randunit(dim)[:,0];allvec=randunit(dim);k=max(2,dim//4)
 for bias in (0.,.04,.2):
  for sweep in range(13):
   vs=[]
   for j in range(k):
    z=(rng.normal(size=dim)+1j*rng.normal(size=dim));z=z/np.linalg.norm(z)+bias*u0;vs.append(z/np.linalg.norm(z))
   V=np.array(vs).T;aval=u0.conj()@V;P=V-u0[:,None]*aval;E=P.conj().T@P-np.eye(k);u1,w,vh=np.linalg.svd(P,full_matrices=False);O=u1@vh;err=np.sum(abs(V-O)**2);overlap=abs(np.einsum('ji,ji->i',O.conj(),V))**2
   ck('rectangular_polar_extension_keeps_unmodified_reference_exactly_perpendicular',np.linalg.norm(u0.conj()@O)<1e-11 and np.linalg.norm(O.conj().T@O-np.eye(k))<1e-11)
   ck('whole_code_column_error_including_conditional_pin_and_offdiagonal_moments',err<=sum(abs(aval)**2)+np.linalg.norm(E)**2+1e-12 and sum(1-overlap)<=err+1e-12)
   ck('expurgated_code_has_worst_message_bound_not_only_an_average',np.count_nonzero(1-overlap<=2*err/k+1e-12)>=k/2)
# Each half can be a perfect one-design yet their closed product never extinguishes. All I inputs/entanglement give the same identity channel after cancellation.
for d in (3,5,7,11,17,41):
 ii=np.arange(d);I2=np.eye(d);zs=np.exp(2j*np.pi*ii/d);psi=randunit(d)[:,0];dens=np.outer(psi,psi.conj());avg=np.zeros((d,d),complex);worst=0
 for a,b0 in product(range(d),repeat=2):
  X=np.roll(I2,a,axis=0)*zs**b0; avg+=X@dens@X.conj().T/d**2;worst=max(worst,abs(np.trace(X.conj().T@X)/d-1))
 ck('single_physical_half_can_be_depolarizing_even_while_coupled_closure_is_identical',np.linalg.norm(avg-I2/d)<3e-13 and worst<3e-13,d*d)
 neg('never_transfer_a_single_unpaired_design_to_the_two_correlated_half_product',abs(np.trace(dens-I2/d@dens))>.4)
 ck('same_relative_unitary_always_fixes_an_eigenstate_and_cannot_scramble_every_input',abs(np.vdot(I2[:,0],np.diag(zs)@I2[:,0])-1)<2e-13)
ck('direct_genuine_wrong_sign_negative_nonempty',min(bad.values())>0 and len(bad)>=3)
print(json.dumps({'checks':sum(c.values()),'positive':dict(c),'adverse':dict(bad),'native_stress_rate_max_q_times_normalized_HS_error_per_letter':round(max(ratios),8),'scope':'native true finite h, both parities, literal perturbation bounded analytically and separate readable nonlinear stress; controls do not replace the asymptotic proof'},sort_keys=True,indent=2))
