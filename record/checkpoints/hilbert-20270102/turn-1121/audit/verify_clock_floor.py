"""Author bounded tests for the four-clock mechanism; analytic and Markov controls, not physical asymptotic evidence."""
import json,math
from collections import Counter
import itertools
import numpy as np
from scipy.linalg import toeplitz
C=Counter();M={}
def ck(k,t):
 if not t:raise AssertionError(k)
 C[k]+=1
def peak(k,v):M[k]=max(M.get(k,0.),float(abs(v)))
L=2048; theta=np.arange(L)*2*np.pi/L; rng=np.random.default_rng(69279)
def conv(a,b):return np.fft.ifft(np.fft.fft(a)*np.fft.fft(b)).real/len(a)
def refl(a):return a[(-np.arange(len(a)))%len(a)]
def floor4(f):
 u=conv(f,refl(f));return conv(u,u)
# Even nonzero analytic single-copy densities need not admit a pointwise floor. Four convolutions repair it.
for n in (1,2,4,8):
 for k in (1,2,7):
  f=(1-np.cos(k*theta))**n;f/=np.mean(f);q=floor4(f)
  ck('analytic_single_copy_zeros_survive_normalization',min(f)<1e-14)
  ck('nonzero_uniform_floor_after_four_convolutions',min(q)>1e-4)
  for b in (3,7,17,28):
   G=toeplitz(np.fft.fft(q)[:b]/L)
   eig=np.linalg.eigvalsh(G)
   ck('positive_summand_toeplitz_lower_order',eig[0]>min(q)-2e-14 and eig[-1]<max(q)+2e-14)
# A genuine finite-state mixing system with unit character, nonzero or zero mean; exact circulation plus refresh.
for d in (3,5,8):
 S=np.roll(np.eye(d),1,axis=1);P0=np.ones((d,d))/d
 for r in (.19,.61,.89):
  P=(1-r)*P0+r*S
  for chi in (np.exp(2j*np.pi*np.arange(d)/d),np.exp(1j*(.54*np.arange(d)**1.17+.19))):
   m=chi.mean();v=chi-m
   def moments(K):
    h=[];w=v.copy()
    for j in range(K):
     h.append(np.vdot(v,w)/d);w=P@w
    return np.array(h)
   h=moments(250);h[0]=h[0].real
   # Direct P-chain Fourier correlations (no preselected nonnegative spectral density).
   def dens(coeff):
    a=np.zeros(L,complex);a[:len(coeff)]=coeff;a[L-np.arange(1,len(coeff))]=np.conjugate(coeff[1:])
    return np.fft.fft(a).real
   f=dens(h);c=np.abs(h+abs(m)**2)**4-abs(m)**8; s=dens(c); H=floor4(f)
   uu=min(s-H);peak('positive_difference_roundoff',min(uu,0))
   ck('all_four_projection_is_positive_submeasure',min(H)>0 and uu>-1e-11)
   ck('amplitude_complete_c0',abs(s.mean()-(1-abs(m)**8))<2e-13)
   # Explicitly correlate 4-copy observable against (P^k) tensor action without constructing d^4 x d^4 matrix.
   for j in range(10):
    w=np.linalg.matrix_power(P,j)@chi
    G=np.einsum('a,b,c,d->abcd',chi,chi.conj(),chi.conj(),chi)
    Gw=np.einsum('a,b,c,d->abcd',w,w.conj(),w.conj(),w)
    direct=np.vdot(G-abs(m)**4,Gw-abs(m)**4)/d**4
    ck('true_stationary_four_slot_centered_product_vs_covariance',abs(direct-c[j])<4e-14)
   for lag in (3,7,10,19):
    U=toeplitz(c[:lag]);eps=min(s)/(7*lag)
    v0=np.exp(1j*np.linspace(.13,.82,lag));E=-eps*np.outer(v0,v0.conjugate())
    t=U+E
    for _ in range(13):
     ii=np.asarray(sorted(rng.choice(lag,size=rng.integers(1,lag+1),replace=False)))
     T=t[np.ix_(ii,ii)];e=np.linalg.eigvalsh(T)
     ck('deterministic_entrywise_error_on_arbitrary_subpanel',e[0]>=.8*min(s))
     schur=1/np.diag(np.linalg.inv(T)).real
     ck('every_finite_panel_innovation',np.all(schur>=.8*min(s)))
   # Sample the exact limiting density on equally spaced phases, native not claimed. Test arc discrepancy and resolution caveat.
   for q0 in (37,67):
    xx=np.arange(q0)*2*np.pi/q0+.019
    kk=np.arange(1,len(c));ss=(c[0]+2*np.real(np.exp(-1j*xx[:,None]*kk)@c[1:])).real
    for j in range(35):
     l=rng.uniform(-np.pi,np.pi);u=rng.uniform(0,2*np.pi)
     inarc=((xx-l)%(2*np.pi))<=u
     obs=ss[inarc].sum()/q0
     w=(np.exp(-1j*kk*l)-np.exp(-1j*kk*(l+u)))/(1j*kk)
     exact=(c[0]*u+2*np.real(w@c[1:]))/(2*np.pi)
     scaled=abs(obs-exact)*q0;peak('grid_arc_scaled_residual',scaled)
     ck('arc_discrepancy_matches_mesh_precision',scaled<4*max(s))
# Necessary counterexamples: no analyticity/broad support, no sub-grid lower, no Riesz beyond the measured lag span.
f=(np.abs(np.angle(np.exp(1j*theta)))<.08).astype(float);f/=np.mean(f)
Q=floor4(f);ck('nonsummable_exponential_tail_support_counterexample',min(Q)<1e-12 and max(Q)>1)
for n in (7,19,37):
 w=np.exp(2j*np.pi*np.arange(n)/n)
 for k in range(1,n):ck('finite_atomic_grid_identical_short_moments',abs(np.mean(w**k))<1e-13)
 ck('long_alias_exact_cancellation',np.max(abs(w**n-1))<2e-13)
 ck('submesh_arc_can_be_empty',not np.any((np.angle(w)>.11/n)&(np.angle(w)<.91/n)))
# Explicit Jackson-kernel normalizers and first moments; two independent resolutions and mass concentration.
for n in range(2,42):
 def jackson(q):
  x=np.arange(q)*2*np.pi/q;dist=np.abs(np.angle(np.exp(1j*x)))
  F=np.ones(q)*n;F[1:]=(np.sin(n*x[1:]/2)/np.sin(x[1:]/2))**2/n
  norm=np.mean(F**2);J=F**2/norm
  return norm,float(np.mean(dist*J)),np.fft.rfft(J)/q
 aa,bb,cc=jackson(8192);a2,b2,c2=jackson(32768)
 ck('exact_squared_Fejer_normalizer',abs(aa-(2*n*n+1)/(3*n))<3e-12)
 ck('Jackson_first_moment_is_inverse_bandwidth',.1<n*bb<5)
 ck('Jackson_refined_grid_first_moment',abs(bb-b2)<4e-6)
 ck('Jackson_finite_exact_degree',max(abs(cc[2*n-1:]))<1e-12)
print(json.dumps({'scope':'finite Fourier and stationary Markov controls plus exact atomic adverse examples; not a native cold spectral computation','total':sum(C.values()),'counters':dict(sorted(C.items())),'maxima':M},sort_keys=True,indent=2))

