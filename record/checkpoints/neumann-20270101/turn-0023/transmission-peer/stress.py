import sys,json,hashlib,math
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
import numpy as np
from scipy.special import comb
BASE=Path(__file__).resolve().parents[2];D=BASE/'cold_reflection_jan1'
C={};diag={};rng=np.random.default_rng(41333)
def ck(n,b):C[n]=C.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
ck('frozen_source',hashlib.sha256((D/'literal_mesoscopic_transmission_and_scattering_discriminant.md').read_bytes()).hexdigest()=='33d17a3996354c9acea42a14f7f8556fe30fc7c38a8591465653ad04186a71ce')
def st(A):return A.swapaxes(-1,-2).conj()
def F(t,z,h,theta):return 1/(1-np.exp(1j*(theta+h*z))*np.exp(-1j*t))
# Deterministic all-center discrepancy kernel integration by parts on deliberately nonuniform arrays.
for N in (257,1021,4093):
 for kind in (0,1,2):
  t=2*np.pi*(np.arange(N)+rng.random(N))/N
  if kind==1:t=np.mod(t+.02*np.sin(t),2*np.pi)
  if kind==2:t=np.mod(t+.12*np.sin(3*t),2*np.pi)
  t=np.sort(t);v=np.r_[np.arange(N)/N-t/(2*np.pi),(np.arange(N)+1)/N-t/(2*np.pi)]
  Dn=v.max()-v.min()
  for h in (.2,.07,.02,.006):
   for theta in (0,.23,1.77,3.8,6.11):
    for z,w in ((.1+.4j,.6+.9j),(-.8+1.3j,.9+.2j)):
     a=F(t,z,h,theta);b=F(t,w,h,theta);q=np.exp(1j*(theta+h*z));p=np.exp(1j*(theta+h*w))
     hraw=h*np.mean(a*b.conj());huni=h/(1-q*p.conjugate())
     ck('actual_scaled_discrepancy_bound_Balanced',abs(hraw-huni)<=300*Dn/h+1e-10)
     ck('actual_scaled_discrepancy_bound_Pseudo',abs(h*np.mean(a*b)-h)<=300*Dn/h+1e-10)
     ck('actual_scalar_discrepancy_bound',abs(a.mean()-1)<=20*Dn/h+1e-10)
     md('actual_coherent_scalar_shift',abs(a.mean()-1))
     md('worst_balanced_discrepancy_ratio',abs(hraw-huni)*h/Dn)
     md('worst_pseudo_discrepancy_ratio',abs(h*np.mean(a*b)-h)*h/Dn)
     # Genuine asymptotic on increasingly fine exact grids: separate discretization from limit.
     if kind==0 and N*h>10:
      K=h*np.mean((a-a.mean())*(b-b.mean()).conjugate())
      target=1j/(z-w.conjugate())
      ck('proper_Cauchy_kernel_error_control',abs(K-target)<=5*h+100*Dn/h)
# Critical prefix nonnative exact same relative offsets in all groups, off-diagonal finite-band covariance
# and reversed-pair pseudo covariance deliberately not vanishing.
for H in (13,41,97,181):
 for alpha in (.1,.4,1.1,2.7):
  h=alpha/H;t=2*np.pi*np.arange(H)/H
  for z,w in ((.3+.2j,-.4+.7j),(.1+1.2j,.9+.4j),(-.6+.6j,-.6+.6j)):
   a,b=F(t,z,h,0),F(t,w,h,0);q=np.exp(1j*h*z);p=np.exp(1j*h*w)
   v=h*np.mean(a*b.conj());vv=h*(1-(q*p.conjugate())**H)/((1-q*p.conjugate())*(1-q**H)*(1-p.conjugate()**H))
   ck('exact_critical_equal_tooth_nonflat_covariance',abs(v-vv)<1e-9)
   c=h*np.mean((a-a.mean())*(b-b.mean()).conj())*(1-q**H)*(1-p.conjugate()**H)
   # Integrand limit discretized as Riemann sum; exact subtract coherent mean cost O(h).
   discrete=h*np.sum((q*p.conj())**np.arange(H))-h
   ck('finite_band_covariance_exact_coherent_subtraction',abs(c-discrete)<1e-9)
   C0=(np.exp(1j*alpha*(z-w.conjugate()))-1)/(1j*(z-w.conjugate()))
   ck('finite_band_covariance_limit_with_first_mesh_error',abs(c-C0)<5*h)
   py=h*np.mean((a-a.mean())*(b-b.mean()))
   md('critical_reverse_pair_pseudocovariance',abs(py))
   y=z.imag
   density=(1/y**2-alpha**2/np.sinh(alpha*y)**2)/(4*np.pi)
   eps=1e-4
   f=lambda u:np.log((1-np.exp(-2*alpha*u))/(2*u))
   lap=(f(y+eps)-2*f(y)+f(y-eps))/eps**2/(4*np.pi)
   ck('strict_lower_finite_band_intensity_and_log_Laplacian',0<density<1/(4*np.pi*y*y) and abs(lap-density)<1e-6)
# Exact physical G and Gram normalization on a genuinely correlated 2d-frame draw.
for N in (19,67,211):
 for d in (2,3,4):
  for rep in range(7):
   Z=(rng.normal(size=(N,2*d))+1j*rng.normal(size=(N,2*d)))/np.sqrt(2);T=st(Z)@Z/N
   l,u=np.linalg.eigh(T);Ti=(u*l**-.5)@st(u);E=Z@Ti/np.sqrt(N)
   t=np.sort(rng.uniform(0,2*np.pi,N));h=N**(-.35)
   for theta in (.2,1.3):
    f=F(t,.3+.5j,h,theta);g=f.mean()
    G=st(E)@(f[:,None]*E);X=np.sqrt(N*h)*(G-g*np.eye(2*d))
    raw=np.sqrt(h/N)*st(Z)@((f-g)[:,None]*Z)
    # Exact zero sum of coefficients kills centering term on independent row rank-ones.
    ck('true_two_frame_gram_centered_matrix_identity',np.max(abs(X-Ti@raw@Ti))<1e-10)
    ck('true_normalized_positive_realpart',np.linalg.eigvalsh((G+st(G))/2)[0]>.5)
    for ind in (slice(0,d),slice(d,2*d)):
     B=G[ind,ind];Y=X[ind,ind];A=np.eye(d)-np.linalg.inv(B)
     true=A-np.trace(A)/d*np.eye(d)
     corr=g**-2*(Y-np.trace(Y)/d*np.eye(d))/np.sqrt(N*h)
     err=np.linalg.norm(true-corr,2)
     bound=6*abs(g)**-2*np.linalg.norm(np.linalg.inv(B),2)*np.linalg.norm(Y,2)**2/(N*h)
     ck('true_traceless_inverse_expansion_exact_bound',err<=bound+1e-10)
     md('nonvanishing_common_coherent_term_sqrtNh',abs(1-1/g)*np.sqrt(N*h))
# Non-normal singular eigenvalue configurations, exact polynomial discriminant even at coincidence.
def disc_poly3(A):
 _,b,c,d=np.poly(A)
 return b*b*c*c-4*c**3-4*b**3*d-27*d*d+18*b*c*d
for rep in range(30):
 X=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));X=np.triu(X)
 # Strong upper-triangular nonnormality, prescribed repeated or nearly coincident eigenvalues.
 for e in (0,1e-8,.1,.7):
  X2=X.copy();X2[np.diag_indices(3)]=[1.2+.4j,1.2+.4j+e,.8+1.1j]
  G=X2;S=np.eye(3)-np.linalg.inv(G);val=disc_poly3(G)/np.linalg.det(G)**4
  ck('polynomial_discriminant_repeated_nonnormal_is_valid',abs(disc_poly3(S)-val)<1e-10)
  ck('polynomial_discriminant_add_scalar_invariant',abs(disc_poly3(G-.3j*np.eye(3))-disc_poly3(G))<1e-10)
print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':C,'diagnostics':diag},indent=2,sort_keys=True))
